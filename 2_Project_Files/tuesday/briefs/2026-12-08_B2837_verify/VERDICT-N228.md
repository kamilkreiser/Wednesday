# VERDICT B2837 - N228 (G2 records gate), kit B2832A, 2026-12-08

## FOUND
- **F1 (Minor, instrument): Jira check not performed.** `jira-query.sh` printed `JIRA REFUSED: JIRA_API_TOKEN is unset` (it needs `4_Credentials/.env` sourced, not "reads its own key"). Sourcing it would open a file under `4_Credentials`, which this commission forbids, so I stopped. The seat's Jira claims (RD-1080 and RD-1084 Testing with one comment each, ids 41795 and 41796; RD-1079 To Do with 1 comment) are UNVERIFIED by me. Tuesday should read them with the token in the environment.
- **I-1 (Info, wording, as the seat reported): C-368 "scan (twice)".** The 9 check runs on acf8d166 hold two `scan` runs, both success, so the text is true. The seat says one was the scheduled Gitleaks run, not the push, so "Push checks" is slightly loose. I did not test which run was scheduled.
- **I-2 (Info): C-368 says "the hosted build had not finished when the review read it (it finished)".** True: VERDICT.md F3 reads build `in_progress` at 09:50:16, and the `build` run on acf8d166 now reads success.
- Nothing else found. Repo diff: only `HISTORY.md`, +4 -0, no code byte. No person's name, card id, B-number or seat id in the HISTORY entry or in C-368/C-369 (read whole). Neither text claims a ruling decided anything; both state "no ruling ... is involved".

## TESTED
- GET compare `main...records/b2832a-history`: ahead 1, behind 0, base 2370e3b4, head deefdb8d1a4ab55f0443d1b56ee47a4ceb9dba17, one file HISTORY.md +4 -0. Commit message is the stated subject plus the co-author trailer only. Main ref is still 2370e3b4.
- GET `pulls/298`, `299`, `305`: merged_at 2026-12-04T20:43:33Z, 2026-12-04T23:44:32Z, 2026-12-07T19:34:26Z. In AEDT that is 12-05 07:43:33, 12-05 10:44:32 and 12-08 06:34:26, as written. Merge shas a03cad6b, acf8d166, 2370e3b4 match. Sizes match: 298 is +30 -0 on 1 file (title "history for pull requests 287 to 297"); 299 is +155 -5 on 3 files, head 626e1789; 305 is +244 -4 on 4 files, head e48a6a58. Parents of 299 are a03cad6b and 626e1789. Parents of 305 are 1de790b7 and e48a6a58.
- Counts from the PR file patches: 6986/454 to 6992/455 (299) and 7064/459 to 7071/460 (305).
- GET `commits/<sha>/check-runs`: acf8d166 has 9 runs (7 success, 2 skipped: deploy and build of the demo workflow); 2370e3b4 has 8 (6 success, 2 skipped). The `scan` runs number 2 and 1 respectively. The text matches.
- Source at 2370e3b4 by raw GET: index.js 6736 `escapeHtml(j.sizeDisplay)` and 6738 `escapeHtml(j.mode)`; feedback.js 202-203 refuse a non-absent, non-null, non-string `created_by` with 400, and 262 stores `created_by || 'anonymous'`; feedback-admin.js 92 shows a non-text value as `(not a text name)`; feedback-sweep.sh 115 counts `system-ai-audit`.
- Reviews: VERDICT.md reads 3 Info (F1 ampersand not pinned, F2 "a value from a device", F3 build in progress) and ends `GATE B2626-N221: GO WITH FINDINGS`. VERDICT-N225.md reads 4 Info (I-1 to I-4) and ends `GATE B2790-N225: GO WITH FINDINGS`. I-3 matches the created_by label claim in C-369.
- Section 129 heading and C-368/C-369 read whole from `## 129` to the end (lines 3457 to the end).

## NOT TESTED
- Jira (see F1).
- The wording "history of pull requests 287 to 297" beyond PR 298's title.
- The sha256 values and the local CLARIFICATIONS.md prefix integrity.
- Whether the two scan runs on acf8d166 were push or scheduled.

## HOW
GitHub GET only (NexusAI gh config), file reads, `jira-query.sh` run once and refused. No writes anywhere except this file. No `4_Credentials` or `3_Access_Keys` file opened.

GATE B2837-N228: GO WITH FINDINGS
