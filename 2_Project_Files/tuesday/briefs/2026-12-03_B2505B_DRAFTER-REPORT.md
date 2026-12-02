STARTABLE: YES (once Stamp S2 names a `main` that holds pull request 141 and passes the kit's BASE checks (a) to (c))

# B2505B DRAFTER REPORT: lane L5, seat X205, SharePoint round 2 (shell places)

Drafter: read-only, Opus, for Tuesday s366. First `date` `Thu  3 Dec 2026 03:20:42 AEDT`; last before this report `03:34:14 AEDT`.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2505B_SEAT-X205_oxpd2-sharepoint-round2.md` (284 lines, 75884 bytes; 9 stamp slots unfilled, last line `READ-WHOLE-BY-TUESDAY: ____`).
Sidecar: `...oxpd2-sharepoint-round2.md.measured`; `stamp_check.py <kit>` -> `118 claims, 118 measured, 0 not measured`, rc 0.
Scratch and tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s366/d2505B/` (`seat-tools/` is the kit's `<src>`; heavy.py NOT placed: Stamp S8).

## BLUF
- **What SharePoint can honestly pass this round:** only the back link of S3 and S4, into the context's back place. These two controls already have actions (the landed footer back links). S3 also takes its approved title `Libraries`. Its approved back label is the site's name (`Sites` at Compact).
- **Not written (N-1 to N-3):** the header's Search, Refresh and More on every page; S1's `Search sites`; S4's `Select`, `Columns` and `Group`.
  - No route or view field acts on any of them.
  - Header Search would duplicate S1's own Search sites.
  - Refresh has no current-page cursor in any view.
  - Each one has a Q with the inert-control alternative.
- **S1 (sites) and S6 (scan) pass no place.** Their files keep every byte.
- **PLACES CHECK (my Python over the approved prototypes):** `0 EQUAL, 15 ALLOWED, 0 DIFF, 1 not drawn; controls FIRED`. Every difference falls on a named row: N-1 to N-3, or A-1 to A-3.
  - A-1: S4's back label is the landed label, because the folder view carries no site name.
  - A-2: S4 at Compact keeps its way up.
  - A-3: S6 keeps its landed title.
- **Gate B2503 M-1 is carried in full:**
  - (1) SR05 plants `/panel/../x` and X202's seven G01 shapes in a SharePoint page's crumb href. This project's copy must refuse each.
  - (2) Step 1 (c) and Step 7 (2) check line 37 byte-equal to `StateAction.cs:23` and to the Panel copy.
  - (3) Line 37 is not the seat's to edit. `mSpOriginOld` restores the old line, proves SR05 red, and is undone.
- **I-4:** no change. SharePoint pages need neither `h3` nor `b` (Q-S5).
- **Size:**
  - 9 paths: 1 added, 8 modified, all under `S/` and `T/`; `T/PageScan.cs` is not among them.
  - 18 new cases: SR01 to SR05.
  - 12 landed assertions change and 1 line is added, in 7 cells (L1 to L8).
  - 10 mutants in 2 suites.
  - SharePoint `Total: 51 -> 69` (PREDICTED).

## Facts re-measured (instrument; control)
- Refs: `main` = `8221dd3265ab1e1dc7e5c85d62b3b07a00b9687c` (gh GET, 03:20:42). The open pull requests are 141 only, head `78e7eeec1e89d634625f72f617742ab30890786a`.
- `compare 8221dd32...78e7eeec`: ahead 1, behind 0, 6 files. `matching-refs/heads/b2505`: 0 (control: `heads/b250` 1).
- Tarballs of both trees are in scratch: 1020 and 1019 files.
  - Key paths: 0 (`tar -tzf | grep -c` for certificates, keys, `.key`, `.pem`). Control: `PageScan.cs` 5.
- **Blobs** (`git hash-object`): every lane file is equal between `8221dd32` and `78e7eeec`. The one exception is `T/PageScan.cs`: `902520be...` -> `005bb73120289198d2ce34f1dae154bcb3372686`.
- **Line 37 of `T/PageScan.cs` vs `StateAction.cs:23`:**
  - At `78e7eeec`: `cmp` rc 0, 140 bytes.
  - At `8221dd32` (control): differ at char 18.
- **Approved header and context of S1 to S6** at every resolution: by `grep -E 'class="(hdr|ctx)"'`, and by the per-resolution sha of those two lines.
  - S1, S2 and S6 are identical across resolutions.
  - S3, S4 and S5 differ at 480x272: S3's back reads `Sites`, S4 has no back, S5's title is shorter.
- **Census** (`census_b2505b.py`, rc 0): 40 lines over the 4 `.cs` files of `T/`. Control: `--plant` adds a C1 row (FIRED).
  - Outside the project: 0 files name a SharePoint renderer (`grep -rln`). Control: `Apps.OneDrive` outside its folder, 8 files.
  - So: no FINDING outside the lane.
- **Cells of `T/` at `78e7eeec`:** Fact 21, Theory 5, InlineData 30 = 51 cases. Column-1 count: 0. This matches gate B2503's `s5-sharepoint Total: 51`.
- **Design-system rules** (Python over the DesignSystem text): `btn` 7, `btn-q` 2, `crumb` 2, `ctx-l` 3, `ctx-r` 3. Control: `zzq` 0.
- **No text collision:** "Libraries" is in none of the 31 PanelStrings texts and none of the 15 SharePoint texts.
- **SR05's 8 rows in Python:** old pattern True and new pattern False, for all 8. Three legal SharePoint hrefs: True/True.
- Repository flags: `.private` true, `.permissions.push` true. `gh auth status` logged in: 1.
- Machine state: heavy-slots `2\n` (`od -c`); load `2.06 2.20 2.47`; dotnet `10.0.404`; `TreatWarningsAsErrors` at `Directory.Build.props:6`.
- `ci.yml` line pointers `:41 :43 :46 :49 :79 :85 :106 :108 :111 :114 :118 :253 :260`, by `grep -n`.

## D-decisions (all Tuesday's defaults)
- **D0:** `SharePointLayout.Crumb(href, encodedLabel)` writes `<a class="btn btn-q" ...>` (MAP-1).
- **D1 (S3):**
  - The back goes in ContextBack: the site's name, or `Sites` at Compact.
  - The title is `Libraries`.
  - The footer's left place holds More only.
- **D2 (S4):** the back goes in ContextBack with the landed target and label, at every profile. The footer's left place holds More only.
- **D3:** one new text, `LibrariesTitle` = "Libraries" (16 values; SP11 goes 15 -> 16).
- **D4:** S1 and S6 are unchanged.
- **D5:** gate M-1, parts (1) to (3).
- **D6:** README changes: Pages, one line under Limits, and the Not built list.
- **Mutant suites:** two suites over the same test project. This is needed because `mutants_c3.py` requires a row's path to start with its suite's prefix (header line 16), and `mSpOriginOld` edits `T/`.
  - `--list` should print `LIST: 10 mutants, 2 suites, 17 cells`. This is DERIVED from line 97, which sums the suites' cell lists; I did not run it.

## Q-questions for Tuesday (each with its default)
- **Q-S1, header Search/Refresh/More:** not written. Alternatives: Search as a link to the site search; or all three inert.
- **Q-S2, S1 Search sites:** not written, because the search form is already at the top of the content. Alternative: a link to the same page.
- **Q-S3, S4 Select/Columns/Group:** not written. Alternative: inert buttons.
- **Q-S4, titles:**
  - S3 retitled `Libraries`; S6 keeps `Scan to SharePoint`; the unused `AllSites` and `FindSite` stay.
  - Alternative: S3 keeps the site's name as its title, with back `All sites`.
- **Q-S5, PageScan lines 8-9 (I-4):** unchanged. Alternative: correct the summary; that puts `T/PageScan.cs` into the owned paths.
- **Q-S6, S4 at Compact:** the back stays in the context. Alternative: per the approved Compact screen, no context back and the back in the footer.
- **Q5:** Opus; one G2 gate.
- **Q6:** names `X205`, `b2505b-x205`, branch `b2505b/x205-sharepoint-round2`, pane `Datasec/OXPd2-X205`; READY at Step 0 + 210; push by Step 0 + 180.
- **For Tuesday, not in the kit's Q list:**
  - X200's ROUNDS AFTER expected "SharePoint S1 `Search sites`" and "header `Search` and `Refresh` where a route exists". This kit's default builds neither, for the reasons above.
  - If Tuesday wants either, answer Q-S1(b) or Q-S2 at the stamp. The mutants and cells then need one more row each; ask me or the seat via ANSWER.

## Chain inputs (DRAFTER_RULES MEASURED LITERALS 4)
| Step | Inputs | Produced by / present at |
|---|---|---|
| 0 | kit, Stamp S1 to S8 | Tuesday's stamp |
| 1 | `<src>` + heavy.py; origin; S2 numbers | drafter scratch; Tuesday S8; GitHub |
| 2 | files at BASE; prototypes | Step 1 clone; design folder |
| 3 | places_b2505b.py, places_b2505b.out; prototypes | Step 1 `<lane>/gate`; design folder |
| 4 | built BASE; D-lines; FROZEN texts, sr05_rows; old line 37 at `8221dd32` | Steps 1 and 3; kit; `<lane>/gate`; clone history |
| 5 | compiled tree; mutants_x205.json; empty `<lane>/keep` | Step 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree; two programs; words.py; message | Steps 6 and 1; a file written before Step 7 |
| 8 | commit; origin/main; hosted3.py | Steps 7 and 1 |

## UNMEASURED / NEVER RUN
- **Not run by me:**
  - .NET of any kind: no compile, no test, no mutant. Every Total is PREDICTED.
  - `mutants_c3.py`, `heavy.py`, `hosted3.py`, `clone.py`, `words.py`.
  - The Step 7 checks on a staged tree: they are marked NEVER RUN in the kit.
- **What is only DERIVED, not run:**
  - The mutants' expected reds come from reading the cells.
  - The red proof of the landed cells (7 cells: SP03, SP04, SP11, SN02, SV03, SV05, SV08) is PREDICTED.
  - SV05 needing `&gt;` admitted is DERIVED: the shell writes the crumb text, which is no SharePoint or Panel text.
- **Unknown until the stamp:**
  - The BASE sha and its hosted numbers. The prediction 4315 + 18 = 4333 rests on gate B2503's head total being RELAYED.
  - If a sibling lane lands first, the total moves.
- **Unmeasured on the device:** how the panel browser draws `a.btn.btn-q` and the crumb (OXPD2-74, OXPD2-82).

## Outside-the-fences disclosure
- **Writes:** only the kit, its `.measured` sidecar (written by `stamp_check.py --init`, then filled by my python), this report, and `fleet/state/s366/d2505B/**` (tarballs, programs, outputs, seat-tools).
- **Reads (read-only):**
  - `DRAFTER_RULES.md`, and the briefs and gate verdicts the commission named.
  - X200's STATUS and X194's kit in `<project>/1_Project_Definition/Briefs/`.
  - The design folder.
  - `models_latest.json`, `model-routing.md`, `<project>/CLAUDE.md`.
- **Network:** `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`, plus `gh auth status`.
- **Not touched:** no Jira; no decision_queue; no `Source_Documents/`; no key folder; no `.env`.
- **Local tools:** `git hash-object` ran on extracted files only, with no repository. No `cd`.
- **Card ids:** none named in the kit. The Graph scopes card is cited as "the product owner's Graph scopes card".
