STARTABLE: YES (lane E, seat R399, sweep lane NR1; kit `2026-12-04_B2581E_SEAT-R399_nexusai-records-prs-287-292-293-294.md`; stamp_check rc=0, 64 claims, 64 measured)

# B2581E DRAFTER REPORT (re-commissioned drafter, Opus; read-only)

## BLUF
- Eight RD keys, all To Do at drafting, all built on main by four merged pull requests: RD-1078 (PR 287, `d7105916`), RD-1076 and RD-1079 (PR 292, `cf387a78`), RD-1071 (PR 293, `57d04a6a`), RD-1075, RD-1065 and RD-1060 (PR 294, `5ab8cec8` = main). RD-1073 already had its PR 290 landing note (`41641`) and its move was held for the new-link shape, which PR 292 has now built.
- The kit freezes 24 texts: one comment of three paragraphs per key. Each BLUF carries a `<<STATE-n>>` fill-in, MOVE or HELD form. The scanner copy (`scan1947.py`, sha256 `3707dc37c4795fbf`, the project's own file) reads 0 hits over all 32 forms. A move per key is gated by its own slot.
- The drafter proposes MOVE to Testing for 7 keys and NONE for RD-1079, because gate B2550 F-4 says old-form entries stay open (Q-3).
- No create, no link, no records file and no RD-1064, RD-1062 or RD-1069 write.
- NEEDS KAM: none.

## Facts re-measured (instruments; drafting window 15:56:40 to 16:07:28 AEDT by `date`)
- Commission note: the launch message moved scratch to `fleet/state/s379/d2581E/`. Everything there was re-measured. The s378 scratch was used only to orient; none of it is an input.
- GitHub, by `gh api -X GET` under the NexusAI `GH_CONFIG_DIR`:
  - main and the pulls: main `5ab8cec8`; pulls 287, 290, 292, 293, 294 merged as the kit's CHAIN table says; 295 open, head `0ea115aa`.
  - check-runs: 8 per merge commit. Deploy demo was skipped on all four merges.
  - Build logs, ANSI stripped, byte counts above 0: 6911/448, 6919/449 and 6953/453, each with 0 `Z FAIL ` lines. The `Z PASS ` counts of 448, 449 and 453 are the controls.
  - per-file PASS lines: every new test file appears at main; rd1073-a and rd1073-b both appear (count 2).
  - production audit: main's audit log reads passed with 0 FAIL lines. Its control, the d7105916 audit log, reads 1 FAIL line (tar).
  - alerts: Dependabot 0 open, 122 fixed; code scanning 22, 223, 7.
  - Actions variables: 0 in each of the three scopes.
- Jira, by `rd.py` (token read by name in-process): the 8 keys' status, comments, labels and links are as in BLUF (2) of the kit. Each key has 10 transitions, with exactly one `In Review -> Testing` (id 31). RD-99999999 returns 404 (control).
- Board search, `search.out`, 22 rows:
  - all 8 markers read 0, and 'pull request 292/293/294' read 0;
  - controls: docker 70, LAND-291-1077-03DEC 1, DSADV-287-02DEC 1;
  - key > RD-1079 reads 0.
- Code pointers: `evid.py` over `pointers.tsv` gives 36 PASS and 0 DIFF. The planted row E29 reads DIFF.
- Panes: no NexusAI pane (count 0; the control `tuesday` reads 1). N219's kit B2578 writes no Jira (its line 111).

## Sources of every frozen sentence
The kit's `## THE EVIDENCE` sentence table gives the proof of each sentence. It cites rows E01-E36 by `awk`, BLUF (1)/(2), and the RELAYED gate lines. In summary:
- **RD-1071:** E01-E05 and E35; B2564 items 1 and 4; B2423 F2, F3 and F5; rd1071 test lines 98 and 187.
- **RD-1075:** E06-E18; B2566 items 1 and 2, and F2.
- **RD-1065:** E19 and E20; B2566 item 2 and F3.
- **RD-1060:** E21 and E22; B2566 items 2 and 3, and F6.
- **RD-1076:** E26, E27, E29-E32 and E36; B2550 item 1, F-1, F-2 and F-3.
- **RD-1079:** E23-E25 and E28; rd1079 header line 17; B2550 items 1, 3, 4 and 5, and F-4.
- **RD-1073:** E33; comment 41641's quoted sentences (grep 1 each).
- **RD-1078:** E34; the lock parse; the two audit logs.

## Chain inputs (MEASURED LITERALS rule 4)
| Step | inputs | where they come from |
|---|---|---|
| Step 0 | the kit and the scanner | the project's `.tools/b2529c/scan1947.py` (exists at BASE) |
| Step 1 | GitHub/Jira reads, `pointers.tsv`, the verdicts | GET; the drafter's scratch (exists); Tuesday's briefs |
| Step 2 | `terms.txt` and `search.out` | the drafter's scratch |
| Step 3 | THE TEXTS from the Step-0 copy | Step 0 |
| Step 4 | payloads, the comment check, the DONE-WHEN READ | Steps 1 and 3 |
| Step 5 | the before snapshot | Step 4 (taken before the first write) |

## D-decisions (the drafter's)
- **D-1** Comment RD-1073 again, briefly, rather than leave it To Do. Its move was held only for the RD-1079 shape (B2465 STATUS line 44).
- **D-2** Every gate finding gets one destination (kit BLUF (4)). B2566 F1 and gate B2577 go to RD-1064's lane and are not in this kit.
- **D-3** The texts avoid two-digit cell names (for example W01) because the scanner reads them as seat codes. They never quote the VERDICT line, which holds a non-ASCII dash.

## Q-questions for Tuesday (each with a default)
- **Q-1** Model: Opus (the commission's line). Default: opus.
- **Q-2** Seat: R399. Default: R399.
- **Q-3** RD-1079 move. Default NONE: the comment says the shape is closed for new entries and open for old ones (B2550 F-4). Alternative: a later pass files a follow-on key for old-form entries, then moves RD-1079.
- **Q-4** RD-1076 move with B2550 F-1 and F-2 (test gaps: no cell decides either comparison of the confirm step, and the copy-loop note has no cell) named as limits. Default MOVE; no new key in this kit. A test-only follow-on is owed to a later build lane.
- **Q-5** B2566 F2's shapes, `first-run-setup.js` 4503 and 3380, are still raw. Default: they are named in C75-DETAIL and no key is created. Filing them is owed to the NL3-rest lane or a later records pass.
- **Q-6** Records files (HISTORY, CLARIFICATIONS, JIRA.md) for PRs 286-294. Default: owed to one later records-file pass, since the commission says JIRA WRITE only. The sweep's NR1 row listed these files.
- **Q-7** Launch: now (nothing to wait for). Default: now, through `launch_when_cool.sh`.

## UNMEASURED
- the compare-API ancestry clause, which was not run by the drafter (the parents chain was read instead);
- every red-first set and probe, which is RELAYED from gates B2550, B2564 and B2566 and was not run by the drafter;
- MD on ext4;
- the hosted runner's kernel;
- browsers;
- the seat's helper itself.

## Outside the fences (disclosure)
- I read the s378 d2581E scratch listings and five of its small files (`transitions.out`, `search.out`, `terms.txt`, `evidence.out`, `rd.py`, `evid.py`). `rd.py` was copied, with its path changed, as my Jira reader.
- That folder holds `_quarantine/CLARIFICATIONS.md` and `_quarantine/1_Project_Definition_CLARIFICATIONS.md`, 127 bytes each, written by the dead drafter at 15:47. I did not open them. `ls -la` shows NexusAI's `1_Project_Definition/CLARIFICATIONS.md` at 1120177 bytes, last modified 2 Dec 05:52. So the dead drafter did not change it today, judged by mtime only. A root `CLARIFICATIONS.md` does not exist.
- No write in NexusAI, GitHub or Jira. No card read. No jest or npm run.
