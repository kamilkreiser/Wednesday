STARTABLE: YES (one lane: the panel shell v2, seat X192, OXPD2-69; every other panel lane waits on it)

# B2474 drafter report (planner-drafter, read-only, for Tuesday s363)

Clock: first `date` of the drafter's reads `Wed  2 Dec 2026 15:56:57 AEDT`; kit written after `16:06:33`; last `date` `16:11:52 AEDT`. Model: claude-opus-5-5. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s363/d2474/`.

## Outputs
| File | Bytes (`wc -c`) |
|---|---|
| `tuesday/briefs/2026-12-02_B2474_PANEL-PAGES-PLAN.md` | 15868 |
| `tuesday/briefs/2026-12-02_B2474_SEAT-X192_oxpd2-panel-shell-v2.md` | 55379 (final; the sidecar was built on this text) |
| `tuesday/briefs/2026-12-02_B2474_SEAT-X192_oxpd2-panel-shell-v2.md.measured` | 10924 |
| this report | - |
`stamp_check.py <kit>` alone: rc 0, `stamp_check: 117 claims, 117 measured, 0 not measured`. The kit holds 9 four-underscore slots (S1 to S8 and the last line), 0 bytes above 0x7E, 0 hits of the underscore-aware owner-name pattern (control `x_by_<name>_y` fired 1).

## BLUF
1. **X192 is startable today.** It owns only the root `.cs` files and README of `src/Datasec.Suite.Panel/` and `tests/Datasec.Suite.Panel.Tests/`; open PRs 129 (SharePoint library) and 130 (Jobs) touch neither (MEASURED by GET of their file lists); B2472 and B2473 write no repository path.
2. **Why the shell first (MEASURED at main `43e854cb` by GET):** the served stylesheet has no colour and a landed cell forbids colour (`PageRuleTests.cs:41` R03); the frame writes only `<h1>` and the body (`PanelFrame.cs:55`, `:56`); the tag rule admits no `div` (`PageScan.cs:17`). Jira OXPD2-70 and OXPD2-78 each say "Depends on: the panel shell ticket".
3. **X192's shape:** a profile enum (Standard = 0 = the M577); `PanelShell.Render` with the four parts; the stylesheet = the approved `ds.css` lines 7 to 9 and 23 to 291 byte for byte (extract 273 lines, 18847 bytes, sha256 `3d6459a4...`), one shell rule, and the five landed rules under `.v1`; the landed frame writes `<body class="v1">` so NO landed page changes look or text; `div` added to the Panel.Tests tag list; R03 becomes "only the nine colours". 12 new cases, 10 mutants, 9 paths (4 A, 5 M). Hosted PREDICTED: total 4053 (4041 + 12), rules 988 (984 + 4).
4. **After X192 lands:** app lanes OneDrive (OXPD2-78), SharePoint, Teams (OXPD2-79), Mailflow (OXPD2-80) in parallel, each in its own `Apps/<App>/` folder and its own existing test project; the shell partition serially (states OXPD2-70, then common pages OXPD2-81). Hub (OXPD2-71/72) and Universal Print (OXPD2-81) pages wait on a panel scaffold (new test projects) and, for use, on the card path and the Pull/Secure library.

## Lanes (one line each: owned directory, lock, size in lock-days, ESTIMATE)
- **L1 SHELL v2 (X192, NOW):** `src/Datasec.Suite.Panel/*.cs` + README (root only) and `tests/Datasec.Suite.Panel.Tests/**`; HEAVY slot + partition of both; 1 (9 paths).
- **L2 STATES (after L1):** `src/Datasec.Suite.Panel/States/**` + Panel.Tests (serial with L1, L3); HEAVY + partition; 1.5.
- **L3 COMMON (after L2 or L9):** `src/Datasec.Suite.Panel/Common/**` + Panel.Tests or a new project; HEAVY + partition; 2.
- **L4 ONEDRIVE v2 (after L1):** `src/Datasec.Suite.Panel/Apps/OneDrive/**` + `tests/Datasec.Suite.Panel.OneDrive.Tests/**`; HEAVY; 2.5; breach: Server cell `PanelCellTests.cs:275`.
- **L5 SHAREPOINT v2 (after L1):** `Apps/SharePoint/**` + `tests/Datasec.Suite.Panel.SharePoint.Tests/**`; HEAVY; 1.5.
- **L6 TEAMS v2 (after L1):** `Apps/Teams/**` + `tests/Datasec.Suite.Panel.Teams.Tests/**`; HEAVY; 1.
- **L7 MAILFLOW v2 (after L1):** `Apps/Mailflow/**` + `tests/Datasec.Suite.Panel.Mailflow.Tests/**`; HEAVY; 2.
- **L8 HUB (after L1, L9; device parts after OXPD2-64/72):** `src/Datasec.Suite.Panel/Hub/**` + a new Hub test project; HEAVY; 2.
- **L9 PANEL SCAFFOLD (any time; disjoint from L1):** the slnx, the Panel csproj's InternalsVisibleTo lines, three new empty test projects with lock files; HEAVY + slnx/props partition; 0.5; needs an unlocked restore (its own kit shape).
- **L10 UNIVERSAL PRINT (after L1, L9):** `Apps/UniversalPrint/**` + its new test project; HEAVY; 1.5.
- **L11 HOST ROUTES + PROFILE (after each app lane):** `src/Datasec.Suite.Server/Panel/**` + `tests/Datasec.Suite.Server.Tests/Panel*`; HEAVY; about 2 per app.

## Facts re-measured with instruments
- main `43e854cbb0e735aea5a50206a75c16209e7bf681` (`git ls-remote`); push run 46811995262 attempt 1, four jobs success; linux `total: 4041`, `succeeded: 4037`, `skipped: 4`; windows `total: 4041`, `succeeded: 4020`, `skipped: 21`; `GUARD: clean (40 files)` / `(41 files)`; `RULES: clean (984 files)`; `Ran 133 tests`; `UNIT-TEST FLOOR: ran 133, floor 133` (`grep -o` over the saved logs; the tree's blob count 984 agrees with the rules count).
- Panel tree at main: 39 paths under `src/Datasec.Suite.Panel/`, five panel test projects; no `Apps/UniversalPrint`, no hub folder (`grep` over the 984-path list).
- `PageScan.cs` is byte-equal in all five panel test projects (sha256 `6e659827...` five times).
- Panel.Tests census: `[Fact` 19, `[Theory` 6, `[InlineData(` 44, MemberData 0, column-1 0: 63 cases; labels H 6, R 9, S 9; `F01_` 0.
- No test under `tests/` asserts `<body` (0; control `<title>` 21 in the panel projects).
- `ds.css` sha256 `ace1afaa...` (= document SOURCES row 13); 212 colours, all of the nine; 0 of rgb, hsl, url(, @import, gradient, transparent, opacity, shadow; 0 tabs, 0 double quotes, 0 bytes above 0x7E.
- Jira (GET, `project = OXPD2 AND ( ... )`, control 0 issues): OXPD2-67 to OXPD2-86 exist, all Backlog but none Done in the panel set; OXPD2-69's Done-when quoted in the kit.
- toolchain `<project>/.tools/dotnet/dotnet --version` -> `10.0.404`; `heavy-slots` `2\n`; load `3.49 3.15 4.75` at 16:04; `matching-refs/heads/b2474` 0 (control `b2` 91).
- seat-tools: five files copied with `cp -n` from `fleet/state/s359/d2435E/seat-tools/`, sha256 equal to kit X184's list.

## D-decisions (the drafter's, as defaults for Tuesday)
- D-a: the shell lane restyles no landed page (`.v1` scope) so it stays disjoint from every app folder and from the Server tests.
- D-b: the design-system text is copied by program from the approved file and pinned by sha256 in a cell; no size is taken from `screens.tsv` (gate B2469 F1).
- D-c: no `PanelText` or `PanelRenderFailure` value is added (app tests compare their strings with every `PanelText`; `ShellPageTests` pins 31).
- D-d: each app lane copies the widened `PageScan.cs` into its own project later; X192 changes only the Panel.Tests copy.
- D-e: Chrome is not used by X192 or its gate; every check is static (plan section 3).

## Q-questions for Tuesday (each with its default; the kit's Questions section carries them)
- **Q-X1 landed pages:** default keep them as they look under `.v1`; alternative move them into the frame here (then four app folders and the Server cell join this lane).
- **Q-X2 stylesheet source:** default `ds.css` lines 7-9 and 23-291; alternative the whole file (ships the proposal comment and the prototype furniture).
- **Q-X3 header links:** default anchors `a.hb` + one shell rule `a.hb { text-decoration: none; }`; alternative GET forms with buttons.
- **Q-X4 native bar:** default no `nat` element (reserve stays in `ftr`'s offset); alternative an empty `nat` div.
- **Q-X5 profile default:** default `Standard = 0` (the M577); alternative a required argument.
- **Q-X6 backlog item 221 (wide link rule):** default not in this lane; alternative fix the Panel.Tests `Origin` pattern here.
- **Q-X7 tag rule:** default `div` only; alternative also `label`, `h3`, `b`.
- **Q5:** default Opus, ONE G2 gate on Opus 5.5, round 1 of 2.
- **Q6:** default names `X192`, `b2474-x192`, branch `b2474/x192-panel-shell-v2`, pane `Datasec/OXPd2-X192`; READY at Step 0 + 240.
- **Q-P1 (plan):** the L4 OneDrive lane's breach at `tests/Datasec.Suite.Server.Tests/PanelCellTests.cs:275`: default the L4 kit keeps that link markup or carries that one line as an allowed edit with L11 closed.
- **Q-P2 (plan):** proposed Jira items for a records kit (none filed): the panel scaffold; host routes for SharePoint, Teams and Mailflow pages and the per-device profile; the swapped `screens.tsv` columns (F1); Gate B's ruling on OXPD2-67 if B2473 does not record it. Default: fold into B2473's successor records kit.

## UNMEASURED
- Nothing of X192 was compiled; every test number is PREDICTED; `Directory.Build.props` was not fetched (TreatWarningsAsErrors RELAYED from kit X184; the seat re-prints it).
- Whether long raw-string lines or the 18 KB constant trip an analyzer (Compile FIRST answers it).
- How the panel browser draws the frame (absolute positioning, fixed frame size, fonts, the native bar); the profile per device; every lane size and the load of parallel builders.
- The renderer-to-v2-id mapping beyond the renderers' names.

## Chain inputs (kit)
Printed in the kit's CHAIN INPUTS table: each step's inputs come from an earlier step, the stamp, the origin, or the approved design folder (its hash proved at Step 1).

## Outside the fences (disclosure)
- Jira: two GET-only helpers written in scratch (`d2474/jira_search.py`, `d2474/jira_issue.py`) in the form of the project's `.tools/b1829/scratch/jira_get.py`; they read `<project>/4_Credentials/.env` in-process by NAME and printed no token; every JQL was `project = OXPD2 AND ( ... )`. Their JSON outputs sit in scratch.
- GitHub: GET only under OXPd's `GH_CONFIG_DIR`; one log fetch first failed on terminal escapes and was repeated with `--allow-escape-sequences` (GET).
- Read in the project's local folders (read-only): `CLAUDE.md`, `BACKLOG.md` (items 130-140, 221, 222, and a search), `CLARIFICATIONS.md` (C-193 to C-200), the `Panel_Screens_v2` folder, `.tools/` listings and one `od -c` of `heavy-slots`, the X18x STATUS files by one `grep` for a `MUTANTS:` line. Nothing written in the project, Jira or GitHub. No `cd`, no Chrome, no device, no Azure, no build. The DRAFTER_RULES "two files" rule is widened by the commission (plan, kit, sidecar, report, scratch); no `slots.json` was written (not asked).
- Two hook refusals during reads (a `=====` separator; `cat -A` not on macOS), each re-run in a corrected form; no effect on outputs.
