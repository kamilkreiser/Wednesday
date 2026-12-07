# VERDICT B2779-X338: G1 SECURITY gate, round 1 of 2

Gate: read-only, claude-opus-5-5. Written after the 02:24:34 AEDT clock read, Tue 2026-12-08 (read when this folder was made).
HEAD `524501b6f9352df6786b2f2df1c30e56a8f3585c` on `b2776/x338-gate-followups`, BASE main `60fa4c8a9fe0ce20380b2f9176066dca18e84707`.
The seat's STATUS last line at start: `READY B2776-X338: 524501b6f9352df6786b2f2df1c30e56a8f3585c` (as the commission expects).
Folder used: `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2776-x338/clone'` (present).
Read whole: the commission, kit B2776 (S1-S7), VERDICT-X334 (B2773), VERDICT-X333 (B2774), the seat STATUS, and the diff `60fa4c8a..524501b6` (9 files, 112 added, 21 removed; all 9 M).
File:line references are at HEAD `524501b6` unless they say BASE.

## FOUND

| # | Sev | Where | Finding | Instrument |
|---|---|---|---|---|
| G1 | Minor | `src/Datasec.Suite.Server/README.md:461` (unchanged line) | The scan-result route paragraph still says "another 4xx ... refused, a 5xx, time-out or unread answer not confirmed". After this commit a 416 is NotConfirmed (`ScanRoutes.cs:176`), so "another 4xx refused" is no longer true for 416. 408 is covered by the word "time-out", but the status is not named. Fix: one clause naming 408 and 416 as not confirmed. It is documentation only and changes no behaviour. | git show, git grep |
| G2 | Info | `ScanRoutes.cs:164-165` (summary) against `GraphClient.cs:273-287` and `:528` | The summary says a 408 or 416 "that ends the upload once its retries are spent" is NotConfirmed. The arm (`:176`) matches **any** `GraphCallException { Kind: HttpStatus, 408 or 416 }`. Two cases differ from the summary. (a) A 416 on the status read (`readStatus` true) fails at `:285-287` at once, with no retries spent. CR08 `range416` takes this path: the fake answers 416 to every piece and status read (`PanelFakes.cs:92-93`). (b) A non-upload call, such as createUploadSession, throws `HttpStatus` for 408 or 416 at `:528` with no retry. In each case the result is the conservative "not confirmed; check the place", never a success. Text precision only. | Read GraphClient.cs 147-160, 240-315, 460-530 |
| G3 | Info | `ScanResultRoutesCellTests.cs:148-149` (STATUS D4) | CR07 now takes `(string path, bool inFolder)` from `DonePlaces`. The method name is unchanged, but the three landed rows' display names gain `inFolder: False`. This is not a renamed or weakened cell: the body's asserts at `:157-181` are byte-identical to BASE apart from the start line `:155`. | git diff |
| G4 | Info | `UploadResultPage.cs` C7 note in kit | `mStoredFailed` would also red CR09 (Server.Tests), but mutants_c3 runs only the row's suite. CR09's pin of the new line (`:266`) red at Step 3 on BASE's product (STATUS Step 3: CR09 `[FAIL]` at `:266`). Consistent with C7. | STATUS, seat logs |
| G5 | Info | NOT TESTED | The panel fit of the 78- and 110-character texts on the M577 is UNMEASURED (S4 says so). No CodeQL check ran on this push: it is owed on the pull request. | gh api GET |

No Blocker. No Major.

## ANSWERS (from code, file:line at HEAD)

1. **Scope.** There are 9 files, all M, and they are exactly the kit's owned set. `EntraOptions.cs`, `GraphClient.cs`, `PanelRoutes.cs`, `SharePointRoutes.cs` and `PanelFakes.cs` are not in the diff (`--stat`).
   - Entra: only E19 rows were added (`EntraTests.cs:578-579`, `:595-596`), with no product change.
   - Each change answers its finding:
     - F1: the `EN/README.md:88-89` sentence.
     - F2: E19 `dotless` and `latest`.
     - F3: `EN/README.md:80-82` and `SV/README.md:557`.
     - FOUND 1: the `ScanRoutes.cs:176` arm, CR08 `timeout408` and `range416`.
     - FOUND 2: `UploadResultPage.cs:39-46`, the two keys in `CommonStrings.cs`, CR09 `:266`, and P03, P16 and P20.
     - FOUND 3: CR07 `DonePlaces`.
   - Nothing beyond these changed.
   - README sentences against the code:
     - The seam sentence is true. `EntraOptions.cs:157-161` has no `#if`, `DEBUG` or `Conditional`. The authority comes only from configuration: `SuiteHostOptions.cs:103` → `LibraryWiring.cs:138-160`.
     - The DoD/`Custom` sentence is true:
       - `PresetAuthorityHost` throws for DoD and `Custom` (`EntraOptions.cs:111-116`), so `LibraryWiring.cs:151-155` refuses when the setting is absent;
       - when the setting is present, the cloud is not consulted (`LibraryWiring.cs:138-143`);
       - a listed host is accepted (`EntraOptions.cs:45`, `:158`).
2. **Security (authority).**
   - Every landed E19 row is kept. The only E19 changes are the 4 added lines; no landed row or arm and no `Assert.ThrowsAny` changed.
   - `dotless` (`https://eviltest/`) is refused by the product today:
     - `eviltest` does not end in `.test` (`:22`, `:161`);
     - it is not listed (`:63-64`).
   - `latest` (`https://login.example.latest/`) is refused for the same reasons. Both rows pin the dot.
   - Under the `mSeamDot` mutant (`".test"` → `"test"`), both rows red (seat log `mt-mSeamDot.log`: E19 `dotless` and `latest` `[FAIL]`, Total 140 Failed 2). On BASE's tests the same mutant read `red NONE` (Step 2 gap), so the gap is closed.
   - The authority still comes only from the operator's configuration (`SuiteHostOptions.cs:103`, unchanged). No request value reaches `EntraOptionsOf` (`LibraryWiring.cs:132`).
   - The `SV/README.md:557` row now states the rule the code applies: `KnownAuthorityHosts`, compared whole (`:158`, Ordinal `Contains` on `IdnHost.ToLowerInvariant()`), on the default port (`:45` `IsDefaultPort`). It also points to the `.test` seam (STATUS D3). That pointer is needed, because the list alone would be untrue (`:161`).
3. **`CauseOf`** (`ScanRoutes.cs:171-181`):
   - The new arm (`:176`) matches only `Kind: HttpStatus` with `StatusCode` 408 or 416.
   - It sits after 409 and 403 and **ahead of** the below-500 arm (`:177`), as designed.
   - Every other 4xx still reaches `:177` and is Refused (CR08 `refused400` is unchanged). 409 and 403 keep their arms.
   - 5xx is unchanged: `:177` is guarded by `< 500` and falls to `:179`, NotConfirmed (CR08 `unconfirmed500`).
   - 429 arrives as Throttled (`GraphClient.cs:299`, `:314`) and is unchanged.
   - Can the client choose a value that reaches the new branch? No. The status comes from Microsoft's answer:
     - the upload address comes from Graph's createUploadSession answer;
     - neither the printer nor the panel user sets a Graph status.
   - Under `mTimeoutRefused` (the arm removed), only CR08 `timeout408` and `range416` red (`mt-mTimeoutRefused.log`, Failed 2). See G2 for the summary's wording.
4. **Count line** (`UploadResultPage.cs:36-46`):
   - `failed = Failed.Count - notConfirmed - stored` (`:39`), so a stored file is never counted as failed.
   - The switch uses `FinishedStored` and `FinishedUnconfirmedStored` only when `stored > 0`: the arms `(0, _)` and `_` follow `(0, 0)` and `(_, 0)`.
   - When `stored == 0` the line equals BASE's: `failed == Failed.Count - notConfirmed`, and the totals in `CommonStrings.cs:215-223` are the same.
   - The tag (`:38`) is unchanged; it is not in the diff.
   - The words in `CommonStrings.cs:165-166` equal kit S4 / FOR TUESDAY character for character. They are 78 and 110 characters long (measured by python).
   - The line holds only integers (`string.Format` with the invariant culture) and is HTML-encoded by `PanelHtml.Text` (`:48`). No name or path from any request is in it.
   - P16 49 is justified: 2 keys were added to `CommonText`. The out-of-range control `(CommonText)99` (`CommonPageTests.cs:307`) still holds.
5. **Done from a folder:**
   - OneDrive: the Location is `PanelRoutes.cs:363`, built from `folderText` only after `FolderOf` (`:356`, `:765-766`: `TryGetItem` on the session's own Ordinal item table `PanelSessions.cs:157`, and the item must be a folder) passed. An unknown handle is 404 at `:357-361`, before any start.
   - SharePoint: `SharePointRoutes.cs:433-437`, after `LibraryOf` (`:382`, `:444-454`). The site, library and folder handles each go through `TryGetRef` with its kind on the session's own table (`PanelSessions.cs:161`), the owner chain is checked, and the folder passes `FolderOf` (`:578-589`).
   - Done's 303 writes the stored `DoneTarget` (`ScanResultRoutes.cs:81`). The outcome is keyed by the session.
   - Both new CR07 rows assert that the 303 Location equals that folder place (`:178`). `mOdFolder` and `mSpFolder` each red only the matching `inFolder: True` row (seat logs).
   - No client-chosen value reaches the 303 beyond a handle the session itself issued, which is landed behaviour.
6. **Landed cells:**
   - Nothing was deleted or renamed (G3).
   - CR07's three landed rows run as `(path, false)` with every assert kept.
   - CR08's landed rows and their expectations are unchanged. `unconfirmed500` only gained `or "timeout408" or "range416"`.
   - CR09 changes its pinned line by design.
   - P03 gained 2 rows; the landed rows are unchanged.
   - P16 went from 47 to 49 (justified in item 4).
   - P20's landed asserts are kept and 3 asserts were added.
   - The five mutants were read from the seat's own logs (`.tools/b2776-x338/logs/mt-*.log`, `[FAIL]` lines) and the mutant rows (`scratch/mutants_x338.json`). Each reds exactly its expected set:

| Mutant | Red in its log |
|---|---|
| `mSeamDot` | E19 ×2 |
| `mOdFolder` | CR07 OneDrive in a folder |
| `mSpFolder` | CR07 SharePoint in a folder |
| `mTimeoutRefused` | CR08 408 and 416 |
| `mStoredFailed` | P03 ×2 stored, and P20 |

   - Each `mb-` build reads `0 Warning(s)` and `0 Error(s)`. `s5-mutants.out` reads `MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal`. These runs were RELAYED from the logs, not re-run.
7. **Text:**
   - The 112 added lines were grepped for `B27nn|x33n|seat|tuesday|wednesday|kam|kreiser|kamil`, case-blind: 0 hits (control `stored`: 27).
   - The commit message, with the same pattern: 0.
   - READMEs: true to the code except G1 (a line not in the diff).
8. **Hosted** (re-read by GET):
   - Run 47850774561: ci, push, attempt 1, completed **success**, branch `b2776/x338-gate-followups`.
   - 4 check runs on `524501b6…`, all completed success: windows 146738547775, linux 146738547771, rules 146738547768, secret-scan 146738547074.
   - Job logs (fetched into the scratchpad):

| Job | What the log shows |
|---|---|
| linux | `total: 5650` ×2, `succeeded: 5646`, `skipped: 4`, `failed: 0`, `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`, `0 Warning(s)`, `0 Error(s)` |
| windows | `total: 5650` ×2, `succeeded: 5629`, `skipped: 21`, `failed: 0`, `GUARD: clean (49 files)` and `(47 files; edition oxpd1)`, `0 Warning(s)`, `0 Error(s)` |
| rules | `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1157 files)` |
| secret-scan | `no leaks found` ×3; planted controls `leaks found: 1` and `leaks found: 25` |

   - Main's push run 47843814383 (head 60fa4c8a, success) reads `total: 5642` and `RULES: clean (1157 files)`. 5642 + 8 new cases (E19 2, CR07 2, CR08 2, P03 2) = 5650, which matches.
   - Compare `60fa4c8a...524501b6`: ahead 1, behind 0, 9 files.
   - `main` is still 60fa4c8a; `matching-refs/heads/b2776` holds the one ref at 524501b6; open PRs: 0.
   - Every hosted figure in the STATUS matches.

## TESTED
- The diff `60fa4c8a..524501b6`, read whole.
- At HEAD:
  - `EntraOptions.cs:15-70` and `:100-170`;
  - `GraphClient.cs:140-160`, `:260-320` and `:470-530`;
  - `ScanRoutes.cs:155-185` and `:330-370`;
  - `ScanResultRoutesCellTests.cs:145-275`;
  - `PanelFakes.cs:80-105`;
  - `PanelRoutes.cs:330-372` and `:760-772`;
  - `SharePointRoutes.cs:360-454` and `:575-592`;
  - the `PanelSessions.cs` lookups and table comparers;
  - `UploadResultPage.cs:25-60`, `CommonStrings.cs:215-224`, `LibraryWiring.cs:128-165`, `SuiteHostOptions.cs:98-108`;
  - `SV/README.md:452-468` and `:557`.
- `git grep` for `GraphFailure.HttpStatus`, `CauseOf`, `FolderOf`, `DoneTarget`, `KnownAuthorityHosts`, `(int)CommonText`, and the 408/416/not-confirmed words in the Server README.
- The seat's mutant build and test logs, and its mutant rows.
- The name grep with a control.
- GitHub by GET: check runs, runs, the four job logs, main's run and its linux and rules logs, the compare, the refs, main, and open pulls.

## NOT TESTED
- No build, test run or mutant run (forbidden). The mutant and local results are RELAYED from the seat's logs.
- CodeQL (it runs on the pull request).
- The panel fit of the new texts (UNMEASURED).
- Microsoft's real 408 and 416 behaviour on upload sessions.
- Configuration outside the repository on any deployed server.

## HOW
- Read-only `git --no-optional-locks show/diff/log/grep` in the clone above.
- `gh api -X GET` (with `--allow-escape-sequences` for the job logs) under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Job logs saved only in the session scratchpad `/private/tmp/claude-501/s/907549532970/scratchpad/b2779/`.
- No write anywhere except this file and its folder. No `cd`, push, build or GitHub comment.

GATE B2779-X338: GO WITH FINDINGS
