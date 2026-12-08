STARTABLE: A (B2854A, X376, P1) YES; B (B2854B, X377, P2) YES once S4 quotes the WORDS (Tuesday's rule on the new owed line, per the sweep; not a word from Kam); C (B2854C, X378, P3) YES; D (B2854D, X379, P4) YES (S4 rules the rows; default given). All four start after Tuesday's Stamp. Drafter B2854, Wed 2026-12-09, about 01:13 to 01:24 AEDT.

## BLUF
Four kits from SWEEP-0110, lanes P1 to P4. `stamp_check.py` exits 0 on all four (39, 30, 29 and 35 claims measured).
OXPd main by GET is `6c27f4ea28d0411f552fae1ad0cb5fedfd42a2b3` (PR 255 landed), read at 01:13 and again at 01:23; it did not move. Open PRs are 253 and 256 only. Compare f4748798...6c27f4ea by GET shows 3 files (Oxpd1OnboardAgentVerb.cs, its tests, and PanelPhoneSignInCellTests.cs). None is a lane file except P4's, which landed in #254 and is read at main.
Hosted at main: `hosted3.py 6c27f4ea... --wait --total 5909 --rules 1172 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` printed `HOSTED 6c27f4ea...: PASS` (push run 48078520732, total 5909 on both legs, `RULES: clean (1172 files)`, GUARD 48/49; log `scratchpad/d2854/hosted_main.out`).

## Per kit
| Kit | Path (bytes) | Owned | Gate | Model | Hosted |
|---|---|---|---|---|---|
| A X376 P1 | `2026-12-09_B2854A_SEAT-X376_oxpd2-p1-unknown-end-cells.md` (12131) | M `tests/Datasec.Suite.Onboarding.Tests/PanelKeyEnrolmentTests.cs` | G2 tests | Opus by `OXPd_2/CLAUDE.md:7` (row C2 `:92` says Sonnet: Q1) | S2 + 2 |
| B X377 P2 | `..._B2854B_SEAT-X377_oxpd2-p2-owed-line-not-written.md` (12489) | M `src/Datasec.Suite.Server/Oxpd1/Oxpd1EnrolPanelKeyVerb.cs`, M `tests/.../Oxpd1EnrolPanelKeyVerbTests.cs` | **G1** (operator text on a secret verb; who-else: none, no route, no new input) | Opus, row C3 `:93` | S2 + 2 |
| C X378 P3 | `..._B2854C_SEAT-X378_oxpd2-p3-r12-asserts-its-premise.md` (11204) | M `tests/Datasec.Suite.Lab.Tests/Print/PrintTests.cs` | G2 tests, load-sensitive | Opus by CLAUDE.md:7 (Q1) | S2 + 0 |
| D X379 P4 | `..._B2854D_SEAT-X379_oxpd2-p4-phone-entry-other-wrong-keys.md` (12600) | M `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs` | **G1** (who-else answered: any caller of `POST /panel/entry/phone`) | Opus, row C3 | S2 + rows (4 default) |
- **Model ids:** `claude-opus-5-5` (`models_latest.json:37`). The launch lines carry `BRIEF_SEAT_LEVEL=opus`.
- **Read lists** were summed by program over the ranges at 6c27f4ea (`scratchpad/d2854/readsum.py`): 36631, 38206, 26924 and 36605 bytes, plus the kit (11-13 KB). All are well under 250 KB. Each kit carries a step budget of Steps 1-6 in one window and a 70/75% band.
- **Seat numbers:** the highest `SEAT-X` file name in `tuesday/briefs/` is X375. A content grep for X376-X383 hit only the commission and the B2836 report's range text. So X376-X379 are mine and X380-X383 are B2855's.
- **READY lines:** a bash `case` test of `READY B2854A-X376: <sha40>` and of the HANDOVER form against `status_watch.sh:56` (`"READY B"[0-9]*`, `"HANDOVER B"[0-9]*`) printed MATCH.
- **Stamp:** each kit has 7 slots plus READ-WHOLE, 8 runs of four underscores, and its last line is `READ-WHOLE-BY-TUESDAY: ____`.
- **Size: all four are over the 10 KB form** (11.2-12.6 KB). B2836's kits were 10.5-10.8 pre-stamp. The extra is the tonight-lessons content (census lines, `-U0` counts, `-P` notes, the hosted line), plus B's frozen three-line edit and D's mutant text. One joining pass cut only about 150 bytes each. Tuesday may trim.

## Premises re-measured (GET raw at 6c27f4ea; lines by grep -n / python)
- **P1** holds. `ON:282` (Delete arm) and `:294` carry the same return text twice, so mutant mDeleteRecordAsCurrent's OLD is the 5-line block `:278-282` (str.count 1). `:269` is unique. `current` is set at `:222`. PE12's `rotate` line is `PT:282` (the sweep said :281, which is PE12's `{`). Rows are at `:277-279`.
- **P2** holds. The owed line is at `VB:174`. `PanelKeyButtonState.NotWritten` is on 0 lines of VB (control `run.Outcome` 2). `both stay valid` has 3 hits in the tree: VB:174, VT:279 and VT:338 (EK05 and EK07, which keep today's line). The ThrowingStore `Delete` line is VT:500.
- **P3** holds. The WriteLine is at `PT:196` and the asserts at `:197-199`. The stub's delay is at `PrintStub.cs:137-139`, and `SendTimeout = options.Timeout` at `PrintCommand.cs:233` (count 1).
- **P4** holds. `CT:23` reads "(C01 to C19, PD01 to PD04)", C20 is at :650 and its form at :656, and C13's rows are at :460-461. I re-read the product lines the sweep had NOT re-read at af87ff32: `PanelPhoneSignIn.cs:456` ProvesDevice, `:461-463` StoreFailed, `:467` 400, `:481` TryTake, `:728` bound. Also read: `PanelRoutes.cs:809-810` (`One` gives null unless the name holds exactly one value) and `PanelSignIn.cs:288` (NotProven before any store read for a key that is not 43 base64url characters).
- **Free names** (`git grep -n -P`, x375 clone at f4748798; the lane files are unchanged to main except CT, which was checked by python on the GET copy): `\bPE14_` none (control `\bPE13_` :306); `\bEK09_` none (control `\bEK08_` :352); `\bC21_` none (control `\bC20_` :650); `atReturn` none in Lab tests (control `plantedRecordDelay: TimeSpan` :194).
- **Lesson applied:** `git grep -c -E 'PanelPhoneSignIn\b'` on CT printed nothing (rc 1) while `-P` printed 8. This git's `-E` has no `\b`, and kit D says so.

## Partition (by program)
`scratchpad/d2854/partition2854.py` checks the four sets against PR 253 and PR 256 files (GET) and against the sweep's P5, P6, P7 and R paths (EntraTests.cs, TeamsMessageTests.cs, ScrubOrderTests.cs, BACKLOG.md and Oxpd1OnboardAgentVerb.cs). It printed `PARTITION: 0 shared paths`, rc 0.
- B2855's kits did NOT exist at my end (01:23 ls: none), so the sweep's lane paths stood in for them.
- Control: planting PrintTests.cs into PR 256's set FIRED (`X378 vs PR256: shared paths 1`, rc 1).
- Shared test projects are heavy neighbours, not conflicts. B and D share Server.Tests. A's census runs the Server suite under its mutants.

## D-decisions
- **D1 Kill census:** every kit names the test projects that reach each mutated line, measured by git grep at f4748798.
  - A: Onboarding + Server; its mutants are run on the Server suite too, via apply/undo, with Failed 0 PREDICTED.
  - B: VT only.
  - C: PrintTests + ProbeTests, both Lab. The Jobs tests name PrintJobSender, not PrintCommand.
  - D: CT only.
- **D2 Discriminating mutants:** D's mSpendShapeless spends only on a missing, empty or doubled key, so C20 and the `wrong-panelkey` row stay green while three C21 rows red. That answers X372 F2's gap. C's mSendOutlastsRecord is also run at BASE, where R12 stays green: that shows the gap.
- **D3 B's edit is frozen** except the WORDS, which come from S4. REFUSE AT ONCE fires if S4 holds no single ASCII line.
- **D4 Tools:** copied READ-ONLY from `fleet/state/s487/d2830/kit-tools-a/`. The sha256 values are unchanged from B2836's S6 (clone 6dc83945, heavy df9add82, hosted3 969fe376, mutants_c3 08e43be7, words 1863886b); I re-hashed them at 01:1x.

## Questions for Tuesday (defaults; none needs Kam)
- **B Q1 WORDS** (needed before launch): default (a) `the device refused the new key and the key was not kept; the record still holds its hash, which no key can match, until the record is put right`. This is true for all three NotWritten ends: norestore, nodelete, and P1's configured-hash delete. B Q2: EK07's Written end keeps today's line. B Q3: an added outcome value means STOP.
- **A Q1, C Q1:** model; default Opus. A Q2: a new PE14 theory, not PE12 rows.
- **C Q2:** an R12 red under load means STOP (the sweep's rule). C Q3: `Assert.Equal(0, atReturn)`.
- **D Q1 rows:** default no-, empty- and duplicate-panelkey (two copies of the RIGHT key) plus C20's form at the longer count; (b) adds a malformed row. **D Q2:** `2 * StartsPerCaller + 1` wrong posts per row, which also covers F1's "spend from the 8th wrong key on" for these shapes. Each kit's Q3: a compile error means STOP.
- **For the records lane (B2855 R):** once B lands, the verbs' summary fix (R-a, `Oxpd1OnboardAgentVerb.cs:20-22`) should allow for two owed wordings.

## Step inputs (MEASURED LITERALS rule 4)
- Step 1 makes the lane, the tool copies (from `<src>`, which exists), the owned list, the message and the clone at S2.
- Step 2 edits BASE files.
- Step 3's JSON is written by the seat before its run. Its OLD texts exist at BASE (A, C, D) or after Rule 1 (B: `run.Button == PanelKeyButtonState.NotWritten` is written in Step 2).
- Step 6's hosted count needs Step 4's rules count.
- No step needs a later step's file.

## NEVER RUN / UNMEASURED
- Nothing was built, tested or compiled in OXPd (no lock was held). Uncompiled texts: every mutant NEW text (A's two, B's, C's and D's `default:` section), B's frozen three lines and its `throw` expression, and C's three lines.
- All red/green predictions are PREDICTED:
  - PE14's rows' run records.
  - EK09's exact lines.
  - R12 reading 0 at return, and R12 under load.
  - C21's per-row reds under mSpendShapeless.
- `PanelRoutes.cs`, `PanelSignIn.cs` and `PrintStub.cs` were read at f4748798 or by GET at 6c27f4ea; they are not lane files.
- Panes were not read, and no Jira was read. BACKLOG.md was not read (the lanes cite review findings, not items).

## Outside the fences
None. Writes:
- In `tuesday/briefs/`: the four kits, four `.measured` sidecars and this report.
- In the session scratchpad `d2854/`: GET copies, readsum.py, partition2854.py, the hosted logs, and pre-join copies of the kits (kept, not deleted).

No `cd`, no credential file opened (GH_CONFIG_DIR was passed as a variable only), and no repo, Jira, board or mail write. Every git call was read-only (`--no-optional-locks` grep/show/cat-file/ls-tree in the x375 clone).
