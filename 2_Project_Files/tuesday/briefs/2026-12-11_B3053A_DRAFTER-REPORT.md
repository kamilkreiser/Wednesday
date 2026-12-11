# B3053A drafter report: HPSM-POC layout lane A (foundation), seat X467

Drafter B3053A for Tuesday, 2026-12-11. The first main read was at 15:52:22 and the last measurement at 15:59:29 (both clocks from `date`). I built nothing, wrote nothing under `!CODING`, pushed nothing, opened no PR and touched no Azure or hosted host.

## BLUF
- **Kit:** `2026-12-11_B3053A_SEAT-X467_hpsmpoc-layout-lane-a-foundation.md`. It is 16,025 B, has 6 Stamp slots and ends with `READ-WHOLE-BY-TUESDAY: ____`.
- **Sidecar:** `.measured` has 12 claims, all 12 filled. `stamp_check.py` gives rc 0 in launch mode, and rc 0 in STAMP mode with `STAMP_CHECK_REPO` set to the BASE tarball tree. The read list passes on ranges: 21.5 KB read whole.
- **The work is two commits on one branch.**
  - Commit 1: colours, the panel radius, button radius, the v2.7 page header, five new primitives, and the design-system page.
  - Commit 2: HP Forma DJR Office self-hosted through `next/font/local`, and body text at 15 px.
- **Screenshots:** before and after shots of every page, by program, from a Playwright harness outside the test suite. A before|after contact sheet PDF goes to the project's Briefs evidence folder.
- **The seat ends at READY.** It pushes the branch only. Tuesday gates the work and opens the PR, and Kam sees the screens before any merge.
- **The key measured fact: HP blue `#087cbe` cannot be the primary as-is.**
  - It fails three AA text pairs in our own contrast table.
  - `#0872af` passes all 114 pairs, and it is already our `--ds-info-fg`.
- **Owned directories:**
  - `web/src/styles/`
  - `web/src/design/`
  - `web/src/components/ui/`
  - `web/src/assets/fonts/` (new)
- **Owned files:**
  - `web/src/app/globals.css`
  - `web/src/app/layout.tsx`
  - `web/src/components/screens/DesignSystemScreen.tsx`
  - `web/src/productName.test.tsx` (one mock line)
  - four e2e specs (pin lines only): `html-layout`, `mock-rows`, `visual-round`, `shell-sidebar`.

## Facts re-measured (FOUND / TESTED / HOW)

| # | FOUND | HOW | Control |
|---|---|---|---|
| F1 | main = `3422c69befe54847bb46d155812a963bc96d3c4e`, unchanged since B3052. No open PRs. `matching-refs/heads/b3053` = 0. | `gh api -X GET` with the project `GH_CONFIG_DIR`, 15:52:22 | `heads/b30` = 2 refs |
| F2 | The tarball is 5,838,813 B, extracted to `scratchpad/b3053/src/`. | `gh api .../tarball/<sha>` | Same byte count as B3052's census |
| F3 | 56 `page.tsx` (30 of them dynamic) and 5 layouts. | `find` | Census §2 says 56 and 5 |
| F4 | At BASE, contrast is 114 pairs with 0 fails. | The repo's own `contrast.ts` (copied to scratch) run under node 26 with `measurePairs` over brand.css + tokens.css (`scripts/measure.mts`) | Planting `--brand-primary #999999` gives 18 fails |
| F5 | **`#087cbe` as primary fails 3 pairs:** links on page 4.21, current step on subtle 3.91, selected chip 3.95. `#0874b2` (GAP's suggestion) fails 2 pairs (4.37, 4.41). `#0872af` with subtle `#eaf6fd`, hover `#065e91`, accent `#087cbe`, muted `#4d6a82` and subtle text `#526e86` gives **0 fails of 114**. The lowest text pair is 4.54 (the chip); the lowest non-text pair is 3.73 (the gauge on its track). | Same harness, with overrides | `#767676` on white = 4.54 |
| F6 | GAP's muted `#55728a` **fails** "captions in wells" (on `#eef1f5`) at 4.46. GAP did not test that pair. | Same harness | — |
| F7 | White on the design's button blue `#087fbc` is 4.40 (fails). This is the kit's planted control. | `scripts/ratio.mts` | `#767676` = 4.54 |
| F8 | Pins of the old values. `#1d4f91` / `rgb(29, 79, 145)` appear only at `html-layout.spec.ts:175`, `mock-rows.spec.ts:219`, `:238` and `shell-sidebar.spec.ts:70`. `163d71`, `e8eff9`, `0f766e`, `4a5568` and `5f6b7a` appear only in brand.css / tokens.css. | `grep -rniE` for each hex or rgb form over `web/src web/e2e web/scripts` | `#087cbe` hits `tokens.css:81` and `visual-round.spec.ts:49` |
| F9 | PageHeader pins:<br>• `PageHeader.test.tsx:67` (`font-[900]`, `tracking-[1.5px]`, `text-sm`), `:69` (not `text-xs`), `:75`, `:81`, `:88`<br>• e2e `html-layout.spec.ts:79,81,84,87-89`, `mock-rows.spec.ts:97-99`, `visual-round.spec.ts:325`<br>Button radius 9 px is pinned at `html-layout.spec.ts:264` and `mock-rows.spec.ts:169`. There is no unit pin for `rounded-[9px]`. | `grep` over the test files, with the lines printed | The `rounded-[6px]` pattern hits 3 test files |
| F10 | **The `Tag` / `StatusPill` shape (`rounded-[6px]`, `font-[790]`) is pinned in other lanes' tests:**<br>• `partner/ActionPlanScreen.restyle.test.tsx:84,86`<br>• `customer/parts.restyle.test.tsx:15`<br>• e2e `html-layout:181-183`, `mock-rows:177-182`<br>`StatusPill` is also used by `followup/*` (untouched). | `grep` | — |
| F11 | `productName.test.tsx:55` does `await import("@/app/layout")`. Next 16.4.5's compiled `localFont` body is `throw new Error();`, and `font/local/index.js` is 0 B. So a `localFont` call reached from layout.tsx turns that vitest red unless it is mocked. | `cat` of `.tools/b2320/head/web/node_modules/next/...` | That package.json reads 16.4.5. The stale `2_Project_Files` copy is 16.3.6 and was not used. |
| F12 | `proxy.ts:99` sets `font-src 'self'`, so self-hosted fonts need no CSP change. The repo has no `next/font` and no `@font-face` (0 files). | `grep` | — |
| F13 | The 16 BASE blob prefixes listed in the kit. | `git hash-object` on the tarball files | Equal to `gh api contents` sha for brand.css and shell-sidebar.spec.ts |
| F14 | The six font sha256 values (Regular `70003708676c…`, Medium `308f0d334441…`, Bold `d4a9a8514d25…`, italics: Italic `cf8a75a92e76…`, MediumItalic `eef993b909c2…`, BoldItalic `f50306875569…`). Sizes are 117,536–131,976 B. | `shasum -a 256`, `ls -l` | — |
| F15 | CI (`ci.yml`) runs only on `pull_request` and on pushes to main, so pushing the branch alone triggers no CI and no deploy. Playwright `reuseExistingServer` is true locally, which is why the kit sets every port. | `sed` of ci.yml:13-18 and playwright.config.ts:70-78 | — |
| F16 | Design lines L8, L913–L923, L929–L960 and L982–L986 printed; the values in the D-TABLE were copied from them. The stripped copy and the original agree at L913. | `sed -n` on the B3052 stripped copy and the original | — |

## D-decisions (the drafter's; Tuesday accepts or changes them at the stamp)

- **D1 — primary colour.**
  - Primary is `#0872af`, not `#087cbe`: the lightest step on the `#087cbe` hue that passes every pair (F5).
  - `#087cbe` stays as the accent and the nav accent (non-text, 4.53).
- **D2 — muted text.**
  - Muted is `#4d6a82` and subtle is `#526e86`, both blue-grey.
  - These replace GAP's `#55728a`, which fails (F6).
- **D3 — panel radius as a named token.**
  - The new radius is `--ds-radius-panel` / `rounded-panel`, not `--ds-radius-xl`.
  - A theme `--radius-xl` would silently change every Tailwind `rounded-xl` already in the app.
- **D4 — shared pills held.**
  - Lane A does NOT reshape `Tag` / `StatusPill` / `SeverityChip`.
  - Doing so breaks pins inside lane D/E directories and changes `/follow-up` (F10). This is Q2.
- **D5 — no new primitive that already exists.**
  - `StatTile` already exists in `ui/Card.tsx`; `Alert` already has a left rule; `Progress` is already 7 px. GAP listed them as new or to change; they are left unchanged.
  - The new primitives are Panel, ModuleCard, StepRow, IntroStrip and Segmented. Segmented uses the repo's existing `aria-pressed` group pattern, not a new keyboard model.
- **D6 — page header.**
  - It follows L913–L922: h1 `clamp(23px,2.3vw,31px)` at weight 800; lede 14 px.
  - The overline is 12 px, not 11, because of the 12 px floor that `visual-round:356` enforces. This overrides `PageHeader.test.tsx:69` "the eyebrow stays at 14 px". I found no C-entry behind that test line, but I did not search all 5,799 lines for every wording.
- **D7 — fonts.**
  - The fonts are defined in `src/styles/fonts.ts` (the Next docs' "font definitions file" pattern) and mocked in `productName.test.tsx` (F11).
  - There is no vitest config change, and `proxy.ts` is not touched (F12).
- **D8 — two commits.** Commit 1 has a fully predicted red set. Font metrics are not predictable without a run, so any red after commit 2 is a STOP that lists them all.
- **D9 — the shots harness lives outside the suite.**
  - It sits in `web/.x467-shots/`, excluded through `.git/info/exclude`.
  - GAP said to extend `e2e/screenshots.spec.ts`, but that file is not lane-owned and is part of the CI shard partition.
  - Dynamic route ids are taken by program from concrete URLs in `e2e/*.spec.ts`; a route with none is listed as NOT SHOT.
- **D10 — GAP §5.5's "pixel-identical `/follow-up`" control does not hold for lane A.**
  - Tokens and the font are global, so no page can stay pixel-identical.
  - These controls replace it:
    - the planted `#087fbc` failing `contrast.test.ts`;
    - the owned-paths plant;
    - the base-tree font control (0 web faces loaded).
- **D11 — no design-reference column in the contact sheet.**
  - The B3052 renders are in non-durable scratch, `scratchpad/b3052/shots/`.
  - Tuesday may copy them to durable storage now if lanes B–E will want them.
- **D12 — Kam's authority is quoted as RELAYED from the commission.** I did not read the board; S1 should re-print it (checklist item 2).

## Questions (each with a default)

- **Q1 — fonts in git and served from our origin.**
  - Default (a): yes, UAT only; public or HP-facing use is held until the HP licence is confirmed.
  - This is GAP Q2's default, which the 15:51 card adopted.
- **Q2 — the v2.7 pill shape (radius 999, weight 700) for `Tag` / `StatusPill`.**
  - Default (a): hold it for the lanes that own the pinned tests (D/E), with lane A's tokens underneath.
- **Q3 — body size.**
  - Default (a): 15 px. The design is 13.5 px; GAP's floor is 14 px.
  - (b) is 14 px; (c) keeps 16 px.
  - 15 px is a cautious step, given that font metrics are unmeasured.
- **Q4 — an unpredicted red.**
  - Default (a): STOP with a question.
- **Q5 (for Tuesday, not in the kit) — model.**
  - Default: Opus. The lane is a multi-file UI build with accessibility gates and a font-licence surface. S5 is Tuesday's to fill from `model-routing.md`.
- **Q6 (for Tuesday) — the canonical CLARIFICATIONS file.**
  - Default: the HPSM-POC records lane adds two C-entries: the HP fonts (superseding AD-06) and this restructure.
  - The kit only lists these as FOR RECORDS.

## UNMEASURED (nobody has run these)

- **Builds and test runs:**
  - lint, typecheck, vitest, `npm run build`, every Playwright run;
  - whether `check-client-bundle` stays clean with `.ttf` files in `.next/static/media`.
- **Tailwind classes:** that Tailwind 4 emits `rounded-panel`, `bg-linear-115`, `text-[length:clamp(...)]` as intended.
- **Rendered values:**
  - the computed h1 at 1280 (predicted 29.44px);
  - how text reflows under HP Forma at 15 px;
  - whether weights 790–900 render cleanly with the Bold file (no synthetic bold).
- **Prediction details:**
  - whether `html-layout:84`'s page (`/customers/quollridge/documents`) uses PageHeader (DERIVED from the T02 comment);
  - the exact red-first set;
  - the shot count (the dynamic-id rule leaves it open).
- **Other:**
  - whether 16,025 B meets "8 to 16 KB" (it is under 16 KiB);
  - ports, panes and load at launch (S3).

DRAFTER B3053A: DONE
