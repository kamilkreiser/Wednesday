STARTABLE: YES (once Tuesday fills S1 to S8; S1 needs the two board rows, which the drafter did not read)

# DRAFTER REPORT B3050C (lane C of commission B3050): kit B3050C, seat R458, OXPd_2 records

Drafted 14:26 to 14:45 AEDT 2026-12-11 (clocks by `date`). Kit: `2026-12-11_B3050C_SEAT-R458_oxpd-records-timeout-sunday-and-gate-minors.md` (32149 B, 148 lines) + `.measured` (28 of 28 claims measured; `stamp_check.py <kit>` rc 0, read list 58901 B, launch mode).

## BLUF
- main by GET = `b5569e9207b003ee2bddff3e8378fe98344934c3` (#304, 2026-12-11T03:20:44Z), open pull requests 0. UP2 (X461) has not landed; no lane of X461/X455/X466/X465 has a `.tools` folder yet.
- The kit writes two records only. CLARIFICATIONS gets C-394 (the timeout card = a, with X464's BEFORE 180 / AFTER 300) and C-395 (the Sunday card = b, 13:00, path open 12:45 to 15:00). BACKLOG gets one write: ticks on 456, 472 and 483, Notes on 191, 249 and 383, and new items 502 to 507. RUNBOOK is not written. No Jira, no history.
- Commission item map:
  - Item 1: C-394 and C-395.
  - Item 2 (X463 Minors): 502 is the redirect allow-list item, owed to the lane that wires the client into the Server. 503 covers "the one exception" and the token's header string that is never cleared.
  - Item 3 (pickup DELTA 2554 item 4):
    - X460 Minors: 504 (the stale text at HJ:83/85, Server cells :1144 and Panel README:59) and 505 (the form-attribute fallback and the double tap across forms).
    - X456 Info (ON06's v1 half): a Note on 249.
    - X457 Minors: 506 (AT:11 "(N01 to N24)" and the mDual seam bypass).
    - X459 Minors: 507 (README:921 "these three", with a fourth line at ActionRoute.cs:111, and README:880 "only"). X459's I3 (Back may restore is-tapped) is a Note on 383.
    - X462's parked work: a Note on 191, superseded by PR 304, with no path or seat id.
  - Ticks I added inside "ticked" (Q-1): 456 (PR 302: N25 + Parser seam), 472 (PR 300: row form + U43) and 483 (PR 302: Security README :44-45). The gates' readers graded each as MET.

## Facts re-measured (instrument; drafter's)
- Records: CLARIFICATIONS 0f91cb8d8bc28004, 4474 lines, last `## C-393` at 4470, 206 non-ASCII. BACKLOG d3f98d66ed090da6, 4073 lines, highest item 501 (4049-4056), 276 ticked. RUNBOOK 5d122ca793533ead. These equal R457's STATUS "after" hashes. The prover r456_prove.py hash d930ee38674759b7 and r449_records.py hash 60e550f23b789615 are unchanged.
- Cards by `decision_queue.sh show <id>` (2 calls, scratch files, id filter 1 each):
  - timeout: ruled a, ruled_ts 13:43:54.515933, delivered_artefact = X464 STATUS.
  - Sunday: ruled b, ruled_ts 13:43:51.064453.
  - The label and detail spans the kit quotes each count 1 in their print. Neither print shows a typed note.
- X464 STATUS last line: `DONE B3047A-X464: BEFORE 180 AFTER 300 | requests 7 | signed out | UNDO --from 300 --to 180`. BEFORE was read at 13:56:18 and AFTER at 13:56:32. The field's range is 10-300 (RELAYED).
- Code spans: 38 probes, each read at its line by raw GET at b5569e92 (the drafter's proof.py). 34 are found once in their file. 4 are line-only: PanelStyle.cs:489 (2 in file), ActionEndpointTests.cs:677 (3 in file; lines 439, 646, 677), CloudIppClient.cs:132 and PanelAssets.cs:52. Step 3 names the two that are cited by line.
- Verdict spans: 16 quoted spans, each count 1 in its verdict file. Two of X459-A's first-choice spans wrapped across lines and counted 0, so they were reworded (m1 shortened; m2 paraphrased and marked as this pass's paraphrase).
- Every `"..."` span in A3 matches a proved code or verdict span (0 unproved).
- Scan on A1 (with sample times and notes) and on A3:
  - Rules: FORBID of r449 lines 27-29, the name pattern and the id pattern `b30nn|r45n|x4nn`.
  - Hits: A1 has 2 ALLOW hits (the two weekday option texts, verbatim) and 0 others. A3 has 0.
  - Controls `_by_Kam_`, `X466`, `R458` and "on Sunday at" all fire. Bytes are ASCII 32-126 and LF only: A1 1854 B, A3 16064 B.
- Simulated on scratch copies with a byte copy of r456_prove.py:
  - BACKLOG before -> ticks-only CHANGED 3651,3798,3892: PASS (6 B added).
  - ticks-only -> after CHANGED `-`: PASS. After = 4127 lines, 54 inserted, 279 ticked.
  - CLARIFICATIONS before -> after with the two ALLOWs: PASS (1855 B added, 4486 lines). Without the ALLOWs: FAIL on Sunday x2, so the control fires.
- PRIOR WORK: `pull request 304`, `N01 to N24`, `The one exception`, `form attribute`, `mDual`, `is-tapped`, `12.45pm`, `r458`, `b3050` give 0 in BACKLOG and CLARIFICATIONS (r458/b3050 also 0 in RUNBOOK and history.md). Controls: `pull request 299` B 6. `AllowAutoRedirect` B 1 (line 1342, item 153's search note, another subject). `one release form` B 2 (Notes on 303 of 12-05/12-06, the old form, not the stale-text defect).

## Chain inputs (each made by an earlier step or present at BASE)
| Step | Inputs | Made by |
|---|---|---|
| 0 | kit, Stamp, R457 STATUS, X464 STATUS | BASE / Tuesday |
| 1 | records files, GET | BASE |
| 2 | `.tools/*/gate/owned_*.txt` | BASE (whatever exists) |
| 3 | raw GETs at `<M>`, verdict files in `<V>`, S1 | BASE / Stamp |
| 4a | before-copy, A1, S1 values, prover copy | Steps 0-3 |
| 4b | before-copy, A3, prover copy | Steps 0-3 |
| 5-6 | outputs of 4a/4b | Step 4 |

## D-decisions (drafter's)
- D1: Part A only; no census. The commission names three item groups, so the kit stays LIGHT.
- D2: I wrote new items for the Minors and did not add Notes to old items where none fits (the redirect, the comment overstatements, the stale texts, the double tap, the count and seam gap, the README log lines). Where an old item is the natural home (249, 383, 191), I used a Note.
- D3: C-394 quotes the option detail and C-395 the option label. Both carry the weekday verbatim, so the kit has two named ALLOW spans (R457 had one). Q-2 b drops one.
- D4: Times and notes stay as placeholders for S1. The drafter did not run `kam_msgs.sh`, because it reads the hosted live board over HTTP and DRAFTER_RULES fence 4 forbids that. The card ruled_ts values are in the kit as MEASURED reference only.
- D5: The partition list is built from whatever owned files exist at Step 2, with no fixed count, because no lane beside it was launched at drafting. Its only STOP is a records path.
- D6: 505's and 504's fix shapes and 503's are marked "this pass's reading", not the readers' words.

## Q for Tuesday (each with a default)
- Q-A: The ticks of 456, 472 and 483 go beyond the commission's three named groups. Default: tick (kit Q-1 a). The alternative is Notes only (Q-1 b).
- Q-B: The timeout tap's time. The card's ruled_ts is 13:43:54. Your pickup DELTA 2562/2558 says "13:43:29", and the commission says "13:43". Default: S1 prints the board row from `kam_msgs.sh` and the kit uses it (kit Q-5 a).
- Q-C: Two weekday ALLOWs in C-394/C-395. Default: keep both (kit Q-2 a).
- Q-D: The heavy lanes cite lines at b5569e92 that X455 (PH) will later change (PanelAssets.cs, Server README). Default: the records cite `<M>` and stay true as history. No action.

## UNMEASURED
- The board rows for the two taps (times and any typed note), which S1 supplies.
- Whether the printer honours the form attribute (505), and whether Back restores is-tapped (383 Note). These are device points and are recorded as UNMEASURED.
- No test, build or render by the drafter. Every test figure in the texts is RELAYED from the gates.

## Outside the fences (disclosure)
- The kit file was written by a python `os.replace` from proven scratch blocks, not with the Write tool, so that the frozen blocks are byte-identical to what was scanned and proved. The `.measured` and this report were written with the Write tool. `stamp_check.py --init` wrote the sidecar skeleton.
- Read only toward OXPd_2: `gh api -X GET` (contents raw, commits, pulls), cat/sed/grep of records, the X464, R457 and X462 STATUS/HANDOVER files, and `ls` of `.tools`. Scratch copies of the BACKLOG, CLARIFICATIONS and the prover went to my scratchpad only. No git verb in the project and no write there.
- `decision_queue.sh show` was run twice (the two exact ids). No `list`. `kam_msgs.sh` was not run.
- Read NEXT-PICKUP-TUESDAY.md lines 75-115 for DELTA 2554 item 4 and later deltas. No other Tuesday brain file was read.

DRAFTER B3050C: DONE
