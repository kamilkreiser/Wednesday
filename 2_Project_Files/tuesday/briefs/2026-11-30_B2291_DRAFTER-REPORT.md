STARTABLE: NO (startable only after R346, the B2203 records kit for PRs 267 to 270, is refreshed, stamped, run and READY; Q-1 is STOP-CLASS)

# B2291 drafter report (section RN: the NexusAI records pass, seat R356, PRs 271 to 273 and the jest lock install)

Kit: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2291_SEAT-R356_nexusai-records-prs-271-273.md (130319 bytes, 15 unfilled slot lines, 0 non-ASCII bytes) and its .measured sidecar (160 claims, 160 measured; stamp_check.py rc 0). Scratch: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s345/d2291/ (raw/ holds every instrument output).

## BLUF
- **The project is recorded through PR 265, not through 270.** Measured 07:09 to 07:11: CLARIFICATIONS.md ends at section 118 / C-338 (PR 265; sha256 prefix 6e6fcbeb7d1f7638, 1031578 bytes, 3332 lines). HISTORY.md at main 11735f9b ends at PR 265's heading (line 10555; 10573 lines, prefix 7f30e517076f2c17). In Jira the newest records label is records-pass-1127 (RD-1049, RD-1050), and LAND-267-744-27NOV reads 0. **PRs 267 to 270 are landed and unrecorded.** Their kit B2203 (R346) was never stamped (17 unfilled lines) and never launched: there is no B2203 STATUS and no .tools/b2203.
- **This kit records 271, 272, 273 and the lock install (RD-1052 to RD-1056). It runs only after R346 ends READY** (slot PREDECESSOR, REFUSE 4 and 5). It writes 9 comments, up to 6 moves to Testing (RD-1038, RD-1046, RD-249, RD-1053, RD-1055, RD-1056, each behind its own slot) and at most 1 create, plus one section with 4 entries (numbers read at Step 3; expected 120 and C-343 to C-346 after R346, PREDICTED) and an optional history branch, which holds itself until R346's branch lands.
- **RD-1010 follow-ups:** candidate 1 (validateInput) gets a new ticket (duplicate search: 10 phrases, 83 hits, union 61, no holder). **Candidate 4 is not filed: RD-967 (To Do) already holds it** ("POST /api/setup/column-mapping is registered twice (the first answers)"). Candidates 2, 3 and 5 are held.
- **Texts:** 56 labelled lines (30 Jira, 13 entry, 13 history). I ran all of them through the project's own scanner copy (sha256 prefix 3707dc37c4795fbf, the bytes of .tools/b2131/scan1947.py) in real-form and HELD form: 112 scans, 0 problems, 12 controls fired. Every bracket prefix in the kit was re-hashed: 56 of 56 equal.

## Facts re-measured (instruments, all in raw/)
- GitHub (gh api -X GET, project GH_CONFIG_DIR): main 11735f9b, 0 open PRs. For PRs 271 to 273: merge shas, parents, heads, file statuses, commits (author equals committer on 9 of 9), merge tree equals head tree, check-runs (8, 8, 9: PR 273 includes a scheduled Gitleaks run), push runs, Deploy demo runs skipped with 0 pending deployments, variables 0, environments demo and dev (gh.out).
- Six Build job logs, read with --allow-escape-sequences. Each prints VERDICT: PASS (6659/422, 6668/424, 6720/425). FAIL 0 and EADDRINUSE 0 in every log, with a PASS-count control. The worker line reads 1/1, 0/1 and 0/1 (merge log/PR log) (logs.out).
- Code scanning: 22 open, 222 fixed, 7 dismissed. Analyses at each merge commit read 29/0/0. All 13 server.js alerts sit in PR 273's file, and none is on one of its 23 added lines (scan.out, p273.out).
- Pointers: 19 rows, the planted control empty. Lock lines: 9 rows (pointers.out, lockptr.out). Sources: 76 of 76 rows hit exactly one line (sources.out). Arithmetic: 41 rows OK, a failing control fired (arith.out). Cells: indented counts 4, 5, 4, 7 and 4 (rd1010 generates 52) (cells.out).
- Jira (GET, project reader): ticket states (tickets.out); 10 markers read 0, 2 controls read 1 (markers.out); RD-1038's transitions: id 31 "In Review" goes to Testing.
- Lock (read-only): live sha256 prefix 46ee8841, 572 lines; pre-copy present (52713e55); slots-jest absent (control: queue-jest present).
- Simulated append on a scratch copy of today's file: heading at 3334, entries at 3336 to 3347, prefix byte-equal, ASCII added (sim.out).

## D-decisions
- D1: Chain, not supersede. A combined 267-to-273 kit would be about 250 KB (B2203 alone is 280 KB). This kit follows the R354/R355 predecessor pattern.
- D2: Moves to Testing follow CLAUDE.md line 302. Every review records file proposed Done, and RD-249's left it to Tuesday.
- D3: RD-1052, RD-1054 and RD-1010 get comments only.
- D4: The 271 and 272 review candidates and the lock gate candidates are not ticketed. They are owed lines in the entries (the commission names RD-1010's candidates only).
- D5: The texts follow the file, not the FOR-RECORDS quotes. B2268 quoted the CSS rule without font-weight; the file holds it.
- D6: Tree id 5b241429 is never written, because the scanner fires on b2414. The rd436 file is named by its number, because its file name contains a banned word.

## Q-questions (each with a default)
- **Q-1 (STOP-CLASS): the 267-to-270 gap.** Default: Tuesday refreshes B2203 (main now 11735f9b, 3 PRs later; its INSTALL1052 fill-in will take its fallback form because the lock prefix is 46ee8841, not 52713e55), stamps it, runs R346, lands its history branch, then stamps this kit with PREDECESSOR filled. Alternative: a re-draft of one combined kit, which would be over the size cap.
- Q-2: Model. Default Sonnet (rows C7, C8, G3; the bytes are frozen, and I am an Opus drafter). The commission's "security-labelled keys are Opus" line reads as a rule for build seats. Answering opus changes only the word in the launch line.
- Q-3: Moves. Default MOVE for MOVE-271, MOVE-272, MOVE-249 and MOVE-LOCK. MOVE-249 moves RD-249 even though no real two-surface QA stand has run.
- Q-4: The candidates of 271 (4), 272 (6) and the lock gates (4+2). Default: owed in the entries, no tickets.
- Q-5: CREATE-273. Default NEW (the commission's word). RD-967 stands for candidate 4 and is never written.
- Q-6: Kit size. It is 130 KB against "about 120"; the frozen text bank alone is 48 KB. Default: accept it. A trim pass is possible, but every edit to the bank needs a re-hash.
- Q-7: Hard stop. Default: the stamp clock plus 5 hours.

## Chain-step inputs (MEASURED LITERALS rule 4)
| step | inputs | produced by |
|---|---|---|
| 0 | stamped kit; PREDECESSOR slot | Tuesday |
| 1 | the scanner copy; the kit's lists | the BASE file .tools/b2131/scan1947.py; this kit |
| 2 | the repo's config; the deploy key | BASE |
| 3 | R346's STATUS and section; Jira; GitHub; the lock | R346 (earlier), BASE |
| 4 | Step 3's reads; the Step 1 helpers | Steps 1 and 3 |
| 5 | Step 4's payloads; the created key | Steps 4 and 5a |
| 6 | Step 5's read-backs | Step 5 |
| 7 | entry-numbers.txt; R346's branch landed | Step 6; Tuesday |

## UNMEASURED
- The repo's local git identity prefix (be76c2c1 is RELAYED; git config is not a drafter read verb).
- R346's real section and C-numbers, and its creates.
- Whether R346's history branch lands before Step 7.
- The demo environment's protection rule (RELAYED from the reviews).
- Any check that has never run on a real output (HOLDS 3).

## Outside-the-fences disclosure
- I wrote the kit, its .measured, this report, and scratch under fleet/state/s345/d2291/.
- The .measured file was written by my program measure2291.py over stamp_check.py's own claim list. That is not the Write tool; it is my named output.
- I copied .tools/b2131/scan1947.py by a python read (one file, named by the form kit) and ran it.
- I read the NexusAI .env by name in-process for Jira GETs, and never printed it.
- I read session-tools/nexusai-lock.sh with shasum, wc and grep, and tested the lock base by [ -e ].
- I read the tmux pane list.
- I ran no lock, jest or npm. I used no cd and deleted nothing. I made no writes to Jira, GitHub, the project, cards or mail.
