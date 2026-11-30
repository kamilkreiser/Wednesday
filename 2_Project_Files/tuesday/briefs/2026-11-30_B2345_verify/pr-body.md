## Why

The product owner ruled on 2026-11-30 (option a, "Take both recommendations"): "Copy names take the next free number; create and edit refuse a taken reference; the three messages use your agreed unit wording. One change with its own review; nothing deployed." The next free copy number and the three messages are on main (#231). This change is the rest: create and edit refuse a taken reference. Two quotes with one reference break the audit trail.

## What changed

- `src/MpsCalc.Api/Quotes/QuoteEndpoints.cs` (+18 -1), `QuoteStore.cs` (+32 -1):
  - `POST /api/v1/quotes` with a `quoteRef` that the current version of another stored quote holds (the same UTF-16 code units: no trimming, no case folding) answers the existing 400 `BAD_REQUEST`, headline "The draft is not valid.", no entry, and stores nothing. The look and the add are one step under the store's reference lock, as the typed copy reference already is.
  - `PATCH /api/v1/quotes/{quoteId}/draft` that changes `quoteRef` to one another quote holds is refused the same way. A blank reference, and one the edit leaves as it was, are not looked at, so a quote stored before this rule with a shared reference still saves.
  - Both refusals come after every existing check: a validation error, a 403, a stale revision (409), an out-of-range value and a missing price reason (`PRICE_REASON_REQUIRED`) answer exactly as before.
  - A draft edit takes the store's reference lock before the quote's own lock, the one order every taker of that lock keeps. Every draft save now waits on that lock, also when the reference is unchanged.
- `tests/MpsCalc.Api.Tests`: nine new cells (`QuoteApiTests.RefUnique.cs`, run under both hosts). Twenty existing test files give each quote a test makes its own reference (`UniqueRef`, `OwnRef`, fresh references); no assertion or expected value of an existing test changes.
- `docs/api/openapi.json`, `docs/API.md`: the rule (`info.version` unchanged); `web/src/api/generated/*`: regenerated from the contract.

No new customer-visible text: the refusal reuses the existing headline. What the web screens show for it is unchanged and not measured here.

## Proof (local)

- Api tests: base 3695 passed; head 3713 passed, 0 failed (18 new rows). The new cells on the old code: 10 red (P1, P4, P6, P7, P8 under both hosts), every other row green, so the fixture change does not lean on the new rule.
- Five planted faults (create never looks, edit never looks, case-folded match, an unchanged reference looked at, no reference lock on edit) each turn their cells red; without the lock order the concurrent cell times out.
- The review re-ran the Api tests (base with the new cells, and head), the five planted faults, the concurrent cell five more times (green each time) and the contract sync (byte-identical generated files; contract tests 4 passed). The branch's own run also read Engine 743 and Import 198 passed, Release build 0 warnings, web vitest 1750 passed, lint and type check clean, npm audit and the production bundle check rc 0.

## Scope

Nothing is deployed. The repository's one workflow, `.github/workflows/ci.yml` (unchanged by this pull request), builds, tests and packages and has no deploy job (`ci.yml:1-3`); it runs on pull requests (`ci.yml:13`), and only on `main` does the package job keep the package as a 7-day artifact (`ci.yml:142-149`). MPSCALC-233 stays open until the records pass reads it.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
