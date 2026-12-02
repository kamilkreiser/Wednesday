# B2474: OXPd panel pages from the approved v2 screens: the build plan

Read-only planner-drafter B2474 for Tuesday s363. First `date` of the drafter's reads printed `Wed  2 Dec 2026 15:56:57 AEDT`; the last before writing `16:04` (`LC_ALL=C uptime`, same call). Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s363/d2474/`. `<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<V2>` = `<P>/1_Project_Definition/Panel_Screens_v2`. Marks: **MEASURED** (the drafter ran the instrument named), **RELAYED** (read in a record, not re-run), **ESTIMATE** (the drafter's sizing), **UNMEASURED**. Nothing was built, compiled or run in a project; no device, tenant, Azure or Chrome; GitHub and Jira by GET only.

## The authority
- The product owner's tap of 2026-12-02 15:53:03 (RELAYED from the commission, which quotes the live board): option a, "Approve the v2 screens for build"; its detail: "Build starts from these pages, phase-2 screens included in the design but not built first; sizes stay provisional until the M577 is measured."
- Standing: OXPd first until Christmas, as many agents as the code partition allows (RELAYED: commission, `0_Brain/tasks/EXPIRING-GRANTS.md` line 18).
- His accepted answer to question 9 (RELAYED through Jira OXPD2-69's text, read by GET): "library and server work carries on; new panel screens wait for your approval of the v2 components (Gate B); the landed OneDrive pages are restyled after." Gate B is now closed by the tap above.
- Gate B2469 (`tuesday/briefs/2026-12-02_B2469_verify/VERDICT.md`, read whole): GO WITH FINDINGS at c20240e; **F1: `screens.tsv`'s `target_min_px` and `text_min_px` are swapped in all 268 rows. No size in this plan or its kit is taken from `screens.tsv`; sizes come from `relative_mm.tsv` and `ds.css` only.**

## BLUF
1. **Startable today: ONE lane, the shell (seat X192, Jira OXPD2-69, kit `2026-12-02_B2474_SEAT-X192_oxpd2-panel-shell-v2.md`).** Every v2 page needs the design system's stylesheet and the four-part frame, and main has neither: the served stylesheet sets no colour by a landed rule (`tests/Datasec.Suite.Panel.Tests/PageRuleTests.cs:41` `R03_the_stylesheet_sets_no_colour`), the frame writes `<h1>` and the body only (`src/Datasec.Suite.Panel/PanelFrame.cs:42` to `:62`), and the tag rule admits no `div` (`tests/Datasec.Suite.Panel.Tests/PageScan.cs:17`). MEASURED at main `43e854cb` by GET.
2. **After X192 lands, four app lanes can run in parallel**, one per existing app folder and its existing per-app test project (OneDrive, SharePoint, Teams, Mailflow: the projects B2156 line 122 proposed exist on main). The shell partition then runs serially (states, then the common pages).
3. **Waits on infrastructure:** the hub pages (no hub folder, no hub test project; the prompt page is served from `src/Datasec.Suite.Server/Oxpd1/SignInRoutes.cs`; the card path needs OXPD2-64, H3 needs the device proof OXPD2-72); Universal Print pages (no panel folder or test project; the Pull/Secure library is not built: B2156 A1 row, RELAYED); the host routes for the SharePoint, Teams and Mailflow pages (their READMEs say "Not built: the host routes and the handle table"; no OXPD2 ticket found); a per-device profile choice in the host (the host knows no panel resolution: 0 matches of `resolution|width|profile` in `src/Datasec.Suite.Server/Panel/*.cs`, MEASURED; ticket OXPD2-74 records the viewport, no build ticket).
4. **Sizes stay provisional (his tap):** every lane takes `ds.css`'s px as approved and pins them in tests; the millimetre values are the document's table, computed, never measured on a device.

## 1. The screens: first release, app, and what exists on main

**Frame (MEASURED, `awk` over `<V2>/screens.tsv` columns 3, 5 and 10 only, the 800 x 600 rows):** 52 ids: OneDrive 12 (O1 to O12), SharePoint 6 (S1 to S6), Teams 5 (T1 to T5), Mailflow 9 (M1 to M9), Universal Print 4 (U1 to U4), Sign-in hub 7 (H1 to H7; plus H3-s, H3-c, H3-m, H3-d), Shared screens 9 (C1 to C9; plus ST-01 to ST-14). 12 + 6 + 5 + 9 + 4 + 7 + 9 = 52. Pages 268 (`uniq -c` of column 2: 58, 70, 70, 70).

**Not first release (P2, drawn only):** T4, M4, M5, C7 (document section 6 rows, and section 8 "Not in the first release (C-143 answer n)"). **First release: 48 ids + 4 H3 outcomes + 14 states.** Compact (480 x 272) leaves out M1 to M9, O2, O11, S6 (document section 3).

| App | First-release ids | Panel code on main `43e854cb` (MEASURED: tree by GET) | Served by the host? | Jira |
|---|---|---|---|---|
| Shell | the frame for all | `PanelFrame.cs`, `PanelAssets.cs` (no colour), `LauncherPage.cs`, `SignOutPage.cs`, `ErrorPage.cs` | yes: launcher, sign-out, error (`PanelRoutes.cs`) | **OXPD2-69** |
| States | ST-01 to ST-14; C8 | none | no | **OXPD2-70** |
| OneDrive | O1 to O12 | `Apps/OneDrive/` BrowsePage (O1), ScanPage (O12), PrintPage | yes (`PanelRoutes.cs:118` onward: the launcher lists OneDrive only) | **OXPD2-78** |
| SharePoint | S1 to S6 | `Apps/SharePoint/` SitesPage (S1), LibrariesPage (S3), LibraryFolderPage (S4), LibraryScanPage (S6) | no ("Not built: The host routes", its README) | **OXPD2-79** |
| Teams | T1, T2, T3, T5 | `Apps/Teams/` TeamsListPage (T1), ChannelsPage (T2), ChannelScanPage (T5) | no (its README) | **OXPD2-79** |
| Mailflow | M1, M2, M3, M6 to M9 | `Apps/Mailflow/` MailListPage (M1), MailMessagePage (M2), MailComposePage (M3) | no (its README) | **OXPD2-80** |
| Common | C1 to C6, C9 | none | no | **OXPD2-81** |
| Universal Print | U1 to U4 | none (no `Apps/UniversalPrint/`) | no | **OXPD2-81** |
| Hub | H1, H2, H4 to H7; H3 + 4 outcomes | none in `src/Datasec.Suite.Panel/`; the prompt page lives in the Server (`Oxpd1/SignInRoutes.cs`) | prompt page only | **OXPD2-71**, **OXPD2-72** (H3 device), OXPD2-70 (H7 codes) |

(The page-to-id mapping in column 3 is the drafter's reading of each renderer's name against the document's section 6; DERIVED.)

**Buildable NOW on main as it stands: only the shell (X192).** Every other lane needs the shell's stylesheet and frame first (OXPD2-69 "Depends on: the design system ticket"; OXPD2-70 and OXPD2-78 "Depends on: the panel shell ticket", read by GET).

**What the shell provides today (MEASURED by GET at `43e854cb`):** one stylesheet constant `PanelAssets.Stylesheet` (`PanelAssets.cs:29`, layout only); the frame `PanelFrame.Render(encodedTitle, body)` (`PanelFrame.cs:42`) writing `<body>` at `:55` and `<h1>` at `:56`; the tag rule's closed lists (`PageScan.cs:15` to `:23`: no `div`, no `label`, no `h3`, no `b`); `PanelText` holds 31 values, pinned (`ShellPageTests.cs`: `Assert.Equal(31, keys.Length)`); the CSP value (`PanelFrame.cs:39`). The host serves the constant at `/panel/assets/panel.css` (`ServerHost.cs:147`) and its cell compares the served text with the constant (`tests/Datasec.Suite.Server.Tests/PanelCellTests.cs:611`), so a new stylesheet needs no Server change.

## 2. Lanes by directory

Lock words: **HEAVY** = the coordinator's runner v3 through `<lane>/gate/heavy.py`, one of the TWO slots of `<P>/.tools/heavy-slots` (read `2` and a line feed at 16:04, `od -c`), in the lane's own clone `<P>/.tools/b<n>-x<n>/clone`; **PARTITION** = by convention no other lane writes the paths named while the lane is open. Sizes are ESTIMATES in B2154's lock-days.

| # | Lane | Owns (only it writes) | Test project | Ticket | Lock | Size | Start |
|---|---|---|---|---|---|---|---|
| L1 | **SHELL v2 (X192)** | `src/Datasec.Suite.Panel/*.cs` and its `README.md` (the root files only; NOT `Apps/**`, NOT the csproj) | `tests/Datasec.Suite.Panel.Tests/**` | OXPD2-69 | HEAVY + PARTITION of both | 1 (9 paths) | **NOW** |
| L2 | STATES | `src/Datasec.Suite.Panel/States/**` (new folder) | `tests/Datasec.Suite.Panel.Tests/**` (shared with L1, L3: serial) | OXPD2-70 | HEAVY + PARTITION | 1.5 | after L1 lands |
| L3 | COMMON | `src/Datasec.Suite.Panel/Common/**` (new) | Panel.Tests (serial after L2) or a new project from L9 | OXPD2-81 (C part) | HEAVY + PARTITION | 2 | after L2 (or L9) |
| L4 | ONEDRIVE v2 | `src/Datasec.Suite.Panel/Apps/OneDrive/**` | `tests/Datasec.Suite.Panel.OneDrive.Tests/**` | OXPD2-78 | HEAVY | 2.5 | after L1 |
| L5 | SHAREPOINT v2 | `src/Datasec.Suite.Panel/Apps/SharePoint/**` | `tests/Datasec.Suite.Panel.SharePoint.Tests/**` | OXPD2-79 | HEAVY | 1.5 | after L1 |
| L6 | TEAMS v2 | `src/Datasec.Suite.Panel/Apps/Teams/**` | `tests/Datasec.Suite.Panel.Teams.Tests/**` | OXPD2-79 | HEAVY | 1 | after L1 |
| L7 | MAILFLOW v2 | `src/Datasec.Suite.Panel/Apps/Mailflow/**` | `tests/Datasec.Suite.Panel.Mailflow.Tests/**` | OXPD2-80 | HEAVY | 2 | after L1 |
| L8 | HUB pages | `src/Datasec.Suite.Panel/Hub/**` (new) | a new `tests/Datasec.Suite.Panel.Hub.Tests` (L9) | OXPD2-71 | HEAVY | 2 | after L1 and L9; device parts after OXPD2-64, OXPD2-72 |
| L9 | PANEL SCAFFOLD | `Datasec.Suite.slnx`, `src/Datasec.Suite.Panel/Datasec.Suite.Panel.csproj` (InternalsVisibleTo lines), new empty test projects Hub, Common, UniversalPrint with lock files | those three | proposed (none found) | HEAVY + the slnx and props PARTITION | 0.5 | any time (disjoint from L1 by path); needs an UNLOCKED restore to write lock files (a kit shape of its own) |
| L10 | UNIVERSAL PRINT pages | `src/Datasec.Suite.Panel/Apps/UniversalPrint/**` (new) | `tests/Datasec.Suite.Panel.UniversalPrint.Tests` (L9) | OXPD2-81 (U part) | HEAVY | 1.5 | after L1 and L9; useful only when the Pull/Secure library exists (UNMEASURED date) |
| L11 | HOST ROUTES and PROFILE | `src/Datasec.Suite.Server/Panel/**`, `tests/Datasec.Suite.Server.Tests/Panel*` | Server.Tests (the 247 class lives here) | proposed (none found) | HEAVY | 2 per app | after each app lane |

**Disjointness (DERIVED from the path lists above; no program run over a tree for lanes beyond X192):** L1 owns root `*.cs` of the Panel module; L2, L3, L8 own new subfolders; L4 to L7 and L10 own `Apps/<App>/**`; L9 owns the csproj and slnx, which no other lane writes. Test projects: L1, L2, L3 share `Panel.Tests` (so they run in that order); each app has its own. X192's kit carries the program-measured partition for its own set.

**The foreseeable breaches, from both sides:**
1. **L4 (OneDrive) <-> L11 / the landed Server tests:** `tests/Datasec.Suite.Server.Tests/PanelCellTests.cs:275` asserts the landed browse page holds `<p><a href="/panel/onedrive/browse">` (MEASURED by GET). A v2 restyle of `BrowsePage` that drops that link breaks a Server cell outside L4's folder. From L4's side: keep that exact link, or the kit names that one Server line as an allowed edit. From L11's side: L11 must not be open on `PanelCellTests.cs` while L4 is. Default: L4's kit keeps the link markup or carries the one-line edit, with L11 closed.
2. **L4 <-> L1 (root `PanelPaths.cs`):** OneDrive's paths live in the ROOT `PanelPaths.cs` (`OneDriveBrowse`, `OneDriveScan`, `OneDrivePrint`, MEASURED), owned by L1. A new OneDrive route (Select mode, rename) goes into a new `Apps/OneDrive/OneDrivePaths.cs` (the `SharePointPaths.cs` pattern), never into the root file. From L1's side: X192 changes no path in `PanelPaths.cs`.
3. **Every app lane <-> L1 (the `PageScan.cs` copies):** the same file sits in all five panel test projects (sha256 `6e659827...` five times, MEASURED). X192 widens ONLY the `Panel.Tests` copy (adds `div`). From each app lane's side: it copies the new `Panel.Tests` copy into its own project byte for byte (and widens there only what its pages use). No lane edits another's copy.
4. **Every app lane <-> L1 (`PanelText`):** each app test compares its strings with `Enum.GetValues<PanelText>()` (e.g. `SharePointPageTests.cs:240`, MEASURED). A new `PanelText` value can collide with an app string and turn an app cell red. X192 adds NO `PanelText` value (it reuses `Apps` and `SignOut`); later shell lanes that add one run every app test project.
5. **L1 <-> every landed page (shared behaviour):** X192 changes the one served stylesheet; landed pages keep their look through a `.v1` legacy block and `<body class="v1">` from the landed frame. No test of any project asserts `<body>` (MEASURED: 0 matches of `<body` in `tests/`, control `<title>` matches in all five panel projects).
6. **L5, L6, L7 <-> L11:** their pages are pure renderers and stay unserved until L11 adds routes; a renderer signature change is free until then.
7. **Live work (commission):** PR 129 (`src/Datasec.Suite.SharePoint/**`, `tests/Datasec.Suite.SharePoint.Tests/**`, MEASURED file list) and PR 130 (`src/Datasec.Suite.Jobs/**`, `tests/Datasec.Suite.Jobs.Tests/**`) share no path with any lane above. B2472 (device only) and B2473 (records only) write no code path. L5 reads PR 129's library only after it lands.

## 3. Checking a page against its approved screen without Chrome
Static, by program, per page id and profile (Chrome only by Tuesday's word, one command, `timeout 60`, own profile):
1. **Structure:** parse the rendered page and `<V2>/prototype/r<WxH>-<ID>.html` with Python's `html.parser`; compare the `.frame` subtree's skeleton (the four parts `hdr`, `ctx`, `cnt`, `ftr` in order; inside each, the sequence of control classes `hb`, `btn`, `btn-p`, `btn-q`, `btn-d`, row and list classes). Synthetic data, `only-c`/`no-c` and prototype furniture (`lab`, `pt`, `note`, `cap`, `rs-*`, `nat` text) are left out by a closed list.
2. **Tokens:** the stylesheet's design-system part is byte-equal to `ds.css` (sha256 `ace1afaa...`, the document's SOURCES row 13) lines 7 to 9 and 23 to 291; every colour is one of the nine; no `rgba`, `transparent`, gradient, shadow, `url(` or `@import`.
3. **Text:** the control labels of the page include the labels the v2 answer names for that id (e.g. O1 "Scan to this folder", "Select", "Print"; H5 "Release all", "Not now"); every page text is in the module's strings files.
4. **Sizes:** for each control class a page uses, the CSS height read from the stylesheet for its profile is at least the `relative_mm.tsv` touch-target px (44 / 44 / 48), primary actions 48 / 52 / 56, header 44 / 56 / 64; the mm value is `px x mm_per_px` from `profiles.tsv` (0.1980, 0.2032, 0.1588, 0.1700). Never `screens.tsv` (F1).
5. **Not checkable without a device (UNMEASURED, OXPD2-74 and OXPD2-82):** the real viewport and device pixel ratio, the native bar's 40 px, font rendering, the WebKit 534 layout of absolute positioning.

## 4. Jira OXPD2 (searched by GET, `project = OXPD2 AND ( ... )`; control `summary ~ "zzqxnonexist"` 0 issues)
Hold this work: **OXPD2-69** (L1), **OXPD2-70** (L2, and H7's codes), **OXPD2-78** (L4), **OXPD2-79** (L5, L6), **OXPD2-80** (L7), **OXPD2-81** (L3, L10), **OXPD2-71** (L8), **OXPD2-72** (H3 on the M577), **OXPD2-74** (viewport, native bar: the profile per device), **OXPD2-75** (no-store, isolation), **OXPD2-82** (on-device validation), **OXPD2-67** (the screens, Gate B now ruled). All Backlog at 16:0x by GET.
**Proposed for a records kit (none filed by this drafter):** (a) the panel scaffold L9 (new test projects Hub, Common, UniversalPrint; InternalsVisibleTo; slnx); (b) the host routes for the SharePoint, Teams and Mailflow pages and the per-device profile choice (L11); (c) the swapped columns of `screens.tsv` (gate B2469 F1), a records follow-up in the design folder; (d) Gate B's ruling recorded on OXPD2-67 (if B2473 does not).

## 5. The first kit
Drafted: `tuesday/briefs/2026-12-02_B2474_SEAT-X192_oxpd2-panel-shell-v2.md` with its `.measured` sidecar. It builds the shell only: the profile, the four-part frame, the design-system stylesheet with a scoped legacy block, the widened tag rule in `Panel.Tests`, and cells; it restyles no landed page.

## UNMEASURED
Every lane size; whether four app lanes plus the shell partition keep load1 under the runner's gate; the date of L11 and of the Pull/Secure library; every device behaviour; the mapping of landed renderers to v2 ids beyond their names.
