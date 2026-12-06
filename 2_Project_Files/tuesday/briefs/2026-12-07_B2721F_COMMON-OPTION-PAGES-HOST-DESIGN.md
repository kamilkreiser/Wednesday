# B2721F: which host route serves the common pages C1-C6 and C9 (owed 324, "B2c")

**Answer.** No app needs its own copy. Each page gets a path under the app that opened it (`/panel/onedrive/...`, `/panel/sharepoint/...`, `/panel/teams/...`), and one shared handler per page family serves all of them. B2c is six lanes, not one.
- **Can be kitted first:** C5 with C6 (lane P1), then C4 (P2). Neither reads the printer.
- **Needs a new device read in the host, possible now:** C1 (P3) and C3 (P4).
- **Not ready:** C2 (P5) needs a way to hold scans, which the host does not have. C9 (P6) needs a printer fact that the adapter discards today.
- **For Kam:** one question, Q1 (which scan options sit under Basic, Image and Pages). It blocks nothing: the default is what is already built. Q7 may become his later.

**Basis.** Main `89f9a3b54745131e1c96c8a56640d91e522d284e` (GET, 05:42 to 05:46 AEDT), open PRs 0, and the three records pins equal the commission's. The code was read in the sweep's unpacked copy; the 246 files of the Panel, Server, OXPd 1.x adapter and Jobs projects, the HP contracts and two test projects match main's blob ids (0 different, 0 missing). Nothing was built or run, so sizes are estimates. `SV` = `src/Datasec.Suite.Server`, `PN` = `src/Datasec.Suite.Panel`, `OX` = `src/Datasec.Suite.Adapters.Oxpd1`.

## 1. What main does today

1. **No route serves any of the seven pages.** Files in SV naming `CommonApp`: 0; `InformationView`: 0 (control `PullPromptPage`: 1 `.cs` file). This confirms B2714B's Q-B1.
2. **A scan uses the printer's own defaults.** The starter reads the default options and sends them back unchanged (`SV/Panel/Oxpd1PanelScanStarter.cs:47`, `:59`). `PanelScanStart` has no field for a choice (`SV/Panel/PanelScanStarter.cs:18`).
3. **A scan is uploaded inside the printer's own request, then wiped** (`SV/Panel/ScanRoutes.cs:117`, `:138`). A failure answers the printer 502 (`:122`). The person's screen has already gone back to the folder (`SV/Panel/PanelRoutes.cs:425`) and never learns the outcome.
4. **A print sends no copies, sides or colour** (`SV/Panel/PanelPrinter.cs:55`). Only OneDrive has a print route (`SV/ServerHost.cs:207`-`:208`); SharePoint and Teams have none.
5. **The server has no PDF library.** It cannot count, remove or draw the pages of a PDF.

## 2. The shared shape

- **Paths:** a new `PN/Apps/Common/CommonPaths.cs` with literal paths per app, such as `/panel/teams/scan-options`. The app comes from the path, so each app's existing switch-off check still applies. A single `/panel/common/...` path would need the app in the query, and the pages refuse a query on the links they extend (`OptionLayout.Base`).
- **Job draft:** one per panel session, kept on the server: the app, the target, the choices and the printer's report. The links cannot carry the target, for the same reason. It is dropped at Reset, at the scan's start and at the session's end.
- **Checks on every route:** those of today's app routes: HTTPS, live session, app on, and the form key on each POST. Routes that start a scan also need the UI context header; whether the printer sends it on a form POST is UNMEASURED.
- **Owed 324's three duties:**
  - *Links that change a job.* Reset (C1) and Add (C2) become forms that carry the key. Rescan, Remove and Cancel job (C2) each open a confirm page that carries it.
  - *No typed value in a path.* Paths are constants, plus handles the host made.
  - *The device's own report.* If the read fails, the options page is not drawn and the answer is 503 TryLater. There is no built-in fallback list.

## 3. Page by page

| Page | Served by (new file in `SV/Panel/`) | What it needs from the printer | Does that read exist at main? |
|---|---|---|---|
| C1 scan options | `ScanOptionRoutes.cs`; OneDrive, SharePoint, Teams | supported scan values | In the adapter, yes (`OX/Oxpd1Scan.cs:457`); it answered on the M577 (C-301). In the server, no |
| C2 scan preview | `ScanPreviewRoutes.cs`; same three | nothing from the report; it needs the scanned pages held | No: pages are wiped after upload |
| C3 print preview | `PrintOptionRoutes.cs`; OneDrive only (Q5) | supported sides and colour, over IPP | Only the operation code and a lab probe. The M577 answered this read with no password (C-298). In the server, no |
| C4 upload result | `ScanResultRoutes.cs`; same three as C1 | nothing | Not needed. The per-file outcome is not kept today |
| C5 information | `CommonRoutes.cs`; all five apps | nothing | Not needed. The server has no version number of its own |
| C6 app guide | `CommonRoutes.cs`; all five apps | nothing | Not needed |
| C9 PDF protection | `ScanProtectRoutes.cs`; same three as C1 | whether it can encrypt a PDF | No: the adapter drops that flag unread and never sends a PDF password (`OX/Oxpd1Scan.cs:106`, `:135`) |

**C1.**
- The printer's lists map to the page's settings as follows: file type and colour from `fileTypesByColorModes`, resolution from `resolutions`, sides from `plexModes` (not `duplexFormats`, C-301), size from `mediaSizes`, orientation from `mediaOrientations`, blank pages from `blankImageRemovalModes`.
- *Image adjustment* is one row on the page but four lists on the printer (sharpness, darkness, contrast, background cleanup). P3 leaves the row out until a page for the four exists. "Only the options this printer reports are shown" stays true.
- The page prints a value as the printer names it (`Res300x300`, `Simplex`). P3 adds plain words, and an unknown value keeps the printer's name.
- Change has no target page yet. P3 adds one: a form with one button per value, as the Universal Print pick page does for its rows.
- The adapter cannot build changed options (the constructor is internal, `OX/Oxpd1Scan.cs:333`). P3 adds one method that accepts only a value the report lists.

**C2.**
- HP's schema says a JPEG scan sends each side as its own file. Add, Rescan, Remove and the page count can then work on whole files. A PDF arrives as one file, where none of them can. See Q6.
- HP expects the server to combine several scans into one job, and the project's ruling is that a rescan is a new job (architecture F32, C-15).
- The built page draws no image, and the page rules allow no `img` tag. The approved screen shows the page image, so P5 has to add it.
- Held pages live in the encrypted spool (60 minutes at most) and go when the person uploads, cancels or signs out. The panel session ends after 330 idle seconds, so someone who walks away loses the scan. Today it would still upload.

**C3.**
- The page requires a page count (`PN/Apps/Common/Options/OptionViews.cs:324`) that the host cannot know. P4 makes it optional: with no count, no pager is drawn.
- The sender already accepts `copies`, `sides` and `print-color-mode`.
- The Settings link has no target page. P4 adds one for those three. Paper, tray and finishing stay out.

**C4.**
- After a scan starts, the person goes to a result page, not back to the folder. While the scan runs it says so and offers Refresh; that waiting page is new. The result stays until pressed (C-326, Q5).
- The page knows three causes: name exists, no access, not confirmed. Two real outcomes fit none of them: a plain refusal (for example, a file over the size limit), and a file stored whose SharePoint columns or Teams message then failed. P2 adds both.
- It throws when more files failed than fit, and Compact fits one row (`PN/Apps/Common/UploadResultPage.cs:26`). P2 shows the first rows and counts the rest.
- Files after the first failure are not sent today. P2 keeps that and reports them as not sent. Retry stays out (OXPD2-76).

**C5.**
- No project file sets a version, so reading it from the build would show the same default for every release. P1 sets one (Q3).
- One call to the app's own first list can fill both status lines (Q2).

**C6.**
- It is ready to draw, but no page links to it or to C5. P1 adds both links to each app's first page.
- It opens from the link only. In the shipped OneDrive and SharePoint source the first-use guide is switched off (A8 row 67, A11 row 68), although the manuals still show it.

**C9.**
- The printer encrypts while it scans, so the password must be taken before the start. The host would hold it in memory only, send it once and clear it.
- HP allows 1 to 32 characters, and rejects the scan if the printer cannot encrypt that file type and colour mode.
- Whether the M577 can encrypt is UNMEASURED. Whether its keyboard covers the fields is too (DR-13), and so is whether its browser offers to save them (owed 323).

## 4. Lanes

All need a heavy slot and gate G1. Every lane also edits `SV/ServerHost.cs`, `SV/README.md` and `CommonPaths.cs`, so **run them one at a time**, or split those three files by hunk. Each lane adds its own cell file in `tests/Datasec.Suite.Server.Tests/` and extends `tests/Datasec.Suite.Panel.Common.Tests/`.

| Lane | Pages | Owned files besides the shared ones | Size | Can start |
|---|---|---|---|---|
| P1 | C5, C6 | new `SV/Panel/CommonRoutes.cs`; `SV/Datasec.Suite.Server.csproj` (version); `PN/Apps/Common/` C5 and C6 files; the first page of each app (`BrowsePage`, `SitesPage`, `TeamsListPage`, `MailListPage`, `HeldJobsPage`) and those apps' page tests | M | after SIGN2 lands (it owns `SV/README.md`) |
| P2 | C4 | new `ScanResultRoutes.cs`, `PanelScanOutcomes.cs`; `SV/Panel/ScanRoutes.cs`; `PanelRoutes.cs` (`StartScanAsync`, `ScanAsync`); the `ScanAsync` members of `SharePointRoutes.cs` and `TeamsRoutes.cs`; `UploadResultPage.cs`, `CommonViews.cs`, `CommonStrings.cs`, one new waiting page | M | after P1 |
| P3 | C1 | new `ScanOptionRoutes.cs`, `PanelJobDraft.cs`, `PanelDeviceOptions.cs`; `PanelScanStarter.cs`, `Oxpd1PanelScanStarter.cs`; `PanelRoutes.cs` (`StartScanAsync`, `EndSession`); `PanelSessions.cs` (the draft); `OX/Oxpd1Scan.cs` and its tests; `PN/Apps/Common/Options/` C1 files and one new page; an Options link on the three scan pages | L (split off the adapter method if the kit is too big) | after P2, and after queue lane OX1 (it owns `OX/`) |
| P4 | C3 | new `PrintOptionRoutes.cs`, `PanelPrintOptions.cs`; `PanelPrinter.cs`; `PanelRoutes.cs` (`PrintPageAsync`, `PrintAsync`); `PN/Apps/Common/Options/` C3 files and one new page | M | after P3 (it reuses the draft) |
| P5 | C2 | new `ScanPreviewRoutes.cs`, `PanelHeldScans.cs`; `ScanRoutes.cs`; `PanelRoutes.cs` (`EndSession`); C2 files; three confirm pages; the page rules for one image | L, two kits: hold and edit pages, then draw the image | after P2 and P3, and Q6 |
| P6 | C9 | first, the adapter reads the encrypt flag and the lab prints it (S). Then new `ScanProtectRoutes.cs`, the adapter's send, the draft's secret and C9 files (M, security review) | S, then M | the read: after OX1 and OXL. The rest: after P3, and only if the M577 says yes |

**324 closes only when P3, P5 and P6 have all landed:** each carries part of its three duties. P1, P2 and P4 do not close it.
**Contact with this wave:** none with UPX, OXR6 or DOCSD3. SPRD owns only the SharePoint app README, which no lane here edits. A fix round after the printer hour would touch `EntryAsync` and `PanelSignIn.cs`, which no lane here edits.

## 5. Questions (each has a default; none stops P1 or P2)

**Q1. KAM'S. Which scan options go under Basic, Image and Pages?**
- *Default:* as built. Basic: file type, resolution, sides, colour, size. Image: content orientation, image adjustment. Pages: blank page suppression.
- *Alternative:* all of them under Basic, as the approved picture shows.
- *Why his:* decision record DR-09 ("Approve the option-group mapping") names the product owner and is open.
- *Why no C-entry settles it:* C-207 approved the v2 screens with three views, but the C1 picture labels all seven rows Basic at all four sizes and never shows what Image or Pages holds. C-290 quotes the built groups and says whether they are the set he meant is not settled. C-293 then settled the default values, not the groups.
- *When:* before P3 is stamped. Changing it later is one small function (`OptionLayout.Group`) and its tests.

**Q2. Tuesday's (DR-10 names the coordinator). What do C5's two status lines mean?**
- *Default:* opening the page makes one call to the app's own first list, limited to 10 seconds. "Service connectivity" is whether this server got any answer from Microsoft. "Cloud availability" is whether that answer was normal; a 403 counts as available, and a throttled or 5xx answer does not. With no answer, availability reads Not checked. Universal Print, and an app switched off for the session, read Not checked on both lines.
- *Cost:* the OneDrive list reads every page of the root folder.

**Q3. Tuesday's. Which version does C5 show?** *Default:* one `Version` in the Server project, raised at each release; the first value is set in P1's kit.

**Q4. Tuesday's. What does C1 start from?** *Default:* the set Kam approved as provisional (C-293) wherever the printer lists the value, otherwise the printer's own default. Choices last for that one scan. C-233 and C-293 cover this, but P3 is the change that first makes the set take effect at the printer, so its PR should say so.

**Q5. Tuesday's. Does C3 wait for SharePoint and Teams printing?** *Default:* no. P4 serves OneDrive, and the others join when they have a print route.

**Q6. Tuesday's. How can C2 work without a PDF library?**
- *Default:* a previewed scan is taken as JPEG, one file per side. On Upload the host sends the JPEGs, or wraps them in a simple PDF it writes itself. Other file types, and colour modes for which the printer lists no JPEG, upload directly as today. Preview is a second button on the scan page; the direct scan stays.
- *Alternative:* choose a PDF library first. That covers more types, but needs a licence read (none is chosen; WP0.9 covers only the Office converter).
- *UNMEASURED:* JPEG size and quality on the M577, and whether its browser draws a full-size page.

**Q7. Tuesday's now, perhaps Kam's later. Is a narrower preview acceptable?** Under Q6's default there is no preview for PDF/A, TIFF, XPS or password-protected scans. The shipped app opens its PDF password dialog from the preview screen, and Kam chose "Full match of everything" (C-16). *Default:* kit nothing in P5 until Tuesday has picked Q6. If the limits stay, they go to Kam as a deviation-register row before P5 is stamped.

**Not asked here:** who may change each app's *default* options on the panel. Architecture row F43 records that as unsettled. C1 changes one scan only, so no lane here needs it.

## 6. Limits of this note

- The shipped apps' behaviour comes from the project's analysis files (A3, A8, A11, D1, K4), not from their source. K4 says the preview classes were not read line by line.
- Not checked: how long the M577 takes to answer the options read when a person is waiting, which option combinations it rejects, and whether the new links fit the Compact header. P1's default is to hide them there, as Refresh is hidden.
- Reads only. The one GitHub listing is in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s455/d2721f/tree.txt`.
