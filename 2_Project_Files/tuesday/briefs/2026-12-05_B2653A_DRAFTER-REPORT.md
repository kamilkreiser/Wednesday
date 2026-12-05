STARTABLE: YES — kit B2653A (seat R419) writes C-299 to C-301, ticks 348, notes 299, 303 and 314, new owed items 349 to 352 and 1 history entry, in the order CLAR, BACK, HIST; 299, 303, 314 and C-293's provisional stay open; no Jira, no README edit. Selftest 90/0; the whole sequence passed on copies; stamp_check rc 0 (87 claims, 87 measured, sidecar beside the kit). Read Q2, Q6, Q11 and Q12 before you stamp.

# B2653A drafter report (commission B2653)

## Read these first
1. **Q2 (STOP-class): owed item 348 is TICKED.** Its own Why-deferred line: "this item stays open until the second run is recorded"; C-301 records X277's run (19:45:42 to 19:45:47, lab built from 47a92982, exit 0, both profiles Answered 200 applied Yes). The Closed line cites C-299 (the code, PR 194) and C-301, and says what remains: original size (row 5), unmeasured by design (the set names the printer's own default; only GetDefaultBasicOptions shows it; not run). No new item for row 5 (the commission puts a row-5 read out of this pass); 299's note carries it.
2. **Q6 (STOP-class): 299 and C-293's "provisional" stay OPEN.** 299's text closes it when the documents pass lands; C-293's option detail ties provisional to "what the M577 supports", and row 5 is unmeasured. Lifting provisional is his. C-301 says so; the note under 299 adds the plexModes reading for F43/D19.
3. **Row-3 correction (commission item 5):** R418 relayed X275's `duplexFormats` naming in C-298 and in 348's Symptom ("duplex formats"). Entries are never edited, so C-301, the 348 Closed line and the 299 note each say: original sides is read in `plexModes` (Simplex,Duplex); `duplexFormats` (Book,Flip) is the binding list.
4. **PR 194's squash message keeps `(#194)` and GitHub's `Co-authored-by` case; PR 195's squash is the head subject alone.** The tool checks the first line = head subject + `SQUASH_SUFFIX` and the co-author line case-blind (B2649A compared the PR title; that check would fail here).
5. **Q11 / Q12 (STOP-class):** WRITE-DATE 2026-12-05 only (HARD-STOP before midnight); the serial guard reads X275's needle in-process (X277 kept no needle the seat needs; the table holds no serial: 0 lines, and the needle is one line). S8's READ line holds the printer's IPv4: no text quotes it; `scan_line` refuses any IPv4.

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2653A_SEAT-R419_oxpd2-records-prs-194-195-and-m577-scan-read.md`: **65296 bytes, 295 lines, sha256 `c9486b833ffbcd5a43d6613529d7b55bc19d5ed305adff125e0f40c60fd055a5`; last line `READ-WHOLE-BY-TUESDAY: ____`**; 9 `____` lines (eight Stamp slots and READ-WHOLE). Placed with `cp -n` from `<d>kit_draft1.md`, `cmp` rc 0. ASCII only (non-ASCII 0).
- **Sidecar:** `<kit>.measured` beside the kit, 87 lines, sha256 `a0c0a5d974894a90a52df5601f8d4d5205dcf94e9bea0ec18ae0ccaa765ed5b6`; `--init` on `<d>sc1/kit.md` (cmp-equal to the kit), filled by `<d>gen/fill_sidecar.py` (each line a command and its print), placed with `cp -n`, cmp rc 0.
- **stamp_check on the PLACED kit:** `stamp_check: 87 claims, 87 measured, 0 not measured`, **rc 0** (`<d>stampcheck_placed.out`).
- **Tool:** `<d>seat-tools/b2653a.py`, 1259 lines, sha256 `e3317dde16f15679f5d968df59284d62254cc6930b618da2041bf9ebbd3b3fca` (S11). From B2649A's tool (`<d>gen/b2649a_base.py`, `d3146003...`): R418's after-hashes as pins; n 298, m 348, X 158; fills C-299..C-301, N 349..352; 9 sources (S1 B2650, S2 B2651, S3 X276, S4 X271, S5 R418, S6 kit B2649A stamped, S7 X277, S8 its table, S9 architecture) with 33 source-line checks; the table check now 11/10/1 with 12 quoted values (substring match); 40 LINE FACTS (39 at 2e356dc0, one at c60fb985); 8 COUNTS with a ref and a case flag (`"J1 j1"` 0 case-sensitive beside `"J1 J3"` 2); 4 same-blob files; file STATUS per file (PR 194 has one `added`); squash message by head subject; last-line checks for 299, 303, 314, 348. Opens no `.env`.
- `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s421/d2653a/` (the commission's named scratch; no successor seat folder used).

## Facts re-measured (instrument, time)
- Records (`shasum -a 256`, 19:49:37 and again 20:11:10): CLAR `abb30bb5...`, BACK `2e95e324...`, HIST `424744a6...` = R418's after-hashes (its STATUS `## Records`) = the commission's prefixes: **not moved**.
- `gh api -X GET` 19:50:17 and 20:11:10: main `2e356dc0c4570c70170fd4663e94a055497db1f0` (parent 47a92982); open PRs `[]`. PR 194 merged 08:16:19Z as 47a92982 (head 4c2f3de1, 6 files: 5 modified, 1 added, +836 -17; tree f9275f19 = head's). PR 195 merged 08:35:53Z as 2e356dc0 (head 99a3e01b, 5 modified, +145 -12; merge tree 1c37049c, head tree 34651191; blobs equal per file, checked by the tool). 7/7 check-runs success at both squashes; 12 at both heads, CodeQL "No new alerts in code changed by this pull request".
- VERDICTs read whole: B2650 21961 bytes / 204 lines `47ec0b8a...`, B2651 14783 bytes / 75 lines `e9c402a4...`. X276 (188 lines), X271 (201), X277 (134), R418 STATUS read whole; X277's table (27 lines).
- Panes (`tmux list-panes -a`, 20:03:10): `%0 tuesday`, `%1519`, `%1520` (unnamed); no OXPd pane.
- Serial (in-process count, never printed): 0 lines in each records file, S7, S8 and the texts; the needle file is one line; the selftest's planted-serial cases fire.

## The closed list: verdicts
| # | item | verdict |
|---|---|---|
| 1 | PR 194 history + C-entry | **C-299** + history (C-296/C-297 shape) |
| 1 | X276 FOR RECORDS: code half built, 299 open | in C-299; 348's code half (ticked with item 5) |
| 1 | X276 FOR RECORDS: `Commands/Oxpd1/README.md` does not name the verb | **NEW 351** (`:3` "Five verbs"; `scan-profile` 0, control `undo-owed` 9) |
| 1 | owed 348 read-path half | built by PR 194 (cited in the 348 Closed line) |
| 1 | B2650 I1-I7 | C-299 only (I4 squash message settled) |
| 2 | B2650 m1 (five reader checks, no cell) | **NEW 349** (`Oxpd1Scan.cs:250/:297/:305/:312/:322`; S15 `:830`, S16 `:873`); board and Jira hold none (below) |
| 3 | PR 195 history + C-entry | **C-300** + history |
| 3 | owed 303 | **NOTE** (m1, i1, i2 by PR 195; m2 already by PR 160; i5 open, so no tick) |
| 3 | owed 314 | **NOTE** (page parts written; host re-check, On behaviour, console stay owed) |
| 4 | B2651 I1 (ordinal tick compare) | **NEW 350** (Q3) |
| 4 | B2651 I3 (implicit submission) | **in C-300 + the note under 303** (303's i5 = the device run of these pages, gate B2540 i5; Q8) |
| 4 | B2651 I2, I4, I5, I6 | C-300 only |
| 5 | M577 scan-profile read (X277) | **C-301** + **TICK 348** + **NOTE 299**; 299 and C-293 provisional stand |
| 5 | X275 row-3 correction | in C-301, 348 Closed line, 299 note (Q7) |
| 5 | tool finding (prof2652 READ line) | **NEW 352**: the project keeps tooling items (owed item 138, `heavy.py`) (Q5) |
| 6 | B2645 m1 / B2646 m1 | **already done** by R418: owed items 344 and 347 (its STATUS FOR TUESDAY) |

## What I ran
- Reads: `gh api -X GET repos/datasecau/OXPd_2/...` (main, pulls, files, commits, check-runs; 13 files at 2e356dc0 into `<d>src/main/`); sources whole; `CLARIFICATIONS.md` by awk/grep only (C-293, headings).
- One read-only Jira search (19:51:25, `<d>jira/jira_get.py`, a `cp -n` copy of B2649A's helper; GET only; `.env` read in-process; key names printed, no value), every JQL `project = OXPD2 AND ( text ~ ... )`: `OptionsProfile` 0, `GetBasicOptionsProfile` 0, `ColorModeOf` 0, `"scan-profile"` 0, `"profile reader"` 0, `ReadRelease` 0, `HeldJobsPage` 0, `"implicit submission"` 0, `ordinal` 0; controls `W11` 5, `M577` 20. BACKLOG (`grep -c -i -F`): `ColorModeOf` 0, `ReadRelease` 0, `HeldJobsPage` 1 (303's Where), `implicit submission` 0, `scan-profile` 0; control `OXPd` 700.
- Prototype lanes (`B2653A_PROTO` set, copies of the live records; `<d>gen/mkproto.sh`, `<d>gen/runseq.sh`, `<d>gen/runhold.sh`; logs `<lane>/logs/sequence.log`):
  - `proto0` (minimal kit, pre-edit texts), `proto1` (draft0): selftest 90/0, check, build; proto0 the full write sequence.
  - `proto-last` (kit_draft1 = the placed kit with RECORDS=WRITE, BASE=2e356dc0): `SELFTEST: 90 cases, 0 FAIL`; check; build; BACKLOG hunks 5; headings `3700:## C-299`, `3708:## C-300`, `3716:## C-301`; write CLAR, prefix cmp rc 0, probe cmp rc 0; check; build (EQUAL); write BACK, cmp rc 0; check; build; write HIST; check; build; manifest `MANIFEST e4f10e5cdca19a60c5e3eec24e2ecc6f6a5099d98cc641986ca9d276ab686c79` (after-hashes CLAR `e1b953da0c28...`, BACK `d056cadacd31...`, HIST `c97c8aee2b31...` with clock 20:07; `serial in records 0`). Every rc 0.
  - `proto-final`: `write HIST` before CLAR -> `STOP: HIST out of order: CLAR first` (rc 3); `write BACK` before CLAR -> `STOP: BACK out of order: CLAR first` (rc 3); second `write BACK` -> `STOP: BACK already written` (rc 3); every other step rc 0.
  - `proto-hold` (RECORDS=HOLD): selftest 90/0 (last case refusing as it should), check and build OK; each write `STOP: write refused: slot RECORDS is HOLD` (rc 3); records unchanged (`abb30bb5`, `2e95e324`, `424744a6`); no `writes.json`.
- CHECK OK (every run): `CHECK OK: n 298 m 348 X 158; texts 13; sources 9 equal; table quotes 12; table 11 10 1; P-G 194 195 equal; lines 40 hold; counts 8; same blob 4; main 2e356dc0c4570c70170fd4663e94a055497db1f0; base 2e356dc0c4570c70170fd4663e94a055497db1f0; open PRs []` (about 28 s of GETs).
- BUILD OK: `BUILD OK: CLARIFICATIONS probe e1b953da0c28 (C-299 to C-301); BACKLOG probe d056cadacd31 (ticks 348; notes 299 303 314; new 349 350 351 352); history probe 8691363fc207; 60 record lines scanned 0`.
- Kit scans (in-process): ban-list names underscore-aware 0 each (control `_by_kam_` 1), card ids 0, serial 0, IPv4 0, non-ASCII 0. Record texts: the project's `scan_record` via the tool's `scan_line` (a copy of `b1785.py`, S10), 60 lines, 0 problems.

## What I did NOT run
- No write in the project, Jira or GitHub; no mail, board post or `decision_queue.sh` (no verb: this pass records no card).
- The seat's tmux and `cp` steps; the seat-mode date branch of `require_write` (skipped under PROTO); the tool under an unstamped kit's `____` slots beyond the selftest's HOLD case.
- `NOTE MAIN moved` / `NOTE open PRs` never printed (main stayed 2e356dc0, no PR open); the kit marks both UNMEASURED.
- No device; the needle never printed; X277's `controls/` and X275's `reads/` never opened.

## Questions (defaults assumed in the kit): 12
| Q | topic | default |
|---|---|---|
| Q1 | C-entry per landing | yes, C-299, C-300 |
| **Q2 STOP-CLASS** | owed 348 | TICK (second run recorded); row 5 named as what remains |
| Q3 | B2651 I1 | new owed 350 |
| Q4 | lab command README | new owed 351 |
| Q5 | tool finding | new owed 352 (tooling items kept: 138) |
| **Q6 STOP-CLASS** | 299 / C-293 provisional | stay open |
| Q7 | row-3 correction | C-301 + 348 Closed line + 299 note |
| Q8 | B2651 I3 | note under 303 |
| Q9 | Jira | none |
| Q10 | order | CLAR, BACK, HIST |
| **Q11 STOP-CLASS** | date | 2026-12-05 only; HARD-STOP before midnight |
| **Q12 STOP-CLASS** | serial guard reads X275's needle | yes, in-process, never printed |

## Chain step inputs
In the kit under "Chain step inputs"; every input exists at BASE (incl. X275's needle and X277's table) or is made by an earlier step.

## Candidates (outside the closed list; nothing filed)
1. Main's push-run totals after both landings (B2650/B2651 expect 5099 / 1128 / 161) were not read; only 7/7 success at 47a92982 and 2e356dc0.
2. A GetDefaultBasicOptions read for row 5 (original size), if he wants the set final (commission: not this pass).
3. The project scanner `b1785.py` still has the card-id digit gap; this tool closes it for this pass only (as B2649A).
4. Uncommissioned: the F43/D19 documents pass (C-298 defaults + C-301 plexModes); DEV-24 for owed item 212.

## UNMEASURED
- How a seat run behaves once main moves past 2e356dc0.
- The printer's own original size default; implicit submission on the printer's browser.

## Outside the fences (disclosure)
- Hooks refused one Bash call before it ran (an unquoted `======` separator); re-issued with `----`.
- One combined `cp -n` placed tool v1 into `<d>seat-tools/b2653a.py` early; the final tool is that same file (sha `e3317dde...` = `<d>gen/b2653a_v1.py`); a later `cp` over my own scratch file wrote identical bytes.
- `<d>gen/runseq.sh` sequences ran past the 120 s foreground limit and were moved to the background by the harness; I waited for their end.
- `<d>live/` holds `cp -n` copies of the three records files (read only). Everything else is under `<d>`. Kit and sidecar placed with `cp -n`; this report with a noclobber redirect.

LAST READ: Sat  5 Dec 2026 20:11:10 AEDT (main 2e356dc0, records at the pins)
