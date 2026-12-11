# VERDICT X488 reader B (B3109, adversarial), HPSM-POC commit a624d15c..a8839552

Written by `date` 01:09:51 AEDT Sat 2026-12-12. Read only: lane clone `head/` (`git --no-optional-locks` diff/show/grep/rev-parse/log/ls-tree), lane `logs/`, `shots/`, `_quarantine/` listing, `gh api -X GET` under HPSM-POC's GH_CONFIG_DIR (by path), the kit B3107A, the seat STATUS (READY a8839552), the B3058 verdicts, the HP fonts reference folder. No test or build run by me: every gate figure below is RELAYED from STATUS unless marked CHECKED.

## Subject, re-read by GET (01:08:35 AEDT)
- main = 3422c69befe54847bb46d155812a963bc96d3c4e (unmoved). origin branch = a8839552b84fa4fa90bffe25af61d9b08d6302b1 = lane HEAD. Compare: ahead 3, behind 0, 29 files. PRs with this head (state=all): 0.
- The commit: 6 files, +18/-8: brand.css, fonts.ts, DesignSystemScreen.tsx, Sidebar.tsx, PageHeader.test.tsx, contrast.ts (= kit OWNED PATHS).

## 1. Fonts
- **Own origin only: HOLDS, unchanged by this commit.** The commit touches no font file, no fonts.ts code (only comment line 2), no proxy.ts, next.config.ts, package*.json, workflow or infra file. At a8839552: fonts.ts:7-18 `next/font/local` over six `../assets/fonts/*.ttf`; proxy.ts:99 `"font-src 'self'"`. Nothing here widens where the files can reach.
- **Licence position as recorded: still NONE.** `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-12-04_hp-fonts/README.md` records only Kam's words ("Any HP project should use these as a default...") and that the HP style guide is unfound; no licence terms. In the repo at a8839552: `git grep -i 'typenetwork|font licen'` hits only the Source Sans 3 OFL files under api/.../Reporting/Fonts/ (positive control: those files show the repo DOES record licences for a font it ships); nothing for HP Forma, no CLARIFICATIONS entry, README.md:172 AD-06 unchanged. B3058's B-1 stands as a merge/deploy condition (STATUS LIMITS carries it).
- Info (new nuance): M1/M2 replace "Kam-supplied" with "the HP font files supplied for this project". Correct per the no-person-names rule, but the repo now records no provenance at all for the six files (contrast: api/.../Fonts/PROVENANCE.md for Source Sans 3). Suggest the owed CLARIFICATIONS entry also carries the provenance (source, date, sha256), so the repo does not depend on Tuesday's kits for it.

## 2. Contrast and accessibility
- New text/background pairs in this commit: NONE. M4 changes only the lede string on /design-system; same PageHeader lead classes, same pairs. M1-M3, M5 are comments; M6 is a test.
- M7 row CHECKED by my recompute (WCAG formula): #087cbe on #eaf6fd = 4.119 (non-text, needs 3). M5 comment CHECKED: #067cbb vs #087cbe = 1.006 (tokens.css:84 nav-focus #067cbb, brand.css:22 accent #087cbe), so "1.01:1" is true.
- Stripe uses re-grepped at a8839552: all 7 listed are `shadow-[inset_4px_0_0_var(--ds-accent)]` with `bg-primary-subtle` in the SAME active-state branch; the hover variants (`hover:bg-surface-sunken`) sit only in the inactive branch (DocumentGeneration:115, ReadinessRunner:171, CustomerShell:281), so the stripe is never drawn on another fill. Other `--ds-accent` uses (AppShell:161, PackView:60, ReportScreen:66, CustomerShell:235, QuestionBlock:53, DocumentGeneration:172) are on surface, covered by contrast.ts:75. Gap closed.
- Focus rings: none added or changed by this commit.
- Target-size sweep (RELAYED, files CHECKED): target-size.jsonl 0 lines, .pages 174 lines with ruleRan true, .control {"violations":2}. Its limits: loaded state only (no opened menus, drawers, dialogs, no error states), Chromium only, 3 NOT SHOT routes, 6 of the 174 pages are 404s. **Changed control in the gap: none in THIS commit** (it changes no control). Branch-level, for the record: ErrorSummary.tsx:20 links (X467, min-h-6) render only after a failed submit, so the loaded-state sweep never sees them; they are covered instead by the a11y spec R2/R3 (RELAYED in B3058). Info.

## 3. Behaviour beyond look
- Routes, data, auth, API, proxy, config: NO change (file list).
- Changed expected values: NONE. Removed assertions: ONE, PageHeader.test.tsx (HEAD0) :69 `expect(cls(eyebrow), ...).not.toContain("text-[11px]")`, replaced in the same `it` by the `belowFloor` guard :69-77 with the same message. It is a STRICT superset of the old guard: `cls` (:7) splits className on whitespace, the old check was exact-element, and the new regex matches exact `text-[11px]` (MU3b red under both guards, CHECKED in logs). No skip/only/fixme/timeout added (diff grep: the 2 hits are "system-stack-only" in a comment).
- One new test id (contrast row), relayed 4369 -> 4370, lost 0, changed 0.
- Info, guard blind spots (old guard had them too; e2e visual-round:356 computed floor still covers rendered size): `text-[10px]/4` (line-height modifier: the regex needs `]` at end of class), Tailwind v4 `text-(length:--x)`, and `[font-size:10px]` pass the unit guard.
- On-screen text: M4 lede. Not pinned by any spec: `git grep -i 'placeholder theme|Neutral, professional'` over web/ at a8839552 = 0, positive control at a624d15c = 2 (DesignSystemScreen.tsx, brand.css).

## 4. Mutant table and check-runs
- CHECKED each mutant JSON in `logs/`: mu0 new/head0b 0/11; MU1 new 1 red (floor guard message) / HEAD0 0; MU2 new 1 / HEAD0 0; MU3 new 1 / HEAD0 1 (both via the text-xs presence check at :66, not the floor line); MU3b new 1 / HEAD0 1 (floor lines); MU4 ctl 0/185, with M7 row 1/185 (the Accent stripe id, 2.892 < 3), without M7 row 0/184. Every red is the one named id. The quarantined 0-test runs are in `_quarantine/` as STATUS says.
- Fix reverted: MU1/MU2 pass under HEAD0's guard and MU4 passes with the M7 row removed, so both product fixes (M6, M7) are shown necessary. MU3 alone does NOT exercise either floor line (the text-xs check fires first); MU3b does. M1-M5 are comments/text, no mutant applies.
- Check-runs by GET: commits/a8839552/check-runs total_count 0; combined status pending, 0 statuses; actions runs for the branch 0. Positive control: main 3422c69b has 30 check-runs. Expected: ci.yml triggers push-to-main, pull_request, workflow_dispatch only (RELAYED from kit, cited ci.yml:14-18); no CI has run on any of the three branch commits. Hosted CI first runs when the PR opens. Info.

## Findings
- B-1 (carried from B3058) Minor, merge/deploy condition: HP Forma licence terms recorded nowhere; the UAT-only hold lives only in Tuesday's kits. Unchanged by this commit, not widened.
- Info: provenance of the font files now absent from the repo (fold into the owed CLARIFICATIONS entry).
- Info: M6 guard blind spots (`/lh` modifier, `text-(...)`, `[font-size:...]`), shared with the old guard; e2e floor still guards.
- Info: MU3 reds via the text-xs check, not the floor; MU3b is the real floor control.
- Info: no CI on the branch (expected by triggers).
- B3058 B-2 CLOSED (PageHeader.test.tsx:69-77), B-3 CLOSED (contrast.ts:185,:187; 116/116 relayed), B-4 MEASURED for loaded state (0 of 174).

No Blocker, no Major.

VERDICT B3109B: GO
