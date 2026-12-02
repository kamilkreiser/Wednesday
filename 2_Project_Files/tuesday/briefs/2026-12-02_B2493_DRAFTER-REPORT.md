STARTABLE: YES

# B2493 drafter report: kit X200, the OXPd panel shell's round-2 places and the `/panel/` link-rule fix

Drafter: read-only, Opus 5.5, for Tuesday s365. First `date` 21:16:08 AEDT; last before writing the kit 21:25:09 AEDT (2026-12-02).
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2493_SEAT-X200_oxpd2-shell-round2.md` (74232 bytes before this report; `wc -c`), sidecar `.measured` beside it (139 claims, 139 measured; `stamp_check.py <kit>` rc 0, output `<d>/stamp_check.out`). Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s365/d2493/`.

## BLUF
- **BASE `068c15e87e9a376eaae860899b9b2bfa846cebe4`** (PR 137 landed; open PRs 0). Push run 46858559016 all green: total 4182 on both legs, rules `RULES: clean (1015 files)`, floor 133. Step 8: `--total 4237` (4182 + 55), `--rules 1017` (1015 + 2).
- **File set (6 rows: 2 A, 4 M):** `src/Datasec.Suite.Panel/PanelShell.cs` (M), `src/Datasec.Suite.Panel/README.md` (M), `src/Datasec.Suite.Panel/States/StateAction.cs` (M), `src/Datasec.Suite.Panel/States/README.md` (M), `tests/Datasec.Suite.Panel.Tests/ShellPlacesTests.cs` (A), `tests/Datasec.Suite.Panel.Tests/StateLinkTests.cs` (A). **It does not touch Lab PrintTests or Server CompositionCellTests (B2492/X199's set).** No overlap, so no STOP. B2492's commission line 15 names this lane's set from its own side.
- **The places:** a new `ShellPlaces(HeaderControls, ContextBack, ContextControls)` record and a new `PanelShell.Render` overload. The landed six-argument overload becomes one call with `ShellPlaces.None`. **With no places the bytes are the landed ones:** the program's `FROZEN_NONE` equals `ShellFrameTests.F03`'s literal (equal True; a planted character gives False). An empty place writes nothing.
- **Checked against the approved screens** with `places_b2493.py` over all 268 prototypes: `PLACES-CHECK: 138 EQUAL, 0 DIFF, 66 DEFERRED, 64 not signed in; control FIRED` (two controls).
- **The link rule (M-1):** the new pattern is `^/panel(?:/[a-z-]+(?:\.[a-z-]+)*)+(?:\?...)?\z`. `linkrule_b2493.py` gives `LINKRULE: 21 legal, 24 refused shapes, 0 wrong`. The old rule admits 7 shapes that a browser resolves outside `/panel/`. Y05's five landed refusals stay refused.
- **F1 (Large 500 px reservation): KEEP, build no pane.** This is decided from the approved screens. All 12 Large pages with a list draw the reservation, 10 of them with the pane. O4 and U3 draw the list with no pane and still keep the 500 px column. The pane's content is a server-made image or app data, so it is not a shell place. The README gains a Limits line.
- **Cells: 55 new cases** (P01–P07: 9 cases; K01–K03: 46 cases); **no landed cell changes**. Panel executable 103 -> 158. **13 mutants**, suite `panel`, 12 cells. Gate: one G2 on Opus 5.5, round 1 of 2.

## Census of landed cells pinning old answers (by test program; `census_b2493.py` over the 55 `.cs` files of BASE's `tests/`, Server and Lab included; full output `<d>/census.out`)
- **Shell context and header lines (L1–L3):** these are pinned only in Panel.Tests, by F03 (`ShellFrameTests.cs:62`, `:63`) and by `StatePageTests` `ShellHeader`/`FrozenPage` (`:16`, `:38`, read by Y01, Y02 and Y07). They are unchanged by D3, and P01 re-pins them.
- **Landed `PanelShell.Render(` callers (L6):** Panel.Tests F02, F05, F08, Y07, Y11 and OneDrive.Tests OV02, OV05, OV06. Their bytes do not change.
- **The link rule (L8):** Panel.Tests Y05 (`StatePageTests.cs:198`, `:201`, `:205`). All of its answers are the same under the new rule (measured in Python).
- **The old pattern text `[a-z/.-]+` (L9):** `PageScan.cs:37` in five test programs (Panel, OneDrive, SharePoint, Teams, Mailflow). They are left unchanged by default (Q-C5).
- **Stylesheet bytes (L12):** Panel.Tests F06, F07, Y11; OneDrive OV04, OV10; SharePoint SV06, SV08; Teams TV06, TV07; Mailflow V08. These are why D5 keeps `PanelStyle.cs` byte-equal.
- **Title, part skeleton and sign-out link (L13–L15):** pinned across all five panel test programs. They are unchanged because no landed page passes places.
- **No hits (each 0 lines):** L4/L5 `ctx-r`/`crumb`/`btn-q`, L7 `PanelFrame.Render` in tests, L10 dot-segment hrefs, L11 the reservation literals. Positive controls fired on the other literals in the same frame.

## Facts re-measured (instrument named; sidecar has each)
- `main` = 068c15e8 (`gh api -X GET git/ref/heads/main`, 21:16). Tree: 1015 blobs, `truncated` False. Open PRs: 0. `matching-refs/heads/b2493`: 0 (control `b24`: 23).
- **Hosted numbers of BASE** (job logs, ANSI stripped):
  - linux: total 4182, skipped 4, `GUARD: clean (40 files)`.
  - windows: total 4182, skipped 21, `GUARD: clean (41 files)`.
  - rules: `RULES: clean (1015 files)`, `UNIT-TEST FLOOR: ran 133, floor 133`.
  - CodeQL: three analyses success.
- `ds.css` sha256 is `ace1afaa...`.
- Panel.Tests cell census: `[Fact` 33 + `[InlineData(` 70 = 103. The labels `P0*` and `K0*` are unused (control F0* gives 8).
- In the DesignSystem part, each of the 14 classes the places page uses has a selector (`zzq` gives 0). The side-panel `ps-` rules are absent from `PanelStyle.cs` (control: `.ps-drw` appears 3 times in `ps.css`).
- Environment: `heavy-slots` reads `2\n`; dotnet is 10.0.404; load 2.71.
- Prototype census of the header and context (`<d>/hdrctx_800.out`): 21 of 70 pages at 800x600 have a non-empty `ctx-r`.

## D-decisions (all Tuesday's defaults)
- **D1:** the `ShellPlaces` record and `None`.
- **D2:** the new overload. The profile is read first, then every argument and place is checked for null. It adds the header controls before Sign out, the back link plus `<span class="crumb">&gt;</span>` before the title, and a `ctx-r` sibling only when non-empty.
- **D3:** the landed overload becomes one expression-bodied call.
- **D4:** the new link pattern plus the States README text.
- **D5:** `PanelStyle.cs` unchanged.
- **D6:** the module README: the shell bullet, the Large blank-column Limits line, and the Not built additions.

## Q-slots with defaults (all in the kit's "Questions with defaults")
- **Q-C1 (which places):** three places: header controls, context back with crumb, context right. Alternative: context-right only.
- **Q-C2 (F1):** keep the 500/420 px reservation and build no pane. Alternative: a shell-rule class without the split.
- **Q-C3 (Menu):** the shell's `Apps` link stands where the approved Menu sits. The drawer needs the `ps-` rules, which are not in the stylesheet. Alternative: rename to Menu.
- **Q-C4 (user name):** not written.
- **Q-C5 (PageScan.Origin copies):** left unchanged this round.
- **Q-C6 (rule shape):** pattern, not `Uri` resolution.
- **Q5:** Opus, one G2 gate, round 1 of 2.
- **Q6:** names X200 / `b2493-x200` / branch `b2493/x200-panel-shell-places` / pane `Datasec/OXPd2-X200`. READY at Step 0 + 210, push by Step 0 + 180. It may run beside X199.

## Interpretation Tuesday should check
- **"header-menu place":** the kits never say what it holds. I read it as a header place for the page's own controls before Sign out (the approved Search, Refresh, More). The approved hdr-l `Menu` stays the shell's `Apps` link (MAP-1, Q-C3), as kit X197's DEV-1 already treats it.
- **The breadcrumb back place:** included because X195 and X196 both name `btn-q`. The commission's pointer named only context-right and header-menu.

## UNMEASURED / NEVER RUN
- **Nothing compiled or run in .NET.** The new regex is checked only by the Python emulation (`\Z` for .NET `\z`). K01/K02 are the .NET proof.
- **Never run by me:** `mutants_c3.py`, `heavy.py`, `hosted3.py`, `clone.py`, `run_step.py`, `words.py`. The `LIST:` and `MUTANTS:` line forms are RELAYED from X194 and X198 STATUS.
- The xunit `-class` selector form is RELAYED from earlier OXPd STATUS files (`-class Datasec.Suite.Server.Tests.S12StressTests`), not run here.
- How the panel browser draws `ctx-r` beside a long title, and an `a.btn.btn-q`, is UNMEASURED.
- K03's "at least twice" count is DERIVED from reading the code.
- Panel.Tests' BASE `Total: 103` is RELAYED (B2486 row 10, X198 STATUS) and agrees with my grep count.

## Chain inputs
The table is in the kit (`## CHAIN INPUTS`). Every input is produced by an earlier step or exists at BASE / in `<src>`. The red-proof run moves `ShellPlacesTests.cs` aside, because it cannot compile against BASE's product files.

## Outside-the-fences disclosure
- **Reads in the project:** I read the OXPd `1_Project_Definition/Briefs/` STATUS files of X194 to X198 and the approved prototypes. I read the B2481/B2486/B2488/B2492 records and DRAFTER_RULES.
- **GitHub GETs:** the BASE tree and blobs, PR list, runs, jobs and job logs, with `--allow-escape-sequences` and ANSI stripped.
- **Tool invocation:** I ran `'<project>/.tools/dotnet/dotnet' --version` (prints 10.0.404). DRAFTER_RULES item 5 prefers reading usage from a header; this was a version print only.
- **Reads in the TUESDAY tree:** I listed `/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/` names, and one `grep` against `STATE-tuesday.md` failed because the file does not exist. Nothing of Tuesday's handover was read.
- **Not done:** no `decision_queue.sh` in any form, no card read, no Jira call. No write outside the kit, its sidecar, this report and `<d>`.
- **What `<d>` holds:** the tool copies (`cp -n`), the drafter's programs, fetched sources, logs and outputs.

## Anything I could not source
- Tuesday's s364 handover wording ("context-right area and a header-menu place") was not read; the kits' own words were used instead.
- No approved screen says whether round 2 should build the Large pane. The screens show the pane only as a stand-in for data no module carries, and they show the reservation without a pane on O4 and U3. Hence the KEEP default (Q-C2).
