STARTABLE: YES for R450 after the stamp (`stamp_check.py` rc 0, 12 of 12 claims measured, 0 TODO; read list 51461 B by its count: the kit 10185 B + 5 files 41276 B).

# B2987 DRAFTER REPORT: kit R450 (records), Datasec / OXPd_2

Drafter B2987, Thu 2026-12-10. Clocks by `date`: 19:40:26 first read, 19:41:23 ls-remote, 19:41:33 board read, 19:42:21 panes, 19:46:25 sidecar measurements, 19:46:52 final stamp_check. Writes: the kit `2026-12-10_B2987A_SEAT-R450_oxpd-records-x431-x432-restyle.md` (10185 B), its `.measured` file (12 lines, rc 0) and this report. Scratch: `/private/tmp/claude-501/s/764099872021/scratchpad/b2987/` (`kam.txt`, `sc.txt`). Nothing was written under `!CODING`.

## BLUF
- **C-384** records Tuesday's rulings as "the coordinator's rulings, not the product owner's". Each quoted span was checked as a byte substring of its answer: ANSWER-2 and ANSWER-3 to X431, and ANSWER-1 to X432 (7 of 7). The entry also says the first seat had no fourth answer.
  - The records scanner refuses the words `Tuesday` and `X431` and the B-numbers (`r449_records.py:27-29`). So the entry says "the coordinator" and never names the answer files.
- **C-385** quotes his 18:04:42 words verbatim and the ASCII span of his 18:28:43 ruling, "PDF tonight, printer test tomorrow morning". The full row holds a non-ASCII dash and the card id, so neither is quoted. "fantastic" appears in CLARIFICATIONS 7 times, but `test tonight` appears 0 times, so these words are not yet held.
- **BACKLOG 484 to 487:**
  - 484 is the printer test after the look is approved (G1 gate, PR, lab redeploy, device test). It also carries the 10 launcher strings, MN04's inexact summary (`MailflowFollowUpTests.cs:58` at 98575609, read by GET) and the Large compose page measured only on a derived page.
  - 485 is the empty 64 px strip on signed-out pages.
  - 486 is the Universal Print off tile.
  - 487 is the 40 px band at 800x600.
  - Not filed, each with a reason in the kit: PB01 and the launcher offset (both in C-384), MessageDialog, clippedInScroller, and the phone poll 404.
- **Commission item 5 is already filed** as BACKLOG 458 (`:3621`, open). It names `contracts/oxpd1/README.md` lines 8-9 and the 11 files that exist only in 1.9. Nothing new is filed for it.
- **ADDITION (1) is done in Step 5a.** It covers items 424 (:3351), 456 (:3603), 457 (:3612), 458 (:3621) and 483 (:3823). The seat reads each item's full text and every file:line it cites at main, ticks only an item the code meets in full, and gives a one-line reason for each one it leaves open.
  - BACKLOG.md is confirmed at the project root: `1_Project_Definition` holds 0 backlog files.
  - I expect 456 and 483 to stay open. R449 left 456 open today on B m1, and filed 483 today at this same main.
- **ADDITION (2) is done.** X433, X434 and X435 are in PARTITION (two-sided, none writing `1_Project_Definition` or BACKLOG) and in the S3 label.

## Facts re-measured (instrument; control)
- **Git:** `git ls-remote origin` (in `2_Project_Files`) gives main 748838dba921101192701f526f1c7b26a184d71e and the branch at 98575609ccac8e340eb7e6f6c1068edbb103a0c5.
  - Commit GET: the branch's one parent is 748838db.
  - PRs open: 0. PRs from the branch: 0 (`gh api -X GET repos/datasecau/OXPd_2/...`).
- **Record hashes:** CLARIFICATIONS `417aa304243137df` (4408 lines) and BACKLOG `f3ca32d9a2c84fc1` (3847 lines), both R449's after-hashes. Also `r449_prove.py` `d930ee38674759b7` and `r449_records.py` `60e550f23b789615`. R449's STATUS last line is `READY B2985A-R449: ...`.
- **Next free numbers:** `## C-384` 0 (control C-383 1) and `484.` 0 (control 483 1). Top Jira key is OXPD2-124.
- **Duplicate greps** (CLARIFICATIONS / BACKLOG): `98575609` 0/0, `PB01` 0/0, `test tonight` 0/0, `ANSWER-4` 0/0, `lt-off` 0/0, `b2979a` 0/0, `col2a` 0/0 (control `restyle` 13/6).
  - history.md: `ANSWER-4` 1, which is X165's (unrelated).
- **Board:** `kam_msgs.sh 40`, rc 0, stderr 0.
  - Tuesday's 17:18:30 line promised the PDF to approve. The 19:33:11 line sent the PDF (`chat_tuesday.json`). The email is RELAYED.
- **Panes** at 19:42: %0 Tuesday, %1519, %1520. Ports 58440-58449 have no listener.

## D-decisions
- **D1 Size:** 10185 B, cut down from 11.4 KB after the ADDITION. The X431 HANDOVER and the on-demand X431 STATUS were dropped from the read list, because X432's FOR RECORDS copies X431's. With the on-demand file left in, stamp_check counted 76 KB, over the 60 KB cap.
- **D2 Jira** defaults to HOLD (Q-1 a). None of 484-487 is a gate finding of wrong behaviour.
- **D3 No launch line**, as in R449. Tuesday writes it with `BRIEF_SEAT_LEVEL=opus`, per OXPd `CLAUDE.md` line 7 (C-56). In models_latest, opus = claude-opus-5-5.
- **D4 Item texts are not frozen.** C-384 and C-385 are frozen.

## Chain inputs
| Step | Inputs |
|---|---|
| 0-2 | the stamped kit, R449 STATUS, ls-remote (BASE) |
| 3 | `kam_msgs.sh`, the three answer files (BASE), frozen C texts (kit) |
| 4 | step 3 PASS, CLARIFICATIONS (BASE) |
| 5a | BACKLOG and raw GETs at main (BASE) |
| 5 | the 5a table, BACKLOG |
| 6 | steps 0-5 |

## Questions for Tuesday (defaults)
- **Q-1** Jira: (a) none. **Q-2** 485-487: (a) separate items. **Q-3** history.md: (a) none. **Q-4** 5a: (a) tick an item only if it is met in full.
- **Q-5** (report only) Is "G1 gate" the right name? I copied it from the commission and did not measure it in the project.

## UNMEASURED
- Jira was not queried.
- The five items in 5a were not checked against code by the drafter.
- The email of the PDF is RELAYED.
- 486 and 487 are RELAYED from X432's render subagent.

## Outside the fences
None crossed:
- Git: `ls-remote` and `remote get-url` only.
- GitHub: `gh api -X GET` under OXPd's `GH_CONFIG_DIR`. One early GET used `{owner}/{repo}` from the TUESDAY folder and printed 0. It was re-issued against the explicit repo.
- Never opened: `.env`, `3_Access_Keys`, the card store.
- Hooks: one refused a `=====` separator before it ran.

DRAFTER B2987: DONE
