STARTABLE: YES (once S8 names the owner of the shared files; see Q2 and Q3)

# B3057B drafter report: lane B, the real Universal Print held-jobs source (seat X469)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057B_SEAT-X469_oxpd-up-cloud-held-jobs.md` (18309 B) + `.measured` (4842 B). `stamp_check.py <kit>` rc 0 in launch mode; with `STAMP_CHECK_REPO` set to the drafter's tarball of main it is also rc 0 (READ-LIST over the cap, passes on RANGES: kit + whole-read files 66377 B). Drafted Fri 11 Dec 2026, reads from 17:03 to 17:10 AEDT (by `date`).

## BLUF
1. Main is `111a61569bf4e4625b97947ef26a22d304795754` (PR 306), read by `gh api -X GET repos/datasecau/OXPd_2/commits/main` at 17:03:26. It is the same sha the commission names.
2. The kit is a DESIGN kit, not an edit table. Lane B is new code (four source files, three cell files, two library additions). The seat writes the code against a closed design (7 properties) and named cells (CH01-CH11, GJ01-GJ05, CD01-CD05), with 5 predicted mutants. The drafter compiled and ran nothing.
3. **How the host chooses among the three sources:** the lab key `Suite:UniversalPrint:LabHeldJobs` stays exactly as it is. A NEW key, `Suite:UniversalPrint:CloudHeldJobs`, uses the same grammar. If neither is on, the source is `NotWiredHeldJobs` (the default, unchanged). Lab `on` gives `LabHeldJobs`. Cloud `on` gives `CloudHeldJobs`. Both `on` refuses the build by the cloud key. All of this is coded inside `PanelHeldJobSource.Read`, so `ServerHost.cs` needs ZERO lines: its line 143 already registers `Read`'s factory. LB01 (the default) stays byte-for-byte, and new cell CH01 proves the default again with the cloud key absent.
4. **Step 6 goes to lane A, not B (decided by census):** the commission gives lane A "P2 steps 3-7", and step 6 (the real `ICloudDeviceTokenIssuer` and signer) is inside that range. Lane B takes `ICloudDeviceTokenIssuer` from the container at first use. Until lane A's issuer lands, every call fails as the not-wired source does (cell CH07). Q1.
5. Shared files: `ServerHost.cs`, `PanelRoutes.cs`, `UniversalPrintRoutes.cs` and options classes all get 0 lines. The kit DOES need three shared build files: one line in `Datasec.Suite.Server.csproj` (a reference to `UniversalPrint.Cloud`) plus the two lock files that a restore regenerates. Lane A likely touches the same three. It also needs two library files that lane D (Direct) will likely want: `IppAnswerReader.cs` (a new Get-Jobs reader) and `CloudIppClient.cs` (a new document read). These are Q2 and Q3, for slot S8. **HEAVY.**

## Facts re-measured (instrument; control)
- Source tarball: `gh api -X GET .../tarball/111a6156...` in the scratchpad. Blobs match the `contents` shas for `LabHeldJobs.cs` (8911556ff3) and `CloudIppClient.cs` (cd36c2afd4).
- Owned BASE blobs (`git hash-object` on tarball files; first 10 hex): LHJ 8911556ff3, IAR 1a2b9a0989, CIC cd36c2afd4, SCP 37bdf58cbb, SLK 51fe5908db, TLK 31a2990949, RRM cfbb417b1c.
- Absence at BASE of the 7 new paths (`test -e`): all absent. Control: `LabHeldJobs.cs` EXISTS. The new type names `CloudHeldJobs`, `ICloudJobDelivery`, `IPanelSessionUser`, `CloudPrinters` each give 0 files under `grep -rl -F` over src+tests. Control: `IppPanelPrinter` gives 3.
- No Get-Jobs answer reader: `grep -c -i GetJobs IppAnswerReader.cs` gives 0 (control FetchJob 1).
- `CloudIppClient` returns the packet only. Lines 84-117 dispose the response, so no document can be read through it.
- No Server file uses the cloud client or the builders: `grep -rl -i 'CloudIppClient|IppRequestBuilder' src/Datasec.Suite.Server` gives 0 (control LabHeldJobs 3).
- The Server csproj has no Cloud reference (0; control Jobs.Transport 1, at line 18). The lock files that list `datasec.suite.server` are only `tests/Datasec.Suite.Server.Tests/packages.lock.json` (the census over every `packages.lock.json`; control: `datasec.suite.adminapi` found in AdminApi.Tests' lock).
- `PanelSession` holds no UPN or mail (0 in lines 154-260; control `internal string Device` 1). The UPN and mail are read only at sign-in, by the Graph `me` GET (`SignInRoutes.cs:76`).
- `IPanelPrinter.PrintAsync` returns `Task`, with no job id (`PanelPrinter.cs:11`). Its job name is "OneDrive document" (:37) and its comment says "No tracking poll follows" (:28).
- Open PRs: 0. `matching-refs/heads/b3057` 0 (control `heads/b3050` 1). dotnet `.tools/dotnet/dotnet --version` gives 10.0.404.
- Cards (read with `decision_queue.sh show <id>` into scratch, id-filtered): d4-1127 ruled a (a separate test registration); device-code-admin-registration-1203 ruled a; cancel-during-redeem-1210 ruled a. None of the three rules on a held-jobs design point. They are lane A's and lane C's.
- CLARIFICATIONS (`/usr/bin/grep -n -i` on originating/user match/get-jobs/held job/job source): no ruling of the product owner on which user field the cloud reports, the call order, or the post-delivery status. C-393 (the coordinator's call, not his) says the cloud code is built against fakes. The architecture (`02_architecture.md` 5.6.5, line 563) says the user rule is fixed after spike S9. So Design 4's user form is a setting with a default (Q5).

## D-decisions (the drafter's; Tuesday may overrule)
- D1: a separate key, not a third value of the lab key. This keeps LB01-LB04 unchanged and makes "default unchanged" provable by an untouched cell.
- D2: a new delivery seam (`ICloudJobDelivery`, returning the device job id) instead of editing `PanelPrinter.cs`. `PanelPrinter.cs` is used by the OneDrive print path, and it cannot feed the job map.
- D3: user names come from ONE Graph `me` GET per list and per release, through `SessionGraphTokens`, with no caching and no change to `PanelSessions.cs` (lane C's area).
- D4: no ranged resume in this kit. One bounded document read; `ResumableDocumentStream` comes later.
- D5: a list prints, acknowledges and updates nothing. Every release re-checks the user against Fetch-Job before any fetch of the document.
- D6: a job map plus a sweep `ITimer` owned by the source. There is no `Remove` caller, because no completion tracking exists.

## Q-questions for Tuesday (each with a default)
- Q1 Step 6 owner: (a, default) lane A builds the real issuer and signer, and B takes the interface from the container; (b) B builds it too (more paths: `UniversalPrint/Registration/**` overlaps lane A).
- Q2 Shared `Server.csproj` + `Server/packages.lock.json` + `Server.Tests/packages.lock.json`: (a, default) B lands first with the Cloud reference, and lane A rebases, adds its AdminApi line and regenerates both locks; (b) A first, B rebases; (c) one lane adds both references.
- Q3 `IppAnswerReader.cs` and `CloudIppClient.cs`, which lane D (Direct) also needs for Get-Jobs and Fetch-Document: (a, default) B owns them and D builds on B's merge; (b) D owns and B waits.
- Q4 Where (device, flavour) maps to a registration and a printer id: (a, default) the config rows `Suite:UniversalPrint:Cloud:Printers:n:*` now, which lane A's registry replaces or feeds later; (b) wait for lane A's registry interface (B blocks on A).
- Q5 The user value form: (a, default) `UserUriForm` = `bare`, configurable to `mailto`, with both UPN and mail candidates on; UNMEASURED until a real job (spike S9). (b) `mailto` default, as Workpath's request form.
- Q6 After the printer takes a job: (a, default) Update-Job-Status `processing` / `job-printing`, with the map entry kept until the sweep; (b) report `completed` at once (Workpath reports completed only on its job-complete event, A3 4.2.7 item 6).
- Q7 Flavour: the one `IPanelHeldJobs` serves both the pick page and today's Ask pull dialog. (a, default) both read the `_Secure` printer in this kit, and lane C's Pull-at-sign-in constructs a Pull-flavour instance (the class takes a flavour); (b) route the pull dialog to `_Pull` now (touches `UniversalPrintRoutes.cs`, lane C's).
- Q8 Model and size: (a, default) Opus (`claude-opus-5-5`, `models_latest.json` levels.opus; OXPd_2 `CLAUDE.md` line 7: every agent on the newest Opus, C-56), `BRIEF_SEAT_LEVEL=opus`; kit 18309 B accepted (over the 6-10 KB aim, because the design has to be closed).

## Chain inputs (Rule 4)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, Stamp slots, `<src>` | BASE / Tuesday |
| 1 | `<src>` tools, message text (in kit), BASE | BASE |
| 2 | DESIGN, BASE files | kit, Step 1 clone |
| 3 | cell files (Step 2), seams compiled | Step 2 |
| 4 | code + cells | Steps 2-3 |
| 5 | owned list (Step 1), lock files (S8 restore) | Steps 1, 4 |
| 6 | message file (Step 1), added lines (Step 5) | Steps 1, 5 |
| 7 | commit (Step 6), S2 values | Step 6, Stamp |

## UNMEASURED
Every call shape and answer of the print service. The order Fetch-Job, Acknowledge-Job, Fetch-Document, Update-Job-Status comes from a reading of Workpath (report A3), not from a measurement. Also unmeasured: which field holds the user; whether Graph `me` succeeds under the panel session's scopes at list time; the mutant reds and the totals (predicted from reading, never run); the compile of anything the seat writes; the device render.

## Outside the fences
Read-only: OXPd_2 `CLAUDE.md`, `CLARIFICATIONS.md` (grep plus C-14, C-282, C-393-395), `Design/02_architecture.md` (grep, 5.6.5), and `Analysis/A3_*.md` lines 195-245, all inside the OXPd_2 project. Also the PH kit B3035A (its alias line) and the B3050A template + `.measured`. Repo reads: GET only (commits, tarball, contents, pulls, matching-refs). `git hash-object` ran on scratchpad files only (no `-w`, no project repo). Three cards were read by `show`, never `list`. Nothing was compiled or run; no lock was held; no Azure, tenant, device, board or message action. No WEDNESDAY/FRIDAY tree, scoreboard, `briefs_staged` or ledger was read. Scratch: `/private/tmp/claude-501/s/553068465521/scratchpad/b3057b/`.

DRAFTER B3057B: DONE
