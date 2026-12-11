STARTABLE: YES (on the Q defaults below; Tuesday fills S1-S8 and rules S8, the shared files)

# B3057C drafter report: lane C, Pull release at sign-in (seat X470)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057C_SEAT-X470_oxpd-up-pull-at-sign-in.md` (13981 B; over the 6-10 KB target because a spec kit needs its SPEC and CELLS stated in full) + `.measured` (23 claims, 23 measured; `stamp_check.py` rc 0; with `STAMP_CHECK_REPO` set to the drafter's scratch tree at BASE, the read list PASSES on ranges, 26147 B read whole).
Drafting started Fri 11 Dec 2026 17:03:12 AEDT (by `date`).

## BLUF
- Main read by GET first: `111a61569bf4e4625b97947ef26a22d304795754` (PR 306, the UP tile and rail link). The brief names the same sha.
- The guide's Pull mode (UG p7-8: Auto Release On releases ALL with no dialog, shows the count, Cancel, Remain signed in and signs out by itself; Off asks at each sign-in) AGREES with the product owner's ruling of 2026-12-06 (C-326 Q1 a, Q2 a, Q3 a). I found no contradiction, so there is no contradiction question. The open points are how Cancel works, the switch and the pause. Those are Q1, Q2 and Q4.
- Design: hook the FIRST `/panel/apps` GET of a session. All three sign-in landings go there (`PanelRoutes.cs:137`, `PanelSignIn.cs:219`, `PanelPhoneSignIn.cs:824`), so the kit edits NO sign-in file and does not touch PH's `PanelPhoneSignIn.cs`. B3056's sizing assumed hooks in the three landings; this hook is narrower.
- The kit is a SPEC kit (the seat writes the code; there is no frozen E-table). The drafter compiled nothing and ran nothing. HEAVY. Expected new test cases: 21 (PREDICTED).

## Facts re-measured (instrument; control)
- main sha: `gh api -X GET repos/datasecau/OXPd_2/commits/main` -> 111a6156...; the tarball of that sha read in the scratchpad (certificates paths excluded at extract).
- Nine BASE blobs by `git hash-object` on the tarball files. Control: `gh api contents` sha for `PanelRoutes.cs` 0413dddc3a and `PanelShell.cs` 41af786f0f are equal.
- `matching-refs/heads/b3057c` 0 (control `heads/b3050a` 1); `heads/b3035a` 0 (PH has no branch yet); open PRs 0.
- New names (`PanelSignInPull`, `TryTakeSignInPull`, `ArmAutoRelease`, `IPanelPullCancel`, `NotWiredPullCancel`, `AutoReleasedPage`, the keys `SignInRelease` and `PullSignOutSeconds`) are 0 in `src/` and `tests/`. Controls: `SetPull` 2 files, `Suite:UniversalPrint:AutoRelease` 2.
- Cell prefixes `PU`, `AR` 0 files (control `U[0-9]+_` 12 files).
- `PanelShell.cs` has no `http-equiv` (0; control `PanelSignIn.cs` 1); the only `10;url=` refresh in src is PH's `PhoneSignInPage.cs` (1).
- `FakeHeldJobs` and `FakeAutoRelease` are `internal sealed` at file scope in `PanelUniversalPrintCellTests.cs:1253`, `:1326`, so a new Server.Tests file can reuse them read-only.
- The route census cell `PanelEntryPageCellTests.cs:112` (E05) checks named paths only. New routes do not break it (reading only, not run).

## D-decisions (the drafter's, for Tuesday to accept)
- D1: the hook is a one-shot per session in `AppsAsync`, not in the three landings (keeps PH's files out of the lane).
- D2: release on a GET of `Released` is allowed only behind a one-shot the hook arms in the same session. This meets design 02 line 563: "release decision is bound to a verified panel sign-in event inside the server".
- D3: the auto sign-out is a meta refresh (the precedent is `PanelSignIn.cs:219`) to a GET that ends only its own session, and only with a per-session random token. The POST sign-out is unchanged, and both share one extracted helper.
- D4: if the list fails (the host default, `NotWiredHeldJobs`) or there are 0 jobs, the user gets the plain launcher, so a default host gains only one failed list call per sign-in when the switch is on.

## Q-questions for Tuesday (each with a default)
- Q1 Cancel print jobs (C-326 Q3 names it; design F59 says IPP Cancel-Job at the device, and the guide says erase from the queue). There is no source contract for cancel today: `IPanelHeldJobs` has List and Release only (`PanelHeldJobs.cs:9-16`). Default (a): a new seam `IPanelPullCancel`, which the host does not wire. Cancel then answers an honest 503 "could not be stopped, may still print", and lane B or a later lane implements it. (b) add `CancelAsync` to `IPanelHeldJobs` now (lane B's file). (c) hold the release until the pause ends (this differs from "printing continues").
- Q2 The switch `Suite:UniversalPrint:SignInRelease`. Default (a): OFF when absent. If Sunday's lab image turns it on with the lab source, every user whose setting is On (the default) gets 3 test pages printed at EACH sign-in. The step sheet must say so.
- Q3 A failed read of the user's setting at sign-in. Default (a): treat it as Off, so the Ask dialog shows and nothing prints unasked.
- Q4 The administrator's pause (C-326 Q3 "after the administrator's pause"). Default (a): the deployment key `Suite:UniversalPrint:PullSignOutSeconds`, 10 s by default, range 10-30 (design 02 F59, a design figure, not his word).
- Q5 An unpredicted red: (a) STOP q.
- Q6 The device-side end of the auto sign-out needs the UI-context header on the refresh GET, and whether the printer browser sends it is UNMEASURED. Default (a): the same rule as the POST (the device is asked only when the header comes).
- Q7 The Server README route rows (PH's file, `src/Datasec.Suite.Server/README.md`). Default (a): no edit by this lane; a records item after PH lands.
- Q8 Pull at a card tap: card sign-in is not built (P1 section 1). Default (a): out of scope, FOR RECORDS.

## Shared files (lines this lane needs; Tuesday rules S8)
- `ServerHost.cs`: 2 registrations after `:146`, 3 maps after `:247`. Lanes A, B and D likely touch `:143` and registrations near it.
- `PanelRoutes.cs`: `:148-171` (hook) and `:587-622` (helper extraction).
- `UniversalPrintRoutes.cs`: methods appended after `:285`, and summary `:40`, `:55-56`. Lane B may change nothing here; lane D may add its own route file.
- `PanelSessions.cs` and `PanelShell.cs`: I measured no other lane needing them. X466 (landed) touched `PanelShell.cs` comments only.

## Chain inputs (each step's inputs exist at BASE or come from an earlier step)
Step 0: the kit, stamp (Tuesday). Step 1: BASE (S2), `<src>` tools (S6), clone. Step 2: Step 1's branch. Step 3: Step 2's cells + stash. Step 4: Step 2's code. Step 5: Step 4's green tree. Step 6: the message (Step 7 text) and Step 5's diff. Step 7: Steps 5-6.

## UNMEASURED
- Whether the M577 browser honours a meta refresh in a PanelShell page head, and whether it sends the UI-context header on that GET.
- The red-first set, the mutant reds and the 21 new cases: all PREDICTED from reading, never built.
- Whether `PageScan.cs` or any Panel.UniversalPrint test enumerates the folder's pages so that a new page must be listed. Not found by reading; the seat's whole run decides (a red there is a STOP q).
- Workpath's real pause value (the design gives 10 s from source; not measured on a device).

## Outside the fences
- Read only. Wrote only this report, the kit and its `.measured` sidecar. Read the three cards named in the brief with `decision_queue.sh show` (never `list`) into scratch files. Read OXPd_2 `CLARIFICATIONS.md` (C-326, C-329, C-389, C-391-C-395 by grep and ranged reads), design `02_architecture.md` (F59, line 563), the UP User Guide text, PH's kit B3035A (partition lines) and the B3056 sizing (grep only).
- `gh api -X GET` only, under the project's `GH_CONFIG_DIR`. No fetch or clone in the project, and nothing run under `!CODING`. No Azure, tenant, device, board, stamp, launch or message.

DRAFTER B3057C: DONE
