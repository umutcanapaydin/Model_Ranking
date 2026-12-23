# Security review — release 1.2.0, METR engine change (#615 server half)

**Reviewed head:** 9ff4d204d1a5d74ca1cc99734c7dd6caa6bd06af
**Independent:** yes
**Verdict:** PASS
**Range:** release/1.2.0..enhancement/issue-615-metr (first read at 6786600; M1's fix re-checked on 5903248..9ff4d20)

## BLOCKING
- none

## MINOR
- none open.
- **M1 (closed in 9ff4d20)** src/app/clients/metr.py:62. If the estimate is an integer too large for a float, the whole night's build
  stops, not only this optional source. `math.isfinite(10**400)` raises `OverflowError`, and that is not a
  `SourceError`. `_ingest_sources` (src/app/workflows/build.py:732) catches only `SourceError` and `BuildError`, so
  one bad value aborts every other source's refresh. Repro:
  `parse_metr("results:\n  a: {metrics: {p50_horizon_length: {estimate: " + "9"*400 + "}}}\n")` gives
  `OverflowError: int too large to convert to float`.
  Why this is not exploitable now: only metr.org can serve that file (https, host-locked via `hosts=("metr.org",)`).
  A night that aborts leaves the previous artifact served, so the failure is stale data, not open.
  Fix: wrap the check in `try/except OverflowError` and return None, the same as for a non-finite value.
  **Re-check:** `_horizon` now converts with `float()` inside `try/except OverflowError` (returning None) and then
  applies `isfinite` and `>= 0` to the float. The repro and a negative overflow are now skipped and counted, and the
  other rows survive. `test_metr.py` (with the new `past-a-float` case) gave 25 passed offline under
  `scripts/offline.sb`. The fix diff (`metr.py` and `test_metr.py` only) has no new finding.

## Checked and clean
- **The YAML trust boundary.** Loading goes through `yaml_guard.safe_load_bounded`, which uses `SafeLoader`
  (`compose` and then `safe_load`). It has a 1 MiB size cap, a 500k expanded-node cap, and it refuses recursion
  depth. These inputs were tried against `parse_metr`:
  - `!!python/object/apply` and `!!python/name` tags
  - a nine-level alias bomb
  - nesting 5,000 levels deep
  - a 2 MB body
  - a complex (list) key

  Each one gives a `SourceError`. NaN, inf, negative, string, bool and non-string keys are skipped and counted.
  `1e308` without a dot resolves to a string and is skipped.
- **The fetch.** `fetch_bounded` reads at most 32 MiB from the socket and has a 60 s per-operation timeout and a
  240 s overall deadline. It follows https only, to metr.org only, and the hosts are re-checked on every redirect.
  It sends no token.
- **SQL and output.** Rows go through `_store_scores`, which inserts with bound parameters (`executemany`) and
  refuses a second time any score that is not finite. Values from the file reach clients only as JSON through
  FastAPI. The only HTML route is the static `/privacy` page. A `<script>` scaffold name was stored as plain text.
- **The serving process.** `test_nightly_refresh.py::test_the_serving_process_never_loads_the_refresh_the_build_or_the_fetchers`
  passes. `METR_LAST_UPDATED` lives in `standings.py`, and the serving path imports no `app.clients` module.
  164 tests passed offline (`test_nightly_refresh`, `test_metr`, `test_credits`, `test_sources`,
  `test_yaml_guard*`) under `scripts/offline.sb`.
- **Credit and licence.** This was checked on a seeded artifact through the routes. `/v1/boards` carries the
  attribution "Time-horizon data © METR: METR's Time Horizon 1.1, https://metr.org/time-horizons/ (CC-BY-4.0,
  https://creativecommons.org/licenses/by/4.0/)". Every `long-tasks` recommendation carries the same line. The
  public copy keeps the rows (`test_the_public_copy_keeps_metrs_rows`), and the hosted engine serves only those
  payloads. Credits name METR under "CC BY 4.0" with the licence URI. `attributions_for` raises on any source
  without an attribution, so a lost credit fails closed.
- **Dependencies.** The range adds none. PyYAML 6.0.3 was already pinned with hashes in `requirements/serve.lock`,
  `ingest.lock` and `dev.lock` (`yaml_guard` uses it), and the range changes no lock and not `pyproject.toml`.
  `make deps`: "No known vulnerabilities found".
- **Secrets.** `make secrets` (gitleaks): "no leaks found". The fixture is METR's public file.
- **External surface.** No route was added or changed, and every `/v1` route is GET. The range adds no mutating
  route, no CORS change and no new destructive operation.
- **SAST.** No HIGH path is touched. `ruff --select S` on the changed `src/` files passes (bandit is not installed
  in the venv).

## For the owner
- HIGH paths touched: none. The range does not touch `Dockerfile`, `fly.toml`, `scripts/deploy_hosted_engine.sh`,
  `scripts/nightly_hosted.sh` or `.github/workflows/**`.
- Merge order (D-268 clause 4; this is a user-visible point, not a security finding): the nightly deploys `main`
  with no gate. If this merges before the 1.2 app is live, 1.1.0 users get `long-tasks` with an English title and
  no routing hint.
