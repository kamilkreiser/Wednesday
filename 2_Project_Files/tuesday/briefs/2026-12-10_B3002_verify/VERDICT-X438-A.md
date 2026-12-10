# VERDICT B3002A (whole-lane reader): X438, OXPd_2 Lane H part 1, at 73a0af43

Reader B3002A (claude-opus-5-5), Tuesday s536. Clock read by `date`: 22:01:14 first read, 22:05:09 at writing (AEDT, 2026-12-10).
Read whole: commission B3002, kit B2994B, drafter report B2994, BACKLOG items 132, 169, 193 and 202 (BACKLOG.md:1004-1010, 1299-1305, 1483-1489, 1554-1560), the diff f66bed94..73a0af43, the STATUS. Also read: the changed source ranges and neighbours at 73a0af43 (`MyDriveFiles.cs` 1-200, `MyDriveBrowser.cs` 1-30 and 236-275, `SharePointBrowser.cs` 118-180, the three READMEs' headings and limits, `SharePointFiles.cs` 268-300 and 355-370, `TeamsFiles.cs` 100-135, `GraphClient.cs` 495-530, `GraphResend.cs` whole, `ScanRoutes.cs` 230-300 and its failure map at 175-180, the fakes' rig classes), the lane's mutant program `scratch/mut.py`, its predictions and its logs.

## Facts verified at source
- Commit `73a0af43f148af090b44247a24f869bb935c4bab`, one parent `f66bed94546bdd586fe656365bc5563e577cfae3`, author and committer `kamil.kreiser@datasec.com.au` (MEASURED, `git log`). `range-diff` of the first commit 7cba8d7b on 3a52f970 against 73a0af43 on f66bed94 shows `=`: same change (MEASURED). f66bed94 changes only `src/Datasec.Suite.Adapters.Oxpd1.Agents/**` and its tests, none of the nine paths, the fakes or the Graph layer (MEASURED, `diff --name-only 3a52f970 f66bed94`).
- `diff --name-status --no-renames f66bed94 73a0af43`: exactly 9 `M` paths, equal to the kit's OWNED list and to `gate/owned_x438.txt` (MEASURED). 92 lines added, 11 removed. Added lines: non-ASCII 0, seat or B-number pattern 0, `git diff --check` clean (MEASURED).
- GitHub GET at 22:02:19: `matching-refs/heads/b2994b` = one ref, 73a0af43; main = f66bed94; compare ahead 1 behind 0, 9 files; open PRs 0; check-runs 4 of 4 completed success (secret-scan, windows, linux, rules), all in run 48528927729, push, attempt 1 (MEASURED).
- Job logs by `gh api --allow-escape-sequences .../actions/jobs/<id>/logs` (the local `gh run view` has no `--allow-escape-sequences` flag; the API call does): linux `total: 6249` x2, `failed: 0`, `skipped: 4`, `GUARD: clean (48 files)`; windows `total: 6249` x2, `failed: 0`, `skipped: 21`, `GUARD: clean (49 files)`; rules `RULES: clean (1217 files)`, `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`; secret-scan: the two `leaks found` lines (1 and 25) are its PLANTED-CONTROL steps, the real scans print `no leaks found` (MEASURED). 6249 = moved main's 6238 + 11; 1217 = the kit's 1216 + X436's added file (this commit adds no file).
- Code scanning: open alerts on the branch ref 0, analyses on the branch ref 0, open alerts on main 0 (MEASURED). The branch has no analysis: CodeQL runs on the PR, so the 0 on the branch is not a CodeQL read.
- Commit message equals `gate/commit-message-x438.txt` but for git's final newline; file sha256 3389993f...af9e as STATUS says (MEASURED).

## Red first and green, MEASURED by my own scratch run
Scratch copies (`git archive` of 73a0af43) under my session scratchpad; never the lane. The "red" copy is 73a0af43 with the three changed `.cs` source files taken from f66bed94 (so: f66bed94 source + the new cells). Each test project built (0 warnings, 0 errors) and its test executable run:
- At 73a0af43: OneDrive 98 / SharePoint 98 / Teams 196, failed 0 each.
- At f66bed94 + cells: OneDrive failed 1 = `FileTests.F07(shape: "nosize")`; SharePoint failed 1 = `SharePointTests.S06(shape: "blankweb")`; Teams failed 0. Exactly the kit's red.
- Mutants: RELAYED from the lane's logs, read by me (`logs/rm*-*.log`, the run on the moved main) and the program `scratch/mut.py` (each a one-line, count-1-asserted swap, undo the reverse): mSizeOptional red F07 nosize only; mBlankWeb red S06 blankweb only; mResendAll (GraphClient.cs:511 condition to `false`) red F15 429/503, S17 429/503, S18 429/503, U12 429/503 (each ~7 s) plus `ReconcileTests.UR01(throttled)` and `TeamsMessageTests.M12(429, 503)`, exactly as STATUS says. Not re-run by me.

## Rules, one by one
1. **Rule 1 (169)** MET. `MyDriveFiles.cs:141` is `if (entry.Size != length)`, same throw; `long?` null compares unequal, so a sizeless answer is MalformedItem. `MyDriveFiles.cs:99` and `README.md:77-78` of OneDrive say the size must be the length sent and a sizeless answer is refused, as SharePoint and Teams refuse it (true: `SharePointFiles.cs:288`, Teams README:69). The download text is unchanged in words (re-wrapped, STATUS D2) and the download code still takes a sizeless item (`MyDriveFiles.cs:187`), as the kit keeps it.
2. **Rule 2 (193)** MET. `SharePointBrowser.cs:158` uses `string.IsNullOrWhiteSpace`; SharePoint `README.md:45` says "absent, empty or only white space".
3. **Rule 3 (202)** MET. One bullet each (two wrapped lines, STATUS D1) in OneDrive `## Limits, said plainly` (README:47-48), SharePoint `## Limits` (README:141-142, session POST and fields PATCH) and Teams `## Limits` (README:147-148): not sent again, the layer's `NotResent` with that status, whether the service acted UNMEASURED. True against `GraphClient.cs:509-513` and `GraphResend.ByMethod`.
4. **Rule 4 (132)** MET. `MyDriveBrowser.cs:12-14` names `me/drive/root`, `me/drive/items/{id}`, `drives/{id}/root`, `drives/{id}/items/{id}`, each then `/children`, equal to `IsChildrenPath` at `MyDriveBrowser.cs:267-275`.
- Cells: F07 + `nosize` (201 file answer with id and name, no size; MalformedItem, 2 requests); F15 429/503 (NotResent, that status, 1 request); S06 + `absentweb` (null address, lists as `byname`) and `blankweb` (`Documents` elsewhere, `B` at `"   "`), both expecting `Synthetic.ListId`; S17 429/503 (one POST); S18 429/503 (columns read, then PATCH, 2 requests); U12 as F15. All as the kit wrote them. Totals +3, +6, +2 (MEASURED above).
- **Nothing beyond the rules changed**: every added or removed line maps to Rules 1-4 or to the kit's cells. No unruled change found.

## Findings
- **Minor M1 (DERIVED, read at source)** `src/Datasec.Suite.SharePoint/SharePointBrowser.cs:131-134`: the `FindLibraryListAsync` summary still says the web-address rule is "skipped when the library's is absent or empty". After Rule 2 the code also skips an address of only white space, as the README now says. The sentence is still true, but it is now narrower than the code. The kit ruled only SB:158 and SPR:44-45, so leaving it is not a breach, and editing it would have been an unruled change. Owed to a later round, or Tuesday may rule a one-line fold-in.
- **Info I1 (DERIVED)** A caller-visible change, as ruled (Q1 a). On the live scan-to-My-Drive path (`ScanRoutes.cs:275`), a stored answer with no size now throws `DriveFileException(MalformedItem)`. That maps to `UploadFailure.NotConfirmed` (`ScanRoutes.cs:180`), where before it counted as uploaded. The bytes may already be stored in My Drive when the panel says not confirmed. This is the same as SharePoint and Teams today. Whether Graph ever answers without a size is UNMEASURED. No other legal reply changes: the 202 cells pin behaviour already present at base, and Rule 2 changes only which list is found when the library's address is only white space.
- **Info I2 (DERIVED)** The OneDrive 202 bullet sits under the slice-1 heading `## Limits, said plainly` (README:36), as the kit named it, while the upload is slice 2 with its own `### Limits of slice 2` (README:93). As ruled; a reader looking for upload limits may look in slice 2 first.
- **Info I3 (DERIVED)** S06 `absentweb` pins the result, not the guard. Every list in that row has a non-null address, so `string.Equals(list.WebUrl, null)` is false whatever the guard says, and the row stays green even with the guard removed. `blankweb` is the row that holds the guard (mBlankWeb proves it).
- **Info I4** STATUS D3 (a zsh slip wrote an empty `SharePointFiles.cs` while restoring the planted control). It is quarantined. The commit does not touch `SharePointFiles.cs` (MEASURED, the name-status list).

## Which BACKLOG items the commit closes, by each item's own text
None of the four items has a single closing sentence. Each is a list of record points, so none closes whole:
- **169** (BACKLOG.md:1301): the point "a stored item with no size ... is taken" is met for the UPLOAD. Still open: the download half (a sizeless download item, the download time-out with no cell, the ~488 MiB allocation, the caller's default Authorization header, the unbound download host, the stored name). **Stays open.**
- **202** (BACKLOG.md:1556): met for "the upload-session POSTs of SharePoint, OneDrive and Teams, the column-value PATCH of SharePoint ... each owed a cell and a reason" (cells F15, S17, S18, U12 and the README lines). Still open: the identity store's card-collection PATCH (`CsaStore.cs`, outside the lane), and the layer README line, which is item 201. **Stays open.**
- **193** (BACKLOG.md:1485): met for "no cell pins an absent library web address" (`absentweb`) and "a web address of only white space is not empty" (Rule 2 + `blankweb`). Still open: "a stored answer with two size members is read by its last one"; the ids that end in a dot (a kept rule, C-122); the still-owed pointers to 180, 186 and 169. **Stays open** unless the records pass marks it met with those points re-filed.
- **132** (BACKLOG.md:1006): met for the class summary's "of the same forms". Still open: the README opening's narrow "Nothing else" (README:3-5), the next-link length bound, the case/escape repeat, ids of dots, query options, the old branch `b2056/l3-onedrive-browse`. **Stays open.**
- **178**: met at BASE, as the drafter and STATUS say (not re-read by me).

## TESTED / NOT TESTED / HOW
- TESTED: the nine paths, the parent, the hosted run by job logs, code scanning, red at f66bed94 + cells and green at 73a0af43 (my own scratch build and run of the three test projects, 6 builds, 0 warnings), every rule against its source line, README and summary text against the code.
- NOT TESTED: the mutants (lane logs and program read, not re-run); a whole-solution run (not needed: the hosted run is read); CodeQL (it runs on the PR only); any tenant or Graph behaviour (UNMEASURED, as the READMEs say).
- HOW: `git show`, `diff`, `range-diff`, `archive` read-only in the lane clone; `gh api -X GET` under OXPd_2's `GH_CONFIG_DIR`; dotnet 10.0.404 from `<project>/.tools/dotnet` with `DOTNET_CLI_HOME` in my scratchpad, test executables run directly (`dotnet test` refuses outside the repo folder under the MTP runner). Nothing written outside my scratchpad and this file.

## PR draft
**Title:** OneDrive, SharePoint, Teams: a stored upload without a size is refused, a blank library address falls to the name, a throttled session or write is not sent again

**Body:**

What changes
- OneDrive: an upload whose stored answer has no size now ends as `MalformedItem`, as SharePoint and Teams already refuse it. On the scan-to-My-Drive path that file is reported as not confirmed instead of uploaded (the bytes may already be stored). Download is unchanged: a download item with no size is still taken.
- SharePoint: a library web address of only white space is treated like an absent or empty one, so the list behind the library is found by its name (or as the only list) and not by matching another list's blank address.
- OneDrive, SharePoint, Teams: new cells pin that the upload session POST, and SharePoint's fields PATCH, answered 429 or 503 is not sent again and ends as the Graph layer's `NotResent` with that status. The code does not change; each README now states it under its limits. Whether the service acted on such a request is UNMEASURED.
- OneDrive: the browser's class summary names the four children forms it follows.

Cells: OneDrive F07 row `nosize`, F15 (429, 503); SharePoint S06 rows `absentweb`, `blankweb`, S17 (429, 503), S18 (429, 503); Teams U12 (429, 503). Before the change, F07 `nosize` and S06 `blankweb` fail and the rest pass. A mutant that re-sends after a throttle fails all eight throttle rows.

Backlog
- Addresses part of 169: the upload half. Left open: the download half (a sizeless download item, the download time-out, memory and the caller's client).
- Addresses part of 202: OneDrive, SharePoint and Teams upload sessions and SharePoint's fields write. Left open: the identity store's card PATCH, and the Graph layer's README line (201).
- Addresses part of 193: an absent library address and a white-space address. Left open: two size members, ids that end in a dot, and the points owed to 180, 186 and 169.
- Addresses part of 132: the class summary's "of the same forms". Left open: the README opening, the next-link length bound, the repeat checks by case and escape, and the old branch.

Tested against fakes only; no tenant, Graph or device call. Hosted checks green (6249 tests, 0 failed).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

VERDICT B3002A: GO
