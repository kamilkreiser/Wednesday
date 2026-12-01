From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is commission B2398: ONE test-only follow-up to the landed Server cell P24.** Every file, folder and branch of yours carries `X169`, `x169` or `b2398-x169`; any `.tools/b*` folder, branch, STATUS or `owner.txt` without it is NOT yours: read it as a claim only, never write it, never break its lock. Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number this kit expects your run to print, never run by anyone in your setting. Drafted 2026-12-01 by a read-only drafter (Opus) for Tuesday s355 (commission B2398); the drafter's last `date` before writing printed `Tue  1 Dec 2026 22:36:15 AEDT`. **A TEST-ONLY lane: one commit on a NEW branch `b2398/x169-p24-wait-for-scan-forgotten` cut from `main` (BASE, Stamp S2), replacing ONE landed test file whole (`tests/Datasec.Suite.Server.Tests/PanelCellTests.cs`, 6 inserted lines, 0 removed, all inside P24). No `src/` file, no csproj, no lock file changes.** **BASE is PREDICTED:** `main` `300c825abcbd34640adb65365094582ae95918e7` (PRs 107 to 111 landed), read by `gh api -X GET commits/main` at drafting (MEASURED; open pull requests 1: number 112, the Teams lane, 3 files, none a Server path); Stamp S2 re-prints it.

## BLUF
1. **The race (RELAYED from gate B2394, answer 4; re-read by the drafter at BASE):** on an aborted upload the library's failure path wipes the job's folder (`src/Datasec.Suite.Jobs/ScanReceiver.cs:284`, inside `Fail`) BEFORE the route's `finally` forgets the scan (`src/Datasec.Suite.Server/Panel/ScanRoutes.cs:112`, `scans.Remove(scanId)`). P24 waits only for the folder (`PanelCellTests.cs:743` at BASE), so a second scan POST that lands between the two meets the session's still-held scan in `PanelScans.TryOpen` (`ScanRoutes.cs:329-331`, `Busy`) and the panel answers 409 (`PanelRoutes.cs:331-334`). Hosted linux printed exactly that twice tonight (`Expected: SeeOther` / `Actual:   Conflict` at `PanelCellTests.cs:745`: main `27dc6b2d`, 456 ms, and pull request 112's own check, 719 ms; RELAYED from the saved logs, re-read by the drafter).
2. **The fix (FROZEN, test-only):** after the folder wait, P24 waits, with its own bound (`WithinAsync`: a 50 ms poll for at most 20 s, `PanelCellTests.cs:968-977` at BASE), until `PanelScans.TryFind(<the first scan id>)` is false; only then it posts the second scan. A control before the abort asserts the scan IS held, so the new wait cannot pass vacuously. Every member it uses is one the test project already reaches: `rig.App.Services.GetRequiredService<PanelScans>().TryFind(...)` is used by P25, P26 and a later cell at BASE (`PanelCellTests.cs:764`, `:794`, `:924`; `InternalsVisibleTo` `Datasec.Suite.Server.Tests` at `src/Datasec.Suite.Server/Datasec.Suite.Server.csproj:20`), and the scan id is `destination.AbsolutePath.Split('/')[3]` as P26 takes it (`:788`). **No product change, no sleep, no retry: so the commission's `STARTABLE: NO` branch (a product seam) is not needed.**
3. **The red proof is FORCED and deterministic (PREDICTED; the drafter ran the tool on a rig, not dotnet):** `p24_proof.py` builds the Server tests and runs P24 ALONE (`-method <full name>`, `Total: 1` required) under three frozen rows: (a) `mFinallyLate` (a 3 s `await Task.Delay` before the route's `scans.Remove`) with the new wait: P24 **PASS**; (b) `mFinallyLateOldWait` (the same delay AND the new wait removed, i.e. BASE's wait only): P24 **FAIL** with `Expected: SeeOther` and `Actual: Conflict`, the hosted failure made certain; (c) `mNeverForgets` (the route never forgets): P24 **FAIL** with `the aborted scan is forgotten: not within 20 s`, so the new wait reads the forget and is bounded. Last line `PROOF: 3 of 3 MATCH, 3 of 3 undone equal`.
4. **Predicted hosted head:** every number equal to BASE's (`total: 3881` both legs, `succeeded: 3877` linux and `3860` windows, `RULES: clean (965 files)`, guards 38 and 39, unit 121, floor 121; RELAYED from Tuesday's `hosted3.py` of `300c825a`, `HOSTED 300c825a...: PASS`): no cell added, no file added (DERIVED).

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY** (stale; read the origin). **Your clone: `<project>/.tools/b2398-x169/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`, branch `b2398/x169-p24-wait-for-scan-forgotten` cut at Step 1. Lane folder `<project>/.tools/b2398-x169` (`<lane>`; absent at drafting: a listing of `<project>/.tools/` held 0 names with `x169`, MEASURED). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2398/seat-tools/` (READ and COPY only). **Port block: none of its own** (the Server rigs bind `127.0.0.1:0`, as kit B2388A's S6 states, RELAYED).

**You do NOT** open, comment on or merge a pull request; push any ref but `b2398/x169-p24-wait-for-scan-forgotten`; push to `main`; force-push (no `--force`, no +, no `--force-with-lease`); amend, reset or rebase a PUSHED commit; change a repository or organisation setting; call Jira; write any file of `<repo>` or of any `<project>/.tools/b*/**` but `<lane>`; write `heavy-slots` or a lock folder but through the runner; change ANY path outside THE OWNED PATHS; write any byte of the frozen file by hand (only `p24_lane.py` writes it; only `p24_proof.py` edits `ScanRoutes.cs` or the test file for a proof row and undoes it); change any `src/**` file in a commit; change a csproj, a `packages.lock.json` (seat X166 owns the two Server locks), `PanelFakes.cs` or any other test file; add a package, a `ProjectReference` or a project; touch `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/**` or `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/**` (seat X166), `contracts/**`, the slnx, the props, `.github/**`, `build/**`, `packaging/**`, `deploy/**`; connect to any printer, device, tenant or host; read anything under `Source_Documents/`, any key folder, the NAS library, `<project>/4_Credentials/.env` or a sibling project; write the project's records; message a human. **No az, no docker, no ssh** beyond what `git` runs for the origin. **No HTTP to any host**, but `gh api -X GET` under the project `GH_CONFIG_DIR` and `git` clone, fetch and push to the origin. Never delete (quarantine to `<lane>/_quarantine/`). Never type cd. **Every name and value in the cell is SYNTHETIC.**

model: **claude-opus-5-5** (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `grep -n`). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (MEASURED `sed -n 7p`) and the commission's "Seat runs on Opus". **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE gate, G2** (`fleet/specs/model-routing.md:109`, row G2 "tests-only, ... and follow-ups whose mechanism a prior gate already measured", MEASURED `grep -n -i`; the mechanism is gate B2394's answer 4). **Round count: this lane is new (PRIOR WORK); this is round 1 of 2.**

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy). 2. `<project>/CLAUDE.md`. 3. `<project>/1_Project_Definition/CLARIFICATIONS.md`, at least its last six entries whole. 4. The headers of THE TOOLS (`sed -n 1,40p`), and `p24_lane.py` and `p24_proof.py` WHOLE. 5. In `<clone>` at BASE: `tests/Datasec.Suite.Server.Tests/PanelCellTests.cs` lines 720 to 800 and 950 to 1015; `PanelFakes.cs` (the `PanelRig` members `App`, `BodyReads`, `SpoolFolders`, `StalledUploadAsync`, `UploadAsync`, `PostFormAsync`); `src/Datasec.Suite.Server/Panel/ScanRoutes.cs` WHOLE; `PanelRoutes.cs` lines 280 to 370 (the scan POST); `src/Datasec.Suite.Jobs/ScanReceiver.cs` lines 174 to 300. 6. The frozen file's diff against BASE (`diff -u`, THE CHANGED CELL), BEFORE Step 3. 7. Gate B2394's verdict (READ ONLY): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2394_verify/VERDICT.md`, its answer 4 and FOR-RECORDS. 8. The saved failure (READ ONLY): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/main_27dc6b2d/p24-failure.txt`.
**NOT on your list:** any other kit; any other seat's STATUS; any other lane's branch or clone; the NAS library.

## THE AUTHORITY (quoted, never paraphrased)
- **The lane** is the coordinator's: commission B2398 (RELAYED): "Its follow-up is TEST-ONLY: P24 must wait until the scan is forgotten (the condition its second POST depends on), not only until the folder is gone." and "No product change, no sleep-based wait (poll a condition with a bound), no retry of the assertion."
- **Gate B2394, answer 4** (RELAYED): "P24 should wait until `PanelScans.TryFind(<the first scan id>)` is false (or until the stalled request's server side has ended) before its second POST. No product change is needed."
- **The route's own contract** (`ScanRoutes.cs:22-25` at BASE, MEASURED by reading): "on every other way out (a receipt, an upload done or failed, any other refusal, an aborted request, an exception) it is forgotten, closed and its job wiped." The ORDER of the forget and the library's own wipe is not part of that contract; the cell must not depend on it.
- **Landing rule** (`<project>/CLAUDE.md:82`, MEASURED `grep -n -i squash`): Tuesday lands by SQUASH, pinned to the reviewed head. Seats push a branch only.
- **No invented facts; no tool download** (`<project>/CLAUDE.md`, RELAYED). **Every choice inside this lane (D1 to D5, Q1 to Q5) is Tuesday's as coordinator, none the product owner's.**

## THE DECISIONS OF THIS COMMIT (each Tuesday's default; each a Question at the stamp)
- **D1 (Q2): wait on the scan table, keep the folder wait.** The folder wait stays (it proves the library's wipe); the new wait is added after it and is the condition the second POST depends on. The order of the two waits does not matter for correctness (DERIVED: the forget is the later of the two at BASE).
- **D2: the cell's own bound.** The existing `WithinAsync` (50 ms poll, 20 s bound, failing with the condition's name) is used unchanged; no new helper, no new file, no `Task.Delay` of the cell's own, no retry.
- **D3: a control inside the cell.** `Assert.True(scans.TryFind(scanId, out _), "control: the scan is held while its upload is read")` after the host has read the stalled upload and before the abort, so a wrong scan id or a wrong table cannot make the new wait pass vacuously.
- **D4 (Q3): the forced red is a proof run, never a commit.** Three frozen rows of `p24_proof.py`; each edit is applied, built, run (P24 alone) and undone; nothing of it is committed.
- **D5: the frozen file is whole** (an `M` row of `p24_lane.py`: the BASE blob id is checked before the write), so no seat judgement enters the cell.

## THE OWNED PATHS (closed list, by PROPERTY first; the PARTITION from both sides)
**The property.** In `<clone>`, the diff `BASE..HEAD` (`git diff --name-status --no-renames`) holds exactly 1 row, `M tests/Datasec.Suite.Server.Tests/PanelCellTests.cs`, its bytes equal to its MANIFEST sha256: **`python3 -I '<lane>/gate/p24_lane.py' p24 check '<clone>' <BASE>` prints `CHECK p24: PASS (1 files)`** (MEASURED on the drafter's rig, THE TOOLS). No file is added, deleted or renamed. At least these shapes break the property: any `src/**` path, any lock file, any csproj, a second test file. Any other shape: prove it meets the property or STOP.
| Path | Status | What | sha256 of the frozen file |
|---|---|---|---|
| `tests/Datasec.Suite.Server.Tests/PanelCellTests.cs` | M | P24 only, 6 inserted lines (blob at BASE `dc9131f92e3aaefd76ac9ed19e1f3a2d77bc19ed`) | `bfca6c972467c55bae91d39142c3825ab5edda5a17780971d7c28d4380e12262` |

**Touched and restored, never committed:** `src/Datasec.Suite.Server/Panel/ScanRoutes.cs` (blob at BASE `3dc7d0f21a50f87449b508744ca19c417dba81a6`), by `p24_proof.py` only, each edit undone with `equal True`.
**The partition from both sides** (MEASURED by a program over the recursive tree of `300c825a`, `truncated false`, 965 blobs; `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2398/partition.py`):
- **Seat X166 (live)** owns the two Server lock files (`src/Datasec.Suite.Server/packages.lock.json`, `tests/Datasec.Suite.Server.Tests/packages.lock.json`), the Agents project file and its two locks, and the two Agents `Accessories/` folders (its kit's OWNED PATHS table, RELAYED): **overlap with the owned path 0, with the proof-touched path 0, lock files in this lane's set 0**; controls: a planted `tests/Datasec.Suite.Server.Tests/packages.lock.json` counts 1 against X166, a planted `Accessories/README.md` counts 1.
- **Pull request 112** (open, the Teams lane): 3 files, `src/Datasec.Suite.Teams/**` and `tests/Datasec.Suite.Teams.Tests/**` (MEASURED `pulls/112/files`): 0 shared.
- **Every other Server path is free** (commission); this lane uses one.

## SHARED FILES AND MAIN
- **NO line in:** `Datasec.Suite.slnx`, `Directory.Packages.props`, `Directory.Build.props`, `NuGet.config`, `global.json`, `.gitignore`, any README, `.github/**`, `build/**`, `contracts/**`, `packaging/**`, `deploy/**`, any `src/**` file, any lock file, any csproj.
- **BASE is `main` as Stamp S2 names it.** At Step 1, the blob of `tests/Datasec.Suite.Server.Tests/PanelCellTests.cs` at BASE must equal the OWNED PATHS table's, or STOP (the frozen file was cut from that blob; a different blob means P24 or its neighbours moved: `STOPPED: NEEDS TUESDAY PanelCellTests.cs moved`).
- **Rebase, BEFORE your first push only, and only if `main` moved:** a change since BASE in `tests/Datasec.Suite.Server.Tests/PanelCellTests.cs` is a STOP; a change in `src/Datasec.Suite.Server/Panel/ScanRoutes.cs`, `PanelRoutes.cs` or `src/Datasec.Suite.Jobs/ScanReceiver.cs` is a STOP (the race's mechanism moved); X166's landing (locks, Agents) is NOT such a change: name it and go on. ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY`. After a rebase: Steps 3 to 5 again, `check` against the new BASE, `hosted3.py` on the new BASE.
- **The CI predicates that judge you** (`.github/workflows/ci.yml` at `300c825a`, MEASURED `grep -n -i`; re-print at YOUR BASE): restore `dotnet restore --locked-mode` (`:41`, `:102`); build `dotnet build -c Release --no-restore` (`:43`, `:104`); the test step (`:49` linux, `dotnet test -c Release --no-build` under a `timeout` bound with diagnostics; `:107` windows); the two `dotnet publish src/Datasec.Suite.Server` lines (`:79`, `:110`); `FLOOR=121` (`:245`); `python3 -I build/repo_rules.py .` (`:252`). **The hosted numbers of `main` `300c825a`** (RELAYED: Tuesday's `hosted3.py`, `fleet/state/s355/main_300c825a/hosted3.out`, re-read by the drafter, last line `HOSTED 300c825abcbd34640adb65365094582ae95918e7: PASS`): `total: 3881` on both legs, `succeeded: 3877` (linux) and `3860` (windows), `skipped: 4` and `skipped: 21`, `GUARD: clean (38 files)` and `(39 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (965 files)`. **Your head's numbers (PREDICTED):** all equal to S2's.

## FACTS (re-print each at YOUR BASE)
1. **The origin** (MEASURED `gh api -X GET`, 22:27 to 22:35): `commits/main` = `300c825abcbd34640adb65365094582ae95918e7`; open pull requests 1 (112); the recursive tree holds 965 blobs; `matching-refs/heads/b2398` 0 rows; no `.tools/*x169*` folder; the seat id `X169` occurs in 0 of 3435 kit, brief and STATUS files of November and December (underscore-aware program; control `X166` in 11).
2. **The race's pointers at BASE** (MEASURED `grep -n` over the tarball of `300c825a`): `ScanReceiver.cs:274-290` (`Fail`: `Remove(job)` under the lock, then `_spool.WipeJob(job)` at `:284`), called from the catch of `ReceiveCoreAsync` (`:212-218`) before the `OperationCanceledException` is rethrown (`:219-222`); `ScanRoutes.cs:108-116` (the `finally`: `scans.Remove(scanId)` at `:112`, then `CloseScan`, then `WipeJob`); `ScanRoutes.cs:316-344` (`TryOpen`, `Busy` at `:331`); `PanelRoutes.cs:331-334` (any other open: `Status409Conflict`). P24 at BASE: `PanelCellTests.cs:727-749` (the folder wait at `:743`, the second scan at `:744`, its assertion at `:745`).
3. **The members the fix uses, already used by landed cells** (MEASURED `grep -n`): `rig.App.Services.GetRequiredService<PanelScans>().TryFind` at `PanelCellTests.cs:764`, `:794`, `:924`; `Split('/')[3]` for the scan id at `:788`, `:924`; `PanelRig.App` at `PanelFakes.cs:415`; `PanelScans.TryFind` is `internal` (`ScanRoutes.cs:383`), reached through `InternalsVisibleTo` (`src/Datasec.Suite.Server/Datasec.Suite.Server.csproj:20`). The file's usings already hold `Datasec.Suite.Server.Panel` and `Microsoft.Extensions.DependencyInjection` (lines 10 and 12).
4. **The cell census** (MEASURED, indented, `PanelCellTests.cs` at BASE): `[Fact` 18, `[Theory` 12, `[InlineData` 63; column-1 0 each. **The frozen file adds no cell** (the same counts, DERIVED from the diff: no attribute line added). So `Datasec.Suite.Server.Tests` prints the same `Total:` at BASE and at your head (the number at BASE is UNMEASURED locally; Step 1 prints it).
5. **The selector** (for proof runs only): the class line `public sealed partial class PanelCellTests` (`:25`) in namespace `Datasec.Suite.Server.Tests.PanelCells` (`:15`); the cell's full name `Datasec.Suite.Server.Tests.PanelCells.PanelCellTests.P24_an_aborted_upload_forgets_its_scan_so_the_session_can_scan_again` is the name the hosted log prints for it (MEASURED: `pr112_linux/job-linux.log:404` and `main_27dc6b2d/p24-failure.txt` line 1). That the in-process runner (`xUnit.net v3 In-Process Runner v4.0.3`, RELAYED from `.tools/b2388-x162/logs/mt-mPrintAnyFile.log` line 1) honours `-method` with that name is **UNMEASURED**: Step 1 proves it (`Total: 1`) before any proof run.
6. **Toolchain by PATH:** `<project>/.tools/dotnet/dotnet` `10.0.404` (MEASURED `--version`; `global.json` pins `10.0.404`, `rollForward` `disable`, MEASURED `cat`). gitleaks `8.30.1` and local CodeQL NOT runnable: RELAYED from kit B2359 FACTS 5.
7. **The machine at drafting** (MEASURED 22:35 and 22:36): `LC_ALL=C uptime` load averages `17.81 11.77 9.52`, then `46.68 19.83 12.57`; `heavy-slots` holds `2` and a line feed (`od -c`). The load is high: a runner wait is expected.

## PRIOR WORK (read by the drafter)
| Where | What it gives | Kept or not |
|---|---|---|
| P24 as landed (lane X162's predecessor N7a/N7b work, `PanelCellTests.cs:727-749`) | the cell | READ; only its body changes, by the frozen file |
| Gate B2394 answer 4 and FOR-RECORDS "P24's wait for the scan to be forgotten (a known test race, unchanged here)" | the mechanism and the owed item | closed by this lane |
| Seat X162's STATUS, its P24 line (RELAYED by the commission) | the same window read | READ only |
| Kit B2388B (seat X163) | the form, the lane tool and four tools | `onedrive_lane.py` reshaped as `p24_lane.py`; four tools byte for byte |

**PRIOR-WORK CHECK (Step 1):**
- `matching-refs/heads/b2398` must list no `b2398/x169` branch; no pull request from one.
- `git -C '<clone>' grep -c -F 'the aborted scan is forgotten' HEAD -- tests` finds nothing, rc 1 (control: `git grep -c -F "the aborted scan's job is wiped" HEAD -- tests` prints 1 for `PanelCellTests.cs`).

Print the table (`ALREADY-ON-MAIN`, `WORK`) with the line that proves each row.

## THE CODE
**None.** No `src/` byte changes in the commit.

## THE CHANGED CELL (FROZEN in `files/p24/tests/Datasec.Suite.Server.Tests/PanelCellTests.cs`)
The whole file is BASE's blob with 6 lines inserted inside P24 (MEASURED by `diff -u` at drafting; `git diff --stat` on the drafter's rig printed `1 file changed, 6 insertions(+)`):
```
@@ -733,14 +733,20 @@
         ScriptThirty(rig.Graph);
         using HttpClient client = rig.Client();
         (_, string cookie, Uri destination) = await OpenScanAsync(rig, client, starter);
+        PanelScans scans = rig.App.Services.GetRequiredService<PanelScans>();
+        string scanId = destination.AbsolutePath.Split('/')[3];
         int reads = rig.BodyReads;
         using HttpClient uploader = rig.Client();
         using var abort = CancellationTokenSource.CreateLinkedTokenSource(Ct);
         Task<HttpResponseMessage> stalled = rig.StalledUploadAsync(uploader, destination, abort.Token);
         await WithinAsync(() => rig.BodyReads > reads, "the host reads the stalled upload");
+        Assert.True(scans.TryFind(scanId, out _), "control: the scan is held while its upload is read");
         await abort.CancelAsync();
         await Assert.ThrowsAnyAsync<OperationCanceledException>(() => stalled);
         await WithinAsync(() => rig.SpoolFolders == 0, "the aborted scan's job is wiped");
+
+        // The receiver wipes the job before the route forgets the scan, so the second scan waits for the forget itself.
+        await WithinAsync(() => !scans.TryFind(scanId, out _), "the aborted scan is forgotten");
         using HttpResponseMessage again = await rig.PostFormAsync(client, PanelPaths.OneDriveScan, cookie, PanelValues.Form(("key", rig.KeyOf(cookie))), PanelValues.UiContext(24));
         Assert.Equal(HttpStatusCode.SeeOther, again.StatusCode);
         Assert.Equal(2, starter.Starts.Count);
```
In the frozen file the new wait is line 749 and the second scan line 750 (MEASURED `grep -n`). **That is the drafter's reading: no build was run (NOT RUN).** The compile and the green runs are YOUR Steps 1 and 3; a compile error is `STOPPED: NEEDS TUESDAY <the compiler's line>` (never edit the frozen file). `words.py` over the frozen file and the message printed `WORDS: clean (2 files)` (MEASURED).

## THE RED PROOF (FROZEN: the rows are inside `p24_proof.py`, whose sha256 is in THE TOOLS; never edited, never copied into `<clone>`)
Each row's edits are applied over the GREEN tree (the frozen file applied), the Server test project is built, P24 runs ALONE (`'<clone>/tests/Datasec.Suite.Server.Tests/bin/Release/net10.0/Datasec.Suite.Server.Tests' -noColor -method <full name>`) through `heavy.py`, and every edit is undone.
| Row | Edits | Expected (P24 alone, `Total: 1`) | Drafter's run |
|---|---|---|---|
| `mFinallyLate` | `ScanRoutes.cs`: `await Task.Delay(3000, CancellationToken.None);` inserted before `scans.Remove(scanId);` in the `finally` | PASS (the new wait outlasts the delay: 20 s bound against 3 s) | rig only (stub runner), PREDICTED |
| `mFinallyLateOldWait` | the same delay AND the comment and new wait removed from the test (BASE's folder wait only, plus the control) | FAIL; the log holds `Expected:\s+SeeOther` and `Actual:\s+Conflict` | rig only, PREDICTED |
| `mNeverForgets` | `ScanRoutes.cs`: the line `scans.Remove(scanId);` of the `finally` removed | FAIL; the log holds `the aborted scan is forgotten: not within 20 s` | rig only, PREDICTED |

**The run's last line must read `PROOF: 3 of 3 MATCH, 3 of 3 undone equal`** (PREDICTED). Why each is DERIVED: the library's `Fail` wipes the folder before it rethrows (FACTS 2), so under a 3 s delay before the forget the old wait ends ~3 s before the forget and the 50 ms poll's next POST lands inside that window every time: 409, the hosted failure made certain; the new wait sees the forget and passes; with no forget at all the new wait reaches its 20 s bound and fails naming its condition (the cell's 120 s `Timeout` is far above it, `HostRig.cs:73`). **This is the lane's red proof: the race cannot be forced red at BASE without a product edit, so the forced delay is the proof, and the unmutated cell is never re-run to "find" a red.** A row that does not MATCH is `STOPPED: NEEDS TUESDAY <row> <its PROOF line>`; you change no row and no cell.

## THE REQUIRED SECTION: what is each property handed that is NOT the tested shape?
**The properties:**
- (P1) P24's second scan POST is sent only after the first scan is forgotten by the host, whatever the order of the library's wipe and the route's forget;
- (P2) the wait is bounded by the cell's own bound and fails naming its condition; no sleep, no retry, no assertion repeated;
- (P3) the wait cannot pass vacuously (the control sees the scan held first);
- (P4) no product byte, no other cell, no lock and no file outside THE OWNED PATHS changes.

**At least these shapes;** any other you meet: name it in STATUS with its proof row or a named limit; add no cell.
**OUTSIDE THE FRAME (name each in STATUS BY READING, or UNMEASURED; no new cell):**
- (i) the same order (wipe before forget) on the route's other ways out (a receipt, an upload failure): no landed cell posts a second scan right after those (name any you find by reading `PanelCellTests.cs`, `PanelEndCellTests.cs`, `PanelDeviceCellTests.cs`);
- (ii) whether the PRODUCT should forget before it wipes (a device that retries at once would meet 409 for the same window): a product question, NOT this lane's; FOR TUESDAY;
- (iii) the hosted start stall and the 247-class hang of `Server.Tests` (RELAYED, gate B2394's owed list): not this lane's;
- (iv) `WithinAsync` reads the wall clock, not the rig's `SignInClock`: unchanged, as at BASE.

**Platform:** no cell returns early on any platform. **ONE hosted leg red alone is `STOPPED: NEEDS TUESDAY <leg> red alone on <cell>`.**

## THE CONTROLS
- **The selector (Step 1, on BASE):** the Server test executable with `-noColor -method <full name>` prints `Total: 1`; the same executable whole prints a `Total:` above 1. **A `Total:` of 0, or none, is a STOP** (a filter that matches nothing returns rc 0).
- **Green on BASE and at the head (Steps 1, 3):** the Server test executable whole `Failed: 0`; the whole solution `failed: 0`. A red P24 at the head is a STOP; any other red is RECORDED and judged under Q4.
- **Forced red (Step 4):** THE RED PROOF; a DIFFER is a STOP.
- **The new wait is not vacuous:** row `mNeverForgets` (the wait fails when the forget never happens) and the in-cell control (D3).

## THE TOOLS (`<src>`: copy, check, run unchanged)
`<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2398/seat-tools/`. Four programs were copied by the drafter from kit B2388B's tools (`cp -n`; the same sha256 as that kit lists, MEASURED `shasum -a 256`); `p24_lane.py` is that kit's `onedrive_lane.py` with its usage lines and MANIFEST changed (MEASURED `diff`: only docstring lines 2 to 10 and the MANIFEST differ, hunks `2,4c2,3`, `6,9c5,8`, `11c10`, `32,35c31,32`); `p24_proof.py`, `files/p24/` and `message.txt` are the drafter's. Their sha256 (a difference is a STOP):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
aea0fff664b9713f76730f93b25985e650a90ab2e72c37a510f7dc723cb902d0  p24_lane.py
fa1e69d009c67918f2a221b653da277d218fd7b329ec6dd9c18669c1248c00f3  p24_proof.py
8f0cedd7db8d4fcd46aba2f20eb3a23468128e3f2055b6afc27423a5179364e2  message.txt
HEAVY-SHA (Stamp S8)                                                 heavy.py
```
**`p24_lane.py --self` must print last `SELF: 1 of 1 equal`** (MEASURED). **Each tool's real-input path, as the drafter RAN it** (MEASURED, on a scratch git repository `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2398/rig` holding BASE's blobs of `PanelCellTests.cs` and `ScanRoutes.cs`, committed once):
- `p24_lane.py p24 apply ... --dry-run` printed `DRY-RUN p24: 0 would be added, 1 would be replaced`; the apply printed `APPLIED p24: 0 added, 1 replaced, 1 in the manifest`; `check` printed `CHECK p24: PASS (1 files)`.
- Its controls FIRED: `check` BEFORE the apply printed `CHECK p24: FAIL 1`; a second `apply` printed `APPLY p24: REFUSED 2`; `check-range` of BASE against BASE printed `CHECK p24: FAIL 1`.
- `p24_proof.py <clone> --list` printed `LIST: 3 rows, 4 edits, 3 of 4 OLD texts found once` BEFORE the lane's apply (control: the test-file edit needs the frozen file) and `LIST: 3 rows, 4 edits, 4 of 4 OLD texts found once` after it. `apply` and `undo` of each row RAN on real input (each `undone ... equal True`, the rig's diff equal to the lane's apply after); a repeated `apply` printed `PROOF mFinallyLate refused: its keep folder exists`.
- `p24_proof.py run` RAN against a STUB `heavy.py` (no dotnet; it writes logs in the in-process runner's format copied from a real log) and printed `PROOF: 3 of 3 MATCH, 3 of 3 undone equal`; its controls FIRED: a stub whose cell always passes printed `PROOF: 1 of 3 MATCH` (both FAIL rows DIFFER), a stub printing `Total: 0` printed `PROOF: 0 of 1 MATCH`. **The real build and run of every row are NOT RUN by anyone.**
- `words.py --control` printed `CONTROL FIRED: 13 of 13` (MEASURED).
- `hosted3.py`, `clone.py` and `run_step.py`: NEVER RUN by this drafter; each ran in kit B2388B's lane (RELAYED).
- **The working-directory form:** every tool takes ABSOLUTE paths; the only relative paths are the ones `heavy.py` and `p24_proof.py` hand to `dotnet` (a csproj under `tests/...`, `src/Datasec.Suite.Server`) and to `python3 -I build/...`: they resolve against heavy.py's fourth argument, which for EVERY job of this lane is `<clone>`.

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-12-01_B2398_X169_STATUS.md`.
   - FIRST line `PROGRESS B2398-X169: PENDING`, written within your first 5 minutes.
   - **The REFUSE checks come FIRST.**
   - Copy the kit into `Briefs/` as `2026-12-01_B2398_X169_oxpd2-p24-wait-for-scan-forgotten.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots).
   - Print `date`, `LC_ALL=C uptime` and `df -g`.
   - **Target READY = Step 0 + 150 minutes; the branch push by Step 0 + 120, or STOP; HARD STOP = Stamp S7.**
   - The LAST line is a `WORKING:` line, updated after each step. STATUS is built whole and `os.replace`d.
1. **PRIOR-WORK CHECK, then setup:**
   - `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. Then `cp -Rc '<src>' '<lane>/gate'`, and the sha256 values of THE TOOLS (with S8's): STOP unless all are equal. `p24_lane.py --self`: `SELF: 1 of 1 equal`, or STOP.
   - `words.py --control`: its last line must start `CONTROL FIRED: 13 of 13`.
   - The toolchain (FACTS 6). `gh api -X GET repos/datasecau/OXPd_2 --jq .private` must print `true`.
   - `clone.py '<clone>' seat`: three `equals the checkout's: True`. `rev-parse HEAD` must equal S2. `status --porcelain` 0 lines.
   - **The blob of `PanelCellTests.cs` at BASE must equal the OWNED PATHS table's, and of `ScanRoutes.cs` the value above, or STOP.**
   - `switch -c b2398/x169-p24-wait-for-scan-forgotten`.
   - **BASE's hosted run:** S2 names it (Tuesday's run of `300c825a` PASSED); run your own `hosted3.py` only if S2's BASE differs.
   - **BASE's local runs (HEAVY):** the locked restore with `CI=true` (rc 0, then 0 porcelain lines); the build (`0 Warning(s)`, `0 Error(s)`); the Server test executable whole (print its `Total:` and `Failed:`); **the selector on BASE:** the same executable with `-noColor -method <FACTS 5's full name>` prints `Total: 1` (else `STOPPED: NEEDS TUESDAY selector <its Total line>`).
   - Write `predictions.txt` (sha256 printed) BEFORE any change: `CHECK p24: PASS (1 files)`; the Server `Total:` equal to BASE's with `Failed: 0`; `failed: 0`; `PROOF: 3 of 3 MATCH, 3 of 3 undone equal`; `RULES: clean (<S2's rules> files)`; `HOSTED <sha40>: PASS`.
2. **READ WHAT YOU BUILD ON** (READ WHOLE items 5 to 8). Write `<lane>/scratch/reading.md`: each FACTS-2 and FACTS-3 pointer at YOUR BASE by `grep -n -F` (a pointer not found is a STOP; a moved line is followed and named); each proof row's OLD text count (`p24_proof.py '<clone>' --list` BEFORE the apply: `3 of 4 OLD texts found once`, the missing one the test edit); the `ci.yml` lines. **If the source differs from this kit, follow the source and say so under DEVIATIONS.**
3. **GREEN AT THE HEAD.**
   - `p24_lane.py p24 apply '<clone>' --dry-run`: last line `DRY-RUN p24: 0 would be added, 1 would be replaced`.
   - `p24_lane.py p24 apply '<clone>'`: last line `APPLIED p24: 0 added, 1 replaced, 1 in the manifest`.
   - `git diff --stat` prints `1 file changed, 6 insertions(+)`; `git status --porcelain` lists exactly the one `M` row.
   - HEAVY build (`0 Warning(s)`, `0 Error(s)`). P24 alone (`-method`): `Total: 1`, `Failed: 0`. The Server executable whole: `Failed: 0`, `Total:` equal to Step 1's. The whole solution `failed: 0` with `TIMEOUT=1800`.
4. **THE FORCED RED:**
   - `p24_proof.py '<clone>' --list`: last line `LIST: 3 rows, 4 edits, 4 of 4 OLD texts found once`, or STOP.
   - One `run` call (`p24_proof.py '<clone>' '<lane>/keep' run '<lane>' 'B2398 seat X169'`), a background call. Its last line must read `PROOF: 3 of 3 MATCH, 3 of 3 undone equal`. Copy each `PROOF <row> |` line and, for the two FAIL rows, the `[FAIL]` line and the lines after it from `<lane>/logs/pt-<row>.log` into STATUS.
   - Then `p24_lane.py p24 check '<clone>' <BASE>`: `CHECK p24: PASS (1 files)`; `git diff --stat` unchanged from Step 3; `git -C '<clone>' diff --stat -- src` prints nothing; the build and P24 alone once more, `Failed: 0`.
5. **THE CHAIN as the runner runs it** (kit B2388B Step 5's form):
   - `git add` of exactly the one MANIFEST path (by name, never `-A`); `git diff --cached --name-status <BASE>` prints 1 `M` row.
   - The locked restore with `CI=true`, every lock file equal to its blob at BASE (`git diff --stat -- '*.json'` prints nothing).
   - Build; the whole solution `failed: 0`; the two `dotnet publish` lines of `ci.yml` into `<lane>/out/{linux,windows}`.
   - `release_guard.py` on each; print both `GUARD:` lines; they must equal S2's counts (DERIVED: no `src` byte changes).
   - `unittest discover -s build/tests` (`Ran <S2's unit> tests`, `OK`).
   - `repo_rules.py` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (<S2's rules> files)`.
6. **CHECKS before the commit:**
   - (1) `p24_lane.py p24 check '<clone>' <BASE>`: `CHECK p24: PASS (1 files)` (re-fire one control: `p24 check-range '<clone>' <BASE> <BASE>` must print `CHECK p24: FAIL 1`).
   - (2) `/usr/bin/grep -c -F 'the aborted scan is forgotten' '<clone>/tests/Datasec.Suite.Server.Tests/PanelCellTests.cs'` prints 1 (control: the same count over BASE's blob by `git show <BASE>:<path>` prints 0); `Task.Delay` and `Thread.Sleep` counts over the added lines of `git diff <BASE>` print 0 (control: `/usr/bin/grep -c -F 'Task.Delay' '<lane>/gate/p24_proof.py'` prints at least 1).
   - (3) `words.py` over the changed file and the commit message: `WORDS: clean (2 files)`.
   - (4) B-number (`B2[0-9]{3}`) and seat id (`X1[0-9]{2}`) counts 0 over the added lines and the commit message, underscore-aware: pattern `(?<![A-Za-z0-9])(B2[0-9]{3}|X1[0-9]{2})(?![0-9A-Za-z])` after splitting on `_` first; controls `_B2398_` and `_X169_` FIRE (the drafter's run: 0, 0, control 2).
   - Then the scanner (gitleaks, kit B2259 Step 6 (b)) and `CodeQL local: NOT RUN`.
7. **Commit, push by sha, the hosted run** (kit B2388B Step 7, its names changed):
   - ONE commit with EXACTLY the message in `<lane>/gate/message.txt` (sha256 in THE TOOLS; `git commit -F`; its subject is 130 characters, MEASURED `len`). Its text, whole:
     ```
OXPd Server cells: P24 waits until the aborted scan is forgotten, not only until its job is wiped, before it opens the second scan

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
     ```
   - `git log --format='%h %ae | %ce'` shows ONE new row whose two addresses equal the clone's `user.email` (compared in-process); the repo's own identity only, never `git -c user.name` or `user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`.
   - The neutral scan; `merge-base --is-ancestor origin/main HEAD` rc 0.
   - Push by sha to `refs/heads/b2398/x169-p24-wait-for-scan-forgotten` (no force). Read back by `gh api -X GET`: `ahead_by` 1, `behind_by` 0.
   - `hosted3.py <sha40> ... --wait` with S2's numbers unchanged, last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.**
8. **CONTEXT BAND AND HANDOVER** (kit B2259 Step 8): at about 70% context, start no new step. At about 75%, stop at a safe boundary (files whole, processes stopped by pid, ports free) and write `<project>/1_Project_Definition/Briefs/2026-12-01_B2398_X169_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps), last line `HANDOVER B2398-X169: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Toolchain | BLUF | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS (with the selector) | PREDICTIONS | THE READING | GREEN AT THE HEAD | THE CHANGED CELL (every new line by `grep -n`) | THE FORCED RED | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish is EXACTLY one of:** `READY B2398-X169: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2398-X169: next <step> | done <steps>`.

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S2 to S8 | Tuesday's stamp |
| 1 | `<src>` (four programs, `p24_lane.py`, `p24_proof.py`, `files/p24/`, `message.txt`, `heavy.py`); the origin; S2's numbers and blobs | the drafter's scratch; Tuesday (S8); GitHub |
| 2 | the files at BASE; the gate verdict; the saved failure | Step 1's clone; the briefs and state folders |
| 3 | the clone restored and built; `p24_lane.py` | Step 1 |
| 4 | the green tree; `p24_proof.py` | Steps 3, 1 |
| 5 | the green tree, proof rows undone | Step 4 |
| 6 | the staged tree; `words.py`; the message | Steps 5, 1 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Steps 6, 1 |

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- Server cells: P24 (an aborted upload forgets its scan) now waits until the host has forgotten the aborted scan before it opens the second scan, not only until the scan's spool folder is gone. The receiver wipes the folder before the route forgets the scan, so the earlier wait could let the second scan meet the still-held one and get 409; hosted linux showed that twice. A forced 3-second delay of the forget made the earlier wait fail with 409 every time and the new wait pass. No product code changed.
- **Still open, not this lane's:** whether the route should forget the scan before the library wipes it (a device that retries at once meets the same 409 window); the hosted start stall; the 247-class hang.

## FOR TUESDAY
- **THE GATE BRIEF** (G2, round 1 of 2; Tuesday commissions it): read `<BASE>..<head>` whole (1 test file, 6 lines), the three `PROOF` lines and the two FAIL logs, and `p24_lane.py check`'s line. Ask:
  - whether the new wait reads the condition the second POST depends on (`TryOpen`'s `Busy` is decided by the scan table, not the spool folder);
  - whether the wait is bounded and cannot pass vacuously (the control; row `mNeverForgets`);
  - whether `mFinallyLateOldWait`'s 409 is the hosted failure (the same line, the same `Expected`/`Actual`);
  - whether any `src` byte, lock, csproj or other cell changed.

  Plus the hosted run on both legs. CodeQL: the pull request's own run (a test file only).
- **Landing order:** no shared path with X166 or pull request 112; lands alone, in any order after BASE. Landing it removes the known P24 red from every later merge-ref run.
- **OUTSIDE (ii)** is a product question for a later lane if wanted.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` counts at least 1). The last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- S8 names no sha256, or `<src>/heavy.py` does not hash to it. `<src>/p24_lane.py`, `<src>/p24_proof.py` or `<src>/message.txt` does not hash to THE TOOLS'.
- Stamp S2 does not name a `main` sha40, or S2's blob of `PanelCellTests.cs` differs from the OWNED PATHS table.
- **Any pane whose name holds `OXPd2` but yours and those S3 allows.** Also more than ONE `Datasec/OXPd2-X169` pane.
- The origin's `main` is not S2 at Step 1, or a branch named `b2398/x169*` exists.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse).
- **Load, a held slot or a moved `main` after the clone is NOT a refuse.**

## HEAVY
Kit B2259's HEAVY section applies **token for token** (RELAYED; read it there: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md`, section `## HEAVY`), with its names changed to `<lane>` and `'B2398 seat X169'`, and ONE change: **this lane has NO unlocked restore; every restore carries `CI=true`** (no lock file changes). In short:
- every heavy job goes through `<lane>/gate/heavy.py`, in the foreground, ONE at a time, under runner v3 (S8), its working folder `<clone>`;
- `ORPHAN` lines are ended by pid only;
- allow 30 minutes of waits a job and about 120 in all (about 21 jobs, DERIVED: Step 1 5, Step 3 4, Step 4 6 + 2, Step 5 4);
- one simple command per shell call;
- a long run (the whole solution, the proof run, `hosted3.py --wait`) is ONE background call.

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call. No person signed in anywhere: every name in a cell is synthetic.** Never skip a failure. **Never delete** (MOVE to `_quarantine`). Not run = NOT RUN. **Source beats this kit for pointers and counts; a FROZEN byte, a cell's assertion or a proof row is never changed by you.** **No invented fact:** every statement about HP's device, .NET or xunit carries its source or UNMEASURED. Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own. Landing is Tuesday's. **NOTHING is deployed, released or sent. No Azure, no spend, no printer, no tenant.**

## HOLDS
- No path outside the property. No file added, deleted or renamed. No landed cell but P24 changed. No product statement changed in the commit.
- **No package. No `ProjectReference`. No line in the slnx, `.gitignore` or `ci.yml`. No file under `build/**`, `contracts/**`, `deploy/**` or `packaging/**`. No `InternalsVisibleTo` added. No change to `FLOOR`.**
- No new test `Timeout`, retry, sleep, platform condition or environment switch. No reflection.
- A proof edit is never committed. `p24_proof.py` never sits inside `<clone>`.
- No download, `sudo`, `brew` or `apt-get`. **The ONE selector is the proof's and Step 1's `-method <full name>`; every green run that counts for READY is the executable whole or the whole solution.** No git identity override.
- No real or real-looking address, id, name or token.
- No read of `Source_Documents/`, `4_Credentials/` beyond `GH_CONFIG_DIR`, a key folder or the NAS library.
- **Records files:** this lane rewrites no records file. STATUS and a HANDOVER are built whole, ENCODED whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes only if the file already holds non-ASCII bytes; `cmp` the prefix against a before-copy).
- No az, docker or ssh of your own.
- **No repository text that names who decided anything. No customer-facing word.**

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1: the seat's model and gate.** Default: Opus (project `CLAUDE.md:7`; the commission), ONE G2 gate, round 1 of 2. Alternative: no gate (G3); cost: nobody reads the proof logs against the hosted failure.
- **Q2: keep the folder wait (D1).** Default: keep it and add the scan wait after it. Alternative: replace the folder wait by the scan wait; cost: the cell no longer shows the library's wipe, and the frozen file is re-cut and re-hashed.
- **Q3: the proof rows (D4).** Default: the three rows as frozen (a 3 s delay; P24 alone by `-method`). Alternative: run the Server executable whole under each row (no selector); cost: a 3 s delay on every upload cell, about 6 more minutes a row, and other cells' timing enters the judgement.
- **Q4: a red of ANOTHER Server cell in a whole run (Steps 1, 3, 5).** Default: kit B2388A's ANSWER-1 rule (RELAYED): a `Server.Tests` cell ending at its 120 s bound with a CELL-WATCH `step start` line is RECORDED (verbatim, run label, load, clock), not a STOP; any other red, and ANY P24 red, is a STOP; on the hosted run every red is a STOP. Alternative: every red is a STOP.
- **Q5: names and window.** Default: `X169`, `b2398-x169`, `b2398/x169-p24-wait-for-scan-forgotten`, pane `Datasec/OXPd2-X169`; READY at Step 0 + 150, push by Step 0 + 120. It may run beside X166 (no shared path; they share the two heavy slots).

## NOT DECIDED BY THIS KIT (for Tuesday)
1. Whether the product should forget the scan before the library wipes it (OUTSIDE (ii)).
2. Whether to land this before or after X166 (no shared path; either order).

## Stamp
The unstamped copy of this kit reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 22:42 AEDT 2026-12-01 by Tuesday s355: the kit read whole (Read tool, 297 lines); re-printed at source by gh api -X GET raw at 300c825a: ScanRoutes.cs:108 'finally', :112 'scans.Remove(scanId);', :331 'return PanelScanOpen.Busy;'; ScanReceiver.cs:284 '_spool.WipeJob(job);' (the race's two sides as FACTS 2 names them).
- (S2) BASE (the origin's `main` sha40 at the stamp; its hosted numbers for Step 1 (`--total`, `--rules`, skipped, `--unit`, `--floor`, guards; RELAYED for `300c825a`: 3881, 965, 4, 21, 121, 121, 38, 39); the blob ids of `PanelCellTests.cs` and `ScanRoutes.cs`; open pull requests; `matching-refs/heads/b2398`; the FACTS-2 pointers re-printed at BASE): main 300c825abcbd34640adb65365094582ae95918e7; its hosted numbers for Step 1 (Tuesday's hosted3.py, PASS): --total 3881, --rules 965, skipped 4 linux and 21 windows, --unit 121, --floor 121, guards 38 linux and 39 windows. Blobs at BASE: tests/Datasec.Suite.Server.Tests/PanelCellTests.cs dc9131f92e3aaefd76ac9ed19e1f3a2d77bc19ed (equal to THE OWNED PATHS table), src/Datasec.Suite.Server/Panel/ScanRoutes.cs 3dc7d0f21a50f87449b508744ca19c417dba81a6 (equal). Open pull requests: 1, #112 (Teams; its own linux check red on P24, the race this lane fixes). matching-refs/heads/b2398 0 rows.
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes and which may run beside this one; `<lane>` absent; `heavy-slots`): live Datasec/OXPd2 panes, each allowed beside this one: X166 (%994, the card path: the Agents Accessories folders, the Agents project and locks, and the two Server LOCK files; no shared path with yours) and R372 (%997, OXPd records only). <lane> .tools/b2398-x169 absent (the glob .tools/b2398* matched nothing); heavy-slots reads '2' and a line feed (od -c).
- (S4) Q-ANSWERS (Q1 to Q5): Q1 Opus, ONE G2 gate, round 1 of 2; Q2 keep the folder wait and add the scan wait after it; Q3 the three proof rows as frozen (a 3 s delay; P24 alone by -method); Q4 the default (a Server.Tests cell at its 120 s bound with a CELL-WATCH 'step start' line is RECORDED, not a STOP; any other red and ANY P24 red is a STOP; on the hosted run every red is a STOP); Q5 the names and window as written. Tuesday's calls as coordinator, none the product owner's.
- (S5) LAUNCH WINDOW (until; load1; live seats beside; waiters): now (load1 2.93 at the stamp), until 23:45 AEDT 2026-12-01 (the latest start); live seats beside: X166 and R372; one waiter (launch_when_cool.sh).
- (S6) PORT BLOCK AND MODEL RECEIPT (none of its own; level; both variables inside the quotes): none of its own (the Server rigs bind 127.0.0.1:0); model claude-opus-5-5, level opus; CLAUDE_CONFIG_DIR and BRIEF_SEAT_LEVEL inside the quotes as the kit's launch line.
- (S7) HARD STOP (absolute latest start; READY = Step 0 + 150; push by Step 0 + 120; hard stop Step 0 + 180): latest start 23:45 AEDT 2026-12-01; HARD STOP 02:42 AEDT 2026-12-02 (stamp plus 4 hours, printed by date -v+240M; the kit's Step 0 + 180 also applies, whichever comes first).
- (S8) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it; runner v3 `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`, RELAYED from kit B2388B S8): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28: Tuesday placed <src>/heavy.py by cp -n from fleet/state/s351/d2356/seat-tools/heavy.py at the stamp (rc 0) and hashed it with shasum -a 256 (runner v3); the other seven tool hashes equal THE TOOLS.

**Launch (Tuesday), after the Stamp, with no OXPd pane live but those S3 names, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X169 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2398_SEAT-X169_oxpd2-p24-wait-for-scan-forgotten.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X169` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-12-01_B2398_X169_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s355 at 22:42 (Read tool, whole kit)
