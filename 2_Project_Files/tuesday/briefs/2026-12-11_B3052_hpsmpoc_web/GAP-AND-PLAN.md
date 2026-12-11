# GAP-AND-PLAN: fitting HPSM-POC to the v2.7 "Modular Experience" design

Drafter B3052, 2026-12-11. This document is analysis and a plan only. Nothing has been built or made live. It covers step 1 of Kam's brief in full and plans steps 2 and 3. A later, gated build kit will implement it.

Inputs:
- `DESIGN-STRUCTURE.md` (§ references below point into it).
- `SITE-CENSUS.md` (the site at `3422c69b`).

## 0. The one-paragraph picture

The new file is a successor to the mocks our site was already built from:
- C-224 records the v1.2 HTML.
- `Briefs/2026-11-04_B1272_mock` is the white-side-bar mock.

Our site already carries their main parts:
- the four-group partner rail;
- the same 8-item customer rail;
- the same six customer tabs;
- the page tokens `#f3f7fb`, `#dde9f1` and `#102f45`;
- the same white rail with active `#006da9` on `#e6f4fd`.

v2.7 changes three things:
- **(a) Information architecture.** One flat app becomes three areas:
  - a **Hub** landing;
  - a **Playbook** area (partner learning: Home, My readiness, Learn & practise, Knowledge & support);
  - a **Workspace** area (Home, Customers & opportunities, My work, Modules, Insights & reports; plus the customer view).
  - It adds module cards and a module directory.
- **(b) Look.** HP Forma type, the brighter HP blue `#087cbe` as the primary colour instead of our navy `#1d4f91`, a new page-header pattern (overline, h1, subtitle, actions), 16 px panels and KPI tiles.
- **(c) Positioning.** "HP Security Services: Build the capability. Deliver the service.", the "Assess → Implement → Optimize" spine, and plain-English status and boundary lines.

Kam: "We have the content and functionality, this is the new layout and design." So the plan re-homes our existing pages and content into the v2.7 frame. It adds no functionality the design invents, such as commercial pipeline, proposals, contracts, connectors, Nexus AI or PQC.

## 1. Mapping table: design section/component → ours → content we keep → change needed

Legend:
- **R** = restyle only.
- **M** = move / re-home (route or nav changes).
- **N** = new page or component built from content we already have.
- **X** = do not build (see §3).

### 1.1 Shell and navigation
| v2.7 design (DESIGN-STRUCTURE §) | Our existing | Content we keep | Change |
|---|---|---|---|
| Three areas Hub / Playbook / Workspace (`v23Area`, §2) | One app, two modes partner/customer (`security/mode.ts`) | All routes | **M**: add an area dimension derived from the route (`/hub`, `/playbook…` + readiness/training = Playbook; everything else = Workspace). Extend `mode.ts`; do not add client state. |
| Rail mode box "PARTNER PLAYBOOK / Start simple · Learn as you go", "PARTNER WORKSPACE / Daily work · Specialists on demand", "CUSTOMER SECURITY / Posture, evidence & remediation" (§2, L2252–2253) | Mode line in the drawer only (`SidebarMenu.tsx`); panel tokens `--ds-nav-panel-*` already match `.side-mode` | Mode words | **R+M**: show the mode box at the top of the rail at every width, with per-area wording. |
| Playbook rail: Home · My readiness · Learn & practise · Knowledge & support · Enter Workspace → | GlobalNav groups "Partner workspace" (Readiness, Training) + "Tools and support" (Resources `/playbook`) | `/playbook`, `/assessments`, `/training`, `/coach` | **M**: Playbook rail = Home `/playbook` · My readiness `/assessments` · Learn & practise `/training` · Knowledge & support (`/playbook` modules, `/coach`, `/documents`) · Enter Workspace → `/home`. |
| Workspace rail: Home · Customers & opportunities · My work · Modules · Insights & reports · (Administration) · Go to Playbook | GlobalNav 9–12 flat entries in 4 groups | All partner routes | **M**: Home `/home` · Customers (`/workspace`, `/customers`, `/engagements`) · My work (`/action-plan`) · Modules (new directory) · Insights & reports (`/metrics`, `/metrics/attribution-preview`, role-gated as today) · Admin · Go to Playbook. Keep "Delivery phases" (C-270) as a module card and a page title. Do not delete it. |
| Customer rail (4 groups, 11 items) | `customer-nav.ts`: 2 groups, 8 items (Framework alignment held) | Same 8 | **R**: keep our 8 and the held state. The design's extra groups (Shared actions, Security intelligence preview, Customer service journey) are **X**: no content or phase scope. |
| Accordion rail groups with chevrons (`groupButton` L1243) | Static group labels | — | **R** (optional; see Q6). |
| Top bar: trail `HP SECURITY SERVICES / AREA / PAGE` + bold product name; chips Home / Playbook or Workspace; REVIEW / LOCAL; Partner/Customer segmented switch; role select; customer select; + New customer (§2) | Logo + CustomerPicker + Reset demo + AccountMenu; WorkspaceSwitch sits in the rail | Logo, picker, account, reset | **R+M**: add the two-line title block and the area chips. Move WorkspaceSwitch to a segmented control in the top bar (the design puts it there). Keep AccountMenu (it does the role job) and Reset demo. The "REVIEW / LOCAL" chip → **X** (our PrototypeBanner already says it once; one banner per page, C-27 b). "+ New customer" stays on `/customers` (no new function). |
| In-content breadcrumb `HP Security Services / Workspace / Page` | CustomerShell breadcrumb only | — | **R**: one shared breadcrumb in the page header. |
| Feedback FAB, orange `#e98419` | FeedbackButton `#c05000` (C-43) | — | **Keep ours** (`#e98419` on white is 2.70:1 and fails). |
| Playbook Guide launcher + FAQ chat (L2259) | none | — | **X** in this phase (no curated FAQ content approved; see §3). |
| Sidebar width 252 px, closes ≤860 (§4) | 228 px, drawer below 1024 (pinned by `e2e/shell-sidebar.spec.ts:190`) | — | **R decision**: keep 228/1024 unless Kam wants pixel parity (Q5). The default keeps the a11y-tested drawer. |

### 1.2 Hub
| Design | Ours | Content | Change |
|---|---|---|---|
| Hub landing: brand row, hero "Build the capability. Deliver the service.", two product cards (Playbook / Workspace), method strip 01–03, three explainer cards, footnote (§3.1) | none. After sign-in, Partner → `/home`, others → `/workspace` (`SignInScreen.tsx:36`) | Product name (C-49 / productName test), the 3 phases (`/services` content, `home/phase-flow.ts`) | **N**: `/hub` page in `(app)`, made the post-sign-in landing for all four roles. Product-card copy is rewritten from our own descriptions. No v2.4 "executive walkthrough" banner (X: HP-integration concept). Photos → Q3. |

### 1.3 Playbook area
| Design page | Ours | Content | Change |
|---|---|---|---|
| `v27-pb-home` Welcome to your Playbook: role select, "first three steps" rows, For your role, Need a quick answer? | `/playbook` PlaybookHome (module list, "N of M modules viewed") | playbook package 0.7.3 | **R+N**: a new top section with three numbered step rows (1 My readiness `/assessments`, 2 Learn the service approach `/training`, 3 Practise: the walkthrough or a sample customer). The module list stays below. The persona select → Q4. |
| `v27-pb-readiness` five quick questions | `/assessments` AssessmentsHub (16-question deck readiness, C-14) | readiness package 0.7.0 | **R** only. Our 16 checkbox questions are the approved content (C-14). Do not replace them with the design's five. |
| `v27-pb-learn` Assess → Implement → Optimize segmented lesson | `/training` TrainingScreen + `/services` phases + `home/PhaseFlow` | services / offer content | **R+M**: present the three phases with the segmented control (reuses PhaseFlow content). |
| `v27-pb-knowledge` search + filter FAQ | `/playbook/[moduleId]` ModuleScreen, `/coach`, `/documents` | modules, coach, collateral packs | **R+M**: a Knowledge & support page listing modules and packs, with a search box over module titles. There is no FAQ text (X). |
| `pb-methodology`, `pb-tutorial`, `pb-competency`, `pb-dashboard`, `resources`, `module` | ModuleScreen, WalkthroughPanel, ReadinessResult | as is | **R**: these map onto the pages above; no extra pages. |

### 1.4 Workspace — partner
| Design | Ours | Content | Change |
|---|---|---|---|
| `v27-ws-home`: header, "Continue where you left off" strip, 4 KPI tiles, "Your Workspace" module cards, two follow-up panels | `/home` PartnerDashboard (tiles, pipeline, by-stage, mix, upcoming, next-actions, practice-readiness panels) | partner showcase 0.1.0, `home-next-actions.ts` | **R+M**: re-layout to the v2.7 order. Our existing tiles become the 4-KPI row (our own metrics, not the design's TCV numbers). "Next recommended action" becomes the intro strip. A row of 4 module cards links to our pages. Practice readiness and the action plan become the two bottom panels. |
| `v27-ws-modules`: module directory with search + All/Core/Specialist/Future filter | none | our page list | **N**: a directory of **our built pages only** as module cards (Customers, Engagements, Assessments/Readiness, Delivery phases, Revenue, Action plan, Documents & packs, Coach, Automation metrics, Attribution preview, Customer security view). Filter chips: Core / Tools. **No** Specialist or Future cards (X). |
| Customers & opportunities (`p-opportunities`, `customers`, `customer`) | `/workspace`, `/customers` CustomerManagement, `/engagements` EngagementsList, `/customers/[id]` CustomerShell + OverviewScreen | server mock, customer content | **R**: header pattern, panels and tables. The customer page already has the design's tabs and 8-step journey. Keep them, restyle. "Related commercial opportunities" table → X (no opportunity records). |
| My work (`p-workqueue`, `action`) | `/action-plan` ActionPlanScreen | action plan store | **R** |
| Insights & reports (`v24-intelligence`) | `/metrics`, `/metrics/attribution-preview`, `/customers/[id]/metrics` | metrics mock | **M+R**: the rail label "Insights & reports" points at `/metrics`. The design's intelligence page content → X. |
| `dashboard`, `offers`, `revenue`, `p-packages`, `metrics`, `attribution`, `admin` | `/services*`, `/revenue*`, `/metrics*`, `/admin*` | as is | **R** |
| `p-proposal`, `p-attribution` centre, `p-sales`, `p-contracts`, `p-delivery`, `p-journey`, `p-activity`, `p-assurance`, `p-onboarding`, `v25-*` | none (except revenue model / attribution preview) | — | **X** (new functionality). |

### 1.5 Workspace — customer view
| Design | Ours | Change |
|---|---|---|
| `c-dashboard`: 4 KPI tiles with icon chip + top accent, domain bars, Assessment confidence, priority finding cards (HIGH + "Act:" pills, red left edge), Where to go next, approved actions | `/security/[id]/dashboard` SecurityDashboard (already ported from an earlier version; tokens `--ds-tile-chip-*`, `--ds-edge-customer-high` exist) | **R**: header pattern + panel radius. Check the tile anatomy against the design (24 px/900 value; ours is pinned at 28 px/850 by `html-layout.spec.ts:92`). |
| `c-fleet`, `c-assessments`, `c-findings`, `c-roadmap`, `c-reports`, `c-assurance` | the 6 matching `/security/[id]/*` pages | **R** |
| `c-controls` Framework alignment | held (`built:false`) | stays held (X) |
| `c-actions` My remediation actions, Security intelligence preview, Customer service journey | none | **X** |

### 1.6 Components (design → our primitive)
| Design component (selectors, DESIGN-STRUCTURE §5) | Ours (`src/components/ui/…`) | Change |
|---|---|---|
| Page header `.v27-header`/`.v27-overline` | `ui/PageHeader.tsx` (eyebrow + title + lead) | **R**: overline = AREA / PAGE (caps 11 px), h1 ~31 px, subtitle 14 px, right-aligned actions slot. html-layout T02 values move. |
| Panel `.v27-panel` (radius 16, pad 19) | `ui/Card.tsx` (radius 13 = `--ds-radius-lg`) | **R**: new `--ds-radius-xl:16px`. Cards keep 13. |
| KPI tile `.v27-kpi` / `.metric` | partner `parts.tsx` tiles, security tiles | **R** (one shared `StatTile` in ui/). |
| Module card `.v27-module-card` | none | **N** `ui/ModuleCard.tsx` |
| Step row `.v27-row` + `.v27-step` | `home/PhaseFlow`, readiness parts | **N** `ui/StepRow.tsx` |
| Intro strip `.v27-intro` | `ui/Alert.tsx` (info) | **N** `ui/IntroStrip.tsx` |
| Segmented control `.v27-segments` | `ui/RadioGroup.tsx` | **N** `ui/Segmented.tsx` (a radiogroup or tab semantics) |
| Tag `.v27-tag`, `.future`, `.review` | `ui/Tag.tsx` (status, provenance) | **R**: pill 999, 11 px/700. "future" is not used. |
| Buttons `.v27-btn(.primary)` | `ui/Button.tsx` | **R**: radius 10, primary = HP blue (contrast-lowered, §2). |
| Table `.data-table` | `ui/Table.tsx` (tokens already the mock's) | none |
| Tabs `.tab` | CustomerShell tabs | none or minor |
| Progress `.v27-progress` | `ui/Progress.tsx` | **R** (7 px track) |
| Notice / callout `.v24-callout`, `.v27-note` | `ui/Alert.tsx` | **R**: left-rule variant |
| Hub hero, product cards, method strip | none | **N** in `components/hub/` |

## 2. What we adopt (style, design, positioning)

**Information architecture**
- The three-area model with mode boxes.
- The area-scoped rails.
- The top-bar trail and the area chips.
- The module-card front doors and a module directory (our modules only).
- The Hub landing.
- "Essentials first, depth on demand" ordering on Playbook Home and Workspace Home.

**Page anatomy**
- Overline (AREA / PAGE) → h1 → one-line subtitle → actions.
- In-content breadcrumb.
- Panels and KPI rows.
- A muted boundary line at the foot of each page, folded into the existing PrototypeBanner wording so there stays one banner (C-27 b).

**Type**
HP Forma DJR Office through a self-hosted `@font-face` / `next/font/local`, from the six files in `0_Brain/reference/2026-12-04_hp-fonts/`. The files stay drive-local until Q2 is answered.

The design asks for 23 weights; we have three files, so its weights map onto them:
| Design weights | File | Used for |
|---|---|---|
| 400 | Regular | body |
| 500–690 | Medium | labels, rail items |
| 700–900 | Bold | headings, KPI values, overlines |

- Body moves from our 16 px toward the design's 13.5 px. **Do not go below 14 px body / 12 px minimum** (§2 note).

**Colour**
Primary becomes HP blue: `--brand-primary` `#1d4f91` → `#087cbe`. Our contrast test will hold every pair. Measured contrast:
| Pair | Ratio | Result |
|---|---|---|
| `#087cbe` on white | 4.53:1 | passes |
| `#087cbe` on page `#f3f7fb` | 4.21:1 | fails small text |
| The design's v2.7 `#087fbc` with white text | 4.40:1 | fails |
| Overline `#087cb7` on page | 4.26:1 | fails |
| Muted `#65819a` on white | 4.07:1 | fails |
| Muted `#7991a6` on white | 3.27:1 | fails |

So, in the house style already written at `tokens.css:38-39`:
- Adopt the **hues**, lowered to the nearest pass.
- Primary text and links on the page background: lowered to about `#0874b2` (4.70:1 on `#f3f7fb`, 5.06:1 on white). `#087cbe` can stay as the fill behind white text (4.53:1) and as the nav accent.
- Add a blue-grey muted, about `#55728a` (4.69:1 on `#f3f7fb`, 5.05:1 on white), in place of the design's `#65819a` / `#7991a6`.
- These ratios were computed by this drafter with the WCAG formula. The build seat re-measures them through `contrast.test.ts` and records the final values.
- Keep the status families (they already match).

**Shape**
- Panel radius 16.
- Button and tag pills.
- The soft large shadow (already `--ds-shadow-card`).

**Positioning and voice**
- "HP Security Services" umbrella.
- Hero "Build the capability. Deliver the service."
- Tagline "One security journey. Every device."
- The Assess → Implement → Optimize spine, with the glosses "Find the starting point / Turn findings into protection / Make security recurring".
- Second-person plain English.
- Honest status words on cards ("Available", "Preview", "Held").
- Explicit boundary lines.

All of these are copy for HP to review: nothing goes to HP without Kam's explicit send (project `CLAUDE.md:38`).

## 3. What we cannot or must not adopt (with reason)

| Item in the design | Reason |
|---|---|
| HPSM Policy Builder, Fleet Threat Assessment, WXP Print, HPAM, HPAS connectors and pages (`v24-policy`, `v24-intelligence`, `v24-solutions`, `v24-connectors`, `v24-architecture`, `v24-executive`, `v24-journey`); the module cards Fleet & Device Security, Controls & Compliance, Threat Intelligence, Identity & Documents | **Phase scope: HP-tool integrations are next phase, not built.** Record them in the module directory notes as "next phase", never as cards that open. |
| Nexus AI intelligence (`v24-nexus`), PQC Readiness (`v27-pqc`) | Phase scope and no content. Not HP-tool work here. |
| Playbook Guide chatbot and the 19-answer FAQ (`V27_FAQ` L2172) | No approved content. The FAQ text makes product claims (e.g. HPSM, FTA, HPAM capabilities) that would need provenance (project `CLAUDE.md:43`, "do not invent security policy" `:39`). |
| Commercial pipeline: opportunities, proposal and quote builder, attribution centre, sales dashboard, contracts, delivery queue, journey and approvals, activity, onboarding, release gates (`p-*`, `v25-value`) | New functionality, not "the content and functionality we have". Our revenue model and attribution preview stay as they are. |
| Persona and detail-level personalisation (5 roles × Guided/Standard/Advanced) | Functionality with no backing data. Q4 offers a reduced, static version. |
| Five quick readiness questions | Our 16 deck questions are the approved content (C-14/C-15). |
| Customer-rail extras (Shared actions, Security intelligence preview, Customer service journey); Framework alignment | No content; Framework alignment is held (`built:false`). |
| Stock and AI photos of HP staff and devices (27 embedded webp, L2079/L2118) | Image rights and HP brand approval unknown; HP-facing. See Q3. |
| HP logo hot-linked from wikimedia (L1037) | No external fetches; logo is C-191 / C-208 territory (temporary asset). |
| "REVIEW / LOCAL" chip, "PROPOSED PROGRAMME REVIEW · VERSION 2.5" strings, demo role select on the Hub | Prototype scaffolding. We have PrototypeBanner (C-27 b) and AccountMenu. |
| Orange FAB `#e98419` | Fails contrast (2.70:1). C-43 set `#c05000`. |
| The design's 11–9 px small type and 770 near-duplicate hexes | Accessibility (WCAG AA is gated by `contrast.test.ts`) and maintainability; we keep a token system. |
| `localStorage` hash routing | We have real App Router URLs. Keep them. |

## 4. Build lanes (disjoint by directory)

The lanes run in this order: **A first** (others consume its tokens and primitives), then **B**, then **C ∥ D ∥ E** in parallel. No two lanes write the same file. Any file a lane needs from another is requested through the coordinator, never edited across.

| Lane | Owns (write set) | Work | Tests to update (expected breaks) |
|---|---|---|---|
| **A: Foundation** | `src/styles/`, `src/app/globals.css`, `src/app/layout.tsx`, `src/design/`, `src/components/ui/`, `src/assets/fonts/` (new), `src/app/design-system/`, `src/components/screens/DesignSystemScreen.tsx` | HP Forma via `next/font/local` (supersedes AD-06; needs a CLARIFICATIONS entry); brand primary → HP blue (contrast-lowered); blue-grey muted; `--ds-radius-xl:16`; type-scale nudge; primitives PageHeader (overline/actions), Card/Panel, Tag, Button, Progress, Alert left-rule; new StatTile, ModuleCard, StepRow, IntroStrip, Segmented; design-system page shows them all | `src/design/contrast.test.ts`, `src/components/ui/restyle.contrast.test.ts` (negative controls stay), `ui/{Button,Card,Tag,Progress,PageHeader,Table,States,status-tone,layout}.test*`, `src/app/print-rules.test.ts`, `src/productName.test.tsx` (if the header name moves); e2e `html-layout.spec.ts` T02/T03/T04 values, `mock-rows.spec.ts`, `visual-round.spec.ts` colour values |
| **B: Shell and navigation** | `src/components/shell/`, `src/components/security/` (nav parts + the 7 customer-view screens), `src/app/(app)/layout.tsx`, `src/app/(app)/security/` | Area model in `mode.ts`; Playbook / Workspace / Customer rails + mode boxes; top-bar trail + area chips + segmented Partner/Customer switch; shared breadcrumb; customer-view pages restyled to the panel/header pattern | `shell/GlobalNav.test.ts` (rewritten: per-area lists), `shell/customer-nav.test.ts`, `shell/nav-dead-ends.test.ts`, `shell/AppShell.*.test.tsx` (7), `shell/CustomerShell.*` (7, if the breadcrumb moves), `shell/PrototypeBanner.test.tsx`, `security/Sidebar.mode.test.tsx`, `WorkspaceSwitch.test.tsx`, `security.routes.test.ts`, `security/*.test.tsx` (16); e2e `shell-sidebar.spec.ts`, `visual-round.spec.ts` V1/V2, `header-account.spec.ts`, `nav-dead-ends.spec.ts`, `keyboard.spec.ts`, `security.spec.ts`, `customer-frame-alias.spec.ts` |
| **C: Hub + Playbook area** | `src/components/hub/` (new), `src/app/(app)/hub/` (new), `src/components/playbook/`, `src/components/readiness/`, `src/components/home/`, `src/app/(app)/playbook/`, `src/app/(app)/assessments/`, `src/app/(app)/training/page.tsx` only, `src/app/page.tsx` + `src/components/screens/SignInScreen.tsx` start-page line (**hand-off**: SignInScreen is in `screens/`, which lane E owns, so lane E makes the one-line start-page edit on C's request) | Hub page; Playbook Home three-step section; Learn & practise segmented phases; Knowledge & support page over modules and packs; readiness restyle | `playbook/*.test.tsx` (8), `PlaybookHome.grid.test.tsx`, `readiness/*.test.tsx` (9), `home/PhaseFlow.test.tsx`; e2e `playbook-readiness.spec.ts`, `playbook-snapshot.spec.ts`, `playbook-home-phase-flow.spec.ts`, `playbook-walkthrough.spec.ts`, `smoke.spec.ts` (landing), `logon-*.spec.ts` (post-sign-in target) |
| **D: Workspace partner** | `src/components/partner/`, `src/app/(app)/{home,workspace,action-plan,revenue,services,metrics,admin}/`, new `src/app/(app)/modules/` + `src/components/modules/` | Workspace Home re-layout (intro strip, KPI row, module cards, two panels); Module directory (our pages only); restyle of action plan, services, revenue, metrics, admin | `partner/*.test.tsx` (21, including `PartnerDashboard.layout/tiles/text/words`, `Revenue.restyle`, `ActionPlanScreen.restyle`, `Services.restyle`, `parts.restyle`); e2e `playbook-partner.spec.ts`, `metrics-dashboard.spec.ts`, `attribution-preview.spec.ts`, `playbook-action-plan-live-api.spec.ts` |
| **E: Customer engagement** | `src/components/customer/`, `src/components/screens/` (except DesignSystemScreen → A), `src/components/results/`, `src/components/collateral/`, `src/components/snapshot/`, `src/components/walkthrough/`, `src/app/(app)/customers/`, `src/app/(app)/{engagements,documents,coach}/` | Header/panel restyle of the customer register, the engagement shell pages and the journey screens; no structural change (the tabs and journey already match) | `customer/*.restyle.test.tsx` (6), `customer/*` headings tests, `screens/*` (19), `results/*`, `collateral/ClientPacks.restyle`; e2e `playbook-customer-screens.spec.ts`, `customer-headings-alias.spec.ts`, `states.spec.ts`, `step-previous.spec.ts`, `playbook-print.spec.ts`, `journey.spec.ts` |
| *Untouched* | `src/server/`, `src/api/`, `src/lib/`, `src/content/`, `src/components/{feedback,followup}/`, `infra/`, `api/` | — | must stay green unchanged (the regression control) |

**Gating:**
- Each lane ends with `npm run lint`, `typecheck`, `test` and `test:e2e` all green, plus the lane's before/after screenshot set.
- Lane B must keep every current URL working, as a redirect or the same page. `nav-dead-ends` proves it.
- Nothing is deployed to any HPSM host from these lanes (never-touch-prod). The UAT copy is updated only on Kam's go.

## 5. Verification plan (rendered screenshots, before and after)

1. **Before set (lane 0, no code change).** At `3422c69b`, run `npm run build && npm start` locally. Extend `e2e/screenshots.spec.ts` (it writes files and compares nothing) with a route list covering **every page in SITE-CENSUS §2**:
   - the 56 pages, with sample ids `quollridge` / `sample-b` as the spec already uses;
   - each as Partner, at 1440×900, 1024×800 and 390×844;
   - plus Admin for `/admin*` and `/metrics*`;
   - plus the customer view.
   Store the set under the project's `5_Project_History/` evidence folder, not in git.
2. **Design reference set.** These 65 PNGs already exist, as rendered by this drafter from the v2.7 file:
   - 61 routes at 1440;
   - hub and workspace home at 390;
   - workspace home at 1024.
   They are in `/private/tmp/claude-501/s/061813602735/scratchpad/b3052/shots/`, a session scratch area that is not durable. The build kit should re-render them with the same script, `/private/tmp/claude-501/s/061813602735/scratchpad/b3052/scripts/render.cjs`, or copy them into the evidence folder first.
3. **After set, per lane.** Same routes, roles and viewports. Produce a side-by-side contact sheet per area (Hub, Playbook, Workspace, Customer view), showing before | after | design reference for the mapped row in §1.
4. **Machine checks per lane:**
   - The full Vitest and Playwright suites, with the expected-break list from §4 updated deliberately: each updated assertion cites the design line it now matches.
   - `contrast.test.ts` green, which proves every adopted colour passes AA.
   - axe (`a11y.spec.ts`, `playbook-quality.spec.ts`).
   - `responsive.spec.ts` and `visual-round` U2 (no horizontal scroll at 390/768/1024/1280/1920).
   - `nav-dead-ends` (no URL lost).
5. **Positive and negative controls:**
   - A route that must not change (`/follow-up`, ClientShell) shows a pixel-identical before and after.
   - A planted failing colour (e.g. `#087fbc` with white text) must fail `contrast.test.ts` before the value is lowered.
6. **Font proof:**
   - computed `font-family` resolves to HP Forma DJR Office;
   - `document.fonts` lists the three loaded faces;
   - the network log shows the fonts served from our origin only.
7. **Kam review:** the contact sheets go to Kam. Nothing is HP-facing until Kam sends it.

## 6. Open questions for Kam (each with a recommended default)

1. **Which CLARIFICATIONS file is canonical for C-31+?** The live `CLARIFICATIONS.md` stops at C-30. C-224, C-270, C-312 and others live in `Briefs/2026-11-10_B1451_evidence/analysis-CLARIFICATIONS.md`. *Default:* treat the B1451 file as the record. The HPSM-POC agent adds a C-entry for this restructure (Kam's 2026-12-11 words) and for the font rule, superseding AD-06.
2. **May HP Forma DJR Office files be served by our web app?** That makes them downloadable by any visitor. *Default:* yes, self-hosted from our own origin with `next/font/local`, UAT only. Hold any public or HP-facing deploy until the HP licence is confirmed. If that is a no: keep the system stack with HP Forma first in the list (the design's own approach, L5–7).
3. **Photos on the Hub (27 stock or AI images of HP staff and devices embedded in the design):** may we use them? *Default:* no. Ship the Hub with the icon tiles and no photos until HP or Kam confirms the image rights and brand approval.
4. **Persona and detail-level personalisation:** build it, or not? *Default:* no selector. Show a fixed "Guided" Workspace Home with our four most-used modules and the full list in the directory. This adds no new state or functionality.
5. **Rail geometry:** match the design (252 px, closes at ≤860 px) or keep ours (228 px, drawer below 1024, 59 e2e tests)? *Default:* keep ours. The difference is not visible at 1440 and the drawer is a11y-proven.
6. **Accordion rail groups with chevrons** (design) versus our static group labels: *Default:* static labels. Each v2.7 area rail has 5–7 items, so it needs no accordion.
7. **Hub as the post-sign-in landing** for all roles (today Partner → `/home`, others → `/workspace`)? *Default:* yes. `/hub` becomes the landing, and the old start pages stay one click away (Workspace Home).
8. **Product name and hero copy** ("HP Security Services", "Build the capability. Deliver the service.", "One security journey. Every device."): adopt as written? *Default:* adopt them as draft copy marked for HP review. `productName.test.tsx` moves from "HP Security Services Playbook" to "HP Security Services" (Playbook and Workspace as area names) only if Kam confirms.
9. **Priority against OXPd.** Kam said OXPd stays first. *Default:* lane 0 (the before screenshots) and lane A can be commissioned now. Lanes B–E wait for Kam's answers to Q2, Q3 and Q7 and for OXPd capacity.
10. **The HP style guide** Kam referred to on 2026-12-04 was not found (searched `1_Project_Definition`, `2_Project_Files/HP Docs`, `HP Reporting and Docs`, and the fonts README's earlier search). *Default:* ask Kam to re-share it. Until it arrives: Regular for body, Medium for labels, Bold for headings, as in §2.

DRAFTER B3052: DONE
