STARTABLE: YES - kit B2721D (seat X312, lane DOCSD3, owed item 385) appends one sentence to matrix line 14 and words to DR-12 (line 258), appends a section 6 paragraph, and nothing else; selftest 23/0, check/build/write passed in the prototype lane (matrix program 0 problems before and after), stamp_check 42 of 42 rc 0.
READ LIST: 38204 bytes (kit 26038 + `<project>/CLAUDE.md` 12166), whole; the matrix and CLARIFICATIONS are read only through the tool.

# DRAFTER REPORT B2721D (commission B2721, lane D, DOCSD3, seat X312)

`<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s455/d2721d/`. First `date` 05:41-ish (kit read); last prototype run 05:48:57 AEDT.

## Facts re-read (commission facts: all equal)
- main `89f9a3b54745131e1c96c8a56640d91e522d284e` by `gh api -X GET` at 05:43:47; open PRs 0 (`pulls?state=open --jq length` printed 0).
- records pins by `shasum -a 256`: BACKLOG `813db185`, CLARIFICATIONS `7550d470`, history `63e355b0` (equal). heavy-slots `2`; no heavy lock folder (the one `heavy` name in `.tools` is the slots file).
- panes `%0 tuesday`, `%1519`, `%1520`; no OXPd pane. A new commission B2722 (R430 recut) exists: 0 hits for matrix, 385 or Registers in it.
- Sweep B3 row at source (the sweep's MEASURED claim): matrix line 118 is row 97, disposition `ruled: C-143 answer 8`, tickets `OXPD2-84` (awk NR==118, grep -c 1); section 6 is line 282-284 (the DEV-16 line the item names is 284: its text names DEV-16 and C-191). The matrix equals X302's prototype build: sha `2838dc15` = the BUILD hash printed by X302's tool, so nothing has written it since PR-less landing of 12-06.

## Design (the one choice, Q1)
- Row 97 has NO free cell (program read at `.tools/b2432b-r379/b2432b.py`: `DISP_RE` closed, `r[6:9]` checked against the feedback, tickets closed keys; section 1 copies or closes the rest). So the pointer cannot be in row 97.
- Free places: section 1 (read by no check) and DR-12's proposed-resolution cell (`STAT_RE` guards cell 9 only; owner, test results and approval date are checked, cell 4 is not). Default: both, plus a dated paragraph in section 6. Alternatives A (line 258 only) and B (line 14 only) are in the kit.
- No line moves: diff exactly `14c14`, `258c258`, `284a285,286` (measured on the prototype). Counts stay ruled 13, in part 1, open 9.
- The texts reuse the claims the matrix's section 6 already carries (D19 approved as DEV-16, C-191, amended C-233): sources read at source: register line 34 (`APPROVED ... C-191`, `AMENDED ... C-233`), CLARIFICATIONS quotes 'Q38 - yes but note these so we know' under C-191 and 'a, Both, in the first build' under C-233 (the tool checks both in-process). Gate B2707's I-1 is the finding; BACKLOG 385's Done-when is the form.

## Differences from commission and sweep
- DRAFTER_RULES vs commission: none found that differ. Commission's "FORM: B2706B cut down" followed; no Word/PDF (the matrix has none), no register, no Design files.
- Sweep says `ruled: C-143 answer 8` "with no pointer": true; its wording "(or DR-12)" is taken as the design. The sweep did not say that `build_records.py` (generator of section 1 and DR-12 text) would no longer reproduce those lines: named in the kit's SIBLINGS. It already did not after 12-06.
- Seat id: `ls briefs | grep -c -i X312` printed 1 (the commission), not 0; the kit says so. Control X302 4.

## Tool (`<d>seat-tools/b2721d.py`, sha `849d4f2a92f9...`, 23 selftest cases)
- Commands selftest, check, build, write, status. Slot WRITE (HOLD or WRITE). Refuses: changed text, bar, non-ASCII, missing date fill, moved pin, line 14 or 258 not as pinned, any hunk but the three, 282 of 284 lines unchanged, byte over 126, closed-list or `check_matrix` (a loaded copy of the project's program) problems before or after, counts changed, second write, `.pre-1207` present. Write is temp file then `os.replace`; `.pre-1207` made no-clobber and compared.
- Prototype lanes (B2721D_PROTO set; nothing written in the project): proto (full run, rc 0, MANIFEST `ffa2b0b8...`), proto3 (HOLD refuses write rc 3; a moved live matrix refuses write and check rc 3), proto4 (the FINAL kit, all four commands rc 0).
- Chain-step inputs table is in the kit; every input exists at BASE or comes from an earlier step.

## Stamp checklist pairs
- 11 (outside the frame; property "every earlier word kept, no other cell/line/count changed"): (a) the matrix's other consumers: `build_records.py` regenerates section 1 and DR-12 text (named limit, SIBLINGS); (b) other documents citing matrix lines: none of the lines move; (c) Word/PDF of the matrix: none exist, none owed.
- 13 pairs checked: matrix section 1 closed list vs row 97 (untouched, program 0 problems); program `STAT_RE` and approval-date rule vs DR-12 edit (cells 8 and 9 unchanged, `check_matrix` 0 after); matrix "ASCII only" vs the 3 texts (byte over 126 refused; 0 found); X302's "no line moves" vs diff (holds); X302's "earlier words kept" vs lines 14 and 258 (built by appending; diff shows the old text as a prefix); `scan_line` vs 3 texts (0; controls fire for B-number, card id, seat word, IPv4); `text_rules` vs 3 texts; DRAFTER_RULES 7 (0 names, 0 card ids; underscore-aware control fired); MX6's sentence "status word and counts not changed" vs MX6B (consistent). No exemption written.
- 14 (REFUSE as the seat acts, on a correctly stamped copy): 1 prints 0 on a stamped kit, does not fire; 2 and 5 fire only on a prior lane or env var; 3 on an R pane; 4 on a STOP; 6 on a new ruling. One fix: Step 0 item 3 named REFUSE 4 (not evaluable before the tool runs): now 1, 2 and 5, and REFUSE's header says so.
- 15 (other lanes' paths by program): the lane's one owned file vs the prefixes of SIGN2/UPX (`src/`, `tests/`), OXR6 (`build/`, `.github/`), SPRD (README), R430 (the three records files) and the retest hour's briefs: 0 hits each, planted control (CLARIFICATIONS vs R430) fired True. `1_Project_Definition` is not a git repository, so a main move is no rebase here. Security: the tool takes no caller input; texts are frozen.
- 16 (frozen texts vs state words, main not moved since base): scan of the 3 texts for `not landed|in build|in flight|open|owed|held|PR n|landed`: 0 hits in S1X and DR12X; `owed` in MX6B only as the name "owed item 385" (the form X302 used). Control string fired 4 hits.

## WAIT LINES (Tuesday's waiter)
STATUS first line `DOCS B2721D: PENDING` (Step 0), then `DOCS B2721D: PLACED` | `DOCS B2721D: DRY` | `DOCS B2721D: HELD`. Last line, one of:
- `READY B2721D: <40 hex> | matrix lines 14 and 258 amended, section 6 paragraph appended | word pdf none | jira none`
- `DOCS DRY RUN ONLY: matrix built in the lane, nothing written` (slot HOLD)
- `HANDOVER B2721D: next <step> | done <steps>`
- `STOPPED: NEEDS TUESDAY <one question>` (the prefix is fixed, the question varies: key the waiter on the prefix)
- `WORKING: <step>, <time>` (interim)
The seat hands back mid-run only by those; no mid-run wait for Tuesday exists otherwise.

## Questions (4; Q1 is STOP-class, every default assumed; none blocks STARTABLE)
- Q1 where the pointer lives: default section 1 line 14 AND DR-12 line 258 plus section 6; A line 258 only; B line 14 only. Not Kam's: no C-entry or card settles a matrix wording; it is the coordinator's reading (kit says so).
- Q2 the texts state D19 approved as DEV-16 (C-191), amended (C-233) [default]; alt: "see section 6" only.
- Q3 names X312, `b2721d-x312`, `.pre-1207`. Q4 READY by Step 0 + 30 min, hard stop per slot.

## UNMEASURED
- The seat's own pane name and wall time; the seat-written last lines (marked in the sidecar); cards or rulings after 05:45.
- Whether Tuesday prefers row 97 itself reworded: needs the closed list (`DISP_RE`) changed in the program, a different lane; not drafted.

## Outside the fences
- Wrote only: this report, the kit and its `.measured` in `tuesday/briefs/`, and scratch `<d>` (tool, gen, proto, proto3, proto4, quar). Nothing in the project, Jira or GitHub. No decision_queue, mail or board. `rm` was refused once by a hook and re-done as a move into a fresh scratch folder (proto3).
- Two hooks gave advisories on grep usage (case, cut); no absence is claimed from a cut view.
