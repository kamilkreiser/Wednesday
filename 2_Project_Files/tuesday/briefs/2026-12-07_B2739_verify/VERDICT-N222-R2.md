VERDICT: GO

# VERDICT B2739, subject N222 (RD-1081, RD-1062), round 2 of 2, head 9b52355bc82ca6f66ce4dacfc1f33eba235092ab

Read at GitHub 12:01:24 AEDT: main = 94d96d2484e97ac5a6328cce60fdb6039dae7960 (parents acf8d166, 26889327; its tree 9afd34f1 equals 26889327's tree); branch b2724a/feedback-list-text-and-scim-note = 9b52355b; compare main...9b52355b: 4 ahead, 1 behind, merge base 26889327, 5 files (137/0, 179/0, 3/3, 4/0, 11/4). Open PRs 0. Seat worktree `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/b2724a-nodot/vf` at 9b52355b, porcelain 0.

## Answers
1. **Minor M-1 fixed; the sentence is true for every stored method.** Commit c03c2701 (parent 3633cd3f) changes exactly one line in each of two files: `static/js/entra-provisioning-ui.js:390` and `__tests__/rd1062-scim-kept-token-note.test.js:32`, "stays in use" -> "is not changed" (git show; grep -i "stays in use" = 0 in both, "is not changed" = 1 in both). Code paths read: the stored token (`SETTING_SCIM_TOKEN`) has exactly two writers in `backend/` (grep): the save route, which writes it only when `cfg.mode === 'scim' && cfg.scimBearerToken` (`backend/routes/entraProvisioning.js:492-502`), and revoke (`:316-324`). Generate (`:288-295`) only returns random bytes and writes nothing. Leaving the page only nulls the in-memory token (`entra-provisioning-ui.js:1441-1447`, pagehide/pageshow; no beacon, no unload request). So a reload before Save writes nothing, whatever the stored method (Off, Graph, SCIM; token left over or none): "a token already stored is not changed" holds in all states of round 1's table, including the M-1 row.
2. **Merge clean, lane B unchanged.** 9b52355b parents c03c2701 and 26889327e446858ca52de7ab615ee16578a1ec19. By cmp of diffs, excluding the counts file: diff(acf8d166..26889327) == diff(c03c2701..9b52355b) rc 0, and diff(acf8d166..c03c2701) == diff(26889327..9b52355b) rc 0 (control: the two sides' diffs differ, cmp fires). Lane B's paths (`__tests__/rd1069-four-reads-refuse-roles-without-config-read.test.js`, `backend/server.js`) are byte-identical to 26889327; `git diff --name-only 26889327 9b52355b` = exactly the five paths. Only the counts file was resolved.
3. **Counts match.** `scripts/verify-expected-counts.json` at 9b52355b: tests 7057, suites 458, `_updated` 2026-12-06T22:40:30Z (09:40:30 AEDT, 18 s before the merge commit); only `_updated`, tests, suites differ from either parent (6992/455 base, 7006/457 c03c2701, 7043/456 lane B; 6992+51+14, 455+1+2). Command: `npm run verify -- --maxWorkers=2 --update-counts` (the file's own `_why` line; `package.json` "verify": `./scripts/verify-suite.sh`), run through `.tools/b2724a/frozen/v2133.sh linux-update` under the jest lock. Seat logs read by grep: `verify-linux-update.log` "Tests: 7057 passed, 7057 total", "Test Suites: 458 passed", VERDICT PASS, 458 PASS lines, 0 FAIL, EADDRINUSE 0; `verify-plain.log` (09:40:52-10:03:23, tree vf) the same, VERDICT PASS 7057/7057 in 458.
4. **Nothing new** beyond the two-line reword and lane B's own bytes. No backend change on this branch (compare list has none). Commit messages name no seat, card, person or B-number.
5. **Ruling holds.** Card `datasec-nexusai-rd1062-scim-kept-token-1205`: status ruled, choice a (2026-12-05 11:51) = keep the 269 behaviour, panel note plus reload warning, cells pin both texts. Kept note at `entra-provisioning-ui.js:405` unchanged and pinned (test :31, :80); warning pinned (test :32, :87); route behaviour unchanged.

## Findings
- 0 Critical, 0 Major, 0 Minor.
- **I-1 (Info), branch topology.** The branch is 1 behind main in merge terms (main's merge commit 94d96d24 is not in it), but main's tree equals 26889327's, which the branch contains, so the landed result has no content difference. Instrument: GitHub compare and tree sha read.
- **I-2 (Info), hosted checks.** Only `audit-production-deps` (success) has run on 9b52355b; the hosted build and hosted CodeQL run first when the pull request is opened. Instrument: GitHub check-runs GET.

## TESTED
- By me: c03c2701 and the merge read whole (git show); diff cmps above; the five-path diffs; counts file at four commits; SCIM token writers by grep and read; generate, revoke, save and leave handlers read; GitHub refs, compare, open PRs, check-runs; the decision card.
- Read from the seat's output, not repeated: lane red/green and re-made M6 (followon-lane.out tail rc 0, porcelain 0), both whole-suite logs (grep), CodeQL and gitleaks (STATUS only).

## NOT TESTED
- jest in any form by me; CodeQL and gitleaks by me; the hosted build; a real browser, real Linux, a running server, a real Entra job.

GATE B2739-N222-R2: GO
