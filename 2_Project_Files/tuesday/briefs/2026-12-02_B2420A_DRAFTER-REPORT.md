STARTABLE: YES

# B2420A drafter report: seat X178, OXPd lane OL6, the OXPd 1.x client (owed items 148, 149, 195, 216)

Read-only drafter (Opus) for Tuesday s358, commission B2420 lane A. Clocks by `date`: first `06:43:21 AEDT`, before writing the kit `06:52:04`, after stamp_check `06:56:38` (Wed 2 Dec 2026). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s358/d2420A/`.

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2420A_SEAT-X178_oxpd2-oxpd1-client-owed-148-149-195-216.md`. Its `.measured` sidecar is beside it, and `stamp_check.py` exits 0 on it (110 claims, 110 measured; output in `stamp_check.out` in scratch). Seat tools: `.../fleet/state/s358/d2420A/seat-tools/`.

## BLUF
- **None of the four owed items is fixed at OXPd main `3c9c112f` (PR 120). All four are kitted as ONE commit:** 7 product files of `src/Datasec.Suite.Adapters.Oxpd1/` replaced whole, plus 1 new test file `FrameAndCutTests.cs`. The commit has 4 cells (FC01 to FC04), 20 cases and 8 frozen mutants. No landed test file, csproj or lock file changes.
- 195: the fault code's ids (and a scan's destination secret) are replaced before the 256-character cut. This uses an optional `withoutIds` function that goes through `SendContextGuestAsync` and `SendAdminReadAsync` into `JudgeGuest`. The README password line is corrected.
- 216: `JobId` now requires the landed `Oxpd1Writer.IsUuid` before the parse.
- 148: one helper, `Oxpd1Soap.FrameHoldsText`, guards all 7 body readers. Two of them were added after the item was filed: scan `ReadOneResult` and session `Read`.
- 149: FC04 pins the CDATA arm. Note that FC04 is GREEN at BASE, because the code is already right, so its only red proof is mutant `mResponseNoCdata`. The kit's red-first step says this.
- **ALREADY FIXED:** none of the four. Owed 204 reads `[x]` (BACKLOG.md:1536, closed by the records pass on PR 116 `a8a07d6a`). As DRAFTER_RULES requires, it is still named in Q5 with the 247 class.
- **Addendum folded in:** every restore, build and publish that `heavy.py` runs carries `-p:NuGetAudit=false` beside `CI=true` and `--locked-mode`, in the HEAVY section and in Steps 1, 3a and 5. A restore error that is not NU1900 stays a STOP.

## Facts re-measured (instrument)
- Origin main `3c9c112f376ed9843845d6f4d4cdd87b326473bb`, open PRs 0. Instrument: `gh api -X GET`, 06:43:35. Since PR 116, `compare/a8a07d6a...3c9c112f` shows ahead 4 and 15 files, with 0 under either owned folder.
- Item pointers at BASE (`grep -n -F` over the tarball of `3c9c112f`):
  - The cut is at `Oxpd1Client.cs:272/:302/:339`; the replacement comes after it at `Oxpd1Context.cs:329`, `Oxpd1Scan.cs:511` and `Oxpd1Session.cs:176`.
  - `README.md:155` "read at each call".
  - `Oxpd1Scan.cs:132` checks length only.
  - The 7 lines that read `bodies[0].Elements()`.
  - `Oxpd1Soap.cs:193` has the CDATA arm. T08's CDATA row is at `TestServiceTests.cs:211`. A count of `CDATA[ ` gives 0 in that file and 1 in `EchoTests.cs` (the control).
- Census: BASE Fact 74, Theory 39, InlineData 269 = 343 cases. This agrees with X170 STATUS:98 `Total: 343` (relayed). Head = 363.
- Consumers of the client: Server, Lab, Onboarding and the test project (`grep -rl` over csproj files, with the three exclude-dirs). X176's sign-out uses the session call this lane changes, so the paths are disjoint but the behaviour is shared.
- Tools, all run on a scratch git rig holding BASE's two folders:
  - Lane tool: `SELF: 8 of 8 equal`; check before apply `FAIL 8`; `DRY-RUN ... 1 would be added, 7 would be replaced`; `APPLIED ... 1 added, 7 replaced`; `CHECK x178: PASS (8 files)`; second apply `REFUSED 9`; check-range `FAIL 8`.
  - `LIST: 8 mutants, 1 suites, 4 cells`. Each row was applied and undone `equal True`; a repeated apply was refused (rc 1).
  - `WORDS: clean (9 files)`; `CONTROL FIRED: 13 of 13`.
  - After the fix, `bodies[0].Elements()` lines without the guard: 0 of 7.

## D-decisions (all Tuesday's; defaults in the kit)
- D1/Q2: fix 148 in code, not by narrowing the README.
- D2: the replacement function is applied inside `JudgeGuest`, before the cut.
- D3: reuse `IsUuid`.
- D4/Q3: the new cells go in one new file instead of T08/S06 rows. The reason: whether .NET's validator refuses a white-space CDATA there is UNMEASURED.
- D5: FC01, FC03 and FC04 use no stub and no timer.
- D6: all files are frozen.

## Q for Tuesday (default in brackets)
- Q1: model and gate [Opus seat; one G2 gate on Opus 5.5].
- Q2: fix 148 in code or in the README [code].
- Q3: new test file [yes].
- Q4: one commit or two [one].
- Q5: reds [247 and 204 by signature; a 204-class red in a mutant run is a DIFFER that ends in a STOP question].
- Q6: names and window [X178; 200 minutes; may run beside X176, X179 and X180].

## UNMEASURED / NOT RUN
- **Nothing was compiled or run by the drafter.** The kit's Step 3a compiles the frozen files and each mutant once. `TreatWarningsAsErrors` is true (`Directory.Build.props:6`).
- The FC predictions are PREDICTED: red-first gives FC01, FC02 and FC03 red with FC04 green; the head gives `Total: 363`.
- I did not read the `heavy-slots` path; S3 prints it.
- S2's hosted numbers for `3c9c112f` were not read.
- I did not read whether the Lab has its own copy of the reader logic.

## Chain inputs
Each step's inputs are produced by an earlier step or exist at BASE (kit table CHAIN INPUTS). The one exception: the red-first copy of the test file comes from `<lane>/gate` (Step 1).

## Outside the fences (disclosure)
- I made one recursive `grep -rl` over my own scratch tarball (not the project folder), with all three `--exclude-dir` flags.
- I ran read-only `ls` of `<project>/.tools/` and read `BACKLOG.md`, `CLAUDE.md` and the X170 STATUS in the project folder.
- The scratch rig uses git write verbs inside TUESDAY scratch only. Its identity was set by `-c` on a throwaway rig repo with no remote; nothing was written to any project repo.
- I did not open `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` beyond `GH_CONFIG_DIR`. No Jira, mail or HTTP calls other than `gh api -X GET`.
