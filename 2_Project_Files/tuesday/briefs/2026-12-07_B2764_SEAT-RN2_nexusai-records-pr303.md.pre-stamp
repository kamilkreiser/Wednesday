From Tuesday (Datasec coordinator), NexusAI, B2764 (seat RN2). **Your STATUS file is the channel** (no mail); a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Your files carry `RN2` or `b2764`. MEASURED = drafter, 2026-12-07 20:4x AEDT, GitHub GET and files (NO Jira request); RELAYED.

# BRIEF B2764 | SEAT-RN2 (records), NexusAI: the landing of pull request 303 (RD-1083)
**Outcome:** (1) a NEW created_by ticket or a NOTE; (2) one comment on RD-1083; (3) RD-1083 to Testing; (4) `CLARIFICATIONS.md` section {SEC}, entry C-{C1}; (5) one `HISTORY.md` entry on a records branch, no PR. Texts: no seat, card, path, person.

## FACTS
- `<P>`=`/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI`, `<B>`=`<P>/1_Project_Definition/Briefs`, `<lane>`=`<P>/.tools/b2764-rn2` (absent). Repo `datasecau/Reporting_Dashboard_Au`; `GH_CONFIG_DIR=<P>/4_Credentials/.gh-config`.
- PR 303: merged 2026-12-07T09:41:40Z (20:41:40 AEDT), merge `d4f74cd89cb9d7cb52b47e0b37b7e4584201be8b`, parents `a7c9ec48699d4780e8781f0e446732ca87a98c07` and `9798e46a17d5b3e0bdf8d85db40217d823406619`; 4 paths, +253 -4; counts `7064` tests, `459` suites; head `9798e46a` 8 check runs, 7 names, all success; main's push checks unfinished at 20:43: slot S3 (MEASURED, GET). "Never squash, never rebase" (RELAYED, CLARIFICATIONS.md line 2067).
- Verdict (RELAYED): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2760_verify/VERDICT-N224.md`, `GATE B2760-N224: GO WITH FINDINGS`, 4 Info; the path is for STATUS only.
- Source at `d4f74cd8` (MEASURED, `awk NR`): feedback.js 182 `page_url, created_by } = src;`, 258 `created_by: created_by || 'anonymous',`; feedback-admin.js 86 `selectedId = id;`, 92 the template, 138 to 141 the fields.
- Records (MEASURED): CLARIFICATIONS.md last section 127, entry C-366, `pull request 303` 0 lines; HISTORY.md 0; `records/b2764` 0 (control `records/b2741` 1). RELAYED: RD-1083 To Do, 0 comments. `<P>/CLAUDE.md` lines 300 to 304: code to `Testing` with a final comment, via `In Review` (id 31), never id 51.

## THE TEXTS (frozen; fill only `{...}`; scan each filled text with a copy of `<P>/.tools/b2529c/scan1947.py` (prefix `3707dc37c4795fbf`), mode `jira` for N and E, `entry` for C and H; a hit STOPS)
@@ N_SUM: Feedback: created_by is stored as sent, so an object makes the detail view throw before its fields are filled
@@ N_1: BLUF: create stores created_by with no type check, so a signed-in user can send an object; the detail view then throws on that item, and Save can write the previously shown item's values onto it. Same class as RD-1083.
@@ N_2: Where, on main d4f74cd8: backend/routes/feedback.js line 182 takes created_by and line 258 stores it as given; static/js/feedback-admin.js line 92 interpolates it, after line 86 sets the selected id and before lines 138 to 141 fill the four fields.
@@ N_3: From the review: "an admin who opens such an item and then presses Save writes the previous item's status, priority, clarity and notes onto this item".
@@ N_4: Proposal: refuse a created_by that is not a string on create (or store it as text) and show any non-string value as text in the detail view. Cells: an object created_by is refused or stored as text, and the detail view fills its fields. Searched before filing: {SEARCH}.
@@ N_M: [RECORDS-FEEDBACK-CREATEDBY-07DEC]
@@ NT_1: This ticket already covers this finding. (NOTE = NT_1, N_2, N_3, N_4, NT_M.)
@@ NT_M: [RECORDS-FEEDBACK-CREATEDBY-NOTE-07DEC]
@@ E_1: BLUF: pull request 303 merged on 2026-12-07 at 20:41:40 AEDT as merge commit d4f74cd8: create refuses a page_url that is not text (400, nothing stored); the detail view shows any such address as text instead of throwing.
@@ E_2: Recommendation: move to Testing. Check: POST /api/feedback with an object page_url answers 400.
@@ E_3: Detail. backend/routes/feedback.js, static/js/feedback-admin.js, new test rd1083-feedback-page-address-object.test.js (7 cells); +253 -4; counts 7057 tests in 458 suites to 7064 in 459. Review: GO WITH FINDINGS, four Info (created_by, same defect: {CBREF}; page_url false or 0 now refused; two on tests); CLARIFICATIONS section {SEC}.
@@ E_4: Reviewed head 9798e46a, 7 names, all success: Analyze (actions, javascript-typescript, python), CodeQL, audit-production-deps, build, scan. Push checks on the merge commit: {SMAIN}.
@@ E_M: [RECORDS-LAND-RD1083-07DEC]
@@ C_SEC: ## {SEC}. Added {DATE} (records pass: pull request 303)
@@ C_1: **C-{C1}. WHAT DID NEXUSAI PULL REQUEST 303 (RD-1083) CHANGE, WHAT DID ITS REVIEW FIND, AND WHAT STAYS OPEN? (recorded by the coordinator; no ruling of the product owner is involved)** This entry is a record: it changes no ruling. Provenance: pulls/303, read {DATE}.
@@ C_2: **What landed.** Merged on 2026-12-07 at 20:41:40 AEDT as d4f74cd8, a merge of the reviewed head 9798e46a (4 paths, 253 additions, 4 deletions): feedback.js answers 400 to a page_url that is not absent, null or text; feedback-admin.js shows any other address as text; counts 7057 / 458 to 7064 / 459. Push checks: {SMAIN}.
@@ C_3: **The review.** One round, GO WITH FINDINGS, four Info: (I-1) created_by is stored as sent (feedback.js line 258) and interpolated before the four fields (feedback-admin.js line 92), a probe confirmed it: {CBREF}; (I-2) page_url false or 0, stored as null before, is now refused; (I-3) and (I-4) concern test coverage. RD-1083: comment {CMT1083}; moved to {ST1083}.
@@ H_HEAD: ## {DATE} - the landing of pull request 303 recorded; RD-1083 moved to {ST1083}; follow-up {CBREF}; entry C-{C1}
@@ H_1: Pull request 303 (RD-1083) merged on 2026-12-07 at 20:41:40 AEDT as merge commit d4f74cd8 (review: GO WITH FINDINGS, four Info); counts 7057 / 458 to 7064 / 459; push checks: {SMAIN}. RD-1083 {ST1083}, comment {CMT1083}; created_by is {CBREF}. Entry C-{C1}, section {SEC}. **Owed.** Pull requests 298, 299.

## THE WORK
Quote every path (`!`). No `cd`. `python3 -I -B`. After each step the LAST STATUS line is `WORKING:` plus `date`.
0. `date`; REFUSE AT ONCE; STATUS first line `RECORDS B2764: PENDING`; `cp -n` this kit to `<B>/2026-12-07_B2764_RN2_BRIEF.md`; `umask 077`; `<lane>` with `raw work _quarantine`; scanner copy, `--selftest` (all `ok`, 0 `FAIL`). Write `rn2.py` (stdlib; Jira REST, token by NAME in-process, never printed; fills the texts by program). `/usr/bin/grep -c -F` of the N_3 quote against the verdict prints 1.
2. By GET: main still `d4f74cd8` (else STOP); PR 303 parents, files, counts and each FACTS source line equal. **PRIOR WORK:** `/usr/bin/grep -i -c` of `pull request 303`, `d4f74cd8` in CLARIFICATIONS.md and raw HISTORY.md: 0 (control `pull request 301`). Poll main's checks (120 s, 30 min); S3 must equal them.
3. **Jira reads** as RN1's STATUS `## JIRA` (`<B>/2026-12-07_B2741N_RN1_STATUS.md`): `<P>/2_Project_Files/scripts/jira-query.sh`, control first: `project = RD` above 0. Print RD-1083's status and comment count (a person's comment: STOP). **Search**, each `project = RD AND ( ... )`: `text ~ "created_by"`; `text ~ "createdBy"`; `text ~ "showDetail"`; the two markers; controls `key = RD-99999999` (0), `text ~ "docker"` (above 0). A candidate names created_by with an object, a throw or a type check on create. 0 gives NEW; one open gives NOTE; two or a Done one: STOP question. {SEARCH} = queries and counts. Slot JIRA DRY: last line `RECORDS DRY RUN ONLY: ...`.
4. **Jira writes**, one per bash call (board read before any retry). (a) NEW: POST `/rest/api/3/issue`, type and priority from S5, label `records-pass-1207` only, 0 links, N_SUM, N_1 to N_4, N_M; or NOTE POST `/comment`; read back equal; {CBREF} = `RD-n`. (b) E_1 to E_4, E_M to RD-1083; read back by id. (c) slot MOVE WRITE: `GET .../transitions`, pick by `to.name`: In Progress, then Testing; read back each.
5. **Records** (slot RECORDS WRITE): build AND ENCODE the whole new content first (added bytes ASCII), temp file beside the target, `os.replace`, `cmp` the prefix with a before-copy; never open the live file for writing first. CLARIFICATIONS.md: blank, C_SEC, blank, C_1 to C_3; {SEC}, {C1} from the file now (expect 128, 367). HISTORY (slot HISTORY WRITE): B2616D's Step 5 and BINDING HOLD (word for word: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2616D_SEAT-R412_nexusai-records-files-prs-287-297.md`), branch `records/b2764-history`, worktree `<lane>/wt`, H_HEAD and H_1, subject `Records: history for pull request 303`. Identity: the repository's own only (never `git -c user.name/user.email`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce'`, each equal to `git config user.email`.
6. **STATUS** sections as RN1's, incl. `## PRIOR WORK` and `## RECORDS` (sha256 before, after). **LAST LINE** one of: `READY B2764-RN2: C-<n> | history <sha8> | follow-up <NEW|FOUND> RD-<n>` | `RECORDS DRY RUN ONLY: ...` | `STOPPED: NEEDS TUESDAY <question>` | `HANDOVER B2764: next <step> | done <steps>`. **CONTEXT BAND:** at about 70% no new step; at about 75% stop safely and write `<B>/2026-12-07_B2764_HANDOVER.md`.

## REFUSE AT ONCE (before `<lane>` exists)
`/usr/bin/grep -c -E '_{4}'` over the kit prints other than 0, or its last line does not begin `READ-WHOLE-BY-TUESDAY: DONE`; `<lane>` exists or `<B>` holds a `B2764` or `RN2` name (control `B2741N`); a NexusAI pane S4 does not allow; past S4's start.

## PARTITION AND HOLDS
**Yours:** `<lane>/**`; `<B>/2026-12-07_B2764_*`; CLARIFICATIONS.md; the history branch; Jira writes 4(a) to (c). **Not yours:** code, other Jira keys or fields, PR, deploy, Azure, mail, cards. `3_Access_Keys/`, `4_Credentials/`: only `GH_CONFIG_DIR`, the token by NAME, B2616D's transport key. PRIOR-WORK CHECK (READY needs `## PRIOR WORK`). No message to any human. Never delete; never retry a write.

**Questions.** Q-1: Bug, Low (alt Medium). Q-2: model row C7 (`fleet/specs/model-routing.md` line 97), `claude-sonnet-5-5` (`models_latest.json` line 23). Q-3: 298, 299 stay unrecorded.

## Stamp
- (S1) STAMP: ____
- (S2) Q-ANSWERS: ____
- (S3) S-MAIN, main's push checks at `d4f74cd8`: ____
- (S4) PANES, MODEL, LATEST START, HARD STOP: ____
- (S5) SLOTS: JIRA ____; MOVE ____; RECORDS ____; HISTORY ____; PRIORITY ____; ISSUETYPE ____

READ-WHOLE-BY-TUESDAY: ____
