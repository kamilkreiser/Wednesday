# VERDICT X467 reader A (B3058): whole lane, HPSM-POC layout lane A foundation

Reader A, Opus. Started 17:04:33 AEDT, written 17:06:20 AEDT (both from `date`). Read only. My only write is this file. No fetch, checkout, test or build. Every gate figure below is RELAYED from the seat's STATUS, and I cross-checked it against the lane's `logs/`.

## Subject, re-read by GET
- `gh api -X GET compare/3422c69b...a624d15c`: status ahead, ahead 2, behind 0, 28 files. main is `3422c69befe54847bb46d155812a963bc96d3c4e`. The ref `heads/b3053a/x467-hpsmpoc-layout-lane-a` is `a624d15ceb3c17d120e3d9bf186c12b052f6bddd`. The clone `head/` is at the same sha, and `status --porcelain` is empty.
- The 28 files (M = modified, A = added):
  - `web/e2e/`: html-layout M, mock-rows M, shell-sidebar M, visual-round M.
  - `web/src/app/`: globals.css M, layout.tsx M.
  - `web/src/assets/fonts/`: six `HPFormaDJROffice-*.ttf`, all A.
  - `web/src/components/screens/DesignSystemScreen.tsx` M.
  - `web/src/components/ui/`:
    - modified: Button.tsx, Card.tsx, ErrorSummary.tsx, PageHeader.test.tsx, PageHeader.tsx;
    - added: IntroStrip.tsx, ModuleCard.tsx, Segmented.tsx, StepRow.tsx, primitives.test.tsx.
  - `web/src/design/contrast.ts` M.
  - `web/src/productName.test.tsx` M.
  - `web/src/styles/`: brand.css M, tokens.css M, fonts.ts A.
- **All 28 files are inside the kit's OWNED PATHS.** ErrorSummary.tsx is in the owned `ui/` directory. The shell-sidebar non-pin lines were widened by ANSWER-4.
- Per commit:
  - 46f17784 has 18 files.
  - a624d15c has 14 files: the fonts, fonts.ts, layout, brand/tokens, productName.test, ErrorSummary, shell-sidebar, and the DesignSystemScreen label.

## 1. Diff against the kit and ANSWERs
Each change, and what names it:

| Change | Named by | Result |
|---|---|---|
| C1 colours (brand.css, tokens.css) | kit | as named |
| C2 radius token (tokens.css and the globals `@theme` line) | kit | as named |
| C3 `rounded-[10px]` (Button.tsx) | kit | as named |
| C4 PageHeader classes | kit | as named. The eyebrow string is a literal on the `{eyebrow}` line, and focus and props are unchanged. |
| C5 Panel, ModuleCard, StepRow, IntroStrip, Segmented, and one TOKEN_PAIRS row | kit | as named |
| C6 design-system section | kit | as named |
| Census pin lines and test titles | kit | as named; each cites its `Lnnn` |
| T1-T4 | kit | as named |
| ErrorSummary.tsx:20 `inline-flex min-h-6 items-center` | ANSWER-2 item 1 | as named |

- **`fonts.ready` wait line: ABSENT.** There is 0 hits in the diff, as ANSWER-3 requires.
- **shell-sidebar signIn `scrollTo(0, 0)` and `expect.poll(scrollY) == 0`: PRESENT** at shell-sidebar.spec.ts:38-40. It is a non-pin line, and no expected value changed (ANSWER-4).
- **Unnamed change (Minor):** DesignSystemScreen.tsx:39 changes the TYPE label `"16 body"` to `"15 body"`. No kit line or ANSWER names it.
  - The seat logged it as DEVIATION 5.
  - The file is owned, and the change makes the page match T3.
  - I recommend accepting it as-is.

## 2. Comments and commit messages, true at the head?
I recomputed every ratio quoted in a comment with the WCAG formula:

| Comment's claim | Recomputed |
|---|---|
| hover 6.96 | 6.959 |
| accent on white 4.53 | 4.529 |
| `#087cbe` on page 4.21 | 4.207 |
| `#087cbe` on chip 3.95 | 3.948 |
| lowest text pair (chip) 4.54 | 4.536 |
| `#65819a` on page fails | 3.78 |
| `#7991a6` on page fails | 3.04 |
| `#55728a` in wells 4.46 | 4.456 |
| Segmented row 5.01 | 5.01 |

All TRUE. These other claims are also TRUE:
- `--ds-info-fg` is `#0872af` (tokens.css:42).
- `proxy.ts` sets `font-src 'self'`.
- The design's L8, L913, L914, L920, L922, L923, L929, L938-939, L945, L958 and L982 hold the values cited.
- 2.3vw at 1280 is 29.44 px.
- "790-900 renders with the Bold file" follows CSS font matching (no face above 700).

Commit messages:
- "Design: HP blue palette, the v2.7 page header and panel, four new building blocks" is TRUE. Panel is named separately, and four new files hold the other four building blocks.
- "Type: HP Forma DJR Office self-hosted; body 15 px" is TRUE but incomplete (Info): commit 2 also carries ErrorSummary.tsx:20 and the shell-sidebar signIn lines.

Repo-hygiene checks:
- ASCII: 0 non-ASCII bytes in added lines (the .ttf files excluded).
- Seat ids and B-numbers: 0 hits over both messages and every added line.

Findings:
- **Minor (person name and dangling reference):**
  - brand.css:24 says "the Kam-supplied HP font files", and fonts.ts:2 says "the Kam-supplied HP fonts".
  - brand.css:25 cites "Q1", the kit's question number, which has no meaning in the repo.
  - The kit's T2 asked for "Kam-supplied files, Q1", and BASE already has the name in more than 10 e2e files. Still, the commission's rule is "no person names".
  - Fix in a follow-up: "the HP font files supplied for this project" and the AD-06 C-entry once filed.
- **Minor (comments made false by this change):**
  - `web/src/components/shell/Sidebar.tsx:78` says "blue against that teal rule is 1.23:1". The header rule is `border-[var(--ds-accent)]` (AppShell.tsx:161), and that is now `#087cbe` blue, not teal. Its reasoning still holds, more strongly. The file is not owned, so it goes to records for lane B or E.
  - brand.css:2-4, unchanged lines, still say "Branding is UNDECIDED ... a neutral, professional placeholder theme", and the screen tag "Branding undecided" remains. Both are now only half true.
- **Info:** layout.tsx:6 dropped the QA-027 / HPSMPOC-21 pointer, so the branding decision's provenance is no longer cited in code.
- **Info:** I found no HP-facing claim. The comments describe the design file and the font files; they make no claim to HP.

## 3. Gates relayed from STATUS, against the kit's predictions
I ran nothing. These are the seat's results, cross-checked in `logs/`.

| Gate | Kit predicted | Seat measured (relayed) | Log |
|---|---|---|---|
| lint, typecheck | rc 0 | rc 0 (c2f) | c2f-lint, c2f-tc |
| unit | changes only in PageHeader.test, contrast.test +1, primitives | BASE 4357/4357, then 4369/4369. Commit 1: lost 5, added 17. The one extra rename in restyle.contrast was accepted by ANSWER-1. Commit 2 vs commit 1: 0 lost, 0 added, 0 changed. | unit-base.json, unit-c2f.json (4369/4369/0) |
| contrast | 114 pairs, 0 fail | **115 pairs, 0 FAIL**: BASE's 114 plus the kit's one C5 row. The commission's "114" is the BASE count. | contrast-c1.md, contrast-c2.md (115 PASS) |
| build | rc 0 | rc 0, `[check-client-bundle] .next/static: none of 39 provenance markers` | c2f-build |
| e2e: owned 4 + a11y, responsive, step-previous, header-account | failed 0 | 576 passed, 0 failed | c2f-e2e |
| commit 2 | **no red** | **5 reds**, so the prediction MISSED. R1 was a pre-existing unit race, sent to records. R2/R3 were axe target-size, fixed in the product (ANSWER-2). R4/R5 were the drawer h1 shift, bisected and fixed on the test side (ANSWER-4). | STATUS |
| whole `test:e2e` | failed 0 | 2 + 970 passed, 48 skipped. BASE has the same 48 skips. | full-e2e, base-full-e2e |
| R4 proof | 10/10 with the fix; fails without | 10 passed with the fix. 6 failed / 4 passed without it, every failure "Received: 218". | proof-real-fix, proof-real-nofix |
| font proof | family first, at least 3 faces, 0 external | `hpForma` first, 15 px. 3 of 7 faces loaded. 12 font requests, all to 127.0.0.1, 0 to other hosts. The BASE control loaded 0 faces. | fontproof-head and fontproof-base |
| shots | same count before and after | 174 / 174. 3 routes NOT SHOT. | shots-before, shots-after |

Totals: Blocker 0, Major 0, Minor 3, Info 3.

## PR BODY

**Design foundation: HP blue palette, v2.7 page header and panel, new building blocks, HP Forma self-hosted, 15 px body**

### What changed
- **Colours** (`src/styles/brand.css`, `src/styles/tokens.css`):
  - Primary `#1d4f91` becomes `#0872af`. This is HP blue `#087cbe`, lowered for AA. Hover is `#065e91` and the subtle tint is `#eaf6fd`.
  - The accent becomes `#087cbe`, used for non-text only.
  - Muted and subtle text become blue-grey: `#4d6a82` and `#526e86`.
- **Shape:**
  - A new `--ds-radius-panel` token (16 px), exposed as `rounded-panel`.
  - The button radius goes from 9 px to 10 px.
- **Page header** (`ui/PageHeader.tsx`), per the v2.7 design:
  - a 12 px caps eyebrow at weight 800;
  - a fluid 23-31 px title at weight 800;
  - a 14 px lede;
  - 14 px and 19 px spacing.
  - Focus behaviour and props are unchanged.
- **New building blocks** in `src/components/ui/`:
  - `Panel` (in Card.tsx), `ModuleCard`, `StepRow`, `IntroStrip` and `Segmented`;
  - each is shown on `/design-system`;
  - one new contrast row: Segmented's idle label on its track, 5.01:1.
- **Type:**
  - HP Forma DJR Office is self-hosted through `next/font/local` (`src/styles/fonts.ts`), using six files in `src/assets/fonts/`. They are served from our own origin, with no download at build or run time.
  - Body text goes from 16 px to 15 px.
- **Accessibility fix:** the error summary links (`ui/ErrorSummary.tsx:20`) now have a 24 px target. The smaller body had pushed them under the target-size rule.
- **Tests:**
  - Pinned old values are updated to the new design values, each citing its design line.
  - `productName.test.tsx` mocks the font module.
  - The `shell-sidebar.spec.ts` sign-in helper now returns the window to the top (see the finding).

### Why
- The product owner asked for the site to take the new v2.7 layout and design: its structure, style and positioning, over our existing content and function.
- This lane is the foundation: tokens, type and primitives. The later lanes restructure the screens.
- HP blue `#087cbe` itself fails three AA text pairs in our contrast table (4.21, 3.95 and 3.91). `#0872af` passes all of them.

### Measured (by the build seat, relayed; not re-run for this PR)
- lint and typecheck: rc 0.
- Unit tests:
  - 4369/4369 pass, against 4357/4357 at base.
  - The id changes are only the predicted ones.
  - One rename in `restyle.contrast.test.ts` follows from construction: same assertion, still passing.
- Contrast: 115 token pairs, 0 fail (114 at base plus 1 new row).
- Build: rc 0. `[check-client-bundle]` finds none of the 39 provenance markers.
- e2e:
  - The targeted set gives 576 passed, 0 failed.
  - The whole `test:e2e` gives 2 + 970 passed, with 48 skipped. Base has the same 48 skips.
- The sign-in scroll fix:
  - 10/10 pass with it.
  - 6/10 fail without it (h1 at 218 instead of 188).
- Font proof:
  - The body font family is HP Forma first, at 15 px.
  - The 400, 500 and 700 faces are loaded.
  - All 12 font requests go to our own origin, and 0 go to other hosts.
- Screens: 174 before and 174 after (53 of 56 routes, three viewports, and Admin routes as Admin). There is a before | after contact sheet.

### NOT RUN
- CI on hosted runners: this PR's checks are the first.
- Hosted or live-API e2e: the 48 skips.
- Browsers other than Chromium.
- Any HP device.
- Three dynamic routes are not shot, because no concrete id is available: `/playbook/[moduleId]/assessments/[assessmentId]`, its `/result`, and `/services/offer/[phaseId]`.
- The font weights are a provisional choice and have not been checked against the HP style guide.
- The HP font licence for public or HP-facing use is unconfirmed: the fonts are UAT only until it is.

### FINDING (for a later lane; not fixed here)
- On a phone (390x844), a signed-in Home can open part-scrolled.
  - The sign-in page is taller than the viewport, so reaching "Sign in" scrolls the page.
  - After the redirect in `src/components/screens/SignInScreen.tsx` (:52, :66, :139), Next keeps that scroll while the new page stays visible (`next/dist/docs/.../link.md:232`).
- This is a pre-existing race.
  - The new type makes it visible: the carry-over is 42 px now, against about 96 px before, which reset.
  - This PR only resets the scroll in the test helper. The product fix belongs to the screens lane.

### Not deployed
Nothing is deployed. This is a branch and PR only: no Azure, no hosted environment, no release. Screens go to the product owner before any merge.

VERDICT B3058A: GO
