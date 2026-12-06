# BRIEF B2721D | SEAT-X312 (documents), OXPd 2: owed item 385 (the screen requirements matrix: row 97, read alone, points nowhere to the matrix's section 6, and outside section 6 the matrix nowhere says that the design choice D19 is approved). **This kit writes, in this order: the copy `Registers/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.pre-1207.md`; then the matrix itself, in three places only: line 14 (section 1's disposition bullet, one sentence appended), line 258 (DR-12, words appended at the end of its proposed-resolution cell) and one paragraph appended after the last line (section 6).** NOTHING ELSE in the project but your STATUS, HANDOVER and Step-0 kit copy under `Briefs/` and your lane `.tools/b2721d-x312/`. **NO JIRA REQUEST OF ANY KIND, NO MAIL, NO CODE BYTE, NO GIT VERB IN ANY REPOSITORY, NO RECORDS FILE (CLARIFICATIONS, BACKLOG, history), NO WORD OR PDF (the matrix has none), NO HEAVY SLOT, NO AZURE, NO LOG ANALYTICS WORD.** Owed item 385 is NOT ticked by this kit (the next records pass ticks it). MODEL per the slot MODEL-AND-LEVEL.

From Tuesday (the Datasec coordinator seat), Datasec / OXPd 2. **Your STATUS file is the channel and the wrap** (no mail, whatever the launch prompt says). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Every file, folder and line of yours carries `X312`, `x312` or `b2721d-x312`. Seats share one inbox and one process table; a STATUS, brief or pane naming another seat is not yours: never act on it. You never touch the M577, never run `az`, never start azbridge. No HPSM or HPSM-POC item. No device run, no tenant.

Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has.

DRAFTER'S CLOCK: drafted on 2026-12-07 from 05:42 AEDT by an in-session read-only drafter (commission B2721, lane D, DOCSD3). `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s455/d2721d/` holds its saved reads, the tool this kit runs (`seat-tools/b2721d.py`), its generator (`gen/mk.py`) and the prototype lane (`proto/`). **What the drafter RAN:** `gh api -X GET` of OXPd's main and open pull requests under OXPd's own `GH_CONFIG_DIR`; `shasum` of the three records files; `awk NR==n` over the matrix, the register and CLARIFICATIONS; the tool's `selftest`, `check`, `build`, `write` in the prototype lane only, with `B2721D_PROTO` set. Nothing was written in the project, Jira or GitHub.

## HOW THIS KIT WORKS (read first)
- **One tool does the work.** `b2721d.py` (in your lane after Step 0) holds the pin, the checks, the build and the write. You run its commands in order and read what it prints; you never edit it. A `STOP:` line from it is your `STOPPED: NEEDS TUESDAY <that line>`. It makes no network call and opens no `.env`.
- **The write is build-then-replace.** The whole new matrix is built and hashed under `<lane>/work/`, then the `.pre-1207` copy is made (no-clobber, compared byte for byte with your Step-0 before-copy), then the new file is written to `<matrix>.b2721d.tmp` beside the target and `os.replace`d, then re-hashed. The live matrix must read its pin (or, after the write, its recorded after-hash): another hash is a STOP (another writer moved it). The tool refuses a second write.
- **No line moves.** Edits are in place on lines 14 and 258; the paragraph goes after the last line (a blank line first). So every citation of a matrix line (118 and 284 in owed item 385; 258; 280) still points at the same line. The diff is exactly `14c14`, `258c258`, `284a285,286`.
- **The texts are frozen** below and checked by the tool against THE FROZEN TABLE (characters, lines, sha256, date fills). The one fill is `<<WRITE-DATE>>`, set by the tool from `date +%Y-%m-%d` (2026-12-07 or 2026-12-08; any other: STOP). Every added text is printable ASCII and passes ONE scan, `scan_line`: the project's own `scan_record` (a copy of `.tools/b1785/b1785.py`, loaded, never run) plus four rules of this tool (a B-number, a card id of any form, an IPv4 address, the words `seat`, `x312`, `x302`, `r430`).
- **Why this form (DERIVED, read at the program):** row 97 has no free cell. Its disposition is held by section 1 and by the matrix program (`DISP_RE`: exactly one of six forms, `ruled: C-143 answer <n>` among them, no room for a pointer); its item, kind and acceptance-test cells are copied or closed by section 1; its permission and capability cells are checked against the feedback text; its tickets are closed keys. DR-12's status is held by `STAT_RE` and its approval date by the program's rule, but its proposed-resolution cell is read by no check. Section 1 is free text read by no check. So the pointer lives in section 1 (read first, by a reader of any row) and in DR-12's proposed resolution (the record of row 97's ruling), and section 6 records the pass.
- **READING BUDGET (the seat's whole boot read):** this kit and `./CLAUDE.md` (12166 bytes): sum in the drafter's report. Read nothing else whole. `CLARIFICATIONS.md` (800885 bytes) is NEVER read whole: the tool checks its two quotes in-process. The matrix (76939 bytes) is NEVER read whole: open it only at the line a STOP names (`awk 'NR==<n>'`).
- **CONTEXT BAND.** At about 70% context start no new step; at about 75% stop at a safe boundary (no tool command running) and write `<project>/1_Project_Definition/Briefs/2026-12-07_B2721D_HANDOVER.md` (done / in hand / next / decisions a successor keeps, with every sha256 the tool printed), then end STATUS with `HANDOVER B2721D: next <step> | done <steps>`. The tool keeps its state in `<lane>/facts/`.

## RECORDED THROUGH (MEASURED by the drafter)
- **Frame.** `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (it holds `!`: single-quote every path; `1_Project_Definition` is not a git repository). `<lane>` = `<project>/.tools/b2721d-x312` (absent at drafting; control `b2706b-x302` present).
- **Owed item 385** (BACKLOG, open): "row 97 alone reads ruled: C-143 answer 8 with no pointer to the matrix's section 6, and outside section 6 the matrix nowhere says the design choice D19 is approved"; Done-when: "a pointer from row 97 (or from DR-12) to section 6 in a form the closed list of section 1 and the matrix program allow, with the program's check reading no problem after it". The finding is I-1 of the review of the documents pass of 2026-12-06 on owed item 378.
- **The lines now (each read at the pin by `awk NR==n`).** Line 14 ends `... A ruled item can still owe work under its tickets.` (once on the line); line 118 is row 97, disposition `ruled: C-143 answer 8`, tickets `OXPD2-84`; line 258 is DR-12, proposed resolution `Obtain the product decision; no speculative admin access`, status `ruled (C-143 answer 8)`, approval date `2026-11-30 (C-143)`; line 284 is section 6's one paragraph (it quotes both earlier cells whole); the matrix program reads 0 problems and the decision records read ruled 13, ruled in part 1, open 9.
- **Main** `89f9a3b54745131e1c96c8a56640d91e522d284e` (GET at 05:43, 0 open pull requests). This kit touches no repository path. The other lanes of this wave (A to C build in their own clones; E and F write notes in Tuesday's briefs) and a records seat on BACKLOG, CLARIFICATIONS and history do not write the matrix (the records files are not its file): they are NOT a bar, but a pane named `OXPd2-R...` writing under `Registers/` is (REFUSE 3).

## THE AUTHORITY (who decided; each quote checked by the tool against its C-entry at `check`)
- **C-191 (the approval of 2026-12-02 of DEV-14 to DEV-19).** His answer to question 38: "Q38 - yes but note these so we know". The register's DEV-16 row records it: "APPROVED: the product owner's approval of 2026-12-02 under OQ-6, C-191". D19 is the design choice DEV-16 records.
- **C-233 (the amendment of 2026-12-03).** His ruling: "a, Both, in the first build" (the default print and scan options editable on the panel and in the server console).
- **The coordinator's, NOT his:** every wording of the three texts; the reading that C-143 answer 8's "server-console design choice" is D19 (the matrix's own DR-12 said so before 2026-12-06: "the server-console design choice D19 under OQ-6 stays his"); the choice of line 14 and line 258 as the places of the pointer (Q1).

## THE SOURCES (MEASURED-BY-DRAFTER by `shasum -a 256`; rows 1 to 3 are copied into your lane and compared)
| row | sha256 | what | path |
|---|---|---|---|
| 1 | `2838dc159c884f005f7c82001a435e56e1c8a408f0bb119ca1df8f1edb25a43d` | the matrix (76939 bytes, 284 line feeds, ASCII) | `<project>/1_Project_Definition/Registers/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.md` (THE PIN) |
| 2 | `5e766b28f9b90f8f02b371e0acadee39b9f0cafd5e94a9e8d51924f1e868a078` | the project's text scanner | `<project>/.tools/b2687b-x293/proj_b1785_copy.py` |
| 3 | `d5beeddbc1258b9491ae697e34753a8affa014a2b3394cb4d8320d901501c5bf` | the matrix program (`check_matrix`) | `<project>/.tools/b2432b-r379/b2432b.py` |
| 4 | `849d4f2a92f963f2348d36175eca3c01dd18fbca44b673bb60c05a1a59981f4f` | the tool | `<d>seat-tools/b2721d.py` |

## THE TEXTS (frozen; `<<WRITE-DATE>>` is the one fill; the tool parses each block between its fence lines from YOUR Step-0 copy of this kit)
```
[[TEXT S1X]]
Row 97's ruling (C-143 answer 8) left the server-console design choice D19 to the product owner under OQ-6; he approved it on 2026-12-02 (the deviation register's row DEV-16, C-191) and amended it on 2026-12-03 (C-233), and section 6 says so and keeps the earlier wording of row 97's disposition and of DR-12's status whole.
```
```
[[TEXT DR12X]]
obtained: the server-console design choice D19 is approved as the deviation register's row DEV-16 on 2026-12-02 (C-191) and amended on 2026-12-03 (C-233), see section 6
```
```
[[TEXT MX6B]]
Amended by the documents pass of <<WRITE-DATE>> (owed item 385), after the review of the documents pass of 2026-12-06, whose finding was that row 97, read alone, points nowhere to this section. Row 97's disposition is not changed, because section 1 holds it to a closed list. Line 14 (section 1, the disposition bullet) gained one sentence that names row 97 and this section, and line 258 (DR-12) gained words at the end of its proposed resolution cell that say D19 is approved and point here. Every earlier word of both lines is kept; no other cell, line or count is changed.
```

## THE FROZEN TABLE (characters, lines, sha256 of each text, UTF-8, unfilled; MEASURED-BY-DRAFTER by `<d>gen/mk.py`; the tool re-parses YOUR copy at every command: a difference is a STOP)
| id | characters | lines | sha256 | writes into |
|---|---|---|---|---|
| S1X | 324 | 1 | `404731a21a329fead48ff1ddf00e9dc2988992589febaabab4f1d654b13bc716` | matrix line 14, appended at its end |
| DR12X | 168 | 1 | `2c0603efe804419d6c97725ce66b6bb9f447ea2576819ea2d2e34d3710116f9d` | matrix line 258, cell 4, appended at its end after `; ` |
| MX6B | 576 | 1 | `44b13643fcb9008d08733ba54b83a72bfb1658ea5f9f1b33bb2abe2397ca186d` | matrix, appended after line 284 under the existing `## 6. Amendments` |

## THE LITERAL EDITS (in the tool, not fills; each checked by `build`)
- line 14: `' ' + S1X` appended after `A ruled item can still owe work under its tickets.`
- line 258, cell 4: `'; ' + DR12X` appended after `Obtain the product decision; no speculative admin access`; every other cell kept; the cell count stays 9.
- after the last line: a blank line, then MX6B under the existing `## 6. Amendments`.
- The tool refuses unless `check_matrix` (the loaded copy) and its own closed-list check read 0 problems before AND after, the decision records read 23, 13, 1, 9 before and after, 282 of the 284 lines are unchanged and the two changed are 14 and 258, and no byte is above 126.

## SIBLINGS (LISTED, never edited by this kit; the drafter's reading)
- **Matrix line 273** still says the counts are "Each by the program `.tools/b2432b-r379/build_records.py`". Not edited.
- **`build_records.py`** (the generator of section 1's text and of DR-12's cell, in `.tools/b2432b-r379/`) would not reproduce lines 14 and 258 as this kit writes them; it was already not the source of the matrix after the passes of 2026-12-06. Not edited; named for the records pass.
- **The register's DEV-16** is not edited (the matrix says what the register says).

## HOLDS
- **No sentence that anything is ruled, measured, built, run or done that a read of yours, a record line or his recorded words do not show.** Every text you write is a frozen text with its fill; you add, shorten or reword nothing.
- **No Jira request of any kind**, not even a GET. **No records file:** `CLARIFICATIONS.md`, `BACKLOG.md`, `history.md`, `JIRA.md`, `CLAUDE.md` and `SETUP_RUNBOOK.md` are read only (owed item 385 stays `- [ ]`). **No history.md entry, even at wrap: STATUS only.**
- **Rewriting a records-class file:** the tool builds AND encodes the whole new content first (ASCII; the matrix holds no byte above 126, checked), writes a temp file beside the target, then `os.replace`s it; it never opens the live file for writing. Your `cmp` of `.pre-1207` against your before-copy is in Step 4.
- **Never set `B2721D_PROTO`** (the drafter's prototype switch).
- **Git identity is never overridden:** this kit lets you commit nothing; no git verb in any repository; your READY section says `no commit made`.
- **Every working clock you write is printed by `date`** (`python3 -I -B '<lane>/b2721d.py' status '<text>'` appends `<date> | <text>` to your STATUS).
- No person's name, card id, login or B-number in any file you write in the project but your STATUS (the tool's `scan_line` holds the texts to that).
- This kit builds no C# and no JS: no compile step applies (the drafter's tool was run in a prototype lane; no frozen text was compiled because none is code).

## THE WORK
Quote every path (the project path holds `!`). No `cd`. `python3 -I -B` for every Python call. Run each tool command as `python3 -I -B '<lane>/b2721d.py' <command> > '<lane>/logs/<name>.log' 2>&1; echo rc=$?` (nothing piped), then print the log, so each rc is the tool's own.

**PRIOR-WORK CHECK** is the tool's `check` (Step 2): `owed item 385` in the before-copy 0 (control `owed item 378`: at least 1), `## 6. Amendments` once, owed item 385 open in BACKLOG, no `.pre-1207` file. Your STATUS carries the counts in a `PRIOR WORK` section.

**Step 0 (REFUSE checks, then the lane).**
1. `date`; `date +%Y-%m-%d` (2026-12-07 or 2026-12-08; any other: `STOPPED: NEEDS TUESDAY the clock reads <date>`). WORK DONE = Step 0 + 30 minutes; HARD STOP = the slot HARD-STOP.
2. `tmux display -p -t "$TMUX_PANE" '#{pane_id} #{@cockpit_name}'` prints your pane and `Datasec/OXPd2-X312`; `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` printed whole into STATUS. REFUSE 3 applies.
3. REFUSE 1, 2 and 5, in that order, before anything is made. `command -v python3`; `df -g /Volumes/Datasec_DEV` (STOP under 25 GiB free); the model id your session reports.
4. `umask 077; mkdir -p '<lane>/before' '<lane>/facts' '<lane>/work' '<lane>/logs' '<lane>/_quarantine'`.
5. `cp -n` this kit (Tuesday's path in your launch line) to `<project>/1_Project_Definition/Briefs/2026-12-07_B2721D_SEAT-X312_oxpd2-matrix-385-row-97-pointer.md`; `cmp` the two (rc 0); `shasum -a 256` both. This copy is the kit the tool reads.
6. `cp -n '<d>seat-tools/b2721d.py' '<lane>/b2721d.py'`; `cp -n` SOURCES rows 2 and 3 into `<lane>/`; `shasum -a 256` each equals rows 4, 2 and 3.
7. `cp -n` SOURCES row 1 into `<lane>/before/` (same base name); `shasum -a 256` equals row 1. **This is the pin: another hash is a STOP.**
8. Write the STATUS (path below) with first line `DOCS B2721D: PENDING`, then `python3 -I -B '<lane>/b2721d.py' status 'Step 0 done'`.

**Step 1 (selftest).** `... selftest`. Its last line must read `SELFTEST: 23 cases, 0 FAIL` (the drafter's prototype printed exactly that). Any `FAIL` is a STOP.

**Step 2 (check; read-only).** `... check`. It checks the frozen table, the slot WRITE, the before-copy against the pin, the live matrix against the pin, PRIOR WORK, the two quotes against their C-entries, the register's DEV-16 line, item 385 open, the program's reading before the build, and a dry build. It prints a `PRIOR WORK:` line and one line starting `CHECK OK:`. The drafter's prototype printed:
``CHECK OK: texts 3 frozen; quotes 2 found; register DEV-16 line holds APPROVED C-191 C-233; pins 1 equal; program problems before 0 (rows 160, trace 51, records 23); counts (23, 13, 1, 9); item 385 open; dry build 78008 bytes``

**Step 3 (build; writes only in `<lane>/work/` and `<lane>/facts/`).** `... build`. The drafter's prototype printed (date 2026-12-07):
``BUILD OK: matrix c57d7ea0d2a7 (78008 bytes; hunks 14c14 258c258 284a285,286); date 2026-12-07; added texts scanned 0 problems` and `PROGRAM: check_matrix problems before 0, after 0; closed-list problems before 0, after 0; rows/trace/records (160, 51, 23); decision records ruled/in part/open (13, 1, 9)``
(the hash holds for a build dated 2026-12-07 only: the date is in the text; the byte count holds for any date of ten characters). Then READ: `diff '<lane>/before/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.md' '<lane>/work/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.md'` printed whole into STATUS (exactly the three hunks above).
Under slot WRITE HOLD stop here with the last line `DOCS DRY RUN ONLY: matrix built in the lane, nothing written`.

**Step 4 (WRITE; slot WRITE only).** First re-read the panes (REFUSE 3). Then `... write` once. It prints `WRITE OK at <date>: ...`, the three `HUNK` lines and `MANIFEST <sha256>`. Then `cmp` the `.pre-1207` copy against `<lane>/before/` (rc 0), the `diff` of the `.pre-1207` copy against the live matrix printed whole into STATUS, and `... check` is NOT run again (it refuses a written file by design). A STOP after the write: write nothing more; STATUS names what is written (`<lane>/facts/writes.json`).

**Step 5 (STATUS).** Rewrite STATUS whole (build it in `<STATUS>.tmp`, then `os.replace`): first line `DOCS B2721D: <PLACED|DRY|HELD>`; sections `Questions`, `BLUF`, `Step 0` (clocks, panes, the copies with sha256), `Step 1`, `PRIOR WORK`, `CHECK`, `BUILD` (the BUILD OK and PROGRAM lines and the diff), `WRITE` (the WRITE line, the file's sha256 before and after), `NOT RUN`, `FOR TUESDAY` (at least: owed item 385 is ready for its tick by the next records pass; the SIBLINGS), `Deviations`, `Manifest`; a READY without a PRIOR WORK section is returned. Last line exactly one of the forms below.

### Chain step inputs
| step | inputs | produced by / exists at BASE |
|---|---|---|
| 0 | this kit, SOURCES rows 1 to 4 | BASE |
| 1 | `<lane>/b2721d.py`, the two copies, the kit copy, `<lane>/before/` | step 0 |
| 2 | the kit copy, `<lane>/before/`, the live matrix, the register, `CLARIFICATIONS.md`, `BACKLOG.md` (read only) | step 0, BASE |
| 3 | `facts/check.json`, the frozen texts, `<lane>/before/`, `date` | step 2, the kit copy |
| 4 | the live matrix, `<lane>/before/`, `facts/build.json`, `work/`, the slot WRITE | steps 0, 3 |
| 5 | every print above | steps 0 to 4 |

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY <one question>`; items 1, 2 and 5 before the lane is filled, item 3 at Step 0 item 2, items 4 and 6 as they arise and before the write)
1. On Tuesday's kit (the path in your launch line): `/usr/bin/grep -c -E '_{4}'` prints a number other than 0 (the unstamped kit holds 8 such lines: the seven slots of the Stamp and the READ-WHOLE line; a stamped kit holds none); the last line does not start `READ-WHOLE-BY-TUESDAY: DONE`; the slot WRITE reads other than HOLD or WRITE.
2. `<lane>` exists, or `<project>/1_Project_Definition/Briefs/` holds a file whose name holds `B2721D` or `X312` (at drafting each 0, case-blind), or the `.pre-1207` path exists.
3. A pane other than yours whose name holds `OXPd2-R` (an OXPd records seat) or `OXPd2-X312`; any pane or process writing under `Registers/`. Build panes (`OXPd2-X...`, in their own clones) are named in STATUS and are not a bar.
4. Any `STOP:` line from the tool.
5. `env | /usr/bin/grep -c 'B2721D_'` prints a number other than 0 (control: `env | /usr/bin/grep -c '^PATH='` 1).
6. The slot RULINGS-NEW names a row of his on this project after the drafting that bears on D19, DEV-16, DR-12, row 97 or section 6, and does not say what to do with it.
(Item 5 read as the seat acts on it: on a correctly stamped kit the count prints 0 and does not fire; item 1 is the same: its count prints 0 on the stamped kit.)

## THE PARTITION (from both sides)
**OWNED by you (closed list):** `<project>/1_Project_Definition/Registers/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.md` (only the three places above); its new `.pre-1207` copy; `<lane>/**`; `1_Project_Definition/Briefs/2026-12-07_B2721D_X312_STATUS.md`, `2026-12-07_B2721D_HANDOVER.md` and your Step-0 kit copy. Any other path: prove it serves item 385 or STOP.
**NOT yours:** every records file; every other file of `Registers/` (the register included) and of `Design/`; every earlier `.pre-*` copy; `Analysis/`, `Review/`; every other `.tools/b*` lane (`.tools/b2432b-r379/` and `.tools/b2687b-x293/` are read and copied only); the code repository and every clone (lanes A to C of this wave own build paths and Server, UniversalPrint, SharePoint paths); every Jira issue; the decision store; Tuesday's briefs.

## STATUS FILE AND LAST LINE
`<project>/1_Project_Definition/Briefs/2026-12-07_B2721D_X312_STATUS.md`. **Last line, exactly one of:** `READY B2721D: <the first 40 hex of the MANIFEST sha256> | matrix lines 14 and 258 amended, section 6 paragraph appended | word pdf none | jira none` | `DOCS DRY RUN ONLY: matrix built in the lane, nothing written` | `HANDOVER B2721D: next <step> | done <steps>` | `STOPPED: NEEDS TUESDAY <one question>` | `WORKING: <step>, <time>` (interim; the time printed by `date` in the same command).

## STANDING LINES
PRIOR-WORK CHECK as above (a READY without `## PRIOR WORK` is returned unread). No message to any human (no mail, no board post, no Jira text). No Jira request. Never skip a failure. Never delete (quarantine into `<lane>/_quarantine/`). Not run = NOT RUN. A FROZEN text or check is never changed by you. No invented fact: every statement about a ruling carries its C-entry or UNMEASURED. Shell: no `cd`; absolute single-quoted paths; `python3 -I -B`; `/usr/bin/grep` with a positive control per count; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. NOTHING is deployed, released or sent. No Azure, no spend, no printer, no tenant, no device. No HPSM item.

## FOR TUESDAY AND FOR RECORDS (what this kit does NOT do)
- **FOR RECORDS: the tick of owed item 385** (its Done-when is "this item stays open until it lands"; this kit's READY is that landing) and its C-entry naming the three places.
- **FOR RECORDS or a later documents pass:** the SIBLINGS above.
- **No Word or PDF is made, so no Jira attachment is owed.** No Log Analytics word is written by this kit.

## THE LAUNCH (Tuesday's; the seat runs on Opus: the project's `CLAUDE.md` line 7 names the newest Opus for every agent on the project, `claude-opus-5-5` by `/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17; gate class G2 "docs" by `fleet/specs/model-routing.md` line 109; NO heavy slot: no build, no test, no repository; launch only when no OXPd records pane runs)
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X312 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2721D_SEAT-X312_oxpd2-matrix-385-row-97-pointer.md'"`
(B2706B's form with this kit's path and pane name; NOT run by the drafter. Ports: none. Sized at 15 to 30 minutes of one Opus seat. **Seat id:** `ls tuesday/briefs | /usr/bin/grep -c -i X312` printed 1 before this kit was written (commission B2721, which names it); control `X302` printed 4.)

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1 (STOP-CLASS, where the pointer lives):** default: section 1's disposition bullet (line 14) AND DR-12's proposed-resolution cell (line 258), plus a paragraph in section 6. Alternative A: line 258 only (a reader of row 97 who does not open section 1 or section 4 then still finds nothing). Alternative B: line 14 only (the record of the ruling then says nothing). Row 97's own disposition stays as it is under either: the closed list and the program allow no pointer there; a third form (a new closed-list form) changes the program and goes to a different lane.
- **Q2 (the claim in the texts):** default: the texts say D19 "is approved as the deviation register's row DEV-16 ... (C-191)" and "amended ... (C-233)", the words the matrix's own section 6 already carries. Alternative: say only "see section 6" (a shorter pointer that states no fact).
- **Q3 (names):** `X312`, `b2721d-x312`, pane `Datasec/OXPd2-X312`, suffix `.pre-1207` (default).
- **Q4 (window):** READY by Step 0 + 30 minutes; HARD STOP per its slot (default: Step 0 + 60).

## Stamp
Tuesday stamps; leave every slot as it stands. The unstamped copy reads 8 slot lines (the seven below and the READ-WHOLE line).
- STAMP (what Tuesday read whole and re-printed at source, and the clock): Tuesday s455 read this kit whole (Read tool, lines 1-161) and the drafter report whole, 05:50; printed at source: the matrix at the pin 2838dc15 and the tool 849d4f2a (shasum); matrix lines 14, 118, 258 and 284 as the kit quotes them; the deviation register's DEV-16 cells 'APPROVED: the product owner's approval of 2026-12-02 under OQ-6, C-191' and 'AMENDED: the product owner's ruling of 2026-12-03, C-233'; the quotes 'Q38 - yes but note these so we know' in C-191 and 'a, Both, in the first build' in C-233; stamp_check 42 of 42; Briefs/ files named B2721D or X312: 0.
- RULINGS-NEW (his OXPd board rows after the drafting that bear on D19, DEV-16, DR-12, row 97 or section 6, and what to do with each): none: the live board shows 0 messages of his on 2026-12-07 (kam_rulings_today, read just before this stamp).
- QUESTIONS (Q1 to Q4: each default kept, or the re-draft it needs): every default kept. Q1: line 14 AND line 258, plus the section 6 paragraph (Tuesday's decision, not the product owner's). Q2: the texts state the approval and the amendment, as section 6 already does. Q3 names as drafted. Q4 READY by Step 0 + 30 minutes.
- WRITE (HOLD or WRITE): WRITE
- MODEL-AND-LEVEL (the model id and level): claude-opus-5-5 (models_latest.json), level opus, gate class G2 docs
- HARD-STOP (an absolute clock): 07:05 AEDT on 2026-12-07 (stamp clock + 75 minutes)
- PANES (the panes at the stamp, printed): at the stamp: %0 tuesday %1519  %1520 Build seats X309, X310 and X311 may be launched beside this one: no bar (REFUSE 3). No records seat is launched while this one runs.
READ-WHOLE-BY-TUESDAY: DONE (s455, 05:50)
