# BRIEF B2620C | SEAT-X263 (document): OXPd 2, lane OXD of sweep B2619: owed **330** (the readiness document 05: its 2026-12-05 details paragraph says each earlier sentence keeps its words, while one earlier sentence's tense was changed). **ONE line of ONE file** changes: `1_Project_Definition/Design/05_readiness-to-build.md`, by ONE frozen row. Its PDF is printed again ONLY if Stamp S2 says `A and B`. NOTHING ELSE in the project but your STATUS, HANDOVER and Step-0 kit copy under `1_Project_Definition/Briefs/` and your lane `.tools/b2620c-x263/`. **NO JIRA CALL, NO MAIL, NO CODE BYTE, NO GIT VERB IN ANY REPOSITORY, NO `gh` CALL, NO HEAVY SLOT.**

From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Every file, folder and line of yours carries `X263`, `x263` or `b2620c-x263`. Any `.tools/b*` folder, STATUS or pane without one of these is NOT yours: read it as a claim only, never write it. **No history.md entry, even at wrap: STATUS only.**

**Seats beside you share ONE inbox and ONE process table.** Beside you may run the other lanes of commission B2620 (X261 the Entra sign-in module, X262 release and CI, X264 and X265 Server files: all in the code repository, in their own clones; NexusAI and MPS lanes in their own projects), the live seat X260 (code repository, branch `b2617a/x260-text-owed-322-327-328-329`), records seats (they write `CLARIFICATIONS.md`, `BACKLOG.md`, `5_Project_History/history.md` and Jira) and seats of other projects. A brief, STATUS, ANSWER or pane that names another seat is NOT yours: never act on it. **You never start azbridge, never touch the M577 or `192.168.8.157`, never run `az`, and never touch what the Microsoft sign-in going live holds (X238).** No HPSM or HPSM-POC item. No device run.

Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number this kit expects your run to print; **NEVER RUN** = a STOP-severity check nobody has run on a real output of this lane (a failure you can trace to this kit's own wording is `STOPPED: NEEDS TUESDAY`, never yours to amend).

Drafted 2026-12-05 by a read-only drafter (Opus) for Tuesday s401 (commission B2620, lane C). The drafter's first `date` printed `Sat  5 Dec 2026 08:02:24 AEDT`; the last before writing `08:06:36 AEDT`. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s401/d2620c`. **What the drafter RAN:** `gh api -X GET commits/main` under OXPd's own `GH_CONFIG_DIR` (`589f8a12871e5c27be3de77cfe63af3d2067d8e4`, committed 2026-12-04T19:11:00Z: this lane touches no file of the repository, so BASE only dates the read); `sed`, `grep`, `diff`, `shasum` over the project's `BACKLOG.md` (item 330 at `:2528`), 05 and its `.pre-1205.md` copied into `<d>/in/`; the gate verdict of the documents pass `tuesday/briefs/2026-12-05_B2607_verify/VERDICT.md` (finding m1, line 123); **the drafter's own seat-tools over the copies:** `fix330_x263.py` `apply` and `check` for both rows (`<d>/proto/r.md`, `<d>/proto/t.md`: 8 of 8 CHECK PASS each) and `control` (3 of 3 FIRED); the project scanner's `scan_record` (a `cat` copy, `<d>/scan_copy.py`) over both frozen new texts and both changed lines (0 problems each; controls FIRED); X256's own `pdf05_x256.py` (a `cp -n` copy) over each prototype (`<d>/proto/b/`, `<d>/proto/bt/`: pandoc rc 0, Chrome rc 0, 19 pages each); `pdf330_x263.py` over both prototype PDFs (PASS) and over the live 05 PDF as its control (2 FAIL, FIRED); `disjoint2620c.py` (`<d>/disjoint.txt`). **What the drafter did NOT run:** no write in the project; no Jira call; no device, tenant or Azure call; no HTTP to any hosted host; no build or test.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (it holds `!`: single-quote every path). `<05>` = `<project>/1_Project_Definition/Design/05_readiness-to-build` (`.md`, `.pdf`, `.pre-1205.md`). `<lane>` = `<project>/.tools/b2620c-x263` (absent at drafting: `ls '<project>/.tools' | grep -c -i -E 'x263|b2620'` printed 0, control `x25` 9; MEASURED). `<src>` = `<d>/seat-tools/` (READ and COPY only). **`1_Project_Definition` is NOT a git repository** (the code repository's top level is `<project>/2_Project_Files`, MEASURED `rev-parse --show-toplevel`): **you run NO git verb and NO `gh` call.** **No port. No heavy slot** (no build, restore or test). Under S2 `A and B`, pandoc and Chrome are your only heavy processes: ONE at a time, each in its own session, ended by pid (the program does this and prints the pids).

model: **claude-opus-5-5** (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `grep -n -F`). Why Opus: `<project>/CLAUDE.md:7` (every agent on this project runs on the newest Opus, C-56; MEASURED `sed -n 7p`), over the routing table's C2 row (`fleet/specs/model-routing.md:92`). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE G2 gate** (`fleet/specs/model-routing.md:109`, row G2 "docs"): one wording line in a design document, no product code, nothing deployed, no security surface (Q-C3). **Round count: NO GO 0 of 2 on this lane; this is round 1 of 2.**

## THE AUTHORITY (quoted from the records, never paraphrased)
- `<project>/BACKLOG.md` item **330** (open, `:2528`, MEASURED `grep -n -E '^330\. '`; read it whole by `awk '/^330\. - \[/,/^331\. - \[/'` or to the end of its block): "Readiness document (after the documents pass of 2026-12-05): its new details paragraph says each earlier sentence keeps its words, while one earlier sentence's tense was changed". Where: "`1_Project_Definition/Design/05_readiness-to-build.md` line 312 against line 245 (the printers item)". Why deferred: "wording only; owed to the next touch of that document: the old words restored, or line 312 naming the one changed tense; this item stays open until it lands". Jira: none.
- The review of the documents pass (gate B2607, finding m1, Minor; RELAYED by the drafter's read of its line 123): row A1 changed "Which OXPd generation an M577 belongs to is still not established (C-39)." to "... was not established on 2026-11-21 (C-39)."; its proposal: "either restore the old words or make :312 say 'keeps its words, except the tense of the 2026-11-21 sentence in the printers item'".
- **Every D-line and Q-line below is Tuesday's choice as coordinator, none the product owner's.**

## BLUF
1. **Part A (default row R):** line 245's 2026-11-21 sentence gets its old words back (`was not established on 2026-11-21 (C-39).` becomes `is still not established (C-39).`), so line 312's claim is literally true: every line of the `.pre-1205.md` (310 of 310) stands as the prefix of its line in the new file. One line changes; 68270 bytes become 68261; sha256 `a4466175f37fffa4254e40833a2767f314d19a85432b1008d86692b10d2907ce` (MEASURED on the drafter's copy; no date is written, so the hash holds on any day).
2. **Part B (only if S2 says `A and B`):** 05's PDF printed again from the new `.md` by the documents pass's own method (X256's `pdf05_x256.py`, byte copy): 19 pages, HP Forma DJR Office Regular and Bold (Menlo for code spans), colours `#0D293C`, `#475569`, `#FFFFFF` only (MEASURED on the drafter's prototype).
3. **Held / not here:** every other line of 05; `Design/02_*` (owed 299); every records file; Jira.

## PRIOR WORK (Step 2 prints this table, each row with the command that proves it; any row not as written: `STOPPED: NEEDS TUESDAY PRIOR WORK <row>`)
| row | command | at drafting (MEASURED) |
|---|---|---|
| P1 | `/usr/bin/grep -c -F 'belongs to was not established on 2026-11-21 (C-39).' '<05>.md'` | 1 (else: someone fixed or changed it: STOP) |
| P2 | `/usr/bin/grep -c -F 'belongs to is still not established (C-39).' '<05>.md'` | 0 (control: the same command on `'<05>.pre-1205.md'` prints 1) |
| P3 | `shasum -a 256 '<05>.md'` | `49eee915a6f02c399c98333f42546638381b51d3ecc90e5f9fefba39bf66afaf` (SOURCES row 1) |
| P4 | BACKLOG item 330 reads `- [ ]` (`/usr/bin/grep -c -E '^330\. - \[ \]' '<project>/BACKLOG.md'`) | 1 (control: the pattern `^329\. - \[ \]` prints 1) |
| P5 | `ls '<project>/1_Project_Definition/Briefs' \| /usr/bin/grep -c -i -E 'X263\|B2620C'` | 0 (control: `B2605D` prints 2) |
| P6 | `ls -d '<lane>'` | refuses (No such file) |

## READ WHOLE, BEFORE STEP 1
This kit; `<project>/CLAUDE.md`; BACKLOG item 330 whole; 05 lines 240 to 250 and 305 to 312 (`sed -n`); the gate verdict `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2607_verify/VERDICT.md` lines 40 to 60 and 116 to 124; THE TOOLS in `<src>` whole (`fix330_x263.py`, `pdf330_x263.py`, `edits_x263.json`; and under S2 `A and B` also `pdf05_x256.py`, 51 lines, and `style05_x256.html`). Nothing else is required.

## THE DECISIONS (each Tuesday's default; each a Question at the stamp; THE EDIT is FROZEN byte for byte)
- **D1 (which close):** row R, the old words restored (Q-C1). Why: the document's own convention keeps each earlier sentence and adds a dated update beside it (line 245's own 2026-11-21 update does so); with R, line 312 is true as written and no new sentence is needed. Row T (the alternative, also frozen and proved) keeps the new tense and makes line 312 name it.
- **D2 (the PDF):** Part A only, the commission's owned list being the `.md` only (Q-C2: the drafter recommends `A and B`, see there).
- **D3 (no new dated note):** the restore adds no update line; 05's 2026-12-05 details paragraph already describes the document as it stands after R (Q-C6).

## THE EDIT (FROZEN; `<src>/edits_x263.json`, rows R and T; applied by `fix330_x263.py apply`)
- **Row R (line 245; default):** old `Which OXPd generation an M577 belongs to was not established on 2026-11-21 (C-39).` new `Which OXPd generation an M577 belongs to is still not established (C-39).`
- **Row T (line 312; only if S4 answers Q-C1 `T`):** old `keeps its words as the record of what was known then. Sources:` new `keeps its words as the record of what was known then, except the tense of one sentence: in the printers item, the 2026-11-21 sentence that read "is still not established (C-39)" now reads "was not established on 2026-11-21 (C-39)". Sources:` (68270 bytes become 68448; sha256 `c76768654a9f08b44ab47ea21fe47b67d34a74fe793a9b034a8dd697bb85b17d`, MEASURED).
You apply exactly ONE row. You never edit a line by hand.

## THE SOURCES (MEASURED `shasum -a 256` at drafting; re-hash at Step 2: a difference in row 1, 2 or 4 to 8 is a STOP; row 3 under S2 `A and B` only)
| row | sha256 | what |
|---|---|---|
| 1 | `49eee915a6f02c399c98333f42546638381b51d3ecc90e5f9fefba39bf66afaf` | `<05>.md` (68270 bytes, 312 line feeds, ASCII: 0 bytes above 127) |
| 2 | `868e6adbee625829da1d899e9e8cc3c383187f0fb3ef602774cf28c40fb0f67b` | `<05>.pre-1205.md` (read only: the check's reference) |
| 3 | `58aa68bf71af67a4e92950b37346540f8031474e785c49c057ff88a0e2f066b9` | `<05>.pdf` (388777 bytes, the 03:26 print) |
| 4 | `5e766b28f9b90f8f02b371e0acadee39b9f0cafd5e94a9e8d51924f1e868a078` | the project scanner `<project>/.tools/b1785/b1785.py` (`scan_record`) |
| 5 | `70003708676c0777eeecf0a9e58026e3f716d65684093d1467576a508a507984` | `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-12-04_hp-fonts/HPFormaDJROffice-Regular.ttf` (Part B) |
| 6 | `d4a9a8514d2505c2554d3e669d4de18ec2f4f66ad20f9e5ac4c3ffeaeeed908f` | `.../HPFormaDJROffice-Bold.ttf` (Part B) |
| 7 | `96b2e5e430e2af46b9942d8289b988c3c5dbf32a7a0ab09b88f6f74d06efb39a` | `<project>/.tools/b2605d-x256/tools/pdf05_x256.py` (X256's; the `<src>` copy is equal) |
| 8 | `c25c984189572b5c0fe94d1acde50523ac68745360449893c5ccd7c721ad292b` | `<project>/.tools/b2605d-x256/tools/style05_x256.html` (X256's; the `<src>` copy is equal) |

## THE TOOLS (`<src>`; copy each into `<lane>/tools/` by `cp -n`, `cmp`, sha256 printed equal; never run in `<src>`)
| file | sha256 (MEASURED) | does |
|---|---|---|
| `edits_x263.json` | `5680305cb216b4e4e964c9c60609b0f0553925f0f84a625990dc13efb602bae0` | rows R and T |
| `fix330_x263.py` | `97291a064d7d17dd7bd82211adbb3d5029fa181d17e2217257d04d969f99fbdb` | `apply`, `check`, `control` (usage in its header) |
| `pdf330_x263.py` | `c8e0207abf7e7ce78f0057e86e0723be90cbe9e4ca3a6c40d81d42486f0f0d58` | Part B's text, font and page checks on a PDF |
| `pdf05_x256.py` | row 7 | Part B's print (pandoc, then Chrome; pids ended) |
| `style05_x256.html` | row 8 | Part B's print style (the program needs this exact file name beside the `.md`) |

## THE CHECKS (each saved under `<lane>/logs/`; a failure is a STOP of that step, never a re-worded check)
- **A-CTL:** `fix330_x263.py control '<lane>/tools/edits_x263.json' '<05>.pre-1205.md' '<lane>/before/05_readiness-to-build.md' '<lane>/scratch/ctl'` prints `CONTROLS 3 of 3 FIRED` (MEASURED on the drafter's copies).
- **A-CHK:** `fix330_x263.py check '<lane>/tools/edits_x263.json' R '<05>.pre-1205.md' '<lane>/before/05_readiness-to-build.md' '<lane>/work/05/05_readiness-to-build.md'` prints 8 `CHECK PASS` lines, among them `CHECK PASS keeps-words 310 of 310` and `CHECK PASS one line differs from before, line 245 (got [245])`, and `CHECKS PASS: 0 failed` (MEASURED on the drafter's copy). Under row T the line reads `keeps-words 309 of 310 (row T: ...)` and `line 312 (got [312])` (MEASURED).
- **A-DIFF:** `diff '<05>.pre-1205.md' <work .md>` prints the hunk lines `220c220`, `245c245`, `290c290`, `310a311,312` and no other (MEASURED for both rows).
- **A-SCAN:** a copy of SOURCES row 4 at `<lane>/scan_copy.py` (`cat > `, `cmp`, sha256 equal), loaded by `importlib`, never run: `scan_record` of the applied row's `new` text and of the whole changed line reads `[]` (MEASURED for both rows). Controls: `scan_record('a _by_kam_ line')` reads `['S-NAME']`; `scan_record('see /TUESDAY/x')` reads `['S-COORDPATH']` (MEASURED).
- **A-HASH:** the work `.md` sha256 equals THE EDIT's prediction for the applied row (R `a4466175...`, T `c7676865...`); a difference is a STOP.
- **B-PDF (S2 `A and B` only):** `pdf330_x263.py R <work pdf>` prints `PDF CHECKS PASS: 0 failed` and `pages 19` (MEASURED on the drafter's prototype); its control, the same command on `<lane>/before/05_readiness-to-build.pdf`, prints `PDF CHECKS FAIL: 2 failed` (MEASURED on the live PDF). **B-COLOURS:** the hex colours in the print HTML (`/usr/bin/grep -o -i -E '#[0-9a-f]{3,6}\b'`, sorted, unique) are `#0D293C`, `#475569`, `#FFFFFF` only, and `rgb(` reads 0 (MEASURED). **B-LOOK:** `pdftoppm -png -r 60` of the page holding `is still not established` (found by `pdftotext -f <n> -l <n>` per page) into `<lane>/scratch/`; look at it and say in STATUS what you saw.

## THE WORK
**Step 0.** `date` and `date +%d%b` (`05Dec` or `06Dec`; any other: `STOPPED: NEEDS TUESDAY the clock reads <date>`); `df -g /Volumes/Datasec_DEV` (STOP under 10 GiB); `command -v python3 pandoc pdftotext pdfinfo pdffonts pdftoppm`; the model id your session reports; REFUSE AT ONCE; copy this kit unchanged to `<project>/1_Project_Definition/Briefs/` (`cp -n`, `cmp`, sha256); create `<lane>` with `_quarantine/ logs/ scratch/ work/05/ tools/ before/`; STATUS first line `DOC B2620C: PENDING`, within your first 5 minutes; WORK DONE and HARD STOP clocks from `date -v+..M`.
**Step 1. Tools.** THE TOOLS into `<lane>/tools/` (sha256 each, equal to the table and SOURCES rows 7 and 8); the scanner copy; under S2 `A and B` the two TTF (rows 5, 6) and `style05_x256.html` into `<lane>/work/05/` (`cp -n`, sha256 equal).
**Step 2. Facts and PRIOR WORK.** Re-hash SOURCES; P1 to P6. Then `cp -n '<05>.md' '<lane>/before/05_readiness-to-build.md'` and `cmp` (and the `.pdf` likewise under S2 `A and B`). Then A-CTL.
**Step 3. Part A:** `fix330_x263.py apply '<lane>/tools/edits_x263.json' <row of S4> '<lane>/before/05_readiness-to-build.md' '<lane>/work/05/05_readiness-to-build.md'` (prints `APPLY 1 of 1 rows`); A-CHK, A-DIFF, A-SCAN, A-HASH. **PLACE A:** re-hash `<05>.md` (must still equal row 1, else STOP: someone wrote it); write the work bytes to `<05>.md.tmp-x263` beside it, `cmp` it against the work file, then `os.replace` it onto `<05>.md` (one `python3 -I -B -c` that does the three in order); re-hash `<05>.md` = A-HASH; `cmp` `<lane>/before/05_readiness-to-build.md` against SOURCES row 1 (`shasum`). STATUS `WORKING: part A placed` (time by `date` in the same command).
**Step 4. Part B (S2 `A and B` only):** `python3 -I -B '<lane>/tools/pdf05_x256.py' '<lane>/work/05'` (it reads the placed-equal work `.md`, writes `05_readiness-to-build.html` and `.pdf` there and prints `pandoc rc 0`, `chrome rc 0` and the pids it ended); B-PDF and its control, B-COLOURS, B-LOOK; `pdffonts` into STATUS. **PLACE B:** re-hash `<05>.pdf` (= row 3, else STOP); temp `<05>.pdf.tmp-x263`, `cmp`, `os.replace`; re-hash equal to the work PDF. STATUS `WORKING: part B placed`.
**Step 5. READY:** `<lane>/READY.manifest`: one line `<sha256>  <path from project root>` for `<05>.md` (and `.pdf` under B) and each file of `<lane>/tools/`, then `A row <R|T> checks 8 pass`, `B <pages> pages | B not run`; STATUS sections in this order: Questions, BLUF, Step 0, SOURCES, PRIOR WORK, THE CHECKS (each printed line), Part A (the diff hunks), Part B (or NOT RUN by S2), HELD, NOT RUN, FOR TUESDAY, Deviations; then the last line.
**THE CONTEXT BAND.** At about 70% of your context start no new Part; at about 75% stop at a safe boundary (a Part placed or not begun, no pandoc or Chrome process left) and write `1_Project_Definition/Briefs/2026-12-05_B2620C_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps) with last line `HANDOVER B2620C: next <part> <step> | done <parts>`.

## CHAIN INPUTS (each input exists at BASE or is made by an EARLIER step)
| step | inputs | made by |
|---|---|---|
| 1 | `<src>` files; TTF rows 5, 6; scanner row 4 | BASE (drafter's scratch, the reference folder, the project) |
| 2 | `<05>.md`, `<05>.pre-1205.md` (and `.pdf`); `fix330_x263.py` | BASE; Step 1 |
| 3 | `<lane>/before/05_readiness-to-build.md`; `edits_x263.json`; scanner copy | Step 2; Step 1 |
| 4 | the work `.md` of Step 3; style and TTF copies; `pdf05_x256.py`, `pdf330_x263.py`; `<lane>/before/05_readiness-to-build.pdf` | Step 3; Step 1; Step 2 |
| 5 | every placed file | Steps 3, 4 |

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any records file)
- 330: under row R, the 2026-11-21 sentence of 05's printers item has its old words again ("is still not established (C-39)"), so the 2026-12-05 details paragraph's "each earlier sentence keeps its words" holds for every line (310 of 310 earlier lines stand as the prefix of their line); under row T, line 312 names the one changed tense. 05's PDF printed again (or NOT, by S2). A records pass ticks 330 (no Jira).

## FOR TUESDAY
- **THE G2 BRIEF** (round 1 of 2): the manifest; A-CHK, A-CTL, A-DIFF and A-HASH; that no other line of 05 changed; under B, B-PDF and its control, `pdffonts`, B-COLOURS and the looked page.
- **Not done by this kit:** the records tick of 330; owed 299 (`Design/02_*`); anything in the code repository.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY <one question>`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` at least 1); the last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- `tmux display -p -t "$TMUX_PANE" '#{@cockpit_name}'` is not `Datasec/OXPd2-X263`, or more than ONE pane carries that name.
- **Any pane or process writing `Design/05_readiness-to-build*`.** Build seats X260, X261, X262, X264, X265 (code repository clones), the NexusAI and MPS lanes, records seats and gates are NOT a bar: name each.
- `<lane>` exists and no HANDOVER of B2620C names it; P1 to P6 not as written; any SOURCES row named a STOP differs.
- A tool would enter, list, stat or hash `Source_Documents/`, `3_Access_Keys/`, `4_Credentials/` or a key folder (stop before the call); a token printed by any tool.

## THE PARTITION (from both sides)
**OWNED by you (closed list):** `1_Project_Definition/Design/05_readiness-to-build.md`; under S2 `A and B` only, `1_Project_Definition/Design/05_readiness-to-build.pdf`; the transient temp `<05>.md.tmp-x263` (and `.pdf.tmp-x263`), gone by `os.replace`; `<lane>/**`; `1_Project_Definition/Briefs/2026-12-05_B2620C_X263_STATUS.md`, `2026-12-05_B2620C_HANDOVER.md` and your Step-0 copy of this kit. Any other path: prove it serves item 330 or STOP.
**NOT yours:** the code repository `<project>/2_Project_Files` and every clone (X260's eleven paths; lane A `src/Datasec.Suite.Identity.Entra/**` and its tests; lane B `build/**`, `.github/**`; lane F `src/Datasec.Suite.Server/Oxpd1/AgentRoute.cs`, `AgentFrameRecorder.cs`, `tests/Datasec.Suite.Server.Tests/AgentFrameRecorderCellTests.cs`; lane G `Oxpd1OnboardAgentVerb.cs`, `src/Datasec.Suite.Server/README.md`, `SecretPutEntraTests.cs`); `<05>.pre-1205.md`, `.pre-1205.pdf`, `.pre-1124b.*` (read only); `BACKLOG.md`, `1_Project_Definition/CLARIFICATIONS.md`, `history.md`, `5_Project_History/`, Jira; every other file of `Design/`; `.tools/b2605d-x256/` (read and copy only); the NexusAI and MPS projects. **Disjointness (MEASURED by `<d>/disjoint2620c.py`):** `pairs 155 overlapping 0`; `X260 paths counted 11`; its three controls FIRED.

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call.** Never skip a failure. **Never delete** (MOVE to `<lane>/_quarantine/`). Not run = NOT RUN. **A FROZEN row or check is never changed by you.** **No invented fact:** every statement about the M577, HP or a ruling carries its C-entry or UNMEASURED. Shell: no `cd`; absolute single-quoted paths; one simple command per Bash call; `python3 -I -B`; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. **Git identity is never overridden** (this kit commits nothing). NOTHING is deployed, released or sent. No Azure, no spend, no printer, no tenant, no device, no azbridge.

## HOLDS
- **No history.md entry, even at wrap: STATUS only.** No `CLARIFICATIONS.md`, `BACKLOG.md` or `JIRA.md` write.
- **The one live file you rewrite:** build AND ENCODE the whole new content first (the work file), write it to a temp file beside the target, then `os.replace` it; never open `<05>.md` for writing; 05 is ASCII and stays ASCII (A-CHK's `ascii` line); keep `<lane>/before/` as the byte copy of what you replaced.
- No sentence that anything is approved, measured on a device, built or sent. No person's name, card id, login or B-number in any file you write in the project (A-SCAN).
- Every working clock you write is printed by `date` in the same command that writes it.

## CLOCK AND HARD STOP
WORK DONE by Step 0 + 30 minutes (Part A only) or + 45 (A and B); HARD STOP by Step 0 + 90 (the stamp's S5 gives the absolute outer limit; whichever is earlier). No placing from HARD STOP minus 10. Sizing (DERIVED): Part A is one tool run and one replace; Part B one pandoc and one Chrome print (the drafter's two prototype prints each finished inside one tool call). If you finish early, say so.

## STATUS FILE AND LAST LINE
`<project>/1_Project_Definition/Briefs/2026-12-05_B2620C_X263_STATUS.md`. First line `DOC B2620C: <PENDING|PLACED|PARTIAL>`, rewritten after Steps 0, 3, 4 and 5. **Last line, exactly one of:** `READY B2620C: <40 hex> | 05 row <R|T> placed, checks 8 pass, controls 3 of 3 | pdf <19 pages placed|not run by S2> | jira none` (the first 40 hex of the sha256 of `<lane>/READY.manifest`, written last) | `HANDOVER B2620C: next <part> <step> | done <parts>` | `STOPPED: NEEDS TUESDAY <one question>` | `WORKING: <step>, <time>` (interim; the time by `date` in the same command).

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q-C1 (which close):** row R, the old words restored (default). Alternative: row T, line 312 names the changed tense; cost: a longer exception sentence, and the 2026-11-21 sentence stays re-tensed.
- **Q-C2 (the PDF):** Part A only (default: the commission's owned list names the `.md` only). Alternative `A and B`: the PDF printed again; cost: one pandoc and one Chrome run and a second owned file. Without it the 03:26 PDF shows the re-tensed sentence while the `.md` does not.
- **Q-C3 (gate):** ONE G2 gate (default). Alternative: no gate, the records pass reads A-CHK; cost: an unreviewed edit to a document the product owner reads.
- **Q-C4 (window):** WORK DONE Step 0 + 30 (A) / + 45 (A and B), HARD STOP Step 0 + 90 (default).
- **Q-C5 (names):** `X263`, `b2620c-x263`, pane `Datasec/OXPd2-X263` (default; `ls briefs | grep -c -i X263` printed 0 before this kit was written, control `X260` 3).
- **Q-C6 (no new dated note):** none (default). Alternative: a dated line saying the 2026-11-21 sentence's words were restored; cost: a fourth 2026-12-05 sentence about a same-day correction.

## Stamp
The unstamped copy of this kit reads 6 such lines (S1 to S5 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed; THE TOOLS' sha256 compared): STAMPED 08:31 AEDT 2026-12-05 by Tuesday s402. Kit read whole by the Read tool (146 lines) plus the drafter report head. Re-printed at the stamp: P1 1 (re-tensed sentence present), P2 0 with control on .pre-1205.md 1, P4 item 330 open 1 (control 329 1), line 312 holds 'keeps its words as the record of what was known then. Sources:' (Row T's OLD, present). SOURCES rows 1-6 sha256 equal to the table (first 12 hex compared: 49eee915a6f0, 868e6adbee62, 58aa68bf71af, 5e766b28f9b9, 70003708676c, d4a9a8514d25); THE TOOLS' five files equal (5680305cb216 edits, 97291a064d7d fix330, 96b2e5e430e2 pdf05 = row 7, c8e0207abf7e pdf330, c25c98418957 style = row 8). Who-decided: every D and Q line is Tuesday's; no product-owner or Kam ruling is cited.
- (S2) PARTS (`A only` or `A and B`): A and B. Tuesday overrides the default on Q-C2 (the drafter's recommendation): the PDF is printed again so it does not keep the re-tensed sentence the .md no longer has. Part B was prototyped by the drafter (19 pages, HP Forma, three colours, pdf330 PASS, control FIRED).
- (S3) STATE AT THE STAMP (no pane or process writing `Design/05_readiness-to-build*`; `<lane>` absent; SOURCES row 1 re-hashed): Panes at the stamp: one OXPd2 pane, Datasec/OXPd2-X261 (%1463, works in its own code clone under .tools/b2620a-x261, not Design/), plus Tuesday and two non-fleet panes; no pane named for Design/05. lsof showed no handle on 05_readiness-to-build, but that lsof count had no control that fired, so it is weak evidence: your REFUSE check on writers stands. <lane> .tools/b2620c-x263 absent. SOURCES row 1 re-hashed equal (49eee915...).
- (S4) Q-ANSWERS (Q-C1 IN WORDS, naming the row; Q-C2 to Q-C6): Q-C1 IN WORDS: row R, the default. Restore the old words of the 2026-11-21 sentence on line 245, 'is still not established (C-39).', so line 312's 'each earlier sentence keeps its words' is literally true; row T is NOT applied. Q-C2: A and B (see S2). Q-C3 default (ONE G2 gate). Q-C4 default (WORK DONE Step 0 + 45 for A and B, HARD STOP Step 0 + 90). Q-C5 default (X263, b2620c-x263, pane Datasec/OXPd2-X263). Q-C6 default (no new dated note).
- (S5) HARD STOP (absolute latest start; WORK DONE by; hard stop): Absolute latest start: 08:31 plus 60 minutes. WORK DONE by Step 0 + 45 minutes; HARD STOP Step 0 + 90 minutes.

**Launch (Tuesday), after the Stamp, no heavy slot, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X263 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2620C_SEAT-X263_oxpd2-readiness-05-owed-330.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X263` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-12-05_B2620C_X263_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s402 at 08:31 (kit whole by the Read tool; stamp checklist run)
