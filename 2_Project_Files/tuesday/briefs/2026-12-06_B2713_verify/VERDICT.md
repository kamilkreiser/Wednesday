# VERDICT B2713: G1 gate of seat X303 head `1e4e87cdfc5db1fafe0c39e30986952e3ebbe79d` (lane SP3, kit B2706C, round 1 of 2)

Reviewer: read-only G1 gate (Opus 5.5), commission B2713. Clock: first `date` 11:53:52 AEDT, last 11:57:21 AEDT 2026-12-06.
Build / test / mutant run by this gate: **NOT RUN** (commission: no heavy slot). Review by reading, by GitHub GET and by the lane's own logs (read only).
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s450/g2713/`. Evidence in this folder: the diff, the hosted numbers, the sha256 list.

## Read whole
- Commission B2713; kit B2706C (Read tool, lines 1-229); STATUS (189 lines); ANSWER-1 (18 lines); the diff `2bc821b2..1e4e87cd` (230 lines, by GET, sha256 `b4babd10...b534`); BACKLOG items 363, 364, 365, 371 (lines 2843-2908 by range); the three files whole at head and at `2bc821b2` (by GET raw); head `PanelSessions.cs` 240-272 and 540-570; head `SharePointRoutes.cs` 280-345, 415-595.

## Re-measured (all by `gh api -X GET` under OXPd's GH_CONFIG_DIR)
- `compare main...1e4e87cd`: ahead 1, behind 0, merge base `2bc821b2...`, 1 commit, 3 files all `modified`: routes +10 -2, page tests +27 -0, cell tests +123 -0. Equal to Tuesday's figures.
- `commits/main` = `2bc821b23c50...`. Head commit: one parent `2bc821b2`; author and committer the project's configured address; message subject starts `Server:`, body the one Co-Authored-By line; no seat id or B-number (grep `x30[0-9]|b27[0-9]{2}|oxpd2` over the diff: 0; control `sharepoint`: 25).
- Head check-runs: rules, secret-scan, windows, linux: completed success (run 47589295655). Branch `refs/heads/b2706c/x303-sharepoint-scan-cells` = head (only `b2706c` ref; control `heads/b26` 36). Open pull requests: 0.
- sha256 (GET raw): head routes `31f5143c...59a1ba` = kit THE FILES AFTER. At `2bc821b2` the three files hash `ee9cf31e...`, `d2491137...`, `fec912dc...` = the kit's BASE hashes, so the rebase over PRs 211/212 touched none of THE FILES.
- Lines changed: routes 10 `+` / 2 `-`, every one a `///` line (non-doc changes 0); the two cell files `-` 0 (control: routes `-` 2 counted by the same program, and a plain `^-` count over the diff = 2).
- No raw `"""` literal 0, `Thread.Sleep|Task.Delay` 0 (control `Assert.` 25 added lines).

## Ask (a): 5226 reconciled (every cell accounted for, none lost)
Job logs of the four push runs, by GET (`evidence_hosted_numbers.txt`):
| main / head | run | linux total / skipped | windows total / skipped | rules |
|---|---|---|---|---|
| `5ba45756` (kit BASE) | 47570784514 | 5196 / 4 | 5196 / 21 | Ran 162, floor 162/162, RULES clean (1132) |
| `5383cd63` (PR 211) | 47586017374 | 5196 / 4 | 5196 / 21 | same |
| `2bc821b2` (PR 212) | 47586782149 | 5219 / 4 | 5219 / 21 | same |
| `1e4e87cd` (this head) | 47589295655 | 5226 / 4 | 5226 / 21 | same |
- PR 211 diff: 1 file (`build/tests/test_release_followups.py`), `+[Fact|InlineData]` 0, `+def test_` 0: +0 (5196 -> 5196, Ran 162 unchanged).
- PR 212 diff: 10 files, `+[Fact` 7, `+[InlineData` 16, removed `[Fact|InlineData` 0: +23 (5196 -> 5219).
- This head: `+[Fact` 3, `+[InlineData` 4 (SP09's four rows), removed 0: +7 (5219 -> 5226). Kit's 5203 at BASE + PR 212's 23 = 5226. All guards 48/46 and 49/47; failed 0 both legs; skipped unchanged 4/21.
- Locally (lane logs): Server.Tests 662 -> 668 (s5, s6) -> 691 (rb, = 668 + PR 212's 23); Panel.SharePoint.Tests 69 -> 70 (s5, s6, rb); rb solution `total: 5226`. Consistent.

## Ask (b): re-frozen `mRootLocation`
- Gate json `<lane>/gate/mutants_x303.json` sha256 `faeb257a...b062` (stamped `<src>` copy `e2015f7b...6acf`): suites equal; 6 of 7 rows equal; only row `mRootLocation` NEW differs, and it is exactly ANSWER-1's text `if (folderText is not null || location.Length > 0)`; OLD, file and expected cell (`SP11`) unchanged.
- **Meaningful:** at the target line `location` is a non-null string just built (`SharePointPaths.Folder + "?site=..."`), so `location.Length > 0` is always true at run time and the mutant is `if (true)`: the root guard is removed and a root POST gets `&folder=` appended. The stamped NEW (`library is not null`) was the same mutation in intent (`library` is non-null after `LibraryOf` returned true by `[NotNullWhen(true)]`); only the compiler's nullable flow differed (CS8602 at `library.Id!`, seen in `c4-mRootLocation.log`). So the re-freeze keeps the targeted product behaviour.
- **Killed by SP11:** applying the re-frozen NEW to the head routes file in scratch gives sha256 `f0c530901eea90e8...`, equal to the `MUTANT mRootLocation applied: ... -> f0c53090...` line of `s6-mutants.out` (the stamped NEW would give `72ebcc6d...`), so the run used the re-frozen row. `MUTANT mRootLocation | server | Total 668 Failed 1 | red ...SP11 | MATCH | undone equal True`; `mt-mRootLocation.log:78-81`: `SP11_... [FAIL]`, `Assert.Equal() Failure: Strings differ`, Actual ends `&folder=` (a Location probe, not a time-out: `timeout|timed out` 0, `[FAIL]` present).
- All seven: `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal` (re-read in `s6-mutants.out`). Each server mutant reds only its intended cell; the page mutants also red landed cells inside the suite (SP06/SV05; SN03/SP04), allowed by the tool's rule.

## Ask (c): STATUS D-4
- Timestamps (`ls -lT`): first compile pass 11:15:19-11:15:33; s5-build 11:16:32; s5-panel-sp-tests 11:16:39; ANSWER-1 written 11:16:59; s5-server-tests 11:17:40; c4b-mRootLocation 11:18:07; s5-rebuild 11:18:18; mutant run to 11:31:21; s6 build/tests 11:31:46-11:33:43; rb tests 11:40-11:41.
- ANSWER-1 changed only the gate json (outside the clone); the clone's tree at s5 was the post-undo tree (routes AFTER hash, every undo `equal True`), and c4b's apply/undo was `equal True`. **Nothing proved depends on the tree before ANSWER-1:** both executables were re-run green after the mutant run (s6: 668 / 70, Failed 0) and again on the rebased head (rb: 691 / 70, solution 5226), and the hosted run is on the head itself. s5's runs are superseded, not load-bearing.

## THE G1 BRIEF (kit FOR TUESDAY)
- *Read failure that switches SharePoint off or answers the wrong status:* SP09 four rows pin 403 NotAllowed / 503 TryLater bodies byte-equal, exact Graph reads, no start, `IsOff` false and Sites 200 after; `RefusedAsync` (head :556-568) switches off only when `rootList`; killed by `mScanReadSwitchesOff` (2 reds at the `IsOff` probe) and `mScanReadAll403` (2 reds at the status probe). Correct.
- *Null list answered as failure or with a columns read:* SP10 pins 200 byte-equal page with no fields and exactly one lists read; `if (list is not null)` (head :304) guards the columns read; killed by `mNullListRefused`. Correct.
- *Root scan whose location or upload carries a folder:* SP11 pins the root page (five handles), 303 `Location` with no `folder`, `no-store`, one start, `/root:/` session address and the list item fields write; head :437-443; killed by `mRootLocation` and `mRootTarget`. Correct.
- *A text no page draws:* SP14 iterates `Enum.GetValues<SharePointText>()` over six pages with the whole-element form; killed by both page mutants. Correct.
- *A landed line changed in a cell file:* 0 removed lines in both (measured above).
- *A product line changed but T01 and T02:* every changed line of `src/**` is a `///` line inside T01 or T02; routes sha = frozen AFTER.
- *T02 against the code:* `NumberPattern` (head :536) admits 1-15 + 1-15 digits (up to 30) and the value is `double.Parse` (:505): "more than 15 significant digits may be stored rounded" is true; the date is `TryParseExact "yyyy-MM-dd"` (:516), years 0001-1899 taken: true, and the column's refusal is marked "not measured"; no column bound is read in `TryValue`: true; SP06 rows `fields500`/`fields403` assert 502 (`BadGateway`, cell :291) with the file stored and left (cell :302-303): true.
- *T01 against the code:* `AddRef` returns the known handle when `_byRef` holds the key (`PanelSessions.cs` head :251-257); a column's key is (kind, library handle, column name, ...) by `PanelRef.Column` (:559-563) and `Key` (:545). "A column the session already holds for that library keeps its handle" is true (PR 212's change to `PanelSessions.cs` added only `SetPull`/`TryTakePull`; it does not touch this).
- *Hosted run:* PASS, re-measured above. *CodeQL:* not on a push run; see I-1.

## Owed items
- **363:** asked "the digits capped ... or each case recorded as a named limit". T02 names each case of the BACKLOG symptom (digits, pre-1900 date, column bounds, 502 with the file kept) as a limit, in the value check's summary. Does what the second option asks; whether a code summary (not the README's Limits) ticks it is the records' call (S4), named in STATUS FOR RECORDS. See I-3.
- **364:** first half done (T01, true per above); second half (`ScanTarget.ListId`) left OPEN and named as such. Correct.
- **365:** a row for each branch: read failures (SP09), null list (SP10), root post and upload (SP11, location and session address). Done.
- **371:** "a cell that each text is drawn by a page": SP14. Done; its limits (attribute-only, Compact-only, a page outside the six) are named in STATUS OUTSIDE THE FRAME.
- Limits named as limits: yes, in T02's own words ("Limits, named and not checked here"), in STATUS OUTSIDE THE FRAME (i)-(v) plus S1 item 11, and FOR RECORDS.

## Findings
**Blocker: 0. Major: 0. Minor: 0. Info: 5.**

- **I-1 (Info) CodeQL not yet run on this head.** FOUND: the head's check-runs are rules, secret-scan, windows, linux only (no pull request exists). TESTED: check-runs by GET (4 rows). NOT TESTED: CodeQL. HOW: `gh api -X GET repos/datasecau/OXPd_2/commits/1e4e87cd.../check-runs` (control: the same call lists the four named jobs). The pull request's CodeQL check is the remaining proof before landing.
- **I-2 (Info) SP14's in-cell control is weak.** FOUND: `>SYNTHETICnotdrawn<` is a string no page could contain, so the control only shows the search is not "always true". TESTED: the real discrimination proof is the two page mutants (`mDateHintNotDrawn`, `mKindOtherNotDrawn`, each red SP14 at the text-found probe, `SharePointPageTests.cs(309)`). HOW: `s6-mutants.out` MUTANT lines (control: the five server rows also MATCH). No action needed; as the kit froze it.
- **I-3 (Info) 363's closure is by a code summary, not the README's Limits.** FOUND: the SharePoint README's Limits still describe the value check without T02's cases (kit Q-SP3-1 (a), S4). TESTED: the diff touches no README (3 files, all named above). HOW: compare file list by GET. Already routed FOR RECORDS as a new owed line.
- **I-4 (Info) BACKLOG line numbers have drifted.** FOUND: items 363/364/365/371 are now at lines 2843/2850/2857/2902 (kit cites 2839/2846/2853/2898). TESTED: `grep -n` for the four item numbers in `<project>/BACKLOG.md` (sha256 now `f627ea7b...`, the kit's `5b95ace5...`). HOW: the grep printed exactly the four rows (positive: each found once). Records should cite by item number.
- **I-5 (Info) hosted logs print totals only.** FOUND: the push runs print `total:` per leg, not per assembly or per test, so the hosted "none lost" proof is arithmetic over added/removed test attributes (removed 0 in PR 211, PR 212 and this head), backed by the lane's local per-assembly totals (691 / 70). HOW: `grep -i -E 'Passed!|total:'` over the two linux logs (control: `UNIT-TEST FLOOR` printed in the rules logs).

GATE B2713-X303: GO WITH FINDINGS
