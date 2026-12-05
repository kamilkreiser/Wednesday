# BRIEF B2634A | SEAT-R415 (records and Jira), OXPd 2: the FOLLOW-ON of records pass B2629A (seat R414), which wrote C-281 to C-288 and was ended by Tuesday after its Step 4a. **This kit writes what R414 could not: in BACKLOG the 13 ticks (owed items 11, 23, 195, 221, 224, 285, 317, 322, 325, 327, 328, 329 and 330, each with a Closed line), the 10 notes (under owed items 27, 152, 225, 270, 274, 295, 297, 302, 309 and 311) and the 8 new items 331 to 338 EXACTLY as R414's build made them, plus ONE new item 339 (LIMIT-Q, found by the build of pull request 188 and corrected by its review); 1 history entry for the whole pass (R414's part and this one); Jira (only if the slot JIRA reads WRITE): ONE issue CREATED in OXPD2 for the product owner's HP Forma action (owed item 335), ASSIGNED TO HIM (label `oxpd-kamil-action`, no link, no due date), and 1 comment each on OXPD2-6, OXPD2-90, OXPD2-93, OXPD2-24 and OXPD2-25, the bodies R414 built; NO status move, NO edit, link, upload or delete. CLARIFICATIONS.md is NOT written (it stays at R414's write).** NO CODE BYTE, NO WRITE IN THE CODE REPOSITORY, NO COMMIT. MODEL per the slot MODEL-AND-LEVEL. **Never run kit B2629A again; its lane is an INPUT of this kit, read only.**

From Tuesday (the Datasec coordinator seat), Datasec / OXPd 2. **Your STATUS file is the channel and the wrap** (no mail, whatever the launch prompt says). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Seats share one inbox and one process table; a STATUS, brief or pane naming another seat is not yours.

DRAFTER'S CLOCK: drafted on 2026-12-05 from 11:43 AEDT (first `date` print `Sat  5 Dec 2026 11:43:14 AEDT`) by an in-session read-only drafter (commission B2634, with Tuesday's addendum on LIMIT-Q's wording). `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s408/d2634a/` holds this drafter's saved reads: `repo_rules_bc60ff07.py` and `edition_bc60ff07.py` (files of main bc60ff07 read by GET), `r6probe/forge.yml` (a copy of the probe workflow of pull request 188's build) and `r6probe/r6probe.py`, the tool this kit runs (`seat-tools/b2634a.py`, built from the B2629A tool with its two defects fixed), its generator under `gen/`, and the prototype lanes `proto/` (JIRA WRITE, dry transport) and `proto-none/` (JIRA NONE). **What the drafter RAN:** `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`; R6's two functions (`check_plain`, `check_spellings`) of `build/repo_rules.py` at bc60ff07, imported from `<d>`'s copy, over `<d>r6probe/forge.yml` and a control; one in-process read of the project `.env` that printed key NAMES and true/false only (never a value); the tool's `selftest`, `check`, `build`, `jira`, `write BACK`, `write HIST` and `manifest` in the two prototype lanes, with `B2634A_PROTO` set, against copies of the live records files (the tool then writes only under `<d>proto*/records/`, and its Jira POSTs go to a dry transport that sends nothing; its Jira GETs were real reads). Nothing was written in the project, Jira or GitHub.

## HOW THIS KIT WORKS (read first)
- **One tool does the work.** `b2634a.py` (in your lane after Step 0) holds the pins, the numbers, every check, the builds, the proofs, the Jira fence and the writes. You run its commands in order and read what it prints; you never edit it. A `STOP:` line from it is your `STOPPED: NEEDS TUESDAY <that line>`; never work around one.
- **What changed from the B2629A tool (the two defects that stopped R414):** (1) **the Jira fence names the secret keys it checks**, `JIRA_API_TOKEN` and `JIRA_EMAIL`, and refuses a body holding either value (any case), naming the KEY in its STOP; `JIRA_BASE_URL` and `JIRA_PROJECT_KEY` are NOT secret (THE JIRA FENCE below); a `.env` key the fence does not know is a STOP, so nothing is silently left unchecked. (2) **No pin-moved refusal mid-pass:** every command reads the records' expected state from `<lane>/facts/writes.json` (a file this tool wrote must read its recorded after-hash; any other file its pin), and every build starts from `<lane>/before/`, never from the live files; so `check` and `build` may be run again between writes and pass. A re-run of `build` compares with `facts/build.json` and replaces nothing.
- **The texts are frozen** in THE TEXTS below and checked by the tool against THE FROZEN TABLE (characters, lines and sha256 of each, unfilled). 41 of the 48 are COPIED from kit B2629A and the tool checks each one byte for byte against Tuesday's stamped B2629A kit (S1); 7 are NEW (the item for LIMIT-Q and six history lines). The fills are FIXED, from R414's own check (`facts/check.json` of its lane): `WRITE-DATE` 2026-12-05, C-FONT to C-L187 = 281 to 288, N1 to N8 = 331 to 338, and N9 = 339; then `JKEY` (the key Jira gives the created issue), the five comment ids, and at the history write `HDATE` and `HHMM` from `date`.
- **R414's work is re-derived, not copied:** the tool rebuilds the BACKLOG from the live (= pinned) file with the copied texts and proves that its run of eight items gives R414's probe `work/BACKLOG.probe.md` byte for byte, and that this kit's probe is R414's probe plus item 339 and nothing else; it rebuilds the create and the five comment bodies and proves them EQUAL to R414's `facts/build.json` and `work/J-*.txt`.
- **READING BUDGET.** The launch prompt asks you to read `1_Project_Definition/CLARIFICATIONS.md` first: **do NOT read it whole** (684355 bytes). This kit replaces that read; if you want context, read C-286 only (`awk` between its heading and C-287's: it names owed item 336, the limit item N9 sits beside). Read `./CLAUDE.md` and this kit whole; read nothing else whole. Every other source is checked by the tool by hash and literal; open one only to diagnose a STOP, and then only the lines it names.
- **CONTEXT BAND.** At about 70% context start no new step; at about 75% stop at a safe boundary (a write finished and proved, no tool command running) and write `<project>/1_Project_Definition/Briefs/2026-12-05_B2634A_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps, with every sha256 the tool printed and the path of `<lane>/facts/`), then end STATUS with `HANDOVER B2634A: next <step> | done <steps>`. The tool keeps its state in `<lane>/facts/check.json`, `build.json` and `writes.json` and refuses any write it has already made, so a successor resumes by running the next command.

## RECORDED THROUGH (MEASURED by the drafter)
- **Frame.** `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (not a git repository). `<lane>` = `<project>/.tools/b2634a-r415`. `<r414>` = `<project>/.tools/b2629a-r414` (R414's lane: INPUT, read only). The records files: `<project>/1_Project_Definition/CLARIFICATIONS.md`, `<project>/BACKLOG.md` (the root), `<project>/5_Project_History/history.md`. The code repository's origin `datasecau/OXPd_2` is read by `gh api -X GET` only.
- **What R414 did (its STATUS, S2, last line `READY B2629A-R414: PARTIAL-ENDED`, read whole by this drafter):** Step 0 at 11:19:42; selftest 56/0; CHECK OK and BUILD OK at 11:20 (`BUILD OK: CLARIFICATIONS 057202dbb55e (C-281 to C-288); BACKLOG probe 8797c480fd5f ...`); **4a wrote CLARIFICATIONS.md at 11:20:58** (953740fd to 057202db, C-281 to C-288 at lines 3512 to 3580, `head -c` `cmp` rc 0); 4b `jira` printed `STOP: HOLD J: body holds an .env value` (rc 3) **before any request**: the fence at `b2629a.py:650` refuses a POST body holding ANY `.env` value of 4 or more characters, and the value of `JIRA_PROJECT_KEY` is the project key `OXPD2`, which the frozen create must hold as `fields.project.key`. ANSWER-1 (S3) ruled JIRA NONE; the tool could not apply NONE after the stamp (it took the slot into `build.json` at Step 3). ANSWER-2 (S4) let the seat re-stamp its copy to NONE and re-run `build`: `STOP: PIN moved since check: CLARIFICATIONS.md` (`b2629a.py:888`: every build pinned every records file to its pre-pass hash, so no build could follow a write). ANSWER-3 (S5) ended the pass, CLARIFICATIONS only, at 11:30:53. **No Jira request was made; BACKLOG and history were not written.**
- **The records now (`shasum -a 256` at 11:43:14, re-read 11:44:56):** `CLARIFICATIONS.md` `057202dbb55e6d4459c81cade19458db4e8bea281038f8d1ecaa9c8f503ef725` (= R414's write; mtime 11:20; headings C-1 to C-288 gapless); `BACKLOG.md` `a45980a8b4e7d0042a710cce85d72b6f6f868ad52c10a855fbccfc52d6c27600` and `history.md` `ab3813706d88609dbcbe1b47ae737b7dd41914f6e08e6e8304d8b6fab6c76916` (= R414's before-copies and R409's after-hashes; mtime 06:47 each; owed items 1 to 330 gapless, 137 ticked). **The interim state:** CLARIFICATIONS cites owed items 331 to 335 and the Jira ticket path that BACKLOG does not yet hold; this kit's BACK write closes it.
- **R414's lane (`<r414>`), as ANSWER-3 left it:** `ls -R` 50 lines at 11:44:56 (ANSWER-3's print: 50); `facts/build.json` `b310c4d5...`, `facts/writes.json` `2991e5f1...` (holds CLAR only: `['953740fd...', '057202db...', 'Sat  5 Dec 2026 11:20:58 AEDT']`), each equal to ANSWER-3's print; `facts/check.json` fills `C-FONT 281 ... C-L187 288, N1 331 ... N8 338, WRITE-DATE 2026-12-05`. Each file the tool reads there is a row of THE SOURCES.
- **Pull request 188 (the build that found LIMIT-Q) LANDED WHILE THIS KIT WAS DRAFTED:** open with head `76a383f9` at 11:45:02; `merged` true, `merged_at` `2026-12-05T00:51:37Z` (11:51:37 AEDT), squash `06cfc211b38c8382502b0045efb6e6af872fcd1d` with the one parent `bc60ff07`, committer GitHub, its 7 check-runs at the merge `completed success`, read at 11:57:24; main = `06cfc211` (3 files: `ci.yml` +1 -1, `test_oxpd1_edition.py` +14 -6, `test_release_followups.py` +41 -0); open pull requests none. **Its records (the tick of owed item 336, gate B2633's other findings) are NOT this kit's: they are the next records pass's.** This kit's texts cite lines at main **bc60ff07** (as R414's did); item 339's Where also cites the job reader at 06cfc211 (lines 97 to 114, line 102), read by GET at drafting.
- **Gate B2633's verdict on pull request 188 (S8, last line `GATE B2633-X268: GO WITH FINDINGS @ 76a383f`) corrected LIMIT-Q, and this drafter measured the correction:** m1, R6's spelling rule (`build/repo_rules.py` lines 48 to 50, `check_spellings` lines 324 to 326, run for every file under `.github/workflows/` at line 418, the `rules` job at `ci.yml:260`) refuses a quoted value spread over lines, so CI fails a workflow carrying LIMIT-Q; only the job reader alone misses it (the build's "R6 does not refuse it" read the byte half only); m2, the same cut is reached by either quote, any key, flow or block context. The drafter's own run (`<d>r6probe/r6probe.py`, R6's functions from `<d>repo_rules_bc60ff07.py`, sha256 `9b5c3999...` = GitHub's file at bc60ff07): `forged: byte findings [] | spelling findings [85, 87]`; control (the two quotes taken out) `byte findings [] | spelling findings []`. The tool re-runs this at `check` (`R6 line [85, 87] control []`).
- **The project `.env` (read in-process by key name; no value printed):** four keys `JIRA_API_TOKEN`, `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_PROJECT_KEY`; `JIRA_PROJECT_KEY` equals `OXPD2`: True; over R414's create body and its six `work/J-*.txt`: the value of `JIRA_PROJECT_KEY` is in the create only; the values of `JIRA_API_TOKEN`, `JIRA_EMAIL` and `JIRA_BASE_URL` are in none (any case).
- **Not recorded by this kit (FOR TUESDAY):** the landing of pull request 188 and every finding of gate B2633 but m1 and m2 (they shape item 339's text only); the tick of owed item 336; the four Minors of MPS gate B2632 (another project: never here); anything HPSM; any landing after `06cfc211`; Jira for item 339.

## THE SOURCES (MEASURED-BY-DRAFTER by `shasum -a 256`; the tool re-hashes every row at `check`: a difference is a STOP)
| row | sha256 | what | path |
|---|---|---|---|
| S1 | `2f0f7ac3d633441340ad0a0f81f69bbd0adb54f4f502f0e438618a0ad1835029` | kit B2629A as Tuesday stamped it (the 41 COPIED texts) | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2629A_SEAT-R414_oxpd2-records-prs-183-187-and-rulings.md` |
| S2 | `baddd1b990dc9ad7dc6db1cfc99165c7bbd5482e66542ebb0f791fc6748cffda` | R414's STATUS | `<project>/1_Project_Definition/Briefs/2026-12-05_B2629A_R414_STATUS.md` |
| S3 | `53c74987ce41853a753bc2b1e0723c3b95a9cd2d0029cb9e13f88c7e814c6d70` | Tuesday's ANSWER-1 to R414 | `Briefs/2026-12-05_B2629A_R414_ANSWER-1.md` |
| S4 | `0830cfd9e81298c7ec42c3e0159801d3e7f6e13a9da6d2e224e6392e994259ee` | ANSWER-2 | `Briefs/2026-12-05_B2629A_R414_ANSWER-2.md` |
| S5 | `6618d1e1a671b7f0572ad392329d6b846d97220e8fe647490e30c22be2b59f22` | ANSWER-3 (ends the pass; commissions this kit) | `Briefs/2026-12-05_B2629A_R414_ANSWER-3.md` |
| S6 | `cf9ac9ae224130ac2130c63ef4dc7e5cf5d8cb1ad1da759948d52eb7ac5298ba` | the build STATUS of pull request 188 (LIMIT-Q, FOR RECORDS) | `Briefs/2026-12-05_B2631C_X268_STATUS.md` |
| S7 | `14acb1d647fea3e8cafc2fd347d44a5bd86d5e463d41a3090dc90ab7429c4745` | the coordinator's answer naming LIMIT-Q | `Briefs/2026-12-05_B2631C_X268_ANSWER-1.md` |
| S8 | `d5b4f14861b1a158c51a0b7f39a5987098255d283e95bc753ef64f13e2c41bd7` | gate B2633's verdict on pull request 188 (m1, m2) | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2633_verify/VERDICT.md` |
| S9 | `8c834b61e6810ede9da95a3b9392b4c229dfeddb0f6d12d488f9728da37dcd94` | the probe workflow of that build, and its copy in `<d>` | `<project>/.tools/b2631c-x268/scratch/quote/forge2_run1.yml`, `<d>r6probe/forge.yml` |
| S10 | `9b5c3999d154e9f717153e92b8ccece76ca0b781a07d6cb732d3e26d4cac54a2` | `build/repo_rules.py` at bc60ff07 (the tool also checks GitHub's file equals it) | `<d>repo_rules_bc60ff07.py` |
| S11 | `b9e6a50e30d728288b309daf8621c0fe3bbfcffec14f7dedcd108b5579b8f978` | R414's tool (the base of this one; not run) | `<r414>/b2629a.py` |
| S12 | `b310c4d5718e268dd275d9a16e18e87d700e277c3610616ced7c5fea9159a58f` | R414's build facts (the create and the five bodies) | `<r414>/facts/build.json` |
| S13 | `04901c983aa88e49de60a53c33ad45d8f2570feeb28e6a434e32f7f929a2526d` | R414's check facts (the fills) | `<r414>/facts/check.json` |
| S14 | `2991e5f184dab0df8908b4e63fe34ce6fabf56decf26bebb60effcf334393e56` | R414's writes (CLAR only) | `<r414>/facts/writes.json` |
| S15 | `8797c480fd5f9fd4f98a0a9f05a145f3141f733c730a8dfa4690fb616c5e5c42` | R414's BACKLOG probe | `<r414>/work/BACKLOG.probe.md` |
| S16 | `057202dbb55e6d4459c81cade19458db4e8bea281038f8d1ecaa9c8f503ef725` | R414's CLARIFICATIONS build (= the live file) | `<r414>/work/CLARIFICATIONS.md` |
| S17 | J-6 `e63d5daf...`, J-90 `74012ff1...`, J-93 `771d43d3...`, J-24 `0d2ebc61...`, J-25 `3e5fa019...`, J-KA `9c331fd6...` (full in the tool) | R414's six Jira texts | `<r414>/work/J-*.txt` |
| S18 | CLARIFICATIONS `953740fd...`, BACKLOG `a45980a8...`, history `ab381370...` | R414's before-copies | `<r414>/before/` |
| S19 | the 15 sources S5 to S19 of kit B2629A, each its B2629A hash (R409's STATUS, the builds and reviews of pull requests 183 to 187, the placement and its review, the readiness document) | B2629A's sources, unchanged | as kit B2629A names them |
| S20 | `1c157fbd87a1af2688c43d9d693bcea7b655356fca257690a555e5bd309d4367` | the tool | `<d>seat-tools/b2634a.py` |
| S21 | `5e766b28f9b90f8f02b371e0acadee39b9f0cafd5e94a9e8d51924f1e868a078` | the project's own text scanner (`scan_record`, `scan_jira`, `adf_paras`, `adf_doc`) | `<project>/.tools/b1785/b1785.py` |

The tool hashes 41 files (S1 to S19 and S9's two paths; S20 and S21 at Step 0 and in the tool's own scanner check). Each line, checked by the tool: S2's last line `READY B2629A-R414: PARTIAL-ENDED`; S6's last line `READY B2631C-X268: 76a383f976c72d6972febd4e2cf5bfa62ec63175`; S8's last line `GATE B2633-X268: GO WITH FINDINGS @ 76a383f`; S5 holds `**End this pass here, CLARIFICATIONS only.**`; S7 holds the name `LIMIT-Q (quoted run value continued onto a step-shaped line)`; S8 holds its m2 wording `a quoted scalar (either quote, any key, flow or block context) continued onto a step-shaped line` and its answer `So a workflow carrying LIMIT-Q fails CI, as the I2 bytes do.`; S14 holds `Sat  5 Dec 2026 11:20:58 AEDT`; and the B2629A checks of the landings (each build's `READY` at its head, each review's `GATE ... GO WITH FINDINGS`, R409's and the placement's `READY`).

## THE AUTHORITY
- **Kit B2629A's authority stands for every COPIED text** (its THE AUTHORITY, its Q1 to Q17 as Tuesday stamped them: every default kept, JIRA WRITE, RECORDS WRITE). This kit changes no copied word.
- **ANSWER-3 (S5):** "Tuesday commissions the follow-on as a NEW kit (pinned to CLARIFICATIONS 057202db...)"; both OWED lines of ANSWER-1 and ANSWER-2 (the OXPD2 create for his HP Forma action and the five comments, "with a fence that skips non-secret .env values"; the BACKLOG writes and the history entry).
- **Item 339 (LIMIT-Q):** the coordinator's answer to the build of pull request 188 (S7: "Tuesday files that as a new owed item through the next records pass"), with the wording of gate B2633's m1 and m2 (S8), by Tuesday's addendum to commission B2634 ("Take the owed item's text from the VERDICT, not from X268's STATUS"), and the drafter's re-measurement of R6 (above).
- **His action (owed item 335) and its ticket:** his ruling of 2026-12-05 07:29 (C-281), as R414's kit; the project's rule of 2026-11-24 (his actions are Jira tickets assigned to him under the label of OXPD2-56 to OXPD2-64, OXPD2-86 and OXPD2-88).
- **The coordinator's, NOT his:** every reading, tick, note, item and Jira text.

## THE TEXTS (frozen; `<<...>>` are the fills; the tool parses each block between its fence lines from YOUR Step-0 copy of this kit; COPIED texts must equal kit B2629A's)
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
[[TEXT BL-I9]]
<<N9>>. - [ ] Release check job reader (seen at pull request 188): a quoted scalar, either quote, under any key, in flow or block context, continued onto a step-shaped line is cut by the job reader into steps, so a guard line inside the quoted value reads as a guard step and an upload after it reads as guarded; the rules job refuses such a workflow (LIMIT-Q)
    - Where: `build/tests/test_oxpd1_edition.py` lines 96 to 113 (the job reader, which cuts a step at each line break, line 101, not by YAML), and `build/repo_rules.py` lines 48 to 50 and 324 to 326 (rule R6's spelling rule, run for every file under .github/workflows/ at line 418, and by the rules job at `.github/workflows/ci.yml` line 260), at main bc60ff07 by this pass's read; the same reader stands at lines 97 to 114 (line 102) at main 06cfc211, where pull request 188 landed
    - Symptom: Relayed from the build record of pull request 188 and its review (GO WITH FINDINGS, round 1 of 2; its m1 and m2, Minor): a double-quoted run value continued onto a 6-space line that reads as a release-guard step, and closed by a 6-space line holding a dash and the quote, makes the job reader cut a plain release-guard step before a following upload, so that upload reads as guarded, at main bc60ff07 and at that pull request's head alike; a libyaml-based reader (Ruby Psych over libyaml 0.2.1) reads the guard line into the quoted string and the upload as unguarded; the review reached the same cut with a single-quoted run value, a quoted name or with value, a quoted sequence entry and a quoted value inside a flow mapping (its m2), while a block scalar and a plain scalar before the guard line read as YAML reads them; how GitHub's parser reads any of them is UNMEASURED; the build record said the rules job does not refuse it, from R6's byte rule only, but R6's spelling rule refuses a quoted value spread over lines (a line outside a block scalar that leaves a quoted scalar open at its end), so the rules job fails such a workflow and only the job reader alone misses it (the review's m1: findings at lines 85 and 87 of the build's own probe workflow, 0 on the real workflow; measured again for this records pass over a copy of that probe: lines 85 and 87, and none with its two quotes taken out); present before pull request 188 and not widened by it
    - Why deferred: held today by rule R6's spelling rule, as the separator bytes of owed item <<N6>> are held by its byte rule; a reader that cuts steps by YAML is its own round with its own review; owed to a later release-check round: read the workflow with a real YAML loader, or have the job reader refuse a workflow whose quoted scalar runs past its line, with rows for the shapes above; this item stays open until it lands
    - Source: the build record of pull request 188 (its records lines and the coordinator's answer of 2026-12-05 that names the limit), its review's findings m1 and m2, and this pass's read of `build/repo_rules.py` at main bc60ff07
    - Jira: none (no comment of this pass names this item)
    - Discovered: 2026-12-05 by the build of pull request 188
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
## <<HDATE>> <<HHMM>> AEDT: the landings of pull requests 183 to 187, the readiness placement of 2026-12-05 and two rulings of the product owner recorded (C-<<C-FONT>> to C-<<C-L187>>), owed items 11, 23, 195, 221, 224, 285, 317, 322, 325, 327, 328, 329 and 330 ticked, notes under owed items 27, 152, 225, 270, 274, 295, 297, 302, 309 and 311, new owed items <<N1>> to <<N9>> (records seat and its follow-on)
```
```
[[TEXT H-LAND]]
- Recorded: his two taps of 2026-12-05 (the printer screens keep their own font until one HP Forma test page on the M577; the design of users' tokens kept as written, with his note), pull requests 183 (48fc19ca, the texts of owed items 322, 327, 328 and 329), 184 (4baca52d, the device-code body read and the sign-in module's texts), 185 (bf950869, the plain-job check and owed item 325), 186 (d515a971, one more name the operator verb secret-put stores) and 187 (bc60ff07, the OXPd 1.x agent route's frame recorder, off unless switched on), each reviewed before it merged (GO WITH FINDINGS, no Blocker or Major) and landed by squash, and the readiness placement of 2026-12-05 (one sentence given its old words again; its review GO). Their open findings are owed items <<N1>> to <<N4>> and <<N6>> to <<N8>>; his action is owed item <<N5>>. A limit of the release checks' job reader, found by the build of pull request 188 and its review and held today by rule R6's spelling rule, is owed item <<N9>>.
```
```
[[TEXT H-OWED]]
- Owed list: thirteen items ticked (322, 327, 328 and 329 by pull request 183; 325 by 185; 330 by the placement; 11, 23, 195, 221, 224, 285 and 317 on this pass's read of main bc60ff07); notes under 27, 152, 225 (by 186), 270 (by 187), 274, 295, 297, 302, 309 and 311, each still open; new items <<N1>> to <<N9>>, each open.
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
[[TEXT H-SPLIT]]
- Written in two parts: the clarifications C-<<C-FONT>> to C-<<C-L187>> at 11:20 on 2026-12-05 by the first records seat, whose Jira create was then refused by its own tool before any request was sent (its fence took the project key, which is not a secret, for a credential), so that seat wrote nothing more; the owed list, the Jira writes and this entry by a follow-on records seat under a new kit, the clarifications not rewritten.
```
```
[[TEXT H-NOTDONE]]
- Not done by this pass, the coordinator's or the product owner's: the HP Forma test page and any screen's font; a better way for users' tokens; the work held while the tokens card was open; the device run that captures a request for owed item 270; the held work that makes the Microsoft sign-in live; the records of pull request 188 (landed on 2026-12-05 as 06cfc211, after this pass's sources were read) and a reader change for owed item <<N9>>; owed items 27, 152, 225, 270, 274, 295, 297, 302, 309 and 311, each still open; anything to HP, Microsoft or any person; nothing was run on or sent to any printer by this pass.
```
```
[[TEXT H-FULL]]
- Full record: `1_Project_Definition/Briefs/2026-12-05_B2629A_R414_STATUS.md` (the first seat's, with the clarifications' sha256 before and after) and `1_Project_Definition/Briefs/2026-12-05_B2634A_R415_STATUS.md` (the follow-on's, with every count, its controls and the sha256 of the owed list and this file before and after).
```

## THE FROZEN TABLE (characters, lines and sha256 of each text, UTF-8, unfilled; MEASURED-BY-DRAFTER by `<d>gen/mk_texts.py`; the column source says COPIED from kit B2629A or NEW; the tool re-parses YOUR copy at every command: a difference is a STOP)
| id | characters | lines | sha256 | source |
|---|---|---|---|---|
| T-11 | 645 | 1 | `f4d0b6820035d9bebe4013fe0935d5a162d9fa8e5cfb58ad545cc7c1021167bf` | B2629A |
| T-195 | 622 | 1 | `ef67e8cd601028915ea0f59d55ef5b9904f1c50eaa2fd2140f9ea63bc55db47c` | B2629A |
| T-221 | 919 | 1 | `1a28b13ccae3ac434297d35014f008d1af4779261c0497990030a6c5bc66b752` | B2629A |
| T-224 | 614 | 1 | `1b363694f7de3a44b80cf271463927790f88dbf0eee2343932a9e920889dcb26` | B2629A |
| T-23 | 745 | 1 | `10430dbc9a6fc8816240516fdcb1db766ddaad0db7c5dbd5abe88f5d7ecfa1c4` | B2629A |
| T-285 | 568 | 1 | `fe660926427705f271b1bb5721288bc0c0a6ad85d50b670bfba273bd90d16b81` | B2629A |
| T-317 | 541 | 1 | `a257baeecf7ee25eb088c092bc20af83cbe51feb5ff4de0513a4bbfa98174ab5` | B2629A |
| T-322 | 299 | 1 | `b98443daa09ea60eea0fe62de68faa9571d16fa099c8f9bb171f96ecba6e0872` | B2629A |
| T-325 | 654 | 1 | `aa0f4160e12c997ea525534360543ce3d2be8364c08a6492968ea96c753542cd` | B2629A |
| T-327 | 504 | 1 | `7fbdf4b703025fef631f3e96d3e7074220065e80ff314c65a6dba8c12cb54616` | B2629A |
| T-328 | 366 | 1 | `9149d1b61a88a821c3a5f514b0630664274c9313d1f5c3d2763089ca2c4f05e3` | B2629A |
| T-329 | 515 | 1 | `efe841d87f9edbdb22b217db812ff380b32b36990975d301842325887fff8535` | B2629A |
| T-330 | 331 | 1 | `fd30656fde14464bc73d5d5ab0c077710dbbe27a8a547047c48ed35f099dcc33` | B2629A |
| BL-NOTE-27 | 458 | 1 | `7b7036b52d5190ba984fc89cea02d03d635e181efdea83388228a213fa1036e4` | B2629A |
| BL-NOTE-152 | 643 | 1 | `6645ddef1da99a8a5828d16c51fb34416112698c29ab0b49c5402359c665921a` | B2629A |
| BL-NOTE-225 | 923 | 1 | `0d6163d9573951ea9b662576aea754cd8ec44418a95f25ece1cbe987f8b0d7d1` | B2629A |
| BL-NOTE-270 | 672 | 1 | `1c9de93e770a721a492d81e59346a6e4df9d0622ee25aec232dd0a81c1ce622a` | B2629A |
| BL-NOTE-274 | 433 | 1 | `7f4d0eb6a98ec0d430c8c3abc6f8dc9d3c7aa3a5e43c91313e69b7173e433f8e` | B2629A |
| BL-NOTE-295 | 541 | 1 | `c767af4c0bc8ee2474e6814f9b4165fe15b44452f01f79ee84c2d5f421bbddc1` | B2629A |
| BL-NOTE-297 | 601 | 1 | `f3321d04f563e852276a4d8d6c534871d6c64a7d337fc29810f51bebb1703650` | B2629A |
| BL-NOTE-302 | 537 | 1 | `f59abbed35c05b9fabba9b3d56ec718469b20f4fd02b22a28612e01be0e48f2a` | B2629A |
| BL-NOTE-309 | 830 | 1 | `178427918aec0dd068a3984eba2e64f62c89e182ab85616b7458cf2b04e4a269` | B2629A |
| BL-NOTE-311 | 438 | 1 | `cf1c598c35a66db08da11a3e0d0d5b96a0e52954b7856de75d53ca95b6c60892` | B2629A |
| BL-I1 | 1453 | 7 | `ce48c82fc5d7004d266d3e27ab1dd6eb6c60477074462322b10d637bb97cc6f6` | B2629A |
| BL-I2 | 1558 | 7 | `e7be0abe3e4fe6c3ce5d783b384801e894ba9968e847145594ae003d2d7337d8` | B2629A |
| BL-I3 | 890 | 7 | `c2de90ea1992e2fc7b1f502c4520baff933e58151dea956566fa86547a351088` | B2629A |
| BL-I4 | 1637 | 7 | `dbfabfbb17c5120aee84529651b977b7e9db560b88ccb6c52b0dd03c2f28230a` | B2629A |
| BL-I5-JW | 1126 | 7 | `cbddbb281f15f178d70083bbde18d7dc643edf9895f11e59a642bf1fdf4a9446` | B2629A |
| BL-I5-JN | 1153 | 7 | `ec2712bdfe3b055ac06dd758ee30c03428fabb1d4bf9148005a9ced631f6929b` | B2629A |
| BL-I6 | 2205 | 7 | `35933e9ed4c43d028f2fa47c002385a8cebad9f200fdc4a2e7be2fe374d58fbe` | B2629A |
| BL-I7 | 1674 | 7 | `ec838925795df64bfc4bcba5e266f879e4d4cc80074a46332b796cd036996946` | B2629A |
| BL-I8 | 1090 | 7 | `08dfaeb694d435ae12a5e0e6c7b9c96a50e64f3cb9a4985920adbb6aec92d999` | B2629A |
| BL-I9 | 3100 | 7 | `5e912e41e3145316bf65c84515426f22e075aeac26a3c3c472e557953cc2d564` | NEW |
| J-KA-SUM | 127 | 1 | `8f64caba240251f45abede92f13d81c9176ccc17b5bfd1aea2a048933fba9bd5` | B2629A |
| J-KA | 780 | 3 | `6ae2e0d55f635c1afd48a7faca8f1262ff12013a96f6ed63775208d02dab89b1` | B2629A |
| J-6 | 630 | 3 | `ae1dd62b636530a5a95fa4a745339cc3c64195cb21accd335a373017936ad0a4` | B2629A |
| J-90 | 584 | 3 | `a2d7078504caad87fa0cf894e6c7b9c00e505be3c0173524a5a7f235d3061d02` | B2629A |
| J-93 | 395 | 2 | `16e2f35674f1ce7ee1b8991262abe1277dd091cf7049c1993304691073cede9b` | B2629A |
| J-24 | 982 | 4 | `d4c61dcba0c46db9e23a152a479428df418c458ece83b8ada665e33d65d1aabf` | B2629A |
| J-25 | 417 | 2 | `544d22160cac9dfaa6dd90bd9eff05093fe73022ae16fa7a03e6a341b56207d5` | B2629A |
| H-HEAD | 409 | 1 | `6f54bdb815367a7c38be05d479bd8d26e709ba8ffd3ad53600d89203b2642f74` | NEW |
| H-LAND | 1000 | 1 | `03160948f53e1ea33751649e8acb176cdcdacc16ae195de5af284050a1921b2f` | NEW |
| H-OWED | 324 | 1 | `e79a5414948ded4a942c74431b47c0ea43229cfb117a4b55625dd12cc151a9cc` | NEW |
| H-JIRA-W | 242 | 1 | `532bf1451443f0f78ed96d31ea188087fa4f7eb4a9ba0f8f000edf42e2991067` | B2629A |
| H-JIRA-N | 115 | 1 | `cb0fe19ca423e4a4958469239eddd2da6b16f1e7ba56daafc87b3198a5ccf42d` | B2629A |
| H-SPLIT | 433 | 1 | `609ac24e3cb71793470da09c7c018699f07bd0da5a415512dab4a39b09c8db3a` | NEW |
| H-NOTDONE | 624 | 1 | `1bfba58371553ae69afb01c50443f114e826b8c2cfc9d5d8e6da88f9435e666b` | NEW |
| H-FULL | 327 | 1 | `3c9cce5b86963f111208304c03410b1229b19221ce69abeb314bf77a6befd0c0` | NEW |

## THE JIRA FENCE (what changed, and why each key is or is not a secret)
- **Refused in any POST body, by key name (the STOP names the key, never the value): `JIRA_API_TOKEN`** (the API token: a credential) **and `JIRA_EMAIL`** (the login address: half of the Basic login and a person's address, so it is held as sensitive; no frozen text holds it). Each is matched in the JSON body as sent and as plain text, and case-blind.
- **Not secret, never matched: `JIRA_PROJECT_KEY`** (its value is the project key OXPD2, which the create MUST name as `fields.project.key`, and which every comment's issue key and two frozen texts carry; this is the false match that stopped R414) **and `JIRA_BASE_URL`** (the site address: the URL every request goes to, sent in no body).
- **Fails closed:** a `.env` key outside these four is a STOP (`FENCE: .env holds a key this fence does not classify`); a secret key missing or shorter than 6 characters is a STOP; `JIRA_PROJECT_KEY` other than `OXPD2` is a STOP. Every other rule of the B2629A fence stands unchanged: GET and POST only; no transition, link, attachment, remote link, worklog or bulk path; every JQL `project = OXPD2 AND ( ... )`; ONE create, first, byte-equal to the frozen create; one comment on each of the five issues, each ADF text EQUAL to its filled text; at most six POSTs; no POST under slot NONE.
- **Selftest cases (MEASURED in the drafter's prototype, each PASS):** the frozen create (holding `OXPD2`) passes; R414's rule refuses that same create (the defect, shown); a comment passes; a comment holding the project key (`See OXPD2-24 ...`) passes; a create holding the token is refused naming `JIRA_API_TOKEN`; a comment holding the token is refused naming `JIRA_API_TOKEN`; a comment holding the login address upper-cased is refused naming `JIRA_EMAIL`; an unclassified key, a missing `JIRA_EMAIL` and a project key `OXPD3` are each a STOP; the real `.env` classifies; and the real create and the five real comments pass against the real `.env` secrets (in-process; nothing printed).

## HOLDS
- **No sentence that anything is built, measured, ruled, run or done that a read of yours, a record line or his recorded words do not show.** The holds of kit B2629A stand for every COPIED text: owed items 309, 302, 295, 27, 225, 270, 152, 274, 297 and 311 are NOT ticked; the HP Forma test is NOT run; the build records of pull requests 185 to 187 are NOT edited. **Owed item 336 is written OPEN as R414's text has it, although pull request 188 landed after its sources were read: its tick is the next records pass's.** Item 339 is written OPEN. Every text you write is a frozen text of this kit with its fills; you add, shorten or reword nothing.
- **CLARIFICATIONS.md is not written by this kit**, and no command of the tool writes it: it must read `057202db...` at every command and at the end (`cmp` against `<lane>/before/CLARIFICATIONS.md`, rc 0 wanted).
- **No repository text is changed by this kit.** No record of the landing of pull request 188 and no record from MPS gate B2632.
- **Records writes (DRAFTER_RULES, MEASURED LITERALS 6):** the tool builds AND encodes the whole new content first from `<lane>/before/`, checks that the live file still equals its pin and the before-copy, writes a temp file beside the target (`<file>.b2634a.tmp`), then `os.replace`s it; `BACKLOG.md` and `history.md` hold no byte above 126 and the proofs refuse one. A tick changes only the three characters `[ ]` to `[x]` on the item's first line; the BACKLOG proof undoes the 13 ticks and removes the added lines and must get the old file back; the final BACKLOG must equal the Step-3 probe with `OXPD2-0` replaced by the created key in item 335's Jira line, once (JIRA WRITE), or the NONE probe byte for byte.
- **The Jira create is ONE request of ONE shape**, built by R414's build and re-derived EQUAL here: `POST /rest/api/3/issue` with `fields` exactly `project` OXPD2, `issuetype` `10030`, the frozen summary (J-KA-SUM), the frozen description (J-KA, three paragraphs), `assignee` `616503d4bfa2c1006b1971d1` and `labels` exactly `oxpd-kamil-action`; no `update`, no link, no due date, no parent. Before it, the tool searches the label and STOPs if an issue with the same summary already stands. Jira will notify him as assignee: that is the purpose of the project's rule, not a message from you.
- **A Jira run that stops part-way** (after the create, before the fifth comment): STOP and ask. `writes.json` holds the create and each comment as each answers 201. On Tuesday's ANSWER only, `jira` run again RESUMES (it never creates twice, and posts only the comments not recorded; each still refused where the same first paragraph stands), and `write BACK` may run once the create is recorded (item 335 needs only its key); `write HIST` waits for all five comment ids.
- **No history.md entry other than the tool's, even at wrap: STATUS only.** No message to any human. No HPSM item. No Azure, no device, nothing run on or sent to the M577. Never delete (quarantine into `<lane>/_quarantine/`). Never print a credential; the tool reads the Jira login in-process by key name.
- **Never set `B2634A_PROTO`** (the drafter's prototype switch: it points the tool at scratch copies and a dry Jira).
- **Git identity is never overridden:** this kit lets you commit nothing; never `git -c user.name/user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`; your READY section says `no commit made`.
- **Every working clock you write is printed by `date` in the same command that writes it** (`python3 -I -B '<lane>/b2634a.py' status '<text>'` appends `<date> | <text>` to your STATUS).

## THE WORK
Quote every path (the project path holds `!`). No `cd`. `python3 -I -B` for every Python call. Each step's output goes to `<lane>/logs/<step>.log` as well as your screen (`... 2>&1 | tee '<lane>/logs/<step>.log'`).

**PRIOR-WORK CHECK** is the tool's `check` (Step 2): in BACKLOG and history each of `48fc19ca`, `4baca52d`, `bf950869`, `d515a971`, `bc60ff07`, `pull request 183` to `pull request 188`, `HP Forma`, `frame recorder`, `LIMIT-Q` and `quoted run value` must read 0 lines (case-blind; at drafting each read 0); in CLARIFICATIONS `LIMIT-Q`, `quoted run value` and `pull request 188` 0; controls: BACKLOG `pull request 182` 6, history `589f8a12` 1, CLARIFICATIONS `Keep the printer's own font on the screens for now` 1 (R414's C-281 stands); the eight headings C-281 to C-288 once each, each naming `records pass of 2026-12-05`; R414's `writes.json` holds CLAR only. Your STATUS carries the counts in a `PRIOR WORK` section.

**Step 0 (REFUSE checks, then the lane).**
1. `date`; `date +%d%b`. Clocks: WORK DONE = Step 0 + 75 minutes; HARD STOP = the slot HARD-STOP. No write from HARD STOP minus 15 minutes; no Jira POST from HARD STOP minus 10.
2. `tmux display -p -t "$TMUX_PANE" '#{pane_id} #{@cockpit_name}'` prints your pane and `Datasec/OXPd2-R415`; `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` printed whole into STATUS. REFUSE 3 applies.
3. REFUSE 1, 2 and 6 (below), in that order, before anything is made.
4. `umask 077; mkdir -p '<lane>/before' '<lane>/facts' '<lane>/work' '<lane>/logs' '<lane>/_quarantine'`.
5. `cp -n` this kit (Tuesday's path in your launch line) to `<project>/1_Project_Definition/Briefs/2026-12-05_B2634A_SEAT-R415_oxpd2-records-followon-backlog-history-jira.md`; `cmp` the two (rc 0); `shasum -a 256` both. This copy is the kit the tool reads.
6. `cp -n '<d>seat-tools/b2634a.py' '<lane>/b2634a.py'` and `cp -n '<project>/.tools/b1785/b1785.py' '<lane>/proj_b1785_copy.py'`; `shasum -a 256` each equals S20 and S21.
7. `cp -n` `<project>/1_Project_Definition/CLARIFICATIONS.md`, `<project>/BACKLOG.md` and `<project>/5_Project_History/history.md` into `<lane>/before/` (same base names); `shasum -a 256` each equals its pin (`057202db...`, `a45980a8...`, `ab381370...`). **These are the pins: the live hashes at your Step 0 must be the kit's; any other is a STOP** (another writer moved a file).
8. `ls -R '<r414>' | wc -l` prints 50 (another count: STOP, R414's lane moved).
9. Write the STATUS (path below) with first line `RECORDS B2634A: PENDING`, within 5 minutes of step 1, then `python3 -I -B '<lane>/b2634a.py' status 'Step 0 done'`.

**Step 1 (selftest).** `python3 -I -B '<lane>/b2634a.py' selftest`. Its last line must read `SELFTEST: 90 cases, 0 FAIL` (the drafter's prototype run printed exactly that; it builds from `<lane>/before/`, plants each control in `<lane>/selftest/`, reads the real `.env` in-process for two fence cases (nothing printed), and its last case passes only when the lane is the seat lane and the slot RECORDS reads WRITE, or refuses as it should under HOLD). Any `FAIL` is a STOP.

**Step 2 (check; read-only).** `python3 -I -B '<lane>/b2634a.py' check`. It checks the frozen table and the 41 copied texts against S1, the live files against the expected state (`writes.json`), the before-copies against the pins, the 41 hashed sources and their lines, R414's state (writes CLAR only; fills equal; build facts), CLARIFICATIONS equal to R414's build, n, m and the ticked count (288, 330, 137 from the before-copies: any other is a STOP), C-281 to C-288, the history phrase `the landings of pull requests 183 to 187` (0 heading lines; control `the landings of pull requests 178 to 182 and the documents pass of 2026-12-05 recorded` 1), PRIOR WORK, every field of B2629A's five landings by GET, the 93 LINE_FACTS (90 at bc60ff07, 3 at 06cfc211), GitHub's `build/repo_rules.py` at bc60ff07 against S10, R6's read of the probe (`[85, 87]`, control `[]`), pull request 188 merged as `06cfc211` on bc60ff07 alone, main and the open pull requests, the fence's classification of the real `.env` (names only), the Jira login (`myself` = the assignee id), the five Jira issues' comment totals and the label's issues. It writes `<lane>/facts/check.json` and prints one line starting `CHECK OK: n 288 m 330 X 137; texts 48 (copied 41 EQUAL to B2629A); sources 41 equal; R414 CLAR only; C-281 to C-288 stand; P-G 5 equal; lines 93 hold; R6 line [85, 87] control []; P188 merged 06cfc211;`. The drafter's prototype printed:
`CHECK OK: n 288 m 330 X 137; texts 48 (copied 41 EQUAL to B2629A); sources 41 equal; R414 CLAR only; C-281 to C-288 stand; P-G 5 equal; lines 93 hold; R6 line [85, 87] control []; P188 merged 06cfc211; main 06cfc211b38c8382502b0045efb6e6af872fcd1d; open PRs []; fence secret JIRA_API_TOKEN+JIRA_EMAIL; P-J {'OXPD2-6': [3, '41751'], 'OXPD2-90': [1, '41754'], 'OXPD2-93': [1, '41662'], 'OXPD2-24': [2, '41753'], 'OXPD2-25': [2, '41719']}; P-L 10`
A `NOTE P-J` line (a comment total other than at drafting: OXPD2-6 3 last 41751, OXPD2-90 1 last 41754, OXPD2-93 1 last 41662, OXPD2-24 2 last 41753, OXPD2-25 2 last 41719, as the prototype read them), a `NOTE P-L` line (the label holding other than 10 issues, or an issue with the create's summary) or a `NOTE MAIN moved` line (past 06cfc211) is printed into STATUS and is not a STOP by itself: Step 4a refuses a create whose summary already stands and a comment where the same first paragraph stands.

**Step 3 (build; writes only in `<lane>/work/` and `<lane>/facts/`).** `python3 -I -B '<lane>/b2634a.py' build`. It fills, scans every record line with the project scanner's `scan_record` and every Jira paragraph and the summary with its `scan_jira` (each must read 0 problems), builds two BACKLOG probes from `<lane>/before/BACKLOG.md` (with `OXPD2-0` standing in for the created key, and the JIRA NONE form) and proves each (undoing the 13 ticks and removing the added lines gives the old file; owed items 1 to 339 gapless; ticked 137 + 13; every other item's state unchanged; the nine new items open; each note and Closed line the last line of its item; the new run directly before the empty line and the anchor), proves the run of eight gives R414's probe (S15) byte for byte and this kit's probe is it plus item 339 only, builds two history probes with dummy clock, key and ids and proves each, re-derives the create and the five comment bodies EQUAL to R414's (S12, S17), writes `work/BACKLOG.probe.md`, `work/BACKLOG.probe-none.md`, `work/history.probe.md`, `work/history.probe-none.md` and the six `work/J-*.txt`, and writes `facts/build.json`. The drafter's prototype printed:
`BUILD OK: BACKLOG probe e489dc72d8a3 (with Jira) and 937f407e2958 (none), each R414's probe 8797c480fd5f plus owed item 339 (ticks 11 23 195 221 224 285 317 322 325 327 328 329 330; notes 27 152 225 270 274 295 297 302 309 311; new 331 to 339); history probes 8eb156fd9967 and 35f3cd4e116a; Jira create and five comments EQUAL to R414's; 93 record lines and 18 Jira paragraphs scanned 0`
Then READ: `diff '<lane>/before/BACKLOG.md' '<lane>/work/BACKLOG.probe.md' | /usr/bin/grep -c -E '^[0-9]'` (`33` in the prototype: R414's 33 hunks, item 339 inside the last), `cmp '<lane>/work/J-6.txt' '<r414>/work/J-6.txt'` and the same for J-90, J-93, J-24, J-25 and J-KA (rc 0 each), and item 339 in `work/BACKLOG.probe.md` (`/usr/bin/grep -n -F '339. - [ ]'`, then those seven lines). Under RECORDS HOLD stop here with the last line `RECORDS DRY RUN ONLY: BACKLOG and history probes, 1 create and 5 Jira bodies built, nothing written`.

**Step 4 (RECORDS WRITE only).** First re-read the panes (REFUSE 3) and `ls '<project>/1_Project_Definition/Briefs/' | /usr/bin/grep -c -E 'B2634A_(ANSWER|ADDENDUM)'`: an ANSWER or ADDENDUM file of this kit is read whole before going on. Then, in this order, each command once:
- 4a `python3 -I -B '<lane>/b2634a.py' jira` (JIRA WRITE: one line `JIRA create <key> POST 201, assignee 616503d4bfa2c1006b1971d1, read back EQUAL, <date>`, then five lines `JIRA <key> comment <id> POST 201, read back EQUAL, <date>`, in the order OXPD2-6, OXPD2-90, OXPD2-93, OXPD2-24, OXPD2-25; JIRA NONE: `JIRA slot NONE: nothing posted`);
- 4b `... write BACK` (prints `WRITE BACK OK at <date>`), then `diff '<lane>/work/BACKLOG.probe.md' '<project>/BACKLOG.md'` (JIRA WRITE: exactly one changed line, item 335's `    - Jira: <key> (created by this pass, assigned to him)`; the prototype's diff printed ``2591c2591`, then `<     - Jira: OXPD2-0 (created by this pass, assigned to him)`, `---`, `>     - Jira: OXPD2-9901 (created by this pass, assigned to him)` (the dry key)`; JIRA NONE: `cmp` with `work/BACKLOG.probe-none.md` rc 0);
- 4c `... write HIST` (prints `WRITE HIST OK at <date>`; the entry above R409's, with `HDATE` and `HHMM` from `date`, the key and the five ids, or `H-JIRA-N` under NONE), then `sed -n '3,10p'` of history.md into STATUS;
- 4d `... manifest` (prints `MANIFEST <sha256>` and the manifest lines), then `cmp '<lane>/before/CLARIFICATIONS.md' '<project>/1_Project_Definition/CLARIFICATIONS.md'` (rc 0: not rewritten).
You MAY run `check` or `build` again between these (each passes on a file this tool wrote; the prototype ran both after every write). The tool refuses a write out of this order, a second write of the same file, and a second complete run of `jira`. A STOP after a write: write nothing more, STATUS names what is written (from `<lane>/facts/writes.json`; a create that answered 201 is in it before any comment is tried).

**Step 5 (STATUS).** Rewrite STATUS whole (build it in `<STATUS>.tmp`, then `os.replace`): first line `RECORDS B2634A: <WRITTEN|DRY|HELD>`; sections `Questions`, `BLUF`, `Step 0` (clocks, panes, the four copies with sha256, R414's lane count), `Step 1` (the selftest's last line), `PRIOR WORK` (the tool's `prior` counts from `check.json`), `CHECK` (the CHECK OK line and any NOTE line), `BUILD` (the BUILD OK line), `Records` (each file's sha256 before and after, from `writes.json`; CLARIFICATIONS unchanged), `Jira` (the created key and each comment id), `HELD`, `NOT RUN`, `FOR TUESDAY` (at least: the created key, so his ticket is known; owed items 331 to 339 now in BACKLOG; that CLARIFICATIONS' citations of 331 to 335 now resolve; that owed item 336 is open and the records of pull request 188 are next; any landing after `06cfc211`), `Deviations`, `Manifest`; a READY without a PRIOR WORK section is returned. Last line exactly one of the forms below.

### Chain step inputs
| step | inputs | produced by / exists at BASE |
|---|---|---|
| 0 | this kit, S20, S21, the three records files, `<r414>` | BASE |
| 1 | `<lane>/b2634a.py`, `<lane>/proj_b1785_copy.py`, the kit copy, `<lane>/before/`, `<r414>` files, `<d>` copies, the project `.env` (read in-process) | step 0, BASE |
| 2 | S1 to S19, the pins, `<lane>/before/`, GitHub, Jira, the `.env` (names) | step 0, BASE |
| 3 | `facts/check.json`, the frozen texts, `<lane>/before/`, S12, S15, S17 | step 2, the kit copy |
| 4a | `facts/build.json` (the create and five bodies), `facts/check.json` (the totals), the `.env` (by key), the slot JIRA | steps 2, 3 |
| 4b | `facts/writes.json` holding JIRA (the created key, or `{}` under NONE), `facts/build.json`, `before/BACKLOG.md` | steps 0, 3, 4a |
| 4c | `facts/writes.json` holding JIRA and BACK, `before/history.md`, `date` | steps 0, 4a, 4b |
| 4d | `facts/writes.json`, the live files | steps 4a to 4c |
| 5 | every print above | steps 0 to 4d |

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY <one question>`; items 1, 2, 3 and 6 before the lane is made, the rest before the first write)
1. On Tuesday's kit (the path in your launch line): `/usr/bin/grep -c -E '_{4}'` prints a number other than 0 (the unstamped kit holds 9 such lines: the eight slots of the Stamp and the READ-WHOLE line); the last line does not start `READ-WHOLE-BY-TUESDAY: DONE`; the slot RECORDS reads other than HOLD or WRITE, or JIRA other than WRITE or NONE.
2. `<lane>` exists, or `<project>/1_Project_Definition/Briefs/` holds a file whose name holds `B2634A` or `R415` (at drafting each 0, case-blind; control `B2629A` 5), or `<project>/.tools/` holds a name holding `b2634a` or `r415` (at drafting 0; control `b2629a-r414` 1).
3. A pane other than yours whose name holds `OXPd2-` (another OXPd seat, records or build). Every other pane is named in STATUS and is not a bar (at drafting, 11:47:25, `tmux list-panes -a` printed `%0 tuesday` and two unnamed panes `%1353`, `%1354`; no OXPd pane).
4. Any `STOP:` line from the tool.
5. The slot RULINGS-NEW names a row of his on this project after 07:31:01 on 2026-12-05 and does not say what to do with it.
6. `env | /usr/bin/grep -c 'B2634A_'` prints a number other than 0.

## PARTITION (from both sides)
**OWNED by you:** `<project>/BACKLOG.md` (13 ticks with their Closed lines, 10 notes, and 9 items after item 330); `<project>/5_Project_History/history.md` (one entry above R409's); under JIRA WRITE one created OXPD2 issue and one comment each on OXPD2-6, OXPD2-90, OXPD2-93, OXPD2-24 and OXPD2-25; `<lane>`; your STATUS, HANDOVER and the Step-0 kit copy. **No repository path.** **NOT yours:** `CLARIFICATIONS.md` (R414's write stands; read only); `<r414>` and every file of R414 (its STATUS, answers, kit copy: read only); `<project>/.tools/b2631c-x268/` (read only, S9); the deviation register and every other file of `1_Project_Definition/` (the design documents, `Registers/`, `Briefs/` but your own three); `CLAUDE.md`, `SETUP_RUNBOOK.md`; every other Jira issue; every repository path; the decision store (no `decision_queue.sh` call of any kind). **Beside you (MEASURED by the drafter at 11:47:25 and 11:57:24):** no OXPd pane; open pull requests none; pull request 188 landed at 11:51:37. A build seat or a landing after `06cfc211` while you run is the next records pass's (the tool prints `NOTE MAIN moved` and carries on); a build seat writes no records file and no Jira.

## STATUS FILE AND LAST LINE
`<project>/1_Project_Definition/Briefs/2026-12-05_B2634A_R415_STATUS.md`. **Last line, exactly one of:** `READY B2634A: <the first 40 hex of the MANIFEST sha256> | C-281 to C-288 by R414 | ticks 13, notes 10, new owed 331 to 339 | jira <created <key>; comments OXPD2-6 <id>, OXPD2-90 <id>, OXPD2-93 <id>, OXPD2-24 <id>, OXPD2-25 <id>|none>` | `RECORDS DRY RUN ONLY: BACKLOG and history probes, 1 create and 5 Jira bodies built, nothing written` | `HANDOVER B2634A: next <step> | done <steps>` | `STOPPED: NEEDS TUESDAY <one question>` | `WORKING: <step>, <time>` (interim; the time printed by `date` in the same command).

## STANDING LINES
No message to any human (no mail, no board post, no Jira text beyond the create and the five comments). Jira writes only as this kit's scope says. Never delete (quarantine). PRIOR-WORK CHECK as above. No HPSM item.

## THE LAUNCH (Tuesday's; the seat runs on Opus: the project's `CLAUDE.md` line 7 names the newest Opus for every agent on the project; the model id `claude-opus-5-5` is `models_latest.json` line 17; `fleet/specs/model-routing.md` line 18 carries the standing Opus override; launch only when no other OXPd records pane runs)
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-R415 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2634A_SEAT-R415_oxpd2-records-followon-backlog-history-jira.md'"`
(B2629A's form with this kit's path and pane name; NOT run by the drafter. Ports: none. No heavy slot. Sized at 30 to 50 minutes of one Opus seat; target READY = Step 0 + 75 minutes. **Seat id:** `ls tuesday/briefs | grep -c -i R415` printed 0 before this kit was written; control `R414` printed 3.)

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1 (Jira):** default WRITE: the create assigned to him and the five comments, the bodies R414 built (ANSWER-1's NONE was a ruling for R414's broken fence; ANSWER-3 owes them to this kit). Alternative NONE: no POST; item 335 says a ticket is owed; the history entry says so (the tool builds and proves both forms at Step 3, and reads the slot only at 4a).
- **Q2 (history: one entry or two):** default ONE entry for the whole pass, with a line (H-SPLIT) saying CLARIFICATIONS was written at 11:20 by the first seat, whose create its own fence refused before any request, and the rest by this follow-on. Why: R414 wrote no history line; the history holds one entry per records pass; two entries would put a pass's C-entries and its owed list under different headings with the first one citing items it did not write. Alternative: two entries (re-draft H-texts).
- **Q3 (order):** default jira, then BACK, then HIST (R414's order, kept): item 335 names the created key and the history line names the key and the five comment ids, so writing the records first would mean a second write of each file or a record that names no ticket. The cost: the five comments cite owed items 331 to 338 a few seconds before BACKLOG holds them (CLARIFICATIONS already cites 331 to 335). Alternative: BACK and HIST first under the NONE texts, then a later kit for Jira and its record lines.
- **Q4 (LIMIT-Q's text, item 339):** default the text above: named by its mechanism (gate B2633 m2), with R6's spelling rule refusing it so CI fails such a workflow and only the job reader alone misses it (gate m1, Tuesday's addendum), and the drafter's re-measurement (and the tool's at check). Why deferred names R6 as what holds it today, as item 336 names R6's byte rule. Alternative: re-word (re-draft BL-I9).
- **Q5 (Jira for item 339):** default none (no frozen comment names it; the five bodies are R414's and are not re-opened). Alternative: a sixth comment on OXPD2-24 (needs a new frozen text and a POST limit of seven).
- **Q6 (JIRA_EMAIL):** default held as SECRET by the fence (a person's address and half of the login; no text needs it). Alternative: token only.
- **Q7 (the dates):** default the owed list's Closed lines and notes say `the records pass of 2026-12-05` (R414's WRITE-DATE, fixed: the texts are R414's, and C-281 to C-288 cite that pass), and the history heading carries the date and time of the history write from `date`. Alternative: none sensible (another WRITE-DATE would make BACKLOG and CLARIFICATIONS name two passes).
- **Q8 (pull request 188 landed during drafting):** default this kit records nothing of that landing: item 336 is written open (R414's text; its sources were read before the landing) and its tick, gate B2633's findings and the landing's C-entry are the next records pass's; item 339 cites bc60ff07 and also the job reader at 06cfc211. Alternative: widen this kit to record 188 (a re-draft; delays the Jira ticket for his action).
- **Q9 (MPS gate B2632's four Minors):** not here (another project; the commission binds it). No alternative.
- **Q10 (a part-way Jira run):** default STOP and ask; the tool can resume (no second create) and `write BACK` can follow a recorded create, each only on Tuesday's ANSWER. Alternative: none.

## Stamp
Tuesday stamps; leave every slot as it stands. The unstamped copy reads 9 slot lines (the eight below and the READ-WHOLE line).
- STAMP (what Tuesday read whole and re-printed at source, and the clock): s409 (Tuesday, Opus 5.5) read this kit whole with the Read tool (485 lines) and the drafter report whole, at 13:16. Re-printed at source in the stamp action: CLARIFICATIONS 057202dbb55e, BACKLOG a45980a8b4e7, history ab3813706d88 (= the pins); tool S20 1c157fbd87a1 and scanner S21 5e766b28f9b9 equal; S1 (B2629A stamped) 2f0f7ac3d633 equal; <lane> absent; .tools b2634a/r415 0 (control b2629a-r414 1); Briefs B2634A/R415 0 (control B2629A 5); R414 lane ls -R 50; OXPd main 06cfc211b38c8382502b0045efb6e6af872fcd1d by gh GET, open PRs 0; env B2634A_ 0. Who-decided: decision_queue.sh show datasec-oxpd-panel-font-1205 = ruled a, ruled_ts 07:29:36, delivered into C-281 (matches the kit's authority line). The drafter's selftest and prototype runs are relayed, not re-run by Tuesday; the Step 1 selftest and Step 2 check are the seat's measurement.
- RULINGS-NEW (his OXPd board rows after 07:31:01 on 2026-12-05, at the stamp): Two OXPd rows of his after 07:31:01 (kam_rulings_today.sh, read this session): 11:50 datasec-oxpd-212-mailflow-e34-deviation-1205 = a (Accept as built, record it) and 11:51 datasec-oxpd-299-default-options-set-1205 = a (Use the README's set, provisional). NEITHER is this kit's: no text of yours records them; both go to the NEXT OXPd records pass, with PR 188's landing and the tick of owed item 336. Carry on; REFUSE 5 is answered by this line.
- QUESTIONS (Q1 to Q10: each default kept, or the re-draft it needs): Q1 to Q10: every default kept (Q1 WRITE, Q2 one entry, Q3 jira then BACK then HIST, Q4 the BL-I9 text as frozen, Q5 none, Q6 JIRA_EMAIL secret, Q7 WRITE-DATE 2026-12-05, Q8 PR 188 not recorded here, 336 written open, Q9 excluded, Q10 a part-way Jira run is a STOP and resumes only on Tuesday's ANSWER).
- JIRA (WRITE or NONE): WRITE
- RECORDS (HOLD or WRITE): WRITE
- MODEL-AND-LEVEL (the model id and level): claude-opus-5-5, level opus (BRIEF_SEAT_LEVEL=opus, as THE LAUNCH line)
- HARD-STOP (an absolute clock): 14:51 AEDT on 2026-12-05 (no write from 15 minutes before it, no Jira POST from 10 minutes before it)
- PANES (the panes at the stamp, printed): %0 tuesday;%1353 ;%1354 ; (tmux list-panes -a at the stamp; no OXPd pane)
READ-WHOLE-BY-TUESDAY: DONE 13:16 by s409 (Read tool, 485 lines, every line)
