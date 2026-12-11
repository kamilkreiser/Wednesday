# VERDICT X488 reader A (B3109): whole commit a624d15c..a8839552, HPSM-POC layout lane A Minors follow-up

Reader A, Opus. Started 01:07:57 AEDT, written after 01:08:57 AEDT (both by `date`). Read only. My only write is this file. No fetch, checkout, test or build. Every gate figure is RELAYED from the seat's STATUS; where marked, I checked it in the lane's `logs/` or `shots/`.

## Subject, re-read by GET (01:08)
- main = `3422c69befe54847bb46d155812a963bc96d3c4e` (unmoved). Branch ref = `a8839552b84fa4fa90bffe25af61d9b08d6302b1`. compare main...a8839552: ahead 3, behind 0, 29 files. PRs with this head (state=all): 0. check-runs on a8839552: total_count 0 (expected: no push trigger outside main).
- Lane clone `head/` at a8839552, parent a624d15c, `status --porcelain` 0 lines. Author and committer `88359143+kamilDatasec@users.noreply.github.com`.

## 1. Diff against the kit; B3058 Minors closed?
`git diff --name-status --no-renames a624d15c a8839552`: exactly the six OWNED files, all M. 18 added lines. No other file. Every hunk is a kit item:

| Minor (B3058) | Kit | At a8839552 | Closed? |
|---|---|---|---|
| A: person name + "Q1" in brand.css | M1 | `web/src/styles/brand.css:24-25` "the HP font files supplied for this project ... supersedes AD-06's system-stack-only rule)" | CLOSED (no "Kam", no "Q1"; AD-06 kept) |
| A: person name in fonts.ts | M2 | `web/src/styles/fonts.ts:2` "the HP font files supplied for this project" | CLOSED (only line 2 changed) |
| A: brand.css:2-4 stale "UNDECIDED / placeholder" | M3 | `brand.css:3-4` "The palette and type follow the v2.7 design (HP blue, HP Forma); whose brand goes on the screens is still open: QA-027, HPSMPOC-21, demo script U6." | CLOSED. Line 2 ("the ONE file to swap when branding is decided") kept, still true; lines 5-7 unchanged. Info. |
| A: on-screen lede stale | M4 | `web/src/components/screens/DesignSystemScreen.tsx:57` new lede + unchanged "Brand values live in one file"; tag "Branding undecided" at :56 kept (Q2 a) | CLOSED |
| A: Sidebar.tsx:78 "teal rule 1.23:1" false | M5 | `web/src/components/shell/Sidebar.tsx:78` "both blue now (#067cbb against #087cbe, 1.01:1)"; comment-only hunk | CLOSED. Recomputed 1.0062. #067cbb is `--ds-nav-focus` (tokens.css:84); rule is `border-[var(--ds-accent)]` (AppShell.tsx:161) = #087cbe. TRUE. |
| B-2: floor guard one literal | M6 | `web/src/components/ui/PageHeader.test.tsx:69-77`, same `it`, same message, `toEqual([])` | CLOSED for the forms named in the kit (px, rem, any variant, `!`, length:/calc/var/clamp). Gap: see Minor A-1. |
| B-3: accent stripe not a row | M7 | `web/src/design/contrast.ts:185` (comment), `:187` (row) | CLOSED. Recomputed 4.1189 vs 3. All 7 product uses re-found by grep at a8839552 (ClientPacks:76, ConversationCoach:96, DocumentGeneration:115, ReadinessRunner:171, CustomerShell:281, QuestionMap:40, :68), each on bg-primary-subtle. |
| A Info: DesignSystemScreen:39 "15 body" | no code | unchanged | accepted as-is |
| A Info: layout.tsx:6 pointer | no code | brand.css:4 keeps QA-027 | as routed |
| B-1 licence, B-4 target size | records / measured | STATUS LIMITS; sweep 0/174 | as routed (records owed before merge) |

Unnamed changes: NONE.

## 2. Comments and message true at the head; repo hygiene
- Every added comment: TRUE (ratios recomputed by WCAG formula above; contrast.ts:185 "whose two colours the v2.7 palette changed" matches B3058-B's base->head values; fonts.ts/brand.css wording true).
- **Minor A-1 (comment slightly overclaims; guard gap):** PageHeader.test.tsx:69-70 says the floor holds "over every arbitrary font size on the eyebrow, under any variant". The regex at :72 `(?:^|:)!?text-\[([^\]]+)\]!?$` is end-anchored, so the Tailwind v4 (`web/package.json:44` `"tailwindcss": "^4"`) font-size-with-line-height form `text-[10px]/5` or `text-[10px]/[1.2]` is not judged and passes. I reproduced the predicate in Python: `text-[10px]` True, `md:text-[10px]` True, `text-[10px]/5` False. Also `text-[var(--x)]` used as a colour would false-red (comment documents this as intended). The e2e floor at `web/e2e/visual-round.spec.ts:356` (computed size < 12) still catches it, so not Major. Fix in a later lane: allow an optional `/...` suffix before `$`.
- Commit message: "Follow-up: the design-foundation review's minor points (comments, the design-system lede, the eyebrow floor guard, the accent stripe contrast row)" plus Co-Authored-By. TRUE: four parts map to M1-M3/M5, M4, M6, M7.
- No HP-facing claim (comments describe the design file and font files).
- Seat ids / B-numbers / `\bKam\b` / Tuesday / Wednesday over 18 added lines and the message: 0 (control: kit file name + "Kam" fires 3). Non-ASCII bytes in added lines: 0 (control "cafe-acute" = 2).
- Info: pre-existing person names on lines this commit does not touch (DesignSystemScreen.tsx:2, contrast.ts:103), as the seat's FOR RECORDS c says.

## 3. Gates relayed from STATUS vs the kit's predictions
| Gate | Predicted | STATUS (relayed) | Checked by me in logs |
|---|---|---|---|
| lint, typecheck | rc 0 | rc 0 | lint-new.log, tc-new.log tails clean (no rc in file; relayed) |
| unit by id | lost 0, added 1, changed 0; 4370/4370 | same | YES: unit-head0.json 4369/4369/306 files, unit-new.json 4370/4370/306; my diff: lost 0, changed 0, added exactly the M7 id |
| CONTRAST_REPORT | 116/116, 0 FAIL | same, row 4.11 | YES: contrast-head0.md 115 PASS, contrast-new.md 116 PASS, 0 FAIL, stripe row 4.11:1 |
| build | rc 0 + bundle line | rc 0, "none of 39 provenance markers" | YES: line in build-new.log and build-after.log |
| e2e five specs | failed 0 | 296 passed | YES: e2e-new.log "296 passed" |
| whole test:e2e | failed 0, 48 skips | 2 + 970 passed, 48 skipped | YES: full-e2e-new.log "48 skipped / 970 passed", journey passed |
| mutants MU1-MU4 | sets as kit | all equal | YES: mu*.json red counts: MU1/MU2 new 1, HEAD0 0; MU3 1/1; MU3b 1/1; MU4 with row 1 (the M7 id), without row 0 (184 tests); controls 0 |
| AFTER shots | 174 = BEFORE, diff 0 | 174/174, diff-keys 0 | YES: both manifests 174 lines, 174 PNG each, diff-keys.txt 0 lines |
| target-size sweep | measure only | 0 violations, 174 pages | YES: target-size.jsonl 0 lines, .pages 174 lines (ruleRan true), .control 1 line; target-size.log 175 passed |

## PR BODY

**Design foundation: HP blue palette, v2.7 page header and panel, new building blocks, HP Forma self-hosted, 15 px body (plus review follow-ups)**

### What changed (three commits)
1. **Design** (46f17784): HP blue palette in `src/styles/brand.css` and `tokens.css` (primary `#0872af`, HP blue lowered for AA; accent `#087cbe`, non-text only; blue-grey muted text); a 16 px panel radius token; 10 px button radius; the v2.7 page header (12 px caps eyebrow at 800, fluid 23-31 px title at 800, 14 px lede); new building blocks `Panel`, `ModuleCard`, `StepRow`, `IntroStrip`, `Segmented`, each shown on `/design-system`; one contrast row (Segmented idle label, 5.01:1); pinned test values updated, each citing its design line.
2. **Type** (a624d15c): HP Forma DJR Office self-hosted through `next/font/local` (`src/styles/fonts.ts`, six files in `src/assets/fonts/`), served from our own origin only (`font-src 'self'`), no download at build or run time; body 16 px -> 15 px; error summary links get a 24 px target; the sign-in test helper returns the window to the top.
3. **Review follow-up** (a8839552): comments made accurate (font provenance wording, brand.css header, the sidebar ring note); the `/design-system` lede now describes the v2.7 palette and type (the "Branding undecided" tag stays: the branding question is still open); the eyebrow's 12 px floor unit guard now covers every arbitrary px/rem size, not one literal; a contrast row for the 4 px accent stripe on a current item's tint (4.11:1, needs 3:1).

### Why
The product owner asked for the site to take the v2.7 layout and design (structure, style, positioning) over our existing content and function. This is the foundation lane: tokens, type and primitives. Later lanes restructure screens. The follow-up commit closes the minor points from the review of the first two.

### Measured (by the build seats, relayed; not re-run for this PR)
- lint, typecheck: rc 0.
- Unit: 4357/4357 at base -> 4369/4369 after commit 2 -> 4370/4370 at head (the one added id is the accent stripe contrast row; no id lost or changed in commit 3).
- Contrast: 114 pairs at base -> 115 -> 116, 0 FAIL.
- Build rc 0; `[check-client-bundle]` finds none of 39 provenance markers.
- e2e: targeted set 296 passed, 0 failed; whole `test:e2e` 2 + 970 passed, 48 skipped (base has the same 48).
- Guard mutants: a 10 px or 0.6875rem eyebrow size now fails the unit guard (the old guard missed both); an accent that drops the stripe below 3:1 fails exactly the new contrast row.
- Font proof (commit 2): HP Forma first at 15 px; all font requests to our own origin, 0 to other hosts.
- Screens: 174 before and 174 after (53 of 56 routes, three viewports, Admin routes as Admin), same keys, same statuses.
- Target size: axe `target-size` over all 174 shot pages as loaded: 0 violations.

### NOT RUN
- CI on hosted runners (this PR's checks are the first; branch pushes trigger nothing).
- Hosted or live-API e2e (the 48 skips); browsers other than Chromium; any HP device.
- Three dynamic routes not shot (no concrete id): `/playbook/[moduleId]/assessments/[assessmentId]`, its `/result`, `/services/offer/[phaseId]`.
- Target size in opened menus, drawers and dialogs (pages swept as loaded only).

### LIMITS
- **HP font licence:** the six HP Forma files carry "Licensed by TypeNetwork to HP" in their name table. **No licence terms are recorded anywhere** (repo or reference material). The fonts are for UAT only until the licence is confirmed. A merge produces a deployable package that contains them; a later removal leaves them in git history.
- **HP style guide not on disk:** the font weights (Regular body, Medium labels, Bold headings) are **provisional**.
- The eyebrow unit guard does not judge the `text-[<n>px]/<lh>` form; the e2e computed-size floor still covers it.

### Not deployed
Nothing is deployed: branch and PR only, no Azure, no hosted environment. A merge to main runs CI only: `.github/workflows/ci.yml:1-3` "Build + test only. No deploy job, no cloud credentials ... deploying it is a runbook step (infra/README.md "After a deploy", step 7: scripts/deploy-from-ci.sh), still not a job here"; triggers `:14-18` (`push` to main, `pull_request`, `workflow_dispatch`). On main, CI keeps `deploy-api-<sha>` and `deploy-web-<sha>` for 7 days (`:136-140`, `:568-572`, `if: github.ref == 'refs/heads/main' && github.event_name != 'pull_request'`). Any deploy is a manual runbook step and is held on the font licence.

## Totals
Blocker 0, Major 0, Minor 1 (A-1 guard regex misses the `/line-height` form; comment overclaims "every"), Info 3 (brand.css:2 kept; pre-existing names on untouched lines; no CI on branch, expected).

VERDICT B3109A: GO
