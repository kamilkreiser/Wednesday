# SITE-CENSUS — HPSM-POC web at `3422c69befe54847bb46d155812a963bc96d3c4e`

Drafter B3052, 2026-12-11. Read-only. Source: GitHub tarball `datasecau/HPSM-POC` at the pinned SHA (5,838,813 B), extracted into
`/private/tmp/claude-501/s/061813602735/scratchpad/b3052/src/datasecau-HPSM-POC-3422c69befe54847bb46d155812a963bc96d3c4e/`. The stale local checkout was not used.
Paths below are relative to `web/` unless they start with `!CODING/` (the live project folder, read only).

**Method:** `find`/`grep`/`cat` over the extracted tree. Counts were made by script, and each one was checked against a positive control. For example, the test counter's total of 365 test files (305 `*.test.ts(x)` plus 60 `e2e/*.spec.ts`) agrees with two independent `find` runs. Half of the fact-gathering was done by a read-only sub-agent and spot-checked: route imports, `GlobalNav.tsx:19-57`, `customer-nav.ts:17-26`, `tokens.css`, `brand.css` and the test counts were all re-read by me.
**NOT tested:** I did not build, run or screenshot the site. That was out of scope for analysis, and no deployed host was contacted. So there are no "before" screenshots yet, and the verification plan in GAP-AND-PLAN makes them step 1.

## 1. Framework and build
- **Stack:** Next.js **16.4.5** App Router, React 19.2.8, TypeScript, **Tailwind 4**, configured CSS-first in `src/app/globals.css` (`@import "tailwindcss"`, an `@theme inline` block at `:10-84`). There is no `tailwind.config.*`; `postcss.config.mjs` loads only `@tailwindcss/postcss`.
- **Tests:** Vitest with jsdom and Testing Library; Playwright 1.63 with `@axe-core/playwright` (`package.json`).
- **Scripts:**
  - `dev`: `next dev -H 127.0.0.1`.
  - `build`: `scripts/build.mjs` wraps `next build` and fails on the Turbopack "tracing of the whole project" warning.
  - `postbuild`: `package-standalone.mjs` then `check-client-bundle.mjs`.
  - `lint`: `--max-warnings=0`.
  - `typecheck`.
  - `test`: Vitest.
  - `test:e2e`: `scripts/e2e.mjs`.
  - `screenshots`: `SCREENSHOTS=1 playwright test e2e/screenshots.spec.ts`.
- **`next.config.ts`:** `output:"standalone"` (App Service runs `node server.js`), `poweredByHeader:false`, no basePath.
- **`AGENTS.md`:** the Next.js block only ("This is NOT the Next.js you know… read `node_modules/next/dist/docs/`"). A build seat must heed it.
- **Playwright projects:** desktop 1440×900 and tablet 820×1180, plus playbook-desktop/mobile, hosted and chooser. Chromium only.

## 2. Routes
**56 pages, 5 layouts, 4 `loading.tsx`, 7 API routes**, plus `error.tsx` and `not-found.tsx`.

### Layouts (shells)
| Layout | Shell |
|---|---|
| `src/app/layout.tsx` | html `lang="en-AU"`, skip link, footer "Prototype · sample data only" |
| `src/app/(app)/layout.tsx:12` | `ApiModeProvider` > **AppShell** (`components/shell/AppShell.tsx`) |
| `src/app/(app)/customers/[customerId]/layout.tsx:9` | **CustomerShell**: tabs + journey rail |
| `src/app/(app)/playbook/layout.tsx:6` | **PlaybookShell**: one column, "N of M modules viewed" |
| `src/app/(client)/layout.tsx:6` | **ClientShell**: no app nav, `max-w-4xl` |

`SecurityFrame` is a component, not a layout. `security.routes.test.ts:53` asserts that there is no layout or loading file under `/security`.

### Pages (URL → component, under `src/components/`)
- **Sign-in and design system**
  - `/` → `screens/SignInScreen` or `screens/UatStartScreen`.
  - `/design-system` → `screens/DesignSystemScreen` (outside the shell).
- **Partner workspace**
  - `/home` → `partner/PartnerDashboard` (start page for the Partner role).
  - `/workspace` → `screens/WorkspaceScreen` (the Customers entry; start page for the other roles, `SignInScreen.tsx:36`).
  - `/action-plan` → `partner/ActionPlanScreen`.
  - `/revenue` → `partner/RevenueCalculator`.
  - `/revenue/results` → `partner/RevenueResults`.
  - `/services` → `partner/ServicesHub`.
  - `/services/implementation` → `partner/ImplementationScreen`.
  - `/services/managed` → `partner/ManagedServiceScreen`.
  - `/services/offer/[phaseId]` → `partner/OfferSheet`.
  - `/training` → `partner/TrainingScreen`.
  - `/engagements` → `customer/EngagementsList`.
  - `/customers` → `customer/CustomerManagement`.
  - `/coach` → `customer/ConversationCoach` (CoachStandalone).
  - `/documents` → `customer/DocumentGeneration` (DocumentsStandalone).
  - `/metrics` → `screens/MetricsDashboardScreen`.
  - `/metrics/attribution-preview` → `screens/AttributionPreviewScreen`.
  - `/admin` → inline `PageHeader` + `Card`.
  - `/admin/feedback` → `feedback/AdminFeedback`.
  - `/admin/feedback/review` → `feedback/FeedbackReview`.
  - `/help` and `/settings` → `shell/PlaceholderScreen`. Neither is in the nav.
- **Readiness**
  - `/assessments` → `readiness/AssessmentsHub`.
  - `/assessments/readiness/[assessmentId]` → `readiness/ReadinessRunner`.
  - `…/result` → `readiness/ReadinessResult`.
- **Customer engagement** (`/customers/[customerId]/…`, in CustomerShell)
  - `(index)` → `screens/OverviewScreen`.
  - `profile` → `ProfileScreen`.
  - `assessment` → `AssessmentScreen`.
  - `results` and `findings` → `ResultsScreen`.
  - `findings/[findingId]` → `customer/FindingDetail`.
  - `recommendation` → `RecommendationScreen`.
  - `roadmap` → `RoadmapScreen`.
  - `narrative` → `NarrativeScreen`.
  - `report` → `ReportScreen`.
  - `next-engagement` → `NextEngagementScreen`.
  - `metrics` → `MetricsScreen`.
  - `tasks` redirects to `tasks/firmware-risk` → `customer/FirmwareTask`.
  - `documents` → `customer/DocumentGeneration`.
  - `coach` → `customer/ConversationCoach`.
- **Playbook**
  - `/playbook` → `playbook/PlaybookHome`.
  - `/playbook/[moduleId]` → `playbook/ModuleScreen`.
  - `/playbook/[moduleId]/assessments/[assessmentId]` → `snapshot/SnapshotRunner`.
  - `…/result` → `snapshot/SnapshotResult`.
- **Customer security view**
  - `/security` → `security/SecurityChooser`.
  - `/security/[customerId]/dashboard` → `SecurityDashboard`.
  - `/security/[customerId]/fleet` → `FleetDevices`.
  - `/security/[customerId]/assessments` → `SecurityAssessments`.
  - `/security/[customerId]/findings` → `SecurityFindings`.
  - `/security/[customerId]/roadmap` → `SecurityRoadmap`.
  - `/security/[customerId]/reports` → `SecurityReports`.
  - `/security/[customerId]/assurance` → `SecurityAssurance`.
- **Client follow-up**
  - `/follow-up` → `followup/ClientFollowUpScreen`.
  - `/follow-up/[token]` → `followup/OpenLink`.

### API routes
- `api/v1/[...path]`: the BFF proxy or mock (GET, POST, PUT, DELETE).
- `api/auth/{signin, callback/microsoft-entra-id, session, signout, uat}`.
- `api/health`.

## 3. Navigation structure
- **Modes:** two, decided by the route (`components/security/mode.ts:2`). `/security…` is **Customer security**; everything else is **Partner workspace**.
- **Roles:** partner, consultant, admin and demo (`lib/session.ts:9-13`). There is no Customer role and no Hub or landing page.
- **Global nav (partner)** (`components/shell/GlobalNav.tsx:19-57`, in order):
  - **Partner workspace**: Home `/home` · Playbook Partner Readiness `/assessments` · Training & playbooks `/training`.
  - **Customer delivery**: Customers `/workspace` · Engagements · Action plan (partner and admin).
  - **Service growth**: Delivery phases `/services` · Revenue.
  - **Tools and support**: Resources `/playbook` · Automation metrics and Attribution (Preview) (consultant, admin, demo) · Admin (admin).
  - The visible count is 9 for Partner, 10 for Consultant and Demo, and 12 for Admin (`GlobalNav.test.ts:11-21`).
  - This is the **v1.1 `MENU_SPEC.partner` structure** of the design file (the design's L1230 has the same four group names).
- **Customer nav** (`components/shell/customer-nav.ts:11-27`):
  - **Security workspace**: Security dashboard, Fleet & devices, Security assessments, Gaps & findings.
  - **Governance and remediation**: Framework alignment (`built:false`, held), Remediation roadmap, Reports & evidence, Continuous assurance.
  - These are the same 8 labels as the design's customer rail L1230.
- **Rail** (`shell/Sidebar.tsx`):
  - From 1024 px it is a sticky white column, 228 px wide, or 64 px collapsed to an icon rail. Below that it is a 245 px drawer with a backdrop.
  - The collapsed state persists in `localStorage` under `hpsm-nav-v1`.
  - `SidebarMenu` shows the mode line, then CustomerNav or GlobalNav, then **WorkspaceSwitch**.
  - WorkspaceSwitch has "Partner view" and "Customer view" buttons with `aria-pressed`. They map `/customers/<id>` ↔ `/security/<id>/dashboard` (`mode.ts:11-20`).
- **Top bar** (`shell/AppShell.tsx:161-185`):
  - A 4 px `--ds-accent` bottom rule.
  - Left: the Menu toggle (`lg:hidden`) and the HpLogo, which links to `/workspace`.
  - Right: CustomerPicker (`shell-flags.ts SHOW_CUSTOMER_PICKER=true`), "Reset demo" and AccountMenu.
  - Below the bar: PrototypeBanner (one per page, C-27 b), then the page, the floating FeedbackButton (`#c05000`, C-43) and the WalkthroughPanel right column.
- **Customer shell:**
  - Breadcrumb "Customers".
  - **Tabs** (`components/customer/tabs.ts:8-17`): Overview · Assessment journey · Findings · Tasks · Documents · Coach. These are identical to the design's customer tabs. Below `sm` they become a `<select>`.
  - A journey rail (`xl:` and up, 226 px) with the steps from `lib/journey.ts:11-20`.

## 4. Tokens, theme, fonts
- **`src/styles/brand.css`** ("the ONE file to swap", placeholder):
  - `--brand-primary #1d4f91`, `-hover #163d71`, `-subtle #e8eff9`, `--brand-accent #0f766e`.
  - `--brand-font-sans` is a **system stack** (`ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, …`), with the comment "no web-font download (AD-06)".
  - `--brand-name` is unused.
- **`src/styles/tokens.css`** (124 lines, light only):
  - The neutrals and the nav already carry an earlier version of this design ("the mock's"). Matches to the new design's `:root` (DESIGN-STRUCTURE §7):
    - `--ds-bg #f3f7fb` = `--page`.
    - `--ds-border #dde9f1` = `--line`.
    - `--ds-fg #102f45` = `--text`.
    - `--ds-nav-accent #087cbe` = `--blue`.
    - `--ds-nav-text-active #006da9` matches the design's active rail item (L117).
    - `--ds-nav-panel-*` matches `.side-mode` (L125).
    - Status families match the design's amber, green and red bg values (`#fff4da`, `#e8f7f0`, `#fff0eb`).
    - `--ds-shadow-card` = `--shadow`.
  - **Differences:**
    - `--ds-primary` → `--brand-primary #1d4f91` (navy). The design's primary is `#087cbe` / `#087fbc`.
    - `--ds-fg-muted #4a5568` and `--ds-fg-subtle #5f6b7a` are grey. The design's muted colours are blue-grey `#7991a6` / `#65819a`.
  - Text pairs are lowered to pass WCAG AA (comment `:38-39`).
  - Scales:
    - Type: rem, 12/14/16/18/20/24/30/36.
    - Spacing: `--ds-space-1..12` on a 4 px base.
    - Radius: 4/8/13/9999.
    - Shadows: 6.
- **`src/app/globals.css`** (198 lines):
  - `@theme inline` maps about 60 `--color-*` names plus the font, radius and shadow tokens into Tailwind utilities.
  - `.sidebar-ring` rules; `.report-paper{max-width:820px}`; `@media print`; `.sev-*`, `.edge-*` and `.tag-*` classes.
  - The comment at `:118` ("The sidebar is navy") is stale.
- **Fonts:** none. No `next/font`, no `@font-face`, no font files (0 hits). `src/app/layout.tsx:5`: "No build-time font download". **HP Forma DJR Office is not used anywhere** (0 files mention "HP Forma", checked against the positive control "customer", which has 453 files).
- **Breakpoints:** Tailwind defaults only. Counts are occurrences / files:
  | Variant | Occurrences | Files |
  |---|---|---|
  | `sm:` | 112 | 48 |
  | `md:` | 72 | 36 |
  | `lg:` | 85 | 17 |
  | `xl:` | 73 | 25 |
  | `2xl:` | 18 | 9 |
  - The rail switch is at `lg` = 1024 px (`Sidebar.tsx:17`).
- **Content width:** `components/ui/layout.ts`:
  - `PAGE_X = "px-4 md:px-6 lg:px-[3.5%]"`.
  - `PAGE_COLUMN = "w-full flex-1 pt-[25px] pb-[45px] …"`.
  - From 1024 px the content takes 93% of the space beside the rail, with **no max-width cap**. This is the same as the design's workspace pages, which are also uncapped.
  - `layout.test.ts:40` forbids `max-w-4xl…7xl` outside an allow-list.
- **Assets:** there is no `public/` folder. The logos are in `src/assets/`: `hp-logo.png` (in use, marked TEMPORARY, C-191), `hp-mark.png`, `hp-mark-keyline.png`, `hp-2ln.png` (unused). The favicon is `src/app/favicon.ico`.
- **Design-system page:** `/design-system` (`screens/DesignSystemScreen`). The project's own design doc is `!CODING/Datasec/HPSM-POC/1_Project_Definition/Design/design-system.md` (cited by `tokens.css:3`).

## 5. Content sources (where page copy lives)
| Source | What |
|---|---|
| `src/content/client/playbook-placeholder.v0.1.0 … v0.7.3.json` (mirrors `content/packages/`) | Playbook modules and questionnaire. `registry.ts:99` `playbookPackage` = **0.7.3**; `:107` `readinessPackage` = **0.7.0**; `:94` `activePackage` = 0.1.0 (snapshot start). |
| `src/content/rulesets/snapshot-policy-aligned.v0.1.0–0.1.5.json` | Snapshot rules, bands, findings |
| `src/content/client/partner-showcase.v0.1.0.json` via `components/partner/content.ts` | Partner dashboard and service copy (`SHOWCASE`) |
| `components/customer/content.ts` (177 lines of TS) | Customer extras, samples, firmware task, coach tip |
| `src/content/walkthrough/steps.ts` (14 steps) | Walkthrough panel |
| `components/collateral/templates/{pre-engagement,during,after-completion}.json` (+ `client/`) | Before / During / After packs |
| Hardcoded TSX strings (4+ words per file, heuristic) | RevenueCalculator 30, DesignSystemScreen 24, PartnerDashboard 19, ActionPlanScreen 16, DocumentGeneration 16, MetricsDashboardScreen 15, ClientFollowUpScreen 15, FindingDetail 15. Nav labels, banners and frame strings are TS constants (GlobalNav, customer-nav, tabs, journey, PrototypeBanner, SecurityFrame). |
| Server mock | `src/server/mock/*` (sample customers, including "Banksia", which is also the design's sample) |

## 6. Tests that pin layout or text (would break on restructure)
**Totals:** 305 unit test files in `src/` and 60 Playwright specs in `e2e/`. There are no snapshot or visual-diff tests (0 `toMatchSnapshot` / `toHaveScreenshot`).

Per directory. Text = getByText / toHaveTextContent / toContainText / role+name; class/geom = toHaveClass / className / toHaveCSS / computed style / boundingBox.

| Directory | Test files | Text asserts | Class/geom asserts | Most affected by |
|---|---|---|---|---|
| src/components/shell | 24 | 123 | 29 | nav restructure |
| src/components/security | 16 | 84 | 12 | nav and customer view |
| src/components/partner | 21 | 211 | 53 | Workspace home and dashboard |
| src/components/customer | 60 | 413 | 41 | customer engagement restyle |
| src/components/screens | 19 | 144 | 10 | journey screens |
| src/components/playbook | 8 | 37 | 6 | Playbook area |
| src/components/readiness | 9 | 73 | 2 | Playbook "My readiness" |
| src/components/snapshot | 11 | 146 | 0 | copy only |
| src/components/ui | 10 | 41 | 26 | primitives restyle |
| src/components/home | 1 | 26 | 4 | phase flow |
| src/components/collateral | 5 | 68 | 10 | — |
| src/components/feedback / followup | 11 / 4 | 118 / 125 | 3 / 0 | FAB only |
| src/app, src/design, src/productName | 4 / 1 / 1 | 7 / 0 / 10 | 1 / 0 / 0 | tokens and fonts |
| e2e (60 specs) | 60 | ≈1,100 (role+name heavy) | ≈130 | everything |

**The pins a restructure WILL break** (file:line):
- **Navigation lists**
  - `src/components/shell/GlobalNav.test.ts:11-21`: the exact ordered labels per role (9/10/10/12).
  - `src/components/shell/customer-nav.test.ts:12-17`: the group labels and 8 entries.
  - `src/components/shell/nav-dead-ends.test.ts:18-41`: every built entry has a page; Help and Settings are absent.
  - `src/components/security/security.routes.test.ts:31,53`: titles; no layout under `/security`.
  - `src/components/security/Sidebar.mode.test.tsx` and `WorkspaceSwitch.test.tsx`: mode words and switch labels.
- **Shell**
  - `src/components/shell/AppShell.sidebar.test.tsx:62-165`: aside names, `lg:hidden` and `no-print` class tokens, toggle z-index.
  - The other AppShell tests: `AppShell.{badge,compact,logoLink,reset,reviewDoor,walkthrough}.test.tsx`.
  - `CustomerShell.*.test.tsx` (7 files), `PrototypeBanner.test.tsx`, `AccountMenu.test.tsx`.
- **Rail geometry and look**
  - `e2e/shell-sidebar.spec.ts:183-1044` (1,323 lines, 59 tests): **rail 228 px** (`:190`), drawer 245 px (`:321`, `:1044`), collapse persistence, focus ring, at 390/768/1024/1280/1440.
  - `e2e/visual-round.spec.ts:79-239`: white menu colours, content 90–95% wide, shared left edge, no horizontal scroll.
- **Page anatomy**
  - `e2e/html-layout.spec.ts:65-134`: page padding 25/45 px (T01), page-head line-height 1.18, eyebrow weight 900 with 1.5 px tracking (T02), stat tile 28 px / 850 (T03), icon chip 34×34 `#e8f6ff`/`#0089ca` (T04), results split 1.82fr/.98fr (T05), table head padding (T06).
  - `e2e/mock-rows.spec.ts`: computed styles.
  - These three specs (html-layout, mock-rows, visual-round) hold 62 hard-coded colour values.
- **Layout classes**
  - `src/components/ui/layout.test.ts:19-45`: the `PAGE_X` string and no cap.
  - `src/components/partner/PartnerDashboard.layout.test.tsx:239-245`: grid class strings.
  - `src/components/playbook/PlaybookHome.grid.test.tsx`.
  - 13 `*.restyle.test.tsx` files pin Tailwind class utilities: ClientPacks; customer ConversationCoach, CustomerManagement, DocumentGeneration, EngagementsList, FirmwareTask, parts; partner ActionPlanScreen, parts, Revenue (25 class checks), Services; ResultsView; AssessmentScreen.
- **Colour and contrast**
  - `src/design/contrast.test.ts` (12 tests): every token pair at WCAG AA.
  - `src/components/ui/restyle.contrast.test.ts:40-78`: eyebrow ≥4.5:1, with negative controls that **assert that the design prototype's pale greys fail**.
- **Name and print**
  - `src/productName.test.tsx:53-81`: the title template "HP Security Services Playbook", header, Playbook cover.
  - `src/app/print-rules.test.ts`.
- **Text-heavy flows** (break only if copy or headings move):
  - `e2e/playbook-partner.spec.ts` (76 text pins).
  - `e2e/playbook-followup.spec.ts` (94).
  - `e2e/playbook-customer-screens.spec.ts` (64).
  - `e2e/playbook-snapshot.spec.ts` (59).
  - `e2e/states.spec.ts` (44).
  - `e2e/keyboard.spec.ts` (30).
- **Screenshot capture:** `e2e/screenshots.spec.ts` writes 16 journey screens (sign-in through report, via `e2e/journey.ts:10-12`) and 8 state screens (`:26-56`). It compares nothing, so it is the existing harness to extend for before/after.

## 7. Project rules and decisions bearing on this work
- **`!CODING/Datasec/HPSM-POC/CLAUDE.md`** (51 lines):
  - `:6` read CLARIFICATIONS at every boot.
  - `:38` "Nothing goes to HP without Kam's explicit send."
  - `:39` do not invent security policy.
  - `:43` every fact needs provenance.
  - It has no UI or design rules, and its Status section (`:46-51`) is stale.
- **`!CODING/Datasec/HPSM-POC/1_Project_Definition/CLARIFICATIONS.md`** (192 lines) holds only C-01 to C-30. Relevant entries:
  - **C-11** (`:41-43`): the quality bar includes "Graphic and UX UI design".
  - **C-12** (`:45-50`): keep everything already built.
  - **C-14/15** (`:58`, `:65`): "the screen mocks are layout only".
  - **C-27 b** (`:134`): one banner per page.
  - **C-30** (`:165-170`): Playbook sections by audience.
- **The fuller decision log** is `!CODING/…/1_Project_Definition/Briefs/2026-11-10_B1451_evidence/analysis-CLARIFICATIONS.md` (5,799 lines, to C-312+). Relevant entries:
  - **C-43** (`:450`): Feedback pill `#c05000`.
  - **C-49** (`:534`): HP branding, but nothing branded until the assets arrive.
  - **C-191** (`:3517`): temporary HP logo.
  - **C-203** (`:3901`): guidelines after the demo.
  - **C-208** (`:4230`): logo circle on logon only.
  - **C-224** (`:4684`, 2026-10-29): "design v1.2 HTML moves the menu to the left column" (HPSMPOC-368…396).
  - **C-270** (`:5278`): keep the label "Delivery phases".
  - **C-272** (`:5295`): focus outline on the current menu item.
  - **C-312** (`:5771`, 2026-11-09): layout improvements "for the next phase… catalogued but not made now" (96 items, 12 tickets).
  - **Caveat:** the main CLARIFICATIONS.md does not carry C-31+. The build seat must confirm which file is canonical.
- **Earlier design mocks on disk:**
  - `!CODING/…/1_Project_Definition/Source_Documents/2026-10-29_hp-feedback-v1-2-design-and-click-through-notes/HP_Security_Services_Playbook_Prototype_v1_2.html`
  - `!CODING/…/1_Project_Definition/Briefs/2026-11-04_B1272_mock/HP_Security_Services_Playbook_blue_and_white_side_bar.html`
  - The new v2.7 file is their successor. The current site already implements v1.2 plus the white side bar.
- **HP style guide: not found.** Searched with `find -E -iregex '.*(style|brand|guideline|identity).*'`:
  - `!CODING/Datasec/HPSM-POC/1_Project_Definition/`: only Datasec docx templates, the user guide's own `Deliverables/2026-10-22_user-guide/STYLE.md`, and the project's `Design/design-system.md`.
  - `!CODING/Datasec/HPSM-POC/2_Project_Files/HP Docs/`: 3 PDFs (SOW, IRS, FATCA).
  - `!CODING/Datasec/HPSM-POC/HP Reporting and Docs/`: one status PDF.
  - The fonts README (`0_Brain/reference/2026-12-04_hp-fonts/README.md`) records the same gap as of 2026-12-04.
