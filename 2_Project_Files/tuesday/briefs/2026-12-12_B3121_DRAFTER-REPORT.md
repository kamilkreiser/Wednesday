STARTABLE: lane ONB (kit B3121A, seat X495) is startable now at main fc48e96c: ONE owned test file (`tests/Datasec.Suite.Onboarding.Tests/OnboardingBindingTests.cs`), project Onboarding.Tests. By program it shares 0 paths and 0 test projects with X490, T1, C1, RG, LAB and PNL, and the planted controls fired. It closes the cell half of BACKLOG 229 and points 1-2 of 259. +1 hosted case.

# B3121 drafter report (Tuesday s569, Sat 2026-12-12; `date` read 02:36:12 at the start, 02:41:12 at the last measurement)

## Outputs
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3121A_SEAT-X495_oxpd-onb-onboarding-cells.md` (16011 B; Stamp slots and `READ-WHOLE-BY-TUESDAY: ____` left empty).
- Sidecar: `...onb-onboarding-cells.md.measured`, with 21 claims and 21 measured. `stamp_check.py` gave rc 0 in LAUNCH mode and rc 0 in STAMP mode. For STAMP mode, `STAMP_CHECK_REPO` was set to the drafter's tarball extract at fc48e96c. The read list totals 108251 B against the 153600 B cap, and every repo file in it is ranged.

## What the kit does
It changes one file, adds one new case, makes no product change, and runs six mutants twice: at BASE (Step 1b) and after the cells (Step 4).
1. **QB21 (BACKLOG 229)**: a cancellation between two removes. The undo runs through the existing `CancelAfterFirstWrite` port. The undo should end Cancelled, with Removed 1, still owed `{Button1, Agent}`, and one remove call. This pins `Oxpd1Onboarder.cs:132-135`.
2. **QB16 (259 point 1)**: the refused row gains the control row's nested `name`. The two rows then differ only in the id's parent (Q1 default (a)).
3. **QB15 (259 point 2)**: the white-space row reads the stub again through the client. It asserts that the answer element holds ONE non-CDATA text node `" \t\n"`, so a run proves the white space reaches the binding as text.

## FINDINGS that correct sweep B3117
- **Two of item 229's three "no test drives it" paths ARE driven at main, in `OnboardingBindingTests.cs`.** B3117 grepped only `OnboardTests.cs` and `UndoTests.cs`.
  - QB12 (`:347`): "the engine's check before a write".
  - QB13 (`:361`): an undo whose remove throws, ending StoppedUnknown.
  - Only the check before an undo step (`:132`) looks undriven. U06 cancels DURING a remove (the catch, `:290`), and QC05 cancels during a first read.
  - Step 1b measures all three by mutant. PREDICTED: mNoCheckBeforeWrite turns QB12 red, mRemoveThrowEscapes turns QB13 red, and mNoCheckBeforeRemove survives.
- **OWNED is narrowed from B3117's four files to one.** QB21 reuses QB12's port, so neither `OnboardingFakes.cs` nor `UndoTests.cs` is touched (Q2 default (a)).
- **259 point 2's gap is itself measurable**: mDropWhitespace (`IgnoreWhitespace = true` in the client's reader settings) is PREDICTED to survive at BASE and to turn QB15's white-space row red after SPEC 2.

## FOR TUESDAY
- **X490's hosted totals**: if ONB lands first, `--total` moves **+1** over the T of that main's own push run, because Onboarding.Tests gains one case. `--unit 168` / `--floor 168` do not move (no python file), and the repo_rules count does not move (no file added). The kit changes no `src/` file, so X490's Server.Tests build is not touched by the landing. The mutants in `src/Datasec.Suite.Onboarding/` are clone-only.
- T at fc48e96c is UNMEASURED. Main's push run `48814560579` (ci, push) read `in_progress` at 02:41. S2's T and R must come from that run, or from the run of whatever main the stamp names.
- Item 229's "read back on a stopped undo" stays a product change in `src/Datasec.Suite.Onboarding/`, which the Server references, so it is OUT (Q3). After this lane, BACKLOG 229 holds only that. A records seat can note that QB12 and QB13 already drive the other two paths, once Step 1b confirms it.
- If T1 lands first, its comment edit in `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Security.cs` sits in a project that Onboarding.Tests builds through. Only a rebuild follows; there is no conflict.

## TESTED / HOW
- **GET** (`GH_CONFIG_DIR` = OXPd_2's): main `fc48e96ccb54ed68b75d74865a403fe4208135c8` at 02:36:12; open PRs 0; `matching-refs/heads/b3121a` 0, control `heads/b3050a` 1; PR 319 merged, merge_commit_sha = main. Blobs at main: `QBT` 16f7cee603, `OB` b10e1405de, `OD` c9d1332309, `SOAP` 9d7f46ff22. Actions runs for head_sha = main: ci (push) and "Push on main", both in_progress.
- **Tarball** of main extracted in `scratchpad/b3121/t`. I printed every cited line and read these whole: `Oxpd1Onboarder.cs`, `UndoTests.cs`, `OnboardTests.cs`, `OnboardingFakes.cs`. I read ranges of `OnboardingBindingTests.cs`, `Oxpd1OnboardingDevice.cs`, `Oxpd1Soap.cs` (109-145, 160-215, 262-300, 366-420), `Oxpd1Client.cs` 250-275, `Oxpd1Read.cs` 60-100, and `CredentialedOnboardingTests.cs` 155-185 and 455-478.
- **`anchors.py`**: each of the 6 mutant anchors and the 3 edit anchors has count 1 at main, with lines as in the kit. The `QB21` census is 0 (control `QB20_` 1).
- **`partition.py`**:
  - ONB's 1 owned path and its project, plus the 3 mutated product files, against X490's 13 paths and Server.Tests, T1, C1, RG, LAB and PNL: 0 hits.
  - The X490, T1 and C1 list sha256 values recomputed equal to their kits: `eafc074a...`, `0abe88fb...`, `5928d548...`.
  - Planted controls fired: ServerHost.cs + Server.Tests on X490, ShellFrameTests.cs + Panel.Tests on PNL, and a SignIn.Tests path on T1 and on C1.
- **BACKLOG**: `<project>/BACKLOG.md` (sha256 `1d53f7d0...7ef7d04e`, the same as B3117's). Items 229 at :1806 and 259 at :2045 were printed whole. The open-item count is 242 (`grep -i -c` anchored).

## Dropped or unmeasured
- **Not compiled, not run.** Every cell and every mutant red set is a READER'S GUESS, except mParentClauseGone's refused-row red, which PR 115's review measured (relayed). QB15's new assertion depends on two things the drafter only read and did not run: that `XmlReader` with default settings keeps the white-space node, and that `XDocument.Load(reader, LoadOptions.None)` keeps it as text. Q5 stops the seat if mNoTextNode survives at BASE.
- Onboarding.Tests' total at BASE (`S0`) is not counted; the seat prints it.
- The kit is 16011 B, slightly above the 6-15 KB lesson range.
- Item 259 points 3-4 are dropped: the review records them with no action. Item 229's product half is dropped as OUT (above).
- Writes: the kit, its `.measured` and this report only, plus scratch under `/private/tmp/claude-501/s/874197235935/scratchpad/b3121/`. Nothing was written under `!CODING`: no git write, no Jira, no mail, no message.

DRAFT B3121: DONE
