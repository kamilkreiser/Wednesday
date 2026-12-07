# VERDICT B2790 - N225 (G1 gate, round 1 of 2): NexusAI b2784a/feedback-created-by-text, RD-1084

Gate: Opus 5.5, read-only, commissioned by Tuesday s480, Tue 2026-12-08, 04:45 to 04:48 AEDT (clocks by `date`).
Subject: d4f74cd89cb9d7cb52b47e0b37b7e4584201be8b..e48a6a58435367c1d8c9ccb2f033fbdf65573cda, datasecau/Reporting_Dashboard_Au.

## Verdict
The branch does what RD-1084 asks. Create refuses every non-text `created_by` on the one create handler before triage or storage, and showDetail can no longer throw on any stored JSON value. Strings and falsy values render byte for byte as at BASE. There are no Blocker, Major or Minor findings, only four Info items. The seat's two HOLD breaches touched nothing outside its own scratch and changed no result it reports.

## Findings
- **Info I-1** (coverage, `backend/server.js:1461`): T1 does not drive the urlencoded-extended path, so this is the same gap as the twin's I-3. `created_by[a]=1` arrives as an object and `created_by=a&created_by=b` as an array. P1 is `typeof`-based (`feedback.js:202`), so it refuses both. I know this from reading the code; I ran no probe.
- **Info I-2** (behaviour change ordered by Q-2): `0` and `false` were stored as `anonymous` at BASE and are now refused with 400. No sender exists. The widget never sends `created_by`: its JSON body at `static/js/feedback-widget.js:317-322` and its FormData at `:325-331` hold type, title, description and page_url only. `git grep created_by` at HEAD finds no product code that POSTs it and no test that sends a non-string. Outside the repo I grepped Feedback_System, Task_Dispatcher and Lead_Bot, and none of them sends `created_by` to /api/feedback (`e2e-feedback-test.js` sends none). No real user gets a new 400.
- **Info I-3** (outside the ticket; for the records): `created_by` is a label the client chooses and is not bound to the session. Any signed-in user can store `system-ai-audit`, and K1 asserts that this is stored as sent. `scripts/feedback-sweep.sh:115` then counts such an item as AUTO rather than human. This existed at BASE, and the branch does not change it.
- **Info I-4** (unordered diff content): the only content no order covers is the two `// RD-1084:` comments and the counts file's `_updated` stamp. The meta line's two U+00B7 characters are now `·` escapes, which the kit's FACTS ordered. Its runtime string is unchanged (K2/K3 green, and the M2 diff shows the same `·`).

## HOLD breaches (STATUS D-1, D-2)
- **D-1, the `cd .tools/b2753b` at 03:32:** `find .tools/b2753b -newermt '2026-12-08 03:00'` finds nothing. My control with `-newermt '2026-12-07 00:00'` fires. Nothing was written there.
- **D-1, the `cd K/clone` at 03:33:** the clone is at d4f74cd8 with porcelain 0, and nothing is untracked. `status --ignored` shows only `node_modules/` entries (0 other lines). `find` finds no file outside `.git` newer than `run1/npm-ci.log` (03:33). My control in K finds 12 newer `.out` files, so the test fires. That cwd is the cause of lane1's zero: all of lane1's raw output reads `No tests found ... No files found in <LN>`, and the `run1/a1-redfirst.json` total is 0.
- **Lane1's zero was never counted.** Every lane1 judge printed FAIL (`run1/b2784a-lane.out`). Its logs sit apart in `logs/run1/`, and lane2's a0 re-read both BASE blobs in LN before it ran. Every reported result comes from lane2, linux-update or verify-plain.
- **D-2, the `rm -f K/raw/names.tmp`:** that file was the seat's own scratch inside K/raw. The name scan reads `K/raw/names.bin` (present, 03:38), so the removal changed no result.

## Answers
1. **YES.** There is one create route, `router.post('/')` (`feedback.js:166`), mounted once (`server.js:22490`). The server's own writer (`server.js:223`) stores the literal `'system-ai-audit'`. PATCH, triage and coordinator-action never write `created_by`. The check at `:202` runs after type and title, before attachment validation (`:210`), triage (`:252`) and storage (`:283-284`). It returns through `bail`, so a multipart request's temp files are dropped. Each body shape:
   - JSON: covered by S1/S2.
   - urlencoded: refused by reading (I-1).
   - multipart: a busboy field is always a string (`feedbackAttachments.js:317`), so it is accepted exactly as at BASE.
2. **No sender of `0` or `false`** in the app's pages, the widget, scripts or tests, nor in the sibling projects I grepped (I-2). No real user gets a 400 they did not get before.
3. **YES.** The ternary at `feedback-admin.js:92` uses only `!x` and `typeof`, and neither calls toString or valueOf, so no JSON value can throw there.
   - Every other interpolation in showDetail reads a value the server sets or coerces (title and description through `String()` on create, type allow-listed, page_url handled by RD-1083). So the four fields at `:140-143` (BASE `:138-141`) always get this item's values, and `selectedId` (`:86`) matches them. No stale value can reach Save (`:160`, which reads those four fields at `:165-168`).
   - Strings render as at BASE: a truthy string takes the same branch, and `''`, null, undefined, 0 and false give `anonymous`, as `||` did.
4. **YES, each test can fail, and every kill is an assertion failure.** I parsed lane2's raw jest JSON (`fails.out`):
   - a1-redfirst failed exactly S1 (`:101` toEqual: 201 body vs 400), S2 (`:109`), D1 and D2 (`:206` via `:212`/`:216`). D1 shows the PREV fields (a throw), and D2 shows `#7 · 42 · d`.
   - M1 failed exactly S1 and S2 (`:101`, `:109`). M2 failed D1 and D2 (BASE `:92` back). M3 failed D1 and D2 (meta `#7 ·  · d`).
   - There were 0 runtime-error suites, 0 pending and 0 time-outs, and all 29 judge lines read PASS.
   - a3-green: 25 suites, 284/284. K1-K3 are controls and green by design.
   - `lane2784.sh` differs from the twin's `lane2354.sh` by exactly one line (absolute `$LN/` paths), as ANSWER-1 condition 1 requires (my diff). The copied `lane2354.sh` is cmp-equal to the twin's.
5. **Counts: YES.**
   - linux-update.log:27956-27957 and plain.log:27510-27511 read `Test Suites: 460 passed, 460 total` and `Tests: 7071 passed, 7071 total`. VERDICT `PASS — 7071/7071 tests passed across 460 suites (jest exit 0)` is at linux-update.log:27971 and plain.log:27520.
   - plain.log has 460 `^PASS ` lines and 0 `^FAIL ` lines, and T1 is at :17916.
   - The counts file at HEAD (blob 61507558) reads 7071/460, which is BASE's 7064/459 plus T1's 7 cells and 1 suite.
   - The diff touches no existing test (4 paths, only T1 added), and nothing in P1/P2 blocks any existing test from reaching its check: every neighbour and the whole suite are green.
6. **Nothing in product code goes beyond P1 and P2** (I-4).
7. **PRIOR WORK: TRUE as far as I read it.** RD-1083's check (`:198-200`) and `pageIsText`/`pageNotText` are unchanged in the diff, P1 follows them in the twin's exact form, and the B2764 RN2 record is the ticket's filing, not an implementation. From the seat's NOT TESTED list, reading the code closes two items:
   - **The multipart path:** strings only, so it behaves as at BASE (answer 1).
   - **Save after viewing a non-text item:** showDetail cannot throw, so Save sends this item's fields (answer 3).
   - **Still open:** a real browser and hosted CI/CodeQL, which belong to Tuesday's PR.

## FOUND / TESTED / HOW
- **Re-measured by GitHub GET** (NexusAI GH_CONFIG_DIR, 04:45):
  - main = 1de790b70b389134aba75d54b5d48a79b6cd7529 (it has NOT moved again).
  - compare main...e48a6a58: diverged, ahead 1, behind 2, merge base d4f74cd8. Four files, with blobs 9edc2c6b (T1 +234), c63001ef (+4 -0), 61507558 (+3 -3) and b158783c (+3 -1).
  - d4f74cd8...main: 8fb0424a and 1de790b7, HISTORY.md only.
  - The branch ref reads e48a6a58.
- **Read** with `git show`/`git grep` in `.tools/b2784a/clone`, plus the seat's raw logs, its tools, and files under `logs/run1`.
- **Scratch:** `fleet/state/g2790/fails.py` and `fails.out` (copied here).
- **NOT RUN:** jest (any), the whole suite, probes of any kind, CodeQL, gitleaks, a real browser, hosted CI.
- **Disclosure:**
  - My `git status` in the seat's clone updated its `.git` directory mtime (04:46). The index mtime is unchanged (03:33), and nothing else changed.
  - One harness-saved output file of mine was read by `grep -c`. It held only that `git status` listing, and it lives under `TUESDAY/4_Credentials/.claude/.../tool-results/`. No NexusAI `4_Credentials` or `3_Access_Keys` file was opened.

GATE B2790-N225: GO WITH FINDINGS
