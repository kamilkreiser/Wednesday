STARTABLE: YES (round 1 of lane L4 can start on BASE c1feee82: the v2 renderers for O1, O12 and the print page are added beside the served pages, and nothing outside the OneDrive folder and its test project changes. Putting them on the printer needs lane L11, OneDrive part)

# B2481 row A: drafter report, lane L4 ONEDRIVE v2, seat X194 (Tuesday s364)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2481A_SEAT-X194_oxpd2-panel-onedrive-v2.md`, with its sidecar `.measured` (`stamp_check.py`: 165 claims, 165 measured, rc 0; 9 slots unfilled, as the kit form requires). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s364/d2481a/`. First `date` `Wed  2 Dec 2026 17:50:38 AEDT`; last before the report `18:10:07 AEDT`.

## BLUF
1. **Round 1 = O1 (the list), O12 (the scan page) and the print page, as NEW overloads that take a `PanelProfile`**, built inside `PanelShell.Render`. The landed overloads stay byte for byte. 19 new cases (OneDrive executable 35 -> 54), 11 mutants, 7 paths (3 A, 4 M), one G2 gate. No outside edit.
2. **Why "beside" rather than "in place" (Q-A1):** the shell's frame is fixed in size with `overflow: hidden`. The content part shows 2 / 5 / 7 rows (Compact / Standard / Large), worked out by program from `ds.css`. The host pages by `MaxEntries = 25` and passes no profile. So a restyle in place would serve a list where entries 6 to 25 cannot be reached. It would also break Server cells beyond the commission's single `:275` line. Those cells are `PanelCellTests.cs:244` and `:245` (which count `<li>`) and `:256` (no `page=` on page two). This is the working copy's OneDrive flow (C-94) before Christmas.
3. **The commission's ancestry rule cannot hold as written.** It uses `merge-base --is-ancestor 61e8098f <BASE>`. Squash landing made X192's head NOT an ancestor of BASE (compare reads `diverged` 2/2). Following Tuesday's 18:0x message, the kit STOPs unless `c1feee82` is an ancestor of the seat's HEAD (Step 1 and Step 8).
4. **Blocks named for later rounds of L4.** (a) The shell's fixed header and context block Select, the view switches and the menu. They have no context-right or menu place (`PanelShell.cs:48` to `:51`). The smallest lane that clears this is a shell follow-up (L1) that adds those two places. (b) The library's "Not in the module yet: thumbnails, sort, search, rename, delete, create folder, Shared libraries" (`src/Datasec.Suite.OneDrive/README.md:47`) blocks O2 thumbnails and O5 to O9. (c) The host routes (L11) block O4 to O7.

## Facts re-measured (instrument; control)
- BASE `c1feee8270158d10695a9ec3f1ee6bf36cf43508`: `git/ref/heads/main` GET. It has one parent, `ab64ac58`. The tree holds 1000 blobs. The shell's files are `cmp`-equal to X192 head's. Only `Datasec.Suite.Panel.csproj` differs, by X193's lines. Compare `61e8098f...c1feee82` reads `diverged` 2/2.
- BASE push run (in progress at 18:0x): rules job `RULES: clean (1000 files)`, `UNIT-TEST FLOOR: ran 133, floor 133` (log GET with `--allow-escape-sequences`). The linux and windows totals were not printed yet. 4099 is DERIVED (4096 + X193's three skeleton cells), not read.
- `ds.css` sha256 `ace1afaa...` (shasum). My extract is 273 lines, 18847 bytes, sha256 `3d6459a4...`, equal to X192's.
- Geometry by program over the extract: content heights 124 / 380 / 556 px, rows 56 / 60 / 64 outer, gaps 8 / 10 / 12, padding 2 / 10 / 12. That gives 2 / 5 / 7 rows. `btn` reads 44 / 44 / 48 and `btn-p` 48 / 52 / 56. Each equals `relative_mm.tsv` (touch target, primary action, file row).
- Page check: `skeleton_b2481a.py` (mine, sha256 `76e69511...`). It compared the frozen pages with the 12 prototype files and printed 12 of 12 EQUAL, `TOKENS: 11 classes used, 0 not in ds.css []` and `CONTROL ... FIRED`, rc 0. It runs after closed lists of deferred controls and six declared deviations, all listed in the kit.
- Tag and link rules: a Python emulation over the three frozen pages found 0 findings; a planted `<label>` was found. The `Panel.Tests` `PageScan.cs` copy at BASE has sha256 `a5d028d7...`; the OneDrive copy has `6e659827...` (`"div"` 0, control 1).
- OneDrive test census at BASE (indented greps): `[Fact` 15, `[InlineData(` 20, giving 35. X192's STATUS records `Total: 35, Failed: 0` twice (RELAYED).
- Server readings of the served markup at BASE (`grep -n -F`): `PanelCellTests.cs:244`, `:245`, `:256`, `:275`, `:329`; `PanelFakes.cs:617`; `PanelDeviceCellTests.cs:210`, `:433`. The host calls the landed overloads at `PanelRoutes.cs:218`, `:251` and `:393`, and pages at `:196`, `:204` and `:216`.
- `"Next"` occurs 0 times in the Panel module (control `"Cancel"` 1). `PanelFrame.Render(` has 18 callers (4 root, OneDrive 3, SharePoint 4, Teams 3, Mailflow 4).
- Jira OXPD2-78 (GET) Done-when names O1 to O9 only. The design document's notes send O10 and O11 to OXPD2-79.
- Machine: `heavy-slots` `2\n`; load `4.82 4.09 5.14` at 18:04; `.tools` holds 0 `x194`/`b2481` names (control `x192` 1); `matching-refs/heads/b2481` 0 (control `heads/b2` 93); dotnet `10.0.404`.

## D-decisions (Tuesday's defaults in the kit)
D1 the landed overloads are unchanged and the v2 code is added. D2 `PageSize` is 2 / 5 / 7. D3 to D5 freeze the markup of the three v2 pages, held as constants in `skeleton_b2481a.py` and copied by program into the test file. D6 adds one text, `Next`, in a new `OneDriveStrings.cs`; there is no `PanelText` value. D7 copies `PageScan.cs` byte for byte from `Panel.Tests`. D8 adds a new `Apps/OneDrive/README.md`. No route is added, so there is no `OneDrivePaths.cs` this round. That rule is stated for later rounds.

## Q-questions for Tuesday (each with its default; full text in the kit's Questions)
- **Q-A1** beside, not in place (default). This is the main call.
- **Q-A2** 2/5/7 rows.
- **Q-A3** Up as a footer-left `btn`.
- **Q-A4** type tag `Folder`/`File`.
- **Q-A5** the print page takes O12's skeleton.
- **Q-A6** scope: O1, O12 and print now; O2 to O7 in later L4 rounds; O8 and O9 after the blocks; O10 and O11 to the OXPD2-79 lane.
- **Q-A7** byte-equal `PageScan` copy, comment included.
- **Q5** Opus, one G2 gate.
- **Q6** names: X194, branch `b2481/x194-panel-onedrive-v2`.
- **For the plan (not the kit):** the L11 OneDrive switch is a small Server lane and the one that puts v2 on the printer. It owns the Server lines listed above. If OXPD2-69's "landed OneDrive pages render in it" is wanted served before Christmas, commission it right after X194 lands.

## Chain inputs (each produced earlier or present at BASE)
| Step | Inputs | Source |
|---|---|---|
| 0 | the kit, stamp | Tuesday |
| 1 | `<src>` (5 copied tools + `skeleton_b2481a.py`), `heavy.py` (S8), origin, `ds.css` | drafter scratch, Tuesday, GitHub, design folder |
| 2 | files at BASE | Step 1 clone |
| 3 | `skeleton_b2481a.py`, prototypes | Step 1 gate copy, design folder |
| 4 | built BASE, DECISIONS, the program's constants | Steps 1, 3 |
| 5 | compiled tree, `mutants_x194.json` | Step 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree, program, `words.py`, message file | Steps 6, 1 |
| 8 | commit, origin/main, `hosted3.py` | Steps 7, 1 |

## UNMEASURED
- How the panel browser draws the frame, an `a.rn` link, absolute positioning and the fonts.
- Whether 2/5/7 rows show on a device.
- BASE's linux and windows totals (S2 gives them).
- Every test count after the change (PREDICTED).
- Whether the C# compiles, and the mutants (NEVER RUN; Compile FIRST is in the kit).
- The `mutants_c3.py --list` line for 11 rows and 14 cells (form RELAYED from X192).

## Outside-the-fences disclosure
- **Written:** the kit, its `.measured` sidecar, this report, and scratch files under `fleet/state/s364/d2481a/`:
  - GET copies of repo files;
  - `seat-tools/`: five tools copied with `cp -n` from `s363/d2474`, plus my `skeleton_b2481a.py`;
  - `bin/`: copies of B2474's GET-only Jira helpers;
  - outputs.

  A `__pycache__` my own import made in `seat-tools/` was MOVED to `d2481a/_quarantine/` (not deleted), so `<src>` holds exactly the six listed tools.
- **Network:**
  - `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`.
  - Two Jira GETs (OXPD2-78, OXPD2-69) through the B2474 helper. It reads the project `.env` in-process by name and printed no token.
- **Read locally:**
  - OXPd `CLAUDE.md`, history and CLARIFICATIONS (by grep);
  - BACKLOG items 221 and 222;
  - the design folder;
  - X192's STATUS (for its OneDrive totals);
  - `EXPIRING-GRANTS.md` line 18, which still says OXPd first, "as many OXPd agents as the code partition and the one wave lock allow".
- **Not done:** nothing written in OXPd, on GitHub, on Jira or on any board; no `cd`, build, test, Chrome, device or Azure; `decision_queue.sh` not used.
- The report names the commission's card id only by reference to the commission. The kit holds no person's name and no card id (grep 0).
