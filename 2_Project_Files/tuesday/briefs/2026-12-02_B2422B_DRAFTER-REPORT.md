STARTABLE: YES

# B2422B DRAFTER REPORT: seat R378, OXPd records pass for pull requests 118 to 121 plus the owed item 247 evidence

Drafted by the in-session read-only drafter for commission B2422, lane B, on 2026-12-02 from 07:17:52 to about 07:33 AEDT.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2422B_SEAT-R378_oxpd2-records-118-121.md` (364 lines).
Sidecar: `<kit>.measured` (154 claims, filled). `stamp_check.py <kit>` rc 0 at 07:31:46.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s358/d2422B/`. It holds the gh answers, the three job logs, the raw files at the four squashes, `dry.py`, `measure.py` and the dry builds of the three record files.

## BLUF
- The kit records pull requests 118 to 121 in R375's form, with R376's ANSWER-1 folded in: the PRIOR WORK check uses each whole filled text, never a 60-character prefix.
- It writes four C-entries (C-186 to C-189 expected, read by the seat at Step 2).
- It adds four new owed items (263 to 266 expected), one per landing, each holding its review's open points.
- It ticks NO item. THE TICK RULE reads NO TICK for 212, 252, 254, 255, 257 and 258. No candidate item's own text names any of these landings as its close.
- It adds four note lines, under 252, 254, 255 and 257.
- It adds ONE evidence line under 247. That line holds main fdba40d7's two hosted stalls (P22 in attempt 1, N06 row `nosecret` in attempt 2) and the local N19 row `twoheaders` from the build lane's STATUS, section `## 247`.
- PR 120's P16 stall is already in R376's line (BACKLOG line 1870), so this kit does not write it again.
- It writes one history entry and makes no Jira call.
- The dry build in scratch is clean:
  - the project's own `scan_record` finds 0 problems, and every control fired;
  - P-T has 0 hits;
  - the proofs by position hold for all three files.

## FACTS RE-MEASURED (instrument, and control where one applies)
- **Main:** origin main is `fdba40d7811ac911dcfb7a8e3bc0e65a2b1a5896`, with 0 open pull requests (`gh api -X GET commits/main` and `pulls?state=open`, at 07:18 and again at 07:31). `compare/ccaa11e2...main` reads ahead 4, behind 0: 3df3e75b, f2e1f0cc, 3c9c112f, fdba40d7. Open code-scanning alerts: 0.
- **The four landings** (`pulls/<n>`, `/files`, `/commits`, `commits/<sha>`): each is one commit, squashed with one parent. The merged times, trees, paths and line counts are as THE LANDING FACTS print.
- **PR 120's head is not rebased over PR 119.** Its commit aadd8a66 has parent 3df3e75b. The two pull requests' path sets share nothing.
- **Hosted checks:**
  - At each squash, check-runs read 7 of 7 `completed`/`success` (latest attempt).
  - The push-run attempts are 1, 1, 1 and 3; fdba40d7's is run 46732453576.
  - Each branch head reads 12 of 12 success, CodeQL included.
- **The job logs** (`--allow-escape-sequences`, ANSI stripped, lines counted case-exact):
  - Job 142947234875 failed on P22 and job 142951235991 failed on N06 `nosecret`.
  - Each of those two logs reads: `CELL-WATCH:` 1, `| step start | sync | 45 s |` 1, the futex wait line 1, `inotify 0 fds, limits 128 instances 64097 watches` 1, `.NET File Watch` 0, `Console logger x3` 1, `HOST-CENSUS:` 2, `total: 3978` 1, `failed: 1` 1.
  - Job 142955621314 reads `total: 3978` 2, `failed: 0` 1 and `CELL-WATCH:` 0.
  - Control: `Running tests from` reads 30 in all three logs.
- **Record files:** live sha256 values equal R376's manifest lines (BACKLOG `f7127c85`, history `74475cef`, CLARIFICATIONS `250a89db`). C headings run 1 to 185 with no gap. Owed items run 1 to 262, with 99 `[x]`. The anchor is at line 1981, and R376's heading is at line 3 of history.
- **PRIOR WORK census** (python re over the three files):
  - The new shas, branches and job ids, and the names P22, N06, `PanelSignOutDeviceTests`, `PanelSessionEnder`, `twoheaders` and CD13, read 0 everywhere.
  - The pattern `pull request 118` to `121` reads 0, 1 and 3 lines in CLARIFICATIONS, BACKLOG and history. All of those lines are R376's.
  - Control: `pull requests 115` to `117` reads 3, 20 and 3 lines.
- **P-C:** 22 of 22 pointer lines read as the kit prints. Each was read with `gh api -X GET` (raw) at its squash, and each literal occurs once in its file.
- **THE TICK RULE literals:** every point literal reads 1 in its block, and `stays open until` reads 0 in 252, 254, 255 and 257. Item 212's own close clause reads 1. The review literals read 1 each.
- **SOURCES:** 18 rows hashed with `shasum -a 256`.

## CHAIN INPUTS (each input exists at BASE or comes from an earlier step)

| Step | Inputs | Where they come from |
|---|---|---|
| Step 0 | the kit, the record files, the scanner | BASE |
| Step 1 | scratch copies | Step 0 |
| Step 2 | the SOURCES, the live files and GitHub | BASE |
| Step 3 | the fills | Step 2 `facts/fills.json` |
| Step 3 | the scanner copy | Step 0 |
| Step 3 | the frozen texts | the kit |
| Step 4 | the dry texts | Step 3 |
| Step 4 | the before-copies | Step 0 |
| Step 5 | the written files | Step 4 |

## D-DECISIONS (the drafter's)
- **D1. No tick.** The commission's property is "ticked only if their own text makes that landing the close". Every block predates the landings. None holds a close clause these landings meet. 212's clause (the row approved or the rule changed) is not met, because PR 118 changes no code line.
- **D2. Four notes in place of ticks.** The notes go under 254, 257, 255 and 252: the points that PRs 118, 119, 120 and 121 answer by their reviews' reading.
- **D3. The 247 line excludes P16.** R376 wrote it at line 1870. P-X makes the seat confirm R376's line by `graph409` and `PanelCellTests.P16`.
- **D4. Hosted checks are frozen text, not fills.** Every job had finished. P-K becomes a STOP check.
- **D5. B2417 F1 is bound.** The lane's wrong sentence is not restated (`either comparison`, `discriminating` and `would open a new state` each read 0). C-L120 and BL-L120 say only that the sentence is wrong by the review and is not carried.
- **D6. B2421 INFO 6** (the local N19 red) is written as 247 evidence and named from BL-L121. LOW 1 and INFO 2 to 5 become BL-L121's points (1) to (5).
- **D7. The predecessor is R376 for the files; the C-base and owed base are R375's.** R376's manifest has no C-number and no new-owed line, and P-0 checks both manifests.
- **D8.** `X18` is added to P-T's banned seat words, because seat X181 is live in lane A.

## Q-QUESTIONS FOR TUESDAY (each default is assumed in the kit)
- **Q-A (the ticks):** none, as D1. Default: as written. Alternative: rule 254 or 257 closed. That means a re-draft, with its note turned into a `Closed:` line.
- **Q-B (item 212):** no line. PR 118's C-entry and item say only that it stays open. Default: as written.
- **Q-C (Jira):** none. Default: as written.
- **Q-D (sequencing with seat X181):** lane A is a build seat, not a records seat, so it is no bar under REFUSE 5. Default: launch when no other `OXPd2-R` pane runs. None was running at 07:22.

## UNMEASURED
- The seat's own model id and launch path (the launch line was NOT run).
- `fleet/specs/model-routing.md` has no records-pass row beyond line 18's Opus override.
- The decision store and the board were not read. RULINGS-NEW is Tuesday's slot.
- No CodeQL alert detail was read; only the count of 0.
- The lane STATUS (row 18) was read only for the P-R literals and its `## 247` section.

## OUTSIDE THE FENCES (disclosure)
- None was crossed.
- The project folder was not searched recursively. Named files were read, plus one `ls -d .tools/*r37*` and one `ls` of `1_Project_Definition/Briefs/`.
- GitHub was used by `gh api -X GET` only, under the project's `GH_CONFIG_DIR`, with no token printed.
- One copy of the project scanner was made into scratch with `cat`, verified with `cmp` (sha256 `5e766b28`). It was imported, never run as a program.
- No `cd` was used, and nothing was deleted.
- Writes outside scratch: the kit, its `.measured` sidecar (created with `--init`, then overwritten by `measure.py`) and this report.
- One Bash call was refused by the hook (an unquoted `====` separator) before it ran.
