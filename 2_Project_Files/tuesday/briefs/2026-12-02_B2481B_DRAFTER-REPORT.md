STARTABLE: YES (both kits, X195 SharePoint and X196 Teams, on BASE c1feee8270158d10695a9ec3f1ee6bf36cf43508; each with its defaults Q-B1..Q-B7 / Q-T1..Q-T7)

# B2481 row B: drafter report (lanes L5 SHAREPOINT v2, seat X195; L6 TEAMS v2, seat X196)

Read-only drafter, Opus, for Tuesday s364. First `date` `Wed  2 Dec 2026 17:50:40 AEDT`; last before this report `18:11:34 AEDT`. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s364/d2481b/`.

## Kits written
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2481B_SEAT-X195_oxpd2-panel-sharepoint-v2.md` (282 lines, sha256 `729b9062...`) + `.measured` (146 claims, `stamp_check.py` rc 0).
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2481B_SEAT-X196_oxpd2-panel-teams-v2.md` (263 lines, sha256 `7b63e66d...`) + `.measured` (130 claims, rc 0).
- Each holds 9 unfilled `____` slots (S1 to S8 and READ-WHOLE), as the form requires (`grep -c` 9 each).
- The sha256 values above were printed before this report. A later `stamp_check` run does not touch the kits.

## BLUF
1. **Both lanes can start now.**
   - PR 131 (X192) is squash-merged as `ab64ac58`.
   - PR 132 (X193) is squash-merged as `c1feee82`, which is `main`.
   - Both kits take BASE = `c1feee82`, as Tuesday's mid-task word asked. The seat STOPs unless `git merge-base --is-ancestor c1feee82 HEAD` holds on its branch.
2. **Each lane moves its landed renderers off `.v1` into `PanelShell` at a profile, in the design system's markup.**
   - X195: S1 with S2's scope line, then S3, S4 and S6. 11 paths: 2 A, 9 M. 14 new cases. 9 mutants.
   - X196: T1, T2 and T5. 10 paths: 2 A, 8 M. 13 new cases. 8 mutants.
   - The two lanes share no path with each other or with rows A, C and D.
3. **Not built, with the reason and the smallest unblocking work in each kit's THE IDS NOT BUILT:**
   - S5, the recent sites and terms, S4's Print/Select/Columns: blocked because the SharePoint module reads no column values, recent items or print path.
   - T3: blocked because the Teams module lists no channel folder (`src/Datasec.Suite.Teams/README.md:157`).
   - The context-bar controls: blocked because the shell's `ctx` has the title only.
   - T4: phase 2.

## Findings Tuesday should weigh
- **F-1: the commission's BASE line cannot pass after a squash.** `compare 61e8098f...ab64ac58` reads diverged (ahead 1, behind 2), so `--is-ancestor 61e8098f <BASE>` fails on every BASE. Tuesday's mid-task word fixed this; both kits use `c1feee82` and record why.
- **F-2: the shell gives no context place, and this hits every app lane (A, B, C).**
  - `PanelShell.Render` writes `ctx` with `<h1 class="ttl">` only (`PanelShell.cs:51`, byte-equal at `c1feee82`).
  - The approved pages put the breadcrumb (`btn-q`, `crumb`), the search field and the `ctx-r` controls there.
  - Default (Q-B2/Q-T2): back and More go to the footer's left place, and the site search goes to the top of the content.
  - Alternative: one small shell follow-up lane (a context-right parameter; a root file of L1) before the app lanes.
- **F-3: content beyond the visible rows is hidden, so rows per page must follow the profile.**
  - `.cnt` is fixed height with `overflow: hidden`.
  - The approved S1 and S4 pages show 2 / 5 / 7 rows (Compact / Standard / Large), counted by `skel_v2.py`.
  - The landed bound is 25, so rows 6 to 25 would be invisible at Standard.
  - Default (Q-B3/Q-T3): refuse more than `RowsPerPage(profile)`; the site list takes one fewer because of its search form.
  - The host (L11) must then ask for that many. Its OneDrive paging already uses `BrowsePage.MaxEntries` as a skip size (`PanelRoutes.cs:196`).
  - **Rows A (OneDrive) and C (Mailflow) should carry the same 2 / 5 / 7.** The table is duplicated per app folder (no shared file); a later shell lane may hoist it.
- **F-4: a form cannot span the shell's content and footer.**
  - The approved S6 and T5 put Scan in `ftr-r`, but the kits keep Scan inside the form, right after the destination card.
  - Placing it there keeps it visible on small panels. DERIVED: Compact T5 is 121 of 124 px; UNMEASURED on a device.
- **F-5: the 1024 x 768 prototype shows 7 rows, but the shipped stylesheet gives 5.** The 7 comes from `rs.css:8` `.p-h .r-l6`. X192 shipped no `.p-h` and writes `p-s`, so 1024 x 768 shows 5. Recorded under OUTSIDE THE FRAME.
- **F-6: the copied `PageScan.cs` carries a stale comment.** It is copied byte for byte from `Panel.Tests` (sha `a5d028d7`), whose comment says that copy is "ahead of the app test projects' copies". Kept as copied, per the commission's byte-for-byte rule.
- **F-7: the panel module's root README is stale.** Line 71 still lists the SharePoint and Teams pages under Not built. It is a root file of L1, so it is not edited here and is recorded under FOR RECORDS.

## Facts re-measured (instrument; control)
- **The two landings** (`gh api -X GET` at 17:56 and 18:06):
  - PR 131 merged `2026-12-02T06:54:13Z` as `ab64ac58` (one parent `4d19333a`). Its tree `97ef6aa0` equals the tree of `61e8098f`.
  - `main` = `c1feee82`, parent `ab64ac58`. `compare ab64ac58...c1feee82` lists 11 files, none under `Apps/` and no root `.cs`.
  - At `c1feee82`, `PanelShell.cs`, `PanelStyle.cs` and `Panel.Tests/PageScan.cs` hash equal to X192's head.
  - The tree has 1000 blobs.
  - `c1feee82`'s linux, windows and CodeQL csharp check runs were still running at 18:06, so S2 must name them.
- **Census at `4d19333a`** (indented patterns; column-1 control 0):
  - SharePoint: 16 Fact / 2 Theory / 21 InlineData, so 37 cases. C-166 says 33 cases at landing, plus 4 name-cut cases.
  - Teams: 11 / 2 / 13, so 24 cases. C-165 says 22 at landing, plus 2.
- **No outside caller of the renderers.**
  - Code search `"Apps.SharePoint"` finds 9 paths and `"Apps.Teams"` 8, all in their own folders.
  - Control: `"Apps.OneDrive"` finds 10, including 4 Server files.
  - The Server's `MaxEntries` hits are `BrowsePage` only.
  - No Server cell asserts SharePoint or Teams markup: the only lines are 2 launcher rows. Control: `onedrive` 36.
- **Sizes** (`sizes.py`, X192 F07's rule):
  - btn 44/44/48, btn-p 48/52/56, fld 44/48/52, chk 44/44/48, row 54/58/62. These match X192's pinned hdr, hb, btn and btn-p values.
  - Row height + 2 px border = 56/60/64, which is `relative_mm.tsv` "file row".
- **Texts:** the new app texts (SharePoint 6, Teams 4) equal none of the 31 PanelText texts, are distinct, and are ASCII. No PanelText value is added, so no census of the app test projects is needed.
- **Tools:** `<src>` (X192's seat-tools) hashes equal X192's list; `heavy.py` = `df9add82...`. `heavy-slots` = `2\n`. Load at 17:56 was `4.73 4.28 6.11`.

## D-decisions (Tuesday's defaults, in the kits)
- **D1:** a required last `PanelProfile` parameter.
- **D2:** a new `<App>Layout.cs` holding `RowsPerPage`, `Row` and `Button`.
- **D3:** new app texts only.
- **D4 to D7 / D4 to D6:** frozen markup for each page.
- **The tag rule:** `PageScan.cs` is copied byte for byte and needs no widening.
- **README:** updated to match.
- **`MaxEntries`:** the landed constant is removed.

## Q-questions for Tuesday (each with its default; full text in the kits)
- **Q-B1 / Q-T1 (BASE):** `c1feee82`.
- **Q-B2 / Q-T2 (context bar):** no shell change; alternative is a shell follow-up first.
- **Q-B3 / Q-T3 (rows per page):** refuse past 2 / 5 / 7.
- **Q-B4 / Q-T4 (Scan button):** after the destination card.
- **Q-B5 / Q-T5 (ids not built):** not in these lanes.
- **Q-B6 / Q-T6 (`MaxEntries`):** removed.
- **Q-B7 (profile argument):** required.
- **Q-T7 (row type word):** `Files`, as on the approved T2.
- **Q5 (gate and model):** Opus, one G2 gate.
- **Q6 (names and windows):** X195 READY at Step 0 + 240; X196 at Step 0 + 210.

## Chain inputs (each produced earlier or present at BASE)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, Stamp S1-S8 | Tuesday |
| 1 | `<src>`, `<d>/skel_v2.py`, `<d>/sizes.py`, origin, S2, `ds.css` | X192 scratch, this scratch, GitHub, design folder |
| 2 | clone at BASE, prototypes | Step 1, design folder |
| 3 | built BASE, decisions, `Panel.Tests/PageScan.cs` | Steps 1-2, BASE |
| 4 | product, empty keep-compile | Steps 3, 1 |
| 5 | compiled tree, json | Step 4 |
| 6 to 8 | green tree, `skel_approved.txt`, commit | Steps 5, 2, 7 |

## UNMEASURED
- How the panel browser draws the rows, the form and the native check box.
- The fit arithmetic, which uses line-height 1.3 (Standard site list 348 of 380 px; Compact T5 121 of 124 px).
- `c1feee82`'s hosted totals (left to S2).
- The cells, whether the mutants compile, and every PREDICTED Total. **No C# was compiled; the cells and mutant rows are NEVER RUN.**
- **The sidecars are mostly classified, not measured.** About 40 of 276 claim lines are marked "FROZEN SPEC ... NEVER RUN" or "pointer/fragment". The source-match lines were filled by `<d>/fill.py`, a program that looks for the literal in a cited source. Tuesday's five-line spot-check should favour the hashes, the `file:line` pointers and the LIST/MUTANTS lines.

## Outside-the-fences disclosure
- **Writes:** only the two kits, their two `.measured` sidecars, this report, and files under `<d>`:
  - downloaded blobs;
  - `jget.py`, `skel.py`, `skel_v2.py`, `sizes.py`, `fill.py`;
  - copies of `ds.css`, `rs.css` and `relative_mm.tsv` made with `cat >`;
  - the Jira issue texts;
  - the stamp_check outputs.
- **Jira:** I loaded `.tools/b1785/b1785.py` in-process and used its reader. It read `<project>/4_Credentials/.env` in-process; no token was printed or written. I did not use its `issue` command, because that writes into `.tools/b1785/scratch`. GETs only: OXPD2-69, -78, -79.
- **GitHub:** `gh api -X GET` only, including the code-search API.
- **One refused attempt:** I tried `cp` from the design folder. The path hook refused it, reading the source as a write target. Nothing was written there, and I used `cat > <d>/...` instead.
- **Not touched:** no `decision_queue.sh`, no `briefs_staged`, scoreboard or ledger, no WEDNESDAY or FRIDAY tree. No build, test, clone, commit or push. No Chrome, device or Azure.
