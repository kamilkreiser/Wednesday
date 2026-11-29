STARTABLE: YES (on Stamp S4 answering Q1 and Q2 "a" in words; any other answer to either is a re-draft)

# B2261 drafter report: kit X127, OXPd lane N3 (the panel pages)

Read-only drafter (Opus) for Tuesday s342, commission `tuesday/briefs/2026-11-29_B2259-B2261_OXPD-N1-N2-N3-KITS_COMMISSION.md`, section B2261 only. `DRAFTER_RULES.md` read whole (lines 1 to 102). Clocks by `date`: first `Sun 29 Nov 2026 20:48:17 AEDT`; GitHub reads 20:49:15 to 21:03:55; kit written about 21:10 (the sidecar's first line carries the write clock); this report written after `date` printed `Sun 29 Nov 2026 21:15:16 AEDT`. Scratch: `fleet/state/s342/d2261/`.

## Outputs
- Kit: `tuesday/briefs/2026-11-29_B2261_SEAT-X127_oxpd2-n3-panel-pages.md`, 105673 bytes, 330 lines (before this report's write; sha256 `09c8d299afdbf481541a428fb8bd325c37e8d5638771b79696c7202d453ca163`), 9 unfilled Stamp lines (S1 to S8 and `READ-WHOLE-BY-TUESDAY`).
- Sidecar: `...panel-pages.md.measured`, 196 claims. `stamp_check.py <kit>` exits 0 (`196 claims, 196 measured, 0 not measured`). 92 of the lines say "0 in each": these are names the seat writes, placeholders and PREDICTED or NEVER RUN outputs. 15 lines were patched by hand with the run that measured them: the hosted control, the mutants `--list` runs, the prior-work greps at BASE, the model's encoder and launcher fragments, the 02 hash, gitleaks, and the dotnet line marked RELAYED.
- Seat tools: `fleet/state/s342/d2261/seat-tools/`, nine files.
  - Byte-equal to kit B2239's tools (`cmp`, five of five): `clone.py`, `hosted3.py`, `run_step.py`, `words.py`, `mutants_c3.py`.
  - `heavy.py` is runner v3, `df9add82...`, equal to `fleet/state/s339/d2232/runner-v3/heavy.py` (`shasum`).
  - New for this lane: `checks_n3.py` (twelve checks, each with a control), `mutants_n3.suites.json` (two suites, 38 cells, no rows) and `commit-message.txt` (361 bytes).

## BLUF
1. **The kit builds the panel pages as pure C# renderers**, with no reference, no package and no project or lock file change. The pages: the launcher, sign-out (a question and a done page), an error page, and under `Apps/OneDrive/` browse with an opaque cursor, scan to a chosen folder and print a chosen PDF.
   - **Plan cell (a), ES5:** one frozen 14-line ES5 script; `PageScan.Es5` refuses `let`, `const`, `=>`, `class`, backticks and six more forms.
   - **Plan cell (b), weight:** `PageBudget` 65536 bytes per page at its worst case, printed as `WEIGHT` lines.
   - **Plan cell (c), encoding:** `PanelHtml.Text` gives printable ASCII only. The hostile names of O03 render inert, and the raw-name controls R04 and O04 fire.
   - **Plan cell (d), no pop-up, handler or foreign origin:** tag and attribute allow-lists, so an `on...` handler is refused; one origin pattern for every `href`, `src` and `action`; exactly one frozen script tag; one frozen CSP value on every `RenderedPage`.
   - **Plan cell (e), no secret:** a secrets scanner, plus a census of property names over the module's public types.
2. **No style guide exists in `1_Project_Definition/`** (instrument below), so the stylesheet is five layout lines and sets no colour.
3. **No Workpath string is copied.** No Workpath or HP text was read, because the fences forbid it. The 31 strings are my own plain English, in the lane's table (`PanelStrings`), and check 8 makes that table the only place they appear.
4. **The kit's form differs from B2239's (Q2, STOP-CLASS).** It has no compiled prototype and no frozen OLD/NEW mutant texts.
   - The seat writes the code to a frozen surface: types, signatures, constants, strings, assets, markup fragments and cells with exact row counts.
   - The seat writes the 18 mutant rows to frozen properties and frozen red cells before the green run. The gate reads each row against its property.
   - Why: a 20-file prototype would have doubled the drafting with no compiler to check it. Every frozen text was instead checked by a program I could run: the checker over a stub tree, and a Python model of the markup and the rules.
5. **PREDICTED numbers (NEVER RUN):**
   - `Panel.Tests` `Total: 63` and `Panel.OneDrive.Tests` `Total: 31`, which is 92 new cases (check 7 computed them from the frozen table).
   - Whole solution `total: 3278` (3186 + 92) and `RULES: clean (869 files)` (849 + 20).
   - About 58 heavy jobs.

## Facts re-measured (instrument; control)
- **Main** is `e0419ca0a8fbab3152d61b56710c32c948ab2896` (tree `11d2d5cb...`, parent `b893a4cc...`).
  - Open pull requests: 0.
  - `matching-refs/heads/b2261`: 0 rows (control: `heads/main` 1, `heads/b2239` 1).
  - `contents` lengths at BASE: Panel 3, Panel.Tests 3, Panel.OneDrive.Tests 3 (control: OneDrive 10).
  - `.private` and `.permissions.push` both true. All by `gh api -X GET`.
- **BASE's push run:** `hosted3.py` printed `HOSTED e0419ca0...: PASS` with total 3186 on both legs, GUARD 30/31 and RULES 849. Its control `--total 3187` printed `FAIL 4`, rc 1.
- **Tarball and simulation:** the tarball holds 849 files. Committed in `sim`, its `HEAD^{tree}` equals the origin's `11d2d5cb`.
- **Nine landed files of the three folders** hashed (kit FACTS 3).
- **The server does not reference Panel:** `panel` counts 0 in `Server.csproj` (control `graph` 1). Only the five panel test projects reference Panel (`grep -rn` over every `.csproj`).
- **Style guide:** `find` by name `*style*` and `*brand*` outside `Source_Documents/` printed nothing over 523 files. A case-blind text search for style-guide and palette words outside `Source_Documents/` and `Briefs/` printed nothing. Control: `architecture` in `Design/` printed 3 files.
- **Checker runs** (`checks_n3.py`): BASE index 4 of 12, every control FIRED; stub tree 12 of 12; planted variant 8 of 12 (checks 5, 6, 8 and 11 FAIL as they should).
- **Word scan** (`words.py`): `--control` printed `13 of 13`; clean over the stub added lines and over the commit message.
- **Mutants tool:** `mutants_c3.py --list` over the suites file printed `LIST: 0 mutants, 2 suites, 38 cells` rc 0. A row under the Graph folder printed `LIST REFUSED` rc 1.
- **Python model of the markup and rules** (`gen/proto_rules.py`): 41 of 41, with every planted control firing.
  - The six shell, scan and print pages each had 0 findings, at 321 to 725 bytes.
  - The worst browse page was 22098 bytes.
  - **The model caught one real defect in my first rule wording.** A whole-text ` on...=` handler scan fires on the encoded text of a hostile name (3 FAIL). D9 now refuses handlers through the attribute allow-list only, and the kit says why.
- **UTF-16 check of D6's surrogate step-back** (`gen/utf16_shorten.out`): 81 units, unit 76 is high, so the result is 76 `a` + `...`. The Python model itself works on code points and could not show this, so it was checked separately.
- **State at 20:54:27:**
  - Load 16.51 24.08 20.08; 820 GiB free.
  - `heavy-slots` is `2\n`; no slot folder exists.
  - OXPd panes: `Datasec/OXPd2-R353` (%728) and `Datasec/OXPd2-X124` (%713).
  - The lane folder is absent.
  - X127 appears in 1 file of the briefs folder (the commission) and in 0 files of the project's Briefs (underscore-aware scan; its control fired).
- **Port block:** none. The lane opens no socket.

## Decisions in the kit (Tuesday's defaults as coordinator)
- **D1:** pure C# renderers, not C9's Razor Pages.
- **D2:** one ES5 template for both platforms; no `p2` template.
- **D3:** the page set.
- **D4:** the encoding rule (printable ASCII; lone surrogates and controls become `&#65533;`).
- **D5:** handles `[A-Za-z0-9_-]{1,128}`, made by the host; a Graph id is never rendered.
- **D6:** names shortened to 77 + `...` above 80 UTF-16 units.
- **D7:** the CSP value, carried for the host's header.
- **D8:** no colour.
- **D9:** the scanner rules.
- **D10:** the strings.
- **D11:** bounds of 25 entries and 65536 bytes.
- **D12:** three POST forms with a host form key.
- **D13:** PDF only.

## Questions for Tuesday (each with its default; STOP-CLASS marked)
- **Q1 (STOP-CLASS): the page set and the form of the pages.** Default **a**: the six page kinds, pure renderers, one ES5 template, one seat. Alternatives: **b**, the shell alone; **c**, Razor Pages as C9 says, which means a framework reference, changed lock files and a re-draft.
- **Q2 (STOP-CLASS): the kit's form.** Default **a**: no prototype; the seat writes the code and its 18 mutant rows to the frozen properties. Alternative **b**: hold the lane for a prototype re-draft.
- **Q3:** the 31 strings as written.
- **Q4:** the CSP by header only (no meta tag).
- **Q5:** bounds of 25 entries, 80-unit names and 65536 bytes.
- **Q6:** opaque handles made by the host.
- **Q7:** one G1 gate, round 1 of 2; no local CodeQL; Opus; READY by Step 0 + 300 and the push by + 270; pane `Datasec/OXPd2-X127`.
- **Q8:** the names `b2261-x127` and `b2261/x127-panel-pages`.
- **Q9:** runner v3 with `heavy-slots` = 2.
- **Q10:** BASE = Stamp S2 exactly. The rebase rule covers PRs 82 and 83 landing first; neither touches the three folders.
- **Q11:** the one 14-line script that disables a form's buttons on submit.
- **Q12:** no colour until a style decision. A palette is a brand choice and may be the product owner's.

## Chain inputs (every step's inputs exist at BASE or come from an earlier step)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit; Stamp S2, S3, S4, S8 | Tuesday's stamp |
| 1 | `<src>` (nine files, exist); `<repo>`'s local values; origin BASE; BASE's push run; the nine files | scratch; `<repo>`; GitHub |
| 2 | the files at BASE; C1, 02 | `<clone>` (Step 1); the design and analysis folders |
| 3 | the kit's frozen texts and cells; `mutants_n3.suites.json`; the clone restored and built | the kit; Step 1 |
| 4 | the pinned tree and the rows file | Step 3 |
| 5 | the green tree, mutants undone | Step 4 |
| 6 | the staged tree; `checks_n3.py`, `words.py`, `commit-message.txt` | Step 5; Step 1 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Step 7 (a); the fetch; Step 1 |

## UNMEASURED (named in the kit)
- **Device behaviour:**
  - How the M577's WebKit renders the pages and runs the script.
  - Whether it honours a CSP.
  - A second press of a form button.
  - Layout on 640 x 240.
- **xunit runner behaviour:**
  - Whether `-showLiveOutput` prints a passing cell's `WEIGHT` lines. If it does not, the kit says NOT RUN, which is not a STOP.
  - Whether `TestContext.Current.TestOutputHelper` builds. The kit names the constructor-injected fallback.
- **The metadata point behind H02's form:** custom-attribute strings are stored as UTF-8, so a lone surrogate cannot sit in `[InlineData]`. This is DERIVED from ECMA-335 and not measured. It is why H02's rows pass hex units and the cell builds the string.
- **Whether gitleaks reads the cells' short planted fragments as secrets** (`eyJhbGciOi`, `Bearer abc`). If it does, the kit makes it a STOP.
- **Every compile, test total and mutant expectation** is PREDICTED or NEVER RUN.

## Outside-the-fences disclosure
- **Writes:** only the kit, its sidecar, this report, and files under `fleet/state/s342/d2261/` (tarball, extract, `sim` git repository, `gen/`, `seat-tools/`).
  - `sim` is a scratch repository built from the tarball. Its `git init`, `add` and `commit` ran there only, with an `example.test` identity passed by `-c` inside that scratch repository. No project repository was written.
  - No file was deleted. A stub file in `sim` was overwritten back from its own kept copy after the planted run.
- **GitHub:** `gh api -X GET` only, under the project `GH_CONFIG_DIR`. `hosted3.py` (GET only) read BASE's run logs.
- **Not done:** no dotnet, test, bicep or az; no lock; nothing written in the project folder; no Jira, cards or mail; nothing sent to any device, tenant or Microsoft host.
- **Not opened:** `Source_Documents/`, `4_Credentials/` contents (only `GH_CONFIG_DIR` was pointed at), the NAS library, any WEDNESDAY or FRIDAY tree, `fleet/briefs_staged/`, the scoreboard and the ledger.
- **Read-only reads of the project:** `CLAUDE.md` whole; CLARIFICATIONS C-111 to C-116 whole, plus C-106 in part; `BACKLOG.md` and `history.md` by `grep` only; `02_architecture.md` five lines; C1 two ranges; `.tools/heavy-slots` (`od -c`). `.tools/` was also listed for the lane folder and the slot folders (absent).
- **The OneDrive library** (`DriveEntry.cs`) was read as a form only.
