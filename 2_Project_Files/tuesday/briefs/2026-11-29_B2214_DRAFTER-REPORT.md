STARTABLE: YES (after the stamp; no lane must land first: the four folders are held by no other lane of this wave, and every needed file is on `main` `e078e6f6`. Best launched after X111 has written `heavy-slots` = 2, but the kit runs either way: absent, the counting runner is the canonical runner).

# B2214 DRAFTER REPORT: seat X108, the SharePoint library round 2 of 2 and the OneDrive item-id rule, for Tuesday s338

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2214_SEAT-X108_oxpd2-sharepoint-r2-onedrive-id.md` (231 lines, 9 stamp slots). Sidecar beside it: `stamp_check.py` printed `stamp_check: 160 claims, 160 measured, 0 not measured`, rc 0. Seat tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s338/d2214/seat-tools/` (11 files). Scratch: `fleet/state/s338/d2214/` (below `<d>`). Clocks by `date`: first `Sun 29 Nov 2026 09:22:40 AEDT`; sidecar written 09:43:50.

## BLUF
1. **A small, fully specified lane.** It changes 6 files and adds none: `SharePointFiles.cs`, `SharePointBrowser.cs`, the SharePoint `README.md`, `SharePointTests.cs`, `MyDriveBrowser.cs` and `BrowseTests.cs`. No project file, lock file, shared file or new method changes. The edits are frozen as text, so the seat writes no code of its own. There are two edit files: `edits-rows.json` (14 edits) and `edits-code.json` (9 edits). `apply_edits.py` applies them all or nothing.
2. **Gate B2209:**
   - **F1:** `if (stored.Size is long size && size != length)` becomes `if (stored.Size != length)`, so an upload answer with no size is refused.
   - **F2:** the four rows the gate asked for: S11 `folder`, S11 `httpsession`, S06 `twoname`, S08 `nform`.
   - **F4:** a README sentence: the caller's `HttpClient` must carry no default Authorization header.
   - **F6:** `!string.IsNullOrEmpty(library.WebUrl)`, so an empty web address matches no list.
   - **Named limits in the README:** F7 (by default: Q3), F8 and F5. F3 is already named there.
   - **Not this lane's:** F10, which belongs to the Graph layer.
3. **OneDrive:** in `MyDriveBrowser.cs:87`, `$` becomes `\\z`. One row is added: O03 `lf`.
4. **Red first.** After only the rows are applied, PREDICTED red: SharePoint `Total: 54, Failed: 3` (S06 `emptyweb`, S11 `nosize`, S11 `sizenull`) and OneDrive `Total: 94, Failed: 1` (O03 `lf`). The four F2 rows should be green at BASE. Green after the code: 54 and 94 with `Failed: 0`, whole solution 2739 + 8 = **2747**, `RULES: clean (807 files)` unchanged, guards 28 and 29.
5. **Seven mutants over two suites:**
   - Three are this kit's own: `mSizeMissingKept`, `mEmptyWebMatched` and `mItemIdDollar`.
   - Four are the gate's own rows, copied verbatim: `gFolderStored`, `gSchemeUnchecked`, `gByNameAmbiguous` and `gEtagKeyAnyForm`. Gate B2209 measured these as red NONE; the new rows should turn them red.
   - `LIST: 7 mutants, 2 suites, 41 cells` was MEASURED.
6. **Runner:** the counting runner B2172 (`89223aca...`), as the commission decides. About 33 heavy jobs. READY = Step 0 + 240, push by + 210.

## Facts re-measured (instrument; outputs in `<d>/gen/`)
- **Origin** (`gh api -X GET`, 09:23:24, re-read 09:42:10 into `facts.out`):
  - `main` `e078e6f60b6bc8061ee7088bd437cbb3d461145d`, tree `8cd196ac...`, parent `c3e87d6f` (PR 69). Open PRs 0. `matching-refs/heads/b2214` 0. Private and push both true. Open code-scanning alerts 0.
  - `contents/tests/Datasec.Suite.SharePoint.Tests` lists 5 entries, OneDrive.Tests 7 (these are the REFUSE control).
  - Closed PRs 55 to 69 listed. SharePoint landed in PR 68 (`c3e87d6f`).
  - `compare c3e87d6f...e078e6f6`: 1 commit, only Adapters.Oxpd1 files. `compare cf224e1f...e078e6f6`: no OneDrive or Graph path.
- **BASE in scratch:** tarball of `e078e6f6` in `<d>/src` (807 files). `<d>/sim` has `HEAD^{tree}` `8cd196ac...`, which equals GitHub's tree.
- **Hosted numbers** RELAYED from `fleet/state/s338/maine078/hosted.out`: `HOSTED e078e6f6...: PASS`, `total: 2739`, `RULES: clean (807 files)`, `GUARD: clean (29 files)` on windows. Skipped 4 and 21 and the linux guard 28 come from the commission.
- **Test counts at BASE** (indented patterns, column-1 counts 0):
  - SharePoint: Fact 7, Theory 10, InlineData 40, so 47 cases. The gate's head run printed `Total: 47` (`g2209/logs/h-sp.log:7`).
  - OneDrive: Fact 12, Theory 13, InlineData 81, so 93 cases. Gate B2193 printed `Total: 93` (`g2193/logs/g-onedrive.log:7`). OneDrive is unchanged since then.
- **`[FAIL]` line form:** one line per red row with the token argument (`g2209/logs/mt-mSiteIdUnchecked.log:5`, `g2193/logs/mt-gDownloadIdUnchecked.log:5`). This is why the O03 row is a token (`lf`) rather than a literal line feed (Q5).
- **Prototype:**
  - Both edit files applied over clones of `<d>/sim`. `check` printed 14/14 and 9/9 found once. `apply` printed `2 files written` and `4 files written`.
  - A second apply printed `2 of 14` and `1 of 9`, rc 1, and wrote nothing.
  - The two-phase and one-phase trees are equal: `5cdd55c5...`.
- **`checks_sp2.py`:** staged prototype `CHECKS: 10 of 10 PASS`; BASE index `CHECKS: 5 of 10 PASS`. All ten controls FIRED both times.
- **`mutants_c3.py`:**
  - `--list` printed `LIST: 7 mutants, 2 suites, 41 cells`, rc 0. A bad row printed `LIST REFUSED: rows mBad`, rc 1.
  - Apply then undo of all 7 over the prototype: 7 `applied`, 7 `equal True`, and the unstaged diff was empty afterwards.
- **`words.py`:** `--control` printed `CONTROL FIRED: 13 of 13`. The added lines (50) plus the commit message printed `WORDS: clean (2 files)`. `grep -c -E 'B2[0-9]{3}'` printed 0 and 0.
- **gitleaks 8.30.1:** the planted control returned rc 1 and was moved to `<d>/_quarantine/`. The 6 staged blobs, added lines, rows file and message returned rc 0. The seat tools returned rc 0.
- **Kit scans:** ban-list names 0 and card ids 0, with an underscore-aware scan whose controls fired.
- **Seat-id scan:** X108 appears in 1 file of the briefs folder (the commission) and in 0 files of the project's Briefs (control X101: 17 and 7).
- **Anchors at BASE** (`gen/anchors-base.out`, each found by `grep -n`):
  - `SharePointFiles.cs:118`, `SharePointBrowser.cs:157`, `MyDriveBrowser.cs:87`.
  - Cells: S06 at :143, S08 at :203, S11 at :274, O03 at :60.
  - `GraphClient.cs:152` (the https `ArgumentException`).
  - `MyDriveFiles.cs:110` and `:166` (`IsItemId` callers).
  - `TeamsBrowser.cs:124` and `:127` (X107's own `$` rules).
  - OneDrive `README.md:83`; `CompositionCellTests.cs:128`.
- **Spec lines:** A8 line 109 (row 22) and 02 line 200 (F92) printed by `awk`. F92 cites A8 rows 21-24.
- **Toolchain:** dotnet `10.0.404`, gitleaks `8.30.1`.
- **Load:** 3.63 at 09:27, 5.75 at 09:36, 3.45 at 09:42. 828 GiB free.
- **Project `.tools/`:** no lock folder held, no `heavy-slots`, no `heavy-light-projects`, no `b2214*`.
- **Panes:** `tuesday` and `Datasec/OXPd2-X103`.

## Chain inputs (DRAFTER_RULES MEASURED LITERALS 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | kit, Stamp S2 (BASE + hosted numbers), S3, S4 (Q3, Q8 in words), S8 | Tuesday's stamp |
| 1 | `<src>` 11 files; `<repo>` local values; origin with the 6 files; BASE push run | drafter scratch; `<repo>`; GitHub (exists now) |
| 2 | BASE files; gate verdicts B2209, B2193; A8, 02 | Step 1 clone; briefs folder; project folders |
| 3 | `edits-rows.json`, `apply_edits.py`; the clone restored and built at BASE | Step 1 |
| 4 | the red-first tree; `edits-code.json`; `mutants_c3.py`; the rows file written in Step 4 before its run | Steps 3, 1, 4 |
| 5 | the green tree, mutants undone | Step 4 |
| 6 | the staged tree; `checks_sp2.py`, `words.py`, message | Steps 5, 1 |
| 7 | commit; origin/main; `run_step.py`, `hosted3.py` | Step 7a; fetch; Step 1 |

## D-decisions (Tuesday's defaults in the kit)
- **D1:** a missing or null stored size is refused.
- **D2:** the four F2 rows go into the landed theories. In S08, `place == "root"` becomes `place == "folder"` so that a third place `nform` can list the root.
- **D3:** an empty library web address counts as absent.
- **D4:** F7 is a named limit. It mirrors the source app: A8 row 22 reads `readOnly` and the `_Hidden` group only.
- **D5:** F8 is a named limit. No API change.
- **D6:** the F4 README sentence.
- **D7:** F5 becomes a README limit. F3 is kept as landed. F10 is named only.
- **D8:** OneDrive `\\z` plus the `lf` token row.
- **D9:** no new method, file or public member.

## Questions for Tuesday (each with its default)
- **Q1 (F1):** default a, refuse a missing size. Alternative: keep it as a named limit.
- **Q2 (F6):** default a, an empty web address counts as absent. Alternative: a named limit only.
- **Q3 (STOP-CLASS, answer in words): columns marked `hidden: true` outside `_Hidden`.**
  - Default a: a named limit, as the source app does (A8 row 22). The design's "not hidden" (F92) cites A8 rows 21-24, which name only the `_Hidden` group.
  - Alternative b: also leave out `hidden: true`. Cost: one line in `ReadColumn`, a tenth fake column in `SharePointFakes.cs` (a 7th owned path) and a mutant on S07. The kit would need a redraft of its edit files and checks: about 15 minutes of drafter time.
- **Q4 (F8):** default: a named limit. Alternative: `LibraryColumn` carries a list id (a public member, a row and a mutant).
- **Q5:** default: the O03 `lf` token row, with one landed body line turned into a switch. Alternative: a literal `"...\n"` InlineData. How xunit prints a line feed in a display name is UNMEASURED; if it splits the `[FAIL]` line, the mutant reader would DIFFER.
- **Q6:** default: `nform` as S08's third place. Alternative: an S09 row with its own branch.
- **Q7:** default: G1 gate, round 2 of 2 (NO GO 0 of 2 so far); Opus; READY +240, push +210; pane `Datasec/OXPd2-X108`. Alternative: G2 (`model-routing.md:109`).
- **Q8 (STOP-CLASS, answer in words) = Q-RUNNER:** default a, adopt the counting runner B2172 `89223aca...` (the commission's decision). The seat never writes `heavy-slots`. Alternative: the canonical runner `31adedc8...`.
- **Q9:** default: `main` at the stamp, beside S3's panes. Alternative: hold until X107 (Teams) lands, so the two `$`-rule fixes are gated side by side.
- **Q10:** default: F5 as a named limit. Alternative: compare the stored item's name with the name sent (a line, a row, a mutant; the stored name Graph returns is UNMEASURED).

## UNMEASURED and NEVER RUN
- **Never compiled.** No compiler has read the 23 edits, and no build, test or mutant run was made by the drafter. Every `Total:`, `Failed:`, red row and mutant MATCH in the kit is PREDICTED. The kit marks a mismatch traceable to its frozen text as `STOPPED: NEEDS TUESDAY`.
- **Not in the sidecar.** `stamp_check` did not select the PREDICTED `Total: 54/94 ... Failed: 3/1/0` lines as claims (they carry none of its count or output words in its window). They are derived in the kit:
  - BASE totals: SharePoint 47 and OneDrive 93, RELAYED from gate logs.
  - Added rows: +7 and +1, MEASURED by checks_sp2 check 7 over the prototype.
  - Red rows: DERIVED from the BASE source.
- **Graph behaviour:** whether Graph's last-piece answer always carries `size`; whether Graph sends `hidden` or `calculated` on columns; what a stored item's name is. All UNMEASURED.
- **`Uri` and a line feed:** under `mItemIdDollar` the O03 `lf` row is red whether `Uri` drops the line feed or throws (DERIVED). Which of the two happens in `MyDriveBrowser.ListAsync` is UNMEASURED; gate B2193 probed `MyDriveFiles` only.
- **Commit subject length:** 284 characters, longer than X101's 255. No rule found against it; the squash subject is Tuesday's.

## Notes for the stamp
- **Card ids (report only):** C-16 is `datasec-oxpd-q15-release-one-scope-1118`, as kit B2198's report names it. The kit cites it without the id.
- **S2 numbers:** the kit's S2 slot already lists the numbers the drafter used: 2739, 807, 4, 21, 28, 29. Re-read them at the stamp. Guards are slots in Steps 1, 5 and 7, filled from S2, not frozen.
- **Partition check:** Teams has the same `$` form in `TeamsBrowser.cs:124` and `:127`. Those lines are X107's (section 3); this kit never touches them.

## Outside-the-fences disclosure
- **Git write verbs in my scratch only.** `init`, `add`, `commit`, `clone` and `write-tree` ran only on my own scratch repositories under `fleet/state/s338/d2214/` (`sim`, `simstage`, `simapply`, `simtwo`, `simthree`). The one scratch commit in `sim` used `-c user.name=drafter -c user.email=drafter@example.test`; that repository has no remote and was never pushed. No project identity was used.
- **Moves in my own scratch.** First-draft outputs (`gen`, `gl`, `simstage`, `simapply`, the one-file `edits.json`) and gitleaks control folders were MOVED to `<d>/_quarantine/`. Nothing was deleted.
- **Commands refused by hooks**, each redone in a scoped form:
  - an unquoted `======` separator;
  - `git -C $D/sim init`, refused because the hook could not resolve the variable (redone with literal scratch paths);
  - two unscoped recursive greps over `fleet/state`.
- **One botched in-place docstring edit** to my own `apply_edits.py`: the shell ate the backticks. I fixed it with the Edit tool and re-hashed.
- **Harness-saved outputs.** The harness saved two long outputs under `/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude/projects/.../tool-results/`: the briefs listing and my scratch copy of `SharePointBrowser.cs`. I read only the second.
- **Reads outside the briefs:**
  - Gate scratch logs, read-only: `fleet/state/s338/g2209/logs/` (two files) and `fleet/state/s336/g2193/logs/` (three files).
  - The B2172 runner header, and `fleet/state/s338/maine078/hosted.out`.
- **In the OXPd project: read-only.**
  - Files read: CLAUDE.md, CLARIFICATIONS.md (hash), A8, 02 (`awk` and `shasum`).
  - A `python3` listing of `.tools/` names and lock owners.
  - `dotnet --version` (not a dotnet job).
  - `gh api -X GET` under the project `GH_CONFIG_DIR` only.
- **Never touched:** `Source_Documents/`, key folders, the NAS, `4_Credentials/` beyond `GH_CONFIG_DIR`. No az, no dotnet build, test or restore, no lock, no device, no mail, no Jira, no card store, no network but `gh api`.
