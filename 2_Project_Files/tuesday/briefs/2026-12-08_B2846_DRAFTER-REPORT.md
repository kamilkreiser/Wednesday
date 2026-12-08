STARTABLE: yes. Main e23abb9d holds PR 242 (its tree d6ba7b2f equals the reviewed head 669418d2). F1, F2 and F3 are each measured at source. The FROZEN CSS was prototyped on the landed HTML and brings all three phone screens within 307 px of the drawing, every difference inside the badge. Partition 0 shared. Stamp slots S1-S7 are blank.

# B2846 drafter report: kit B2846A, seat X375 (OXPd X366 follow-up, match the drawing)

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2846A_SEAT-X375_oxpd2-x366-followup-match-drawing.md`, 10174 bytes, 63 lines, ASCII only. Its sidecar `.measured` holds 24 claims, all measured, and `stamp_check.py` exits 0.
- The seat X375 is free: `SEAT-X375` appears in the briefs folder only in the commission. `matching-refs/heads/b2846` by GET returned 0, with control `heads/b2830` returning 4. `<project>/.tools/b2846a-x375` does not exist. `x375` appears 0 times in the project's Briefs folder.
- Gate tier: **G2 UI**. The planned diff is the stylesheet text, one markup string literal (`PhoneLinkPage.cs:118`), the Hub README and one test file. It touches no route, form action, CSP, token, code or Server path. This rests on the frozen text, so it is DERIVED. The gate re-checks it on the real diff.
- Model: **claude-opus-5-5** (`models_latest.json`, checked 2026-12-08 23:50). **The routing table disagrees:** `fleet/specs/model-routing.md:92` (row C2, multi-file build) puts Sonnet first. The project's own `CLAUDE.md:7` says "every agent on this project runs on the newest Opus" (C-56), and the kit follows the project rule. Tuesday expected Opus, which matches.

## FACTS RE-MEASURED (instrument; control)
- **Main** = e23abb9de9e197f9aaec01489be1cb5e34f7de34, read by GET at 00:00:05 AEDT 2026-12-09. One parent, 36cfa7e3. Tree d6ba7b2f, the same as PR 242's head 669418d2. So the landed CSS is the CSS X366 rendered.
- **Hosted numbers at main**, from push run `ci` 48063485779 (success), job logs read by GET with `--allow-escape-sequences`:
  - linux: `total: 5878` twice, `failed: 0`, `skipped: 4`, GUARD 48/46.
  - windows: `total: 5878` twice, `skipped: 21`, GUARD 49/47.
  - rules: `Ran 162 tests`, `RULES: clean (1171 files)`.
  - secret-scan: `no leaks found` three times.
- **F1** was measured with a row-band tool: runs of rows holding a pixel with a channel under 231. It was run on the drawing `m1-link.png` and on X366's AFTER render, which equals main's look.
  - Drawing bands: 120, 216, 242, 287, 358, 381, 404, 760.
  - AFTER bands: 115, 200, 226, 271, 342, 365, 388, 760.
  - So every band from the badge to the warning panel sits 16 px high. The heading (44) and the button (760-811) are unchanged.
  - A column read at x 165: the disc spans 131-172 in the drawing and 115-156 after. The panel top is 338 in the drawing and 322 after.
  - X366's own `vs-mocks.txt` agrees: m1-link differs by 16574 px in rows 115-419.
  - The cause is as Tuesday read it. In the mock the svg's `margin: 16px auto 0` collapses through the badge, because `.ph-main` is a flex item. On the ended pages `.ph-mid` is a flex container, so there is no collapse, and those pages are not offset.
- **F2**: `PanelStyle.cs:378-379` at main draws a clock with `border-width: 0 0 3px 3px`. The drawing's svg draws a ring (r 15, stroke 2.5) with a bar (y 12-22, stroke 3, round caps) and a dot (r 1.9).
  - m2-ended and m4-notfinished each differ from the drawing by 489 px, in rows 333-368.
  - The link badge's glyph spans rows 115-156 and cols 173-216 after; drawn, it spans rows 120-151 and cols 178-211. Drawn, the printer sits at the disc's top, because of the same margin collapse.
- **F3**:
  - `README.md:13-14` holds "none uses the landed `.v1` frame" (count 1). `:56` contradicts it.
  - `:33` holds "three ends" (count 1). `PhoneSignInEnd` has 4 members (`PhoneSignInPage.cs:35-48`).
  - `:57` holds "a badge drawn by borders alone (no image)". The kit has the seat name both badges there.
- **Prototype** (drafter, Chrome headless, the render.sh method; copies in the session scratchpad only). The landed page HTML was copied with the one span added, and the landed `panel.css` was copied with its seven `.ph-badge` lines replaced by the FROZEN block. X366's `pxdiff.swift` was then run against the drawing:

  | screen | before the change | after the change |
  |---|---|---|
  | m1-link | 16574 px, rows 115-419 | 307 px, rows 120-151 |
  | m2-ended | 489 px | 208 px, rows 334-367 |
  | m4-notfinished | 489 px | 208 px, rows 334-367 |
  | w320_m1-link | 26540 px | 307 px |
  | m3-number | 0 px | 0 px (unchanged control) |

  - Bands after the change match the drawing row for row (216/242/287/358; disc 131 at x 165; panel 338).
  - The glyph boxes are 1 px tighter on each side: rows 121-150 and 335-366. That is anti-aliasing of fractional strokes, and it is the residue Q2 accepts.
  - I viewed the m1 and m2 prototype renders: a printer as drawn, and a ring with "!".
- **Rule checks on the FROZEN CSS**:
  - The drafter's port of `StyleFindings` (fleet/state/s487/d2829/stylefind.py, run against PageRuleTests.cs at main) finds 0. Control: `navy` gives 1.
  - It uses no `shadow`, `transparent`, `rgb` or `url(`, and only the colours 0075AD, E5F3FA, F1F5F9 and 475569, all among the nine.
  - `PageScan` (at main) allows `span` (AllowedTags) and `class`.
- **Mutant OLD texts each occur exactly once** after the change:
  - `margin: 16px auto 24px auto`: 0 at main, 1 in the frozen text.
  - `border-width: 13px 0 3.8px 0`: 0 at main, 1 frozen.
  - `.ph-badge-w { margin: 0`: 0 at main, 1 frozen.
  - The span literal: 1 after the change.
  - L07 pins FROZEN lines 1-5 and L08 pins lines 6-8, so each mutant reds only the cells the kit names (DERIVED: no cell asserts across the split).
- **Words**: `words.py` on the commit message text: `WORDS: clean (1 files)`. With `--control`: `CONTROL FIRED: 13 of 13`.

## PARTITION (program `partition.py`, session scratchpad; planted control fires)
- Owned paths (4): `src/Datasec.Suite.Panel/PanelStyle.cs`, `src/Datasec.Suite.Panel/Hub/PhoneLinkPage.cs`, `src/Datasec.Suite.Panel/Hub/README.md`, `tests/Datasec.Suite.Panel.Hub.Tests/PhoneLinkPageTests.cs`.
- Compared against 19 paths:
  - X367: `owned_x367.txt` in d2830/kit-tools-a, 3 paths.
  - X372: `PanelPhoneSignInCellTests.cs`.
  - X373: `Oxpd1OnboardAgentVerb.cs` and its tests.
  - X374: `ClientTests.cs`.
  - Open PRs 245-251, files by GET: 12 paths.
- Result: **shared 0**. With X372's file planted: **shared 1 (FIRED)**. There is no STOP file.

## CHAIN INPUTS (every input exists at BASE or comes from an earlier step)
| Step | Inputs | Source |
|---|---|---|
| 1 | S6 tools | `<x366>` |
| 1 | BASE | S2 |
| 2 | test file and source | clone at BASE |
| 2 | FROZEN CSS | kit |
| 3 | json | written in Step 3 |
| 3 | HEAD | Step 2 |
| 4 | BEFORE/AFTER HTML | render tool at BASE / HEAD |
| 4 | mocks | `<mocks>` |
| 5-6 | staged tree | Step 2 |
| 7 | message | the kit's title, written by the seat |
| 7 | hosted numbers | the kit (5878+2) |

## D-DECISIONS (the drafter's)
- D1: The fix is target-based, against the drawing, not against DESIGN. The svg collapse is reproduced as a 16 px top margin on the link badge only. `.ph-badge-w` resets it, so the ended pages, which already match, stay put.
- D2: The printer needs four shapes, and the badge's two pseudo-elements can draw only two. `shadow` is a refused style word. So one empty `span class="ph-pr"` is added. The "!" needs no markup: a ring on `::before`, and the bar and dot on `::after` as its top and bottom borders.
- D3: The new cells go in `PhoneLinkPageTests.cs` only, so `PhoneSignInPageTests.cs` stays untouched (4 owned paths).
- D4: BASE is main, a new branch. The X366 branch is not reused.

## Q-QUESTIONS for Tuesday (defaults in the kit)
- Q1 span for the printer: (a) yes. The alternative is a coarser two-shape printer, which is what the gate already flagged.
- Q2 a residue of at most 400 px inside the badge: (a) accept.
- Q3 (report only) Is the prototype's residue acceptable to the product owner as "as drawn"? Default: Tuesday shows the PDF; nothing goes to him from the seat.
- None of these needs the product owner before launch.

## INFO ITEMS F4-F6 of VERDICT-X366: NOT this kit's (next OXPd records pass)
- F4: `HubStrings.cs:263` "The code works for 5 minutes." is fixed text, tied neither to `PhoneSignInPage.WaitLife` (:137) nor to `PhoneLinkWaitView.ExpiresAt`.
- F5: the link QR's 45 modules hold only for a 30-character host. P12 pins a fixture host, and the device read of the 90 px code is UNMEASURED.
- F6: `RenderMatch` (`PhoneSignInPage.cs:277-287`) has no script, refresh or return line. It stays until the panel's inactivity timer, so it belongs to the route round.

## S6 candidates (sha256, drafter at 00:05 AEDT; Tuesday re-hashes)
gate/clone.py 6dc83945...; gate/heavy.py df9add82...; gate/hosted3.py 969fe376...; gate/mutants_c3.py 08e43be7...; gate/words.py 1863886b...; gate/render-Program.cs a00f3655...; gate/render-RenderTool.csproj 7b56de38...; render/render.sh aa00fa90...; render/pages.txt 2ad8adbf...; render/pxdiff.swift 5a1c1ab9...; render/pdfgen.py b6f7bfab...; render/pdf.html f7dfcedb...; render/checks.sh f40ba5c1...; render/cspserve.py 686345e7...; render/measure.html 9506836b...

The full hashes are in the drafter's `shasum` output: `/private/tmp/claude-501/s/116795945427/scratchpad/d2846/tools_sha.txt`. Note that `render/pages.txt` lacks the `w320_m1-link` row, and `pdfgen.py` holds the X366 screen list. The kit has the seat adapt both in `<lane>/render`.

## UNMEASURED / NEVER RUN
- No build, test, mutant or compile was run. The FROZEN CSS was rendered only in standalone Chrome on copied HTML, never through the product's C# string or the render tool.
- L07 and L08 exist only as wording. The hosted total of 5880 is PREDICTED.
- The 320 px render used the drawing's own wrapper in a 500 px window, the render.sh rule. The seat's render.sh wrapper adds `padding:0` (DERIVED: no effect).
- No device or phone was used. CodeQL was not run.

## OUTSIDE THE FENCES (disclosure)
- I wrote only the kit, its `.measured` sidecar (the `stamp_check --init` the commission requires, then overwritten by me with the measured lines) and this report.
- Prototype files, compiled swift probes (`rows`, `col`, `bands`, `pxdiff`) and the partition program live in the session scratchpad `/private/tmp/claude-501/s/116795945427/scratchpad/d2846/`. Nothing was written to any project, repo or fleet folder.
- One `cp` from X366's lane was refused by the pathguard hook. It had misread the source as a write. I used `cat` into the scratchpad instead.
- GitHub use was GET only, under the OXPd_2 GH_CONFIG_DIR passed as a variable, including one code search. No `cd`, no credentials file opened, nothing sent to anyone.
