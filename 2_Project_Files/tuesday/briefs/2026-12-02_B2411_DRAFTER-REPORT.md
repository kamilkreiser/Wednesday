STARTABLE: YES

# B2411 DRAFTER REPORT: NexusAI records kit R374 (pull requests 283, 284, 285; the note that 282 landed the history of 281)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2411_SEAT-R374_nexusai-records-283-285.md` (99348 bytes, 196 lines, ASCII, 16 four-underscore lines = 15 slots + last line), sidecar `.measured` (stamp_check: 124 claims, 124 measured, rc 0). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2411/` (`m0.py` to `m6.py` and `.out` the GitHub reads, `j1.py`/`j2.py` the Jira reads, `donewhen_proto.py`, `texts2411.py` the texts + scan, `mkkit2411.py` builds the kit, `mkmeasured.py` the sidecar, `f3_verbatim.txt` the extracted F3 text). Clocks: first program 04:14:22, kit built 04:31:08 AEDT (both from `date`/program clocks). Form: B2383D (R369) and its form B2376 (R367, for create/move/link).

**STARTABLE with one launch condition:** the hosted Build merge run `46697835748` of `768b7c1c` (PR 285) was `in_progress` at 04:15:46 and 04:29:44 (PREDICTED done near 04:47 from 284's 47.5 min). The kit's REFUSE 5 waits up to 45 min then stops; better: launch after it reads `completed success`.

## BLUF
- Recorded through PR 281 / C-353 / section 124 (CLARIFICATIONS 1108604 bytes, sha16 `aa4d233a803f3453`; HISTORY at main 10699 lines, sha16 `cfb17758ae6fcb36`, last heading line 10681 = 281). Unrecorded: 283, 284, 285. PR 282 (`119c9794`) is the history of 281, which is its own record: one sentence.
- Pass: up to 3 creates (F1, F3, G1), 8 comments, up to 8 moves to Testing (3 landing slots), up to 3 Relates links, one section (125 PREDICTED) with three entries (C-354 to C-356 PREDICTED), one history branch `records/b2411-history`. 59 texts, 118 scans with the project scanner copy (sha16 `3707dc37c4795fbf`), 0 problems except the commission's verbatim F3 body (see Q-3).
- **Code scanning:** at 284's merge analysis, alert 232 (`js/user-controlled-bypass`, server.js 3638) reads fixed and **alert 282 opened at the same rule and location**: the fingerprint twin that review B2389 predicted. Open count unchanged (22; 223 fixed; 7 dismissed). The PR's own CodeQL check said "No new alerts in code changed by this pull request". The texts state this and claim nothing fixed (Q-5).

## Facts re-measured (instruments in the kit's BLUF; outputs in scratch)
- 283: merge `1a8940d7` 2026-12-01 18:04:39 AEDT, head = reviewed head `bd4dfee7`, 3 paths 340/18, 11 cells, 6833/432; merge tree differs from head tree by HISTORY.md only (282). Build merge run `46595446774` and PR run `46495405146` VERDICT PASS 6833/432; Deploy demo `46595446689` skipped, 0 pending.
- 284: merge `2a6363b7` 2026-12-02 01:57:26, head `edbf05d1` = reviewed `eb8a9f09` + merge of main + counts. `compare eb8a9f09...edbf05d1` lists only main's 4 paths. 7 product/test blobs are equal at all 4 commits. 20 cells, 6853/436. Builds PASS, Deploy demo `46673377942` skipped.
- 285: merge `768b7c1c` 2026-12-02 03:59:32, head `0b828da9` = round-2 `7fd155b9` + merge of 284 + counts. The compare lists only 284's 8 paths, and the blobs are equal x3. 23 cells, 6876/442. PR Build `46685731667` PASS 6876/442. Merge Build in progress. Deploy demo `46697835808` skipped, 0 pending.
- Variables: 0 for the repo and 0 for the demo environment. The org read gets HTTP 403.
- Jira at 04:18:29: RD-1070 is To Do with 1 comment; the other seven are To Do with 0 comments and no links; each has transition 31 to Testing. The highest key is RD-1070; `records-pass-1202` is 0. Markers `LAND-283/284/285` are 0 (control `LAND-281-1014-01DEC` = 1).
- Duplicate searches (kit BLUF 4): F1, F3 and G1 are not filed. The closest hits were read: RD-1070 (the eight places, now fixed), RD-744 (re-drive after a refusal, a different shape) and RD-826 (wording).
- DONE-WHEN source evidence (prototype): all 8 pointers hold; the 15 RD-1070 lines are 15/15 escaped, with control lines 3616 and 3629 at 0.

## D-decisions (the drafter's)
- D1: F1 (Medium) and F2 (Low line 3251) of review B2385 go into ONE ticket (the verdict's FOR-RECORDS groups the five), linked to RD-1014.
- D2: The B2389 "F3/F4 cell follow-ups" are B2389's findings 3 (no first-user cell, RD-1068) and 4 (second RD-1061 cell asserts no "changes nothing"). Per the R369 form they become named limits in the RD-1068 and RD-1061 comments, in the verdict's words, not tickets.
- D3: B2385 F4 (the argument helper treats `this`/`event` literally) and B2406 G2/G3/G4 are comment limits, not tickets.
- D4: 285's head sha is never written in a text, because the scanner's B-number rule fires on `0b828da9`. The texts name the merge commit and `7fd155b9`.

## Q for Tuesday (each with default)
- Q-1 Model: Sonnet seat. Default Sonnet.
- Q-2 CREATE-F1: default NEW.
- Q-3 CREATE-F3 form. The commission's byte-for-byte body fails the project scanner in jira mode on `backtick` (2 code spans) and `substr:live` ("A live store", "the live loop's"). SCANNED (default proposal) posts the same text with the backticks removed and those two phrases changed to "A store in use" / "the store loop's". VERBATIM posts the exact bytes with only those two hits allowed. NONE files nothing.
- Q-4 CREATE-G1 NEW and LINKS LINK (Relates: F1 to RD-1014, F3 to RD-1059, G1 to RD-1058). Default NEW/LINK.
- Q-5 Alert 282: record only, with no dismissal and no ticket by this pass. B2389's landing note said a new alert means "no merge; to a fix of the old guard or to Kam". The PR check read no new alert and 284 merged. Whether 282 needs a ticket or the product owner is your call (hand-off).
- Q-6 MOVE-283, MOVE-284, MOVE-285: default proposal MOVE for all three. Each move is also held by its DONE-WHEN read, and for 285 by Build `46697835748` reading success. I did not run the clause parse.
- Q-7 Transport: my `git ls-remote` failed. The repo transport names `/Volumes/Laptop-DEV/.../github_deploy_rw`, which is not accessible here. The kit lets Jira and records run and holds Step 7 if the seat cannot reach origin. Default: as written.
- Hard stop default: stamp + 3 h.

## Chain inputs (MEASURED LITERALS rule 4)
| step | inputs | produced by |
|---|---|---|
| 0 | kit, slots, scanner copy | BASE (stamped kit; `.tools/b2131/scan1947.py`) |
| 1 helpers + selftest | kit texts, slots | step 0 |
| 2 identity/transport | repo config, gh | BASE |
| 3 facts, PRIOR WORK, DONE-WHEN, F3 cmp | GitHub, Jira, B2405B kit, verdicts | BASE |
| 4 texts + dry run | step 3 facts, fill-ins | step 3 |
| 5 Jira writes | payloads | step 4 (creates feed NEWREF of comments in the same step, in order) |
| 6 records append | written keys, ids | step 5 |
| 7 history branch | step 5/6 ids, origin main | steps 5, 6 + BASE |
| 8 STATUS | all | 0-7 |

## UNMEASURED
The 285 merge Build result. The clause parse of the DONE-WHEN read. The identity prefix `be76c2c1baf03ec1` (RELAYED from B2383D). The org variables (403). Any ls-remote answer. `csp-helpers.js` lines (RELAYED from B2385). Whether alert 282 shows in any PR view.

## Outside the fences (disclosure)
- Jira GETs went through the s353 `jira_get.py`, which loads the NexusAI `4_Credentials/.env` in-process (the same as the R369 drafter). Nothing was printed or written.
- One `git --no-optional-locks ls-remote` (a read verb) in the NexusAI repo. It failed, and its warning printed a key PATH. I opened no key file.
- One hook refusal (an unquoted `======`), re-issued.
- No write in NexusAI, Jira or GitHub. My writes are the kit, its sidecar, this report and scratch.
