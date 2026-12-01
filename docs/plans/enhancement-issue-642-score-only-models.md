# Enhancement #642 — a new model reaches the app with no rule and no price

**Goal.** A model with no curated rule shows in the app under its source's own spelling once a board scores it. It is never silently dropped. Nothing has to be done by hand when a new model appears (the owner's conditions a-e, 2026-12-01).

**Scope in.**
- `src/app/workflows/registry.py`:
  - score-only registration within one recency constant;
  - the date and version tail joins;
  - #631's bound on a derived id served as a name.
- `src/app/workflows/standings.py`: a priced board keeps an unpriced model's row.
- `src/app/workflows/build.py` and `refresh.py`, the record and `/health`:
  - every dropped name with its reason;
  - the score-only count;
  - the duplicates left.
- ADR D-258, superseding D-157 clause 2.
- The iOS 1.1.0 check.
- The dry run.
- The first night's accepted additions.

**Scope out.**
- Curated rules for single models.
- A model's release date from any source.
- Arena's `full` split.
- The 1.2 list (#615, #627).

## Decisions (resolved with the owner, 2026-12-01)

1. **The window reads the row's own date** (the owner's choice: "board row date, literally"). A rule-less model with no price registers when one of its score rows has a `run_date` within `SCORE_ONLY_WINDOW_DAYS` (365) of the build's date.
   - A row with no `run_date` does not count. This applies to `epoch_eci`, `epoch_mmlu` and `datacurve_deepswe`.
   - Arena and LiveBench date every row with the board's publish date, so their older models count too. The owner accepted that (about 215 models on the 2026-11-30 state).
2. **Tail joins: the 22 certain cases** (the owner's choice). A general step, not one rule per model:
   - a price-less score id joins a priced id when it is that id plus a date tail (21 on the state: `deepseek-v4.1-flash20261017` to `deepseek-v4.1-flash`), or when it is the only priced id that adds a version tail (1: `muse-ember` to `muse-ember1.0`);
   - a parent that is a moving alias (D-166) is never joined;
   - several priced versions (`muse-spark`, `mercury`, `claude-fable`) are not joined and are counted as duplicates left, as is any base and instruct pair (D-157 clause 3).
3. **An unpriced model's row on a priced board is kept.** Its model is listed in `unpriced_models` (D-218 clause 1's field), so `models` keeps a price on every entry. Budget picks still skip it (`recommend.py`).
4. **iOS 1.1.0** is checked on the simulator with a screenshot. If it renders such a row wrongly, the server withholds those rows from 1.1.0 until 1.2.
5. **The first night's growth** is accepted by the owner after the dry run, as a D-251 addition in `data/accepted-cuts.yaml` citing D-258.

## Phases

1. **ADR D-258** (records only). Acceptance: `make check-records` green.
2. **Score-only registration.** A red test first:
   - a fabricated model with no rule and no price, dated today, on a board, reaches the public artifact and `/v1/boards`;
   - one dated 366 days back does not;
   - an undated row does not;
   - #631: an id longer than 64 characters is never served as a name.

   Then the code. Acceptance: the red test turns green, and `make check` is green.
3. **Tail joins.** A red test first: the 22 pairs join, and a moving-alias parent, several versions and base/instruct do not. Then the step.
4. **Unpriced rows on priced boards.** A red test first: the row is in `standings`, the model is in `unpriced_models` and never in `models`, and `/v1/recommend` never picks it. Then `standings.py`.
5. **Disclosure.** A red test first:
   - the build report lists every dropped name with its reason, and counts the score-only models and the duplicates left;
   - `/health` carries the score-only count.

   Then the code.
6. **iOS 1.1.0 check** on the simulator: build 9's code against a local engine serving the new artifact; a screenshot in the PR.
7. **Dry run** on the 2026-11-30 state, reported to the owner:
   - the models added, in full;
   - the duplicates left;
   - each board's top 10 before and after.

   After the owner accepts, the additions are committed to `data/accepted-cuts.yaml`.
8. The Security-Reviewer on the branch, then `/pre-merge`.
