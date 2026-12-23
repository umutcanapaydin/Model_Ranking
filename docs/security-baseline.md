# Web / API Security Baseline

> The Security-Reviewer's checklist for any service with an HTTP/API surface, walked once per release by
> `/going-live` (and on a hotfix's delta). A failure here is BLOCKING when it is exploitable — never for a
> missing record (`permission-matrix.md` §10).

## The baseline (six items)

### 1. No plaintext credentials, no default-admin password

- **Rule:** credentials are hashed from day one (bcrypt/argon2), even in prototypes. No hard-coded default admin
  password and no plaintext credential in source; secrets come from the environment or a secrets manager.
- **Why:** total blast radius, and both have shipped in real projects.
- **Fix shape:** `os.getenv` + a typed settings object; for an unavoidable bootstrap admin, force a first-login
  rotation and never ship a known default.

### 2. Server-side authz on every mutating route

- **Rule:** every mutating route enforces authentication and authorization server-side. Client-side checks
  (hidden buttons, SPA route guards) are UI sugar: assume the client replays the raw request.
- **Review check:** enumerate every POST/PUT/PATCH/DELETE route and name the server-side guard that protects it.
  A route with none is BLOCKING.

### 3. CORS allowlist — never allow-all + credentials

- **Rule:** in production, CORS is an explicit origin allowlist. Never `Access-Control-Allow-Origin: *` together
  with `Access-Control-Allow-Credentials: true` — it leaks authenticated responses to any origin.
- **Review check:** read the production CORS config, including the multi-line `add_middleware(...)` form. A
  wildcard is flagged; wildcard + credentials is BLOCKING.

### 4. Validate security-critical config at startup; fail the production process

- **Rule:** auth secrets, CORS, TLS/keys and enforcement flags are validated at startup, and a production process
  refuses to boot on a missing or invalid value — never a silent insecure default (auth off, empty key, `0`).
  It prints every problem at once.

### 5. Encrypt credentials and PII at rest, with a rotation-friendly key chain

- **Rule:** decrypt tries every key, encrypt uses the first (current) one, so rotation is a config change, not a
  migration. Keys themselves are never committed.

### 6. Generic client errors; detail server-side

- **Rule:** clients get generic errors — no stack traces, SQL, internal paths, or "user not found" vs "wrong
  password" oracles. The detail goes to the server-side log.

## Fail direction

Auth and safety controls fail CLOSED on error or timeout, with a *tested* disable switch and the right domain
scope. Fairness controls (rate limits) fail OPEN: serve rather than block legitimate traffic when the limiter
fails. Getting either direction wrong is a defect. The table lives in `docs/security-invariants.md`.

## Invariants and wiring

- **Built is not wired.** A control that is implemented and unit-green but not attached to the live request path
  is not shipped. Phrase criteria end to end ("an exhausted tenant receives 402 on the live route"), make the test
  enter through the live entrypoint, and ask of each control: is it reachable from the request path?
- **A negative test per security invariant.** `docs/security-invariants.md` lists what must stay true (deny-path
  resource release; tenant derived from the credential, never from request params — IDOR; redaction), each with
  the test that FAILS if the invariant is removed. Correct code without that test is one refactor from a hole.
- **Idempotency:** same key, DIFFERENT payload, assert first-write-wins — re-sending the same payload passes even
  on a last-write-wins store.
- **Redaction:** capture the real sink and assert the raw value is ABSENT; masked-present is not proof.
- **Money (projects that handle it):** integer minor units + currency end to end; round half-up once, at the
  boundary; the Money type raises on float; sweep money modules for float.
- Enforcement that could break an unsafe datastore defaults OFF in code and ON in the production profile, with a
  boot check that refuses enforce-ON on an unsafe store, loudly. A contract test that skips itself is reported,
  never silent.

## What the release review looks for in a diff

- Weakened or removed validation; broadened permissions or scopes; checks disabled or "temporarily" bypassed;
  debug flags left on; changed error handling on auth paths.
- An auth, crypto, secrets, CI or dependency-manifest file touched by a change that did not need it.
- **No agent suppression:** an agent never waives, baselines or suppresses a gitleaks or dependency-audit
  finding. A suppression goes to the owner.
- Every producer of an auth or attribution invariant's inputs is a trust input: list them, each with its test.

## A hotfix

Even at full urgency, never skipped: a red repro test; `make secrets` and `make deps`; a fresh-eyes read of the
reachable delta (the Security-Reviewer and the Tester on the hotfix range); the owner reviews and merges the fix
and runs the deploy; then a check that the deployed build is the fixed one and the symptom is gone. A security-
class bug also gets its invariant's negative test.

## Fail closed without an attacker oracle

The operator-actionable reason (which dependency, which failure mode) goes to server-side structured logs and an
AUTHENTICATED diagnostic endpoint only; the unauthenticated response carries a generic status and an opaque
correlation id. An operator tells not-ready from dead in one command. A synthetic test user mints its own
short-lived token at runtime under a least-privilege principal; never a stored secret, never a permissive
fallback in the shipped boot path.

## A verifier may not share its implementation with what it verifies

Measured, in a customer-facing console: `store.js` minted an audit hash chain with a function its own comment
called "demo-grade", then "verified" the chain with the same function and printed a green `PASS`. Verifier and
prover shared the implementation and the state (browser storage, editable by the party being audited); no
stronger hash fixes that.

**The rule:** a verification path may not share an implementation with the production path it verifies, and a
client is never the verifier of record. Audit-chain integrity is not claimed until a server-side chain exists
for the client to display, never to compute or self-check.

Customer-facing progress reports stay separate from the internal risk tracker: internal debates never leak to
the customer, and reporting optimism never changes internal state.
