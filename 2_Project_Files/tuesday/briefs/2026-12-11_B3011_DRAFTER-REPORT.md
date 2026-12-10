STARTABLE: YES after the stamp. Kit X445 (Lane P) carries 485 (code), 489 and 470 (pin cells), 486 (words only, cause recorded) and the README halves of 465 and 239: 8 owned paths, 3 new cells (9 rows) plus Y11/Y12 edits, 4 mutants, no Server path, no device.

# B3011 DRAFTER REPORT: OXPd_2 Lane P panel follow-ups (X445)

Drafter B3011 (claude-opus-5-5). Reads ran Thu 2026-12-10 23:58 to Fri 2026-12-11 00:09 AEDT (`date`). Writes: the kit, its `.measured` file and this report, plus scratch files under my session scratchpad (`/private/tmp/claude-501/s/183735985223/scratchpad/b3011/`). The kit file did not exist at start. Marks used: MEASURED / RELAYED / DERIVED / PREDICTED.

## Outputs
- Kit `2026-12-11_B3011A_SEAT-X445_oxpd-lane-p-panel-follow-ups.md`: 10238 B. Stamp S1-S7 `____`; last line `READ-WHOLE-BY-TUESDAY: ____`.
- Sidecar `.measured`: 16 claims, 16 measured. `stamp_check.py <kit>` returns rc 0 in launch mode. The 14 repo aliases are sized at the stamp with `STAMP_CHECK_REPO`.
- **Seat read list** (by program, `git show 087be3f3:<path> | awk` ranges, `wc -c`): 38330 B of ranges plus CLAUDE.md 12166 B whole = **50496 B**. With the kit (10238 B) it is 60734 B, under 60 KB on either count.
- **My own read list** (`wc -c`): the commission 4372, the sweep 15274, the template 12489, the B3004 report 6140, ANSWER-2 904 and project CLAUDE.md 12166, totalling 51345 B. On top of that I read the 18 Lane P BACKLOG items whole (extracted by program, 46886 B), the heads of C-375, C-376 and C-386 to C-388, and source ranges.

## Facts measured
- At 23:58:26 main was `087be3f3ba9b8251d806ed97f546a18bd657afbf` (gh GET). At 00:02:54 main had moved to **`70711e0b6c28d9ff78efee2be572e76f9f27b2f1`** (PR 292 landed; 1 ahead of 087be3f3, 0 behind; 10 files). None of those files is aliased in the kit, so blobs and line numbers are the same at either base. I read everything at 087be3f3 in the x442 lane clone, read-only. Open PRs are now 0. The kit tells the seat to take S2's main and to rebase if main moves.
- `<project>/.tools/b3011a-x445` is absent. `matching-refs/heads/b3011` is 0 (control b2836 is 4). There are 0 `x445` names in Briefs (control x442: 5). heavy-slots = 2. dotnet = 10.0.404. The `<src>` sha16 values match B3004A's S6.
- **486, Q1 measured by program:** the cause is in the repo and it is deliberate. `LauncherPage.cs:157` (`_ => null,`) gives Universal Print no target. `PanelRoutes.cs:166` (`new(PanelApp.UniversalPrint, false),`) passes it off, because no job source is wired (the UniversalPrintRoutes summary; NotWiredHeldJobs). PB03 already pins "Universal Print never a link" with every app available. Making the tile a link would send users to a page that always answers 503, and the change would be in Server (Lane S). **So the kit records the cause and fixes only the stale words at LP:54 and LP:150**, following your Q1 ruling: "fix only if the cause is in the repo". The cause is in the repo, but it is a design choice rather than a defect. See Q2.
- 485: `HubFrame.cs:37` already writes the plain `<div class="frame">` for signed-out hub pages, so the fix copies a shape the repo already uses. `MessageDialog.Over` accepts both frame forms (Y13). No Server test renders a signed-out state (git grep: state names outside Panel occur only in Sessions and Hub H02, which compares header lines only).
- 489: PB11's inequalities were evaluated by a python model of PanelStyle.cs (`fit.py` in scratch). At base every profile fits. mTileTall makes Standard need 412 against 380 available (red); mRailTall makes Standard flow 528 against 416 available (red). This is a model, not the C# cell: DERIVED.
- 465: the host maps the printer side (`HOST:211-216`) and the phone side (`HOST:217-218`). `HubPaths.PhoneCode` has 0 references in Server at 087be3f3 and 0 at 70711e0b (by raw GET of the 3 changed or hosting files).
- 244 and 249: the cells for the surrogate pair and for 80/81 already exist at `PanelHtmlTests.cs:61-65`, so nothing is left to code (see Dropped).

## Frozen texts checked at drafting (commission rule)
- Commit message: M1-M5, 389 B, sha256 `8faa1c4b08a87fc33be070e4438e4501f902fd27397ea744434eb5149787933f`. Rebuilt from the kit's M lines, it gives the same sha16 (`8faa1c4b08a87fc3`). Subject: `Panel: signed-out state pages keep no rail strip; launcher and rail fit pinned; texts current` (94 B with its line feed). `words.py` gave `WORDS: clean (1 files)`, rc 0. `words.py --control` gave `CONTROL FIRED: 13 of 13`. The seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` found 0 hits; its control `_X445_` found 1.
- README and doc texts T1-T8, extracted from the kit by program: `WORDS: clean (1 files)`, rc 0; seat-id 0.
- Predicted counts: T+9 (Panel.Tests +6, Panel.Hub.Tests +3) is **PREDICTED, unmeasured**. The BASE Totals for the two Panel test projects were not measured (no build); the seat measures them in Step 1. Hosted T at 70711e0b is for Tuesday's S2 (B3009A S2 says it is main 70711e0b's push run).

## Lane P items: in, dropped, why
In: **485** (Rule 1 plus Y14, Y11/Y12 edits), **489** (PB11), **470** (P16 pin plus an MR line, no script change), **486** (words), **465** README half (HR:39, HR:51), **239** README half (SPR:44, SPR:46-47).
Dropped:
- **488** (rail links switched-off apps): the rail is `PanelShell.Rail(encodedApp)`, which has no session. Fixing it needs every route (Server, ~28 page renderers' callers) to pass the session's apps, so it belongs to Lane S or Server. See Q3.
- **222, 238, 242, 324, 400**: the points still open are the host's (Server routes, handle table, job source) or records. No Panel-only code is left.
- **244, 249**: already pinned at `PanelHtmlTests.cs:61-65`. 249's Agents texts are Lane A. The rest is information, a records-seat close.
- **280**: restyling the landed v1 pages needs their look. C-386 approved the restyle's screens at 98575609, and the landed pages are not among them (a Kam word). See Q6.
- **303**: what remains is the printer layout and Enter-submit, both device-only.
- **468**: a JavaScript engine in the tests would be a new package (a ruling). See Q6.
- **472**: changes the release form's shape. Server cells UP07/UP08 are in Lane S, and the printer browser's support for the alternatives is unmeasured. See Q5.
- **465** 503 cells: Server (PanelPhoneSignIn.cs, just changed by PR 292).
- **239** points 3 and 6: design or host.
- Q2 items (456, 483) and Q5 items (484, 487) were left out per your rulings.

## Questions for Tuesday (defaults)
- **Q1** 485 shape: default **(a)** the plain frame for signed-out states (as HubFrame). (b) would keep the strip and ask Kam.
- **Q2** 486: default **(a)** words only and record the cause; the tile stays off until a job source is wired. (b) would make UP a link, which is a behaviour change on a Server path and outside Lane P.
- **Q3** 488: default **(a)** move it to the Lane S kit (the session's apps handed to the shell by every route). (b) would split it: a Panel overload now, wiring later.
- **Q4** 470: default **(a)** pin single-space classes (cell P16). (b) would change the served script to split on HTML white space, which moves the script sha pin at `ShellFrameTests.cs:17` and the 802-byte cell, and changes printer bytes.
- **Q5** 472: default **(a)** a Universal Print lane before any job source is wired.
- **Q6** 280 and 468: default **(a)** leave them open (280 needs the landed pages' look; 468 needs a test dependency).

## UNMEASURED / PREDICTED
- No build. No cell or mutant has compiled. Y14 red at BASE (3 rows), P16 red under mTabToken and P15's behaviour under it are PREDICTED.
- PB11 numbers come from the python model (DERIVED), not from C#.
- Every BASE test Total is unmeasured.

## Outside the fences
None crossed. Git: `show`, `grep`, `ls-tree`, `rev-parse` and `cat-file` with `--no-optional-locks` in the read-only x442 clone. GitHub: `gh api -X GET` only, under OXPd_2's GH_CONFIG_DIR. One `dotnet --version`. I opened no `4_Credentials` or `3_Access_Keys` file and used no `cd`. One hook refusal ran nothing (an unquoted `=====` separator). The first `--init` call failed on argument order and wrote nothing; it was rerun correctly.

DRAFTER B3011: DONE
