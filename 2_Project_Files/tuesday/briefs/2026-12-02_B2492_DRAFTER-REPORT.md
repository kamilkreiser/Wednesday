STARTABLE: YES

# B2492 drafter report (Tuesday s365): kit for seat X199, OXPd R07 and W11 robust under load

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2492_SEAT-X199_oxpd2-r07-w11-load-robust.md` (67235 bytes, `wc -c` at 21:34). Sidecar `.measured` beside it: 149 claims, all filled; `stamp_check.py <kit>` exit 0 (rc=0 run alone). Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s365/d2492/`. The drafter's first `date`: `Wed  2 Dec 2026 21:15:28 AEDT`; last before this report `21:34:17 AEDT`.

## BLUF
- **Both roots are TEST roots. Neither is a product race.** The kit changes two test files only, and copies both from FROZEN bytes.
- **R07 is a test race.** It uses a fixed 2 s bound (`tests/Datasec.Suite.Lab.Tests/Print/PrintTests.cs:124`). The command turns that bound into the sender's whole-exchange send bound: `src/Datasec.Suite.Lab/Commands/Print/PrintCommand.cs:230` and `:233`, then `src/Datasec.Suite.Jobs/PrintJobSender.cs:434` and `:442`. So the 2 s covers connect, TLS, request and answer. The stub records a request only after it has read the whole body (`PrintStub.cs:91`, `:107`). Under load the bound ends first: `failed: ResponseTimedOut` still prints, and `Assert.Single(stub.Seen)` at `:128` reads empty. This is not a product race, because the sender's contract says a timed-out send has an unknown outcome (`PrintJobSender.cs:176`). Fix: R07 takes `Args`, the 10 s bound every other print cell uses (`:21`, `:22`). Its assertions are unchanged.
- **W11 is a test shape, not the 247 start stall.** It is one `[Fact]` with the fixed 120 s cell bound (`tests/Datasec.Suite.Server.Tests/CompositionCellTests.cs:200`, `HostRig.cs:73`). Inside that one cell it does 19 host builds and 27 RSA-2048 key generations (`:203`, `:204`, `:207` to `:221`; `CompositionRig.cs:75`). It never starts a host: it calls `rig.Build` only (`:211`, `:217`). The cell watch reports only a single phase older than 45 s or 75 s (`CellWatch.cs:21`, `:24`), so W11 prints no CELL-WATCH line. The 247 class is defined by a CELL-WATCH line at `step start` (`BACKLOG.md:1886` under item 247 at `:1878`). The build is synchronous and waits on nothing: `ServerHost.cs` and the four Composition files hold 0 await or wait forms (control: 27 in `PrintJobSender.cs`). The bound cannot be raised for one cell (`CellBoundTests.cs:27`). Fix: W11 becomes a `[Theory]` with one `[MemberData]` row per shape, 19 rows, each within its own 120 s.
- **Red proofs use a delayed condition and are deterministic.** They are temporary plants applied and undone with `mutants_c3.py apply`/`undo`:
  - `pR07Delay`: the silent stub waits 4 s before it reads. PREDICTED: BASE R07 goes red with today's exact signature, and the fixed R07 stays green.
  - `pW11Slow`: each build sleeps 8 s. PREDICTED: BASE W11 runs 152 s and times out, and the 19 fixed rows stay green.
- **Proof under load.** The kit uses a new `load_proof.py`: 40 busy-loop workers, and each run must start at load1 above 30. N = 20 for R07 (`Total: 1` each) and N = 10 for W11 (`Total: 19` each). Each proof is one heavy job with TIMEOUT 1200, with at least 300 s between the two jobs.
- **Two mutants:**
  - `mHostNameLeak` in `SuiteHostException.cs`: expected red is W11.
  - `mTimeoutReason` in `PrintJobSender.cs`: expected red is R07.
- **Hosted prediction:** total 4182 + 18 = 4200 per leg, rules 1015 + 0. Both are MEASURED from main's push run 46858559016.
- **File set:** exactly `tests/Datasec.Suite.Lab.Tests/Print/PrintTests.cs` (M) and `tests/Datasec.Suite.Server.Tests/CompositionCellTests.cs` (M). There is no overlap with PanelShell or any Panel test project (B2493).

## Facts re-measured (instrument; control)
1. `main` = `068c15e87e9a376eaae860899b9b2bfa846cebe4` (`gh api -X GET .../commits/main`). Open pull requests: 0. `matching-refs/heads/b2492`: 0 (control `heads/b2481`: 5). Branches holding `x199`: 0.
2. Blob ids at BASE from the tree API, each equal to `git hash-object` of the fetched file: PrintTests `d1efec76`, PrintStub `3fbdc181`, CompositionCellTests `bc225bbe`, CompositionRig `885f2771`, SuiteHostException `439f880d`, PrintJobSender `f543bbd2`. The shared checkout `2_Project_Files` is stale: HEAD `6e2629bc`, and `cat-file -t 068c15e8` fails.
3. Main's push run 46858559016, attempt 1, four jobs `success`. Logs were read by `gh api -X GET --allow-escape-sequences` with ANSI stripped:
   - linux: total 4182, skipped 4, guards 40 and 38.
   - windows: total 4182, skipped 21, guards 41 and 39.
   - rules: `RULES: clean (1015 files)`, `UNIT-TEST FLOOR: ran 133, floor 133`.
   - CELL-WATCH: 0 in all four.
4. Cell census (indented `grep -c -E`, column-1 counts 0):
   - `PrintTests.cs`: 9/2/10/0, unchanged in the FROZEN file.
   - `CompositionCellTests.cs`: 6/5/19/0 at BASE becomes 5/6/19/1. Cases go from 25 to 43 (+18).
   - No `[MemberData` or `TheoryData` exists in the Server or Lab tests at BASE (control: `[InlineData` 212). W11 brings the first, so the analyzers judge it at COMPILE FIRST.
5. Literal counts (`str.count` at BASE): every plant and mutant OLD text appears once, and every NEW text 0 times. `mutants_c3.py --list` printed `LIST: 2 mutants, 2 suites, 2 cells` on both json files. Apply then undo of each of the four rows over a scratch copy printed `equal True`.
6. `load_proof.py --control` printed `LOAD-PROOF control: 2 runs, 1 green, 1 red, load1 at start min 2.08 max 2.08`, exit 1. No worker was left: `pgrep -fl 'time.time() + 1500'` found 0 processes.
7. `words.py` over the added lines printed `WORDS: clean (2 files)`; its `--control` printed `CONTROL FIRED: 13 of 13`. `Thread.Sleep`, `Task.Delay` and `"""` in the added lines: 0.
8. Jira OXPD2-89 (GET through the project's helper `.tools/b2482-r388/proj_b1785_copy.py` `real_transport`; control OXPD2-99999 returned 404): status Backlog, 0 comments. Done-when: "R07 waits for the stub's own signal before it counts, or the form is recorded as known, and the cell is green in a loaded whole-solution run."
9. Load at drafting: `1.42 2.42 2.97` at 21:27. `heavy-slots` holds `2` and LF. The machine has 18 CPUs. `/opt/homebrew/bin/python3` is 3.14.10.

## D-decisions (all Tuesday's default as coordinator)
- **D1:** R07 uses `Args` (10 s). Three comment lines are added, and `Assert.Single` moves from :128 to :131.
- **D2:** W11 becomes a `[Theory]` with `[MemberData(nameof(RefusalShapes))]` over `AtBuild` (16) and `AtFirstUse` (3). Each row keeps the same assertions. New per-row controls: the shape lists hold 19, each shape is in exactly one list, and the message count is 1 or 2.
- **D3 (named loss):** W11 no longer compares one shape's messages with other shapes' key lines.
- **D4:** no product change. If any measurement shows a product race, the seat stops.
- **D5:** the plants and mutants are frozen in json.
- **D6:** the load-proof parameters are frozen.

## Q-slots (default first)
- **Q-R1 (R07's form):** default is the 10 s bound in the test file. Alternative: a clock seam in `PrintCommand` plus a stub signal. That is deterministic and matches OXPD2-89's first Done-when branch, but it is a product and fixture change outside the commission's partition.
- **Q-W1 (W11's form):** default is one theory row per shape, with the cross-shape comparison dropped. Alternatives: (A) a shared certificate to cut the cost; (B) the theory plus a one-cell aggregate.
- **Q-L1 (the generator):** default is 40 workers, with a load1 threshold above 30.
- **Q-L2 (number of runs):** default is R07 20 runs and W11 10 runs. Alternative: 50 and 20.
- **Q-L3 (when):** default is to run the load proofs whenever `heavy.py` grants the slot, with B2493 possibly live beside. Alternative: only when no other OXPd2 pane is live.
- **Q-L4 (BASE under load):** default is not run. Alternative: a probabilistic baseline on BASE's cells.
- **Q-D4 (product race found):** STOP and ask. There is no alternative.
- **Q5 (gate and model):** Opus, one G2 gate (tests-only, `model-routing.md:109`), round 1 of 2.
- **Q6 (names and window):** X199, `b2492-x199`, branch `b2492/x199-r07-w11-load-robust`, pane `Datasec/OXPd2-X199`. READY at Step 0 + 300; push by Step 0 + 270.

## Chain inputs (MEASURED LITERALS rule 4)
| Step | Inputs | Produced by / present at |
|---|---|---|
| 0 | kit, Stamp S1 to S8 | Tuesday |
| 1 | `<src>`, `heavy.py`, origin, S2 | drafter scratch, Tuesday S8, GitHub |
| 2 | BASE files, the two diffs | Step 1 clone, `<src>/expected/` |
| 3 | built BASE, `plants_x199.json`, empty `keep-rp-base` | Step 1 |
| 4 | FROZEN files, clean tree, empty `keep-compile` | Steps 1, 3 |
| 5 | compiled tree, empty `keep-rp-head`, `mutants_x199.json`, `keep` | Steps 1, 4 |
| 6 | green tree with everything undone | Step 5 |
| 7 | staged tree, FROZEN files, `words.py`, message file | Steps 6, 1 |
| 8 | commit, origin/main, `hosted3.py`, S2 | Steps 7, 1, stamp |

## UNMEASURED / not sourced
- Nothing was compiled or run against the repository. The FROZEN C# is uncompiled. In particular, how the xunit v3 analyzers treat the first `[MemberData]` and `TheoryData<string>` method in this repo is unknown. A compile or analyzer error is a STOP in the kit.
- The plants' outcomes are PREDICTED. So is the exact time-out message text the native xunit executable prints for W11; the observed text came from `dotnet test` (MTP).
- Whether a 10 s R07 bound holds at every load is not known. The residual risk is named in the kit. The evidence is RELAYED only: R02, R03 and R05 count `Seen` after the same 10 s bound and have no sightings.
- Which part of W11's cost dominates (RSA generation or host build) is unknown. Per-row timings under load are unknown.
- Whether Kestrel fires `RequestAborted` promptly after a TLS client abort is unknown. The R07 plant's red does not depend on it: the cell asserts at about 2 s, while the stub is still inside its 4 s wait.
- How load1 behaves on macOS with 40 busy workers on 18 CPUs is PREDICTED only (load of about 40, reached in about 75 to 100 s).
- BACKLOG "item 1886" in the commission is the line number `BACKLOG.md:1886`, an evidence line under owed item 247, not an item number.

## Outside the fences (disclosure)
- **A write outside my files.** To read Jira, I imported the project's read helper `proj_b1785_copy.py` from `<project>/.tools/b2482-r388/` with `python3 -I`, without `-B`. Python wrote `<project>/.tools/b2482-r388/__pycache__/proj_b1785_copy.cpython-314.pyc` (99358 bytes, 21:21). The folder did not exist before. I tried to move it to my scratch quarantine; pathguard REFUSED (cross-tree write). I did not override. That cache folder is mine to own; it is for Tuesday or that records lane to quarantine. Future drafters should run with `-B`.
- I spawned 2 busy-loop processes for about 1 s (`load_proof.py --control`) on the shared machine.
- I made one Jira GET of OXPD2-89 and one of OXPD2-99999 (the control).
- I made GETs to GitHub only, including four job-log downloads.
- I wrote scratch files under `<d>`: `src/`, `seat-tools/`, `fakeclone/`, `fakekeep/`, `lp_control/`, `hosted/`, diffs, scripts, and an empty `_quarantine/b2482-r388`.
- No clone, build, test, lock, commit or push. No Chrome.
