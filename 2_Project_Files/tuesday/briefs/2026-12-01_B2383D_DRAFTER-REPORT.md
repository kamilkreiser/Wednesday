STARTABLE: YES

# B2383D DRAFTER REPORT: NexusAI records kit R369 (pull request 281, RD-1014) with the note that 280 landed the history of 279

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2383D_SEAT-R369_nexusai-records-281.md` (48.5 kB, 129 lines, ASCII, 10 four-underscore lines = 9 slots + last line) with sidecar `.measured` (stamp_check: 60 claims, 60 measured, 0 not). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2383D/` (`texts2383D.py` texts + scan, `mkkit2383D.py` builds the kit, `m281*.py` and `.out` the measurements). First clock 04:45:19, last 04:53 AEDT. Form: kit B2376 (which is B2351's form).

## Recorded through
Pull request 279 / C-352 / section 123 (CLARIFICATIONS 1103300 bytes, 3395 lines, sha16 `9bb491c14e71dee0`; HISTORY at main 10679 lines, sha16 `7372f2881eda392a`). Board highest RD-1070. Unrecorded by text: 281. Pull request 280 (`884a5fd0`, HISTORY.md +20, branch `records/b2376-history`) IS the history entry of 279: recorded by its own content, one sentence in the entry and the history, never repeated (as 278 was); counts for `pull request 280` and `884a5fd0` are 0 in both files.

## Slots proposed (all left empty)
JIRA WRITE; MOVE-281 NONE (and the kit's DONE-WHEN READ holds the move whatever the slot says: RD-1014's own acceptance clause 1 reads NOT MET, 15 of 15 listed lines still raw at main, program-printed); RECORDS WRITE; HISTORY WRITE; hard stop stamp + 2.5 h. No create, no link slots (RD-1070 already exists and is linked to RD-1014). Writes: 2 comments (RD-1070 then RD-1014), at most 1 move (expected none), one section (124 PREDICTED, C-353 PREDICTED), one history entry on `records/b2383d-history`.

## Facts measured (MEASURED-BY-DRAFTER, `gh api -X GET`, Jira GET, logs read with `--allow-escape-sequences`)
- 281: merge `96636801`, merged 2026-12-01 03:18:16 AEDT, head `2d45d871`, 4 commits, 4 paths 399/31 (368+3+27+1, 0+3+27+1), 16 test cells, 6806/430 to 6822/431. The merge tree is NOT the head tree: `compare 2d45d871...96636801` is exactly `HISTORY.md` +20 (pull request 280 landed between). Reviewed head `873977c8`: the three blobs (`435a8f24`, `f54d846d`, `17a3c332`) equal at reviewed head, landed head and merge commit; `compare 873977c8...2d45d871` lists exactly pull request 279's three paths. That is a delta read, not a second review.
- Hosted: 8 check-runs, 6 success and 2 skipped; Build merge run `46460336496` success, log `VERDICT: PASS` 6822/6822, 431 suites, 431 PASS lines, 0 FAIL; PR Build run `46449423350` same; Deploy demo run `46460336582` skipped, 0 pending, repo and `demo` environment variables 0, organization variables HTTP 403 (re-read 04:48).
- Code scanning: 22 open, 222 fixed, 7 dismissed, 0 created or fixed since 2026-11-22 13:00 UTC, 13 open in `backend/server.js`, 0 open in a file the PR changed; analyses 29 / 0 / 0.
- Jira: RD-1014 To Do, 4 comments, `Relates` RD-1070; RD-1070 To Do, 0 comments; markers 0; `records-pass-1201` 1.
- Review B2370 dispositions: F1 to RD-1070 (comment, no duplicate), F2 answered by the merge of main and regenerated counts, F3 named limit (403 re-read by the seat), F4 not in any text; Q3 apostrophe limit named.

## Text checks
21 text lines, brackets recomputed from the kit file (21, 0 mismatches, 0 duplicate labels), scanner copy sha16 `3707dc37c4795fbf` (equal on the project's `.tools/b2131/scan1947.py` and the drafter's copy) run over each in two forms (42 scans, 0 problems, no fill-ins left); controls fired (`the gate` jira, `Tuesday` and an at-sign entry). Cell names are described in words because F01 style tokens trip the seat-code rule.

## BASE-dependent facts the stamp must re-measure
Main `96636801d096601bfe665c1fb47db67c87ed9a0e`; open PRs 0; CLARIFICATIONS 1103300 bytes / section 123 / C-352; HISTORY 10679 lines; Build run `46460336496` success; Deploy demo run `46460336582` skipped; RD-1014 To Do with 4 comments; RD-1070 To Do with 0; markers `LAND-281-1014-01DEC` and `LAND-281-1070-01DEC` 0; `records/b2383` refs 0 (control `records/b2376` 1); no pane named NexusAI (panes `%0`, `%375`, `%376` at 04:50); no kit holds R369 (word scan: only the commission). The `check` of other panes is Tuesday's.

## Frozen sentences and their sources
Every number in the texts is in BLUF (1) to (4) with its instrument; landing line numbers of the 15 sites from `frs_main.js` (printed in `m281d.out`); review claims (28 lines, 31 writes, red-first 14 of 16, apostrophe limit, demo environment required reviewer) from `2026-11-30_B2370_verify/VERDICT.md` and `landing.txt`; the earlier-note facts (comments 41577 and 41591, the acceptance paragraph) from Jira GET of RD-1014. Placeholders to print by the seat: comment ids (41800, 41801 in the scan).

## Ran / NEVER RUN
Ran: gh api GETs, python parses, Jira GETs (via the s353 `jira_get.py`, which loads the project's Jira settings at runtime; I did not read or print them), scanner over the texts, stamp_check `--init` and the final check, `shasum`, `tmux list-panes -a` (read), `awk` on `CLAUDE.md` 302 and `CLARIFICATIONS.md` 2067, 2412, 3389 to 3395. NEVER RUN: any Jira write, `git ls-remote` (gh api branches/main used), the launch line (the form `launch_when_cool.sh`'s header names), `compare/main...<branch>` for the history branch (absent), the identity and transport check (prefix `be76c2c1baf03ec1` RELAYED), the tmux cockpit-name check for R369, any clone, build or test. No step consumed an external input on a stand-in. Grep over `tests/` for tokens: the kit changes no code, so no distinctive token to pin.

## Hand-offs for Tuesday
- Q-1 Sonnet seat (as the commission). Q-2 MOVE-281 NONE (the DONE-WHEN READ would hold a MOVE anyway; Move to Testing is lawful by CLAUDE.md line 302 only for a change that closes the ticket). Q-3 records WRITE and history WRITE; Tuesday opens the history branch's pull request and lands it by merge commit.
- Fence slips by the drafter: two Bash calls were refused by hooks (a `cd`, an unquoted `====`) and re-issued; no effect.
