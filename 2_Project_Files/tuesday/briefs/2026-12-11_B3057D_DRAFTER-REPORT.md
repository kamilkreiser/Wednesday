STARTABLE: YES (after Tuesday's stamp and answers to Q1, Q2 and Q6; every question has a default)

# B3057D drafter report: lane D, Universal Print Direct release without sign-in (seat X471)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057D_SEAT-X471_oxpd-up-direct-release.md` (13823 B, ASCII, 0 non-ASCII bytes) + `.measured` (26 claims, 26 measured). `stamp_check.py <kit>` rc 0 in launch mode; with `STAMP_CHECK_REPO` set to the drafter's scratch tarball of main, rc 0 as well, read list 77108 B (cap 153600 B). Drafted Fri 11 Dec 2026 between 17:03:23 and 17:07:55 AEDT (`date`).

## BLUF
1. Direct (the guide's `_Direct` printer: a job prints with no sign-in) is not built at main 111a6156. The kit builds it as a host setting that is OFF by default. There are three new server files and one test file, and two places in `ServerHost.cs` change. The work is LIGHT-to-HEAVY: it touches only Server.Tests, then one whole run.
2. The security shape needs no product decision to be safe. Direct adds no HTTP route. The host binds each job to a device through its own device table: it asks the feed by a listed serial and prints on that serial's device, and never reads a device from a job. At the printer the job is bound to no user. That is the guide's own design: who may print is decided by the tenant's share access.
3. The real Microsoft feed (the `_Direct` registration's jobs over `CloudIppClient`) is NOT in this kit. It needs lane A's registry and lane B's job reader, so the kit puts a seam in its place (`IDirectPrintFeed`, not wired by default) and the dispatcher is complete against fakes (Q2).
4. The kit is a DESIGN SPEC, not a frozen E-TABLE. Freezing about 500 lines of new C# would break the 6-10 KB size target and could not be compiled here. At 13.8 KB the kit is still over that target (Q6).

## Facts re-measured (instrument; frame = tarball of main by `gh api -X GET`, sha equal to `ls-remote`)
- Main = `111a61569bf4e4625b97947ef26a22d304795754` (GET commits/main at 17:03:28; `ls-remote` equal). PR 306 is on it.
- No open PR (pulls?state=open -> 0). Branches: 312; matching `direct` 0 (control: b3050a/x466 found); `matching-refs/heads/b3057d` 0 (control `heads/b3050a` 1).
- `DirectPrint` in src+tests: 0 files (control `PanelHeldJobSource` 4). `Suite:UniversalPrint:Direct`: 0 files (control `Suite:UniversalPrint:LabHeldJobs` 2). The four new paths are absent (`test -e`; control `LabHeldJobs.cs` EXISTS).
- No background loop in the host: `BackgroundService|IHostedService|PeriodicTimer|AddHostedService` (`/usr/bin/grep -r -i`, `src/**/*.cs`) gives 0 files (control `TimeProvider` 46 files). Direct's dispatcher is the host's FIRST hosted service.
- `ServerHost.cs` has 260 lines and 53 `app.Map(Get|Post)(` lines. Line 138 is `PanelDevices.Read(builder.Configuration)` and line 143 is `PanelHeldJobSource.Read`.
- `CloudFlavour.cs:6`: Direct is "fetched and printed at once". `ReleasePlan.cs:29` refuses any flavour other than Pull/Secure. `UniversalPrintRoutes.cs` calls `LiveSessionAsync` on 7 lines.
- The Server project does NOT reference the Universal Print libraries (its csproj lists 16 ProjectReference lines and none of them is UniversalPrint). That is why the kit's seam is keyed by serial and needs no csproj or lock change.
- `IppPanelPrinter.JobName` is the fixed text "OneDrive document" (`PanelPrinter.cs:37`). Direct jobs would print under that name (Q7).
- Tools `<src>` sha256 prefixes: clone 6dc8394528ea9f94, heavy df9add82469efad0, hosted3 969fe376db2f8823, words 1863886bb7e2a421. dotnet `.tools/dotnet` gives 10.0.404.
- Model: opus `claude-opus-5-5` (`models_latest.json` levels.opus). The project's CLAUDE.md requires the newest Opus for every agent.

## Rulings read (`decision_queue.sh show <id>` to scratch, read by the id filter)
- `datasec-oxpd-universal-print-d4-1127` = a (a separate test registration in datasec-rd). Not touched by lane D: there is no tenant call.
- `datasec-oxpd-device-code-admin-registration-1203` = a. That is lane A's; lane D does not touch it.
- `datasec-oxpd-cancel-during-redeem-1210` = a. That is PH's phone Cancel; lane D does not touch it.
- CLARIFICATIONS: C-282 (line 3538) says "the 'tap with no sign-in' mode stays for later". CLARIFICATIONS line 2714, relayed analysis: "pull print as tap and go ... beside secure print ... and direct print" (relayed analysis, not his words).

## D-decisions (the drafter's; Tuesday's to accept)
- D1: Direct lives in `src/Datasec.Suite.Server/Panel/` with new files only. It copies the LabHeldJobs off/on pattern and refuses the build on a bad value, naming the key.
- D2: The device binding is the host's table plus an explicit `DirectSerials` list. ON with an empty list refuses the build.
- D3: The dispatcher is registered only when ON, so the default host is byte-for-byte the same service set except the two new singletons (DP01).
- D4: A failed print is reported once and never retried by the host. A repeat id never prints twice. Bounded done-set: 4096 entries.

## Q-questions for Tuesday (each with a default)
- Q1 SCOPE vs a ruling. Tuesday reads "all use cases" as bringing Direct forward. C-282 put the "tap with no sign-in" mode (a CARD-TAP release of HELD jobs without a Microsoft sign-in) "for later". That is a different feature from the guide's Direct (print on submission to the `_Direct` printer). (a) DEFAULT: lane D builds the guide's Direct only, OFF by default; C-282's tap mode stays later and is not built. (b) also build tap-release (needs the product owner's card: it reverses C-282).
- Q2 Real feed. (a) DEFAULT: the seam + fakes + dispatcher now; the cloud feed is a follow-on kit after lanes A and B land. (b) lane D builds it now over `CloudIppClient` (adds a csproj and lock change that collides with lane B).
- Q3 Failed print. (a) DEFAULT: `Failed` once, no host retry (no double print). (b) retry up to N.
- Q4 Limits. (a) DEFAULT: poll 15 s (5-300), 20 jobs per device per pass, documents of 1 to 33554432 bytes, PDF only. (b) other values.
- Q5 User check at the printer. (a) DEFAULT: none (the guide's Direct; the tenant share decides). (b) an optional allow-list of users (a product decision: card).
- Q6 Kit shape. (a) DEFAULT: design spec plus named cells and mutants; the seat writes the code and its gate reads it. (b) re-draft as a frozen E-TABLE (about 40 KB).
- Q7 Printed job name. (a) DEFAULT: leave `PanelPrinter.cs` as is (FOR RECORDS: Direct jobs print as "OneDrive document"). (b) lane D adds a job-name parameter (adds a shared file).
- Q8 `ServerHost.cs` ownership: lane D needs line 138 (local `devices`) and three lines after 143. (a) DEFAULT: whichever lane goes first in the heavy slot owns it; the others rebase.

## Partition (by program at main)
Owned: A of `src/Datasec.Suite.Server/Panel/{DirectPrintMode,DirectPrintFeed,DirectPrintDispatcher}.cs` and `tests/Datasec.Suite.Server.Tests/DirectPrintCellTests.cs` (all absent at main), and M of `ServerHost.cs` (SHARED). The STOP list (lanes A, B, C, PH's 14 paths from kit B3035A line 4, records) is the drafter's estimate of the other lanes' areas, not their measured owned lists. Re-check at the stamp against the A/B/C kits. HEAVY at the gate (Server.Tests whole + one whole run), LIGHT in its diff.

## Chain inputs (step: inputs; each made earlier or present at BASE)
0: the kit, the Stamp (Tuesday). 1: `<src>` tools (exist), BASE (S2). 2: the DESIGN text and BASE files. 3: the step-2 files. 4: step 2 + 3. 5: the step-4 tree. 6: the message (kit) and the step-5 diff. 7: the step-5 commit and S2's hosted values.

## UNMEASURED
Nothing was compiled or run: no restore, no build, no test. The cell count (+13) and the mutant reds are a design prediction. Microsoft's Direct job shape (fields, format values, which attribute marks a job fetchable) is unknown. How the M577 prints a Direct job is unknown. Whether `PeriodicTimer` with a fake `TimeProvider` works in the rig's cells has not been compiled. The other lanes' real owned lists are unknown.

## Outside the fences
None. Reads: the commission, DRAFTER_RULES, P1/P2 probes, the template kit and its sidecar, the B3035A kit (its paths line and grep only), the OXPd_2 CLAUDE.md, CLARIFICATIONS (grep plus lines 2710-2716 and 3525-3545), three cards by `show <id>`, model-routing (grep), models_latest.json, and the repo by `gh api -X GET` and `git ls-remote`/`config` (read verbs). Writes: these two files and the sidecar. I moved my own first sidecar (written before a wording fix) to the scratchpad; it was not deleted. No Azure, tenant, device, board or message action.

DRAFTER B3057D: DONE
