# B2453 ANALYSIS: Paul's MPS developer handover and the Synnex Q1 27 price book

Written by Tuesday s361 at 13:3x from the analyst's returned report. The harness refused the analyst's own Write, so this is a verbatim save of its final message, sections 1 to 8. Commercially sensitive, internal only: there are no raw price figures here, only counts and percentage ranges. Inputs are in `fleet/state/kam_attachments_1202/1316/` (git-ignored).

## 1. BLUF
1. **What Paul sent.** A developer-handover pack, not answers on our form.
   - Three planning documents: MPS-RTM-001 (the requirements trace), MPS-CP-001 (commercial policy and a "Jira decision register") and MPS-CP-002 (the supplier cost model). All three are marked "Not approved for production".
   - Two HTML prototypes: v13.9.1 and a new v14.0.
   - **Our own questions document, returned byte-identical**: SHA-1 `dfd337f7...`, the same as the copy in `briefs/2026-12-02_B2435D_MPS-OPEN-QUESTIONS/`; empty text diff, no comments, no tracked changes. **Paul wrote no answer into it.** His responses to the eight questions are in CP-001 section 1 (repeated in the v14.0 HTML) as **proposed decisions**: "recommendations for review, not approvals" (CP-001 line 6).
   - Beside the zip, the Synnex price book "HP Q1 27 - V1.0a".
2. **Which project: the MPS Commercial Calculator. Tuesday's reading is CONFIRMED; "Security Composer" is refuted.**
   - "Composer" occurs 0 times in the three documents and the two HTML files.
   - CP-001 names MPSCALC-69, -75, -76, -79, -80, -82, -83 and -121: the eight tickets of our questions document.
   - The HTML is titled "HPSC | MPS Quote Builder", the same prototype line as v13.4.1, which the 2026-10-20 gap analysis covered.
3. **The Q1 27 book changes the tier model, and the build cannot import it as written.**
   - Synnex has replaced the three volume tiers (Core 1-9 / Growth 10-19 / Scale 20+) with two: "Scale" and "Scale Plus 40+". There are two BIDs, valid 2026-11-01 to 2027-04-30.
   - The engine hard-codes three tiers and the 10/20 thresholds (`src/MpsCalc.Engine/Calculation/WorkbookRules.cs:11-15`, `QuoteCalculator.cs:249-261`, `Reference/Records.cs:15-20`).
   - The importer finds tiers by header text starting "Core", "Grow" or "Scale" (`src/MpsCalc.Import/Books/SynnexBook.cs:107-109`). Against this book it finds no Core or Growth column and blocks the import (`PRICE COLUMN NOT FOUND`, `PriceBookImporter.cs:321-324`). It fails closed, so nothing is mispriced silently.
   - The catalogue lost 1 of its 30 devices (3GY14A, E62655DN) and 3 option SKUs. 4 new model sheets appear (X451, X476, "New X778", "New X728").
   - The calculator still prices from Q4_26 v1a, whose BID window ended 31 Oct 2026. It stays current only because C-07 says books are "current until they change".
4. **The Care Pack gap is real.**
   - In Q1 27, all 352 care-pack rows in `BID Pricing` have a blank Sell and no BID number.
   - All 309 priced care rows of the `Price List` care block are 0.
   - All 250 numeric model-sheet "HP Care Services" cells are 0, and 62 more are blank.
   - **Hidden risk:** the care-pack import takes "the one price every numeric cell agrees on" (`PriceBookImporter.cs:600-630`). If the tier blocks were fixed and this book imported, every care pack would import at a cost of 0 with no warning, because the zeros all agree. A zero-cost guard is needed before any Q1 27 import.
5. **Every commercial rule in the pack needs Kam's approval, and some reverse his standing rulings.**
   - CP-001 proposes per-category GP targets, approval routing, and executive-only approval of material exceptions. That reverses his 16 Oct "owner self-approval, audited" ruling; CP-001 line 68 itself says "This is a change requiring explicit sign-off".
   - It also proposes retention periods and performance targets.
   - CP-002 adds an outsourced operating model (HP Care Packs, KKTS, Elite, Dynamic Supplies).
   - None of the eight tickets can close on this pack alone.

## 2. Paul's proposals for the eight questions (verbatim from CP-001 section 1)
| Q / ticket | Proposal | Condition | Status |
|---|---|---|---|
| 1 / MPSCALC-69 | "HPSC primary; configurable Datasec, co-brand and partner variants. Datasec intended IP ownership." | "Confirm trading identity, IP and HP brand/font permissions." | Proposed; conflicts with the built Datasec default (20 Oct ruling) |
| 2 / MPSCALC-75 | "Commercial Pricing Owner; Commercial Ops SME; Finance approver; Finance + Ops author golden cases; CTO technical owner." | "Name individuals and sign off expected values." | Roles only, no names |
| 3 / MPSCALC-76 | "Preserve 12% upfront / 10% contract / >10% discount warnings until policy approved." | "Approve category rules, exception limits and delegated authority." | The interim matches 20 Oct |
| 4 / MPSCALC-79 | "Care Packs primary; KKTS staging/install/delivery; Elite alternative break-fix; Dynamic Supplies toner." | "Approve cost sources and actual rates; see CP-002." | Option (a); no rates |
| 5 / MPSCALC-80 | "Technical Pre-Sales owns verified device catalogue; Commercial Ops SKU/pricing." | "Confirm source, thresholds and compatibility." | Owner only; no rules or data |
| 6 / MPSCALC-82 | "No automatic deletion initially; design archiving, restore, hold and retention." | "Confirm privacy/legal periods before production." | Agrees with "keep everything" for now |
| 7 / MPSCALC-83 | "10,000 grouped devices, 2,000 lines, 100 concurrent users proposed." | "CTO validate benchmark and workload." | Numbers proposed |
| 8 / MPSCALC-121 | "This file could not be read. Check that you can open it, then attach it again." | "Approve wording; complete browser test." | Picks the "Suggested" sentence |

## 3. The developer documents against the build (main 52121bed)
- **Exists:**
  - UX-03 dashboard;
  - UX-04 opportunity and fleet screens;
  - UX-06 software section;
  - UX-07 consolidated BOM and reconciliation.
- **Partial:**
  - UX-02: the template store exists; RTM cites ticket "80", which looks wrong.
  - DOC-01.
  - COM-02: care packs import as BOM items, and service is a typed input.
  - DATA-01.
  - GOV-01.
  - SEC-01: Entra sign-in is built; partner tests are not.
  - ERR-01: the fix is built with a test; the wording and a browser test are owed.
- **Missing:**
  - UX-05 configuration and eligibility guidance;
  - INT-01 ERP handoff;
  - PERF-01 performance target.
- **FIN-01 gap:** the only parity proof is against the workbook (`ParityProof.cs`), which is the "equivalent formula comparison" this row rejects.
- **COM-01, to re-check before anything goes to Kam:** the 12/10/10 warnings were not found at main. `ReadinessEvaluator.cs:18` lists them as HELD ("lane V11 builds"), while our questions document says "Default (built)".
- **CP-001:**
  - Category GP table, Target / Review below / Executive below: Hardware 20/15/12, Software 30/25/20, Services 40/30/25, Managed print 25/20/15, Rental 30/25/20, Blended contract 25/20/15.
  - Revenue-weighted blended GP.
  - Explicit treatment of zero sell (the engine gives GP 0%, `QuoteCalculator.cs:486`).
  - Approval routing; approval bound to the revision and policy version.
  - Retention periods and performance targets.
  - All of it needs Kam's approval.
- **CP-002:**
  - The outsourced model and nine price books (PB-01 to PB-09). Only Synnex and HP software exist today.
  - Care Pack cash timing.
  - Effective yields.
  - A cost-completeness gate.
  - A supplier data request.
  - All of it needs Kam's approval.

## 4. v14.0 against v13.9.1 and the build
- The text diff is 39 lines, all additive:
  - title strings change; the static header still says "v13.8";
  - the body font becomes "HP Forma DJR Office";
  - a new "Commercial policy & developer alignment" overlay has five panes: decision register, margin policy, service costing, developer traceability and release readiness. It saves to localStorage and exports JSON.
- None of the overlay is in the product.
- To check: `web/src/proposal/settings.ts:14-15` uses the HP Solutions Centre logo, while our Q1 text says the proposal uses a plain placeholder.

## 5. Synnex Q1 27 v1.0a
- **Structure:** 32 sheets (was 28).
  - Price List: A4 (Scale / Scale Plus 40+ / RRP / Price Update, 215 priced rows), A3 (one "Core / Platinum" tier, 248 rows), Care (309 rows); 801 distinct SKUs.
  - BID Pricing: two blocks.
  - New model sheets: X451, X476, New X778, New X728.
  - The Home sheet holds a named Synnex contact's phone and email: do not copy them.
- **Against the local store** (imported from Q4_26 v1a on 2026-10-01):
  - Devices: 29 of 30 present (3GY14A missing). New Scale vs old Core: 25 lower and 4 higher, range -14.1% to +10.0%, median -4.7%. New Scale vs old Scale: median +9.7%. So most devices get cheaper at 1-9 units and dearer at 20-39 units.
  - Options: 798 of 827 records found; 29 records over 3 SKUs missing (X3D03A, Y7C05A, 35H11A).
  - Supplies: all 159 found; cost per page effectively unchanged.
  - Care packs: unpriced everywhere; 414 distinct care SKUs (was 371).

## 6. Proposed tickets (none created)
| # | Ticket | Needs Kam? |
|---|---|---|
| T1 | Two-tier engine and importer model; rule for when Scale Plus applies | yes |
| T2 | A zero care-pack price counts as missing, never free | no (safety) |
| T3 | Import Q1 27 once T1 and T2 land (catalogue changes, 4 new devices, hosted store) | yes |
| T4 | A price-change report when a new book replaces the active one | no |
| T5 | Cost-completeness state for service lines | yes |
| T6 | Category GP policy and routing (incl. the self-approval reversal) | yes |
| T7 | Verify, then build, the 12/10/10 warnings, or correct the record | no |
| T8 | Explicit zero-sell GP | yes |
| T9 | Epic: supplier books PB-03 to PB-09 | yes |
| T10 | Care-pack coverage and cash timing | yes |
| T11 | Independent golden cases GC-01 to GC-15 | yes |
| T12 | ERP handoff | yes |
| T13 | Configuration and eligibility guidance (UX-05) | no |
| T14 | Comment Paul's proposals onto the eight tickets, marked "proposed, not a ruling" | no |

## 7. Questions for Kam (each with a default)
1. Does Scale Plus (40+) count per tier pool or per deal? Default: per pool.
2. Should care packs be unavailable until Synnex prices them? Default: yes, never at cost 0; keep Q4_26 active until T1 to T3 land.
3. Executive approval and category thresholds in place of owner self-approval? Default: defer.
4. Your mark on Paul's eight. Default: approve Q8 (the Suggested sentence) and Q6 (keep everything for now); defer the other six.
5. Model KKTS, Elite and Dynamic Supplies, and ask Paul for their rate cards? Default: model them yes; send nothing without your approval.

## 8. Not read or not measured
- Jira was not read (fenced credentials).
- The hosted store and site were not read.
- Q4_26 care-pack costs were not compared.
- The fenced folders were not opened.
- BACKLOG was read at the head: 0 hits for "Scale Plus", "Q1 27" and "MPSCALC-79".
- C-185 to C-194 were read by heading, and C-194 in full; none bears on books, tiers or the eight questions.
- v13.9.1 was not compared feature by feature.
- Several RTM rows (UX-01, UX-05 detail, FIN-02, protected audit) were not checked.
- Whether the live proposal shows the HP logo is unmeasured.
