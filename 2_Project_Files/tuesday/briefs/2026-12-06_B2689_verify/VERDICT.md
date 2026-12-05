# VERDICT B2689: G2 docs gate of OXPd pull request 207 (seat X292, kit B2687A, lane DOCS), round 1 of 2

Gate: read-only Opus. Head `8cb7474ef07b9f2737360c5af31d2ef0fae0970e` on `cdd365488c9830c0f87d676967a0e047b38e6d12`; main now `11a39c026ac164f56d3b1ffc1fcde4537a7e8a06`. Read at 06:45 to 06:53 AEDT 2026-12-06. Git read verbs only, each with `--no-optional-locks`, in the seat's clone; `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`. Nothing written outside this folder and the scratch `fleet/state/s441/g2689/`. Evidence copies in `evidence/`.

## Sources read whole (Read tool)
- The diff `cdd36548..8cb7474e` (114 lines; 3 files, +44 -8). The three READMEs at the head (Lab oxpd1 385 lines, Hub 58, SharePoint 79), plus `src/Datasec.Suite.Lab/README.md` (56). PR 207's body (19 lines). The seat's STATUS (113 lines) and `reading.md` (57 lines). The kit (221 lines). BACKLOG items 368, 370, 351, 152 (and control 369) whole.
- Code at the head: `Oxpd1Command.cs` 170-279 and 1255-1465 (whole verb and parser), the read parser (`Parse`, lines 31-167 by awk), `HostWord` :20; `ServerHost.cs` 150-225 and every `#if`/`#endif` (lines 2/5, 14/16, 52/55, 90/100, 188/191); `SignInRoutes.cs` 1-175; `PanelRoutes.cs` 780-815; `SharePointRoutes.cs` 455-531; `RunRecorder.cs` whole (97); `LabFiles.cs` 400-480; `Oxpd1Client.cs` 20-82 and 183-272; `Oxpd1Scan.cs` 55-80, 630-730 and the grep of its kinds; `Oxpd1ScanProfileTests.cs` whole (157); the Server csproj 15-45.

## The diff against GitHub's compare (Source 1)
- Local `git diff cdd36548..8cb7474e` and `gh api -X GET .../compare/cdd36548...8cb7474e`: compare `status ahead, ahead_by 1, behind_by 0, total_commits 1`; per file the +/- line lists are IDENTICAL (in-process comparison: True for all 3 files, 42, 5 and 5 changed lines); blob sha at the head equals compare's for each file (`75180bd8`, `ac142df8`, `bc4cbf94`). `pulls/207/files` gives the same three rows and shas; PR: 1 commit, 3 files, +44 -8, not draft. **They agree.**

## Main's move (11a39c02)
- `commits/11a39c02`: one parent `cdd36548`; six files, all under `src/Datasec.Suite.Mailflow/` (4) and `tests/Datasec.Suite.Mailflow.Tests/` (2) (`evidence/main_11a39c02_files.txt`). None of the three READMEs, none of the code files this change describes (`ServerHost.cs`, `SignInRoutes.cs`, `PanelRoutes.cs`, `SharePointRoutes.cs`, `Oxpd1Command.cs`, `LabFiles.cs`, `RunRecorder.cs`, `Oxpd1Scan.cs`, `Oxpd1Client.cs`, the scan-profile tests). `compare/cdd36548...11a39c02` lists the same six. **It touches no path or line this change relies on.** PR `mergeable_state` read `blocked` (checks pending).

## Q1: does each changed sentence say what its code does at the head?
- **Hub (368), `GET /oxpd1/signin` in both editions:** `ServerHost.cs:188 #if !SUITE_EDITION_OXPD1` closes at `:191 #endif` (only the two OXPd 2 posts inside); `:193 app.MapGet(Oxpd1SignInRoutes.StartPath, ...)` is outside every `#if` span (the five spans listed above). `SignInRoutes.cs` is under `Oxpd1/`; the oxpd1 edition removes only `Oxpd2/**` from compile (csproj). The flow is registered outside `#if` (`ServerHost.cs:103`, after `:100 #endif`). TRUE.
- **H1 exactly when the host refuses a setting:** `SignInRoutes.cs:137 catch (Exception missing) when (IsMissingSetting(missing))` -> `:140 RenderAsync(context, PanelRoutes.SignInPrompt)`; `IsMissingSetting` (:154-165) walks the inner-exception chain for `SuiteHostException` of any kind and any key. The flow resolves `EntraSignIn` lazily (`Func<EntraSignIn>`, `ServerHost.cs:103`), so the refusal surfaces inside `flow.Start` (:130), not at parameter binding. Other exceptions: `Oxpd1SignInFull` and `EntraException` `TooManyPending` -> 503 TryLater error page (:132-135); any other -> host 500. `PanelRoutes.cs:797 SignInPrompt` = `SignInPromptPage.Render(new SignInPromptView(false, false, true), PanelProfile.Standard)`: H1, Microsoft only, Standard, as the sentence says. Landed cells pin the page and the log line (`SignInCellTests.cs:431`, `:876`, `:959`). TRUE ("a setting" is if anything more exact than item 368's "a sign-in setting": any key is caught). Not stated, and need not be: before that branch the route answers 403 (not HTTPS), 400 (not one valid context header) or 429 (rate) (F7, Info).
- **SharePoint (370):** `SharePointRoutes.cs:529 ^-?[0-9]{1,15}(\.[0-9]{1,15})?\z`, applied to Number and Currency (:487-497), empty text writes nothing (:489-492). README: "an optional leading minus and 1 to 15 digits, then optionally a point and 1 to 15 digits". Matches exactly (minus optional; 1-15 digits; optional point plus 1-15). TRUE.
- **scan-profile (351):**
  - Order of reads: `Kinds` = Basic, File (:1361); calls built in that order (:1435), loop (:1436). Basic carries `transmissionMode` = `Job` (`Oxpd1Scan.cs:67`, envelope :843). TRUE.
  - Defaults `Pdf` / `Color` (:1273, :1276); rule `OptionWord` 1-64 `char.IsAsciiLetterOrDigit` (:1347), else usage error (:1307-1311 -> :1373, `UsageError = 2`, `CommandRegistry.cs:37`). Tested SP04 (`Pdf A`, 65 chars). TRUE.
  - Pin required: `read.Pins.Count == 0` -> usage error (:1338-1341); `--read` refused (:1299-1302); both tested SP04. Pins at most two by the shared parser (:70). Every other option through `Oxpd1ReadOptions.Parse` (:1332), host by `HostWord` (:20, :41). TRUE.
  - Password: `CredentialsFile.Read` (:1411) before the client is made (:1418-1425): exit 7 before any connection. TRUE.
  - No credentials on discovery: `GetDiscoveryTreeAsync` passes the password to `SendAsync` only for scrubbing; `Authorization` is set only when an envelope exists (`Oxpd1Client.cs:193-201`), the tree is a GET with no envelope (:80). Tested SP01 (`stub.Seen[0].Authorization` null). TRUE.
  - Non-pin cert on the tree stops before the password: :1428-1431 exit 4, before any scan call; other tree outcomes printed (:1427) and the run goes on. TRUE (exit 4 here not covered by a scan-profile cell: DERIVED).
  - Basic for `admin`: `SendAdminReadAsync` with `AdminUser = "admin"` (`Oxpd1Client.cs:29`, :132-143); each executed call sends ONE request (caller summary `Oxpd1Scan.cs:634-636`). Tested SP01 (2 requests carry the password).
  - Refused first read does not send the second: 401/403 `return` at :1451-1453; tested SP03 (401, 403: one password-carrying request, File read absent). SOAP pin -> 4 (:1454-1456); any other end, including Answered without a profile (`Finish` makes it MalformedAnswer), -> 8 (:1457-1459); tested SP03 (500) and SP05. No retry: no loop around :1444. TRUE.
  - Output lines: `ProfileLines` (:1404-1406) one line per list `profile <kind> <name> <values>` comma-joined, then `fileTypesByColorMode` lines. Tested SP01 (30 lines; the file profile's password flag not printed). TRUE.
  - Exit codes 0 (:1463), 2, 4, 5 (:1383-1387), 6, 7, 8, 9 (:1376-1380); constants :188-206. No other return path (the caller throws only on cancellation, `Oxpd1Scan.cs:634-636`). TRUE.
  - Run folder's two files: `oxpd1-client.log` (:1425) and `summary.txt` (:1392, `RunRecorder.cs:95-96`); the verb calls no `recorder.Record`. TRUE for a run that reaches the client; see F3.
  - "a call of any other kind is refused before it is sent (exit 8)": :1438-1442 returns `ReadFailed` (8) before `CallAsync`. TRUE as code; unreachable with the two fixed calls, pinned as a function only (SP02). See F4.
- **undo-owed Limits (152 README half):** `LabFiles.cs:445-454` names a folder unreadable only when `EnumerateFileSystemEntries`/`MoveNext` throws; `:456-459 if (!File.Exists(path)) continue;` skips it as a folder without a list; `RunRecorder.cs:42 Directory.CreateDirectory(full)` with no mode. TRUE as the code reads it; the operating-system half is not pinned by a landed test (F1).

## Findings
**F1 Minor: the 152 Limits line states a runtime outcome no landed test pins at the head, with no UNMEASURED mark.**
- FOUND: Lab oxpd1 README :346-349 (and the pointer :205) say a run folder with read but not search permission "is not named unreadable ... skipped ... `nothing is owed` and ends with exit 0" as fact. At the head this rests on (a) the code path (DERIVED) and (b) .NET enumerating an r-without-x folder without throwing and `File.Exists` returning false. The only landed cell for unreadable folders sets `UnixFileMode.None` (`Oxpd1WriteTests.cs:574`), which is the OTHER shape. Item 152's .NET measurement was at main 504ca043, before the enumeration lines 445-453 were added (BACKLOG 152, kit FACT 9); the kit's FACT 9 and the seat's STATUS (OUTSIDE THE FRAME iii) both call the .NET half UNMEASURED, but the frozen sentence does not say so, unlike the file's other limits.
- TESTED: the code path by reading; the test census below. NOT tested: no run of .NET on such a folder (no build or test run in this gate).
- HOW: `git grep -n -i 'UnixFileMode\|search permission\|cannot be opened' 8cb7474e -- tests/Datasec.Suite.Lab.Tests`: 8 lines, the unreadable-folder cells at `Oxpd1WriteTests.cs:543-586` all `UnixFileMode.None` (positive control: the same grep finds `LabCertTests.cs:70` and `HygieneTests.cs:171`); `search permission` on 0 test lines.
- Fix (a later text change, not blocking): end the Limits line with "(the code's path; how .NET enumerates such a folder at this head is UNMEASURED)", or land 152's code half with a cell.

**F2 Info: "only a mode changed by hand makes this shape" is narrower than the cause set.** A umask without the owner's search bit (for example 0177 gives 0600 folders from `Directory.CreateDirectory`), or any folder put inside the session folder by something other than the lab, makes the same shape. The words are item 152's own ("only a hand-changed mode"). HOW: `RunRecorder.cs:42` (no mode argument, so umask applies); `LabFiles.cs:435` reads every folder `Directory.GetDirectories(sessionFolder)` returns, lab-made or not.

**F3 Info: the run folder sentence holds for runs that reach the client.** A run ending exit 7 has made the folder (:1383) but not the client (:1411-1416 return before :1425), so it holds `summary.txt` only. HOW: reading :1383-1425; NOT run.

**F4 Info: the exit-code list's 8 ("a read not answered with a profile") does not name the other-kind refusal that the opening paragraph gives exit 8.** The path is unreachable (calls fixed at :1435) and pinned only as `Refuses` (SP02). Consistent in substance.

**F5 Info: item 152's closure condition.** Its "Why deferred" ends "name it unreadable; or name the shape in the README's Limits; this item stays open until one lands": the Limits half meets its own text. The PR body's "152's code half stays open" is the kit's framing (D6), not the item's; the records pass decides whether 152 closes or a code-half item is split out. HOW: `backlog_items.txt` line 4.

**F6 Info: pre-existing text outside the diff, not made inconsistent by it.** `src/Datasec.Suite.Lab/README.md` names no `echo` verb (`echo` 0 occurrences; controls `scan-profile` 1, `undo-owed` 1) and describes `oxpd1 write` as agent and Test service writes only (no CA certificate or button writes; `certificate|button` appear only for probe/lab-cert lines 26-56). The oxpd1 README's Limits :298 "Not run against a device" sits beside :52-55 "MEASURED on one device ... M577" (both at BASE). Neither is caused by PR 207; candidates for the records pass (a narrow BACKLOG grep found no open item naming them; not exhaustive).

**F7 Info: the hub sentence's condition omits the route's earlier answers** (403 not HTTPS, 400 context header, 429 rate, `SignInRoutes.cs:104-125`). The sentence is about which page is served, so this is completeness, not error.

## Q2: claims wider than code or a landed test (census)
`grep` of the 44 added lines for `only|never|every|nothing|no other|any other|all`: 15 hits (positive control: the same regex over the 8 removed lines, 4). Each checked: "write nothing to a device" (scan-profile: only the two reads) TRUE; "takes its host ... only as printable ASCII" (shared `HostWord`) TRUE; "not named unreadable" -> F1; "writes nothing ... owes no undo ... no other scan call ... any other kind is refused" TRUE (F4); "Every other option is `oxpd1 read`'s" TRUE (the parenthesis is a partial list; `--run`, `--credentials-file` also shared); "any other end of that fetch is printed and the run goes on" TRUE; "nothing is retried" TRUE; "any other end with exit 8" TRUE; "`nothing is owed` ... exit 0" -> F1; "only a mode changed by hand" -> F2; "tested against the stub on 127.0.0.1 only" TRUE (test class summary :10, every SP cell uses `Oxpd1Stub`); "check box only as `yes`" (unchanged clause) TRUE; "it serves no other page of this folder" TRUE (`ErrorPage.cs` is in `src/Datasec.Suite.Panel/`, not `Hub/`; `ls-tree`).

## Q3: other sentences now inconsistent (census)
Over the three files and `src/Datasec.Suite.Lab/README.md`: `(five|six|seven|four|three) verbs|verbs? that|each verb|every verb|(`read``: hits only Lab oxpd1 :3 "Six verbs", :11 the device list with `scan-profile`, :287 "Every verb that takes `--run`" (scan-profile refuses a work-tree folder, :1376-1380: TRUE); `five verbs` 0 at the head (positive control: 1 at `cdd36548`). Verb lists naming `echo` with `read`/`write` but not `scan-profile` at the head: 0. The code's own verb word list (`Oxpd1Command.cs:273`) names six. The Lab README :30-32 sentence on scan-profile agrees with the new section. No sentence made inconsistent by this change (pre-existing items: F6).

## Q4: the items' texts
- 368 asks the hub sentence to name the start route "when a sign-in setting is refused": done (E1, with "in both editions"). Exactly this.
- 370 asks "the rule as the code reads it": done, matches the pattern. Exactly this.
- 351 asks six verbs/scan-profile named and "the verb's section, with its discovery tree read without a password, its two reads, its stop at the first refused password or answer that is not a profile, and its exit codes": every element present (:259-283) plus the Limits line. Exactly this (plus the Limits line the kit added, D5).
- 152: the README half (Limits line plus pointer) is the item's second option; no code changed (diff has no `.cs`). Correctly left open as code; see F5 on whether the item itself can close.

## Q5: check-runs on the head (GET at 06:52:37 AEDT; 12 runs)
| Name | Status | Conclusion | Suite |
|---|---|---|---|
| CodeQL | completed | neutral | github-advanced-security 128607891940 |
| Analyze (python) | completed | success | 128607728946 |
| Analyze (actions) | completed | success | 128607728946 |
| Analyze (csharp) | in_progress | - | 128607728946 |
| linux | in_progress | - | 128607735699 (pull_request run) |
| windows | in_progress | - | 128607735699 |
| rules | completed | success | 128607735699 |
| secret-scan | completed | success | 128607735699 |
| linux | completed | success | 128604157963 (push run 47560344204) |
| windows | completed | success | 128604157963 |
| rules | completed | success | 128604157963 |
| secret-scan | completed | success | 128604157963 |
CodeQL's summary check read `neutral` while `Analyze (csharp)` was still running: not waited on, per the commission. The pull-request run's linux and windows were in progress.

## PR 207 body, sentence by sentence
- "README text only (three files, no code, test, workflow or records change)": TRUE (3 `.md` paths, compare and `pulls/207/files`).
- "Owed items 368, 370, 351 and the README half of 152": TRUE (Q4).
- Lab bullet (six verbs; section with discovery fetch without credentials, two reads with the admin password, stop at the first read not answered with a profile, exit codes; Limits line stub-only; undo check's Limits names the list-but-not-enter folder, skipped as a folder without a list; "152's code half stays open"): TRUE as text (F1 on the Limits line's footing; F5 on the last clause).
- SharePoint bullet: TRUE. Hub bullet: TRUE.
- "Hosted push run 47560344204 on the head: linux and windows 5155 total, 0 failed; rules 162 tests, floor 162, 1129 files clean; secret scan clean": TRUE. Run GET: `head_sha 8cb7474e..., push, completed, success, attempt 1`; job logs by GET: linux `total: 5155` x2, `succeeded: 5151`, `skipped: 4`, `failed: 0`; windows `total: 5155` x2, `succeeded: 5134`, `skipped: 21`, `failed: 0`; rules `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1129 files)`; secret-scan `no leaks found` x3 (the other 3 `leaks found` lines are the planted controls, as STATUS says).
- "The branch sits on `cdd36548`; main has since moved by one commit that touches only `src/Datasec.Suite.Mailflow/` and its tests": TRUE.
- Files block "3 total, +44 -8, modified: 3 (3 product)": TRUE.

## Grade count
Blocker 0, Major 0, Minor 1 (F1), Info 6 (F2 to F7).

GATE B2689-X292: GO WITH FINDINGS
