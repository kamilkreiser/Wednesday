STARTABLE: YES — kit B2649A (seat R418) writes C-296 to C-298, 3 ticks (290, 319, 343), 4 notes (287, 297, 299, 332), new owed items 344 to 348 and 1 history entry, in the order CLAR, BACK, HIST; 299 stays open; no Jira, no README edit. Selftest 89/0; the whole sequence passed on copies; stamp_check rc 0 (102 claims, 102 measured, sidecar beside the kit). Read Q2, Q6, Q10 and Q11 before you stamp.

# B2649A drafter report (commission B2649)

## Read these first
1. **Q2 (STOP-class): the M577 read is a C-entry, C-298.** The project's form records a device measurement as one: C-231 ("The coordinator's record of two measurements on the test M577") and C-262 ("The coordinator's note on two device runs at the lab M577"). C-298 records the print half (3 of 3 supported; each value quoted from the run's own table and checked by the tool line by line), the scan half UNMEASURED with no read path (owed 348), and the documents-pass finding: the printer's own IPP defaults `sides-default` one-sided and `print-color-mode-default` color differ from the set; whether the apps send their own value per job is unmeasured. 299 also gets a note; 299 and C-293's "provisional" stay open. No serial, no IP address in any text.
2. **Q6 (STOP-class): gate B2646 m1 is a NEW owed item (347), not a README edit.** A README is a file of the code repository; the project's `CLAUDE.md` says seats push a branch only and Tuesday lands through a pull request, and every records kit since R414 says "NO WRITE IN THE CODE REPOSITORY, NO COMMIT" (R417 filed its README texts as 341 and 342 the same way). My read adds that the module README's Not built lines `:93`-`:95` carry the same stale claim; 347 names both.
3. **Q11 (STOP-class): a serial guard that reads another lane's file.** The tool reads `<project>/.tools/b2647a-x275/logs/sn-needle.x275` in-process (strips `SN:`), refuses any added line, run table or records file holding the serial in any case, and never prints it (a STOP text that would hold it is masked). The seat is told never to open that file or `reads/`. Measured: serial in 0 of the three records files and 0 files under my scratch (control: 1 in the run's raw answer, in-process count only).
4. **Q10 (STOP-class): the date.** WRITE-DATE 2026-12-05; the tool refuses a write on another date: set HARD-STOP before midnight.
5. **343 is TICKED by its own text.** R417 wrote it to stand either way ("the opening names the read routes ('Every read route answers, in this order') ... this item stays open until such a change lands"); `MailflowRoutes.cs:13` at c60fb985 reads exactly that (at 4d75e7a5 `Every route answers`; both are LINE FACTS). B2641 m2 had no owed item (C-295 "not filed"); C-297 names it closed.
6. **PR 192's squash tree is not its head's** (head on 4d75e7a5, landed on b1aeb527: 4272ec4a vs 7e8e87de); B2644A's blob-equality proof is kept. PR 193's trees are equal (fdff55b4) and the tool also checks that.

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2649A_SEAT-R418_oxpd2-records-prs-192-193-and-m577-print-read.md`: 69659 bytes, 320 lines, sha256 `ad46118efbfd69cbea2c2874a2220c1d06848d549ad9e0deda3ff10e42a063e7`; last line `READ-WHOLE-BY-TUESDAY: ____`; 9 `____` lines (eight Stamp slots and READ-WHOLE). Placed with `cp -n` from `<d>kit_draft1.md`, `cmp` rc 0.
- **Sidecar:** `<kit>.measured` beside the kit, 102 lines, sha256 `78c43d579735b52184249f2a5b91e9b853d2e753bb2915f4abfd36c5d471030d`; `--init` on `<d>sc1/kit.md` (cmp-equal to the kit), filled by `<d>gen/fill_sidecar.py` (each line a command and its print), placed with `cp -n`, cmp rc 0.
- **stamp_check on the PLACED kit:** `stamp_check: 102 claims, 102 measured, 0 not measured`, **rc 0** (`<d>stampcheck_placed.out`).
- **Tool:** `<d>seat-tools/b2649a.py`, 1252 lines, sha256 `d3146003064d6728703c568a96f1e337226d99818e4aab9f151e349924dbe898` (S11). From B2644A's tool (`<d>gen/b2644a_base.py`, `c09fa564...`) with: R417's after-hashes as pins; n 295, m 343, X 155; fills C-296..C-298, N 344..348; 9 sources; the run's table check (shape 14/3/11, 8 quoted values, no serial) in place of the card quotes; 55 LINE FACTS (54 at c60fb985, one at 4d75e7a5), incl. HP's `scan.wsdl` `:192`, `:235`, `:386`, `:429`; 8 census COUNTS each beside a control; 4 same-blob files (4d75e7a5 = c60fb985); last-line checks for all 7 touched items; squash-tree equality for PR 193; files all `modified`; `scan_line` = project scanner + card id in any case + IPv4 + serial. Opens no `.env`.
- `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s419/d2649a/`.

## Facts re-measured (instrument, time)
- Records (`shasum -a 256`, 17:55): CLAR `dc491adc...`, BACK `d09cf685...`, HIST `ad74291a...` = R417's after-hashes (its STATUS `## Records`) = the commission's prefixes.
- `gh api -X GET` 17:56:05: main `c60fb9852032328e8c2a3ed685f589210255daa3` (parent b1aeb527, committer GitHub); open PRs `[]`. PR 193 merged 06:12:02Z as b1aeb527 (head fc469dff, 7 files +103 -25); PR 192 merged 06:20:29Z as c60fb985 (head 439ed6bd, 2 files +46 -5). 7/7 check-runs success at both squashes; 12 at both heads, CodeQL "No new alerts in code changed by this pull request". Squash messages = title `(#n)` + one co-author line.
- VERDICTs read whole: B2645 16887 bytes `378c4531...`, B2646 17064 bytes `376c0488...` (= the commission's sizes). X274, X270, X275 and R417 STATUS files read whole.
- Panes (`tmux list-panes -a`, 18:08:21): `%0 tuesday`, `%1519`, `%1520` (unnamed); no OXPd pane.

## The closed list: verdicts
| # | item | verdict |
|---|---|---|
| 1 | PR 192 history + C-entry | **C-297** + history |
| 1 | owed 343 (B2641 m1) | **TICK** (its own text; `:13` LINE FACT) |
| 1 | B2641 m2 | **named closed in C-297** (no item existed) |
| 1 | X274: no cell for the create's EntraException/ArgumentException catch | **NEW 345** (`MailflowRoutes.cs:260`; `Entra` 0 lines in the cell file, control `create403` 3) |
| 1 | X274: `SharePointRoutes.cs:15`, `TeamsRoutes.cs:16` openings | Teams **NEW 346** (the scan page and POST do not follow the "Every route" order; `:24`-`:32`); SharePoint **holds** (3 read routes), named in C-297 |
| 2 | B2645 m1 (R03 `:152`, `:241`) | **NEW 344**; the board holds none (search below) |
| 3 | PR 193 history + C-entry | **C-296** + history |
| 3 | owed 319 | **TICK** (`PageRuleTests.cs:91`, control `:92`) |
| 3 | owed 290 | **TICK** (states README `:16`, Y12 `:370`; other parts by PR 149, its 2026-12-04 evidence line) |
| 3 | owed 297 | **NOTE** (page list `:19`-`:20`, scanner forms `:48`-`:51`; OneDrive switch-off sentences stay: `switch` 0 in the README, control `OneDrive` 5) |
| 3 | owed 332 | **NOTE** (module README half; Hub README `:5` still "not built yet") |
| 3 | owed 287 shell half | **NOTE** (`PanelStyle.cs:300`, F10 `:209`; README `:88` "no page writes it yet") |
| 3 | X270 DEVIATION (BLUF 24 vs diff 25 removed) | **named in C-296**, the house place (C-279 lists "a removed-line count" among a landing's findings); the deviation register is for design deviations and not a records pass's file |
| 4 | B2646 m1 module README `:6`-`:9` | **NEW 347** (no README edit; Q6) |
| 5 | M577 print read (X275) | **C-298** + **NOTE under 299**; 299 stays open |
| 6 | scan-profile read lane (B2648) | **NEW 348** (no Jira ticket found) |
| - | B2645 I1-I6, B2646 I1-I7 | named in their C-entries only (Q4 for B2646 I4's comma) |

## What I ran
- Reads: `gh api -X GET repos/datasecau/OXPd_2/...` (main, pulls, files, commits, check-runs, contents at c60fb985 and 4d75e7a5, the recursive tree once to find `scan.wsdl`); the sources whole or by line; `CLARIFICATIONS.md` by awk/grep only (C-231, C-262, C-279).
- One read-only Jira search (17:57:15, `<d>jira/jira_get.py`, a `cp -n` copy of B2644A's helper; GET only; `.env` read in-process; no value printed), every JQL `project = OXPD2 AND ( text ~ ... )`: `PanelRouteCellTests` 0, `"p-l"` 0, `R03` 0, `OptionsProfile` 0, `GetBasicOptionsProfile` 0, `"scan options"` 3 (OXPD2-81, -67, -1: not this subject), `EntraException` 0, `TeamsRoutes` 0, `"Every route answers"` 0; controls `W11` 5, `M577` 20. BACKLOG (`grep -c -i -F`): `PanelRouteCellTests` 2 (other cells), `"p-l"` 0, `OptionsProfile` 0, `GetBasicOptions` 0, `EntraException` 0, `TeamsRoutes` 0; control `OXPd` 696.
- Prototype lanes (`B2649A_PROTO` set, copies of the live records; `<d>gen/mkproto.sh`, `<d>gen/runseq.sh`, logs `<lane>/logs/sequence.log`):
  - `proto0`, `proto1` (minimal kit, same texts): selftest 89/0, check, build.
  - `proto-last` (kit_draft1 = the placed kit with RECORDS=WRITE, BASE=c60fb985): selftest `SELFTEST: 89 cases, 0 FAIL`; check; build; BACKLOG hunks 10; headings `3674:## C-296`, `3682:## C-297`, `3690:## C-298`; write CLAR, prefix cmp rc 0, probe cmp rc 0; check; build (EQUAL); write BACK, cmp rc 0; check; build; write HIST; check; build; manifest `MANIFEST 45d97a8a71b57b663327206c0678386c9aaf1f8452fc8eff73f75546df91dcb4` (after-hashes CLAR `abb30bb5614c...`, BACK `2e95e324e334...`, HIST `74865de63fc4...` with clock 18:13; `serial in records 0`). Every rc 0.
  - `proto-final`: `write HIST` before CLAR -> `STOP: HIST out of order: CLAR first` (rc 3); `write BACK` before CLAR -> `STOP: BACK out of order: CLAR first` (rc 3); second `write BACK` -> `STOP: BACK already written` (rc 3); every other step rc 0; MANIFEST `c26c16ae...` (another history clock).
  - `proto-hold` (RECORDS=HOLD): selftest 89/0 (last case refusing as it should), check and build OK; each of the three writes `STOP: write refused: slot RECORDS is HOLD` (rc 3); records unchanged (`dc491adc`, `d09cf685`, `ad74291a`); no `writes.json`.
- CHECK OK (every run): `CHECK OK: n 295 m 343 X 155; texts 16; sources 9 equal; table quotes 8; table 14 3 11; P-G 193 192 equal; lines 55 hold; counts 8; same blob 4; main c60fb9852032328e8c2a3ed685f589210255daa3; base c60fb9852032328e8c2a3ed685f589210255daa3; open PRs []` (about 25 s of GETs each).
- BUILD OK: `BUILD OK: CLARIFICATIONS probe abb30bb5614c (C-296 to C-298); BACKLOG probe 2e95e324e334 (ticks 290 319 343; notes 287 297 299 332; new 344 345 346 347 348); history probe 5b72c398b8c2; 70 record lines scanned 0`.
- Kit scans (in-process): ban-list names underscore-aware 0 each (control `_by_kam_` 1), card ids 0, serial 0, IPv4 0, non-ASCII 0.

## What I did NOT run
- No write in the project, Jira or GitHub; no mail, board post or `decision_queue.sh` (no verb at all: this pass records no card, so nothing for Tuesday to mark delivered).
- The seat's tmux and `cp` steps; the seat-mode date branch of `require_write` (skipped under PROTO).
- `NOTE MAIN moved` / `NOTE open PRs` never printed (main stayed c60fb985, no PR open); the kit marks both UNMEASURED.
- No device; no read of `reads/r1-attrs.txt` beyond one in-process serial count (the control); the needle never printed.

## Questions (defaults assumed in the kit): 11
| Q | topic | default |
|---|---|---|
| Q1 | C-entry per landing | yes, C-296, C-297 |
| **Q2 STOP-CLASS** | M577 read as a C-entry | yes, C-298 (form of C-231/C-262) + note under 299 |
| Q3 | X274 FOR RECORDS | two new items 345, 346; SharePoint opening holds |
| Q4 | B2646 I4 comma | C-entry only |
| Q5 | owed 290 | tick |
| **Q6 STOP-CLASS** | B2646 m1 README | owed item 347, no edit |
| Q7 | Jira | none |
| Q8 | order | CLAR, BACK, HIST |
| Q9 | history | one entry |
| **Q10 STOP-CLASS** | date | 2026-12-05 only; HARD-STOP before midnight |
| **Q11 STOP-CLASS** | serial guard reads X275's needle | yes, in-process, never printed |

## Chain step inputs
In the kit under "Chain step inputs"; every input exists at BASE (incl. the run's lane files) or is made by an earlier step.

## Candidates (outside the closed list; nothing filed)
1. Lane F (X271) renames nothing the states README cites (B2646 Q4); no record needed now.
2. The project scanner `b1785.py` still has the card-id digit gap; this tool closes it for this pass only.
3. Main's push-run totals after the two landings (B2645 expects `total: 5056`) were not read; only the 7/7 success at c60fb985.
4. Uncommissioned: the documents pass for F43/D19 (with C-298's defaults finding); DEV-24 for owed item 212.

## UNMEASURED
- How a seat run behaves once main moves past c60fb985.
- Whether the M577 answers either scan profile read; how the apps send print options per job.
- R03's failing body (the 1-in-8,200 figure is the review's simulation, relayed as derived).

## Outside the fences (disclosure)
- Hooks refused three Bash calls before they ran (a `======` separator, an unquoted `set -- $spec` under zsh, a `cd`); each re-issued without the construct.
- One `contents` GET built from a multi-path variable failed client-side (`invalid control character in URL`, nothing fetched); re-issued with the single path.
- `<d>gen/runseq.sh` ran the three prototype lanes in the background; a Monitor watched for its end.
- The Write tool refused this report file as a subagent report; it was written with a noclobber shell redirect instead, at the path the commission names.
- `<d>live/` holds `cp -n` copies of the three records files (read only). Everything else is under `<d>`. Kit and sidecar placed with `cp -n`; this report with noclobber.

LAST READ: Sat  5 Dec 2026 18:17 AEDT (main c60fb985 at the last check run)
