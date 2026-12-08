STARTABLE: A (B2836A, X371, O1) YES; B (B2836B, X372, O2) YES; C (B2836C, X373, O3) YES; D (B2836D, X374, O4) YES (optional, run last); E (B2836E, C119, C1) NO: it needs a word first. Kits A-D can start after Tuesday's Stamp. Kit E is drafted gated: slot WORDS-169 must quote an approval of its one line, and item 2 is OUT under the product owner's 2026-11-16 ruling. Drafter B2836, Tue 2026-12-08, about 22:44 to 23:01 AEDT.

## BLUF
Five kits from SWEEP-2240. `stamp_check.py` exits 0 on all five (36, 21, 24, 20 and 24 claims measured). Mains have not moved since the sweep (GET 22:44 and 23:00): OXPd `36cfa7e3` (open PR: 242 only) and Composer `132e461f` (0 open). The OXPd hosted run at 36cfa7e3 was re-read by the drafter: `hosted3.py ... --total 5858 --rules 1169 ...` printed `HOSTED 36cfa7e3...: PASS` (push run 48042218740, all four jobs success; `scratchpad/d2836/hosted_main.out`).
**The sweep's premise for C1 is wrong.** It says no new word is needed, but the Composer records say otherwise. CLARIFICATIONS C-151 (`:2838`, Forbids `:2846`) records the product owner's ruling of 2026-11-16: no edit of the 0022 section's words "before a corrected command is measured and its wording approved". C-144's Forbids (`:2733`) says the line 169 grammar fix "needs approved wording". Jira PCOMP-128 comment 41275 (read by GET) says the same. Kit E therefore drops item 2 and holds item 5 behind slot WORDS-169.

## Per kit
| Kit | Path (bytes) | Owned | Gate | Model | Hosted |
|---|---|---|---|---|---|
| A X371 O1 (404, 408 README side, 412, 414, 416, 310 sentence) | `2026-12-08_B2836A_SEAT-X371_oxpd2-o1-readme-sentences.md` (10788) | M `src/Datasec.Suite.Server/README.md`, M `src/Datasec.Suite.Onboarding/README.md` | G2 docs | Opus (Q1) | S2 + 0 |
| B X372 O2 (409) | `..._B2836B_SEAT-X372_oxpd2-o2-phone-entry-starts-cell.md` (10467) | M `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs` | **G1**: the who-else question is answered (any network caller can post a serial and a key of its choosing; cell C20 pins that it cannot spend the device's starts) | Opus, row C3 `model-routing.md:93` | S2 + 1 |
| C X373 O3 (310 rows, 2005 cell, summary) | `..._B2836C_SEAT-X373_oxpd2-o3-secret-put-value-shape-cells.md` (10972) | M `tests/.../Oxpd1OnboardAgentVerbTests.cs`, M `src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs` (`///` only) | **G1** secret handling | Opus, row C3 | S2 + 6 |
| D X374 O4 (417) | `..._B2836D_SEAT-X374_oxpd2-o4-k17-leak-row.md` (10756) | M `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ClientTests.cs` | G2 tests; the mutant lives in the clone only | Opus (Q1) | S2 + 1 |
| E C119 C1 (PCOMP-128 item 5 only) | `..._B2836E_SEAT-C119_composer-pcomp128-deploy-md-words.md` (9943) | M `DEPLOY.md` (one line, `1 1`) | G2 docs; DOCUMENT ONLY: no deploy, no content release, no CONTENT_HASH | Sonnet, row C2 `:92`, `claude-sonnet-5-5` (`models_latest.json:23`) | none (Composer runs CodeQL only on push) |
- **Read lists** are named by range in each kit, about 45 to 70 KB each (DERIVED from file sizes, not summed by program). All are well under 250 KB.
- **Seat numbers.** File names in `tuesday/briefs/`: the highest `SEAT-X` is X370 (B2830D), so X371 to X374 are mine. A content grep for X371-X379 hit only the commission. The highest `SEAT-C` is C118 (B2529B). C119 appears only as range text in B2303's report, so C119 is mine.
- **READY lines.** `READY B2836<L>-X37N: <sha40>` and `READY B2836E: <sha40>` match the `status_watch.sh:56` marker `"READY B"[0-9]*`. A bash `case` test printed MATCH for both, and for the HANDOVER form.
- **Stamp slots.** A-D have 7 slots plus READ-WHOLE (8 runs of four underscores). E has 6 plus READ-WHOLE (7).
- **Size.** A-D are 0.5 to 1.0 KB over 10 KB after two trimming passes. That is about the size of the B2830 kits Tuesday stamped tonight (10.2-10.7 KB). Further cuts would drop required standing lines (247/204, launch, chain).

## Premises re-measured (GET at 36cfa7e3 and 132e461f, lines by `grep -n`)
- O1: every cited line holds as the sweep printed: `SR:468`, `:271`, `:680`, `:719`, `:724`, plus `:684`, `:709`-`:710` and `:270`. Two counts are 0 with controls that fire: `hand-placed` (control `hand`: 70 and 2) and `ScanOptionRoutes|PanelJobDraft|PanelDeviceOptions` (control `ScanResultRoutes`: 2). `ScanRoutes.cs:164-165, 176`, `SecretStorePanelKeyStore.cs:69`, `PanelSignIn.cs:298` and the verb's `:79` and `:85` all hold.
- O2: `PanelPhoneSignIn.cs:456` (ProvesDevice), `:481` (TryTake) and `:728` (the bound). SO21 is at `:533`, C12 at `:428`, C13 at `:464` (wrong-panelkey row `:471`). No `C20_` cell exists (control `C19_` 1).
- O3: one sweep UNMEASURED is now answered. `Version200508` is on 0 lines of the test file (control `Version200408` 1), so no cell asserts the 2005 mapping and the 2005 cell is owed. OV08 writes rows through `Encoding.ASCII.GetBytes`, so the new byte rows need raw bytes (kit Rule 1).
- O4 (DERIVED): no mutant that copies children INTO the masked element can make `:561` fire first. The checks at `:555`-`:558` fire before it. The kit adds a row with a non-deny-listed child that is not named `id` (`pin`: 0 of 34 stems hit; control `networkcredentials` hits `credential`). It also adds a mutant that hoists the masked element's children out as siblings, which leaves `:555`-`:559` true for that row.
- C1: the `DEPLOY.md:169` phrase occurs once. The b778 test's stale text (`:1943`) does not occur in the new line. Both CONTENT_HASH blobs (23cd95f5 / 09d597c6, values 5db37614... / 5679855b...) were read, with a 404 control.

## Partition (by program)
`scratchpad/d2836/partition2836.py` checks the five new sets against X359 (B2821A), X360 (B2821B), X361 (B2821C), X366 (B2829A), X367-X370 (B2830A-D), N226 (B2831A, its OWNS block), PR 242's files (GET, equal to d2830's copy), and each other. It printed `PARTITION: 0 shared paths` (rc 0), both at 22:5x and finally at 23:00. Control: planting `src/Datasec.Suite.Server/README.md` into X370's set FIRED (`X370 vs X371: shared paths 1`, rc 1).
Shared test project, a heavy neighbour and not a conflict: B and C share `Datasec.Suite.Server.Tests` with X367, X368 and each other. O1 and O3 share no file. Each kit's frozen 310 sentence names the same exception (secret-put prints the stored name, which may hold a serial). O1 is told to leave `OR:118` (K6) alone because X367 changes K6's behaviour.

## D-decisions (the drafter's)
- **D1 Model.** O1 and O4 are on Opus against the commission's Sonnet. `OXPd_2/CLAUDE.md:7` holds the product owner's word that every agent on the project runs on the newest Opus. This is Q1 in each kit; the default is Opus.
- **D2 Composer form.** Kit E uses the shape of B2830A, not the newest Composer kit by `ls -t`. That kit is R433/B2724D, a 55 KB records kit. Kit E carries the Composer specifics from B2303A/C111 (clone, deploy-key transport, identity slot, heavy lock, docker cp) and names B1569 (PR 129, the same file) as its recipe.
- **D3 Kit-tools.** No kit-tools folder was written, per "kits and a report, nothing else". Each kit copies four or five pinned tools READ-ONLY from `fleet/state/s487/d2830/kit-tools-a/`. sha256 at drafting:
  - clone `6dc83945...`
  - heavy `df9add82...`
  - hosted3 `969fe376...`
  - mutants_c3 `08e43be7...`
  - words `1863886b...`

  The seat writes its own owned list and commit message from the kit's text, at Step 1.
- **D4 O3 scope.** O3 drops the folder and link rows (Q1). A link needs a privilege on the Windows leg, and the owed words name only the bound, the bytes and the word.

## Questions for Tuesday (defaults; which need Kam)
- **E-Q1 needs Kam unless Tuesday rules otherwise.** WORDS-169 defaults to HOLD. Option (a): a card asking the product owner to approve the line `- **Roll forward** is as above (...)`. Option (b): Tuesday rules a grammar line coordinator-approvable, as PR 129's measurement prose was (C-149). Item 2 stays with C-151's corrected-command pass, which needs a throwaway-database measurement first.
- **A, D Q1:** model; default Opus.
- **A Q2:** no routes-table row; default (a).
- **B Q1:** `StartsPerCaller + 1` wrong keys. **B Q2:** no malformed row. **B Q3:** a mutant compile error is a STOP question.
- **C Q1:** no link or folder row. **C Q2:** OV11 uses OV02's run. **C Q3:** no non-ASCII-only mutant.
- **D Q2:** do not re-run mChildCopy. **D Q3:** child name `pin`.
- No OXPd question needs Kam.

## Step inputs (MEASURED LITERALS rule 4)
- Step 1 makes the lane, the gate copies (from `<src>`, which exists), the owned list and the commit message (from the kit's text), and the clone at S2.
- Tests and changes use BASE files plus cells written in the same or an earlier step.
- The mutant JSON is written by the seat before its run.
- hosted3 needs the chain step's rules count, which comes from an earlier step.
- E's Step 3 needs Step 1's clone; Step 4 needs the edited tree from Step 3.
- No step needs a later step's file.

## NEVER RUN / UNMEASURED
- Nothing was built, tested or compiled in OXPd or Composer (no lock was held). Every NEW mutant text is uncompiled: mSpendBeforeProof (its `held!` and `Starts`), mChildHoist, and C's five. Each kit tells the seat to compile it once and to STOP on an error.
- Not run: the K17 first-failure prediction for `unlisted-child`, OV11 through OV02's run, and whether any OXPd test reads the README text (A's chain runs the whole solution).
- The full list of Composer `DEPLOY.md` readers. The local checkout lacks 132e461f; three readers were read by GET, and the seat lists them all.
- Jira: PCOMP-128 was read by GET through the project's own `jira_get.py` (the token stayed in-process). No OXPD2 key was read; the sweep and BACKLOG are the sources.
- Panes were not read: no `tmux` or cockpit status. Kam's decision store was not read.

## Outside the fences
None. Writes:
- `tuesday/briefs/`: the five kits, five `.measured` sidecars and this report.
- The session scratchpad `/private/tmp/claude-501/s/775983919473/scratchpad/d2836/`: GET copies, the partition program and its outputs, hosted logs, fill maps. The first-pass sidecar skeletons were moved there into `quarantine_init/`, not deleted.

No `cd`, no credential file opened (each GH_CONFIG_DIR was passed as a variable only), no Jira, board, card, mail or repository write. All git and gh calls were GET or read-only.
