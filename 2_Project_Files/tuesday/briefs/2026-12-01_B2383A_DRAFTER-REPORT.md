STARTABLE: YES (after the stamp answers Q-P1, the partition with lane B; the kit's first line says it is a MEASUREMENT kit with one precondition fix)

# B2383 lane A drafter report (seat X161, OXPd hosted Server.Tests hang)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2383A_SEAT-X161_oxpd2-server-tests-hang-root-cause.md` (335 lines). Sidecar `.measured`: stamp_check reports `121 claims, 121 measured, 0 not measured`. Unfilled stamp slots: 9 (S1 to S8 and the last line), as the form expects. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2383A/`.

## The finding, in one paragraph
The cause of the stall can NOT be read from code, so this is a measurement kit. What the code does show (DERIVED by `facts.py`): 25 built test hosts leak per Server.Tests run. 24 are refused at `StoreCertificate.Load`, which runs after `builder.Build()` (`ServerHost.cs:94/:97`), in W02 to W04 and W11. The 25th is H18's never-ending start (`HostCellTests.cs:427`). Each leaked host keeps a `Console logger` thread. 25 plus H11's live host is 26, which matches `Console logger x26`. That is consistent with the leak but does not prove it. **Tuesday's inotify hypothesis does not hold as stated:** the 10.0.15 watcher has `IOException_INotify*LimitExceeded` resources (MEASURED, byte search), so a reached limit makes a build throw, not block. The kit ends the leak with a RED/GREEN cell, and widens CELL-WATCH to print the stuck thread's `wchan`, syscall and fd KIND, plus the inotify count and limits. The next recurrence then names the wait.

## BASE-dependent facts the stamp must re-measure
- `main` is still `7c4dede5` (tree `ab5b78ce`). There are 0 open PRs and 0 `heads/b2383` refs (MEASURED 04:57:29).
- The 8 changed paths' blob ids match `d2383A/owned_blobs_7c4dede5.txt`. If lane B lands first, every pointer and count moves.
- The Server census is 14 files, Fact 67, Theory 30, InlineData 131, which gives 198 cases.
- The hosted numbers are 3746 / 947 / 4 / 21 / 34 / 35 / 121 (RELAYED from `s353/main_7c4dede5/hosted3.out`).
- **Q-P1:** lane B owns the Server folders EXCEPT lane A's 9 paths. Lane B will likely need `S/ServerHost.cs` and `T/PanelFakes.cs`. The kit's default is that A lands first. The bracketed numbers in the kit cover dropping the panel and signin rows.

## Frozen sentences and their source lines
- D-L1 replaces `ServerHost.cs:95-98` (sed, tarball).
- D-L2 wraps `HostRig.cs:131-142`, and the signature is at `:81`.
- D-L3 goes after the Console-Warning line: `HostRig.cs:106`, `AgentRig.cs:70`, `SignInFakes.cs:449`, `PanelFakes.cs:425`, `CompositionRig.cs:133`.
- D-L4 is at `CompositionRig.cs:137`.
- The H18 message is at `HostCellTests.cs:428`.
- The K01/K02 `StartsWith` lines are at `CellWatchTests.cs:28` and `:49`. The new fields are appended, so those lines stay unchanged.
- `ci.yml:49` holds the linux-only diagnostic flags.

## Ran (MEASURED)
- `gh api -X GET` (OXPd gh-config) for the tarball, the tree, main, the PRs and the refs.
- `facts.py` → `facts.out`.
- A python3 -I byte search of the 10.0.15 runtime packs in the project's NuGet cache.
- `grep -c -i` over the B2382 and main job logs, each with the `Running tests from` 30 control.
- `shasum` of the six tools; `od -c heavy-slots` (`2\n`).
- `stamp_check.py` with `--init`, then the check. Its `--help` crashed (FileNotFoundError), so I used the form in the tool's header.

## NOT RUN / NEVER RUN
- No build, test, mutant, container or lock.
- None of the six seat tools ran. The kit writes their commands in the form each header gives.
- PREDICTED, never measured:
  - that `--hostBuilder:reloadConfigOnChange=false` passed as an arg is honoured (HC02 measures it);
  - that a built host creates its console provider at build;
  - that a non-parallel collection runs alone, or runs last;
  - that the K05 futex reading works on Linux;
  - that H18 is unchanged under D-L2.
- The exact `.NET File Watch x26` arithmetic is UNMEASURED: by reading it should be at least 33.
- Declined: a privileged container with a low inotify limit (it would change the shared Docker VM).

## Landed cells pinning what the frozen code changes (searched over ALL of `tests/`)
- B01 (Timeout), W02-W05/W11 (refusal kind, setting and message), H18 (start timeout message), K01/K02 (line head), S23 (`extra` args).
- New tokens at BASE, 0 lines each: `HC01_`/`HC02_`/`HC03_`, `LiveHostProbe`, `ProcCensus`, `HostCensusCollection`, `host-census-alone`, `FileConfigurationProvider`, `.Census(`, `reloadConfigOnChange`, `FdClass`, `SyscallName`, `thread-self`, `wchan`, `inotify`, `x161`, `b2383`.
- `K03_`/`K04_`/`K05_` appear in 6 files of other test projects, never Server.Tests. mutants_c3 labels are `<Class>.<K03>`, so there is no clash.
- Diagnostic messages of green assemblies never reach the hosted log (`ANYOF PLACES` 0 vs control 30). Part H therefore relies on HC03's verdict, and the kit names a workflow artifact lane FOR TUESDAY.
