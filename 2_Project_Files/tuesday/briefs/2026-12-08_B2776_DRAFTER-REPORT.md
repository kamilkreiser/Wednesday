STARTABLE: YES - kit X338 (`2026-12-08_B2776_SEAT-X338_oxpd2-gates-227-228-minor-followups.md`, 13.7 KB) is startable when an OXPd heavy slot is free, provided it goes BEFORE X336 (1 shared file, `src/Datasec.Suite.Server/README.md`), or under Q-7 (b) if X336 has already started.

# B2776 drafter report (read-only drafter for Tuesday s473; first `date` 00:22:30 AEDT, last 00:31:02 AEDT, Tue 2026-12-08)

## BLUF
- **Main has not moved:** `7ff83baca69a93b032b0b1769daa669a76bf9b21` (PR 229), read by `gh api -X GET` at 00:22:57 and again at 00:31:02. 0 open PRs. `matching-refs/heads/b2776` 0, `x338` 0 (control `b27` 21).
- **Main's push run 47828944636** (ci, push, attempt 1, success; logs by GET with `--allow-escape-sequences` into `s473/d2776/logs/`): linux `total: 5612` x2, `failed: 0`, `skipped: 4`, guards 48 and 46; windows `total: 5612` x2, `skipped: 21`, guards 49 and 47; rules `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1153 files)`; secret-scan `no leaks found` x3. The tree has 1153 blobs (not truncated), equal to the rules count. CodeQL's three analyses read success on that sha.
- **All six findings are in one kit**, nine modified files, no file added. Items 1, 4, 5 and 6 add cells; items 2 and 3 are README words. `GraphClient.cs`, `EntraOptions.cs`, `PanelRoutes.cs`, `SharePointRoutes.cs` and `PanelFakes.cs` are NOT changed (each is mutant-only or read-only).
- **None of the six is filed in BACKLOG** (grep printed 0; control 3). Items 397 (the allow-list) and 306 (a 4xx status read after an unknown piece, in the Graph library's find) are related and cited, not duplicated. Note: `BACKLOG.md` was last written 21:57, before PRs 227-229 landed.
- **Partition:** X338 against X336 has **1 shared file**: `src/Datasec.Suite.Server/README.md` (the `Suite:Entra:Authority` row, item 3's X334 FOR RECORDS line). **X338 should go first.** X336 has not started (no `.tools/b2772a-x336` lane), it is the larger lane (11 files), and its kit makes a landing on an owned path a STOP. So land X338, then stamp X336 on the new main. X338 against X337 and X332: 0. Q-7 (b) drops that row; the overlap is then 0, and the row is owed to X336 or a records pass.
- `stamp_check.py` exits 0: 23 of 23 claims measured. 7 Stamp slots at `____`, last line `READ-WHOLE-BY-TUESDAY: ____`. The kit is 13.7 KB: above the 6-10 KB of the 12-06 lesson, about the size of X336 and X337's kits (16.6 KB and 13.6 KB).

## Disjointness print
`python3 -I s473/d2776/disjoint2776.py s473/d2776/tree.txt s473/d2776 s472/d2772 [--split|--plant]` (`s473/d2776/disjoint.txt`):
```
tree blobs 1153 | sizes {'X338': 9, 'X336': 11, 'X337': 4, 'X332': 0}
X338 rows 9 | A 0 M 9 | A already in tree 0 [] | M missing from tree 0 []
overlap X338-X336 1 ['src/Datasec.Suite.Server/README.md']
overlap X338-X337 0 []
overlap X338-X332 0 []
--split: overlap X338-X336 0 []
--plant: overlap X338-X336 2 ['src/Datasec.Suite.Server/Panel/PanelRoutes.cs', 'src/Datasec.Suite.Server/README.md']   (control FIRED)
```
The X336 and X337 sets are the s472 owned lists. X332 is the empty set (kit B2758B: no commit, no push).

## Facts re-measured (instrument; scratch `s473/d2776/`, `measure1.txt`, the GitHub tarball of 7ff83bac with the key filter matching 0)
- **F2:** `EntraOptions.cs:22` `ReservedTestSuffix = ".test"`, `:161` `EndsWith`. The E19 rows `seam` `:591` and `bare` `:592` exist. No row has a host ending in `test` without the dot. The mutant (`".test"` to `"test"`) leaves `bare` refused, because the length guard still refuses it (4 is not above 4). DERIVED by reading; the seat runs it.
- **F1:** `#if|DEBUG|Conditional` in `src/Datasec.Suite.Identity.Entra` 0 (control 2). The authority read is at `src/Datasec.Suite.Server/Composition/SuiteHostOptions.cs:103` (`EntraAuthorityKey`, `:38`). The verdict's path `SuiteHostOptions.cs:103` was right but omitted the folder.
- **F3:** Entra README `:80-81` holds the sentence. Its seam paragraph is `:82-87`. **There is no heading named security** (grep -i -c `security` 0), so the kit treats that paragraph as "the security note". The Server README row is now `:550` (it was `:535`).
- **FOUND 1:** `GraphClient.cs:285` (408 retried), `:294` and `:313-314` (spent: HttpStatus for any status but 429/503), `:277` (a 416 whose retries are spent: HttpStatus). The rig's `PieceStatus` answers every piece AND status read. So in the rig a 416 ends at `:287` (the status read answers 416, outside the retry list), not at `:277`. Both carry HttpStatus 416, and `CauseOf` `:174` maps each to Refused. `CauseOf` has 2 call sites in src.
- **FOUND 2:** `UploadResultPage.cs:36-38`: the stored count changes the tag only. P16 pins 47 texts (`CommonPageTests.cs:294`). The awk count of `CommonText` members is 47.
- **FOUND 3:** no Done cell carries a folder. The one `Location`+`folder=` hit is N08 (`PanelDeviceCellTests.cs:243`, a print POST). OneDrive's place is at `PanelRoutes.cs:357`, SharePoint's at `SharePointRoutes.cs:436`. A OneDrive folder handle comes from browsing (`PanelRig.HandleIn`, `PanelFakes.cs:622`). A SharePoint folder comes from `PanelRef.LibraryFolder` (`SharePointRoutes.cs:252`).
- **Machine (00:27):** heavy-slots `2\n` (od -c); no `*heavy*lock*` in `.tools`; dotnet `10.0.404`; load 1.02. Lanes `b2772a-x336`, `b2772b-x337` and `b2776-x338` are absent. `.tools/b2767c-x335` is present.
- **Model:** `claude-opus-5-5` (`models_latest.json:17`). C3 is at `model-routing.md:93` and G1 at `:108`.

## Chain: inputs per step (rule 4)
| Step | Inputs | Made by |
|---|---|---|
| 0 | the kit, S1-S7 | Tuesday's stamp |
| 1 | `<src>` (9 files, hashes in `s473/d2776/tools_sha256.txt`), S2 | BASE / stamp |
| 2 | `mutants_x338_frozen.json` (3 rows, `--list` rc 0, each OLD occurs once at BASE), the Step 1 build | `<src>` / Step 1 |
| 3 | predictions file, BASE product, new cells | Step 3 itself, before the run |
| 4 | THE DESIGN | kit |
| 5 | frozen rows plus 2 rows written after Step 4 (their OLD is Step 4's text) | Step 2 / Step 4 |
| 6-8 | the commit message and `owned_x338.txt` (`<src>`); BASE run totals | `<src>` / MEASURED |

## D-decisions (the drafter's)
- **D1. 408 and 416 are mapped in `CauseOf`, not in `GraphClient`.** `RetriesSpentKind` is the Graph library's answer to every caller, including the SharePoint find of item 306, while `CauseOf` is the panel's reading only. Q-4 (b) offers the library change.
- **D2. Two new texts, used only when the stored count is above 0.** Every landed line (CR08, P03, P20 and CommonPageTests `:116`) stays byte-equal. Two keys are added, so P16 changes from 47 to 49 by design. "Counted apart" mirrors not-confirmed: such a file is neither uploaded nor failed.
- **D3. CR07 gets two folder rows, OneDrive and SharePoint.** The gate named both lost pins (P11 and SP03). Q-6 (b) is OneDrive only. The mutant `mSpFolder`'s NEW text is `location += string.Empty;`, chosen so that `folderText` stays used.
- **D4. Item 2 is one README sentence** in the seam paragraph. The commission says "names where this is recorded"; a README sentence is not code. Q-2 accepts it.
- **D5. Gap-first proof** (as in kit X335): the three mutants on product lines the kit does not change must read `red NONE` and `DIFFER` on BASE's tests. Real-run evidence of that print: X335 STATUS `:39-40`.
- **D6. Tools:** `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py` and `words.py` are byte copies of `s471/d2767/kitC-tools` (cmp equal; the sha256 values equal X335's S6). New in this kit: `owned_x338.txt`, `owned_x338_split.txt`, `mutants_x338_frozen.json` and `commit-message-x338.txt`. Running `words.py` on the message printed `WORDS: clean (1 files)`; `--control` printed `CONTROL FIRED: 13 of 13`.

## Q-questions for Tuesday (defaults in the kit)
- **Q-5 (the product words, for the stamp):** `Finished: {0} of {1} uploaded, {2} failed, {3} stored with a failed follow-up.` and `Finished: {0} of {1} confirmed as uploaded, {2} failed, {3} not confirmed, {4} stored with a failed follow-up.` Both are printable ASCII with no markup character (P16's rules), 78 and 110 characters long. (b) One text with all four counts.
- **Q-7 (order):** X338 first, with the Server README row. (b) The split set: run beside X336, and the row is owed to X336.
- Q-4 `CauseOf` only; Q-6 two CR07 rows; Q-1 `dotless`/`latest`; Q-2 one sentence; Q-8 push when green.

## UNMEASURED / never run
- Nothing was compiled, built or tested (I held no lock). The frozen mutant texts were never compiled; the kit's compile-once step covers them.
- Whether `timeout408` ends as HttpStatus or as Throttled in the rig depends on `TryPlanWait` and the rig's Graph options. If it reads NotConfirmed on BASE, Step 3 STOPs. PREDICTED red, by the P16 `graph500` precedent.
- The exact names of the test executables for the Entra suite (PREDICTED from the X333 form; the seat checks them after the build).
- The new case count (PREDICTED +8: E19 2, CR07 2, CR08 2, P03 2; the seat derives it).
- Whether the longer count lines fit the printer's screen.

## Outside the fences (disclosure)
- I wrote only the kit, its `.measured` sidecar (by `stamp_check.py --init`, then filled), this report, and files under `fleet/state/s473/d2776/` (the tarball and its extraction with the key filter, the tree, job logs, measures, the disjointness program and its print, and `kit-tools/`). The kit and this report were written with the Write/Edit tools; the scratch files with quoted heredocs or python3.
- In OXPd_2 I wrote nothing, ran no git verb (BACKLOG.md and CLAUDE.md sit outside any repository), and read `1_Project_Definition/Briefs/` and `.tools/` listings and logs. One tool ran: `.tools/dotnet/dotnet --version`.
- GitHub reads were `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`. I made no Jira, az, mail or HTTP call to any host, ran `decision_queue.sh` in no form, read no `3_Access_Keys`/`4_Credentials` file, and used no Artifact, Docs or publish tool. No `cd` ran. One Bash call was refused by the zsh `=` hook before it ran.
