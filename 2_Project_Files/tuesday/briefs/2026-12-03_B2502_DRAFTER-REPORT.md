STARTABLE: YES (kit X202 written; stamp_check 127 of 127 measured, rc 0; 9 slots open for Tuesday)

# Drafter report B2502 (Tuesday s365): kit X202, `PageScan.Origin` tightened to the states' rule (gate B2498 M-2)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2502_SEAT-X202_oxpd2-pagescan-origin.md` (60614 bytes at 02:15; sidecar `.measured` beside it, 127 lines, `stamp_check.py <kit>` rc 0, `127 claims, 127 measured, 0 not measured`). Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s365/d2502`. Drafter clock: first `date` 02:00:49 AEDT, kit written after 02:08:52, last check 02:15:02.

## BLUF
1. **The change:** line 37 of each of the five `PageScan.cs` copies (Panel, OneDrive, SharePoint, Teams, Mailflow test projects) becomes, by program, byte for byte line 23 of `src/Datasec.Suite.Panel/States/StateAction.cs` (the states' `PanelLink` pattern ending `\z`). No other line, no `src/**`, no csproj. Owned paths: 5 `M` + 1 `A` (`tests/Datasec.Suite.Panel.Tests/PageScanOriginTests.cs`).
2. **THE CENSUS: no landed page href is refused by the new pattern. No FINDING.** 27 landed cells across the five projects call a scanner (78 call lines). 85 distinct href-like values sit in those projects' test files and the Panel module's source. OLD admits 68 of them, NEW admits 52, and 0 are admitted by NEW but refused by OLD. The 16 values that OLD admits and NEW refuses are all refusal inputs given to `StateRules`: K01's rows, K03's dialog action and Y05's line-feed row. No `PageScan` cell scans any of them. Hrefs composed at run time (path constants plus handle queries) are DERIVED, because the query grammar is identical in both patterns. The .NET proof is the seat's five panel executables run whole. K03 (lane X200's file, B2498 I-1/M-1) does not change.
3. **Five copies vs one shared rule: five copies (D2, Q-X1).**
   - A shared file would need `<Compile Include>` lines in four csproj files, which the commission refuses.
   - `StateRules.PanelLink` is `private`, so sharing it is a `src` change, which is also refused.
   - Routing through `StateRules.Href` IS possible with no new reference, because `InternalsVisibleTo` already names all five test projects (`Datasec.Suite.Panel.csproj:3-7`). I rejected it because the test-side scanner would then be the product's own rule: a loosening of `PanelLink` would loosen every page scan in the same change.
   - The parity is instead pinned by cell G03 (scanner vs `StateRules.Href` on K01's 24 and K02's 21 rows).
4. **Cells (Panel.Tests only):**
   - G01 `[Theory]`, 7 rows: `..` and `.` segments three ways, a double slash two ways, a final slash, a trailing LF. Each is planted as a whole tag in the shell's header place. The cell proves the tag is present once and well-formed, then asserts that `Origins` refuses it.
   - G02 `[Fact]`: the clean page, plus each of the 21 legal paths planted, passes `All`.
   - G03 `[Fact]`: parity with the product rule.
   - That is 9 new cases. Panel `Total: 158 -> 167` is PREDICTED.
   - There are 6 mutants over the Panel copy. `mOriginOld` is the red proof.
5. **The four app copies:** at this lane, Step 7 (2) proves each copy's line 37 is equal to `StateAction.cs:23` and that it is the only changed line. After landing, a change to one app copy alone is caught by no cell. This is named in OUTSIDE THE FRAME (iii); Q-X2 offers per-app cells.

## Facts re-measured (instrument; control)
- BASE `main` = `8221dd3265ab1e1dc7e5c85d62b3b07a00b9687c` (`gh api -X GET git/ref/heads/main`, 02:00:59). Its parents are `626a0a7a` (#139, lane X199) and `db4f369b` (#138, lane X200). Open PRs: 0. `matching-refs/heads/b2502` returns 0 (control: `heads/b24` returns 26).
- Tree: 1019 blobs, `truncated` false, 0 key paths. The tarball extracted to `<d>/base` holds 1019 files.
- Push run `46904426912` attempt 1, all 4 jobs success:
  - linux: `total: 4306` x2, `skipped: 4`, `failed: 0`.
  - windows: `total: 4306` x2, `skipped: 21`.
  - Guards: 40/38 and 41/39.
  - rules: `Ran 133 tests`, `UNIT-TEST FLOOR: ran 133, floor 133`, `RULES: clean (1019 files)`.
  - CELL-WATCH: 0 lines in both legs (control: `total:` found 3 lines in linux).
  - CodeQL: `Analyze` x3 success.
- `grep -rn -F '[a-z/.-]+'` over src, tests and build returns 5 lines, all `PageScan.cs:37`.
- The four app copies are byte-equal (blob `902520be`). The Panel copy (`e16fddf1`) differs only in lines 8, 9 and 18.
- Panel.Tests at BASE has 40 `[Fact`, 14 `[Theory`, 118 `[InlineData(`, so 158 cases. `void G0x_` occurs 0 times (control: F labels 8). `compare db4f369b...8221dd32` lists no Panel test file.
- The legal list rebuilt at BASE (grep over `src/Datasec.Suite.Panel` and `src/Datasec.Suite.Server/Panel`, plus 3 query lines) is `cmp`-equal to `legal_b2493.txt` and to K02's rows.
- dotnet `10.0.404`. `heavy-slots` reads `2\n`. Load `1.61 1.63 1.47` (02:08). Lane folder: absent (0 matches; control `x20` 2).
- The census program's control FIRED. A planted `/panel/apps/` in a scratch app test file was listed. A `bin/` file was skipped.
- `origin_b2502.py`'s control FIRED, ending `ORIGIN-CHECK: 7 planted, 21 legal, 24 refused, 0 wrong`.
- Prototype run of the Step-7 checks on a simulated staged tree (`<d>/sim`, all 5 lines replaced, plus a skeleton test file written by program):
  - origin output differs only in the 5 COPY lines and the PREDICTED parenthesis, as the kit says.
  - census Part A gains exactly G01–G03.
  - Every DIFF value lives in `StateLinkTests.cs`, Y05 or the new file.
  - `NEW-admits-OLD-refuses: 0`.

## D-decisions (Tuesday's as coordinator)
- **D1:** line 37 is replaced by program with `StateAction.cs:23`. The summary words stay (Q-X3).
- **D2:** five copies (see BLUF 3).
- **D3:** one new test file with G01–G03.
- **D4:** the app copies are proved by the Step-7 check and the app executables. No app cell (Q-X2).
- **Mutants:**
  - Suite `panel`, prefix `tests/Datasec.Suite.Panel.Tests/`.
  - 9 cells: G01–G03 plus R05, R09, F05, P06, Y03, Y08. These are listed because `mOriginTooStrict` reds every landed page that links `/panel/assets/panel.css` (B2498 I-2).
  - Rows: `mOriginOld`, `mOriginNoEnd`, `mOriginDotSegment`, `mOriginSlashTail`, `mOriginEmptySegment`, `mOriginTooStrict`.
  - Each row's OLD occurs once in the predicted file (MEASURED). Expected reds were DERIVED by the Python emulation.
- I found a cell-design trap in my own first draft and fixed it. Counting the bare `href="<h>"` would be vacuous for `/panel/apps`, `/panel/sign-out` and the assets, because the shell writes those itself. That is B2498 M-1's shape. The cells now count the whole planted tag, which ends in `Go 01` (`grep -c -F 'Go 01' PanelShell.cs` returns 0; control `Apps` returns 2).

## Q-questions for Tuesday (each with its default)
- **Q-X1:** five copies. Default: five. Alternative: `Origins` calls `StateRules.Href`.
- **Q-X2:** app copies get no cell of their own. Default: none, as the commission says. Alternative: one `[Theory]` per app project plus 4 mutants, which makes the partition 10 paths. Gate B2498's HOW also suggests "a planted dot-segment control to an app lane's scan cell".
- **Q-X3:** the `Origins` summary words. Default: unchanged. Alternative: add "by the states' rule", so the diff becomes `2 2` per copy.
- **Q-X4:** G01 rows. Default: 7. Alternative: all 16 old-only shapes.
- **Q5:** default Opus, one G2 gate on Opus, round 1 of 2.
- **Q6:** default names X202, `b2502-x202`, branch `b2502/x202-pagescan-origin`, pane `Datasec/OXPd2-X202`. READY at Step 0 + 180, push by Step 0 + 150.

## Chain inputs (MEASURED LITERALS rule 4)
| Step | Inputs | Produced by / present at |
|---|---|---|
| 0 | kit, Stamp S1–S8 | Tuesday |
| 1 | `<src>` (10 files) + `heavy.py`; origin; S2 | drafter scratch `<d>/seat-tools`; Tuesday S8; GitHub |
| 2 | files at BASE | Step 1 clone |
| 3 | `origin_b2502.py`, `legal_b2502.txt`, `origin_base_b2502.out` | Step 1 `<lane>/gate` |
| 4 | built BASE; `StateAction.cs:23`; program lists | Steps 1, 3 |
| 5 | compiled tree, `mutants_x202.json` | Step 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree; both programs; `census_base_b2502.out`; `words.py`; message file | Steps 6, 1, 1, 1, before 7 |
| 8 | commit; origin/main; `hosted3.py` | Steps 7, 1 |

Seat tools (`<d>/seat-tools/`, sha256 in the kit's THE TOOLS):
- `clone.py`, `hosted3.py`, `mutants_c3.py`, `run_step.py` and `words.py` were copied with `cp -n` from `d2493/seat-tools`. Each is equal to X200's list.
- `legal_b2502.txt` is a `cp -n` of `legal_b2493.txt`.
- `hrefcensus_b2502.py`, `origin_b2502.py`, `census_base_b2502.out` and `origin_base_b2502.out` are the drafter's own.
- **`heavy.py` is NOT placed.** Tuesday places it (S8; runner v3 `df9add82...`, present at `d2493/seat-tools/heavy.py`).

## UNMEASURED / NOT RUN
- I ran no .NET at all: no build, no compile of any C#, no test, no mutant, no .NET `Regex`. Every Total, red set and the predicted Panel copy's compile are PREDICTED or DERIVED. The kit's Compile-FIRST step makes a compile error in a mutant a STOP.
- The BASE Totals of the seven other panel executables are unknown; the seat prints them at Step 1.
- Hrefs composed at run time were not enumerated by program; the argument is DERIVED (same query grammar).
- I made no Jira call. I read no decision card.
- R07 and W11: lane X199 changed both at `626a0a7a` (subject MEASURED). The kit keeps them as RECORDED-not-STOP classes. That is a carry-over from X200, not re-ruled.
- How the panel browser reads hrefs: UNMEASURED (OXPD2-74).

## Outside-the-fences disclosure
- I fetched the whole BASE tarball by `gh api -X GET` (as gate B2498 did), after the tree listing showed 0 key paths. No `Source_Documents/` exists in the repo.
- Every write was the kit, its sidecar, this report, and scratch under `<d>`: `base/`, `ctl/`, `sim/`, `logs/`, `tools/`, `seat-tools/` and several `.out` files.
- One `rm -rf` of my own scratch `sim` folder was refused by the no-rm hook before it ran. Nothing was deleted; the folder was then created fresh.
- I wrote nothing in the OXPd project, no git ref, no Jira, no mail.
- `<d>/ctl/` and `<d>/sim/` hold planted scratch copies. They are inert, and they are not under `seat-tools`.
