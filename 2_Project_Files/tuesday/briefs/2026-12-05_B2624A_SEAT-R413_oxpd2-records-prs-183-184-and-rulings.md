# BRIEF B2624A | SEAT-R413 (records and Jira), OXPd 2: the records pass of 2026-12-05 for the LANDINGS OF PULL REQUESTS 183 AND 184 (main `4baca52d`), the READINESS PLACEMENT of owed item 330, the product owner's TWO RULINGS of 2026-12-05 (07:29 the panel font; 07:30/07:31 users' tokens), and a sweep of owed items 11, 23, 27, 285 and 317. **5 C-entries (C-FONT, C-TOKEN, C-L183, C-DOC330, C-L184, in that order); in BACKLOG 9 ticks (owed items 11, 23, 285, 317, 322, 327, 328, 329 and 330, each with a Closed line), 4 notes (under owed items 27, 295, 302 and 309) and 5 new items (N1 to N5) after item 330; the deviation register NOT touched; 1 history entry; Jira (only if the slot JIRA reads WRITE): ONE issue CREATED in OXPD2 for the product owner's action, ASSIGNED TO HIM (label `oxpd-kamil-action`, no link, no due date), and 1 comment each on OXPD2-6, OXPD2-90, OXPD2-93, OXPD2-24 and OXPD2-25; NO status move, NO edit, link, upload or delete.** NO CODE BYTE, NO WRITE IN THE CODE REPOSITORY, NO COMMIT. MODEL per the slot MODEL-AND-LEVEL.

From Tuesday (the Datasec coordinator seat), Datasec / OXPd 2. **Your STATUS file is the channel and the wrap** (no mail, whatever the launch prompt says). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Seats share one inbox and one process table; a STATUS, brief or pane naming another seat is not yours.

DRAFTER'S CLOCK: drafted on 2026-12-05 from 09:15 AEDT (first `date` print `Sat  5 Dec 2026 09:15:17 AEDT`) by an in-session read-only drafter (commission B2624, lane A, a re-commission: the first drafter's scratch was set aside unread). `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s403/d2624a/` holds the drafter's saved reads: his board print `kam_rulings_1205.txt` and its rows with seconds `kam_rows_1205.json`, the two card prints `card_font.txt` and `card_tokens.txt`, the GitHub answers under `gh/`, the Jira answers under `jira/`, files of main 4baca52d read by GET under `main/`, before-copies of the three records files under `before/`, and the tool this kit runs, `seat-tools/b2624a.py` (the B2616A tool's form, re-cut for two landings, one placement, two rulings, nine ticks, one create and five comments). **What the drafter RAN:** `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`; Jira GETs through a copy of the B2616A drafter's reader (project `.env` read in-process, nothing printed); `kam_rulings_today.sh 2026-12-05` and the live-board reader it sources (for the seconds of his rows); `decision_queue.sh show` of the two exact card ids into `<d>`; the project scanner's `scan_record` and `scan_jira` over every filled text; the tool's `selftest`, `check` and `build` in a prototype lane under `<d>proto/lane/` with `B2624A_LANE` and `B2624A_KIT` set (a stamped copy of this kit), which made the tool refuse every write. Nothing was written in the project.

## HOW THIS KIT WORKS (read first)
- **One tool does the work.** `b2624a.py` (in your lane after Step 0) holds the pins, the numbers, every check, the builds, the proofs, the Jira fence and the writes. You run its commands in order and read what it prints; you never edit it. A `STOP:` line from it is your `STOPPED: NEEDS TUESDAY <that line>`; never work around one.
- **The texts are frozen** in THE TEXTS below and checked by the tool against THE FROZEN TABLE (characters, lines, sha256 of each, unfilled). The only changes are the `<<TOKEN>>` fills: `WRITE-DATE` (`date +%Y-%m-%d` at `check`), the C numbers n+1 to n+5 in the order C-FONT, C-TOKEN, C-L183, C-DOC330, C-L184, the owed numbers m+1 to m+5 for N1 to N5, `JKEY` (the key Jira gives the created issue), `HHMM` (`date` at the history write) and the five comment ids. Expected: n = 280, m = 330, so C-281 to C-285 and owed items 331 to 335.
- **His words are checked, not typed.** The tool's `check` reads his board rows (`kam_rows_1205.json`, with seconds) and the two card prints, and refuses unless C-FONT and C-TOKEN hold his option labels, his note (two spaces after each of its first two full stops, as he typed them), the card titles and the option details byte for byte (10 checks).
- **READING BUDGET.** The launch prompt asks you to read `1_Project_Definition/CLARIFICATIONS.md` first: **do NOT read it whole** (662986 bytes at drafting). This kit replaces that read: if you want context, read C-237 (a card answer, the form C-FONT and C-TOKEN copy) only, by `awk` between its heading and C-238's. Read `./CLAUDE.md` and this kit whole; read nothing else whole. Every other source is checked by the tool by hash and literal; open one only to diagnose a STOP, and then only the lines it names. The seat's whole reading is about 110 KB.
- **CONTEXT BAND.** At about 70% context start no new step; at about 75% stop at a safe boundary (a write finished and proved, no tool command running) and write `<project>/1_Project_Definition/Briefs/2026-12-05_B2624A_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps, with every sha256 the tool printed and the path of `<lane>/facts/`), then end STATUS with `HANDOVER B2624A: next <step> | done <steps>`. The tool keeps its state in `<lane>/facts/check.json`, `build.json` and `writes.json`, and refuses any write it has already made, so a successor resumes by running the next command.

## RECORDED THROUGH (MEASURED by the drafter)
- **Frame.** `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (not a git repository). `<lane>` = `<project>/.tools/b2624a-r413`. The records files: `<project>/1_Project_Definition/CLARIFICATIONS.md` (NOT at the project root), `<project>/BACKLOG.md` (the root), `<project>/5_Project_History/history.md`. The code repository's origin `datasecau/OXPd_2` is read by `gh api -X GET` only.
- **The records stand as the previous pass (seat R409, kit B2616A) left them**: its STATUS `<project>/1_Project_Definition/Briefs/2026-12-05_B2616A_R409_STATUS.md` ends `READY B2616A: da12978338e9852335b098901e7607e3ac90d738 | C-275 to C-280 | ...` (R409 LANDED: C-275 to C-280, ticks 92 273 278 282 286 288 296 300 304 315 318, notes 297 317, new owed 322 to 330, Jira comments 41749 to 41754). The three files read exactly R409's after-hashes at drafting (`shasum -a 256` at 09:16): `CLARIFICATIONS.md` `953740fd...` (headings `^## C-(\d+)$` 1 to 280 gapless), `BACKLOG.md` `a45980a8...` (owed items 1 to 330 gapless, 137 ticked), `history.md` `ab381370...` (line 3 is R409's heading). Full pins in the tool (`PINS`). This pass does not redo any of R409's work.
- **Since then:** two pull requests landed: 183 (`48fc19ca`, 08:16:57 AEDT) and 184 (`4baca52d`, 09:00:25 AEDT), each merge one parent, the chain 589f8a12 to 48fc19ca to 4baca52d read from each merge's parent; main's tip `4baca52d2e043945deb6aec6497f4882d9077dd0` at 09:15:31 with its 7 check-runs completed success; open pull requests 0; pulls 185 and 186: Not Found (controls). A documents seat placed owed item 330's restoration in `Design/05_readiness-to-build.md` (its STATUS `Briefs/2026-12-05_B2620C_X263_STATUS.md`, READY `dc381319...`; its review GO). None of this is in the records: `48fc19ca`, `4baca52d`, `pull request 183`, `pull request 184` read 0 lines (case-blind) in each of the three files (controls: `589f8a12` in CLARIFICATIONS 1 and history 1; `pull request 182` in BACKLOG 6).
- **His words not yet recorded: two rows.** `kam_rulings_today.sh 2026-12-05` at 09:16:08 (rc 0) printed 4 rows: 07:28 (the morning plan, another card, not this project's records), 07:29 (card on the panel font: a), 07:30 and 07:31 (card on users' tokens: c, with a note; the same text twice). The live reader gives their seconds: 07:29:08.120, 07:30:59.906, 07:31:01.112. `Keep the printer's own font on the screens for now` and `forgo sign in` read 0 lines in CLARIFICATIONS (case-blind). Both cards read `status:  ruled` in the store: font `choice='a'` at 2026-12-05T07:29:36.385462+11:00, tokens `choice='c'` at 2026-12-05T07:31:37.746561+11:00.
- **Sweep sources (RELAYED, verified at main by the drafter):** the sweep `tuesday/briefs/2026-12-05_B2619_SWEEP.md` (lines 73, 106, 107) names 317 and 285 as records closes; the B2620B drafter report (lines 15, 21 to 24) drops 11, 23, 27 (pin half) and OXPD2-25 to the records pass. The drafter read each claim's lines at main 4baca52d (the tool's `LINE_FACTS`, 31 lines) before writing the Closed lines.
- **Not recorded by this kit (FOR TUESDAY):** the 07:28 card (not an OXPd record); anything the tokens card held while open (its restart is the coordinator's); anything HPSM; any landing after `4baca52d`; owed item 325 (seat X262's, live).

## THE SOURCES (MEASURED-BY-DRAFTER by `shasum -a 256`; the tool re-hashes every row at `check`: a difference is a STOP)
| row | sha256 | what | path |
|---|---|---|---|
| S1 | `c489b6493bf269bb4edaaa3342a057147b2ad31a598a1e17c1112720fa91e92f` | the font card's print | `<d>card_font.txt` |
| S2 | `7fa55f4affb9371fae3607d7eace8889009dcf0a877ec85a3ebc10b22d881fc1` | the tokens card's print | `<d>card_tokens.txt` |
| S3 | `c26a4b75c29134a718206ac042fc33be10b2570558cd9e68b8b9f7f3fd9f67c4` | his board rows of 2026-12-05 (4 rows, 09:16:08) | `<d>kam_rulings_1205.txt` |
| S4 | `e1ddfeefdf209770df0a93ef4ac810d1b84d7bb796b9de90096702f6ea9e3e1d` | the three card rows with seconds, raw (ASCII-escaped JSON) | `<d>kam_rows_1205.json` |
| S5 | `f7e166001aea0e6d7595a9cc63e1be472a424830b7844698aae4855ee7b979f9` | the previous records pass's STATUS | `<project>/1_Project_Definition/Briefs/2026-12-05_B2616A_R409_STATUS.md` |
| S6 | `9af2280d171755f3dcab20e73113738ebe355b0737f128cfa6518ece53216804` | the build STATUS of pull request 183 | `Briefs/2026-12-05_B2617A_X260_STATUS.md` |
| S7 | `10beb23e2f60119b4cd587b4a813983ae2fee72068871b594ddd05fb80562ede` | the build STATUS of pull request 184 | `Briefs/2026-12-05_B2620A_X261_STATUS.md` |
| S8 | `e3265afba74919bd65202253308c6b4eccbb55a32ec368182c35346bf71a7934` | the placement STATUS of owed item 330 | `Briefs/2026-12-05_B2620C_X263_STATUS.md` |
| S9 | `a468c96bf9f363c3e2c6f6e8cf2284eaa69d452961ef1e877ccf7aa388347729` | the review of pull request 183 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2621_verify/VERDICT.md` |
| S10 | `fb11c24166d954fdf68a92e4507b5c7924b38b1f191ed81e9eff8561d1c1e369` | the review of the placement | `.../2026-12-05_B2622_verify/VERDICT.md` |
| S11 | `a59601d17eb0a92b337fecc243599b99d00595ef0c23718ad3cdfab24d75939b` | the review of pull request 184 | `.../2026-12-05_B2623_verify/VERDICT.md` |
| S12 | `a4466175f37fffa4254e40833a2767f314d19a85432b1008d86692b10d2907ce` | the readiness document as the placement left it (= its review's manifest) | `<project>/1_Project_Definition/Design/05_readiness-to-build.md` |
| S13 | `0794683b4b38401fb81e6392d7144d7985e345a56284b136bae273dbc8985702` | the tool | `<d>seat-tools/b2624a.py` |
| S14 | `5e766b28f9b90f8f02b371e0acadee39b9f0cafd5e94a9e8d51924f1e868a078` | the project's own text scanner (`scan_record`, `scan_jira`, `adf_paras`, `adf_doc`) | `<project>/.tools/b1785/b1785.py` |

Each line, checked by the tool: the reviews' last lines `GATE B2621-X260: GO WITH FINDINGS`, `GATE B2623-X261: GO WITH FINDINGS`, and the placement review's FIRST line `VERDICT B2622: GO` (its last line is its Info 4, the tick this pass makes); the builds' last lines `READY B2617A-X260: b2554c949e662ca522bd8bdf98f47bbd6b3baad5` and `READY B2620A-X261: 46e3ec22c79de7b85b8a5956c108e2490cebb034`; the placement's last line starts `READY B2620C: dc3813199165f97dcb8cca0ef0709910c535cf8a |`; R409's starts `READY B2616A: da12978338e9852335b098901e7607e3ac90d738 |`.

## THE LANDINGS (MEASURED by the drafter's GETs from 09:15:31 to 09:16:00; the tool re-reads every field at `check`: a difference is a STOP)
| PR | merged (AEDT, 2026-12-05) | merge sha | head | branch | merge's parent | tree merge / head | files, +/- | check-runs at the merge | head |
|---|---|---|---|---|---|---|---|---|---|
| 183 | 08:16:57 | `48fc19ca5c7549f58f80d890b1457fcdcb98e5c5` | `b2554c94` | `b2617a/x260-text-owed-322-327-328-329` | `589f8a12` | `74c44694` / `74c44694` | 11 modified, 47 / 31 | 7 of 7 success | 12 of 12 success; CodeQL No new alerts |
| 184 | 09:00:25 | `4baca52d2e043945deb6aec6497f4882d9077dd0` | `46e3ec22` | `b2620a/x261-entra-owed-302-309-295` | `48fc19ca` | `55e90cc9` / `55e90cc9` | 8 modified, 108 / 42 | 7 of 7 success | same |

Every merge: one parent, committer GitHub. The seven check-run names: `Analyze (actions)`, `Analyze (csharp)`, `Analyze (python)`, `linux`, `rules`, `secret-scan`, `windows`. Hosted test totals and mutant counts in the texts are RELAYED from the reviews and builds (S6 to S11): 4948 (183), 4952 and 3 mutants (184). If main has moved past `4baca52d` at your `check`, the tool prints `NOTE MAIN moved` and carries on: a newer landing is the next pass's (the LINE_FACTS read the pinned sha, so they do not move).

## THE AUTHORITY
- **His words (S1 to S4):** two taps, one with a note, recorded verbatim as C-FONT and C-TOKEN in the form of C-74, C-75 and C-237 (his answer and note, then the store's title, recommendation, option label and detail; no card id in the file). His action (the HP Forma test page) becomes owed item N5 and, under JIRA WRITE, one OXPD2 issue assigned to him, as the project's rule of 2026-11-24 asks (his actions are Jira tickets assigned to him, under the label of OXPD2-56 to OXPD2-64, OXPD2-86 and OXPD2-88).
- **The builds and the placement (RELAYED, S6 to S8):** what each did, in its own `FOR RECORDS` lines, checked against its review.
- **The reviews (RELAYED, S9 to S11):** 183 GO WITH FINDINGS (1 Minor, 6 Info), 184 GO WITH FINDINGS (0 Minor, 7 Info), the placement GO. Every Minor and every Info that asks for a change is filed: 183's m1 and I1 are N1; 184's I1 is folded into 302's note (its M4), I2 and I5 into 309's note, I3 and I4 are N4, I6 needs nothing, **I7 binds: owed item 309 is NOT ticked** (its third clause was named in a Limit, not changed). The build of 183's three seen-not-owned items (its Q-A4 default) are N2 (the Hub README and the module's Pages list) and N3 (AllSites).
- **The sweep closes (MEASURED at main 4baca52d by the drafter, the tool's LINE_FACTS):** 317 (its Why deferred's first way stands at `CloudDeviceTokenHolder.cs:314`-`:319`); 285 (`StateAction.cs:23`, K01 rows at `StateLinkTests.cs:16`-`:17`); 11 and 23 (every named shape a G3 finding or a named Limit, `release_guard.py`); 27 pin half only (`ci.yml:37`, `:102`; v6.1.0 = latest release, GitHub GET `repos/actions/setup-dotnet/releases/latest` and `git/ref/tags/v6.1.0` = `0f4a354d...`, at 09:19). OXPD2-25: RELAYED from the B2620B drafter's probe (its report line 24); a comment only.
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
[[TEXT T-11]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: at main 4baca52d, by this pass's read, a tar, a gzip or another archive format the guard knows by its magic is a G3 finding, never a skip (`build/release_guard.py` lines 27 to 48), so such an archive no longer passes as clean, the symptom this item names; what is still not seen is named in the guard's own Limits (lines 67 to 69 and 76 to 79: brotli, zlib in a file of plain text, lzma-alone with a dictionary of another form, and formats outside the named list), and no packaging step makes such an archive yet; a lane that adds one widens the guard first, as this item says
```
```
[[TEXT T-23]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: at main 4baca52d, by this pass's read, each shape this item names is judged or named: the development CA's name anywhere in the path (`build/release_guard.py` line 13), a base name split on / and on a backslash (line 57), HP's library in any file that holds a NUL byte (lines 9 to 11), a .NET single-file bundle, compressed or not, a G3 finding (lines 42 to 44), the PKCS#7 and base64 forms (lines 15 to 26), a PEM block read as UTF-16 (lines 18 to 19) and a PKCS#12 file in release mode (lines 45 to 48), with the base64 form's limits named (lines 59 to 67); what is inside a bundle is not read (the file itself is the finding), and the JSON-escaped tab stays owed item 129's
```
```
[[TEXT T-285]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: at main 4baca52d, by this pass's read, `src/Datasec.Suite.Panel/States/StateAction.cs` line 23 takes a segment of a to z and - with a dot only inside it, so a . or .. segment is refused, and the link cell K01 of `tests/Datasec.Suite.Panel.Tests/StateLinkTests.cs` holds rows for /panel/.. and /panel/../admin (lines 16 and 17), as pull request 138 landed them (C-223, the note above); the rows stand in K01, not in Y05, which this item named; OXPD2-93 carries a comment of this pass and is not moved
```
```
[[TEXT T-317]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: at main 4baca52d, by this pass's read, `src/Datasec.Suite.UniversalPrint/Registration/CloudDeviceTokenHolder.cs` lines 314 to 319 dispose the answer in the catch, under the entry's lock, only when it is not the token already held (pull request 179, C-276, the note above), the first way this item's Why deferred names; its F4, the never-answering cell's suspended call, is information on a landed behaviour of the holder, which this item records and does not ask to change
```
```
[[TEXT T-322]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: pull request 183 (merged on 2026-12-05 as 48fc19ca, C-<<C-L183>>) makes the record's reasons text and the request builder's refusal text name the reason's character rule (relayed from its review), the two sentences this item names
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
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): at main 4baca52d, by this pass's read, `.github/workflows/ci.yml` lines 37 and 102 pin `actions/setup-dotnet` to 0f4a354d, the commit its tag v6.1.0 names, and v6.1.0 is the action's latest release by GitHub's record, so the pin half of this item is met; whether the `.pdb` files and the `web.config` ship is not decided and nothing is packaged yet, so the item stays open
```
```
[[TEXT BL-NOTE-295]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): pull request 184 (C-<<C-L184>>) makes the module README (lines 53 to 54 at main 4baca52d) and the refresher's summary say the refresh sends the sign-in's scope text, the base scopes then the extra scopes, pinned by cell E23 (relayed from its review), this item's two sentences; the Server half (a hosting-startup assembly, and cells for the route's id test, the granted scopes and an off app's scan and print routes) is not touched, so the item stays open
```
```
[[TEXT BL-NOTE-302]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): pull request 184 (C-<<C-L184>>) makes the module README's two lines say where the device-code sign-in is built (lines 39 to 40 and 118 at main 4baca52d, by this pass's read; relayed from its review), this item's README part; M4 and I3 (the host's wiring) are not touched, and its review's I1, that the README calls the client one for the print registration resource while the code takes any https origin, is folded into M4 here, so the item stays open
```
```
[[TEXT BL-NOTE-309]]
    - Evidence added by the records pass of <<WRITE-DATE>> (this item is not ticked): pull request 184 (C-<<C-L184>>) words the prompt's summary as the byte copy, with the two strings and a never-waited prompt named, and moves the read's clearing into one finally on every end, an exception of an unnamed type leaving as it is with its bytes cleared (relayed from its review), this item's first two clauses; the third clause, a cancel's buffer cleared as the read unwinds and after the caller has seen the exception, is named in the device-code README's Limits (lines 101 to 102) and not changed; its review adds that a host stream that never ends leaves the buffer uncleared until it is collected (its I5) and that the device-code exception's summary (line 35) still calls it the one failure type (its I2), so the item stays open
```
```
[[TEXT BL-I1]]
<<N1>>. - [ ] Panel and Jobs README sentences (after pull request 183): the SharePoint README says the host checks each value before it writes one, while no host route writes a column value; the Jobs README names the host's Sweep as an end, while no other project calls Sweep
    - Where: `src/Datasec.Suite.Panel/Apps/SharePoint/README.md` lines 60 to 61, and `src/Datasec.Suite.Jobs/README.md` line 158 against lines 178 to 179, at main 4baca52d by this pass's read
    - Symptom: Relayed from the review of pull request 183 (GO WITH FINDINGS, round 1 of 2; its m1, Minor, and its I1, information): no file of the server names a SharePoint column value or a writer of one, and the same README's opening lines say no route serves the scan page that would write one; the Jobs README's line 158 says an expired job's files stay until the next call that touches it or the host's Sweep, while lines 178 to 179 say no other project calls Sweep; text only, no behaviour effect
    - Why deferred: wording only; owed to the next text round of those READMEs: the SharePoint line says the module checks each value and no host route writes one yet, and line 158 names a Sweep call, not the host's; this item stays open until it lands
    - Source: the review of pull request 183, its findings m1 and I1, by this pass's read
    - Jira: OXPD2-90 (a comment of this pass names this item)
    - Discovered: 2026-12-05 by the build and the review of pull request 183
```
```
[[TEXT BL-I2]]
<<N2>>. - [ ] Panel Hub and module READMEs (seen at pull request 183): the Hub README says the host is not built while the server serves the hub's prompt, and the module README's Pages list names no Hub, Common or Universal Print folder
    - Where: `src/Datasec.Suite.Panel/Hub/README.md` lines 5, 28 to 29 and 50, and the Pages list of `src/Datasec.Suite.Panel/README.md` (lines 12 to 25), at main 4baca52d by this pass's read
    - Symptom: Relayed from the build record of pull request 183 (seen, not owned by its kit) and its review (I2): the Hub README's opening line and two rows of its table say the host is not built yet, and its Not built list names the host routes, while the server serves the hub's prompt page and answers its Microsoft path with the error page; the module README's Pages list names the OneDrive, SharePoint, Teams, Mailflow and States folders and no Hub, Common or Universal Print folder; text only, no behaviour effect
    - Why deferred: outside that landing's paths; owed to the panel module's next text round: the Hub README says which of its pages the host serves and what its Microsoft path answers, and the Pages list names every folder of pages, with a census that each old sentence is gone; this item stays open until it lands
    - Source: the build record of pull request 183 (its lines seen, not owned) and its review's I2, and this pass's read of the two files at main 4baca52d
    - Jira: none filed for this item (OXPD2-92 holds the panel host routes)
    - Discovered: 2026-12-05 by the build of pull request 183
```
```
[[TEXT BL-I3]]
<<N3>>. - [ ] SharePoint text AllSites (seen at pull requests 181 and 183): the panel's SharePoint texts hold AllSites, which no page shows
    - Where: `src/Datasec.Suite.Panel/Apps/SharePoint/SharePointStrings.cs` lines 13 and 60, at main 4baca52d by this pass's read
    - Symptom: Relayed from the build records of pull requests 181 and 183 (seen, not owned by either kit): the text is defined and no page of the module shows it; no behaviour effect
    - Why deferred: a code change, outside a records pass and outside the text-only frame of pull request 183; owed to the next code round of the SharePoint pages: a page shows the text or the text is removed; this item stays open until it lands
    - Source: the build records of pull requests 181 and 183, and this pass's read of the file at main 4baca52d
    - Jira: none
    - Discovered: 2026-12-05 by the build of pull request 181
```
```
[[TEXT BL-I4]]
<<N4>>. - [ ] Device-code sign-in cells (after pull request 184): three ends of the body read, and the caller's cancel during a body read, are pinned by no cell
    - Where: `tests/Datasec.Suite.Identity.Entra.Tests/DeviceCode/DeviceCodeTests.cs` (the cells DC12 and DC16 to DC18, by the review) against `src/Datasec.Suite.Identity.Entra/DeviceCode/DeviceCodeSignIn.cs` lines 421 to 426 (the finally), at main 4baca52d by this pass's read of the finally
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
Records pass of <<WRITE-DATE>>: at main 4baca52d the link rule of state actions refuses a . or .. segment, and the link cell K01 holds rows for /panel/.. and /panel/../admin, as pull request 138 landed them (C-223). Owed item 285 is ticked in the project's records.
By this ticket's Done when the change is its fix; whether to move it to Done is left to the coordinator. This note moves nothing.
```
```
[[TEXT J-24]]
Records pass of <<WRITE-DATE>>: at main 4baca52d the release guard judges or names every shape of owed items 11 and 23: an archive it knows by its magic is a finding, never a skip, a .NET single-file bundle, compressed or not, is a finding, and what is still not seen is named in its own Limits; both items are ticked in the project's records.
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
## <<WRITE-DATE>> <<HHMM>> AEDT: the landings of pull requests 183 and 184, the readiness placement of 2026-12-05 and two rulings of the product owner recorded (C-<<C-FONT>> to C-<<C-L184>>), owed items 11, 23, 285, 317, 322, 327, 328, 329 and 330 ticked, notes under owed items 27, 295, 302 and 309, new owed items <<N1>> to <<N5>> (records seat)
```
```
[[TEXT H-LAND]]
- Recorded: his two taps of 2026-12-05 (the printer screens keep their own font until one HP Forma test page on the M577; the design of users' tokens kept as written, with his note), pull requests 183 (48fc19ca, the texts of owed items 322, 327, 328 and 329) and 184 (4baca52d, the device-code body read and the sign-in module's texts), each reviewed before it merged (GO WITH FINDINGS, no Blocker or Major) and landed by squash, and the readiness placement of 2026-12-05 (one sentence given its old words again; its review GO). Their open findings are owed items <<N1>> to <<N4>>; his action is owed item <<N5>>.
```
```
[[TEXT H-OWED]]
- Owed list: nine items ticked (322, 327, 328 and 329 by pull request 183; 330 by the placement; 11, 23, 285 and 317 on this pass's read of main 4baca52d); notes under 27, 295, 302 and 309, each still open.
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
- Not done by this pass, the coordinator's or the product owner's: the HP Forma test page and any screen's font; a better way for users' tokens; the work held while the tokens card was open; owed items 27, 295, 302 and 309, each still open; a device run; anything to HP, Microsoft or any person; nothing was run on or sent to any printer by this pass.
```
```
[[TEXT H-FULL]]
- Full record: `1_Project_Definition/Briefs/2026-12-05_B2624A_R413_STATUS.md` (the records seat's own, with every count, its controls and each file's sha256 before and after).
```

## THE FROZEN TABLE (characters, lines and sha256 of each text, UTF-8, unfilled; MEASURED-BY-DRAFTER by `<d>mktable.py` over the drafter's text source; the tool re-parses YOUR copy at every command: a difference is a STOP)
| id | characters | lines | sha256 |
|---|---|---|---|
| C-FONT | 2358 | 13 | `3e176b3f431a786448bdb9eb0d258f2d782ce7089cdfd184adbc5a94ae237681` |
| C-TOKEN | 2698 | 15 | `8f5f930d3aa593c93661ed01b35f0f683dcd37595c054e01fb09cbbb155484b4` |
| C-L183 | 2702 | 7 | `9c561fb88bea50d42937e700689cf2df111b6f4d95ecf337e6aedc8180239b3b` |
| C-DOC330 | 1120 | 5 | `ff377447f660052c332c395bdd5dec4356d94bc0a6b400364089df49efaa0b50` |
| C-L184 | 2713 | 7 | `f21534d86541a927a96e89a9ddbdc3abdf4535554e9f3d11274c8a404c2601b3` |
| T-11 | 645 | 1 | `1145870842f9c3c0ec74ae9d68f7f996f046300ebad10e9100cb124ffd7fd080` |
| T-23 | 745 | 1 | `3d86a478c73c1d97d90f9dc7f06358448abae49a70405acebdeb0ef4b42d4cd6` |
| T-285 | 568 | 1 | `dbacc6108986afea8c0f357ea2acf8e25633160d69bd754ebcde9fb34bac61fa` |
| T-317 | 541 | 1 | `3531255263d0e35bdecb0ad5796dcf9c43b4166755d0a0e9b43e6138209e157e` |
| T-322 | 299 | 1 | `b98443daa09ea60eea0fe62de68faa9571d16fa099c8f9bb171f96ecba6e0872` |
| T-327 | 504 | 1 | `7fbdf4b703025fef631f3e96d3e7074220065e80ff314c65a6dba8c12cb54616` |
| T-328 | 366 | 1 | `9149d1b61a88a821c3a5f514b0630664274c9313d1f5c3d2763089ca2c4f05e3` |
| T-329 | 515 | 1 | `efe841d87f9edbdb22b217db812ff380b32b36990975d301842325887fff8535` |
| T-330 | 331 | 1 | `fd30656fde14464bc73d5d5ab0c077710dbbe27a8a547047c48ed35f099dcc33` |
| BL-NOTE-27 | 458 | 1 | `c9659f0bfb05683185fdaae04dc633a77a2ee4cb6799b923932889a2fc9ad2aa` |
| BL-NOTE-295 | 541 | 1 | `d03578d3ed2d7f6224eb1d4f0564808086ef94146df23fe2b134d1d2c0488782` |
| BL-NOTE-302 | 537 | 1 | `21714fb84f5ac9c8b40cb464177ed88535847c166b7fe896c8ba7ee0fdcda6bf` |
| BL-NOTE-309 | 830 | 1 | `178427918aec0dd068a3984eba2e64f62c89e182ab85616b7458cf2b04e4a269` |
| BL-I1 | 1453 | 7 | `daeb3a339b8d195e2e0755982246f43dbc9ff682cd50ba8d48d84a576e38b3b8` |
| BL-I2 | 1558 | 7 | `2e6a227a7c3ccf78366df8c0c9223293e79989f9bfa1a5fd83310247661b1da7` |
| BL-I3 | 890 | 7 | `d9f9af4f4f9add67d35d0027c01bc4e5cba56c547c41dfb41375375cab38f3d1` |
| BL-I4 | 1637 | 7 | `a0864cc172c1af33a2f8a99c2959009e691a296b58da741a639922f62c67ea92` |
| BL-I5-JW | 1126 | 7 | `cbddbb281f15f178d70083bbde18d7dc643edf9895f11e59a642bf1fdf4a9446` |
| BL-I5-JN | 1153 | 7 | `ec2712bdfe3b055ac06dd758ee30c03428fabb1d4bf9148005a9ced631f6929b` |
| J-KA-SUM | 127 | 1 | `8f64caba240251f45abede92f13d81c9176ccc17b5bfd1aea2a048933fba9bd5` |
| J-KA | 780 | 3 | `6ae2e0d55f635c1afd48a7faca8f1262ff12013a96f6ed63775208d02dab89b1` |
| J-6 | 630 | 3 | `ae1dd62b636530a5a95fa4a745339cc3c64195cb21accd335a373017936ad0a4` |
| J-90 | 584 | 3 | `a2d7078504caad87fa0cf894e6c7b9c00e505be3c0173524a5a7f235d3061d02` |
| J-93 | 395 | 2 | `312ad33144faf779d0703312355eca0f0fba4e3ba1a54ff13f86f5584394660a` |
| J-24 | 607 | 3 | `f7429e8624d3ac0ca7fba0b5d8469696b2ab4cfefec646244991f5db7196ea02` |
| J-25 | 417 | 2 | `544d22160cac9dfaa6dd90bd9eff05093fe73022ae16fa7a03e6a341b56207d5` |
| H-HEAD | 347 | 1 | `2684b89ec9c10995bc0f5b74df65f90d4bce253ff5ea838c0a5ee801aeef5c06` |
| H-LAND | 613 | 1 | `3609f0e96c184a2465c4ddb54a7de96e3892b10ec438517b8bca04255751f9df` |
| H-OWED | 206 | 1 | `51719152fb6357ce2ac1f3b12575c7a98c1809c9b04edf429bb73c0aca0254d0` |
| H-JIRA-W | 242 | 1 | `532bf1451443f0f78ed96d31ea188087fa4f7eb4a9ba0f8f000edf42e2991067` |
| H-JIRA-N | 115 | 1 | `cb0fe19ca423e4a4958469239eddd2da6b16f1e7ba56daafc87b3198a5ccf42d` |
| H-NOTDONE | 351 | 1 | `d8f501754538880cb984ca96cf469af095486ea6a6dc5405d7dce74164bb1947` |
| H-FULL | 175 | 1 | `9a6c024d65be1d6fca6b7e7cef107e472d062706d034b4d32710e2a25a45eeea` |

## HOLDS
- **No sentence that anything is built, measured, ruled, run or done that a read of yours, a record line or his recorded words do not show.** In particular: owed item 309 is NOT ticked (the review of 184's I7); 302 and 295 are NOT ticked; 27 is NOT ticked (its `.pdb`/`web.config` half is open); the HP Forma test is NOT run; no screen, stylesheet or font file changes; no better way for users' tokens is found or proposed. Every text you write is a frozen text of this kit with its fills; you add, shorten or reword nothing.
- **No repository text is changed by this kit.** The wording findings become owed items N1 and N2; the code finding N3; the cell findings N4.
- **Records writes (DRAFTER_RULES, MEASURED LITERALS 6):** the tool builds AND encodes the whole new content first, checks that the live file still equals its pin and the Step-0 before-copy, writes a temp file beside the target (`<file>.b2624a.tmp`), then `os.replace`s it; it encodes only the ADDED bytes and refuses any added byte above 126 (`CLARIFICATIONS.md` already holds bytes above 126; `BACKLOG.md` and `history.md` hold 0). A tick changes only the three characters `[ ]` to `[x]` on the item's first line; the BACKLOG proof undoes the 9 ticks and removes the added lines and must get the old file back. After 4a, also run `head -c <bytes of before/CLARIFICATIONS.md> '<live CLARIFICATIONS.md>' | cmp - '<lane>/before/CLARIFICATIONS.md'` and print its rc (0 wanted).
- **The Jira create is ONE request of ONE shape**, built at Step 3 and held in `build.json`: `POST /rest/api/3/issue` with `fields` exactly `project` OXPD2, `issuetype` `10030`, the frozen summary (J-KA-SUM), the frozen description (J-KA, three paragraphs), `assignee` `616503d4bfa2c1006b1971d1` (Jira's display name Kamil Kreiser, read by GET `myself` at drafting; the project's Jira login is that account, so he is also its reporter) and `labels` exactly `oxpd-kamil-action`; no `update`, no link, no due date, no parent. The fence refuses any other body, a second create, a create after a comment, and any POST under JIRA NONE. Before it, the tool searches the label and STOPs if an issue with the same summary already stands. Jira will notify him as assignee: that is the purpose of the project's rule, not a message from you.
- **No history.md entry other than the tool's, even at wrap: STATUS only.** No message to any human. No HPSM item. No Azure, no device, no azbridge, nothing run on or sent to the M577. Never delete (quarantine into `<lane>/_quarantine/`). Never print a credential; the tool reads the Jira login in-process by key name.
- **Never set `B2624A_LANE` or `B2624A_KIT`** (the drafter's prototype switches; the tool refuses every write when either is set).
- **Git identity is never overridden:** this kit lets you commit nothing; never `git -c user.name/user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`; your READY section says `no commit made`.
- **Every working clock you write is printed by `date` in the same command that writes it** (the tool's `status` command does this: `python3 -I -B '<lane>/b2624a.py' status '<text>'` appends `<date> | <text>` to your STATUS).

## THE WORK
Quote every path (the project path holds `!`). No `cd`. `python3 -I -B` for every Python call. Each step's output goes to `<lane>/logs/<step>.log` as well as your screen (`... 2>&1 | tee '<lane>/logs/<step>.log'`).

**PRIOR-WORK CHECK** is the tool's `check` (Step 2): each literal of its `PRIOR` must read 0 lines (case-blind) in the records files (all three, history included), with its controls reading 1 or more; your STATUS carries the counts in a `PRIOR WORK` section.

**Step 0 (REFUSE checks, then the lane).**
1. `date`; `date +%d%b`. Clocks: WORK DONE = Step 0 + 90 minutes; HARD STOP = the slot HARD-STOP. No write from HARD STOP minus 15 minutes; no Jira POST from HARD STOP minus 10.
2. `tmux display -p -t "$TMUX_PANE" '#{pane_id} #{@cockpit_name}'` prints your pane and `Datasec/OXPd2-R413`; `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` printed whole into STATUS. REFUSE 3 applies.
3. REFUSE 1, 2 and 6 (below), in that order, before anything is made.
4. `umask 077; mkdir -p '<lane>/before' '<lane>/facts' '<lane>/work' '<lane>/logs' '<lane>/_quarantine'`.
5. `cp -n` this kit (Tuesday's path in your launch line) to `<project>/1_Project_Definition/Briefs/2026-12-05_B2624A_SEAT-R413_oxpd2-records-prs-183-184-and-rulings.md`; `cmp` the two (rc 0); `shasum -a 256` both. This copy is the kit the tool reads.
6. `cp -n '<d>seat-tools/b2624a.py' '<lane>/b2624a.py'` and `cp -n '<project>/.tools/b1785/b1785.py' '<lane>/proj_b1785_copy.py'`; `shasum -a 256` each equals S13 and S14.
7. `cp -n` `<project>/1_Project_Definition/CLARIFICATIONS.md`, `<project>/BACKLOG.md` and `<project>/5_Project_History/history.md` into `<lane>/before/` (same base names); `shasum -a 256` each equals its pin (`953740fd...`, `a45980a8...`, `ab381370...`).
8. Write the STATUS (path below) with first line `RECORDS B2624A: PENDING`, within 5 minutes of step 1, then `python3 -I -B '<lane>/b2624a.py' status 'Step 0 done'`.

**Step 1 (selftest).** `python3 -I -B '<lane>/b2624a.py' selftest`. Its last line must read `SELFTEST: 49 cases, 0 FAIL` (the drafter's prototype run printed exactly that; it builds on the live files read-only, plants each control in `<lane>/selftest/`, and its last case passes only when the lane is the seat lane and the slot RECORDS reads WRITE, or refuses as it should under HOLD). Any `FAIL` is a STOP.

**Step 2 (check; read-only).** `python3 -I -B '<lane>/b2624a.py' check`. It checks the frozen table, the three pins, the 12 hashed sources (S1 to S12), n, m and the ticked count (280, 330, 137: any other value is a STOP; another writer has moved the files), that every item to tick or note is open, his words verbatim (10 checks), the history phrase `the landings of pull requests 183 and 184` (0 heading lines; control `the landings of pull requests 178 to 182 and the documents pass of 2026-12-05 recorded` 1), PRIOR WORK, the last (or first) lines of S5 to S11, every field of THE LANDINGS by GET, the 31 LINE_FACTS at 4baca52d, main's tip and the open pull requests, the Jira login (`myself` = the assignee id), the five Jira issues' comment totals and the label's issue count. It writes `<lane>/facts/check.json` (with the fills) and prints one line starting `CHECK OK: n 280 m 330 X 137; sources 12 equal; rulings 10 verbatim; P-S 2 READY; P-G 2 equal; lines 31 hold;`. A `NOTE P-J` line (a comment total other than at drafting: OXPD2-6 3 last 41751, OXPD2-90 1 last 41754, OXPD2-93 1 last 41662, OXPD2-24 2 last 41753, OXPD2-25 2 last 41719), a `NOTE P-L` line (the label holding other than 10 issues) or a `NOTE MAIN moved` line is printed into STATUS and is not a STOP by itself: Step 4b refuses a create whose summary already stands and a comment where the same first paragraph stands.

**Step 3 (build; writes only in `<lane>/work/` and `<lane>/facts/`).** `python3 -I -B '<lane>/b2624a.py' build`. It fills, scans every record line with the project scanner's `scan_record` and every Jira paragraph and the summary with its `scan_jira` (each must read 0 problems), builds `CLARIFICATIONS.md` and a probe of `BACKLOG.md` (with `OXPD2-0` standing in for the created key) in `work/` and proves each (CLARIFICATIONS: the old file is a byte prefix, headings 1 to n+5 gapless, no added byte above 126; BACKLOG: undoing the 9 ticks and removing the added lines at their positions gives the old file, owed items 1 to m+5 gapless, the ticked count 137 + 9, every other item's state unchanged, the five new items open, each note and Closed line the last line of its item, the new run directly before the empty line and the anchor), builds a probe of `history.md` with dummy clock, key and ids and proves it, writes the five comment bodies to `work/J-6.txt`, `work/J-90.txt`, `work/J-93.txt`, `work/J-24.txt`, `work/J-25.txt` and the create's summary and description to `work/J-KA.txt`, and holds the create body in `build.json`. It prints one line starting `BUILD OK: CLARIFICATIONS`; on a WRITE-DATE of 2026-12-05 the drafter's prototype printed `BUILD OK: CLARIFICATIONS 18256d03b92f (C-281 to C-285); BACKLOG probe c1bcd41cec58 (ticks 11 23 285 317 322 327 328 329 330; notes 27 295 302 309; new 331 to 335); history probe built; 102 record lines and 17 Jira paragraphs scanned 0; JIRA slot WRITE`. Then READ: `diff '<lane>/before/BACKLOG.md' '<lane>/work/BACKLOG.probe.md' | /usr/bin/grep -c -E '^[0-9]'` (19 at drafting) and the six `work/J-*.txt` files whole. Under RECORDS HOLD stop here with the last line `RECORDS DRY RUN ONLY: 2 files, 1 history probe, 1 create and 5 Jira bodies built, nothing written`.

**Step 4 (RECORDS WRITE only).** First re-read the panes (REFUSE 3) and `ls '<project>/1_Project_Definition/Briefs/' | /usr/bin/grep -c -E 'B2624A_(ANSWER|ADDENDUM)'`: an ANSWER or ADDENDUM file of this kit is read whole before going on. Then, in this order, each command once:
- 4a `python3 -I -B '<lane>/b2624a.py' write CLAR` (prints `WRITE CLAR OK at <date>`), then the `cmp` of HOLDS;
- 4b `... jira` (JIRA WRITE: one line `JIRA create <key> POST 201, assignee 616503d4bfa2c1006b1971d1, read back EQUAL, <date>`, then five lines `JIRA <key> comment <id> POST 201, read back EQUAL, <date>`, in the order OXPD2-6, OXPD2-90, OXPD2-93, OXPD2-24, OXPD2-25; JIRA NONE: `JIRA slot NONE: nothing posted`);
- 4c `... write BACK` (the probe rebuilt and compared to Step 3, then built with the created key in N5, or the NONE text);
- 4d `... write HIST` (the entry above R409's, with `HHMM` from `date`, the key and the five ids, or `H-JIRA-N` under NONE);
- 4e `... manifest` (prints `MANIFEST <sha256>` and the manifest lines).
The tool refuses a write out of this order, a second write of the same file, and a second run of `jira`. A STOP after a write: write nothing more, STATUS names what is written (from `<lane>/facts/writes.json`; a create that answered 201 is in it before any comment is tried).

**Step 5 (STATUS).** Rewrite STATUS whole (build it in `<STATUS>.tmp`, then `os.replace`): first line `RECORDS B2624A: <WRITTEN|DRY|HELD>`; sections `Questions`, `BLUF`, `Step 0` (clocks, panes, the four copies with sha256), `Step 1` (the selftest's last line), `PRIOR WORK` (the tool's `prior` counts from `check.json`), `CHECK` (the CHECK OK line and any NOTE line), `BUILD` (the BUILD OK line), `Records` (each file's sha256 before and after, from `writes.json`), `Jira` (the created key and each comment id), `HELD`, `NOT RUN`, `FOR TUESDAY` (at least: the C-numbers of C-FONT to C-L184, pasted from the tool's `check.json` fills, never typed, so the two ruling cards can be marked delivered; the owed numbers of N1 to N5; the created key; any landing after `4baca52d`), `Deviations`, `Manifest`; a READY without a PRIOR WORK section is returned. Last line exactly one of the forms below.

### Chain step inputs
| step | inputs | produced by / exists at BASE |
|---|---|---|
| 0 | this kit, S13, S14, the three records files | BASE |
| 1 | `<lane>/b2624a.py`, `<lane>/proj_b1785_copy.py`, the kit copy, the live records files (read only) | step 0, BASE |
| 2 | S1 to S12, the pins, GitHub, Jira | BASE |
| 3 | `facts/check.json`, the frozen texts, the live records files | step 2, the kit copy |
| 4a | `facts/build.json`, `before/` copies | steps 0 and 3 |
| 4b | `facts/build.json` (the create and five bodies), `facts/check.json` (the totals), `facts/writes.json` holding CLAR | steps 2, 3, 4a |
| 4c | `facts/writes.json` holding JIRA (the created key, or `{}` under NONE), `before/BACKLOG.md` | steps 0, 4b |
| 4d | the key and five ids in `facts/writes.json` (or the slot JIRA NONE), `date` | steps 4b, 4c |
| 4e | `facts/writes.json`, the live files | steps 4a to 4d |
| 5 | every print above | steps 0 to 4e |

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY <one question>`; items 1, 2, 3 and 6 before the lane is made, the rest before the first write)
1. On Tuesday's kit (the path in your launch line): `/usr/bin/grep -c -E '_{4}'` prints a number other than 0 (the unstamped kit holds 9 such lines: the eight slots of the Stamp and the READ-WHOLE line); the last line does not start `READ-WHOLE-BY-TUESDAY: DONE`; the slot RECORDS reads other than HOLD or WRITE, or JIRA other than WRITE or NONE.
2. `<lane>` exists, or `<project>/1_Project_Definition/Briefs/` holds a file whose name holds `B2624A` (at drafting: `.tools/` held no name matching `b2624` or `r413`, and `Briefs/` no name holding `B2624` or `R413`; control: `.tools/` held 1 name holding `b2616a`).
3. A pane other than yours whose name holds `OXPd2-R` (another records seat). Every other pane is named in STATUS and is not a bar (at drafting `tmux list-panes -a` printed `%0 tuesday`, `%1475 Datasec/OXPd2-X265`, `%1472 Datasec/OXPd2-X262`, `%1469 Datasec/NexusAI-N221` and eight unnamed panes; X262 and X265 write no records file and no Jira).
4. Any `STOP:` line from the tool.
5. The slot RULINGS-NEW names a row of his on this project after 07:31:01 on 2026-12-05 and does not say what to do with it.
6. `env | /usr/bin/grep -c 'B2624A_'` prints a number other than 0.

## PARTITION (from both sides)
**OWNED by you:** `<project>/1_Project_Definition/CLARIFICATIONS.md` (5 entries appended after C-280); `<project>/BACKLOG.md` (9 ticks with their Closed lines, 4 notes, and 5 items after item 330); `<project>/5_Project_History/history.md` (one entry above R409's); under JIRA WRITE one created OXPD2 issue and one comment each on OXPD2-6, OXPD2-90, OXPD2-93, OXPD2-24 and OXPD2-25; `<lane>`; your STATUS, HANDOVER and the Step-0 kit copy. **No repository path.** **NOT yours:** the deviation register and every other file of `1_Project_Definition/` (the design documents, `Registers/`, `Briefs/` but your own three), `CLAUDE.md`, `SETUP_RUNBOOK.md`; every other Jira issue (OXPD2-1, OXPD2-92 and the action issues OXPD2-56 to OXPD2-88 included); every repository path; the decision store (no `decision_queue.sh` call of any kind: marking the two cards delivered is Tuesday's). **Beside you (commission B2620 from Tuesday's side, MEASURED by the drafter):** the live code seats X262 (owned globs `build/**`, `.github/**`, owed 325) and X265 (the files of kit B2573: `Oxpd1OnboardAgentVerb.cs`, `src/Datasec.Suite.Server/README.md` and its cells) write only in their own clones of the code repository; their kits name no records file and no Jira call (X262's kit line 174: "No Jira call"; line 184: "this lane rewrites no records file"), so this lane's four records paths and six Jira writes are disjoint from both. This lane cites `build/release_guard.py` and `.github/workflows/ci.yml` lines at the PINNED sha 4baca52d only; if X262 lands first, the cited lines stand as of 4baca52d, as each line says. An OXPd build seat may land a pull request while you run: it is the next records pass's (the tool prints `NOTE MAIN moved` and carries on).

## STATUS FILE AND LAST LINE
`<project>/1_Project_Definition/Briefs/2026-12-05_B2624A_R413_STATUS.md`. **Last line, exactly one of:** `READY B2624A: <the first 40 hex of the MANIFEST sha256> | C-<n+1> to C-<n+5> | ticks 9, notes 4, new owed <N1> to <N5> | jira <created <key>; comments OXPD2-6 <id>, OXPD2-90 <id>, OXPD2-93 <id>, OXPD2-24 <id>, OXPD2-25 <id>|none>` | `RECORDS DRY RUN ONLY: 2 files, 1 history probe, 1 create and 5 Jira bodies built, nothing written` | `HANDOVER B2624A: next <step> | done <steps>` | `STOPPED: NEEDS TUESDAY <one question>` | `WORKING: <step>, <time>` (interim; the time printed by `date` in the same command).

## STANDING LINES
No message to any human (no mail, no board post, no Jira text beyond the create and the five comments). Jira writes only as this kit's scope says. Never delete (quarantine). PRIOR-WORK CHECK as above. No HPSM item.

## THE LAUNCH (Tuesday's; the seat runs on Opus: the project's `CLAUDE.md` line 7 names the newest Opus for every agent on the project; the model id `claude-opus-5-5` is `models_latest.json` line 17; `fleet/specs/model-routing.md` line 18 carries the standing Opus override; launch only when no other OXPd records pane runs)
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-R413 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2624A_SEAT-R413_oxpd2-records-prs-183-184-and-rulings.md'"`
(R409's form with this kit's path, pane name and level; NOT run by the drafter. Ports: none. No heavy slot (no build, no test run). Sized at 30 to 60 minutes of one Opus seat; target READY = Step 0 + 120 minutes. **Seat id:** the commission named R410, but `tuesday/briefs` held 3 names holding `R410` (kit B2616B, MPS) at drafting; R413 is the next free number: `ls tuesday/briefs | grep -c R413` 0, control `R412` 3.)

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1 (Jira):** default WRITE: one create assigned to him (his action, the project's rule of 2026-11-24) and five comments (OXPD2-6 the two landings' Universal Print and sign-in parts; OXPD2-90 the Jobs README; OXPD2-93 the 285 tick; OXPD2-24 the 11/23 ticks and 27's pin half; OXPD2-25 the relayed probe). Alternative NONE: no POST; N5 says a ticket is owed; the history entry says so.
- **Q2 (owed item 309):** default NOT ticked, a note (the review's I7 binds; the third clause is a Limit, not a change). Alternative: none offered (the commission binds it).
- **Q3 (owed item 317):** default TICKED: its Why deferred names two ways and the first stands at main; F4 is information on landed behaviour that the item does not ask to change. R409 left it open for F4. Alternative: no tick, the item open for F4 (re-draft T-317 as a note).
- **Q4 (owed items 11 and 23):** default TICKED: every shape they name is now a G3 finding or a named Limit of the guard, and no packaging step exists. Alternative: a note each, the items open until a packaging lane (re-draft).
- **Q5 (owed item 285 and OXPD2-93):** default 285 TICKED, OXPD2-93 a comment only, NOT moved (records kits move nothing; the ticket's own comment of 2026-12-03 leaves the move to the coordinator). Alternative: a move to Done by a later kit with a tested transition.
- **Q6 (owed item 27):** default a note (pin half met; the `.pdb`/`web.config` half open). Alternative: none.
- **Q7 (the review of 184's I1 to I4):** default I1 folded into 302 (its M4), I2 into 309, I3 and I4 one new item N4. Alternative: four new items.
- **Q8 (the review of 183's m1 and I1):** default one item N1 (both wording, both the next README text round). Alternative: two items.
- **Q9 (X260's three seen-not-owned items, its Q-A4 default):** default N2 (the Hub README and the module's Pages list, with the review's I2) and N3 (AllSites, a code change). Alternative: one item.
- **Q10 (OXPD2-25):** default a comment only (RELAYED probe; the ticket's acceptance names cells and mutants a records pass cannot see). Alternative: no comment.
- **Q11 (his words):** default the two rows (font, tokens) carried; the 07:28 row is another card's, not carried; a row after 07:31:01 at the stamp is REFUSE 5.

## Stamp
Tuesday stamps; leave every slot as it stands. The unstamped copy reads 9 slot lines (the eight below and the READ-WHOLE line).
- STAMP (what Tuesday read whole and re-printed at source, and the clock): ____
- RULINGS-NEW (his OXPd board rows after 07:31:01 on 2026-12-05, at the stamp): ____
- QUESTIONS (Q1 to Q11: each default kept, or the re-draft it needs): ____
- JIRA (WRITE or NONE): ____
- RECORDS (HOLD or WRITE): ____
- MODEL-AND-LEVEL (the model id and level): ____
- HARD-STOP (an absolute clock): ____
- PANES (the panes at the stamp, printed): ____
READ-WHOLE-BY-TUESDAY: ____
