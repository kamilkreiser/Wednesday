# VERDICT X467 reader B (B3058, adversarial), HPSM-POC branch b3053a/x467-hpsmpoc-layout-lane-a

Started 17:04:34 AEDT, written 17:07 AEDT (clocks from `date`). Read only: the lane clone (`git --no-optional-locks` diff/show/log/rev-parse), `gh api -X GET` under the project GH_CONFIG_DIR, the kit, its drafter report, ANSWER-1..4, the seat's STATUS, the HPSM-POC CLAUDE.md, the HP fonts reference folder. No test or build run by me: every gate result below is RELAYED from STATUS.

## Subject, re-read by GET
- main = `3422c69befe54847bb46d155812a963bc96d3c4e` (unmoved). Compare main...branch: ahead 2, behind 0, 28 files, head `a624d15ceb3c17d120e3d9bf186c12b052f6bddd`. Local clone HEAD = the same sha.
- File list (28): web/e2e/{html-layout,mock-rows,shell-sidebar,visual-round}.spec.ts; web/src/app/{globals.css,layout.tsx}; web/src/assets/fonts/HPFormaDJROffice-{Regular,Italic,Medium,MediumItalic,Bold,BoldItalic}.ttf; web/src/components/screens/DesignSystemScreen.tsx; web/src/components/ui/{Button.tsx,Card.tsx,ErrorSummary.tsx,IntroStrip.tsx,ModuleCard.tsx,PageHeader.test.tsx,PageHeader.tsx,Segmented.tsx,StepRow.tsx,primitives.test.tsx}; web/src/design/contrast.ts; web/src/productName.test.tsx; web/src/styles/{brand.css,fonts.ts,tokens.css}.
- Against OWNED PATHS as amended: all 28 inside. ErrorSummary.tsx is under the owned `web/src/components/ui/` (ANSWER-2 item 1). shell-sidebar.spec.ts carries the PAGE_RING pin plus the ANSWER-4 signIn lines; the ANSWER-2 fonts.ready line is ABSENT (ANSWER-3 honoured). Nothing under src/server, src/api, src/lib, src/content, src/app/(app), proxy.ts, package*.json, configs, infra/, api/. SignInScreen.tsx untouched (ANSWER-4 item 2).
- Font files in the branch: sha256 first 12 = Regular 70003708676c, Medium 308f0d334441, Bold d4a9a8514d25, Italic cf8a75a92e76, MediumItalic eef993b909c2, BoldItalic f50306875569: equal to S2.

## 1. Fonts
- **Own origin only: HOLDS (read at source).** `web/src/styles/fonts.ts:5-18` uses `next/font/local` over six `../assets/fonts/*.ttf` paths; no URL, no `next/font/google`, no `@import`/`@font-face` to another host. `brand.css:26` `--brand-font-sans: var(--font-hp-forma), <system stack>` (fallback stays local). `proxy.ts:99` still `font-src 'self'` (unchanged), so the browser would refuse any other font host. `next.config.*` has no `assetPrefix` (no CDN); infra README:254 lists Front Door as not built. Seat's font proof (RELAYED): 12 font requests, all to 127.0.0.1:9949, 0 to other hosts; base control 0 requests.
- **Licence terms as recorded: NONE recorded, in the repo or the reference folder.** `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-12-04_hp-fonts/README.md` records only Kam's words ("Any HP project should use these as a default. Please refer to the HP style guide as to which to use when.") and that the style guide is not yet found; no licence terms. The repo carries no licence file for them (contrast: `api/src/HpsmPoc.Modules.Reporting/Fonts/OFL-1.1_SourceSans3_LICENSE.md` ships beside that font). The files' own name table (read by me, Regular and Bold): nameID 0 "(c) Copyright David Jonathan Ross, 2016. All rights reserved.", nameID 13 "Licensed by TypeNetwork to HP.", nameID 14 "http://www.typenetwork.com/", OS/2 fsType 0. So the licensee is HP, not Datasec, and the family is the "Office" cut; whether a vendor may web-embed it is not established anywhere on disk.
- **Reach to a non-HP project: HOLDS.** The six files exist only under `web/src/assets/fonts/` of HPSM-POC (repo `private: true`, `web/package.json` `"private": true`); the only reference is fonts.ts. No shared package, no publish.
- **But once merged they are SERVED as raw .ttf** at `/_next/static/media/*` to anyone who reaches the site, and main's CI keeps a `deploy-web-<sha>` package (ci.yml:1-3) that the runbook deploys to the hosted UAT (public endpoints; private endpoints deferred, infra README:254). The Q1(a) hold ("UAT only; public or HP-facing use held until the licence is confirmed") lives only in the Tuesday kit: no CLARIFICATIONS entry yet (STATUS FOR RECORDS b), nothing in the repo or the deploy runbook stops the next deploy shipping them. And a later licence refusal would need a history rewrite to remove them from git. See finding B-1.

## 2. Contrast and accessibility
- Contrast relayed from STATUS: CONTRAST_REPORT 115 PASS / 0 FAIL at both commits (114 + the one new row); planted #087fbc control fired at 4.40. Recomputed by me (WCAG formula, values from the diff): white on #0872af 5.20 (STATUS), on hover #065e91 6.96, #0872af on #dcf3ff 4.54, on #eaf6fd 4.73, #4d6a82 on #eef1f5 5.01.
- Pairs in the changed CSS NOT named as a TOKEN_PAIRS row:
  - `--ds-accent` (#087cbe, changed from #0f766e) as the 4 px current-item stripe on `--ds-primary-subtle` (#eaf6fd, also changed): 4.12:1, passes 3:1 non-text. Used at QuestionMap.tsx:40,:68, CustomerShell.tsx:281, ReadinessRunner.tsx:171, ClientPacks.tsx:76. The only accent row is accent on surface (contrast.ts:75). Finding B-3.
  - Focus ring (`--ds-focus` = brand primary, outline 3 px offset 2, globals.css:104-107) on the Segmented track `--ds-surface-sunken`: 4.59; on the IntroStrip/ModuleCard `--ds-primary-subtle`: 4.73. Rows exist only as "Focus ring on card/page" (contrast.ts:73-74); the same colour values are covered by non-focus rows (:145 primary on sunken, :139 primary on subtle). Info.
  - New primitives otherwise use covered pairs: Segmented idle fg-muted on sunken (new row :185), active primary on surface (:70), StepRow/ModuleCard tile primary on primary-subtle (:69), IntroStrip text fg/fg-muted on primary-subtle -> surface gradient (:96, :97, :60). No new hex in any component. `--brand-accent` is never used as text (no text-accent utility; uses are borders/stripes only).
- Target size after the 15 px body: ErrorSummary.tsx:20 now `inline-flex min-h-6 items-center` (24 px), the a11y R2/R3 reds green after it (RELAYED). ModuleCard "Open" link `min-h-6` at 12 px bold ("Open" is wider than 24 px), Segmented buttons `min-h-11`, Button base `min-h-11` unchanged. Coverage limit: axe (with wcag22aa, so target-size) runs only on the a11y spec's screens (16 journey screens plus the few named in a11y.spec.ts:50-69), not on all 53 shot routes; any other list link sized only by its line height that fell below 24 px at 15 px is UNMEASURED. Finding B-4.

## 3. Behaviour beyond look
- Routes, data, auth, API, proxy: NO change (no file in those paths; layout.tsx changes only the `<html>` className and a comment; ErrorSummary keeps its onClick; PageHeader keeps its focus effect and props).
- Assertion and test counts per changed test file, base -> head (grep of expect/toBe/toContain; test/it): html-layout 239->239, 21->21; mock-rows 171->171, 19->19; shell-sidebar 417->419, 59->59 (the +2 is ANSWER-4's expect.poll); visual-round 106->106, 11->11; PageHeader.test 45->45, 11->11; productName.test 32->32, 11->11. No `.skip/.only/.fixme`, no timeout added. NO assertion removed.
- Every changed expected value:
  - html-layout T02 (:74-89): head margin 18px->19px, lede margin 7px->6px, title weight 790->800, eyebrow weight 900->800, tracking 1.5->1.05, eyebrow margin 8px->6px; T08 :175 border rgb(#1d4f91)->rgb(#0872af); T15 :264 button radius 9px->10px; titles of T02/T15 renamed.
  - mock-rows :97-99 title weight 790->800, tracking -0.75->-0.6, size 24px->29.44px; :169 button 9px->10px; :219 tab colour and :238 chip colour #1d4f91->#0872af; two titles renamed.
  - shell-sidebar :73 PAGE_RING rgb(29, 79, 145)->rgb(8, 114, 175).
  - visual-round :325 h1 24px->29.44px; title renamed.
  - PageHeader.test: eyebrow class set (font-[900], tracking-[1.5px], text-sm, mb-2 -> font-[800], tracking-[1.05px], text-xs, mb-[6px]); title (text-2xl, font-[790], tracking-[-0.75px] -> clamp, font-[800], tracking-[-0.6px]; leading-[1.18] kept); lede (text-base, leading-7 -> text-sm, mt-[6px]); row adds gap-[14px], mb-[19px] for gap-5. Describe/it names renamed.
  - restyle.contrast.test.ts: one id renamed by construction, file not edited (ANSWER-1, RELAYED).
- Guards WEAKENED (no assertion removed, but less is caught):
  - PageHeader.test.tsx :69 was `not.toContain("text-xs")` ("the eyebrow stays at 14 px"); now `not.toContain("text-[11px]")`. It now blocks only that one literal; `text-[10px]` or any other sub-12 class would pass this unit test. The 12 px floor is still enforced in e2e (visual-round.spec.ts:356, unchanged). Finding B-2.
  - shell-sidebar.spec.ts signIn helper (:38-40) now scrolls to the top for EVERY test in that spec that signs in, not just :323. It hides, spec-wide, the product state ANSWER-4 records as a FINDING (signed-in Home can open part-scrolled at 390x844, SignInScreen.tsx :52/:66/:139). Ruled by ANSWER-4 and proven (10/10 with, 6/10 failing without, RELAYED); Info, provided the FINDING ticket exists before merge.

## 4. Check-runs by GET
- `commits/a624d15c.../check-runs`: total_count 0. `commits/46f17784.../check-runs`: 0. Combined status of a624d15c: state "pending", 0 statuses (no context ever reported). PRs with this head (state=all): 0.
- Expected: ci.yml:14-18 triggers only on push to main, pull_request and workflow_dispatch. So NO CI has run on this branch; every gate result is the seat's local run. Hosted CI (incl. the security scans and dependency review) will first run when Tuesday opens the PR. Info.

## Other (Info)
- Commit 1 message says "four new building blocks"; the commit adds five primitives (Panel in Card.tsx plus four new files). Literal from the kit's D-TABLE; true if read as "four new files". Reader A's call.
- Comment ratios rounded differently from STATUS by 0.01 (brand.css hover "6.96" vs STATUS 6.95; accent "4.53" vs STATUS 4.52); my recompute gives 6.96 and 4.53, so the comments are right.
- tokens.css comment "both are LOWERED" follows three named colours (#65819a, #7991a6, #55728a); wording only.

## Findings
- **B-1 Minor (merge/deploy condition, not a branch defect).** HP Forma is "Licensed by TypeNetwork to HP" (font name table), no licence terms recorded in repo or reference folder, and the Q1(a) "UAT only, HP-facing held" hold is recorded nowhere a deployer would see it. Before MERGE: record the hold (CLARIFICATIONS entry superseding AD-06, and a line in the deploy runbook or the PR body: "do not deploy main to the hosted UAT until the HP font licence is confirmed"), or keep the branch unmerged until the licence is confirmed. Note that git history keeps the files after any later removal.
- **B-2 Minor.** PageHeader.test.tsx:69 12 px floor guard narrowed to one literal (`text-[11px]`); suggest a later lane assert the eyebrow class set contains no `text-[` size below 12 px. e2e visual-round:356 still guards the floor.
- **B-3 Minor.** `--ds-accent` stripe on `--ds-primary-subtle` (4.12:1, passes 3:1) is not a TOKEN_PAIRS row though both values changed in this lane; add the row in a later lane.
- **B-4 Minor.** Target size after the 15 px body is proven by axe only on the a11y spec's screens; the other routes are unmeasured for target-size. Name it in NOT RUN; an axe sweep over the 53 shot routes is the fix in a later lane.
- Info: no CI on the branch (expected, triggers); signIn scroll normalisation spec-wide; focus-ring pairs covered by value, not by name; commit-1 message count; comment rounding.

No Blocker, no Major.

VERDICT B3058B: GO
