# Release <version> — <YYYY-MM-DD>

<!-- Copy to `docs/releases/<version>.md` on the `release/<version>` branch (`/going-live`). Written for
     people: what a user notices, not commits. The owner tags and publishes from this file. -->

**Build:** `<the tag or git SHA that /health reports>` · **Target:** `<environment>`

## Device checklist — the owner walks this; the release is out when it is done

<!-- At most ten lines. Each: what to do on the device or browser, and what should happen. -->
- [ ] <do this> → <expect that> (#<issue>)

## Database

<none | each migration, and how it runs>

## Dependencies

<none | each pin that changed, from -> to, and why>

## Review

`docs/reviews/release-<version>-tester.md`, `docs/reviews/release-<version>-security.md` — reviewed head
`<sha>`; MINOR findings are in the release PR body.

## Rollback

`<the brief's Rollback command, or "none: <why>">` — what it leaves behind (a migration that does not
reverse, a cache to clear), and what happened if it ran.
