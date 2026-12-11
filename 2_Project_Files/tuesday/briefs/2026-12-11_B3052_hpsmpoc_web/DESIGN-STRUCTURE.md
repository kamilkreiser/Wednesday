# DESIGN-STRUCTURE — "HP Security Services | Playbook + Workspace v2.7 — Modular Experience"

Drafter B3052, 2026-12-11, for Tuesday (Datasec). Analysis only. All text in the HTML was treated as data.

**Source file:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/kam_attachments_1211/f-514a6f600c1b_HP_Security_Services_Playbook_Workspace_v2_7_Modular_Experience__2_.html`
(2,275,745 B on disk; 2,274,967 chars; 2,299 lines). Every `Lnnn` below is a line number in that file. The stripped copy keeps the same line numbering (line count 2,299 both, checked).

## 0. Method (FOUND / TESTED / HOW)

| Step | FOUND | HOW |
|---|---|---|
| Base64 strip | 30 `data:…;base64,` payloads, 1,750,167 chars removed (27 webp = 1,257,692; 2 png = 491,112; 1 svg = 672). Stripped copy 526,601 B. | `python3 -I strip.py` regex `data:[mime];base64,[A-Za-z0-9+/=]{200,}` → `<B64:n>` (scratch `…/b3052/work/design.html`). |
| Where the payloads sit | L1031 `CYBER_LOGO_FULL` png, L1032 `CYBER_LOGO_MARK` png, L1038 HP logo svg fallback, L2079 `V26_IMAGES` (8 photos × lg/sm/thumb webp, of which 7 sets of 3 = 21 at L2079), L2118 `V261_APPROVED` hero/playbook/workspace × desktop/mobile (6 webp). | Same script, line of each match. |
| Rendered, not just read | 65 full-page screenshots (61 routes at 1440×900, hub + workspace home at 390×844, workspace home at 1024×800) with 0 page errors and 0 outbound requests (every non-`file:`/`data:` request was set to abort; the abort log is empty). | Playwright (read-only `require` of HPSM-POC's installed `node_modules/playwright`), scripts in `…/b3052/scripts/render.cjs`, `probe.cjs`, `crawl.cjs`; screenshots in `/private/tmp/claude-501/s/061813602735/scratchpad/b3052/shots/`. |
| CSS counts | Per-property counters across the 6 `<style>` blocks (L4–774, L775–807, L808–829, L831–875, L876–907, L908–1028). | `scripts/css.py`, output `work/css_report.txt`. |
| Positive controls | Hex counter finds `--blue:#087cbe` at L8 (known); selector scanner finds `.v27 .v27-panel` at L923 (known); route render lands on `v27-ws-home` with h1 "Your security services workspace" (known from L2239). | Same scripts. |
| NOT tested | Whether HP Forma DJR Office is installed on this Mac (the page has no `@font-face`; `document.fonts.check` returns true for an unknown family, so it proves nothing). Keyboard/screen-reader behaviour. Print output. Paths reached only through `data-act` handlers (open-customer, open-step) beyond the ones rendered directly. | — |

## 1. What the file is

One self-contained single-page app: an empty `<div id="root">` (L1029) filled by `render()` (L1101) with template strings. It is **layered**: v1.1 base (L1029–1159) then patches that wrap `page()`, `menu()`, `crumb()`, `render()` in turn — v1.5 (L1388–1394), v2.0/2.1 (L1439–1579), v2.2 brand review (L1609–1672), v2.3 hub/Playbook/Workspace split (L1686–1760), v2.4 executive (`<script id="v24-executive-extension">` L1761–1943), v2.5 methodology (L1944–2075), v2.6 image review (L2077–2114), v2.6.1 approved landing photos (L2115–2141), **v2.7 modular Playbook + Workspace (L2142–2298)**. The **effective** design is the v2.7 layer on top of everything else; earlier pages survive as deep pages and as module destinations.

- State: all in `localStorage` (`NAV_STORAGE` L1071, `V27_KEY` L2206); sample data only (seed role `Partner` L1064).
- Routing: in-memory `ui.page` + a hash mirror `#view=<partner|customer>&page=<key>[&op=][&customer=]&area=<hub|playbook|workspace>` (`v2RouteHash` L1525, extended by L1727; restored by `v2ApplyFromLocation` L1579). Not real URLs.
- One external reference: `HP_LOGO_SOURCE='https://upload.wikimedia.org/…/HP_logo_2025.svg'` (L1037) with a local SVG fallback (L1038). No request was made during the render (abort log empty).

## 2. The "modular experience" — navigation model

Three **areas** (`v23Area`, L1689: `hub` | `playbook` | `workspace`), and inside Workspace two **views** (`data.workspace`: `partner` | `customer`):

| Area / view | Entry | Side rail (v2.7, exact order) | Source |
|---|---|---|---|
| **Hub** (landing) | first load, "Home" chip | no side rail, no top bar (both 0×0 at 1440, measured) | `menu()` returns '' for hub L2252; landing L1699–1705 |
| **Playbook** (partner learning) | "Enter Playbook →" | mode box `PARTNER PLAYBOOK / Start simple · Learn as you go`; Home · My readiness · Learn & practise · Knowledge & support · Enter Workspace → | L2252 |
| **Workspace — partner** | "Enter Workspace →" | mode box `PARTNER WORKSPACE / Daily work · Specialists on demand`; Home · Customers & opportunities · My work · Modules · Insights & reports · (Administration, Admin only) · divider · Go to Playbook | L2253 |
| **Workspace — customer** | Partner/Customer segmented switch in top bar | mode box `CUSTOMER SECURITY / Posture, evidence & remediation`; accordion groups SECURITY WORKSPACE (Security dashboard, Fleet & devices, Security assessments, Gaps & findings) · GOVERNANCE & REMEDIATION (Framework alignment, Remediation roadmap, Reports & evidence, Continuous assurance) · SHARED ACTIONS (My remediation actions) · SECURITY INTELLIGENCE (Security intelligence preview) · CUSTOMER SERVICE JOURNEY (Assess · Implement · Optimize) | `MENU_SPEC.customer` L1230 + groups added by later layers (SHARED ACTIONS L1490, SECURITY INTELLIGENCE L1772, CUSTOMER SERVICE JOURNEY L1957); rendered rail captured from `cu_c-dashboard` |

"Modular" means (L2193–2205, L2238, L2247–2249):
- An **11-module catalogue** `V27_MODULES` with `domain` Core (5) / Specialist (5) / Future (1), a `status` string ("Available in demo", "Integration preview", "Solution preview", "Concept only") and a `roles[]` list per persona.
- **Persona** select (5 roles, `V27_ROLES` L2156: Sales / Account manager, Pre-sales consultant, Technical specialist, Partner principal, Service delivery manager) re-orders the featured module cards (`v27FeaturedModules` L2238).
- **Detail level** select (`V27_LEVELS` L2157: Guided / Standard / Advanced) caps featured cards at 4 / 6 / 8 and toggles `.v27-simple-shell` on `.app` (L2262) — progressive disclosure, explicitly "does not grant permissions".
- A **Module directory** page with search + segmented filter All/Core/Specialist/Future (L2248).
- Module card "Open →" routes to an existing deep page (`v27ModuleOpen` L2271); Future → PQC concept page.

Top bar (`.topbar`, L1101 markup; 113 px tall at 1440, measured): hamburger toggle; two-line title block — small caps trail `HP SECURITY SERVICES / <AREA> / <CRUMB>` + bold product name ("HP Security Services Workspace" / "…Playbook"); chips **Home**, **Playbook** or **Workspace →**, amber **REVIEW / LOCAL**; Partner/Customer segmented switch (`.workspace-switch` L60–63); role select; customer select; primary **+ New customer**. Below the top bar each page repeats an in-content breadcrumb `HP Security Services / Workspace / <page>` (rendered on every v27 page; e.g. `ws_v27-ws-home.png`).

Page header pattern (every v2.7 page): overline `AREA / PAGE` (uppercase) → h1 → one-sentence subtitle → right-aligned action button(s) (`v27Header` L2215; `.v27-header` L920–922).

Floating elements: orange **✎ Feedback** pill bottom-right on every page (`.feedback-fab` L9; 109×43 at x=1309); in Playbook only, a **Playbook Guide · PREVIEW** launcher bottom-right (`.v27-guide-launch` L994–995) opening a deterministic FAQ chat panel (`v27GuidePanel` L2259; 19 curated answers `V27_FAQ` L2172–2192; "no model, network call" L2143–2145).

Sidebar behaviour: sticky, collapsible (`toggle-sidebar`/`close-sidebar`, `setSidebar` L1075), state persisted; at ≤860 px navigation auto-closes the rail (`navigate` L1151). Measured rail width 252 px at 1440, 242 px at 1024, overlay/closed at 390.

### Link reachability (crawl)
FOUND: starting from the 4 area homes and following every `data-key` / `data-v27-route` link, **33 distinct pages** are reachable; 11 module cards add the module destinations (v24-policy, v24-solutions, v24-nexus, v27-pqc, assessments). HOW: `crawl.cjs` BFS. NOT tested: pages reached only via `data-act` (e.g. `customer` via open-customer, `p-opportunity` via a row).

## 3. Page / section inventory (in order)

61 route keys rendered (`brand-review` redirects to hub, so 60 distinct pages + hub). Ordered by area, then rail order. "v" = the layer that renders it.

### 3.1 Hub (1 page) — `hub`, v2.3 base L1699–1705 + v2.4 banner + v2.5 strip (L2022–2030) + v2.6.1 photos (L2118–2141)
Sections, top to bottom (screenshot `00-initial.png`, page height 1,667 px at 1440):
1. Brand row: HP mark + "HP Security Services / PLAYBOOK + WORKSPACE"; "Demo role" select right (L1700).
2. Hero card, two columns: overline "PROPOSED PROGRAMME REVIEW · VERSION 2.5" (rendered text; the v2.6.1 replacement at L2133 does not hit it), h1 **"Build the capability. Deliver the service."** (38.9 px / 700, measured), lead paragraph, footer "One security journey. Every device." · "Print and Personal Systems positioning proposed for HP review"; right column full-bleed photo (`.v26-hero-visual`, 687×326).
3. Two product cards side by side ("Choose your experience", L1702–1703): Playbook card (label PARTNER-ONLY · METHODOLOGY, photo, h2, paragraph, keywords "Assess readiness · Learn · Practise · Prepare", **Enter Playbook →** + footnote) and Workspace card (label THE DIGITAL PLATFORM · EXECUTION, keywords "Discover · Assess · Deliver · Measure · Grow", **Enter Workspace →**).
4. Navy gradient banner "VERSION 2.4 FOUNDATION · INTEGRATION CONCEPT — See how HP security products connect to the Workspace." + "Open executive walkthrough →" (v2.4).
5. Method strip "One shared method: Assess → Implement → Optimize" with three numbered tiles 01 ASSESS Find the starting point / 02 IMPLEMENT Turn findings into protection / 03 OPTIMIZE Make security recurring (v2.5).
6. Three explainer cards: Methodology stays separate · Connected by readiness · Clear customer boundary (L1704).
7. Footnote disclaimer (L1705).
Mobile 390: single column, page 2,938 px tall; hero h1 31 px.

### 3.2 Playbook (12 pages)
| key | overline / h1 | sections (h2) | renderer |
|---|---|---|---|
| v27-pb-home | PARTNER PLAYBOOK / GETTING STARTED — Welcome to your Playbook | My role (select + suggested starting point note); Your first three steps (01–03 rows with Start →); For your role; Need a quick answer? | L2221 |
| v27-pb-readiness | PLAYBOOK / MY READINESS — A quick readiness check | Five quick questions (progress bar + selects); Your self-assessment (2 KPIs); What happens next?; Need help? | L2229 |
| v27-pb-learn | PLAYBOOK / LEARN & PRACTISE — Learn the three service phases | Assess → Implement → Optimize segmented lesson; phase detail with numbered focus rows | L2232 |
| v27-pb-knowledge | PLAYBOOK / KNOWLEDGE & SUPPORT — Find a useful answer | search + filter All/Getting started/Products/Delivery; FAQ disclosures | L2235 |
| pb-dashboard | PARTNER PLAYBOOK / OVERVIEW — My Playbook dashboard | learning path; what belongs in Playbook; three phases | L1707 |
| pb-methodology | PLAYBOOK / LEARN THE DELIVERY METHOD — Assess. Implement. Optimize. | v2.5 shared-method view | L2023 → v25SharedMethod |
| pb-tutorial | PLAYBOOK / WORKSPACE TRAINING — How the Workspace works | 6-step training stepper; checkpoints | L1709 |
| pb-competency | PLAYBOOK / PARTNER COMPETENCY — Readiness and competency review | development plan; evidence of competency | L1710 |
| p-readiness | PARTNER ENABLEMENT / READINESS — Partner capability & readiness | 16-point self-assessment; interpretation; next engagement | L1207 |
| p-training | PARTNER ENABLEMENT / LEARNING — Training & delivery playbooks | learning pathway; independent assessment principles; next step | L1208 |
| resources | KNOWLEDGE CENTRE — HP Security Services Playbook | Playbook modules list | L1141 |
| module | KNOWLEDGE CENTRE / MODULE 1 — Module 1: … | module overview | `moduleText` via L1102 |

### 3.3 Workspace — partner (38 pages)
v2.7 front door: **v27-ws-home** (L2239: overline WORKSPACE / MY HOME, h1 "Your security services workspace"; sections: Continue where you left off strip → 4 KPI tiles (Open opportunities, Pipeline TCV, Weighted estimate, Booked) → "Your Workspace" panel with My work + Detail selects and 4/6/8 module cards → two panels "My work & follow-ups", "Need to strengthen your skills?"), **v27-ws-modules** (L2248), **v27-pqc** (L2250, concept only).

Rail destinations and deep pages (h1 as rendered):
- Customers & opportunities → `p-opportunities` Commercial opportunity pipeline; `p-opportunity` Opportunity workspace; `customers` Customers (register of 4 samples); `customer` <customer name> with **tabs Overview · Assessment journey · Findings · Tasks · Documents · Coach** (`.tab` L9/L335; screenshot `ws_customer.png`), 8-step "Engagement progress" list (Profile → Assessment → Score & findings → HP/HPSM recommendation → Roadmap → Narrative → Executive report → Next engagement), Snapshot assessment card 16/16, Related commercial opportunities table.
- My work → `p-workqueue` My action queue; `p-journey` Engagement journey & approvals; `p-activity` Engagement activity; `action` Action plan.
- Modules → the 11 module destinations: `p-opportunities`, `assessments` (Assessments: partner readiness + customer snapshot), `p-workqueue`, `p-proposal` Proposal & quote builder, `p-attribution` Opportunity attribution centre, `v24-intelligence` Fleet security intelligence, `v24-policy` Security controls & framework alignment, `v24-solutions` Scenario-based solution studio, `v24-nexus` Nexus AI · intelligence preview, `v27-pqc`.
- Insights & reports → `v24-intelligence`.
- Administration (Admin) → `admin`.
- Still routable, not on the v2.7 rail: `dashboard` Reseller security services dashboard; `engagements`; `offers` Service offers (3 phases); `revenue` Revenue opportunity model; `metrics` Automation metrics; `attribution` Attribution (preview); `p-packages` Good, Better & Best services; `p-sales`; `p-delivery`; `p-contracts`; `p-onboarding`; `p-assurance` Operational readiness & release gates; `v24-executive` The connected security services opportunity; `v24-journey`; `v24-connectors` Product integration readiness; `v24-architecture` Architecture, roadmap & decisions; `v25-sponsor`, `v25-engagement` (Assess. Implement. Optimize.), `v25-value` Commercial opportunity by service phase.

### 3.4 Workspace — customer view (9 pages)
`c-dashboard` Print & edge security posture (4 KPI tiles with icon + top accent bar; Security domains bar list; Assessment confidence; Priority reviewed findings cards with HIGH + "Act: Immediate/30-day" badges and red left border; Where to go next link list; Approved customer action visibility) · `c-fleet` Print fleet & edge devices · `c-assessments` Assessment overview · `c-findings` Reviewed risks & gap analysis · `c-controls` Security controls & gap mapping · `c-roadmap` Prioritised remediation roadmap (Immediate / 30-day / 60–90-day / Ongoing) · `c-reports` Reports & assessment evidence · `c-assurance` Continuous improvement · `c-actions` Remediation action status. Renderers L1211–1224, L1476.

## 4. Layout grid (measured at 1440×900 unless stated)

| Item | Value | Where |
|---|---|---|
| Shell | `.app{display:flex;min-height:100vh}`; rail + `.main{flex:1}` | L9 |
| Rail | sticky full-height; 252 px rendered (base rule 228 px L9, overridden by the white-rail theme `.app.sidebar-white` L103–189); 242 px at 1024; collapses to 70 px ≤860 and 54 px ≤620 in base rules (L10) but v2.x closes it entirely on navigate ≤860 | L9–10, L1151 |
| Content | `main.content` padding 27 px 30.24 px 36 px; full width of `.main` (1,188 px at 1440) — **no max-width cap** on workspace pages | probe |
| Hub width | `.v23-landing` max-width 1,130 px (L698) → 1,210 px (L869); rendered 1,166 px centred | L698, L869 |
| Grids | `.v27-grid` 2 col, `.four` 4 col, `.three` 3 col, gap 15 px (L925–927); 4-col drops to 2 at ≤1300 px (L1015), 3-col to 2 at ≤820 px (L1016), all to 1 at ≤650 px (L1017); measured 4 cols at 1450, 2 at 1300 and 700, 1 at 620 | L925–927, L1015–1017 |
| Common column templates | `repeat(2,minmax(0,1fr))` ×36, `1fr` ×31, `repeat(3,…)` ×24, `repeat(4,…)` ×12; two-column page splits `minmax(0,1.82fr) minmax(305px,.98fr)` etc. (≈ 65/35) | css_report |
| Breakpoints | 37 distinct `@media` queries. Most used: `max-width:860px` ×5, `620px` ×5, `1150px` ×3, `740px` ×3, `600px` ×3; plus 1450/1300/1250/1230/1200/1120/1100/1080/1070/1050/960/950/820/750/720/710/700/650/460/450/440/430/420/400/390. `prefers-reduced-motion` ×9, `print` ×6. **Effective tiers for the v2.7 pages: >1300 · 1300–861 (2-up) · ≤860 rail closes · ≤820 3-up→2 · ≤650 single column.** | css_report "media queries" |
| Spacing | gap values: 8 px ×33, 12 px ×33, 9 px ×29, 14 px ×23, 10 px ×23, 7 px ×21, 13 px ×16, 15 px ×12, 16 px ×9; panel padding 19 px (`.v27-panel` L923), card padding 18 px (`--v21-card-padding` L542), KPI 13×15 px (L952). No spacing scale; values cluster on a ~4 px rhythm (8/12/16) with odd-pixel drift. | css_report "gap", "padding" |
| Radius | 10 px ×35, 9 px ×32, 12 px ×25, 11 ×17, 8 ×17, 13 ×14, 16 ×8 (panels L923), 999 px pills; hero 19 px (L707) | css_report |
| Shadow | `--shadow: 0 10px 32px rgba(16,50,79,.045)` (L8); `.v27-panel` `0 8px 28px rgba(…)` (L923) — very soft, large blur | L8, L923 |

## 5. Component catalogue

| Component | Selectors | CSS lines | Measured / spec |
|---|---|---|---|
| App shell | `.app`, `.app.sidebar-closed`, `.app.sidebar-white`, `.v27-simple-shell` | L9, L24–25, L103–189, L2262 | flex shell, white rail theme |
| Side rail | `.sidebar`, `.brand`/`.brand-cyber`, `.sidebar-hide`, `.sidebar-bottom`, `.side-info`, `.sidebar-version` | L9–10, L23–40, L103–189 | white bg, 1 px right line; footer info box "Local demonstration" + version line |
| Rail mode box | `.side-mode`, `.side-mode small` | L90–91, L125–126 | 223×57; bg #f1f7fd, border #d8e8f4, 10 px/750 text #1d5b87 |
| Rail item | `.nav-item`, `.nav-item.active`, `.nav-item svg` | L9, L112–119 | 233×39, 12 px/680, radius 9; active bg #e6f4fd, text #006da9, left accent |
| Rail group (accordion) | `.nav-section`, `.nav-accordion-panel`, `groupButton()` | L9, L111, L181–189; JS L1243 | 10 px/850 caps, letter-spacing 1 px, chevron |
| Top bar | `.topbar`, `.top-start`, `.top-title small/b`, `.top-actions`, `.sidebar-toggle` | L9–10, L46–49, L97 | 113 px tall, white .98, bottom line |
| Area/view switch | `.workspace-switch`, `button.active` | L60–63 | segmented pill, active #087cbe fill |
| Page header | `.v27-header`, `.v27-overline`, `.v27 h1`, `.v27-header p`, `.v27-actions` | L913–922 | overline 11 px/800 caps ls 1.05 px #087cb7; h1 31 px/800 ls −0.6 px #10354e; subtitle 14 px #5b7991 |
| Intro strip | `.v27-intro`, `.intro-text`, `.v27-icon` | L938–939, L1017 | gradient #f0f8ff→#fff, radius 16, icon tile + text + primary CTA |
| Panel | `.v27-panel`, `.v27-subhead` | L923–924, L1017 | white, 1 px #dbe8f2, radius 16, pad 19 |
| Card (older pages) | `.card`, `.card.pad`, `.card-title` | L9, L267–271, L558–562 | radius 13–14, pad 18–21, title 14.5 px |
| KPI tile | `.v27-kpi small/strong/span`; older `.metric`, `.metric-icon`, `.metric-label` | L952–955; L9, L279–285, L368–371 | label 11 px/700, value 24 px/900 ls −0.7; customer view adds icon tile + 3 px top accent |
| Module card | `.v27-module-card`, `.v27-module-foot`, `.v27-feature-top` | L982–985 | icon tile 36 px, h3, desc 12 px, foot status + "Open →" |
| Step row | `.v27-row`, `.v27-row-main`, `.v27-step` | L945–951, L947 | bordered row radius 11, numbered 33 px square tile "01" |
| Stepper (engagement) | `.v2-step`, `.done`, `.current`; `.numstep` | L487–491; L9 | current = 1 px inset blue ring |
| Tabs | `.tab`, `.tab.active` | L9, L335 | 11.5 px/760, active 2 px underline #008cc4 |
| Segmented control | `.v27-segments button(.active)` | L958–961 | grey track #f4f8fc, active white + shadow |
| Tag / chip / badge | `.v27-tag`, `.v27-tag.future`, `.v27-tag.review`; `.chip`, `.chip.active`; `v2Badge()`/`v24Badge` (JS) | L935–937; L9, L337; JS L1468, L1830 | pill 999 px, 11 px/700; future = violet #745f91 on #f6f4fb; review = amber #8c6313 on #fff7e7 |
| Buttons | `.v27-btn`, `.v27-btn.primary`; `.btn`, `.btn.primary`, `.btn.soft`, `.text-btn` | L929–934; L9, L86 | primary bg #087fbc / #067dbc white text, radius 10, 12 px/700, pad 10×13 |
| Table | `.data-table th/td`, `tr:hover` | L9, L317–320, L584–587 | th 9.5 px/810 caps ls .85 #617e92 on #f5f9fc; td 11.5 px |
| Notice / callout | `.notice(.green/.amber)`, `.v24-callout(.amber/.green)`, `.v27-note` | L9, L263–265; L790; L986 | tinted bg + border (or 3–4 px left rule) |
| Progress | `.v27-progress span` | L967–968 | 7 px track, #0793c7 fill |
| Modal | `.modal`, `.modal-wrap`, `.modal-header/footer` | L9, L521 | radius 15, max 590 px |
| Feedback FAB | `.feedback-fab` | L9, L95, L693 | orange #e98419 pill |
| Guide launcher + chat | `.v27-guide-launch`, `.v27-chat-msg` | L994–995, L1004 | fixed bottom-right, blue pill "PREVIEW" |
| Hub hero | `.v23-hero`, `.v23-hero:after`, `.v26-hero-visual`, `picture` | L707–711, L838–841, L870–905 | 2-col card radius 19, photo right, `<picture>` desktop/mobile webp |
| Hub product cards | `.v23-product-card`, `.v23-label`, `.v26-card-photo`, `.v23-card-keywords`, `.v23-card-footer` | L715–735, L852–856 | photo 135 px (taller in v2.6.1), label pill, CTA + footnote |
| Method strip | `.v25-landing-strip`, `.v25-mini-phases` | L822 | numbered phase tiles |
| Finding card (customer) | rendered in `customerHome` (L1211) | — | severity pill (HIGH red), "Act:" timing pill, 3 px red left border |

## 6. Type

| | Value | Where |
|---|---|---|
| Family | `--hp-font: "HP Forma DJR Office","HP Forma DJR","HP Forma","Segoe UI",Arial,sans-serif` | L8; repeated literally at L911 (`.v27`) and in export templates L1157, L1159, L1225–1228, L1379 |
| Font files | **none embedded**; no real `@font-face` (the one textual hit is the comment at L5–7: "Its font files are not included") | L5–7 |
| Body | 13.5 px / 19.17 px, 400, #10314a (measured `body`) | probe |
| h1 | hub 38.88 px/700 ls −1.4 (L710 37 px base); v2.7 pages 31 px/800 ls −0.6; customer pages 26 px/790 | probe |
| h2 / h3 | v2.7: 17 px/800, 14 px/800; hub card h2 24 px/700 | probe |
| Small text | 11 px ×113, 10 px ×84, 12 px ×70, 9 px ×18 declarations — the design is **small-type heavy** (most-used size 11 px) | css_report |
| Weights | 23 distinct numeric weights in CSS: 800 ×30, 850 ×24, 750 ×12, 700 ×10, 900 ×7, 830 ×6, 820 ×5, 790 ×4, 680 ×3 … 400 ×2 | css_report |
| Caps labels | overlines/eyebrows uppercase 10–11 px, weight 800–900, letter-spacing 1–1.5 px (`.eyebrow` L9, L248; `.v27-overline` L913) | — |

Consequence for us: the HP Forma DJR Office files we hold are Regular / Medium / Bold (+ italics) only (`0_Brain/reference/2026-12-04_hp-fonts/`). The design's 680–900 weights cannot be honoured by those files; they will render as Bold (700) or synthetic bold. Recorded in GAP-AND-PLAN.

## 7. Colour

FOUND: 946 hex uses / **770 distinct hex values** + 25 `rgb(a)` in the CSS blocks; only 53 `var(--…)` uses. Hue family of the hex uses: blue 646, neutral 224, red/orange 29, amber 27, green 20. HOW: `css.py` + family classifier on max/min channel. So the palette is a soft blue-grey family expressed as hundreds of near-duplicates; the tokens below are the stable core.

### 7.1 Declared tokens
| Token | Value | Line | Role |
|---|---|---|---|
| `--navy` | #0a2940 | L8 | old dark rail bg (pre-white rail), deep text |
| `--navy2` | #123a57 | L8 | secondary deep |
| `--blue` | #087cbe | L8 | primary brand blue (9 uses literal + 4 var) |
| `--blue2` | #049bd7 | L8 | bright accent / progress |
| `--ice` | #eaf6fd | L8 | selected/hover tint |
| `--page` | #f3f7fb | L8 | page background (body measured rgb(243,247,251)) |
| `--white` | #fff | L8 | surfaces (#fff ×71, the most used literal) |
| `--line` | #dde9f1 | L8 | borders (most-used var, ×14) |
| `--text` | #102f45 | L8 | body text |
| `--muted` | #7991a6 | L8 | secondary text |
| `--amber` / `--amberbg` | #b47818 / #fff4da | L8 | warning, "REVIEW / LOCAL", draft |
| `--green` / `--greenbg` | #138568 / #e8f7f0 | L8 | success, customer-view notice |
| `--red` / `--redbg` | #c6534a / #fff0eb | L8 | HIGH severity |
| `--shadow` | 0 10px 32px rgba(16,50,79,.045) | L8 | elevation |
| `--v21-gap` / `--v21-card-padding` | 14px / 18px | L542 | |
| `--v23blue` / `--v23ink` / `--v23border` | #087fbd / #12354c / #d7e5ef | L692 | |
| `--v24-blue` `--v24-deep` `--v24-muted` `--v24-border` `--v24-mist` `--v24-surface` | #067fb8 #082f4a #66839a #dae7f1 #edf7fc #f5f9fc | L777 | |
| `--v25-blue` `--v25-soft` `--v25-line` `--v25-navy` `--v25-muted` | #087db9 #eef7fc #dbe8f1 #0b2d43 #69869c | L811 | |
| `--v27-blue` `--v27-ink` `--v27-muted` `--v27-line` `--v27-soft` | #087fbc #102f48 #65819a #dbe8f2 #f1f7fc | L910 | |

Each version re-declares the same five roles with ±2 hex steps (blue #087cbe/#087fbd/#067fb8/#087db9/#087fbc; ink #102f45/#12354c/#082f4a/#0b2d43/#102f48).

### 7.2 Other recurring literals (count, first uses)
#087cbe ×9 (L8, `.workspace-switch button.active` L62, `.text-btn` L86) · #dce8f1 ×8 (L134, L214, `.v15-panel` L293) · #006da9 ×4 (active rail item L117–129) · #10354e ×4 (`.v27 h1/h2/h3` L914–916) · #e98419 (feedback FAB L9) · #f6f4fb/#745f91 (Future tag L936) · #fff7e7/#8c6313 (review tag L937). Full list: `work/css_report.txt`.

## 8. Positioning and voice

- **Product framing:** "HP Security Services" as the umbrella; two named experiences, **Playbook** ("partner-only · methodology": readiness, learning, practice) and **Workspace** ("the digital platform · execution": customers, assessments, proposals, delivery, revenue) (L1701–1703). Hero claim: "Build the capability. Deliver the service." Tagline: "One security journey. Every device." Positioned as "Print and Personal Systems positioning proposed for HP review" (L1701).
- **One method everywhere:** "Assess → Implement → Optimize" with the plain-English glosses "Find the starting point / Turn findings into protection / Make security recurring" (hub strip; `pb-methodology`; FAQ `phases` L2175). Commercial tiers "Good / Better / Best" are kept distinct from the lifecycle (FAQ `packages` L2186).
- **Audiences:** five partner personas (L2156) each with a starting-point line (`V27_LEARNING` L2165–2171, e.g. Sales: "Discover and qualify"; Engineer: "Validate before implementing"); a separate **customer** view with its own vocabulary (posture, evidence, remediation, "consultant-reviewed gaps").
- **Voice:** short, plain-English, second person ("Welcome to your Playbook", "Find your next task…", "You do not need to learn every module to get started"); "essentials first, depth on demand" ("Start simple · Learn as you go", "Daily work · Specialists on demand").
- **Honesty register (pervasive):** every page ends with a muted boundary line (e.g. "Local prototype · No live connectors, customer tenant authentication, AI analysis or device remediation."); status words on modules ("Available in demo", "Integration preview", "Concept only"); "Self-assessed readiness does not confirm accreditation…"; "Detail level does not grant permissions"; "Forecast, not bookings"; "Can I say a customer is ISO 27001 compliant? — No." (FAQ L2184).
- **HP portfolio named in the design** (all marked preview/concept in the file itself): HP Security Manager (HPSM) and an "HPSM Policy Builder", Fleet Threat Assessment (FTA), WXP Print, HP Authentication Manager (HPAM), HP Authentication Suite (HPAS), Nexus AI, PQC (V27_FAQ L2177–2188, V27_MODULES L2199–2204, v24 pages L1761–1943).
