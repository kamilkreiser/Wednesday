STARTABLE: YES

# B2376 DRAFTER REPORT: NexusAI records kit R367 (pull request 279, RD-1048) plus the RD-1014 first-run sites ticket

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2376_SEAT-R367_nexusai-records-279.md` (48 kB, 132 lines, ASCII, 12 four-underscore lines = 11 slots + last line). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2376/` (`texts2376.py` texts + scan, `mkkit2376.py` builds the kit, `jira_get.py`/`jira_show.py` GET readers, `alerts.tsv`, logs).

## Recorded through
Pull request 278 / C-351 / section 122 (CLARIFICATIONS 1099040 bytes, sha 8 `ac60f7e2`; HISTORY at main 10659 lines, sha 8 `18d65fa8`). 278 (history of 276, HISTORY.md +20) is recorded by its own content, stated in one sentence. Unrecorded: 279 only. Board highest RD-1069.

## Stamp slots (all left empty; proposed)
JIRA WRITE; MOVE-279 MOVE; CREATE-SITES NEW; LINK-1014 NONE (default; Tuesday's call, adds a `Relates` link); RECORDS WRITE; HISTORY WRITE; hard stop stamp + 2.5 h. Seat id R367 is my pick: Tuesday checks R366/R367 are free.

## Facts measured (01:20 to 01:35 AEDT)
- 279 merge `e2079d5d`, merged 2026-12-01 00:19:38 AEDT, head `e713ba1f`, 2 commits, 3 paths. Counts checked against `pulls/279/files`: 291+14+3 = 308 additions, 0+0+3 = 3 deletions, 8 test cells, 6798+8 = 6806, 429+1 = 430; merge tree = head tree `24f358af`; compare identical.
- Main Build run `46427274780` was in_progress at 01:21:37 and concluded **success** at 01:22:17 (6806/6806, 430 suites, 0 FAIL lines). 8 check-runs: 6 success, 2 skipped. Deploy demo run `46427274565` skipped, 0 pending, variables 0.
- Code scanning: 22 open / 222 fixed / 7 dismissed, none on added lines 21758 to 21771.
- RD-1048 To Do, 0 comments, transition 31 to Testing present. MOVE is lawful: the project's Done rule sends a code change to Testing and all four proposed acceptance points read met.
- Duplicate search: `showValidationDetails` 0, `renderDiagnosticSteps` 0, six more symbols 0, RD-1014 has 0 children and links; six first-run-script tickets read and none holds the eight sites. So the create stands (written as a create with a guard that turns it into a HOLD if a duplicate appears). All eight sites re-read at main `e2079d5d` with their functions; none moved.
- The sites ticket is Bug, Medium (216-character summary), not carrying B2370's false "none left" sentence; the entry says RD-1014 stays open.

## Text checks
22 text lines, brackets recomputed (22, 0 mismatches), scanner copy sha 8 `3707dc37` run over each in two forms (44 scans, 0 problems, no fill-ins left); controls fired.

## Not run
No kit step, no Jira write, no `git config`/identity read (the `be76c2c1` prefix is relayed from B2351), no tmux cockpit-name check of R367, no read of the decision store, org Actions variables (B2369 read 0). Comment ids and RD-1070 in the filled scan are placeholders. Deviations from B2351's form: kit refers to it for shared sections rather than copying them.

## Hand-offs for Tuesday
The RD-1014 branch (`b2354c`, head `873977c8`) now conflicts on the counts file with 279: it needs a main merge and regenerated counts (6822/431 per the review). Optional comment on RD-1014 is out of scope of this kit.

## Q
Q-1 Sonnet seat. Q-2 MOVE. Q-3 NEW. Q-4 LINK-1014 NONE. Q-5 records WRITE and history WRITE.
