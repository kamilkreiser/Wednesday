STARTABLE: YES

# B2420C drafter report: lane C, seat X180, OXPd lane OL8 (the Graph layer, owed 186 and 201)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2420C_SEAT-X180_oxpd2-graph-cancel-and-put-resend.md` (sidecar `.measured` beside it: `stamp_check.py` printed `89 claims, 89 measured, 0 not measured`, rc 0; slot lines 9). Clocks by `date`: first `Wed  2 Dec 2026 06:43:32 AEDT`, last before this report `06:53:03 AEDT`. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s358/d2420C/` (`clone/` at main, `pred/` the PREDICTED tree, `work/make_files.py` and `.out`, `seat-tools/`).

## BLUF
- **Both owed items are still OPEN at the current main `3c9c112f` (PR 120); none ALREADY FIXED.** 186: `ThrowIfCancellationRequested` occurs 0 times in `src/Datasec.Suite.Graph` (control: 5 in `src/Datasec.Suite.Jobs`); nothing checks the caller's token before a send. 201: README Limits (`:32` to `:38`) still names only the DELETE-404 case. No Graph path changed since PR 78 (`git log 33e3598..HEAD` on both Graph folders: 0 lines).
- Kit: FROZEN files (not a seat-written design): two `cancellationToken.ThrowIfCancellationRequested();` lines in `GraphClient.cs` (top of `SendAttemptAsync`, so every send; top of `CallLoopAsync`, so no token is asked), doc sentences, two README Limits lines, one `GraphResend.cs` doc sentence; new `CancelledCallTests.cs` C01 to C04 (red at BASE, PREDICTED); 2 mutants. Opus, ONE G2 gate (as commissioned), round 1 of 2.
- **The addendum is applied:** `-p:NuGetAudit=false` beside `CI=true` and `--locked-mode` on every restore, build and publish (HEAVY change (b), Steps 1 and 6); a restore error that is not NU1900 stays a STOP. `mutants_c3.py run` already passes it to its builds (its source line 121).

## ALREADY FIXED
None. (Owed 186 and 201 both read `[ ]` at `BACKLOG.md:1403` and `:1515`, and the code and README at `3c9c112f` still show both.)

## Facts re-measured (instrument)
- Origin: `gh api -X GET commits/main` -> `3c9c112f376ed9843845d6f4d4cdd87b326473bb` (06:43:53); open PRs 0; `matching-refs/heads/b2420` 0 (control `heads/b2` 82); `.private` true, `.permissions.push` true.
- BASE hosted: RELAYED from Tuesday's `fleet/state/s357/main_3c9c112f/hosted3.out` (PASS, total 3967 both legs, succeeded 3963/3946, rules 972, unit 121). Head PREDICTED 3971, rules 973.
- Graph executable BASE `Total: 231`: RELAYED from seat X117's STATUS line 103 (PR 78 head) plus 0 Graph changes since. The census cannot give it (7 `[MemberData]` theories).
- Frozen files built by program from `git archive 3c9c112f`, each edit asserted to match exactly once; BASE and frozen sha256 printed into the kit. numstat on the PREDICTED tree: GraphClient `6 1`, GraphResend `1 1`, README `7 0`; test file 88 lines.
- `mutants_c3.py --list` -> `LIST: 2 mutants, 1 suites, 4 cells`. Both rows `apply` and `undo` (`equal True`) on the PREDICTED tree; a repeated apply refused.
- Name, host and hex scan of the four frozen files (underscore-aware): ids 0, hosts 0, 64-hex 0, sleep/delay 0; control `_B2420_X180_` fired 2.
- New fact for records: owed 201 says no landed caller sends a PUT or DELETE through the layer. That is now half stale: `MailComposer.cs:200` sends a DELETE (its README `:117` reads a second-send 404 as a failed delete). There is still no PUT caller.
- Owed 180's record carries the same cancelled-token note. The kit's FOR RECORDS says this lane closes it.
- Toolchain `<project>/.tools/dotnet/dotnet --version` -> `10.0.404`; `heavy-slots` `2\n`.

## Chain inputs (each made by an earlier step or present at BASE)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1-S8 | Tuesday's stamp |
| 1 | `<src>` (5 tools, json, `files/`), `heavy.py` (S8), origin, S2 | drafter scratch; Tuesday; GitHub |
| 2 | BASE files; `files/` | Step 1 clone; `<lane>/gate` |
| 3 | restored and built BASE; the test file | Step 1; `gate/files` |
| 4 | three product files; `mutants_x180.json` | `gate` |
| 5 | compiled tree, mutants undone | Step 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree, `words.py`, message file | Steps 6, 1, a file written before 7 |
| 8 | commit, `origin/main`, `hosted3.py` | Steps 7, 1 |

## D-decisions (drafter's)
- D-a: freeze the code instead of describing it. The change is 8 lines; freezing removes design drift, and the BASE sha256 check makes a moved file a STOP.
- D-b: two checks, not one. A single check at the call start would leave C02 (401 then refresh), C03 (next page) and C04 (416 then status read) still sending once more. None of those paths has a wait, and `RecordingDelay` only throws during waits.
- D-c: 201 changes text only. The landed `ResendTests.S01` row `PUT, 429, true` (`:15`) and `S02` row `PUT, Never, 429, false` (`:33`) already pin the behaviour, so there is no mutant.
- D-d: red first with only the test file on BASE. A C02, C03 or C04 that is green at BASE is a STOP, so the run itself measures the relayed `HttpClient` behaviour.

## Q-questions for Tuesday (defaults in the kit)
- Q-C1 check placement (default: both). Q-C2 PUT default unchanged (default: README line only). Q-C3 no BACKLOG tick by the seat; a records seat closes 186, 201 and narrows 180 (default). Q5 Opus, G2, round 1 of 2. Q6 names and window: READY at Step 0 + 180, may run beside X176 to X179.

## UNMEASURED / NOT RUN
- **The frozen C# was not compiled by the drafter.** Kit Step 4's compile-first makes a compile error a STOP. `TreatWarningsAsErrors` is true (`Directory.Build.props`), so an analyzer warning also stops.
- What .NET's `HttpClient` does with an already-cancelled token before its handler: RELAYED from the PR 70 review probe, UNMEASURED here. C01 is red at BASE either way (it asserts `Gets` 0 too). If `HttpClient` checks the token, C02, C03 and C04 could be green at BASE, and the kit STOPs.
- No build, test, mutant `run`, `heavy.py`, `hosted3.py`, lock or commit.
- Ports: none needed. No port scan was run, since the lane binds nothing.

## Outside-the-fences disclosure
- Read-only on GitHub (`gh api -X GET` under OXPd's `GH_CONFIG_DIR`, and one `git clone` over https into the scratch folder via `gh auth git-credential`). Read `BACKLOG.md`, `CLAUDE.md` and Briefs STATUS files of the project, with non-recursive globs only.
- No recursive search under any project folder. `git grep` ran inside the scratch clone only.
- Not read: `Source_Documents/`, `3_Access_Keys/`, `4_Credentials/` beyond `GH_CONFIG_DIR`.
- Wrote only in scratch, plus the kit, its sidecar (`--init`, then filled) and this report. No Jira, mail, board or ref write.
- One Bash call was refused by the no-cd hook (a stray `cd`); it was re-issued without it, and nothing ran.
