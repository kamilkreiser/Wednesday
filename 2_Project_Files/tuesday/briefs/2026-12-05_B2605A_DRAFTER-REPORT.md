STARTABLE: yes — C1, C2, C3 and C9 are all still open at main e5faf6b5 (no `Apps/Common/Options`, the Common README's Not built line names them), buildable as renderers inside the owned paths with no shared file; three STOP-class defaults (Q-A1 no page image, Q-A2 C9's narrowed secrets cell, Q-A3 the provisional groups) need Tuesday's answer in S4.

# B2605A drafter report: lane A, seat X253, sweep lane OXC (OXPd common option pages)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2605A_SEAT-X253_oxpd2-common-option-pages.md`: 90451 bytes, 265 lines.
Sidecar: the same path plus `.measured`. `stamp_check.py <kit>` prints `250 claims, 250 measured, 0 not measured`, rc 0.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s392/d2605a/`. Seat tools: `.../d2605a/seat-tools/` (9 files; `heavy.py` sha256 `df9add82...c249c28`, placed by `cp -n` from `s388/d2596/seat-tools/`, equal to X249's S8).

## BLUF
- **Scope: C1 scan options, C2 scan preview, C3 print preview and C9 PDF protection (Jira OXPD2-81).** They are built as renderers in a NEW sub-folder `src/Datasec.Suite.Panel/Apps/Common/Options/`, namespace `...Apps.Common.Options`. A sub-namespace keeps the landed P17 census green unchanged.
- **Files:** 9 added and 1 modified. The modified file is `Apps/Common/README.md`, whose Not built paragraph is replaced by a frozen copy.
- **Seat-written code:** the seat writes the C# to frozen names, markup and texts. Three files are frozen in seat-tools: `exact_x253.json` and the two READMEs.
- **Tests:** 16 cells, 20 cases and 13 mutants. Common.Tests `Total` goes 41 -> 61. Hosted total goes 4909 -> 4929 and rules 1113 -> 1122 (all PREDICTED).
- **The sweep's UNMEASURED (csproj or solution line) is answered NO.** The test project is at `Datasec.Suite.slnx:49` and the panel csproj grants it `InternalsVisibleTo` at `:9`. Both lines are outside the owned paths and neither is touched.
- **Capability gating:** C1 and C3 take a fake capability view, `DeviceScanCapabilities` and `DevicePrintCapabilities`. An unreported setting is not drawn, and an unreported value is refused.
- **Forms:** Upload, Print and Continue are POST forms carrying the host's key.
- **C9:** two masked fields with no `value`, and its view carries no typed value.
- **Gate:** G1 by default (Q-A7), because C9 is a secret-entry page and a test rule is narrowed for it.
- **Window:** READY at Step 0 + 90, push by + 75, HARD STOP + 150. X241 took 27 minutes from Step 0 to READY by its STATUS, and this lane is about twice its size.
- **Seat's reading:** about 193 KB measured: the kit, the whole source files, the frozen files and the partial ranges. Add the eight screen frames (about 24 KB, estimated) and kit X216's sections (UNMEASURED). The total is about 240 KB, well inside one Opus window.

## Items re-measured at main e5faf6b5 (GET `commits/main` 02:49, equal to the relayed sha)
| Item | State | Read |
|---|---|---|
| C1 scan options | OPEN | `Apps/Common/` holds 7 files and has no `Options/`. No file under src or tests names ScanOptionsPage, ScanPreviewPage, PrintPreviewPage or PdfProtectPage (0; control UploadResultPage 3). Common README `:66` lists C1 to C3 and C9 as Not built. |
| C2 scan preview | OPEN, built WITHOUT the page image | `T/PageScan.cs:18` has no `img`, and the module README `:40` says "no font file, no image". The CSP allows `img-src 'self'` (`PanelFrame.cs:39`), but the rule and the host route are not this lane's. |
| C3 print preview | OPEN, same image caveat | Essential settings come first and "Settings" is the only advanced link. Paper, tray and finishing, and the device check, are out of frame. |
| C9 PDF password | OPEN, built with a narrowed cell | `T/PageScan.cs:26`-`:29` refuses `password` on any page. The prototype shows the page holds it exactly 4 times (two labels, two `type="password"`). With those removed, 0 secret words remain (control `Bearer` fires). `label` and `aria-label` are not on the lists, so labels are plain text in the `p`. |
| OXPD2-81 itself | stays open | U2 waits on the facts ticket. The host routes are not built. |

## OWNS intersection
- **Method:** `disjoint.py` expands the commission's table over BASE's tree plus this lane's 10 paths.
- **Result:** A 21, B 87, C 12, D 0 (project-root folders, not in the repository), kit B2600D 3, X238/X239 3, R404 3. It printed `pairs 21 overlapping 0`, and all 10 of this lane's paths sit inside lane A's globs.
- **Control:** a planted overlap printed `pairs 28 overlapping 1`.
- **Sibling kits on disk at 03:11:** I compared B (X254) and D (X256) by their backticked paths. No path is equal to mine. Their globs over my folders sit in their exclusion and partition text only: B lines 28, 54, 78 and 80 are "touch ... never" lines and the X253 partition. Kit C was not on disk.

## D-decisions (all Tuesday's defaults; detail in the kit's THE DECISIONS)
- **D1, the views:** eight public types with internal members only, plus `ScanSetting` and `ScanGroup`.
- **D2, the texts:** 40 texts.
- **D3, the layout:** OneDrive, SharePoint and Teams only; rows per page Compact 1, Standard 5, Large 6, DERIVED from `PanelStyle.cs`; the group mapping; links, pager and POST form.
- **D4 to D7, the four pages:** exact Standard markup in `exact_x253.json`, printed by the prototype.
- **D8:** the frozen READMEs.
- **D9:** the test file.

## Q-questions (each with its default)
- **Q-A1 (STOP-class):** all four pages, with no page image in C2 or C3.
- **Q-A2 (STOP-class):** build C9. Its cell allows exactly 4 `password` occurrences, and `PageScan.cs` is unchanged.
- **Q-A3 (STOP-class):** provisional groups. Basic holds file type, resolution, sides, colour and size. Image holds orientation and adjustment. Pages holds blank page suppression.
- **Q-A4:** short page-action words: Add, Rescan, Remove.
- **Q-A5:** the sub-namespace `Options`.
- **Q-A6:** OneDrive, SharePoint and Teams only.
- **Q-A7:** G1.
- **Q-A8:** no stylesheet line. The project's guide (`Embedded_Design_System_v1.0.md:148`) keeps the resident sans-serif, with "HP Forma only once its licence and panel support are confirmed", and regular and bold only. That meets Kam's 2026-12-04 fonts word, and the conflict is for Tuesday, possibly a card. It is not this lane's.
- **Q-A9:** READY at Step 0 + 90, push by + 75, HARD STOP + 150.
- **Q-A10:** Opus, round 1 of 2.
- **Q-A11:** build now. No token is involved, and the PDF password never reaches a view.

## NEEDS KAM
- **Not for this lane.** The HP fonts word (live board 2026-12-04 12:41:46) conflicts with the project's own guide `:148` (answer 15, C-143). Tuesday may card it for the panel-shell (OXK) or records lane.

## Chain inputs
| Step | Input | Produced by |
|---|---|---|
| 1 | `<src>` (9 files), the origin, S2 | the drafter, GitHub, the stamp |
| 2 | the files at BASE, `exact_x253.json`, the READMEs | Step 1 |
| 3 | THE DECISIONS, `<lane>/gate/*` | Steps 1 and 2 |
| 4 | the written tree; `mutants_x253.json` (written in Step 4 before `--list`) | Step 3 |
| 5 | the compiled tree | Step 4 |
| 6 | the green tree | Step 5 |
| 7 | the staged tree, `words.py`, the message file | Steps 6 and 1, before 7 |
| 8 | the commit and S2 | Step 7, the stamp |

No step needs a later step's file.

## UNMEASURED and NEVER RUN
- **Never compiled:** none of this lane's C# exists yet, and none of the 13 mutant texts. Step 4 compiles; a mutant compile error is a STOP.
- **Prototype only:** the prototype is the drafter's Python re-statement, not the project's scanners. It reports 15 pages clean except C9's one named finding, with the img, zzq and origin controls firing.
- **Fit:** the fit on a device and glyph widths are UNMEASURED. The Compact widths of C2's footer and C9's second line are DERIVED estimates of about 400 and 450 of 472 px.
- **Never run by the drafter:** all six seat tools. The STOP-severity checks of Step 7 ran only in part on drafter outputs:
  - The B-number, project-scanner and `oxpd2` counts are 0 over the three frozen files (control `xb2605` fires).
  - gitleaks over a C# probe of C9's markup printed `no leaks found` (control fires).
  - The raw-string, property and README-hash checks are NEVER RUN on a real staged tree.
- **Sidecar caveat:** 46 lines record frozen D-rule text, seat commands (their form RELAYED from X249) or the cut-span artifacts of stamp_check's regexes. They are named as such; none asserts a BASE value that was not counted.
- **Not read:** whether the printer can encrypt a PDF, and what it reports (device). Kit C's owned list (not on disk).

## Outside the fences
- **Reads:** DRAFTER_RULES whole; commissions B2605, B2581 and B2561; the sweep's head, §1, §2, §5 to §7. Kits X249 and X241 for form; the B2601 to B2603 verdict headlines; ledger rows of 12-04 and 12-05 (headlines; two rows whole).
- **More reads:** OXPd `CLAUDE.md` (grep), the design-system doc (grep), the approved screens C1-C3 and C9 (frame subtrees, READ ONLY), X241's STATUS and ANSWER-1, and the tarball of BASE into scratch.
- **Writes:** only the kit, its `.measured`, this report, and scratch under `s392/d2605a/`. A superseded sidecar draft was moved to `d2605a/_q/`, not deleted.
- **Not done:** no write to any project, repository, tracker, board or mail; no Jira call; no build, test, lock, az, ssh or docker; no host HTTP; no `decision_queue`.
- **DEVIATION: a breach of the commission's "Never write to `/tmp`".** Early in drafting I wrote two read-only extracts into the session scratchpad, which lives under `/private/tmp/claude-501/s/908026044550/scratchpad/`:
  - `x241b.txt`: lines 58 to 135 of kit X241;
  - `claims.txt`: a stamp_check listing.
  Neither holds a secret or project state. They are left in place (never delete) for Tuesday to judge. Every later scratch write went under `s392/d2605a/`.

LAST READ: Sat  5 Dec 2026 03:11:06 AEDT
