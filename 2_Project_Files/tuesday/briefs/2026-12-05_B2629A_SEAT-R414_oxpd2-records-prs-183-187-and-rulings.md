# BRIEF B2629A | SEAT-R414 (records and Jira), OXPd 2: the records pass of 2026-12-05 for the LANDINGS OF PULL REQUESTS 183 TO 187 (main `bc60ff07`), the READINESS PLACEMENT of owed item 330, the product owner's TWO RULINGS of 2026-12-05 (07:29 the panel font; 07:30/07:31 users' tokens), a sweep of owed items 11, 23, 27, 285 and 317, and the B2630 sweep's owed items 152, 195, 221, 224, 274, 297 and 311. **8 C-entries (C-FONT, C-TOKEN, C-L183, C-DOC330, C-L184, C-L185, C-L186, C-L187, in that order); in BACKLOG 13 ticks (owed items 11, 23, 195, 221, 224, 285, 317, 322, 325, 327, 328, 329 and 330, each with a Closed line), 10 notes (under owed items 27, 152, 225, 270, 274, 295, 297, 302, 309 and 311) and 8 new items (N1 to N8) after item 330; the deviation register NOT touched; 1 history entry; Jira (only if the slot JIRA reads WRITE): ONE issue CREATED in OXPD2 for the product owner's action, ASSIGNED TO HIM (label `oxpd-kamil-action`, no link, no due date), and 1 comment each on OXPD2-6, OXPD2-90, OXPD2-93, OXPD2-24 and OXPD2-25; NO status move, NO edit, link, upload or delete.** NO CODE BYTE, NO WRITE IN THE CODE REPOSITORY, NO COMMIT. MODEL per the slot MODEL-AND-LEVEL. **This kit SUPERSEDES kit B2624A (seat R413, never stamped, never launched): never run both.**

From Tuesday (the Datasec coordinator seat), Datasec / OXPd 2. **Your STATUS file is the channel and the wrap** (no mail, whatever the launch prompt says). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Seats share one inbox and one process table; a STATUS, brief or pane naming another seat is not yours.

DRAFTER'S CLOCK: drafted on 2026-12-05 from 10:36 AEDT (first `date` print `Sat  5 Dec 2026 10:36:30 AEDT`) by an in-session read-only drafter (commission B2629, lane A: kit B2624A widened by the three landings after it). `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s406/d2629a/` holds this drafter's saved reads: the GitHub answers under `gh/` (with the job logs of main's push runs under `gh/logs/`), the Jira answers under `jira/`, files of main bc60ff07 read by GET under `main/`, his board rows re-read at 10:39:31 (`kam_rulings_1205_now.txt`), and the tool this kit runs, `seat-tools/b2629a.py` (a copy of the B2624A tool, widened). `<d0>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s403/d2624a/` holds the B2624A drafter's saved reads of his words, which this kit uses unchanged (each re-hashed at 10:39: equal): his board print `kam_rulings_1205.txt`, its rows with seconds `kam_rows_1205.json`, and the two card prints `card_font.txt` and `card_tokens.txt`. **What the drafter RAN:** `gh api -X GET` and `gh run list` under OXPd's own `GH_CONFIG_DIR`; Jira GETs through a copy of the B2624A drafter's reader (project `.env` read in-process, nothing printed); `kam_rulings_today.sh 2026-12-05` (no new row of his after 07:31:01); the project scanner's `scan_record` and `scan_jira` (a copy) over every filled text; the tool's `selftest`, `check` and `build` in a prototype lane under `<d>proto/lane/` with `B2629A_LANE` and `B2629A_KIT` set (a stamped copy of this kit), which made the tool refuse every write. No `decision_queue.sh` call (the card prints are the B2624A drafter's). Nothing was written in the project.

## HOW THIS KIT WORKS (read first)
- **One tool does the work.** `b2629a.py` (in your lane after Step 0) holds the pins, the numbers, every check, the builds, the proofs, the Jira fence and the writes. You run its commands in order and read what it prints; you never edit it. A `STOP:` line from it is your `STOPPED: NEEDS TUESDAY <that line>`; never work around one.
- **The texts are frozen** in THE TEXTS below and checked by the tool against THE FROZEN TABLE (characters, lines, sha256 of each, unfilled). The only changes are the `<<TOKEN>>` fills: `WRITE-DATE` (`date +%Y-%m-%d` at `check`), the C numbers n+1 to n+8 in the order C-FONT, C-TOKEN, C-L183, C-DOC330, C-L184, C-L185, C-L186, C-L187, the owed numbers m+1 to m+8 for N1 to N8, `JKEY` (the key Jira gives the created issue), `HHMM` (`date` at the history write) and the five comment ids. Expected: n = 280, m = 330, so C-281 to C-288 and owed items 331 to 338.
- **His words are checked, not typed.** The tool's `check` reads his board rows (`<d0>kam_rows_1205.json`, with seconds) and the two card prints, and refuses unless C-FONT and C-TOKEN hold his option labels, his note (two spaces after each of its first two full stops, as he typed them), the card titles and the option details byte for byte (10 checks).
- **READING BUDGET.** The launch prompt asks you to read `1_Project_Definition/CLARIFICATIONS.md` first: **do NOT read it whole** (662986 bytes at drafting). This kit replaces that read: if you want context, read C-237 (a card answer, the form C-FONT and C-TOKEN copy) only, by `awk` between its heading and C-238's. Read `./CLAUDE.md` and this kit whole; read nothing else whole. Every other source is checked by the tool by hash and literal; open one only to diagnose a STOP, and then only the lines it names. The seat's whole reading is about 125 KB.
- **CONTEXT BAND.** At about 70% context start no new step; at about 75% stop at a safe boundary (a write finished and proved, no tool command running) and write `<project>/1_Project_Definition/Briefs/2026-12-05_B2629A_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps, with every sha256 the tool printed and the path of `<lane>/facts/`), then end STATUS with `HANDOVER B2629A: next <step> | done <steps>`. The tool keeps its state in `<lane>/facts/check.json`, `build.json` and `writes.json`, and refuses any write it has already made, so a successor resumes by running the next command.

## RECORDED THROUGH (MEASURED by the drafter)
- **Frame.** `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (not a git repository). `<lane>` = `<project>/.tools/b2629a-r414`. The records files: `<project>/1_Project_Definition/CLARIFICATIONS.md` (NOT at the project root), `<project>/BACKLOG.md` (the root), `<project>/5_Project_History/history.md`. The code repository's origin `datasecau/OXPd_2` is read by `gh api -X GET` only.
- **The records stand as the previous pass (seat R409, kit B2616A) left them**: its STATUS `<project>/1_Project_Definition/Briefs/2026-12-05_B2616A_R409_STATUS.md` ends `READY B2616A: da12978338e9852335b098901e7607e3ac90d738 | C-275 to C-280 | ...`. The three files read exactly R409's after-hashes, the pins of kit B2624A, at this drafting (`shasum -a 256` at 10:36:30): `CLARIFICATIONS.md` `953740fd...` (headings `^## C-(\d+)$` 1 to 280 gapless), `BACKLOG.md` `a45980a8...` (owed items 1 to 330 gapless, 137 ticked), `history.md` `ab381370...` (line 3 is R409's heading); each file's mtime is 06:47 (R409's write): nobody wrote any of them after R409. Full pins in the tool (`PINS`). This pass does not redo any of R409's work; kit B2624A was never launched, so none of its writes exists.
- **Since then:** five pull requests landed, each one squash with one parent, the chain read from each merge's parent: 589f8a12 to 48fc19ca (183, 08:16:57 AEDT) to 4baca52d (184, 09:00:25) to bf950869 (185, 09:45:17) to d515a971 (186, 10:22:12) to bc60ff07 (187, 10:32:22). Main's tip `bc60ff078f99ef492ce609a035e939fbd4878b34` at 10:44:47 with its 7 check-runs completed success, its push run `47447549729` success and 0 open code-scanning alerts on main; open pull requests 0 (10:36:40); pull 188: Not Found (control). A documents seat placed owed item 330's restoration in `Design/05_readiness-to-build.md` (its STATUS `Briefs/2026-12-05_B2620C_X263_STATUS.md`, READY `dc381319...`; its review GO). None of this is in the records: `48fc19ca`, `4baca52d`, `bf950869`, `d515a971`, `bc60ff07`, `pull request 183` to `pull request 187`, `frame recorder` and `K27` read 0 lines (case-blind) in each of the three files (controls: `589f8a12` in CLARIFICATIONS 1 and history 1; `pull request 182` in BACKLOG 6).
- **The combined tree (MEASURED by the drafter, not re-read by the tool):** main's push run `47447549729` at bc60ff07, attempt 1, every job success; its job logs (GET `actions/jobs/<id>/logs`, colour stripped, saved under `<d>gh/logs/`): linux `total: 4985` (2 lines), `failed: 0`, `skipped: 4`, `GUARD: clean (48 files)`, `GUARD: clean (46 files; edition oxpd1)`; windows `total: 4985` (2), `failed: 0`, `skipped: 21`, `GUARD: clean (49 files)`, `GUARD: clean (47 files; edition oxpd1)`; rules `Ran 160 tests`, `UNIT-TEST FLOOR: ran 160, floor 160`, `RULES: clean (1125 files)`; secret-scan `no leaks found` x3; `CELL-WATCH` and `GUARD: G` 0 lines in each of the four logs. Arithmetic: 4952 (main bf950869, per the X264 build's read of its run 47440960824) + 9 (186) + 24 (187) = 4985; 1122 + 1 + 2 = 1125; main d515a971's run `47446180282` read `total: 4961` and `RULES: clean (1123 files)` (the drafter's read). C-L187 quotes these totals as read when this pass was drafted.
- **His words not yet recorded: two rows.** `kam_rulings_today.sh 2026-12-05` re-run by this drafter at 10:39:31 (rc 0) printed 4 rows, the same 07:28, 07:29, 07:30 and 07:31 rows the B2624A drafter read at 09:16:08: 07:28 (the morning plan, another card, not this project's records), 07:29 (card on the panel font: a), 07:30 and 07:31 (card on users' tokens: c, with a note; the same text twice). Their seconds (07:29:08.120, 07:30:59.906, 07:31:01.112) and the two card prints are the B2624A drafter's (`<d0>`; hashes S1 to S4 below, equal at 10:39). `Keep the printer's own font on the screens for now` and `forgo sign in` read 0 lines in CLARIFICATIONS (case-blind). Both cards read `status:  ruled` in those prints: font `choice='a'` at 2026-12-05T07:29:36.385462+11:00, tokens `choice='c'` at 2026-12-05T07:31:37.746561+11:00.
- **Sweep sources (RELAYED, verified at main by the drafter):** the sweep `tuesday/briefs/2026-12-05_B2619_SWEEP.md` (lines 73, 106, 107) names 317 and 285 as records closes; the B2620B drafter report (lines 15, 21 to 24) drops 11, 23, 27 (pin half) and OXPD2-25 to the records pass. The drafter read each claim's lines at main bc60ff07 (the tool's `LINE_FACTS`, 84 lines; the 31 of kit B2624A read at 4baca52d each hold at bc60ff07 too) before writing the Closed lines.
- **Not recorded by this kit (FOR TUESDAY):** the 07:28 card (not an OXPd record); anything the tokens card held while open (its restart is the coordinator's); anything HPSM; any landing after `bc60ff07`; the device run of owed item 270 (a later kit); the held tenant-write work for the Microsoft sign-in.

## THE SOURCES (MEASURED-BY-DRAFTER by `shasum -a 256`; the tool re-hashes S1 to S19 at `check`: a difference is a STOP)
| row | sha256 | what | path |
|---|---|---|---|
| S1 | `c489b6493bf269bb4edaaa3342a057147b2ad31a598a1e17c1112720fa91e92f` | the font card's print | `<d0>card_font.txt` |
| S2 | `7fa55f4affb9371fae3607d7eace8889009dcf0a877ec85a3ebc10b22d881fc1` | the tokens card's print | `<d0>card_tokens.txt` |
| S3 | `c26a4b75c29134a718206ac042fc33be10b2570558cd9e68b8b9f7f3fd9f67c4` | his board rows of 2026-12-05 (4 rows, 09:16:08) | `<d0>kam_rulings_1205.txt` |
| S4 | `e1ddfeefdf209770df0a93ef4ac810d1b84d7bb796b9de90096702f6ea9e3e1d` | the three card rows with seconds, raw (ASCII-escaped JSON) | `<d0>kam_rows_1205.json` |
| S5 | `f7e166001aea0e6d7595a9cc63e1be472a424830b7844698aae4855ee7b979f9` | the previous records pass's STATUS | `<project>/1_Project_Definition/Briefs/2026-12-05_B2616A_R409_STATUS.md` |
| S6 | `9af2280d171755f3dcab20e73113738ebe355b0737f128cfa6518ece53216804` | the build STATUS of pull request 183 | `Briefs/2026-12-05_B2617A_X260_STATUS.md` |
| S7 | `10beb23e2f60119b4cd587b4a813983ae2fee72068871b594ddd05fb80562ede` | the build STATUS of pull request 184 | `Briefs/2026-12-05_B2620A_X261_STATUS.md` |
| S8 | `e3265afba74919bd65202253308c6b4eccbb55a32ec368182c35346bf71a7934` | the placement STATUS of owed item 330 | `Briefs/2026-12-05_B2620C_X263_STATUS.md` |
| S9 | `a468c96bf9f363c3e2c6f6e8cf2284eaa69d452961ef1e877ccf7aa388347729` | the review of pull request 183 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2621_verify/VERDICT.md` |
| S10 | `fb11c24166d954fdf68a92e4507b5c7924b38b1f191ed81e9eff8561d1c1e369` | the review of the placement | `.../2026-12-05_B2622_verify/VERDICT.md` |
| S11 | `a59601d17eb0a92b337fecc243599b99d00595ef0c23718ad3cdfab24d75939b` | the review of pull request 184 | `.../2026-12-05_B2623_verify/VERDICT.md` |
| S12 | `a4466175f37fffa4254e40833a2767f314d19a85432b1008d86692b10d2907ce` | the readiness document as the placement left it (= its review's manifest) | `<project>/1_Project_Definition/Design/05_readiness-to-build.md` |
| S13 | `57e70b233f4d02dc8c65a0d167101164b7f18e4878b445629bfe526dc8a3e303` | the build STATUS of pull request 185 | `Briefs/2026-12-05_B2620B_X262_STATUS.md` |
| S14 | `1c2f974896327828ca7ca2ddbeac403253620c8bd549dc591d4fe26840cd15a5` | the coordinator's answer to that build (the named limit) | `Briefs/2026-12-05_B2620B_X262_ANSWER-1.md` |
| S15 | `5a66296d626694a5da35badce2174215e4d1c38948000beefab9b3f11c29a56b` | the review of pull request 185 | `.../2026-12-05_B2625_verify/VERDICT.md` |
| S16 | `48b32e08b3316a0c21b3a2f5e137056021e7cfdc415176e6024250121d5aeffd` | the build STATUS of pull request 186 | `Briefs/2026-12-05_B2620G_X265_STATUS.md` |
| S17 | `a97f36a6acad29aef7633c35299729a92879eefbdcab0113c74f6336b611a5d4` | the review of pull request 186 | `.../2026-12-05_B2627_verify/VERDICT.md` |
| S18 | `f4ffdb89d0476c1809103a217ba3e4a6a05f66911a974feba4e0b8980354fb0b` | the build STATUS of pull request 187 | `Briefs/2026-12-05_B2620F_X264_STATUS.md` |
| S19 | `e501e9d63c176ecc90122f67eb8d3d2addb50fb986770f6830be10a3b2576891` | the review of pull request 187 | `.../2026-12-05_B2628_verify/VERDICT.md` |
| S20 | `b9e6a50e30d728288b309daf8621c0fe3bbfcffec14f7dedcd108b5579b8f978` | the tool | `<d>seat-tools/b2629a.py` |
| S21 | `5e766b28f9b90f8f02b371e0acadee39b9f0cafd5e94a9e8d51924f1e868a078` | the project's own text scanner (`scan_record`, `scan_jira`, `adf_paras`, `adf_doc`) | `<project>/.tools/b1785/b1785.py` |

Each line, checked by the tool: the reviews' last lines `GATE B2621-X260: GO WITH FINDINGS`, `GATE B2623-X261: GO WITH FINDINGS`, `GATE B2625-X262: GO WITH FINDINGS`, `GATE B2627-X265: GO WITH FINDINGS` and `GATE B2628-X264: GO WITH FINDINGS`, and the placement review's FIRST line `VERDICT B2622: GO` (its last line is its Info 4, the tick this pass makes); the builds' last lines `READY B2617A-X260: b2554c949e662ca522bd8bdf98f47bbd6b3baad5`, `READY B2620A-X261: 46e3ec22c79de7b85b8a5956c108e2490cebb034`, `READY B2620B-X262: 638b1acbf5d755fb9e53bee01ad31bf605a8953a`, `READY B2620G-X265: f6f420c8253f4db1dec7d546ab99c26f3c5e62a3` and `READY B2620F-X264: 9fb1394ceca4c64973c90eee50532cdd0f9dbad3`; the answer's first line starts `# ANSWER-1 to seat X262 (B2620B)`; the placement's last line starts `READY B2620C: dc3813199165f97dcb8cca0ef0709910c535cf8a |`; R409's starts `READY B2616A: da12978338e9852335b098901e7607e3ac90d738 |`.

## THE LANDINGS (MEASURED by the drafter's GETs from 10:36:40 to 10:44:47; the tool re-reads every field at `check`: a difference is a STOP)
| PR | merged (AEDT, 2026-12-05) | merge sha | head | branch | merge's parent | tree merge / head | files, +/- | check-runs at the merge | head |
|---|---|---|---|---|---|---|---|---|---|
| 183 | 08:16:57 | `48fc19ca5c7549f58f80d890b1457fcdcb98e5c5` | `b2554c94` | `b2617a/x260-text-owed-322-327-328-329` | `589f8a12` | `74c44694` / `74c44694` | 11 modified, 47 / 31 | 7 of 7 success | 12 of 12 success; CodeQL No new alerts |
| 184 | 09:00:25 | `4baca52d2e043945deb6aec6497f4882d9077dd0` | `46e3ec22` | `b2620a/x261-entra-owed-302-309-295` | `48fc19ca` | `55e90cc9` / `55e90cc9` | 8 modified, 108 / 42 | 7 of 7 success | same |
| 185 | 09:45:17 | `bf950869242df2b24db9f81a3f798d2dbbc6d5a6` | `638b1acb` | `b2620b/x262-plain-jobs-trigger-named-job-325` | `4baca52d` | `ba8158bb` / `ba8158bb` | 3 modified, 61 / 10 | 7 of 7 success | same |
| 186 | 10:22:12 | `d515a9714218d571949297e4dac5797b304b799c` | `f6f420c8` | `b2620g/x265-secret-put-entra` | `bf950869` | `21ac6fde` / `21ac6fde` | 2 modified 1 added, 258 / 13 | 7 of 7 success | same |
| 187 | 10:32:22 | `bc60ff078f99ef492ce609a035e939fbd4878b34` | `9fb1394c` (its parent `bf950869`) | `b2620f/x264-oxpd1-agent-frame-recorder` | `d515a971` | `b64890bc` / `0dd04f7d` (DIFFER: the head was made on bf950869 and squashed onto d515a971) | 1 modified 2 added, 913 / 2 | 7 of 7 success (in progress at 10:36:40; completed success at 10:44:47) | same |

Every merge: one parent, committer GitHub. The seven check-run names: `Analyze (actions)`, `Analyze (csharp)`, `Analyze (python)`, `linux`, `rules`, `secret-scan`, `windows`. The tool checks each merge's tree against its head's tree (equal for 183 to 186, DIFFERENT for 187: a STOP either way it reads otherwise) and that 185's squash subject carries the review's m2 wording (`such as a trigger under on: above the jobs block, so that trigger's lines are never read as a guard`: the PR title still reads the unqualified `so a trigger's lines are never read as a guard`; the squash subject was reworded at the merge). Hosted test totals and mutant counts in the texts are RELAYED from the reviews and builds (S6 to S19): 4948 (183), 4952 and 3 mutants (184), 4952 and 4 mutants (185), 4961 and 6 mutants (186), 4976 and 5 mutants (187); the combined tree's 4985 is the drafter's read (above). If main has moved past `bc60ff07` at your `check`, the tool prints `NOTE MAIN moved` and carries on: a newer landing is the next pass's (the LINE_FACTS read the pinned sha, so they do not move).

## THE AUTHORITY
- **His words (S1 to S4):** two taps, one with a note, recorded verbatim as C-FONT and C-TOKEN in the form of C-74, C-75 and C-237 (his answer and note, then the store's title, recommendation, option label and detail; no card id in the file). His action (the HP Forma test page) becomes owed item N5 and, under JIRA WRITE, one OXPD2 issue assigned to him, as the project's rule of 2026-11-24 asks (his actions are Jira tickets assigned to him, under the label of OXPD2-56 to OXPD2-64, OXPD2-86 and OXPD2-88).
- **The builds and the placement (RELAYED, S6 to S8, S13, S14, S16, S18):** what each did, in its own `FOR RECORDS` lines, checked against its review.
- **The reviews (RELAYED, S9 to S11, S15, S17, S19):** 183 GO WITH FINDINGS (1 Minor, 6 Info), 184 GO WITH FINDINGS (0 Minor, 7 Info), the placement GO, 185 GO WITH FINDINGS (3 Minor, 6 Info), 186 GO WITH FINDINGS (1 Minor, 6 Info), 187 GO WITH FINDINGS (1 Minor, 7 Info). Every Minor and every Info is placed:
  - 183: m1 and I1 are N1; I2 to I6 named in C-L183.
  - 184: I1 folded into 302's note (its M4), I2 and I5 into 309's note, I3 and I4 are N4, I6 needs nothing, **I7 binds: owed item 309 is NOT ticked** (its third clause was named in a Limit, not changed). The build of 183's three seen-not-owned items (its Q-A4 default) are N2 (the Hub README and the module's Pages list) and N3 (AllSites).
  - 185: **m1** (the named limit, ANSWER-1's words: a top-level key written after `jobs:` with step-shaped children is read into the last job; only not-run lines) is N6, with **m3** (no cell pins the re-entry by an `on:` after `jobs:`; the mutant that collects `outside` only before the first `jobs:`) and **I2** (separator bytes inside `jobs:`; the review: "Record for the limit round") folded into N6; **m2 was applied at the merge** (the squash subject, above), recorded in C-L185; I1 (the body's undercount), I3 (layout), I4 (the runner compares method names), I5 (a queued suite of another service) and I6 (the review's own process note): no record beyond C-L185, each the review's "No action".
  - 186: **m1** (EV03's credential read-back was never seen red; every EV03 red failed at the put step, `SecretPutEntraTests.cs:164`) is a records correction of the build's STATUS R2 wording, recorded in C-L186 and in the note under owed item 225; the build's STATUS is NOT edited. I1 (the admin prefix admits `oxpd1/admin/.`; pre-existing; no alias) and I2 to I6: named in C-L186, no item (each the review's "No action" or "Recorded").
  - 187: **m1** (`AgentRoute.cs:41`, two recorder steps outside every try; the summary at `AgentFrameRecorder.cs:19` overstates for them) is N7, with **I1** (span read and copy not overridden; the review: "Name it ... when the device kit or the next route lane is written") folded in; **I5** with the build's FOR RECORDS (the Server README sentences at `:135` and `:596`) is N8; I2, I3, I4, I6 and I7: named in C-L187, no item.
- **Owed items of the three new landings (MEASURED at main bc60ff07 and in BACKLOG by the drafter):** **325** closes: its Why deferred names two ways ("the job reader reads under the jobs block only, or the plain-job check refuses a job whose name is also a key outside it, with a K25 row (a job push and the guard-shaped filter)"), and the second stands at `build/tests/test_oxpd1_edition.py:141`-`:145` and `:158`-`:159`, with the row at `build/tests/test_release_followups.py:625`-`:626` (in cell K27, not K25: the Closed line says so). **Lane G (186) closed no owed item:** its build's FOR RECORDS says "For BACKLOG item 225 ... the vault secret, the boot's staging of it and the import on the VM are still owed (kit X238 and a VM step). Owed 310 is not touched" and FOR TUESDAY "Fixed: nothing outside this lane"; a BACKLOG census (`entra/client-secret|secret-put|client secret`, case-blind) finds only items 225, 310 and older landing records; so 225 gets a note and nothing is ticked. **270 is NOT ticked:** its text names three notes; the build of 187 is the CODE half of the first (its FOR RECORDS: "The note stays OPEN until a device run captures one real request"); the device run is a later kit; the held tenant-write kit stays held.
- **The sweep closes (MEASURED at main bc60ff07 by the drafter, the tool's LINE_FACTS):** 317 (its Why deferred's first way stands at `CloudDeviceTokenHolder.cs:314`-`:319`; see Q3 for R409's F4); 285 (`StateAction.cs:23`, K01 rows at `StateLinkTests.cs:16`-`:17`); 11 and 23 (every named shape a G3 finding or a named Limit, `release_guard.py`, unchanged by 185 to 187); 27 pin half only (`ci.yml:37`, `:102`; v6.1.0 = latest release, GitHub GET `repos/actions/setup-dotnet/releases/latest` and `git/ref/tags/v6.1.0` = `0f4a354d...`, the B2624A drafter's read at 09:19; 185 changed ci.yml at line 253 only). OXPD2-25: RELAYED from the B2620B drafter's probe (its report line 24); a comment only.
- **The B2630 sweep (RELAYED by Tuesday's mid-drafting message: its section 3, `tuesday/briefs/2026-12-05_B2630_SWEEP.md` lines 132 to 153; each verified at bc60ff07 by this drafter, whose read wins):**
  - **221 TICK:** all eight copies of `PageScan.cs` hold one `Origin` pattern, segments `[a-z-]+` with a dot only inside, ending `\z` (`tests/Datasec.Suite.Panel.Tests/PageScan.cs:38`, the others at `:37` or `:38`, 8 LINE_FACTS); `PageScanOriginTests.cs:74`-`:80` (G01 rows: dot segment, double slash, trailing line feed), `:105` (G03 against the states' rule). The item's "a dot only in an asset's file name" is not literally met (a dot stays allowed inside any segment, as the states' rule C-223); the Closed line says so (Q17).
  - **224 TICK:** `src/Datasec.Suite.Server/README.md:535`-`:538` (the alerts closed as won't fix; 127's note) and `:548`-`:553` (the logging rule's shapes, any prefix of the category, cell S23): the second half the 2026-12-02 note left UNMEASURED now read.
  - **195 TICK (not "in part"):** `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs:343`-`:345` (ids replaced before the cut) and the module README `:155`-`:157` (the context calls and the session call read no setting): both halves.
  - **152 NOTE:** `LabFiles.cs:423`, `:445`-`:453` name an UNLISTABLE run folder unreadable; the item's own shape (listed but not entered) still reaches `:457`-`:459` `if (!File.Exists(path)) continue;` (by the code; the drafter ran nothing). Stays open.
  - **274 NOTE:** E08 (`build/tests/test_oxpd1_edition.py:427`-`:439`) still reads `SERVER_HOST` only; no host start. Stays open.
  - **297 NOTE / 311 NOTE:** the Panel README `:6`-`:9` and `:86`-`:88` now name the Universal Print pages as drawn, not served, and drop the sign-in prompt from Not built; its page list (`:12`-`:25`) and scanner-copy list (`:43`-`:46`) still omit them; 311's hub parts not read. Both stay open.
  - **No new record: 85, 267, 277, 290.** The part the sweep names is already in an earlier note (85: 2026-11-26 and 2026-12-02, `Oxpd1ClientOptions.cs:86`-`:89`; 267: 2026-12-03, R07's 10 s bound; 277: 2026-12-04, the filtered catch; 290: 2026-12-04, `PanelShell.cs:7`), and the rest of each is not met at bc60ff07 (290: `States/README.md:15`-`:16` still says "The other ten").
  - **Lane C (X263, owed 330):** done with no pull request; its placement's tick is this kit's T-330 (above).
- **The coordinator's, NOT his:** every reading, tick, note, item and Jira text; the landings.

## THE TEXTS (frozen; `<<...>>` are the fills; the tool parses each block between its fence lines from YOUR Step-0 copy of this kit)
```
[[TEXT C-FONT]]
## C-<<C-FONT>>

His tap of 2026-12-05 on a decision card of the coordinator's about the font of the printer screens. It is written as his live-board answer, not as the board line, so that no card id stands in this file; then, from the decision store's print, the card's title, the coordinator's recommendation, and the option he chose with its label and its detail, with the store's time of the ruling 2026-12-05T07:29:36.385462+11:00, written by the records pass of <<WRITE-DATE>>:

> his live-board answer of 2026-12-05 07:29:08 (view=tuesday) to the question 'OXPd printer screens: switch to HP Forma now, or keep the printer's own font until it is tested on the M577?': a, Keep the printer's own font on the screens for now; test HP Forma on the M577 during the next printer session, then switch if it works

> title: OXPd printer screens: switch to HP Forma now, or keep the printer's own font until it is tested on the M577?

> the coordinator's recommendation, not his word: a, the same option

> the option he chose, its detail: PDFs and documents use HP Forma now. One small test page with the font goes into the next device run; if it renders and fits, a later lane switches the screens (one stylesheet change plus the font file) and re-checks every screen's fit.

Tuesday's reading, nothing wider. He chose option a, which is also the coordinator's recommendation and the card's default. What it settles, read from his label and the option's detail: the panel screens keep the printer's own font for now; PDFs and documents use HP Forma; one small HP Forma test page goes into the next printer session on the M577, and if it renders and fits, a later change switches the screens and re-checks every screen's fit. The test page is his action at that session, owed item <<N5>>, which names its Jira ticket. NOT settled: the result of that test, which HP Forma weight each screen uses, and where the font files are kept. His words of 2026-12-04 on HP's fonts as the default for any HP project are C-260, cited and not changed. The card's explanatory paragraph and its other options are the coordinator's and are not recorded here. The tap is his; every reading in this paragraph is the coordinator's. Nothing is sent to HP or any person, nothing is run on or sent to a printer, and no design document, stylesheet or screen is changed, by this entry.
```
```
[[TEXT C-TOKEN]]
## C-<<C-TOKEN>>

His tap of 2026-12-05, with a note, on the decision card of the coordinator's about how far the product stays out of users' Microsoft tokens (C-237 records it as put to him on 2026-12-04 after his words of 14:35:44, C-260). It is written as his live-board answer and note, not as the board line, so that no card id stands in this file; the board holds the same row twice, at 07:30:59 and 07:31:01, and it is written once. HIS NOTE IS HIS WORD, as he wrote it. Then, from the decision store's print, the card's title, the coordinator's recommendation, and the option he chose with its label and its detail, with the store's time of the ruling 2026-12-05T07:31:37.746561+11:00, written by the records pass of <<WRITE-DATE>>:

> his live-board answer of 2026-12-05 07:30:59 (view=tuesday; the same row again at 07:31:01) to the question 'OXPd sign-in: how far must we stay out of users' Microsoft tokens?': c, Keep the design as written

> his note on that answer, verbatim: the work path solution stores the refresh tokens forgo sign in.  If you can find a better way, do it.  if not, its acceptable

> title: OXPd sign-in: how far must we stay out of users' Microsoft tokens?

> the coordinator's recommendation, not his word: a, Memory only, customer-held

> the option he chose, its detail: Encrypted session records stay; the 'tap with no sign-in' mode stays for later.

Tuesday's reading, nothing wider. He chose option c, not the coordinator's recommendation (a) and not the card's default (until he answered, nothing made the Microsoft button live and no user token was stored anywhere). What it settles, read from the option's detail: the design stays as written: the server keeps users' tokens in encrypted session records, and the mode with no sign-in at a tap stays for later. His note says the work path solution stores the refresh tokens (the coordinator reads 'forgo sign in' as: so that a user does not sign in again; his words are kept as he wrote them), asks for a better way if one can be found, and accepts the design as written if not. NOT settled by his tap or his note: what a better way would be, who looks for one and by when; when the Microsoft button goes live; the work that was held while the card was open, which is the coordinator's to take up. His words of 2026-12-04 14:35:44 (C-260) stand and are not changed by this entry. The card's explanatory paragraph and its other options are the coordinator's and are not recorded here. The tap and the note are his; every reading in this paragraph is the coordinator's. Nothing is sent to HP, Microsoft or any person, nothing is run on or sent to a printer, and no design document is changed, by this entry.
```
```
[[TEXT C-L183]]
## C-<<C-L183>>

The coordinator's note on a landing, the texts of owed items 322, 327, 328 and 329, nothing wider, written by the records pass of <<WRITE-DATE>>. Pull request 183, merged on 2026-12-05 at 08:16 AEDT as 48fc19ca, by GitHub's own record: one squash of one commit, b2554c94, on the branch `b2617a/x260-text-owed-322-327-328-329`, onto 589f8a12 with one parent, its tree 74c44694 equal to the head's tree; eleven files modified (two files of the Universal Print library, the Teams, Mailflow and SharePoint READMEs, the panel module's README, the Jobs README and the four panel copies of the page scanner), 47 lines added and 31 removed. The update record's reasons text and the request builder's refusal text name the reason's character rule; the three app READMEs and the module README say which pages the host serves and which have no route; the four panel copies of the page scanner say which projects hold them and that they allow h3 and b more, the four still equal; the Jobs README's opening line drops its pointer to the Limits, its last find's sentence says two jobs of the call in one list refuse the find and the first list that names a job gives the result, and its Limits name the four members no other project calls; every changed line of code is a comment line but the one refusal text (relayed from the build's record and its review).

Reviewed at b2554c94 (GO WITH FINDINGS, round 1 of 2: no Blocker or Major, one Minor and six information findings; relayed from the review): each new sentence read against its source line, and each old sentence of the four items absent at the head; the build's hosted run at the head read 4948 tests on each leg, 0 failed. Hosted checks at the squash: 7 of 7 check-runs success, and the head's code scan read 'No new alerts in code changed by this pull request' (this pass's read of the check-runs).

Its findings: m1, the SharePoint README's Limits say the host checks each value before it writes one, while no host route writes a column value (also seen by the build); I1, the Jobs README says an expired job's files stay until the next call or the host's Sweep, while no other project calls Sweep; I2 to I6, the hub's Microsoft path answering the error page, handles given only to the entries shown, the last find's order, the pull request's title, and process deviations. m1 and I1 are owed item <<N1>>. The build also named, as seen and not owned, the Hub README's host sentences and the module README's Pages list (owed item <<N2>>) and the SharePoint text AllSites shown by no page (owed item <<N3>>). Owed items 322, 327, 328 and 329 are ticked. The landing is the coordinator's choice; no word of the product owner's bears on it.
```
```
[[TEXT C-DOC330]]
## C-<<C-DOC330>>

The coordinator's note on a documents placement, one sentence of the readiness document given its old words again, nothing wider, written by the records pass of <<WRITE-DATE>>. A documents seat placed on 2026-12-05, under a stamped kit, with no code byte and no Jira write: in `1_Project_Definition/Design/05_readiness-to-build.md` line 245, the 2026-11-21 sentence of the printers item reads again 'is still not established (C-39)', in place of the tense the documents pass of that morning gave it (C-275), so line 312's sentence that each earlier sentence keeps its words holds for every earlier line; the document's PDF was printed again (19 pages); one line differs from the replaced file (relayed from the seat's record and its review).

Reviewed (GO, round 1 of 2: no finding above information; relayed from the review): the document's and the PDF's bytes equal the seat's manifest, every line of the copy kept before 2026-12-05 is a prefix of its line, and the PDF holds the restored sentence once and the changed one 0 times. Owed item 330 is ticked. The placement is the coordinator's choice.
```
```
[[TEXT C-L184]]
## C-<<C-L184>>

The coordinator's note on a landing, the device-code sign-in's body read and three texts of the sign-in module, nothing wider, written by the records pass of <<WRITE-DATE>>. Pull request 184, merged on 2026-12-05 at 09:00 AEDT as 4baca52d, by GitHub's own record: one squash of one commit, 46e3ec22, on the branch `b2620a/x261-entra-owed-302-309-295`, onto 48fc19ca with one parent, its tree 55e90cc9 equal to the head's tree; eight files modified (three files and the README of the device-code sign-in, the refresher, the module README and two test files), 108 lines added and 42 removed. The device-code body read clears its buffer in one finally on every end of the read, the copy it returns made first, and an exception of a type the code does not name leaves as it is with the bytes read so far cleared; the prompt's summary names the byte copy, the two strings that are never cleared and a prompt never waited on; the module README says where the device-code sign-in is built; the module README and the refresher's summary say the refresh sends the sign-in's scope text, the base scopes then the extra scopes, which cell E23 pins (relayed from the build's record and its review).

Reviewed at 46e3ec22 (GO WITH FINDINGS, round 1 of 2: no Blocker, Major or Minor, seven information findings; relayed from the review): three mutants each red for the reason its cell names; the build's hosted run at the head read 4952 tests on each leg, 0 failed. Hosted checks at the squash: 7 of 7 check-runs success, and the head's code scan read 'No new alerts in code changed by this pull request' (this pass's read of the check-runs).

Its findings: I1, the module README calls the device-code client one for the print registration resource while the code takes any https origin (owed item 302's M4, noted there); I2, the device-code exception's summary still calls it the one failure type (noted under owed item 309); I3 and I4, three ends of the read and the caller's cancel during a body read pinned by no cell (owed item <<N4>>); I5, a host stream that never ends leaves its buffer uncleared until it is collected (owed item 309's third clause, noted there); I6, the host's delay and clock can throw a type that leaves unchanged with no body bytes read (no action); I7, the build's line that it fixed owed item 309, while 309's third clause was named in a Limit and not changed. Owed items 302, 309 and 295 each carry a note and stay open: 302 for M4 and I3 (the host's wiring), 309 for its third clause, 295 for its Server half. The landing is the coordinator's choice; the product owner's words of 2026-12-04 on tokens (C-260) and his tap of 2026-12-05 (C-<<C-TOKEN>>) are cited, not read into it.
```
```
[[TEXT C-L185]]
## C-<<C-L185>>

The coordinator's note on a landing, the plain-job check of the release checks and owed item 325, nothing wider, written by the records pass of <<WRITE-DATE>>. Pull request 185, merged on 2026-12-05 at 09:45 AEDT as bf950869, by GitHub's own record: one squash of one commit, 638b1acb, on the branch `b2620b/x262-plain-jobs-trigger-named-job-325`, onto 4baca52d with one parent, its tree ba8158bb equal to the head's tree; three files modified (the workflow's unit-test floor and the two test modules of the release checks), 61 lines added and 10 removed. The plain-job check (`plain_jobs` in `build/tests/test_oxpd1_edition.py`) now collects every job key it reads outside the jobs block (lines 141 to 145 at main bc60ff07) and judges nothing when a job's name is also such a key (lines 158 to 159), so a trigger under on: above the jobs block that is named like a job no longer lends its lines to that job as a guard; the job reader still reads every job key, so that no job is missed; cell K27 of `build/tests/test_release_followups.py` holds its rows, among them a job named push with a guard-shaped filter first in its trigger (lines 625 to 626), and the workflow's unit-test floor moves from 159 to 160 (relayed from the build's record and its review).

Reviewed at 638b1acb (GO WITH FINDINGS, round 1 of 2: no Blocker or Major, three Minor and six information findings; relayed from the review): four mutants each red for the reason its cell names, and over 43 shapes read at the base and at the head the findings only grow; the build's hosted run at the head read 4952 tests on each leg, 0 failed, and 160 unit tests. Hosted checks at the squash: 7 of 7 check-runs success, and the head's code scan read 'No new alerts in code changed by this pull request' (this pass's read of the check-runs).

Its findings: m1, the limit the build stated and the coordinator ruled a named limit is in no record: a top-level key of the workflow written after the jobs block, whose child lines are shaped as steps, is read by the job reader into the last job and is not collected as an outside key, so a guard and an upload both placed there read as guarded (only lines that never run: they follow every real step of that job); m3, the re-entry that limit relies on, an on: block after the jobs block with a trigger named like a job, fails closed at the head, but no cell pins it (a mutant that collects outside keys only before the first jobs block left the whole suite green); both are owed item <<N6>>, with the review's I2 (separator bytes the YAML reader does not break on, inside the jobs block, refused today by rule R6's byte rule). m2, the title's 'never read as a guard' was too wide: it was qualified at the squash, whose subject reads 'such as a trigger under on: above the jobs block, so that trigger's lines are never read as a guard'. I1 (the body's count of K27's rows), I3 (two blank lines before K27), I4 (the mutant runner compares method names, not rows), I5 (a queued suite of another service with no check-run) and I6 (a process note of the review) need no record beyond this entry. Owed item 325 is ticked. The landing is the coordinator's choice; no word of the product owner's bears on it.
```
```
[[TEXT C-L186]]
## C-<<C-L186>>

The coordinator's note on a landing, one more name the operator verb secret-put stores, nothing wider, written by the records pass of <<WRITE-DATE>>. Pull request 186, merged on 2026-12-05 at 10:22 AEDT as d515a971, by GitHub's own record: one squash of one commit, f6f420c8, on the branch `b2620g/x265-secret-put-entra`, onto bf950869 with one parent, its tree 21ac6fde equal to the head's tree; three files (the operator verb and the Server README modified, one test file added), 258 lines added and 13 removed. The server's operator verb secret-put now also stores under exactly one more name, entra/client-secret, the name the Microsoft sign-in's credential reads (`EntraClientSecretName`, set to the credential's own constant, `src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs` line 43 at main bc60ff07; the ordinal test at lines 380 to 381); every near miss is refused as before and the value rules are unchanged; no route, setting, sign-in path or store format changes, and with no value in the store nothing changes at run time (relayed from the build's record and its review).

Reviewed at f6f420c8 (GO WITH FINDINGS, round 1 of 2: no Blocker or Major, one Minor and six information findings; relayed from the review): six mutants each red for the reason its cell names, and of 37 name shapes only the exact name is newly admitted; the build's hosted run at the head read 4961 tests on each leg, 0 failed. Hosted checks at the squash: 7 of 7 check-runs success, and the head's code scan read 'No new alerts in code changed by this pull request' (this pass's read of the check-runs).

Its findings: m1 corrects the build's record: the build's required line R2 says cell EV03 proves, with its mutant, that the credential sends exactly the stored value; but in every red run of EV03 the failing line is the put's exit check (`tests/Datasec.Suite.Server.Tests/SecretPutEntraTests.cs` line 164), before any credential call, so EV03's read of the credential (lines 115 to 120) is a positive check, seen green only; the red proof that ties the writer's name to the reader's is cell EV01 with the mutant mNameNotTheReaders; no code change is asked, and the build's own record is not edited (noted under owed item 225). I1, the admin prefix still admits names such as oxpd1/admin/. (records are named by the hash of the name, so none aliases another; so before this landing too); I2 to I6, a row refused by both tests, a short line of a summary, a rebase shown by git reads, process notes, and the length of a real client secret (unmeasured; a value that does not fit is refused). For owed item 225, this landing gives the server's store an import for the secret's name; the vault secret, its staging at boot and the import on the host are still owed, and the held work that makes the Microsoft sign-in live by a write to the tenant stays held. The landing is the coordinator's choice; the product owner's words of 2026-12-04 on tokens (C-260) and his tap of 2026-12-05 (C-<<C-TOKEN>>) are cited, not read into it.
```
```
[[TEXT C-L187]]
## C-<<C-L187>>

The coordinator's note on a landing, the code half of owed item 270's first note, nothing wider, written by the records pass of <<WRITE-DATE>>. Pull request 187, merged on 2026-12-05 at 10:32 AEDT as bc60ff07, by GitHub's own record: one squash of one commit, 9fb1394c, on the branch `b2620f/x264-oxpd1-agent-frame-recorder`; the commit was made on bf950869 and squashed onto d515a971 (pull request 186, whose three files are not among its three) with one parent, so its tree b64890bc is the head's change on the newer main, not the head's own tree 0dd04f7d; three files (the recorder and its cells added, the agent route modified), 913 lines added and 2 removed. The OXPd 1.x agent route gains a frame recorder, off unless the setting `Oxpd1:AgentFrameRecorder` reads exactly on: switched on, it keeps the bytes the endpoint reads and, as the route ends, writes one log line of node counts and lengths around the envelope's Body and its element, then clears them; no element text, attribute value, header value, context id or credential reaches the line (cells FR01 to FR08); the route's answer is the same on and off (relayed from the build's record and its review).

Reviewed at 9fb1394c (GO WITH FINDINGS, round 1 of 2: no Blocker or Major, one Minor and seven information findings; relayed from the review): five mutants each red for the reason its cell names; the build's hosted run at the head read 4976 tests on each leg, 0 failed; the pull request's own run built the head merged into d515a971, the combination that landed. Hosted checks at the squash: 7 of 7 check-runs success, and the head's code scan read 'No new alerts in code changed by this pull request' (this pass's read of the check-runs). Main's own push run at bc60ff07, the combined tree of pull requests 185 to 187, read 4985 tests on each leg, 0 failed, 160 unit tests and the rules over 1125 files (4952 + 9 + 24 and 1122 + 1 + 2; read from its job logs when this pass was drafted).

Its findings: m1, two steps of the recorder in the agent route stand outside every try (the switch's read, on every request, and the making of the capture stream, `src/Datasec.Suite.Server/Oxpd1/AgentRoute.cs` line 41 at main bc60ff07), so a failure there would answer 500 in place of the endpoint's answer, while the recorder's summary (`src/Datasec.Suite.Server/Oxpd1/AgentFrameRecorder.cs` line 19) says a failure of the recorder never changes the route's answer; with the host's own settings providers that is not known to happen (unmeasured); owed item <<N7>>, with the review's I1 (the capture stream does not override the span read or the copy, whose base forms rent a shared buffer and return it uncleared; the landed endpoint does not use them today). I5, the Server README's two sentences that no log line is written (lines 135 and 596) do not hold with the switch on: owed item <<N8>>. I2 (the line's byte count bounds the summed length of the request's values; lengths were the chosen form), I3 (a mutant red in one more listed cell), I4 (the mutants and the compile pass ran before the rebase onto bf950869, which brought only release-check files), I6 (no line for a plain-HTTP request, refused before the recorder) and I7 (process notes) need no record beyond this entry. Owed item 270 carries a note and stays open: the device run that captures one real request is a later kit, not run, and the frame check for the two request readers waits on it; the held work that makes the Microsoft sign-in live by a write to the tenant stays held and is not touched. The landing is the coordinator's choice; no word of the product owner's bears on it.
```
```
[[TEXT T-11]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: at main bc60ff07, by this pass's read, a tar, a gzip or another archive format the guard knows by its magic is a G3 finding, never a skip (`build/release_guard.py` lines 27 to 48), so such an archive no longer passes as clean, the symptom this item names; what is still not seen is named in the guard's own Limits (lines 67 to 69 and 76 to 79: brotli, zlib in a file of plain text, lzma-alone with a dictionary of another form, and formats outside the named list), and no packaging step makes such an archive yet; a lane that adds one widens the guard first, as this item says
```
```
[[TEXT T-195]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: at main bc60ff07, by this pass's read, the client passes a device fault code through the call's id replacement before the 256-character cut (`src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs` lines 343 to 345; pull request 124, C-198, the note above, with its cells relayed from its review), and the module README says the calls that carry admin read the password at each call from the setting while the six context calls and the session call read no setting (`src/Datasec.Suite.Adapters.Oxpd1/README.md` lines 155 to 157), the two halves this item names
```
```
[[TEXT T-221]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: at main bc60ff07, by this pass's read, the pattern `Origin` of all eight copies of `PageScan.cs` (line 38 of `tests/Datasec.Suite.Panel.Tests/PageScan.cs`, the same pattern in the other seven) takes segments of lower-case letters and dashes with a dot only inside a segment and ends at `\z`, which does not match before a final line feed, and `tests/Datasec.Suite.Panel.Tests/PageScanOriginTests.cs` refuses a dot segment, a double slash and a trailing line feed by name (lines 74 to 80, cell G01) and checks the states' refused and legal links against the same rule (cell G03, line 105), the shapes and the test this item names; a dot stays allowed inside any segment, as the states' link rule allows it (C-223), not only in an asset's file name; the tag form's end anchor and a stray > in text, information in its Symptom, are not read by this pass
```
```
[[TEXT T-224]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: at main bc60ff07, by this pass's read, `src/Datasec.Suite.Server/README.md` lines 535 to 538 say the two alerts are closed as won't fix while their results stay in the analysis (pull request 127, C-204, the note above), and lines 548 to 553 name the logging rule's shapes: a rule for the category that names no provider does not undo the hosting category's off, while a rule scoped to one provider for the category, any prefix of its name or Default does (cell S23; the other providers under that form UNMEASURED), the two halves this item names
```
```
[[TEXT T-23]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: at main bc60ff07, by this pass's read, each shape this item names is judged or named: the development CA's name anywhere in the path (`build/release_guard.py` line 13), a base name split on / and on a backslash (line 57), HP's library in any file that holds a NUL byte (lines 9 to 11), a .NET single-file bundle, compressed or not, a G3 finding (lines 42 to 44), the PKCS#7 and base64 forms (lines 15 to 26), a PEM block read as UTF-16 (lines 18 to 19) and a PKCS#12 file in release mode (lines 45 to 48), with the base64 form's limits named (lines 59 to 67); what is inside a bundle is not read (the file itself is the finding), and the JSON-escaped tab stays owed item 129's
```
```
[[TEXT T-285]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: at main bc60ff07, by this pass's read, `src/Datasec.Suite.Panel/States/StateAction.cs` line 23 takes a segment of a to z and - with a dot only inside it, so a . or .. segment is refused, and the link cell K01 of `tests/Datasec.Suite.Panel.Tests/StateLinkTests.cs` holds rows for /panel/.. and /panel/../admin (lines 16 and 17), as pull request 138 landed them (C-223, the note above); the rows stand in K01, not in Y05, which this item named; OXPD2-93 carries a comment of this pass and is not moved
```
```
[[TEXT T-317]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: at main bc60ff07, by this pass's read, `src/Datasec.Suite.UniversalPrint/Registration/CloudDeviceTokenHolder.cs` lines 314 to 319 dispose the answer in the catch, under the entry's lock, only when it is not the token already held (pull request 179, C-276, the note above), the first way this item's Why deferred names; its F4, the never-answering cell's suspended call, is information on a landed behaviour of the holder, which this item records and does not ask to change
```
```
[[TEXT T-322]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: pull request 183 (merged on 2026-12-05 as 48fc19ca, C-<<C-L183>>) makes the record's reasons text and the request builder's refusal text name the reason's character rule (relayed from its review), the two sentences this item names
```
```
[[TEXT T-325]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: pull request 185 (merged on 2026-12-05 as bf950869, C-<<C-L185>>) makes the plain-job check judge nothing when a job's name is also a job key outside the jobs block (`build/tests/test_oxpd1_edition.py` lines 141 to 145 and 158 to 159 at main bc60ff07, by this pass's read; relayed from its review), the second way this item names, with cell K27 in place of the K25 row it names (K27's row for a job named push with a guard-shaped filter first in its trigger, `build/tests/test_release_followups.py` lines 625 to 626); the limit its review found after the jobs block is owed item <<N6>>
```
```
[[TEXT T-327]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: pull request 183 (merged on 2026-12-05 as 48fc19ca, C-<<C-L183>>) makes the Teams, Mailflow and SharePoint READMEs and the module README say which pages the host serves and which have no route, with a census that each old sentence is gone (relayed from its review), the change this item names; the SharePoint text AllSites is owed item <<N3>>, and the Hub README's host sentences and the module README's Pages list are owed item <<N2>>
```
```
[[TEXT T-328]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: pull request 183 (merged on 2026-12-05 as 48fc19ca, C-<<C-L183>>) makes the four panel copies of the page scanner say which projects hold them and that they allow h3 and b more, the four still equal, with a census that the old sentence is gone (relayed from its review), the change this item names
```
```
[[TEXT T-329]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: pull request 183 (merged on 2026-12-05 as 48fc19ca, C-<<C-L183>>) makes the Jobs README's last find's sentence (now lines 129 to 131) say two jobs of the call in one list refuse the find and the first list that names a job gives the result, drops line 5's pointer to the Limits and adds TrackAsync and FindJobAsync to the Limits (relayed from its review), the changes this item names; the README's sentence on the host's Sweep is owed item <<N1>>
```
```
[[TEXT T-330]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: the documents placement of 2026-12-05 (C-<<C-DOC330>>) gives line 245 its old words again ('is still not established (C-39)'), so line 312's sentence holds for every earlier line (relayed from its record and its review), the first of the two ways this item names
```
```
[[TEXT BL-NOTE-27]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): at main bc60ff07, by this pass's read, `.github/workflows/ci.yml` lines 37 and 102 pin `actions/setup-dotnet` to 0f4a354d, the commit its tag v6.1.0 names, and v6.1.0 is the action's latest release by GitHub's record, so the pin half of this item is met; whether the `.pdb` files and the `web.config` ship is not decided and nothing is packaged yet, so the item stays open
```
```
[[TEXT BL-NOTE-152]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): at main bc60ff07, by this pass's read, `src/Datasec.Suite.Lab/Commands/Oxpd1/LabFiles.cs` names a run folder whose entries cannot be listed unreadable (lines 445 to 453, its summary lines 423 to 425), and the Lab README says so (lines 204 to 207); this item's own shape, a run folder that can be listed but not entered, still meets a false `File.Exists` and is skipped as a folder without a list (lines 456 to 460; by the code, not run by this pass), and the README's sentence on `nothing is owed` (lines 200 to 203) does not name it, so the item stays open
```
```
[[TEXT BL-NOTE-225]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): pull request 186 (C-<<C-L186>>) makes the operator verb secret-put also store under entra/client-secret, the name the Microsoft sign-in's credential reads (`src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs` line 43 at main bc60ff07, by this pass's read), an import into the server's store for the secret whose name this item's registration part names; the vault secret, its staging at boot and the import on the host are still owed, and the held work that makes the sign-in live by a write to the tenant stays held; its review's m1 corrects the build's record: cell EV03's read of the credential has never been seen red (every red of EV03 failed at the put's exit check, line 164 of `tests/Datasec.Suite.Server.Tests/SecretPutEntraTests.cs`), so the red proof of the name's tie is cell EV01 with its mutant; so the item stays open
```
```
[[TEXT BL-NOTE-270]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): pull request 187 (C-<<C-L187>>) builds the code half of this item's first note: a frame recorder behind the OXPd 1.x agent route, off unless switched on, that logs only counts and lengths around the envelope's Body, a white-space CDATA among them (cells FR01 to FR08; relayed from its review); the device run that captures one real request is a later kit, not run, and the frame check for the two request readers waits on it; the held work that makes the Microsoft sign-in live by a write to the tenant stays held; its third note, the scrub order, is not touched, so the item stays open
```
```
[[TEXT BL-NOTE-274]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): at main bc60ff07, by this pass's read, cell E08 (`build/tests/test_oxpd1_edition.py` lines 427 to 439) still reads only the Server host's one source file and its project file, not every source file of the Server outside its OXPd 2 folder, and no start of the edition's host is recorded; the rule G4's part is the note above; so the item stays open
```
```
[[TEXT BL-NOTE-295]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): pull request 184 (C-<<C-L184>>) makes the module README (lines 53 to 54 at main bc60ff07) and the refresher's summary say the refresh sends the sign-in's scope text, the base scopes then the extra scopes, pinned by cell E23 (relayed from its review), this item's two sentences; the Server half (a hosting-startup assembly, and cells for the route's id test, the granted scopes and an off app's scan and print routes) is not touched, so the item stays open
```
```
[[TEXT BL-NOTE-297]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): at main bc60ff07, by this pass's read, the module README's sentence on the pages not served (lines 6 to 9) and its Not built lines (lines 86 to 88) now name the Universal Print pages as drawn and not served; its page list (lines 12 to 25) still names no Universal Print page, and its list of the test projects' scanner copies (lines 43 to 46) still names OneDrive, SharePoint, Teams and Mailflow only; the OneDrive switch-off sentences and the browse page's summary are not read by this pass, so the item stays open
```
```
[[TEXT BL-NOTE-302]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): pull request 184 (C-<<C-L184>>) makes the module README's two lines say where the device-code sign-in is built (lines 39 to 40 and 118 at main bc60ff07, by this pass's read; relayed from its review), this item's README part; M4 and I3 (the host's wiring) are not touched, and its review's I1, that the README calls the client one for the print registration resource while the code takes any https origin, is folded into M4 here, so the item stays open
```
```
[[TEXT BL-NOTE-309]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): pull request 184 (C-<<C-L184>>) words the prompt's summary as the byte copy, with the two strings and a never-waited prompt named, and moves the read's clearing into one finally on every end, an exception of an unnamed type leaving as it is with its bytes cleared (relayed from its review), this item's first two clauses; the third clause, a cancel's buffer cleared as the read unwinds and after the caller has seen the exception, is named in the device-code README's Limits (lines 101 to 102) and not changed; its review adds that a host stream that never ends leaves the buffer uncleared until it is collected (its I5) and that the device-code exception's summary (line 35) still calls it the one failure type (its I2), so the item stays open
```
```
[[TEXT BL-NOTE-311]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): at main bc60ff07, by this pass's read, the panel module README's Not built lines (lines 86 to 88) no longer name the sign-in prompt page (they name the sign-in hub's pages after its prompt), this item's module README part; the hub README's H3 and H7 wording, cell H07's two checks and the unused helper are not read by this pass, so the item stays open
```
```
[[TEXT BL-I1]]
<<N1>>. - [ ] Panel and Jobs README sentences (after pull request 183): the SharePoint README says the host checks each value before it writes one, while no host route writes a column value; the Jobs README names the host's Sweep as an end, while no other project calls Sweep
    - Where: `src/Datasec.Suite.Panel/Apps/SharePoint/README.md` lines 60 to 61, and `src/Datasec.Suite.Jobs/README.md` line 158 against lines 178 to 179, at main bc60ff07 by this pass's read
    - Symptom: Relayed from the review of pull request 183 (GO WITH FINDINGS, round 1 of 2; its m1, Minor, and its I1, information): no file of the server names a SharePoint column value or a writer of one, and the same README's opening lines say no route serves the scan page that would write one; the Jobs README's line 158 says an expired job's files stay until the next call that touches it or the host's Sweep, while lines 178 to 179 say no other project calls Sweep; text only, no behaviour effect
    - Why deferred: wording only; owed to the next text round of those READMEs: the SharePoint line says the module checks each value and no host route writes one yet, and line 158 names a Sweep call, not the host's; this item stays open until it lands
    - Source: the review of pull request 183, its findings m1 and I1, by this pass's read
    - Jira: OXPD2-90 (a comment of this pass names this item)
    - Discovered: 2026-12-05 by the build and the review of pull request 183
```
```
[[TEXT BL-I2]]
<<N2>>. - [ ] Panel Hub and module READMEs (seen at pull request 183): the Hub README says the host is not built while the server serves the hub's prompt, and the module README's Pages list names no Hub, Common or Universal Print folder
    - Where: `src/Datasec.Suite.Panel/Hub/README.md` lines 5, 28 to 29 and 50, and the Pages list of `src/Datasec.Suite.Panel/README.md` (lines 12 to 25), at main bc60ff07 by this pass's read
    - Symptom: Relayed from the build record of pull request 183 (seen, not owned by its kit) and its review (I2): the Hub README's opening line and two rows of its table say the host is not built yet, and its Not built list names the host routes, while the server serves the hub's prompt page and answers its Microsoft path with the error page; the module README's Pages list names the OneDrive, SharePoint, Teams, Mailflow and States folders and no Hub, Common or Universal Print folder; text only, no behaviour effect
    - Why deferred: outside that landing's paths; owed to the panel module's next text round: the Hub README says which of its pages the host serves and what its Microsoft path answers, and the Pages list names every folder of pages, with a census that each old sentence is gone; this item stays open until it lands
    - Source: the build record of pull request 183 (its lines seen, not owned) and its review's I2, and this pass's read of the two files at main bc60ff07
    - Jira: none filed for this item (OXPD2-92 holds the panel host routes)
    - Discovered: 2026-12-05 by the build of pull request 183
```
```
[[TEXT BL-I3]]
<<N3>>. - [ ] SharePoint text AllSites (seen at pull requests 181 and 183): the panel's SharePoint texts hold AllSites, which no page shows
    - Where: `src/Datasec.Suite.Panel/Apps/SharePoint/SharePointStrings.cs` lines 13 and 60, at main bc60ff07 by this pass's read
    - Symptom: Relayed from the build records of pull requests 181 and 183 (seen, not owned by either kit): the text is defined and no page of the module shows it; no behaviour effect
    - Why deferred: a code change, outside a records pass and outside the text-only frame of pull request 183; owed to the next code round of the SharePoint pages: a page shows the text or the text is removed; this item stays open until it lands
    - Source: the build records of pull requests 181 and 183, and this pass's read of the file at main bc60ff07
    - Jira: none
    - Discovered: 2026-12-05 by the build of pull request 181
```
```
[[TEXT BL-I4]]
<<N4>>. - [ ] Device-code sign-in cells (after pull request 184): three ends of the body read, and the caller's cancel during a body read, are pinned by no cell
    - Where: `tests/Datasec.Suite.Identity.Entra.Tests/DeviceCode/DeviceCodeTests.cs` (the cells DC12 and DC16 to DC18, by the review) against `src/Datasec.Suite.Identity.Entra/DeviceCode/DeviceCodeSignIn.cs` lines 421 to 426 (the finally), at main bc60ff07 by this pass's read of the finally
    - Symptom: Relayed from the review of pull request 184 (GO WITH FINDINGS, round 1 of 2; its I3 and I4, information): of the five ends the finally's comment lists, a cell reads the working buffer after two only (a cancel below the code, DC16, and an unnamed type, DC18); the normal end, a transport failure and a body over the bound are pinned by no cell, and the test body has no ending that completes normally; no cell drives the caller's cancel during a body read (DC12 cancels before the first poll); by source one finally covers every end, so nothing is left uncleared today, but a later change that clears in a catch only would escape for those ends
    - Why deferred: no behaviour gap today; owed to the next change of the device-code sign-in: a test body that ends normally after its first read, with the working buffer read as zero after a successful start, rows for a transport failure and a body over the bound, and a cell for the caller's cancel during a read; this item stays open until they land
    - Source: the review of pull request 184, its findings I3 and I4, by this pass's read
    - Jira: none
    - Discovered: 2026-12-05 by the review of pull request 184
```
```
[[TEXT BL-I5-JW]]
<<N5>>. - [ ] The product owner's action (his ruling of 2026-12-05, C-<<C-FONT>>): one HP Forma test page on the M577 in the next printer session, then the screens switch if it renders and fits
    - Where: the next printer session on the M577; the panel's shared stylesheet and the font files are not changed by this item
    - Symptom: His label, as he chose it: 'test HP Forma on the M577 during the next printer session, then switch if it works'; until then the panel screens keep the printer's own font, and PDFs and documents use HP Forma (the option's detail)
    - Why deferred: needs the M577 and his presence at it; owed: one small test page with the font in the next device run, read for whether it renders and fits; if it does, a later lane switches the screens (one stylesheet change plus the font file) and re-checks every screen's fit; this item stays open until the test has run and its result is recorded
    - Source: his tap of 2026-12-05 07:29:08 on the card on the printer screens' font (C-<<C-FONT>>)
    - Jira: <<JKEY>> (created by this pass, assigned to him)
    - Discovered: 2026-12-05 by his ruling
```
```
[[TEXT BL-I5-JN]]
<<N5>>. - [ ] The product owner's action (his ruling of 2026-12-05, C-<<C-FONT>>): one HP Forma test page on the M577 in the next printer session, then the screens switch if it renders and fits
    - Where: the next printer session on the M577; the panel's shared stylesheet and the font files are not changed by this item
    - Symptom: His label, as he chose it: 'test HP Forma on the M577 during the next printer session, then switch if it works'; until then the panel screens keep the printer's own font, and PDFs and documents use HP Forma (the option's detail)
    - Why deferred: needs the M577 and his presence at it; owed: one small test page with the font in the next device run, read for whether it renders and fits; if it does, a later lane switches the screens (one stylesheet change plus the font file) and re-checks every screen's fit; this item stays open until the test has run and its result is recorded
    - Source: his tap of 2026-12-05 07:29:08 on the card on the printer screens' font (C-<<C-FONT>>)
    - Jira: none yet (this pass held its Jira writes; a ticket assigned to him is owed)
    - Discovered: 2026-12-05 by his ruling
```
```
[[TEXT BL-I6]]
<<N6>>. - [ ] Release check job reader (after pull request 185): a top-level key written after the jobs block is read into the last job, and the re-entry by an on: block after the jobs block, which fails closed, is pinned by no cell
    - Where: `build/tests/test_oxpd1_edition.py` lines 96 to 113 (the job reader) and 141 to 145 (the outside keys), and cell K27 of `build/tests/test_release_followups.py` (line 608), at main bc60ff07 by this pass's read
    - Symptom: Relayed from the build record of pull request 185 (its stated limit, which the coordinator ruled a named limit on 2026-12-05) and its review (GO WITH FINDINGS, round 1 of 2; its m1 and m3, Minor, and its I2, information): a top-level key of the workflow (env: or concurrency:) written after the jobs block, whose child lines are shaped as steps, is read by the job reader into the last job and not collected as an outside key, so a guard and an upload both placed there read as guarded; only lines that never run (they follow every real step of that job); every probed re-entry fails closed, but the one by an on: block after the jobs block with a trigger named like a job is pinned by no cell (a mutant that collects outside keys only before the first jobs block left the whole suite green); separator bytes the YAML reader does not break on, inside the jobs block, can forge a guard step and are refused today by rule R6's byte rule; whether GitHub takes such a workflow is UNMEASURED
    - Why deferred: present before the landing and not made worse; a new parser rule is drafted and reviewed in its own round; owed to the next release-check round: a conservative rule (refuse a top-level key after the jobs block, or read under the jobs block only with an exact-line guard), with a cell for that shape and a row for an on: block after the jobs block with a trigger named like a job; this item stays open until it lands
    - Source: the build record of pull request 185 (its records line and the coordinator's answer of 2026-12-05) and its review's findings m1, m3 and I2, by this pass's read
    - Jira: OXPD2-24 (a comment of this pass names this item)
    - Discovered: 2026-12-05 by the build and the review of pull request 185
```
```
[[TEXT BL-I7]]
<<N7>>. - [ ] OXPd 1.x agent route (after pull request 187): two steps of the frame recorder stand outside every try, while the recorder's summary says its failure never changes the route's answer; the capture stream leaves the span read and the copy to their base forms
    - Where: `src/Datasec.Suite.Server/Oxpd1/AgentRoute.cs` line 41, and `src/Datasec.Suite.Server/Oxpd1/AgentFrameRecorder.cs` line 19 (the summary) with its capture stream, at main bc60ff07 by this pass's read
    - Symptom: Relayed from the review of pull request 187 (GO WITH FINDINGS, round 1 of 2; its m1, Minor, and its I1, information): the switch's read (on every request, off included) and the making of the capture stream are outside every try, so an exception there would leave the route and the host would answer 500 in place of the endpoint's answer; with the host's own settings providers that is not known to happen (UNMEASURED); the capture stream does not override the span read or the copy, whose base forms rent a shared buffer and return it uncleared, and the landed endpoint does not use them today
    - Why deferred: theoretical today, and every line of that landing was frozen; owed to the next change of the agent route: the switch's read made false on any exception and the stream's making guarded, or the summary narrowed to a failure while it keeps or writes; and the span read and the copy overridden or named, when the device kit or the next route change is written; this item stays open until it lands
    - Source: the review of pull request 187, its findings m1 and I1, by this pass's read
    - Jira: none
    - Discovered: 2026-12-05 by the review of pull request 187
```
```
[[TEXT BL-I8]]
<<N8>>. - [ ] Server README (after pull request 187): two sentences say the route and the host write no log line, which does not hold with the frame recorder switched on
    - Where: `src/Datasec.Suite.Server/README.md` lines 135 and 596, at main bc60ff07 by this pass's read
    - Symptom: Relayed from the build record of pull request 187 and its review (its I5, information): 'the route writes no log line' (line 135) and 'The host's own code writes no log line.' (line 596) hold while the recorder's switch is off; switched on, the recorder writes one line per request through the route; text only, no behaviour effect
    - Why deferred: the README was another change's file in that wave; owed to the next change of the Server README: a line naming the recorder's switch beside each sentence, with a census that no sentence still says no log line without it; this item stays open until it lands
    - Source: the build record of pull request 187 (its records lines) and its review's I5, by this pass's read
    - Jira: none
    - Discovered: 2026-12-05 by the build of pull request 187
```
```
[[TEXT J-KA-SUM]]
The product owner's action: one HP Forma test page on the M577 in the next printer session, then switch the screens if it works
```
```
[[TEXT J-KA]]
Records pass of <<WRITE-DATE>>. His own action, from his ruling of 2026-12-05 07:29 on the font of the printer screens, recorded in the project's clarifications as C-<<C-FONT>>: keep the printer's own font on the screens for now; test HP Forma on the M577 during the next printer session, then switch if it works.
The one thing needed from him: in the next printer session on the M577, look at one small test page drawn with HP Forma and say whether it renders and fits. If it does, a later change switches the screens (one stylesheet change plus the font file) and re-checks every screen's fit. Until then the screens keep the printer's own font, and PDFs and documents use HP Forma.
The project's backlog carries this as owed item <<N5>>. This ticket moves nothing in the build.
```
```
[[TEXT J-6]]
Records pass of <<WRITE-DATE>>: pull request 183 (48fc19ca, C-<<C-L183>>), merged on 2026-12-05, makes the Universal Print update record's reasons text and the request builder's refusal text name the reason's character rule; owed item 322 is ticked.
Pull request 184 (4baca52d, C-<<C-L184>>), merged on 2026-12-05, makes the device-code sign-in's body read clear its buffer on every end of the read and corrects the prompt's summary and the sign-in module's README; owed items 302, 309 and 295 each carry a note and stay open, and the cells its review named are owed item <<N4>>.
This note moves nothing and the ticket stays open.
```
```
[[TEXT J-90]]
Records pass of <<WRITE-DATE>>: pull request 183 (48fc19ca, C-<<C-L183>>), merged on 2026-12-05, corrects the Jobs library README: the last find's sentence says two jobs of the call in one list refuse the find and the first list that names a job gives the result, line 5 drops its pointer to the Limits, and the Limits name the four members no other project calls. Owed item 329 is ticked.
The README's sentence that names the host's Sweep is owed item <<N1>>. How HP's devices list, shorten, keep and cap jobs is still not measured.
This note moves nothing and the ticket stays open.
```
```
[[TEXT J-93]]
Records pass of <<WRITE-DATE>>: at main bc60ff07 the link rule of state actions refuses a . or .. segment, and the link cell K01 holds rows for /panel/.. and /panel/../admin, as pull request 138 landed them (C-223). Owed item 285 is ticked in the project's records.
By this ticket's Done when the change is its fix; whether to move it to Done is left to the coordinator. This note moves nothing.
```
```
[[TEXT J-24]]
Records pass of <<WRITE-DATE>>: at main bc60ff07 the release guard judges or names every shape of owed items 11 and 23: an archive it knows by its magic is a finding, never a skip, a .NET single-file bundle, compressed or not, is a finding, and what is still not seen is named in its own Limits; both items are ticked in the project's records.
Pull request 185 (bf950869, C-<<C-L185>>), merged on 2026-12-05, makes the plain-job check judge nothing when a job's name is also a job key outside the jobs block, such as a trigger under on: above it (cell K27); owed item 325 is ticked. A top-level key written after the jobs block is still read into the last job, for lines that never run; that limit is owed item <<N6>>.
Owed item 27's pin half is met (setup-dotnet pinned to the commit of v6.1.0, the latest release); whether the pdb files and the web.config ship is still open. The release mode and the first package are not built.
This note moves nothing and the ticket stays open.
```
```
[[TEXT J-25]]
Records pass of <<WRITE-DATE>>: a read-only probe of the release checks at main 589f8a12, made on 2026-12-05, found both shapes of this ticket refused by rule R6 (4 of 4 rows as wanted, its control fired; relayed), as the note of 2026-11-23 says pull request 19 made them.
Owed item 67 carries what remains. Whether this ticket is closed is not decided by this note. This note moves nothing and the ticket stays open.
```
```
[[TEXT H-HEAD]]
## <<WRITE-DATE>> <<HHMM>> AEDT: the landings of pull requests 183 to 187, the readiness placement of 2026-12-05 and two rulings of the product owner recorded (C-<<C-FONT>> to C-<<C-L187>>), owed items 11, 23, 195, 221, 224, 285, 317, 322, 325, 327, 328, 329 and 330 ticked, notes under owed items 27, 152, 225, 270, 274, 295, 297, 302, 309 and 311, new owed items <<N1>> to <<N8>> (records seat)
```
```
[[TEXT H-LAND]]
- Recorded: his two taps of 2026-12-05 (the printer screens keep their own font until one HP Forma test page on the M577; the design of users' tokens kept as written, with his note), pull requests 183 (48fc19ca, the texts of owed items 322, 327, 328 and 329), 184 (4baca52d, the device-code body read and the sign-in module's texts), 185 (bf950869, the plain-job check and owed item 325), 186 (d515a971, one more name the operator verb secret-put stores) and 187 (bc60ff07, the OXPd 1.x agent route's frame recorder, off unless switched on), each reviewed before it merged (GO WITH FINDINGS, no Blocker or Major) and landed by squash, and the readiness placement of 2026-12-05 (one sentence given its old words again; its review GO). Their open findings are owed items <<N1>> to <<N4>> and <<N6>> to <<N8>>; his action is owed item <<N5>>.
```
```
[[TEXT H-OWED]]
- Owed list: thirteen items ticked (322, 327, 328 and 329 by pull request 183; 325 by 185; 330 by the placement; 11, 23, 195, 221, 224, 285 and 317 on this pass's read of main bc60ff07); notes under 27, 152, 225 (by 186), 270 (by 187), 274, 295, 297, 302, 309 and 311, each still open.
```
```
[[TEXT H-JIRA-W]]
- Jira OXPD2: <<JKEY>> created for his action, assigned to him; one comment each on OXPD2-6 (<<J6-ID>>), OXPD2-90 (<<J90-ID>>), OXPD2-93 (<<J93-ID>>), OXPD2-24 (<<J24-ID>>) and OXPD2-25 (<<J25-ID>>); no issue moved, edited, linked or deleted.
```
```
[[TEXT H-JIRA-N]]
- Jira OXPD2: nothing posted by this pass (held); the ticket and the five comments it built are in its full record.
```
```
[[TEXT H-NOTDONE]]
- Not done by this pass, the coordinator's or the product owner's: the HP Forma test page and any screen's font; a better way for users' tokens; the work held while the tokens card was open; the device run that captures a request for owed item 270; the held work that makes the Microsoft sign-in live; owed items 27, 152, 225, 270, 274, 295, 297, 302, 309 and 311, each still open; anything to HP, Microsoft or any person; nothing was run on or sent to any printer by this pass.
```
```
[[TEXT H-FULL]]
- Full record: `1_Project_Definition/Briefs/2026-12-05_B2629A_R414_STATUS.md` (the records seat's own, with every count, its controls and each file's sha256 before and after).
```

## THE FROZEN TABLE (characters, lines and sha256 of each text, UTF-8, unfilled; MEASURED-BY-DRAFTER by `<d>tools/mktable.py` over the drafter's text source; the tool re-parses YOUR copy at every command: a difference is a STOP)
| id | characters | lines | sha256 |
|---|---|---|---|
| C-FONT | 2358 | 13 | `3e176b3f431a786448bdb9eb0d258f2d782ce7089cdfd184adbc5a94ae237681` |
| C-TOKEN | 2698 | 15 | `8f5f930d3aa593c93661ed01b35f0f683dcd37595c054e01fb09cbbb155484b4` |
| C-L183 | 2702 | 7 | `9c561fb88bea50d42937e700689cf2df111b6f4d95ecf337e6aedc8180239b3b` |
| C-DOC330 | 1120 | 5 | `ff377447f660052c332c395bdd5dec4356d94bc0a6b400364089df49efaa0b50` |
| C-L184 | 2713 | 7 | `f21534d86541a927a96e89a9ddbdc3abdf4535554e9f3d11274c8a404c2601b3` |
| C-L185 | 3223 | 7 | `594c90ece33a34d79a9d9758e64ba84500f8043a884b9b020345671bf76a7bbc` |
| C-L186 | 3038 | 7 | `e7dc94543c0de722f86e28dc9322f0a5ac556ffeb34da7588f77c5dac60b670c` |
| C-L187 | 3632 | 7 | `4d0011d48387217b79cc096d8c4fced8d05c977fe1b8c6aaabe4759e6d787d34` |
| T-11 | 645 | 1 | `f4d0b6820035d9bebe4013fe0935d5a162d9fa8e5cfb58ad545cc7c1021167bf` |
| T-195 | 622 | 1 | `ef67e8cd601028915ea0f59d55ef5b9904f1c50eaa2fd2140f9ea63bc55db47c` |
| T-221 | 919 | 1 | `1a28b13ccae3ac434297d35014f008d1af4779261c0497990030a6c5bc66b752` |
| T-224 | 614 | 1 | `1b363694f7de3a44b80cf271463927790f88dbf0eee2343932a9e920889dcb26` |
| T-23 | 745 | 1 | `10430dbc9a6fc8816240516fdcb1db766ddaad0db7c5dbd5abe88f5d7ecfa1c4` |
| T-285 | 568 | 1 | `fe660926427705f271b1bb5721288bc0c0a6ad85d50b670bfba273bd90d16b81` |
| T-317 | 541 | 1 | `a257baeecf7ee25eb088c092bc20af83cbe51feb5ff4de0513a4bbfa98174ab5` |
| T-322 | 299 | 1 | `b98443daa09ea60eea0fe62de68faa9571d16fa099c8f9bb171f96ecba6e0872` |
| T-325 | 654 | 1 | `aa0f4160e12c997ea525534360543ce3d2be8364c08a6492968ea96c753542cd` |
| T-327 | 504 | 1 | `7fbdf4b703025fef631f3e96d3e7074220065e80ff314c65a6dba8c12cb54616` |
| T-328 | 366 | 1 | `9149d1b61a88a821c3a5f514b0630664274c9313d1f5c3d2763089ca2c4f05e3` |
| T-329 | 515 | 1 | `efe841d87f9edbdb22b217db812ff380b32b36990975d301842325887fff8535` |
| T-330 | 331 | 1 | `fd30656fde14464bc73d5d5ab0c077710dbbe27a8a547047c48ed35f099dcc33` |
| BL-NOTE-27 | 458 | 1 | `7b7036b52d5190ba984fc89cea02d03d635e181efdea83388228a213fa1036e4` |
| BL-NOTE-152 | 643 | 1 | `6645ddef1da99a8a5828d16c51fb34416112698c29ab0b49c5402359c665921a` |
| BL-NOTE-225 | 923 | 1 | `0d6163d9573951ea9b662576aea754cd8ec44418a95f25ece1cbe987f8b0d7d1` |
| BL-NOTE-270 | 672 | 1 | `1c9de93e770a721a492d81e59346a6e4df9d0622ee25aec232dd0a81c1ce622a` |
| BL-NOTE-274 | 433 | 1 | `7f4d0eb6a98ec0d430c8c3abc6f8dc9d3c7aa3a5e43c91313e69b7173e433f8e` |
| BL-NOTE-295 | 541 | 1 | `c767af4c0bc8ee2474e6814f9b4165fe15b44452f01f79ee84c2d5f421bbddc1` |
| BL-NOTE-297 | 601 | 1 | `f3321d04f563e852276a4d8d6c534871d6c64a7d337fc29810f51bebb1703650` |
| BL-NOTE-302 | 537 | 1 | `f59abbed35c05b9fabba9b3d56ec718469b20f4fd02b22a28612e01be0e48f2a` |
| BL-NOTE-309 | 830 | 1 | `178427918aec0dd068a3984eba2e64f62c89e182ab85616b7458cf2b04e4a269` |
| BL-NOTE-311 | 438 | 1 | `cf1c598c35a66db08da11a3e0d0d5b96a0e52954b7856de75d53ca95b6c60892` |
| BL-I1 | 1453 | 7 | `ce48c82fc5d7004d266d3e27ab1dd6eb6c60477074462322b10d637bb97cc6f6` |
| BL-I2 | 1558 | 7 | `e7be0abe3e4fe6c3ce5d783b384801e894ba9968e847145594ae003d2d7337d8` |
| BL-I3 | 890 | 7 | `c2de90ea1992e2fc7b1f502c4520baff933e58151dea956566fa86547a351088` |
| BL-I4 | 1637 | 7 | `dbfabfbb17c5120aee84529651b977b7e9db560b88ccb6c52b0dd03c2f28230a` |
| BL-I5-JW | 1126 | 7 | `cbddbb281f15f178d70083bbde18d7dc643edf9895f11e59a642bf1fdf4a9446` |
| BL-I5-JN | 1153 | 7 | `ec2712bdfe3b055ac06dd758ee30c03428fabb1d4bf9148005a9ced631f6929b` |
| BL-I6 | 2205 | 7 | `35933e9ed4c43d028f2fa47c002385a8cebad9f200fdc4a2e7be2fe374d58fbe` |
| BL-I7 | 1674 | 7 | `ec838925795df64bfc4bcba5e266f879e4d4cc80074a46332b796cd036996946` |
| BL-I8 | 1090 | 7 | `08dfaeb694d435ae12a5e0e6c7b9c96a50e64f3cb9a4985920adbb6aec92d999` |
| J-KA-SUM | 127 | 1 | `8f64caba240251f45abede92f13d81c9176ccc17b5bfd1aea2a048933fba9bd5` |
| J-KA | 780 | 3 | `6ae2e0d55f635c1afd48a7faca8f1262ff12013a96f6ed63775208d02dab89b1` |
| J-6 | 630 | 3 | `ae1dd62b636530a5a95fa4a745339cc3c64195cb21accd335a373017936ad0a4` |
| J-90 | 584 | 3 | `a2d7078504caad87fa0cf894e6c7b9c00e505be3c0173524a5a7f235d3061d02` |
| J-93 | 395 | 2 | `16e2f35674f1ce7ee1b8991262abe1277dd091cf7049c1993304691073cede9b` |
| J-24 | 982 | 4 | `d4c61dcba0c46db9e23a152a479428df418c458ece83b8ada665e33d65d1aabf` |
| J-25 | 417 | 2 | `544d22160cac9dfaa6dd90bd9eff05093fe73022ae16fa7a03e6a341b56207d5` |
| H-HEAD | 396 | 1 | `bd9da43f01dfa6dbc03cd5aa0a93fe9a5ac89e319d41192bb6b921cbe9ff6fe4` |
| H-LAND | 839 | 1 | `5dc959cc098a68180d19b6ccce9749ec1d2e4cbac4957e6e3e2e3d81e941a52b` |
| H-OWED | 285 | 1 | `108b57ae999320e4f1f91f7e6d74cbdfcb27d7438cb758eb968f703883fd3905` |
| H-JIRA-W | 242 | 1 | `532bf1451443f0f78ed96d31ea188087fa4f7eb4a9ba0f8f000edf42e2991067` |
| H-JIRA-N | 115 | 1 | `cb0fe19ca423e4a4958469239eddd2da6b16f1e7ba56daafc87b3198a5ccf42d` |
| H-NOTDONE | 478 | 1 | `59ddeeaf9833b16840ad7077ee5b0d99f950fb58308faf1b8c77a515de9fcb42` |
| H-FULL | 175 | 1 | `188903c5d0c4104d16182fa96b878b8d0ac156b452ff608a970bdf444f5b6e1d` |

## HOLDS
- **No sentence that anything is built, measured, ruled, run or done that a read of yours, a record line or his recorded words do not show.** In particular: owed item 309 is NOT ticked (the review of 184's I7); 302 and 295 are NOT ticked; 27 is NOT ticked (its `.pdb`/`web.config` half is open); 225 and 270 are NOT ticked (186 is an import for the secret's name only; 187 is the code half of 270's first note, and no device run is made); 152, 274, 297 and 311 are NOT ticked (each a part only); the HP Forma test is NOT run; no screen, stylesheet or font file changes; no better way for users' tokens is found or proposed; the build records of pull requests 185 to 187 are NOT edited (the 186 correction is a records line, never an edit of that STATUS). Every text you write is a frozen text of this kit with its fills; you add, shorten or reword nothing.
- **No repository text is changed by this kit.** The wording findings become owed items N1, N2 and N8; the code findings N3, N6 and N7; the cell findings N4 (and N6's row).
- **Records writes (DRAFTER_RULES, MEASURED LITERALS 6):** the tool builds AND encodes the whole new content first, checks that the live file still equals its pin and the Step-0 before-copy, writes a temp file beside the target (`<file>.b2629a.tmp`), then `os.replace`s it; it encodes only the ADDED bytes and refuses any added byte above 126 (`CLARIFICATIONS.md` already holds bytes above 126; `BACKLOG.md` and `history.md` hold 0). A tick changes only the three characters `[ ]` to `[x]` on the item's first line; the BACKLOG proof undoes the 13 ticks and removes the added lines and must get the old file back. After 4a, also run `head -c <bytes of before/CLARIFICATIONS.md> '<live CLARIFICATIONS.md>' | cmp - '<lane>/before/CLARIFICATIONS.md'` and print its rc (0 wanted).
- **The Jira create is ONE request of ONE shape**, built at Step 3 and held in `build.json`: `POST /rest/api/3/issue` with `fields` exactly `project` OXPD2, `issuetype` `10030`, the frozen summary (J-KA-SUM), the frozen description (J-KA, three paragraphs), `assignee` `616503d4bfa2c1006b1971d1` (Jira's display name Kamil Kreiser, read by GET `myself` at the B2624A drafting; the project's Jira login is that account, so he is also its reporter) and `labels` exactly `oxpd-kamil-action`; no `update`, no link, no due date, no parent. The fence refuses any other body, a second create, a create after a comment, and any POST under JIRA NONE. Before it, the tool searches the label and STOPs if an issue with the same summary already stands. Jira will notify him as assignee: that is the purpose of the project's rule, not a message from you.
- **No history.md entry other than the tool's, even at wrap: STATUS only.** No message to any human. No HPSM item. No Azure, no device, no azbridge, nothing run on or sent to the M577. Never delete (quarantine into `<lane>/_quarantine/`). Never print a credential; the tool reads the Jira login in-process by key name.
- **Never set `B2629A_LANE` or `B2629A_KIT`** (the drafter's prototype switches; the tool refuses every write when either is set).
- **Git identity is never overridden:** this kit lets you commit nothing; never `git -c user.name/user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`; your READY section says `no commit made`.
- **Every working clock you write is printed by `date` in the same command that writes it** (the tool's `status` command does this: `python3 -I -B '<lane>/b2629a.py' status '<text>'` appends `<date> | <text>` to your STATUS).

## THE WORK
Quote every path (the project path holds `!`). No `cd`. `python3 -I -B` for every Python call. Each step's output goes to `<lane>/logs/<step>.log` as well as your screen (`... 2>&1 | tee '<lane>/logs/<step>.log'`).

**PRIOR-WORK CHECK** is the tool's `check` (Step 2): each literal of its `PRIOR` must read 0 lines (case-blind) in the records files (all three, history included), with its controls reading 1 or more; your STATUS carries the counts in a `PRIOR WORK` section.

**Step 0 (REFUSE checks, then the lane).**
1. `date`; `date +%d%b`. Clocks: WORK DONE = Step 0 + 90 minutes; HARD STOP = the slot HARD-STOP. No write from HARD STOP minus 15 minutes; no Jira POST from HARD STOP minus 10.
2. `tmux display -p -t "$TMUX_PANE" '#{pane_id} #{@cockpit_name}'` prints your pane and `Datasec/OXPd2-R414`; `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` printed whole into STATUS. REFUSE 3 applies.
3. REFUSE 1, 2 and 6 (below), in that order, before anything is made.
4. `umask 077; mkdir -p '<lane>/before' '<lane>/facts' '<lane>/work' '<lane>/logs' '<lane>/_quarantine'`.
5. `cp -n` this kit (Tuesday's path in your launch line) to `<project>/1_Project_Definition/Briefs/2026-12-05_B2629A_SEAT-R414_oxpd2-records-prs-183-187-and-rulings.md`; `cmp` the two (rc 0); `shasum -a 256` both. This copy is the kit the tool reads.
6. `cp -n '<d>seat-tools/b2629a.py' '<lane>/b2629a.py'` and `cp -n '<project>/.tools/b1785/b1785.py' '<lane>/proj_b1785_copy.py'`; `shasum -a 256` each equals S20 and S21.
7. `cp -n` `<project>/1_Project_Definition/CLARIFICATIONS.md`, `<project>/BACKLOG.md` and `<project>/5_Project_History/history.md` into `<lane>/before/` (same base names); `shasum -a 256` each equals its pin (`953740fd...`, `a45980a8...`, `ab381370...`).
8. Write the STATUS (path below) with first line `RECORDS B2629A: PENDING`, within 5 minutes of step 1, then `python3 -I -B '<lane>/b2629a.py' status 'Step 0 done'`.

**Step 1 (selftest).** `python3 -I -B '<lane>/b2629a.py' selftest`. Its last line must read `SELFTEST: 56 cases, 0 FAIL` (the drafter's prototype run printed exactly that; it builds on the live files read-only, plants each control in `<lane>/selftest/`, and its last case passes only when the lane is the seat lane and the slot RECORDS reads WRITE, or refuses as it should under HOLD). Any `FAIL` is a STOP.

**Step 2 (check; read-only).** `python3 -I -B '<lane>/b2629a.py' check`. It checks the frozen table, the three pins, the 19 hashed sources (S1 to S19), n, m and the ticked count (280, 330, 137: any other value is a STOP; another writer has moved the files), that every item to tick or note is open, his words verbatim (10 checks), the history phrase `the landings of pull requests 183 to 187` (0 heading lines; control `the landings of pull requests 178 to 182 and the documents pass of 2026-12-05 recorded` 1), PRIOR WORK, the last (or first) lines of S5 to S19, every field of THE LANDINGS by GET (with each merge's tree against its head's, and 185's squash subject), the 84 LINE_FACTS at bc60ff07, main's tip and the open pull requests, the Jira login (`myself` = the assignee id), the five Jira issues' comment totals and the label's issue count. It writes `<lane>/facts/check.json` (with the fills) and prints one line starting `CHECK OK: n 280 m 330 X 137; sources 19 equal; rulings 10 verbatim; P-S 5 READY; P-G 5 equal; lines 84 hold;`. A `NOTE P-J` line (a comment total other than at drafting: OXPD2-6 3 last 41751, OXPD2-90 1 last 41754, OXPD2-93 1 last 41662, OXPD2-24 2 last 41753, OXPD2-25 2 last 41719, each re-read by this drafter at 10:39), a `NOTE P-L` line (the label holding other than 10 issues) or a `NOTE MAIN moved` line is printed into STATUS and is not a STOP by itself: Step 4b refuses a create whose summary already stands and a comment where the same first paragraph stands.

**Step 3 (build; writes only in `<lane>/work/` and `<lane>/facts/`).** `python3 -I -B '<lane>/b2629a.py' build`. It fills, scans every record line with the project scanner's `scan_record` and every Jira paragraph and the summary with its `scan_jira` (each must read 0 problems), builds `CLARIFICATIONS.md` and a probe of `BACKLOG.md` (with `OXPD2-0` standing in for the created key) in `work/` and proves each (CLARIFICATIONS: the old file is a byte prefix, headings 1 to n+8 gapless, no added byte above 126; BACKLOG: undoing the 13 ticks and removing the added lines at their positions gives the old file, owed items 1 to m+8 gapless, the ticked count 137 + 13, every other item's state unchanged, the eight new items open, each note and Closed line the last line of its item, the new run directly before the empty line and the anchor), builds a probe of `history.md` with dummy clock, key and ids and proves it, writes the five comment bodies to `work/J-6.txt`, `work/J-90.txt`, `work/J-93.txt`, `work/J-24.txt`, `work/J-25.txt` and the create's summary and description to `work/J-KA.txt`, and holds the create body in `build.json`. It prints one line starting `BUILD OK: CLARIFICATIONS`; on a WRITE-DATE of 2026-12-05 the drafter's prototype printed `BUILD OK: CLARIFICATIONS 057202dbb55e (C-281 to C-288); BACKLOG probe 8797c480fd5f (ticks 11 23 195 221 224 285 317 322 325 327 328 329 330; notes 27 152 225 270 274 295 297 302 309 311; new 331 to 338); history probe built; 154 record lines and 18 Jira paragraphs scanned 0; JIRA slot WRITE`. Then READ: `diff '<lane>/before/BACKLOG.md' '<lane>/work/BACKLOG.probe.md' | /usr/bin/grep -c -E '^[0-9]'` (33 at drafting) and the six `work/J-*.txt` files whole. Under RECORDS HOLD stop here with the last line `RECORDS DRY RUN ONLY: 2 files, 1 history probe, 1 create and 5 Jira bodies built, nothing written`.

**Step 4 (RECORDS WRITE only).** First re-read the panes (REFUSE 3) and `ls '<project>/1_Project_Definition/Briefs/' | /usr/bin/grep -c -E 'B2629A_(ANSWER|ADDENDUM)'`: an ANSWER or ADDENDUM file of this kit is read whole before going on. Then, in this order, each command once:
- 4a `python3 -I -B '<lane>/b2629a.py' write CLAR` (prints `WRITE CLAR OK at <date>`), then the `cmp` of HOLDS;
- 4b `... jira` (JIRA WRITE: one line `JIRA create <key> POST 201, assignee 616503d4bfa2c1006b1971d1, read back EQUAL, <date>`, then five lines `JIRA <key> comment <id> POST 201, read back EQUAL, <date>`, in the order OXPD2-6, OXPD2-90, OXPD2-93, OXPD2-24, OXPD2-25; JIRA NONE: `JIRA slot NONE: nothing posted`);
- 4c `... write BACK` (the probe rebuilt and compared to Step 3, then built with the created key in N5, or the NONE text);
- 4d `... write HIST` (the entry above R409's, with `HHMM` from `date`, the key and the five ids, or `H-JIRA-N` under NONE);
- 4e `... manifest` (prints `MANIFEST <sha256>` and the manifest lines).
The tool refuses a write out of this order, a second write of the same file, and a second run of `jira`. A STOP after a write: write nothing more, STATUS names what is written (from `<lane>/facts/writes.json`; a create that answered 201 is in it before any comment is tried).

**Step 5 (STATUS).** Rewrite STATUS whole (build it in `<STATUS>.tmp`, then `os.replace`): first line `RECORDS B2629A: <WRITTEN|DRY|HELD>`; sections `Questions`, `BLUF`, `Step 0` (clocks, panes, the four copies with sha256), `Step 1` (the selftest's last line), `PRIOR WORK` (the tool's `prior` counts from `check.json`), `CHECK` (the CHECK OK line and any NOTE line), `BUILD` (the BUILD OK line), `Records` (each file's sha256 before and after, from `writes.json`), `Jira` (the created key and each comment id), `HELD`, `NOT RUN`, `FOR TUESDAY` (at least: the C-numbers of C-FONT to C-L187, pasted from the tool's `check.json` fills, never typed, so the two ruling cards can be marked delivered; the owed numbers of N1 to N8; the created key; any landing after `bc60ff07`), `Deviations`, `Manifest`; a READY without a PRIOR WORK section is returned. Last line exactly one of the forms below.

### Chain step inputs
| step | inputs | produced by / exists at BASE |
|---|---|---|
| 0 | this kit, S20, S21, the three records files | BASE |
| 1 | `<lane>/b2629a.py`, `<lane>/proj_b1785_copy.py`, the kit copy, the live records files (read only) | step 0, BASE |
| 2 | S1 to S19, the pins, GitHub, Jira | BASE |
| 3 | `facts/check.json`, the frozen texts, the live records files | step 2, the kit copy |
| 4a | `facts/build.json`, `before/` copies | steps 0 and 3 |
| 4b | `facts/build.json` (the create and five bodies), `facts/check.json` (the totals), `facts/writes.json` holding CLAR | steps 2, 3, 4a |
| 4c | `facts/writes.json` holding JIRA (the created key, or `{}` under NONE), `before/BACKLOG.md` | steps 0, 4b |
| 4d | the key and five ids in `facts/writes.json` (or the slot JIRA NONE), `date` | steps 4b, 4c |
| 4e | `facts/writes.json`, the live files | steps 4a to 4d |
| 5 | every print above | steps 0 to 4e |

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY <one question>`; items 1, 2, 3 and 6 before the lane is made, the rest before the first write)
1. On Tuesday's kit (the path in your launch line): `/usr/bin/grep -c -E '_{4}'` prints a number other than 0 (the unstamped kit holds 9 such lines: the eight slots of the Stamp and the READ-WHOLE line); the last line does not start `READ-WHOLE-BY-TUESDAY: DONE`; the slot RECORDS reads other than HOLD or WRITE, or JIRA other than WRITE or NONE.
2. `<lane>` exists, or `<project>/1_Project_Definition/Briefs/` holds a file whose name holds `B2629A`, or `<project>/.tools/` holds a name holding `b2624a` (kit B2624A was launched after all: never run both) (at drafting: `.tools/` held no name matching `b2629`, `r414` or `b2624` (case-blind, 0 each), and `Briefs/` no name holding `B2629`, `R414` or `B2624` (0); control: `.tools/` held 1 name holding `b2616a`).
3. A pane other than yours whose name holds `OXPd2-` (another OXPd seat, records or build). Every other pane is named in STATUS and is not a bar (at drafting, 10:39:35, `tmux list-panes -a` printed `%0 tuesday`, `%1481 Datasec/MPS-M190` (another project) and four unnamed panes `%1353`, `%1354`, `%1482`, `%1483`; no OXPd pane, so no build seat was live on OXPd).
4. Any `STOP:` line from the tool.
5. The slot RULINGS-NEW names a row of his on this project after 07:31:01 on 2026-12-05 and does not say what to do with it.
6. `env | /usr/bin/grep -c 'B2629A_'` prints a number other than 0.

## PARTITION (from both sides)
**OWNED by you:** `<project>/1_Project_Definition/CLARIFICATIONS.md` (8 entries appended after C-280); `<project>/BACKLOG.md` (13 ticks with their Closed lines, 10 notes, and 8 items after item 330); `<project>/5_Project_History/history.md` (one entry above R409's); under JIRA WRITE one created OXPD2 issue and one comment each on OXPD2-6, OXPD2-90, OXPD2-93, OXPD2-24 and OXPD2-25; `<lane>`; your STATUS, HANDOVER and the Step-0 kit copy. **No repository path.** **NOT yours:** the deviation register and every other file of `1_Project_Definition/` (the design documents, `Registers/`, `Briefs/` but your own three; the build STATUS files of pull requests 183 to 187 included), `CLAUDE.md`, `SETUP_RUNBOOK.md`; every other Jira issue (OXPD2-1, OXPD2-71, OXPD2-73, OXPD2-89, OXPD2-92 and the action issues OXPD2-56 to OXPD2-88 included); every repository path; the decision store (no `decision_queue.sh` call of any kind: marking the two cards delivered is Tuesday's). **Beside you (MEASURED by the drafter at 10:39:35):** no OXPd build seat is live (no pane holds `OXPd`; open pull requests 0). The code lanes of commission B2620 (X260 to X265) have all landed or ended: X262, X265 and X264 are pull requests 185, 186 and 187, and the documents lane X263 ended with no pull request (its placement is owed item 330's tick, this kit's). This lane cites lines at the PINNED sha bc60ff07 only. An OXPd build seat may be launched and land a pull request while you run: it is the next records pass's (the tool prints `NOTE MAIN moved` and carries on); a build seat writes no records file and no Jira (each B2620 kit says so).

## STATUS FILE AND LAST LINE
`<project>/1_Project_Definition/Briefs/2026-12-05_B2629A_R414_STATUS.md`. **Last line, exactly one of:** `READY B2629A: <the first 40 hex of the MANIFEST sha256> | C-<n+1> to C-<n+8> | ticks 13, notes 10, new owed <N1> to <N8> | jira <created <key>; comments OXPD2-6 <id>, OXPD2-90 <id>, OXPD2-93 <id>, OXPD2-24 <id>, OXPD2-25 <id>|none>` | `RECORDS DRY RUN ONLY: 2 files, 1 history probe, 1 create and 5 Jira bodies built, nothing written` | `HANDOVER B2629A: next <step> | done <steps>` | `STOPPED: NEEDS TUESDAY <one question>` | `WORKING: <step>, <time>` (interim; the time printed by `date` in the same command).

## STANDING LINES
No message to any human (no mail, no board post, no Jira text beyond the create and the five comments). Jira writes only as this kit's scope says. Never delete (quarantine). PRIOR-WORK CHECK as above. No HPSM item.

## THE LAUNCH (Tuesday's; the seat runs on Opus: the project's `CLAUDE.md` line 7 names the newest Opus for every agent on the project; the model id `claude-opus-5-5` is `models_latest.json` line 17; `fleet/specs/model-routing.md` line 18 carries the standing Opus override; launch only when no other OXPd records pane runs, and never beside or after kit B2624A)
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-R414 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2629A_SEAT-R414_oxpd2-records-prs-183-187-and-rulings.md'"`
(B2624A's form with this kit's path, pane name and level; NOT run by the drafter. Ports: none. No heavy slot (no build, no test run). Sized at 40 to 75 minutes of one Opus seat; target READY = Step 0 + 120 minutes. **Seat id:** `ls tuesday/briefs | grep -c R414` printed 0 before this kit was written; control `R413` printed 2.)

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1 (Jira):** default WRITE: one create assigned to him (his action, the project's rule of 2026-11-24) and five comments (OXPD2-6 the two landings' Universal Print and sign-in parts; OXPD2-90 the Jobs README; OXPD2-93 the 285 tick; OXPD2-24 the 11/23 ticks, 325's close by pull request 185, N6 and 27's pin half; OXPD2-25 the relayed probe). No comment for pull requests 186 and 187 (owed items 225 and 270 name no Jira issue) nor for the sweep items (OXPD2-71, 73, 89 are left to a later pass). Alternative NONE: no POST; N5 says a ticket is owed; the history entry says so.
- **Q2 (owed item 309):** default NOT ticked, a note (the review's I7 binds; the third clause is a Limit, not a change). Alternative: none offered (the commission binds it).
- **Q3 (owed item 317, against R409):** default TICKED. R409 left it open for F4 (its note: "its F4, the never-answering cell's suspended call, is not touched, so the item stays open", `BACKLOG.md:2442`). But the item's own text names F4 only in its Symptom, as "information ... a landed behaviour of the holder" (`:2437`), and its Why deferred names only F1's remedies and its close: "dispose in the catch only when the answer is not the one held, under the entry's lock, or say so in the seam's summary; this item stays open until one lands" (`:2438`); pull request 179 landed both (R409's own note, `:2442`; `CloudDeviceTokenHolder.cs:314`-`:316` at bc60ff07). The Closed line names F4 as information the item does not ask to change. Alternative: no tick, the item open for F4 (re-draft T-317 as a note).
- **Q4 (owed items 11 and 23):** default TICKED: every shape they name is now a G3 finding or a named Limit of the guard, and no packaging step exists. Alternative: a note each, the items open until a packaging lane (re-draft).
- **Q5 (owed item 285 and OXPD2-93):** default 285 TICKED, OXPD2-93 a comment only, NOT moved (records kits move nothing; the ticket's own comment of 2026-12-03 leaves the move to the coordinator). Alternative: a move to Done by a later kit with a tested transition.
- **Q6 (owed item 27):** default a note (pin half met; the `.pdb`/`web.config` half open). Alternative: none.
- **Q7 (the review of 184's I1 to I4):** default I1 folded into 302 (its M4), I2 into 309, I3 and I4 one new item N4. Alternative: four new items.
- **Q8 (the review of 183's m1 and I1):** default one item N1 (both wording, both the next README text round). Alternative: two items.
- **Q9 (X260's three seen-not-owned items, its Q-A4 default):** default N2 (the Hub README and the module's Pages list, with the review's I2) and N3 (AllSites, a code change). Alternative: one item.
- **Q10 (OXPD2-25):** default a comment only (RELAYED probe; the ticket's acceptance names cells and mutants a records pass cannot see). Alternative: no comment.
- **Q11 (his words):** default the two rows (font, tokens) carried; the 07:28 row is another card's, not carried; a row after 07:31:01 at the stamp is REFUSE 5.
- **Q12 (owed item 325):** default TICKED by pull request 185 (the second way its Why deferred names; K27 in place of the K25 row it names). Alternative: a note, open until a K25 row (re-draft).
- **Q13 (the review of 185):** default m1 + m3 + I2 one new item N6 (the limit round); m2 recorded as applied at the merge (the squash subject, checked by the tool); I1, I3 to I6 named in C-L185 only. Alternative: m3 its own item.
- **Q14 (the review of 186's m1):** default a correction line in C-L186 and in the note under owed item 225; the build's STATUS untouched; no new item (the review asks no code change). Alternative: a new owed item for a red proof of EV03's read-back.
- **Q15 (owed item 270):** default a note, NOT ticked (code half only; the device run is a later kit; the held tenant-write work stays held). Alternative: none.
- **Q16 (the review of 187):** default m1 + I1 one item N7 (the next route change), I5 with the build's FOR RECORDS one item N8 (the next Server README change, citing `:596`). Alternative: one item.
- **Q17 (the B2630 sweep's items, Tuesday's addition):** defaults by this drafter's read at bc60ff07: TICKED 195 (both halves), 221 (the link rule and its rows; a dot stays allowed inside a segment, as the states' rule), 224 (both halves); NOTES 152 (only the unlistable folder; its own shape stands), 274 (E08 still reads ServerHost only), 297 (the not-served and Not built lines only), 311 (the module README part only); NO NEW RECORD for 85, 267, 277 and 290 (the part the sweep names was recorded by an earlier pass: 85 on 2026-11-26 and 2026-12-02, 267 on 2026-12-03, 277 and 290 on 2026-12-04; nothing else of theirs has landed by this read). Alternative for 221: a note, open until a dot is refused outside an asset's file name (re-draft T-221).

## Stamp
Tuesday stamps; leave every slot as it stands. The unstamped copy reads 9 slot lines (the eight below and the READ-WHOLE line).
- STAMP (what Tuesday read whole and re-printed at source, and the clock): s407 read this kit whole with the Read tool (lines 1-590) and stamped at 11:18; re-printed at source in this session: the three records files' sha256 heads equal the pins (953740fd5ecd, a45980a8b4e7, ab3813706d88); BACKLOG.md lines 2435-2442 (owed 317: Why deferred names only F1's remedy, R409's note says PR 179 landed it, so Q3's tick premise holds); .tools/ and Briefs/ hold 0 names matching b2629|r414|b2624 (case-blind); models_latest.json line 17 model_id claude-opus-5-5. Not re-read by s407: the 84 LINE_FACTS, the GitHub landing fields and Jira totals (the tool's check reads them).
- RULINGS-NEW (his OXPd board rows after 07:31:01 on 2026-12-05, at the stamp): none: kam_rulings_today.sh read the live board as seat tuesday, 4 rows of 4, newest 07:31:01, TAPPED-BUT-OPEN none (the read just before this stamp).
- QUESTIONS (Q1 to Q17: each default kept, or the re-draft it needs): every default kept (Q1 WRITE, Q2 to Q17 as written); Q3 premise re-read at BACKLOG.md 2435-2442 by Tuesday; the Q17 readings are the drafter's at bc60ff07, not re-read by Tuesday.
- JIRA (WRITE or NONE): WRITE
- RECORDS (HOLD or WRITE): WRITE
- MODEL-AND-LEVEL (the model id and level): claude-opus-5-5 (models_latest.json line 17), BRIEF_SEAT_LEVEL=opus
- HARD-STOP (an absolute clock): 2026-12-05 13:45 AEDT
- PANES (the panes at the stamp, printed): %0 tuesday; %1481 Datasec/MPS-M190 (another project); %1353, %1354, %1482, %1483 unnamed; no OXPd pane
READ-WHOLE-BY-TUESDAY: DONE 11:18 by s407 (Read tool, 590 lines)
