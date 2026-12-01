STARTABLE: YES

# B2398 DRAFTER REPORT: kit X169 (OXPd_2, P24 waits until the aborted scan is forgotten)

Written 2026-12-01 about 22:42 AEDT by the read-only drafter (Opus) for Tuesday s355. Kit `2026-12-01_B2398_SEAT-X169_oxpd2-p24-wait-for-scan-forgotten.md` (297 lines), sidecar `.measured` (98 claims; `stamp_check.py <kit>` exits 0 with `98 claims, 98 measured, 0 not measured`). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2398/`.

## BLUF
- **The fix is possible with members the tests already reach, so this is STARTABLE: YES and no product seam is needed.** The frozen file adds 6 lines to P24 only: it resolves `PanelScans` from `rig.App.Services` and takes the scan id from `destination.AbsolutePath.Split('/')[3]`. P26 and two other landed cells already do both, at `PanelCellTests.cs:764`, `:788`, `:794` and `:924`. Before the abort, a control asserts the scan IS held. After the folder wait, a new wait polls `!scans.TryFind(scanId, out _)` through the cell's existing `WithinAsync`, which polls every 50 ms and gives up after 20 s. No sleep, no retry and no product byte.
- **The red proof is forced and deterministic, but not run on dotnet.** `p24_proof.py` holds three frozen rows and runs P24 alone with `-method`:
  - a 3 s `await Task.Delay` before the route's `scans.Remove`, with the new wait: PASS;
  - the same delay without the new wait: FAIL with `Expected: SeeOther` / `Actual: Conflict`, which is exactly the hosted failure;
  - a route that never forgets the scan: FAIL with `the aborted scan is forgotten: not within 20 s`.
- I ran the tool end to end only against a STUB `heavy.py`, on a scratch git rig holding BASE's two blobs. It printed `PROOF: 3 of 3 MATCH`, and its controls fired (1 of 3 and 0 of 1). No real dotnet run has been done by anyone, so the seat's Step 1 to 4 runs are the first.
- **Hosted head predicted equal to main `300c825a`** on every number: total 3881, rules 965, guards 38 and 39, unit 121, floor 121.

## FACTS RE-MEASURED (instrument and control)
- Origin main = `300c825abcbd34640adb65365094582ae95918e7` (`gh api -X GET commits/main`, 22:27). Open pull requests: 1 (112, Teams: 3 files, no Server path). Tree: 965 blobs, `truncated false`. `matching-refs/heads/b2398`: 0.
- `PanelCellTests.cs` blob at BASE `dc9131f9...` (`git hash-object` of the tarball file equals the contents API). `ScanRoutes.cs` blob `3dc7d0f2...`.
- The mechanism at BASE was re-read at source:
  - `ScanReceiver.cs:284` wipes the job inside `Fail`, before the `OperationCanceledException` is rethrown.
  - `ScanRoutes.cs:112` forgets the scan in the route's `finally`.
  - `TryOpen` returns `Busy` at `:331`.
  - `PanelRoutes.cs:331-334` answers 409.
- The hosted failure text is in `pr112_linux/job-linux.log:404` and in `main_27dc6b2d/p24-failure.txt`. The proof tool's regexes match both: `re.search` returned True for each.
- Seat id X169 is free: 0 of 3435 kit, brief and STATUS files (control X166: 11), no `.tools` folder, no branch. Live OXPd pane: only `Datasec/OXPd2-X166` (`tmux list-panes`, about 22:29).
- Partition: a program over the tree of 300c825a (`partition.py`). Overlap with X166 is 0 for the owned path, 0 for the proof-touched `ScanRoutes.cs`, and 0 for lock files. Controls fired: a planted Server lock counted 1, a planted Accessories file counted 1.
- `words.py` over the frozen file and the message: `WORDS: clean (2 files)`. `--control`: 13 of 13.
- Load at drafting was high (`46.68` load1 at 22:36). `heavy-slots` holds `2\n`.

## DECISIONS (Tuesday's defaults, in the kit as D1 to D5)
- D1: keep the folder wait and add the scan wait after it.
- D2: use the existing `WithinAsync` (the cell's own bound).
- D3: put a control inside the cell.
- D4: the forced red is a proof run that is never committed.
- D5: the file is frozen whole and applied by `p24_lane.py`, which is the X163 `onedrive_lane.py` with only its usage lines and MANIFEST changed (shown by `diff`).

## QUESTIONS FOR TUESDAY AT THE STAMP (each with a default)
- Q1: model and gate. Default: Opus, ONE G2 gate (row G2 at `model-routing.md:109`, a mechanism gate B2394 already read).
- Q2: keep the folder wait. Default: yes.
- Q3: the proof rows. Default: P24 alone via `-method` with a 3 s delay. Alternative: the whole executable under each row.
- Q4: a red of ANOTHER Server cell in a whole local run. Default: X162's ANSWER-1 rule (a 120 s CELL-WATCH hang is RECORDED, not a STOP). Any P24 red, and any hosted red, is a STOP.
- Q5: names and window. Default: READY at Step 0 + 150, push by Step 0 + 120, runs beside X166.

## UNMEASURED / NOT RUN
- No build or test was run, so the C# compile is unverified. The members, usings and `InternalsVisibleTo` are present by `grep -n`.
- Whether the xUnit v3 in-process runner (v4.0.3) honours `-method <full name>` is UNMEASURED. Kit Step 1 proves it on BASE with `Total: 1`, or the seat STOPs.
- That `await` inside the `finally` (row mutant) compiles under `TreatWarningsAsErrors` is DERIVED. Await in a finally is legal C#, and no analyzer package is named in the props.
- The local `Server.Tests` Total at 300c825a is unknown; Step 1 prints it.
- `hosted3.py`, `clone.py` and `run_step.py` were not run by me. They are byte-equal to kit B2388B's (sha256).

## CHAIN INPUTS
| Step | Inputs | From |
|---|---|---|
| 0 | kit, Stamp S1 to S8 | Tuesday |
| 1 | `<src>` (4 copied tools, p24_lane.py, p24_proof.py, files/p24, message.txt), heavy.py (S8), origin, S2 blobs and numbers | drafter scratch; Tuesday; GitHub |
| 2 | files at BASE, B2394 VERDICT, p24-failure.txt | Step 1 clone; briefs and state folders |
| 3 | restored and built clone, p24_lane.py | Step 1 |
| 4 | green tree, p24_proof.py | Steps 3, 1 |
| 5 | green tree with the rows undone | Step 4 |
| 6 | staged tree, words.py, message | Steps 5, 1 |
| 7 | commit, origin/main, hosted3.py | Steps 6, 1 |

## FOR TUESDAY TO DO AT THE STAMP
- Place `<src>/heavy.py` (runner v3 `df9add82...`) and fill S8. The drafter did NOT copy heavy.py.
- Re-read main. If it moved off 300c825a, re-check the `PanelCellTests.cs` blob: if that blob differs, the frozen file must be re-cut.
- Re-print the hosted numbers for S2.
- Re-check the panes for S3. X166 is the only live one at drafting.
- Spot-measure at least five sidecar lines and re-run `stamp_check.py`.

## OUTSIDE-THE-FENCES DISCLOSURE
- I made two scratch git repos (`d2398/rig`, `d2398/rig2`), each with a repo-LOCAL `user.name`/`user.email` (`drafter rig`, `rig@invalid.example`). They are scratch repos with no remote, not project repos, and need no project identity.
- I downloaded the tarball of 300c825a with `gh api -X GET` under the project `GH_CONFIG_DIR`.
- I read, read-only, one X162 lane log in the project's `.tools` (`.tools/b2388-x162/logs/mt-mPrintAnyFile.log`) for the runner's output format, and listed `.tools/`.
- I read the X166 kit's OWNED PATHS table, and ran `tmux list-panes` to read pane names only.
- My first seat-id scan walked the briefs and Briefs trees recursively and ran long. I stopped it (TaskStop); a narrower `*.md` scan replaced it. Both were read-only.
- I ran no dotnet, no build, no test, and took no lock. I wrote nothing to the OXPd project. I read nothing from `Source_Documents/` or `4_Credentials/`. I sent no mail and published nothing.
