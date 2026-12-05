STARTABLE: YES

# DRAFTER REPORT B2643 (seat X274: Mailflow new message outcome cells, gate B2641 m2, plus m1), for Tuesday s415

Drafter: read-only Agent-tool drafter (Opus 5.5). First `date` 15:54:54 AEDT, last `date` 16:13:59 AEDT, 2026-12-05.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2643_SEAT-X274_oxpd2-mailflow-send-outcome-cells.md`
(225 lines, 66312 bytes, 9 stamp slots left as four underscores, last line `READ-WHOLE-BY-TUESDAY: ____`).
Tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2643_tools/` (10 files).
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s415/b2643/`.

## BLUF
- **Cells added: 1 new cell (MC07, 5 rows) and 1 new row of the landed MC05 (`createnoid`), 6 test rows in all.** No fake change, no product behaviour change.
- **Mutant rows: 2**, the gate's own (`g2641_extra.json`) byte for byte: `mMalformedAsSent` -> MC05 + MC07, `mDefaultArmAsSent` -> MC07.
- **m1 is IN**, as one frozen `///` comment line (`MailflowRoutes.cs:13`, the word `read`). Check C2 of the kit's checks tool proves the product file changes by one removed and one added `///` line only.
- **Prototype, real runs (drive-local dotnet 10.0.404, scratch only, no lock):**
  - BASE: Server.Tests `Total: 589, Failed: 0`.
  - BASE plus the group: `0 Warning(s)`, `0 Error(s)`, `Total: 595, Errors: 0, Failed: 0`.
  - Both mutants built clean and turned exactly their expected rows red; both were undone equal True.
  - Reparsed with `mutants_c3.py`'s own red pattern: **2 of 2 MATCH**.
  - The paired green rows had no `[FAIL]` line under either mutant.
- The default arm (`_ =>`) takes only `DraftSpent`, which no request can reach. So MC07 reads the private `OutcomeOf` by reflection. Making it internal would be a product change, a STOP class under the commission (Q-D2).

## FACTS RE-MEASURED (instrument; control)
1. **BASE** = origin `main` `4d75e7a580eb43745c876828afac6d5aab1adb84`, one parent `6d8ff2ca`, committed 04:44:37Z.
   - Read by `gh api -X GET commits/main` at 15:55:04. PR 191 `merged_at` 2026-12-05T04:44:38Z (`pulls/191`).
   - Open pull requests 0.
   - `matching-refs/heads/b2643` 0 and `heads/b264` 0; control `heads/b26` 17 (16:05:32).
   - `.private` true, `.permissions.push` true.
2. **BASE's push run** 47480249230, attempt 1 of every job, read by `hosted3.py` (read mode, rc 0), last line `HOSTED 4d75e7a5...: PASS`:
   - linux and windows: `total: 5048` twice each, skipped 4 / 21, `failed: 0`.
   - GUARD 48 / 49 (oxpd1 46 / 47, by `grep -o -i` over the job logs).
   - `Ran 161`, `UNIT-TEST FLOOR: ran 161, floor 161`, `RULES: clean (1127 files)`.
   - The tarball holds 1127 files (`find -type f`) and 0 key paths (`tar -t | grep -c -i -E 'certificates|/keys/|\.key$|\.pem$'` -> 0).
   - **Step 8's arithmetic:** `--total 5054` (5048 + 6) `--rules 1127`.
3. **THE FILES** (`shasum -a 256`):
   - `MailflowRoutes.cs` 3dba6643... -> 8f7e903f... (371 -> 371 lines).
   - `PanelMailComposeCellTests.cs` 81cd8eb8... -> dede2ab0... (232 -> 273 lines).
   - Proto output equals the applied copy (`cmp`).
4. **Expected diff:** 103 lines, 46 added, 5 removed (`grep -c`, and a program over the diff for the added lines). sha c966c510...
5. **Counts** (`grep -c -E` indented, plus `labels.py`), BASE -> AFTER: `.cs` 37 -> 37, `[Fact` 116 -> 116, `[Theory` 102 -> 103, `[InlineData(` 454 -> 460, column-1 0 -> 0, labels 218 -> 219.
   - Control: `labels.py` at BASE equals the gate json's 212 labels plus the 6 that later landings added (FR09 to FR11, N29, S26, S27); none missing.
6. **Mutant OLD/NEW:** each OLD occurs once at BASE and once at AFTER, each NEW 0 times (`str.count`). OLD, NEW and path equal the gate's rows (program).
   - `mutants_c3.py --list` -> `LIST: 2 mutants, 1 suites, 219 cells`, rc 0.
7. **Checks tool** `checks_x274_b2643.py`:
   - `--control` -> `CONTROLS: 7 of 7 FIRED`.
   - Over the expected diff with the two `M` name-status rows and a sample message -> `CHECKS: 7 of 7 PASS`.
   - The first version crashed on an empty diff line (IndexError). It was fixed before these runs, and the hash in the kit is that of the fixed file (cbe0da31...).
8. **Edits program:** `proto` -> 8 `OLD-count 1` lines and `GROUP all: 8 edits in 2 files, 0 new files`, rc 0. A second `apply` on its output refused rc 1 at `EDIT E01 ... OLD-count 0`.
   - `rawcheck --control`: opener 2, close 0. `RAW-OPENERS TOTAL 0` over the two AFTER files.
9. **Scans over the 46 added lines:**
   - `words.py` -> `WORDS: clean (1 files)`; its control 13 of 13.
   - `gitleaks dir` 8.30.1 over copies of the two AFTER files -> `no leaks found`. A planted AWS-shaped pair -> `leaks found: 2`.
10. **Disjoint:** every kit that names either file belongs to a merged lane (PRs 164, 176, 183, 191; `merged_at` read) or names it as another lane's.
    - Lanes E and F (X270, X271) do not own `SV/Panel/**`.
    - The 299 drafter's scratch path list holds `MailflowRoutes.cs` only as one of its 1124 tree paths.
11. **Toolchain:** `<project>/.tools/dotnet/dotnet --version` 10.0.404; gitleaks 8.30.1.
    - `heavy-slots` holds `2\n` (`od -c`); no `wave1-heavy.lock.d*` folder (16:05:32).
    - `<project>/.tools` has 0 entries for `x274|b2643` (control `x26` 10); Briefs has 0 (control `x27` 9).
    - The local `<repo>` lacks BASE (`cat-file -e` rc 128; HEAD 6e2629bc).
12. **Seat id:** `X274` is a whole word in the commission only. One NexusAI sidecar (2026-11-19) holds a lower-case `x274` inside a measurement, not a seat. Control `X273` in 5 `.md` files.
13. **stamp_check:** `stamp_check.py <kit>` -> `173 claims, 173 measured, 0 not measured`, exit 0. Sidecar `<kit>.measured`: 117 lines by hand from runs, the rest `str.count` over named corpora or marked parser spans.

## WHAT RAN ON A PROTOTYPE (scratch only; `LC_ALL=C uptime` before each run, load1 0.82 to 14.13, never over 20)
- Restore: `CI=true dotnet restore <ST csproj> --locked-mode -p:NuGetAudit=false` on BASE and on AFTER, rc 0 both.
- Release build of the Server.Tests project, BASE and AFTER: `0 Warning(s)`, `0 Error(s)`.
- Server.Tests executable whole, `-noColor`:
  - BASE `Total: 589, Errors: 0, Failed: 0` (15:59:50 to 16:00:40).
  - AFTER `Total: 595, Errors: 0, Failed: 0` (16:00:54 to 16:01:46).
- Mutants (16:02:00 to 16:03:44): applied and undone by `mutants_c3.py apply`/`undo` in `<d>/keep`, each followed by a build and a whole run, through my runner `<d>/tools/proto_mutants.py`.
  - My runner's own red parser matched the assertion text and printed `0 of 2 MATCH`. This is the same trap the gate's runner fell into.
  - Reparsed with `mutants_c3.py`'s own pattern (`<d>/proto_mutants_reparse.out`, control: a planted `[FAIL]` line parses):
    - `mMalformedAsSent`: Total 595, Failed 2. Rows `MC05 (row: "createnoid")` and `MC07 (kind: MalformedDraft, told: NotSent)`. MATCH.
    - `mDefaultArmAsSent`: Total 595, Failed 1. Row `MC07 (kind: DraftSpent, told: MayHaveBeenSent)`. MATCH.
  - Each red ended at the outcome assertion, never at a control: MC05 at after-line 195 (the NotSent page) and MC07 at after-line 257 (`Assert.Equal(told, outcome)`), per the stack traces.
  - Paired green rows: `[FAIL]` count 0 for MC05 `send400` and `create403` and MC07 `SendRefusedDraftDeleted`/`Kept` under `mMalformedAsSent`, and for MC07 `SendOutcomeUnknown` and every MC05 row under `mDefaultArmAsSent`. Control: each expected row counts 1.

## NEVER RUN (by this drafter; the kit marks each)
- `mutants_c3.py run` (and so the exact last line `MUTANTS: 2 of 2 MATCH, 2 of 2 undone equal`), `heavy.py`, `clone.py`, `run_step.py`, `hosted3.py --wait`.
- The whole-solution build and run, the four publishes, `release_guard.py`, `unittest discover`, `repo_rules.py`, CodeQL.
- The checks tool on a real staged tree (it ran on the expected diff, which should match the staged diff line for line).
- The Server.Tests run on the seat's clone and under its heavy lock.

## D-DECISIONS (Tuesday's defaults in the kit)
- D1: MC05 row `createnoid` through the landed `CreateStatus = 201`. The fake's landed error body has no `id`, so it gives `MalformedDraft`. No fake change.
- D2: MC07 reads private `OutcomeOf` by reflection (5 rows). Its controls: the method is found and returns `MailSendOutcome`, and the enum has 5 values. It returns `Task.CompletedTask`, the `CellBoundTests.B01` form.
- D3: m1 is in, as one comment word.
- D4: the gate's two mutant rows.
- D5: paired green rows are read from the `[FAIL]` lines. `mutants_c3.py` counts a theory once, so a row-level green is read from the log.

## Q-QUESTIONS FOR TUESDAY (each with its default)
- Q-D1 (STOP-class): MC05 `createnoid` via `CreateStatus = 201`. Default yes; the alternative is a new fake setting in a shared file.
- Q-D2 (STOP-class): reflection on private `OutcomeOf`. Default yes. The alternative makes `OutcomeOf` internal, which is a product change and so a STOP under the commission.
  - Side effect: MC07's 5-value control turns red if a sixth `MailComposeFailure` kind is ever added. That is intended (a new kind becomes a visible decision), but it couples the cell to the enum.
- Q-D3 (STOP-class): m1 in as the comment word. Default yes; the alternative leaves it to the records pass.
- Q-D6 (gate): one gate on Opus. `model-routing.md:109` puts tests-only at tier 2; the project's model line says Opus. Alternative: G1.
- Q-D8: window READY at Step 0 + 150 (about 60 minutes of heavy work, DERIVED).

## CHAIN INPUTS (MEASURED LITERALS rule 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S1 to S8 | Tuesday's stamp |
| 1 | `<src>` and `heavy.py`; the origin; S2's numbers | the tools folder; Tuesday (S8); GitHub; the stamp |
| 2 | the files at BASE; edits program; expected diff; the VERDICT | Step 1's clone; `<src>`; BASE; briefs folder |
| 3 | restored, built BASE; edits program; mutants json; empty `keep-compile` | Steps 1, 2 |
| 4 | the tree after the group, compiled, compile rows undone | Step 3 |
| 5 | the green tree; `<lane>/keep` made empty in Step 5 | Step 4 |
| 6 | the green tree after the mutants; the expected diff | Steps 5, 1 |
| 7 | the staged tree; checks tool; `words.py`; `<lane>/msg.txt` | Steps 6, 1, a file written before 7 |
| 8 | the commit; `origin/main`; `hosted3.py`; S2's numbers | Steps 7, 1; the stamp |
No step needs a file a later step makes.

## UNMEASURED
- How Microsoft Graph really answers a create. The `201` with no `id` is the cell's assumption, as the class summary says.
- Whether the solution-wide build adds any analyzer warning beyond the Server.Tests project build (the prototype built that project only).
- The same "Every route answers" opening in `SharePointRoutes.cs:15` and `TeamsRoutes.cs:16`. Nobody has judged whether it is stale there; the kit carries it in FOR RECORDS only.

## OUTSIDE THE FENCES (disclosure)
- **Wrote one file the commission does not name:** `<kit>.measured`, the stamp_check sidecar beside the kit. DRAFTER_RULES' MEASURED LITERALS requires it, and `stamp_check.py` reads only that path. No other file was written outside the kit, the tools folder, this report and the scratch.
- The prototype's first dotnet run printed the SDK's first-use text, including "Installed an ASP.NET Core HTTPS development certificate". `DOTNET_CLI_HOME` was in scratch, and its sentinels are under `<d>/home/.dotnet`. A read-only `security find-certificate -a -c localhost` afterwards shows ONE localhost certificate, notBefore 2026-11-09, and `~/.aspnet/dev-certs/https` holds one file dated 2026-11-09. So no new keychain certificate was added today (MEASURED).
- Test runs wrote temporary keychain files under `<d>/tmp` (TMPDIR). Nothing was deleted.
- `<d>/main` got `obj/` and `bin/` folders from the BASE restore and build. Every hash and count here is per source file.
- No project write, no GitHub/Jira write, no mail, board, pane or launch. No `cd`. `4_Credentials/` was used only as `GH_CONFIG_DIR`. No lock folder was taken or touched.
