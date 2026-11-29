# B2308 ADDENDUM-1 | SEAT-H184: the rest of the Home phase-flow section loses "Datasec" (same seat, same branch, same ONE commit)

From Tuesday (Datasec coordinator seat). This addendum is part of your commission; it does not replace the kit, it adds to it. Drafted 2026-11-30 10:31 to 10:40 AEDT by the read-only drafter; every number below was printed in the drafter's scratch (a copy of main `d8a1de6d26865c355cc9ca4772acbeb54fa521a0` with your five frozen edits applied, then these three). Marks as in the kit.

**Authority.** The product owner's live-board words 2026-11-30 10:31:17 AEDT, sent with a screenshot of the phase-flow section, verbatim: "take out these mentions of datasec as well." The scope is the Home phase-flow section (the section the screenshot shows): its heading line, its touchpoint key, its eleven touchpoint marks, and the banner (already in the kit). **Every other "Datasec" on the site stays** (the feedback button, the report cover and the others: Tuesday holds a separate list for the product owner). In committed words write "the product owner asked for the section to carry no Datasec mention", never a name, a card id, a brief number or a seat.

## If you have not committed yet (expected): apply these with the Edit tool, then re-run Steps 3 to 6 as below. If you HAVE committed or pushed: STOP, `STOPPED: NEEDS TUESDAY addendum arrived after commit <sha>` (never amend, never force).

## THE EXTRA FROZEN EDITS (each OLD occurs at main exactly the count written; ASCII only)
**Edit 6, `web/src/components/home/phase-flow.ts` line 19** (old count 1):
OLD `  eyebrow: "Datasec implementation path",`
NEW `  eyebrow: "Implementation path",`
(The page shows it in capitals by CSS: `IMPLEMENTATION PATH`.)

**Edit 7, `web/src/components/home/phase-flow.ts` line 22** (old count 1; the key beside the heading):
OLD `  touchpointLegend: "Optional Datasec services touchpoints (paid or no-fee)",`
NEW `  touchpointLegend: "Optional services touchpoints (paid or no-fee)",`

**Edit 8, `web/src/components/home/phase-flow.ts` line 23** (old count 1; the screen-reader words read out after each of the 11 starred activities, `PhaseFlow.tsx:26`):
OLD `  touchpointLabel: "Optional Datasec services touchpoint",`
NEW `  touchpointLabel: "Optional services touchpoint",`

**Edit 9, `web/src/components/home/PhaseFlow.test.tsx` lines 59 and 61** (old count 2, `replace_all: true`):
OLD `Optional Datasec services touchpoint`
NEW `Optional services touchpoint`

**Edit 10, `web/src/components/partner/PartnerDashboard.text.test.tsx` lines 27 and 76** (old count 2, `replace_all: true`):
OLD `Datasec implementation path`
NEW `Implementation path`

**Edit 11, `web/src/components/partner/PartnerDashboard.text.test.tsx`, 22 lines: 28, 30, 31, 36, 37, 38, 43, 44, 45 and 77, 79, 80, 85, 86, 87, 92, 93, 94** (old count **24**, `replace_all: true`: the key twice and the 11 marks in each of the two page states; on lines 38 and 87 the mark is split over the next line as `touchpoi"` + `"nt)`, which is why the OLD text ends at `touchpoi`):
OLD `Datasec services touchpoi`
NEW `services touchpoi`
Do not re-wrap the chunks; the shorter chunks are fine (the literal is joined and compared after white space is collapsed).

**No other file changes.** `productName.test.tsx` needs nothing more (its Edit 5 stays as it is); no e2e spec names any of these strings (MEASURED: `/usr/bin/grep -r -n -i -F` over `web/e2e` for `implementation path` and `services touchpoint`: 0; positive control the same grep over `web/src/components/home/phase-flow.ts`: 1 and 3). Not edited: the comment at `phase-flow.ts:4` (a code comment, never shown).

## THE PROPERTY, as extended
(A) The diff against main is still exactly the four files. (B) `phase-flow.ts` changes exactly five lines (66, 67 from the kit; 19, 22, 23 here), and after the change `/usr/bin/grep -c -i -F 'datasec' phase-flow.ts` reads **1** (line 4, the comment) where main reads 6 (control). (C) On the rendered Home page, signed in on the local mock: the word "datasec" (any case) 0 times in the section's visible text, 0 in its full text including screen-reader text, and 0 in the whole page's visible text (main: 15, 15, 15).

## NEW EXPECTED NUMBERS (MEASURED in the drafter's scratch, 10:31 to 10:40)
- **Red-first (replaces kit Step 3.1):** with ALL test edits (3, 4, 5, 9, 10, 11) over the OLD source, the three-file run reads **`Tests  4 failed | 19 passed (23)`**: PhaseFlow "is one labelled region with the image's title, lead and four themes", PhaseFlow "the ★ touchpoints are told to a screen reader, and only on the starred activities (3 + 4 + 4)", and both PartnerDashboard "the partner Home page text, whole" rows. (If you are already past the kit's Step 3: apply Edits 9 to 11 first; the three-file run reads **`3 failed | 20 passed (23)`**, the touchpoint row and both whole-page rows; then Edits 6 to 8: **`23 passed (23)`**.)
- **The productName control (kit Step 3.2)** is unchanged: after the source edits without Edit 5 it reads 1 failed; with Edit 5, 23 passed.
- **All eleven edits applied:** three-file run **`Tests  23 passed (23)`**.
- **`git diff --numstat` (replaces the kit's `2 2`, `1 1`, `2 2`, `1 1`):** `phase-flow.ts` **`5 5`**, `PhaseFlow.test.tsx` **`3 3`**, `PartnerDashboard.text.test.tsx` **`22 22`**, `productName.test.tsx` **`1 1`**; total **+31 -31**. Non-ASCII bytes on added lines: 0.
- **Whole web unit suite by test id** against main: 4345 tests, 4345 passed, **lost 0, added 0, changed 0** (control `ctl` reads lost 1). **Lint rc 0, typecheck rc 0, build rc 0** (`[check-client-bundle] .next/static: none of 39 provenance markers`).
- **Census (kit Step 3.4):** `census.py` over head: label 0, caption 0, and the program's control `Datasec implementation path` now reads **0** at head (it was the control; for the head run use the kit's main-tree reading, 3, as the control). Extra check: `/usr/bin/grep -c -i -F 'datasec'` over `phase-flow.ts`: main 6, head 1 (the comment).

## CORRECTION to the kit's `census.py` (drafter's fault)
The kit's `census.py` walked every folder, so in a clone after `npm ci` and a build it also read `node_modules/` and `.next/` (the drafter's head run counted cache files there). The source file now skips `node_modules`, `.next`, `.git`, `test-results` and `playwright-report` (sha256 prefix `43ea3ba824a73fce`). **Re-copy it** (move your copy to `_quarantine/` first, then `cp -n`) and re-run it over `main-tree` and `head`. MEASURED with the fixed program: the main tarball label 4 / caption 3 / control 3 (1559 text files); the drafter's built main copy the same (1560 text files); the drafter's built head with all eleven edits label 0 / caption 0 / control 0 (1561 text files). If your Step 1 reading came from the old program and was not 4 / 3 / 3, that was this fault, not a moved premise: say so in Deviations.

## SCREENSHOTS (replaces the kit's Step 5.2 program; same server, same port, loopback, mock API)
Use **`shot2.mjs`** (copy with `cp -n` from `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s347/d2308/shot2.mjs`, sha256 beside the source; usage as `shot.mjs`). It writes `home-phase-flow-<w>.png` (the whole section) and `home-banner-<w>.png` for w in 1280 and 390, plus `phase-flow-read.json`. **Pass rule, per width:** status 200; `eyebrow` `IMPLEMENTATION PATH`; `legend` `Optional services touchpoints (paid or no-fee)`; caption `HP Playbook Platform Enabler →`; label `HP Security Playbook Web Platform`; `srMarkTexts` holds `(Optional services touchpoint)`; `datasecRegionVisible` 0, `datasecRegionAll` 0, `datasecPageVisible` 0; `offHost` 0. **The drafter's run printed exactly that at both widths**; its main control (a main build on 127.0.0.1:9932) printed `DATASEC IMPLEMENTATION PATH`, `Optional Datasec services touchpoints (paid or no-fee)`, `(Optional Datasec services touchpoint)` and `datasecRegionVisible` 15, `datasecPageVisible` 15. Drafter's PNGs: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s347/d2308/shots-head2/` (`home-phase-flow-1280.png`, `home-phase-flow-390.png`, `home-banner-1280.png`, `home-banner-390.png`). Put the section shots in your evidence `screenshots/` beside the kit's four; the main control goes to `.tools/b2308/out/shots-main/` as before.

## COMMIT SUBJECT (replaces the kit's Step 7 subject)
`Web: the Home phase-flow section no longer names Datasec (banner, heading and touchpoint words)` (95 characters, ASCII). Body: add the heading line, the touchpoint key and the eleven touchpoint marks (screen-reader words) to "what changed", and keep "every other Datasec text on the site is unchanged". Update `pr-title.txt`, `pr-body.md` and the squash files the same way.

## STATUS
Write `ADDENDUM-1 APPLIED` under STATUS-NOW with the clock, and in BUILT list Edits 6 to 11 with their counts. FOR TUESDAY adds: the section screenshots' absolute paths.
