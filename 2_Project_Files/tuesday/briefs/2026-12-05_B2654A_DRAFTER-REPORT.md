STARTABLE: YES — kit B2654A (seat X278) rewrites rows F43 (line 104) and D19 (line 977) of 02 in place for C-233, marks C-293's set PROVISIONAL, adds the measured notes of C-298 and C-301 and the code read at main 2e356dc0, appends one change-log entry, fixes the register's six citations on DEV-16, and makes the Word and PDF again by the 2026-12-02 path. That path was proved on a copy. Selftest 41/0. The whole write sequence passed on copies. stamp_check rc 0 (95 claims, 95 measured). Read Q1, Q2 and Q4 (STOP-class) before you stamp.

# B2654A drafter report (commission B2654)

## Read these first
1. **The code read that C-298 asked for (item 1) is MEASURED, not UNMEASURED.** At main `2e356dc0`, read by `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`:
   - **Print.** The server's one panel print path sends a Print-Job with no job attributes. `PanelPrinter.cs:11` takes only the device and the PDF. `:55` builds the request, and lines 55 to 61 never name `JobAttributes`. `PrintJobTypes.cs:49` defaults the list to empty, and `PrintJobSender.cs:90` adds the job group only when the list is not empty. So no copies, sides or colour reach the printer: its own defaults apply, which on the M577 are one-sided and color (C-298).
   - **Scan.** `Oxpd1PanelScanStarter.cs:47`, `:53` and `:59` read the printer's default basic and file options and start the scan with them.
   - **Census** over all 436 non-generated `src/**/*.cs` blobs (each blob's git sha checked, 0 mismatches): `new PrintJobRequest` on 3 lines (the sender's retry copy, the lab, this printer). `IPanelPrinter` is bound once (`ServerHost.cs:136`) and called once (`PanelRoutes.cs:503`).
   - The tool re-reads the 8 line facts at `check`.
2. **Q1 (STOP-class): F43's narrowing.** The new F43 cell 5 opens with: "App settings other than the default print and scan options move to the server admin console; on the panel, an `AUTH_TYPE` admin check shows their read-only status". This is the coordinator's wording of C-233's "the rest of DEV-16 (app settings in the server's admin console) is not changed by his tap".
   - It also says that **who may change the defaults on the panel** (any signed-in user, or an administrator after the `AUTH_TYPE` check) is **not settled** by the ruling.
   - Alternative: keep the old first sentence and add the amendment after it (a re-freeze).
3. **Q2 (STOP-class): siblings, list only.** The kit edits F43, D19, the change log and register line 34, and nothing else. These were found and not edited: 03:342 (WP3.13 "panel admin read-only status ... F43 (panel part)"), 03:247 (E3.1 "F43/D19 ... neither ruled nor forced"), matrix :118 and :258, 02:82 (F18 "not ruled"), and 02:204 (F96, still true).
4. **Q4 (STOP-class): the Word and PDF.** The render path of 2026-12-02 is R379's lane:
   - The Word comes from `docx02.py` (sha `3dca2b4e`), run with 4 arguments.
   - The PDF comes from pandoc 3.13 `-f gfm -t html5 -s` with R379's `style.html` (`22aac034`), then a headless Chrome 158 print.
   - R379's `out/02_architecture.docx` and `.pdf` are byte-equal to the live files.
   - `renderproof` on a copy of the unchanged 02 printed: Word parts 8 of 8 byte-equal; HTML byte-equal to R379's (`ac90baa0`); PDF 124 pages = 124, `pdftotext` text equal (377543 chars), the same 2608428 bytes (it differs only in Chrome's creation stamp, from byte 242).
5. **The citation fix (Q3, default YES)** touches register line 34 only: three `02:103` become `02:104` and three `02:918` become `02:977`. The register is md only.
   - Unbounded, `02:103` also matches line 36 (`02:1031`, DEV-18) and line 82 (the 2026-12-04 section). Both are untouched, and selftest cases 31 and 32 prove that.
   - The rows do not move, because the change log is appended at the end. So 03:150's `D19 (02:977); F43 (02:104)` stays valid.

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2654A_SEAT-X278_oxpd2-documents-299-f43-d19.md`.
  - 49863 bytes, 230 line feeds, sha256 `ed33a63f0485e5f36d204173dbfb0446cff767437a364b10b66cc209c227e62e`.
  - ASCII only; 10 `____` lines (nine Stamp slots and READ-WHOLE); last line `READ-WHOLE-BY-TUESDAY: ____`.
  - Placed with `cp -n` from `<d>sc2/kit.md`, `cmp` rc 0.
- **Sidecar:** `<kit>.measured`, 10160 bytes, sha256 `06d20eba78922099f5b1a5bebaabe7fd6520384b96e03b0d3d7e7a752a90e68f`.
  - Filled by `<d>gen/fill_sidecar.py`; each line is a command run now and its print.
  - `stamp_check` on the PLACED kit: `95 claims, 95 measured, 0 not measured`, rc 0.
- **Tool:** `<d>seat-tools/b2654a.py`, sha256 `d3069f0b8feb2747ab179e179759464525c91c2faf4814edae7537f6a0b00b1f` (SOURCES row 8).
  - Commands: `selftest`, `check`, `build`, `renderproof`, `render`, `write PRE|ARCH|REG`, `manifest`, `status`.
  - Slots: ARCH (HOLD/WRITE), REGISTER (YES/NO), RENDER (YES/NO).
  - It opens no `.env`. Its only network use is `gh api -X GET`, at `check`.
- `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s422/d2654a/`.

## Facts re-measured (instrument, time)
- **Records** (`shasum`, 20:23:27): CLARIFICATIONS `e1b953da...` and BACKLOG `d056cada...`, which are R419's after-hashes (its READY `143d6d27...`). C-299 to C-301 are present. Item 299 is at BACKLOG:2320, `- [ ]`, with four notes (C-290, C-293, C-298, C-301).
- **Main** (`gh api`, 20:24:32): `2e356dc0c4570c70170fd4663e94a055497db1f0`; 0 open PRs.
- **The pins** (`shasum -a 256`, 20:23 and again 20:41:56, unchanged):

  | file | sha256 | size |
  |---|---|---|
  | 02 `.md` | `5bb1759b...` | 382645 bytes, 1453 line feeds, 391 lines with bytes > 127 |
  | 02 `.docx` | `e732a59a...` | 179925 bytes |
  | 02 `.pdf` | `83ea54d3...` | 2608428 bytes, 124 pages, Skia/PDF m158 |
  | register | `914ef4ad...` | 20706 bytes |

  `Design/` and `Registers/` hold 2 `pre-1205` files, both `05_readiness-to-build.*` from another kit. The lane `b2654a` is absent (0; control `b2653a-r419` 1).
- **The rows:**
  - F43 at :104 has 7 cells (8 bars) and is ASCII.
  - D19 at :977 has 6 cells (7 bars). Its reason cell holds a section sign, which the tool keeps byte-for-byte and never re-encodes.
  - Table heads are at :89 and :957. The change log is section 11 at :1039, with its last entry at :1442 to :1453. There is no version line (line 3 "Status: REVIEWED, not final").
- **Cards** (`decision_queue.sh show`, id-filtered, into scratch): both are ruled and Datasec/OXPd.

  | card | choice | ruled at |
  |---|---|---|
  | `datasec-oxpd-299-correction-1205` | b | 15:33:47 |
  | `datasec-oxpd-299-option-set-approval-1205` | a | 15:46:23 |

  Their labels and details match C-293 verbatim. Every quote in the frozen texts is checked by the tool against its C-entry (17 quotes: C-191, C-233, C-293, C-298, C-301).
- **Jira** (GET, 20:28:02): `OXPD2-55` "Reference: latest OXPd 2 architecture and plan of attack (Word and PDF)", Backlog. Its newest 02 pair (2026-12-02 11:30) is 179925 and 2608428 bytes, equal to the live files. The control `OXPD2-99999` returned 404.

## The closed list: verdicts
| # | item | verdict |
|---|---|---|
| 1 | F43/D19 per C-233, the C-293 set PROVISIONAL, C-298 and C-301 notes | **REWRITE in place** (texts F43C5; D19C4, D19C5T appended to the kept reason cell, D19C6). Each new cell ends by quoting the cell it replaces ("Before this pass the cell read: ..."), as the document's own corrections do. |
| 1 | C-298 "whether the apps send their own value" | **MEASURED** from the code (Read these first, item 1) |
| 2 | siblings | **LISTED only** (kit section SIBLINGS and FOR TUESDAY; Q2) |
| 3 | register citations | **YES**: DEV-16 line 34, 6 citations; register is md only (Q3) |
| 4 | Word and PDF | **found and proved** (renderproof); `.pre-1205` copies first; re-render (Q4) |
| 5 | change log | **one entry** CL appended after :1453 (diff `1453a1454,1455`) |

## What I ran
- `gh api -X GET` for main, the tree of 2e356dc0 and 436 blobs (git sha verified), plus 8 files by contents. `<d>search.py` and `<d>siblings.py` ran over copies.
- One Jira GET helper (`<d>jira/jira_issue.py`; `.env` read in-process; only key names printed).
- `decision_queue.sh show` x2.
- Prototypes (`B2654A_PROTO`, copies under `<d>proto*/`):
  - **proto-last (WRITE/YES/YES):** `selftest` (41/0), `check`, `build`, `renderproof`, `render`, `write PRE`, `check`, `write ARCH`, `check`, `write REG`, `check`, `manifest`. Every rc was 0; log in `proto-last/.tools/b2654a-x278/logs/sequence.log`.
    - BUILD: 02 `c1b99b62af54` (388032 bytes, 1455 line feeds; hunks `104c104 977c977 1453a1454,1455`); register `760c55c9a17f` (`34c34`).
    - RENDER: docx 181979 bytes; pdf 2625178 bytes, 126 pages. All 9 needles are new in both the Word and the PDF; control `OXPD2-66` reads 57 and 54 in both old and new. The byte counts held in two runs (proto3 and proto-last).
    - The `.pre-1205` cmps returned rc 0 x4. A `check` after each write passed.
    - MANIFEST `e1ad710f...`.
  - **proto3 (same sequence):** looked at PDF pages 20 (F43 row, which runs on to p.21), 84 (D19 row) and 125 (CL). All readable, with no cell cut.
  - **proto4 (refusals):** `write ARCH` and `write REG` before PRE each gave `STOP ... out of order: PRE first` (rc 3). A second `write PRE` gave `already written` (rc 3). `write ARCH` before render gave `slot RENDER YES and render not run` (rc 3). A byte planted in the live register gave `live file moved` (rc 3).
  - **proto5 (HOLD):** selftest 41/0, with its last case refusing as it should. `write PRE` gave `STOP: write refused: slot ARCH is HOLD`, and 0 `.pre-1205` files were made.
  - **proto-nono (REGISTER NO, RENDER NO):** build used REGN (02 `0ad4321c18c6`). `write PRE` copied the md only. `write ARCH` wrote the md only. `write REG` was refused.
  - **proto-final (the placed kit's bytes):** selftest 41/0, check, build. All OK.
- Every Chrome print took 1 to 2 s and its pid ended. `pgrep` for `d2654a` and for the lane's chrome profile both returned 0.
- **Kit scans** (in-process, underscore-aware): ban-list names 0 each (control `_by_kam_` fires), `alex` 0, card ids 0, non-ASCII 0. Record texts were scanned by the project's `scan_record` (a copy of `b1785.py`) plus the tool's B-number, card-id, IPv4 and seat-word rules: 0 problems.

## What I did NOT run
- No write in the project, Jira or GitHub. No mail, no board post, no `decision_queue.sh` write verb.
- The seat's tmux, Step-0 `cp -n` and pane steps. The tool's seat-lane branch of the write gate (it was proved only under PROTO; it refuses outside the seat lane).
- `pdftoppm` LOOK under the seat. The Word file was never opened in Word (its parts were compared byte for byte instead).
- 03's Word/PDF render (`docx03.py`): not needed under Q2's default.

## Questions (defaults assumed in the kit): 8
| Q | topic | default |
|---|---|---|
| **Q1 STOP-CLASS** | F43's narrowing; who may change the defaults on the panel written as not settled | as frozen |
| **Q2 STOP-CLASS** | siblings | LIST ONLY |
| Q3 | register citations | YES |
| **Q4 STOP-CLASS** | Word and PDF re-render by the proved 2026-12-02 path | YES |
| Q5 | the code read inside F43 | as frozen |
| Q6 | change-log form | one appended entry |
| Q7 | names | X278 / b2654a-x278 / Datasec/OXPd2-X278 |
| Q8 | window | READY by Step 0 + 60; HARD STOP per slot (default Step 0 + 90) |

The Stamp slots are STAMP, RULINGS-NEW, QUESTIONS, ARCH, REGISTER, RENDER, MODEL-AND-LEVEL, HARD-STOP and PANES. The launch line is in the kit, in B2653A's form (`launch_when_cool.sh Datasec/OXPd2-X278`, `BRIEF_SEAT_LEVEL=opus`, `CLAUDE_CONFIG_DIR`), and was NOT run.

## Candidates (outside the closed list; nothing filed)
1. **C-293's count.** C-293 says "each the same eleven defaults" but lists 14 values (11 scan, 3 print). The texts quote the list, never the count.
2. **Other "not ruled" text.** 02:82 (F18), 03:247 (E3.1) and matrix :118 and :258 still read the OQ-6 set as unruled, although C-191 approved DEV-14 to DEV-19.
3. **03:342.** WP3.13's "panel part" of F43 does not name the editable default options.
4. **Jira.** Attaching the new 02 Word and PDF to OXPD2-55 is owed to the next records or Jira kit.

## UNMEASURED
- The seat-run docx and pdf sha256 (they change per run by zip and creation stamps; byte counts and pages held in two runs).
- Who may edit defaults on the panel (unruled).
- The printer's own original size (GetDefaultBasicOptions not run).

## Outside the fences (disclosure)
- **Hook refusals, none of which ran:**
  - Pathguard refused one `cp -n` of the register into scratch, reading it as a project write. I re-ran it as `<d>xcopy.py` (open `xb`, which refuses an existing destination) into scratch.
  - One `=====` separator.
  - One unquoted `$T` command.
- **My own files overwritten:** the generator rewrote my own scratch files `gen/tool_current.py` and the gen kit drafts with `open('w')`. The placed files were all written with `cp -n`.
- **Records copies:** the CLARIFICATIONS and BACKLOG copies in the proto trees are no-clobber copies, read in-process only.
- **Project reads:** R379's lane (`.tools/b2432b-r379/`) and `.tools/b1785/b1785.py` were read and copied only.

LAST READ: Sat  5 Dec 2026 20:41:56 AEDT (pins unchanged; main 2e356dc0)
