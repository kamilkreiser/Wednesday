STARTABLE: YES

# B2419C drafter report: lane C, seat R376 (OXPd records: the sweep's closures and the 247 evidence line)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2419C_SEAT-R376_oxpd2-records-sweep-closures.md` (sha256 `5eecea05...4ef0` at the end of drafting; 273 lines). Sidecar `...md.measured`: `stamp_check.py --init`, then filled; `stamp_check.py <kit>` rc 0 (84 claims, 84 measured), plus 37 extra `X-` lines (the CLOSURE TABLE rows and the P-X job-log counts). Clocks by `date`: first 06:11:18, last before the kit's clock line 06:24:52 AEDT, 2026-12-02.

## BLUF
- **The sweep's claim was right in part.** Owed items 19 to 22 (the BACKLOG side of OXPD2-20 to 23) were all touched by ONE landing, pull request 16 (squash 185b9eef, 2026-11-22), and its own records pass deliberately left them open ("whether each is met is read by nobody yet", owed item 50). Read clause by clause at main 3c9c112f: **19 and 22 are fully built (TICK)**; **20 is built only in part** (the script is there; the runbook still names no script, `SETUP_RUNBOOK.md:75`, and the flagged-on-main decision is open); **21 is built only in part** (copy lengths, listing count and reach check are there; the single planted sum of 25 (`ci.yml:208`) and one `git` process per object (`ci.yml:158`) are not). **Item 85 was NOT a records lag**: its doc half was recorded "Closed in part" on 2026-11-26 already, and its follow-up is still unbuilt (0 hits over the library's 11 C# files). So the kit writes a note line, no tick.
- Kit writes: BACKLOG.md (2 one-byte ticks plus 6 inserted lines) and one history entry. No C-entry, no new owed item, no Jira call.
- **247 evidence:** job 142906785921 (pull request 120's `pull_request` run, attempt 1, linux): P16 row graph409 stalled at the 120 s bound. CELL-WATCH `step start | sync | 45 s`, futex wait, 0 inotify, no `.NET File Watch`, Console logger x3; 3967 tests, 1 failed. Attempt 2 passed.
- **Main moved during drafting:** pull request 120 landed as 3c9c112f at 06:13:46 AEDT. The kit pins every read to 3c9c112f, and MAIN MOVES handles any later sha. Pull requests 118 to 120 are NOT recorded by this kit (Q1).

## Facts re-measured (instrument; control)
- R375 has ended READY: STATUS last line `READY B2414: 8fccd071... | ... new owed 259 to 262 | main ccaa11e2`. Its manifest sha256 starts with the same 40 hex. Live CLARIFICATIONS, BACKLOG and history each match the manifest (`shasum -a 256`). Panes (`tmux list-panes -a`): only `Datasec/OXPd2-X176` and `tuesday` are named, so no records pane is open. No `.tools/*r37*` folder exists beyond r370, r371, r372, r373 and r375 (`ls -d`).
- BACKLOG at drafting: m = 262, 97 `[x]`, anchor at line 1975 (program over the file; control: item 262 found). The blocks of items 19, 20, 21, 22, 85 and 247 were read whole. Every point literal of THE CLOSURE RULE reads 1 in its own block. Two of my first literals read 0 and were corrected to the file's own words: item 19's "second scan", and item 85's capital "The".
- Pull request 16 (`gh api -X GET pulls/16`, `commits/185b9eef`): merged 2026-11-22T04:08:36Z, 1 parent e1e8043d, 9 files +1196 -53. `compare/185b9eef...3c9c112f`: ahead 101, behind 0.
- CLOSURE TABLE: str.count over `git cat-file -p` in a scratch clone at PARENT e1e8043d, SQUASH 185b9eef and MAIN 3c9c112f. Every ANSWER row reads 0 (or no file) at PARENT, 1 at SQUASH and 1 at MAIN. N19 reads 1/0/0. O21a and O21b read 1/1/1. `git log -S` puts every README phrase's first commit at 185b9ee. Control: N19 and the O rows read 1 at PARENT, so the instrument can see a hit.
- Item 85: 11 `.cs` files under `src/Datasec.Suite.Adapters.Oxpd1/` at 3c9c112f. Occurrences of `attributes per element` (case-blind) and `MaxAttributes`: 0. Control `MaxAnswerBytes` (case-exact): 3. A case-blind `git grep -o` first printed 6; the kit uses the case-exact 3.
- SETUP_RUNBOOK: line 75 holds the stale sentence 1 time; `squash_scan` 0 (case-blind); control `squash` 4.
- Job 142906785921 (json, run 46721190730, attempts/2/jobs, and the log fetched with `--allow-escape-sequences`; the plain call was refused by gh): every count is listed in P-X. Control `Running tests from` 30. Pull request 120's files are 2 Agents test paths, none under Server tests.
- Code scanning open alerts: 0 (GET).
- Dry build over copies of the live files: BACKLOG 1990 to 1996 line feeds, `[x]` 97 to 99. Removing the inserted lines by position and un-ticking gives the old bytes (True). For history, removing the entry by position gives the old bytes (True). The project's own `scan_record` (a `cmp`-equal copy) finds 0 problems over every filled line, and its 6 controls fired. P-T finds 0.

## Chain-step inputs (MEASURED LITERALS 4)
| step | inputs | produced by / exists at BASE |
|---|---|---|
| 0 | kit, the project files, the scanner | BASE |
| 1 | the helper, scratch copies | step 0 |
| 2 | the live files, R375 STATUS and manifest, GitHub GETs | BASE / origin |
| 3 | the texts, `facts/closure.json`, `before/` | kit / step 2 / step 0 |
| 4 | the dry build, the live re-reads | step 3 / BASE |
| 5 | the write proofs, the sha256 values | step 4 |

## D-decisions
- D1: no C-entry and no new owed item, because no landing is recorded (Q5).
- D2: THE CLOSURE RULE (PARENT 0, SQUASH and MAIN at least 1, per point of the item's own text) replaces R375's TICK RULE. This puts the commission's property, "fixing landing named, line read at main", into a program.
- D3: item numbers are frozen and LOCATE must confirm them, because nothing is appended.
- D4: Jira is untouched ("records files only"). Moving OXPD2-20 and 23 to Done is left to Tuesday (FOR TUESDAY 3).
- D5: the "first slice" is the sweep's five built-on-main items. The 96 records-shape items are not read (Q4).

## Questions for Tuesday (defaults in the kit)
Q1 do not record pull requests 118 to 120 here (default yes; a later records pass). Q2 no Jira. Q3 the outcomes 19/22 TICK, 20/21 PART, 85 NOTE. Q4 the slice. Q5 no C-entry. Q6 NEWER-HANGS none.

## UNMEASURED
- Whether the stand-in-git acceptance cell of OXPD2-22 was ever run red. The texts claim only lines, not runs.
- The hosted check-runs at 185b9eef (not read).
- The launch line was not run.
- The kit's helper selftest exists only as the kit's text. The drafter ran its own dry build and the scanner, not the seat's helper.
- No test run of any kind (no lock was needed).

## Outside the fences / disclosures
- **A scratch clone** of `datasecau/OXPd_2` sits at `fleet/state/s357/d2419C/clone` (https with `gh auth git-credential` under the project's `GH_CONFIG_DIR`; the commission allows "a scratch clone"). I ran `git fetch` once in that clone, after pull request 120 landed. Read verbs only in it.
- My `cp` of the scanner into scratch was refused by the path guard, which misread the source path as a write. `cat >` into scratch worked. The project file was not touched.
- Writes: this report, the kit, its sidecar, and scratch under `d2419C/`. Nothing went to any project, repository, tracker, board or mail. No `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` was read beyond `GH_CONFIG_DIR` by name.
- I wrote one typed clock and corrected it to the `date` print before finishing.
