STARTABLE: yes — C295 (the corrected JT-4) and the JT-2 create can run now; C296 (JT-1) and the RD-1064 move are gated on pull request 296 being MERGED at the seat's GET (OPEN at 20:17:00, head c97d77a3, its build in_progress) and HOLD cleanly if it is not; never run beside a seat R399 pane (each kit's REFUSE 6 refuses the other).

# B2589B DRAFTER REPORT (lane B, seat R402, NexusAI RD-1064 records)

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2589B_SEAT-R402_nexusai-rd1064-records-prs-295-296.md`, **43632 bytes** (`wc -c`), 12 four-underscore lines (11 slots + READ-WHOLE last line), last line `READ-WHOLE-BY-TUESDAY: ____`.
- **Sidecar:** `.measured` beside it: 53 claims, 53 measured; `stamp_check.py <kit>` exit 0 (run alone).
- **Seat reading total: about 80 kB** (`wc -c`): kit 43.6; B2577 VERDICT 11.6; post2411.py lines 86-328 13.0; payload_M.json + payload_comment_1004.json 8.4; B2578 STATUS excerpts (lines 1-12, 380-391, 862) 3.7. B2581E (65 kB) is named as form but the kit tells the seat NOT to read it whole (only the section it is silent on). The work is 3 writes + 1 move, much lighter than R398's.
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s385/d2589B/`.

## BLUF
One key written (RD-1064, at most two comments and one move) and one create. Order: C295, then NEW, then C296, then MOVE. Each has its own slot, and every default is NONE or DRY.
- **C295** is B2571's JT-4, corrected per gate B2577:
  - F2: "the last one" is gone, and a sentence now says 295 does not finish RD-1064, naming F1's user-table lines at 5ae33fff.
  - F5: all three cartridge tables are named.
  - Its slots are filled from GitHub: 295, 5ae33fff, 0ea115aa, 6954/453.
- **NEW** is B2578's JT-2, with two wording changes (Q-3) and a marker paragraph.
- **C296** is B2578's JT-1 byte for byte. Its six slots are filled at the seat's run, and the merge sha comes from GET. It STOPS or HOLDS if 296 is not merged or if its head is not c97d77a3.

## Facts re-measured (drafter, 20:15:42 to 20:25:21 AEDT)
- **GitHub** (`gh api -X GET`, NexusAI GH_CONFIG_DIR):
  - main = 5ae33fff (PR 295's merge; parents 5ab8cec8, 0ea115aa).
  - PR 295: merged 05:01:55Z; 2 commits, 3 files, +15 -3.
  - PR 296: OPEN, head c97d77a3, base 5ae33fff; 2 commits, 3 files, +218 -21.
  - Check-runs on 0ea115aa: 8, all success, CodeQL and build among them.
  - Check-runs on 5ae33fff: 6 success, and Deploy demo build and deploy skipped (run 47270841619 skipped).
  - Check-runs on c97d77a3: 7 success, build in_progress.
  - Build logs 144815327491 and 144832763006: each reads 6954/6954 tests and 453/453 suites, with 453 Z PASS lines and 0 Z FAIL lines.
- **Raw files:**
  - rd1064-a has 13 indented cells at 5ae33fff and 38 at c97d77a3; the column-1 count is 0 in both.
  - The counts file reads 6954/453 at 5ae33fff and 6979/453 at c97d77a3.
  - index.js differs by 19 lines changed, with no line shift.
- **Evidence:** 31 pointers, 31 PASS. The planted control (E16 at line 6737) reads DIFF.
- **Jira:**
  - RD-1064 at 20:16:22: To Do, 0 comments, 0 links, Low, labels qa-gate-finding, records-pass-1130, security.
  - RD-1064's transitions include ('31','In Review','Testing') and ('41','Done','Done').
  - Board search: 26 rows. All three markers read 0. `updated >= 2026-12-04` reads 0, so R399 has posted nothing yet. Controls fired.
- **Prior work:** nothing has been posted for 295 or 296, and JT-2 has not been filed. No comment on RD-1064, no matching summary, no key above RD-1079.
- **Scanners:**
  - scanlib1114 copy (sha256 8b505e226be3ec38, equal to B2578's copy): controls ok True.
  - scan1947 (3707dc37c4795fbf): selftest 67 ok.
  - Both read 0 hits over the 13 posted forms. These were run with the project's files, not a list of my own.

## Sources of every frozen sentence (records-lane rule)
- **T4-P1 (C295):**
  - The text is B2571 kit line 124; I checked by `diff` that it equals `s376/d2571/jira/JT-4_RD-1064.txt`.
  - The parts on PR 294 are kept as written; gate B2577 item 5 says they agree.
  - My corrections come from B2577 F2 (line 68, with the suggested wording at line 73), F1 (line 58, and "RD-1064 should not be closed on this PR" at line 66) and F5 (line 83). The lines are E01-E14 at 5ae33fff.
  - The figures 6954/453 come from B2577 item 4 and the Build logs; "hosted build and CodeQL passed" comes from 0ea115aa's check-runs.
- **T2-* (NEW):** `s379/d2578/jira/JT-2_NEW-job-table-text.txt`. The probe sentence is RELAYED from B2578 STATUS line 382 (C-3). The lines are E15-E22.
- **T1-P1 (C296):** `s379/d2578/jira/JT-1_RD-1064.v3.txt`, unchanged.
  - The claims come from B2578 STATUS BLUF (lines 7-11) and FR-1 to FR-3 (lines 385-389), RELAYED.
  - "38 cells" was measured. 6979/453 is at STATUS line 342. The lines are E23-E31 at c97d77a3.
- **Markers:** `LAND-295-1064-04DEC`, `DSJOBTEXT-296-04DEC`, `LAND-296-1064-04DEC`. I added each as its own paragraph, so the bodies stay byte-exact.

## Q-questions (each with my default)
- **Q-1 Move target.** The commission says Done. NexusAI CLAUDE.md line 302 says a code change goes to Testing, and a person then moves it to Release Ready. **Default: TESTING** (slot MOVE-1064). DONE also requires Q-2.
- **Q-2 Done before the G1 on 296?** Kit B2578 names a G1 gate after landing, and no gate on 296 exists yet. **Default: DONE is allowed only when slot GATE-296 names a VERDICT whose last line is `GATE B<n>-N219: GO[ WITH FINDINGS] @ c97d77a`.** Otherwise the move holds.
- **Q-3 JT-2 wording.**
  - The as-given body quotes `<td>${j.sizeDisplay}</td>` and `<td>${j.mode}</td>`. scan1947 (the project's newer jira scanner) reads 2 dollar hits on it, while scanlib1114 reads 0.
  - **Default:** post the worded form ("Line 6736 writes j.sizeDisplay into a td cell of the template." and the same for 6738). Every other byte is Tuesday's.
  - Alternative: the as-given form, if Tuesday wants only the commission's scanner to bind. That needs a kit amend.
- **Q-4 Create fields.** **Default:** Bug, Low, labels qa-gate-finding, records-pass-<MMDD>, security, and no link. This is the form of RD-1075 (B2433 NEW-M), and Low is RD-1064's own priority.
- **Q-5 RD-1014 overlap.** RD-1014 (values from outside written as HTML) could be read as covering these writes. Its 2026-12-02 note leaves open only first-run-setup.js, settings.js and index.js's chat functions. **Default: file the new key, as Tuesday ruled at Q-13**, and do not comment on RD-1014.
- **Q-6 Link.** The project rule (CLAUDE.md "While working") wants a new ticket linked to the current one. The commission lists no link. **Default: no link**, which keeps the closed list. A later pass can add "Relates to RD-1064".
- **Q-7 Short shas.** scan1947 reads a 40-hex sha that holds b plus four digits as a B-number. It fired on the full 5ab8cec8 and 0ea115aa shas. **Default:** every sha in a text is 8 hex, including JT-1's [MERGE COMMIT SHA] and [HEAD SHA]. If the 8-hex merge prefix of 296 itself trips the scanner, C296 HOLDS and the seat asks.
- **Q-8 Sequencing.** R399 (B2581E) and R402 refuse each other (REFUSE 6). **Default:** run R402 after R399's pane closes, and after 296 merges. If 296 has not merged, R402 can run C295 and NEW now, and a later small pass does C296 and the move.

## Inputs per step (each made earlier or present at BASE)
| step | inputs | from |
|---|---|---|
| 0 | kit, scanlib1114 source, scan1947 | BASE (session-tools/b1375, .tools/b2529c) |
| 1 | GitHub reads, raw at 5ae33fff, Build logs, RD-1064 comments, B2577 VERDICT | BASE |
| 2 | terms.txt, search.out (drafter's) | BASE (s385/d2589B) |
| 3 | the Step-0 kit copy and both scanner copies | Step 0 |
| 4 | the payloads (Step 3), the check reads (Step 1), the created key (NEW, earlier in Step 4), pulls/296 + raw at M (GET in Step 4) | Steps 1, 3, 4 |
| 5 | the snapshots taken before the first write (Step 4) | Step 4 |

## UNMEASURED
- PR 296's merge commit and its Build log. The 6979/453 on the hosted Build is PREDICTED; any other value STOPS.
- The tree of 296's merge if main moves first.
- Whether a G1 on 296 will exist.
- Jira create metadata. I did not GET createmeta; the field set is the one B2433 created RD-1075 with.
- The selftest helper. The seat writes it; I did not.
- The probe in JT-2. It is RELAYED; I did not re-run it.

## Outside the fences
None. I wrote only the kit, its sidecar, this report, and scratch under s385/d2589B. I did no Jira write, no GitHub write, no mail, no board post, no write in NexusAI, and no card read.
