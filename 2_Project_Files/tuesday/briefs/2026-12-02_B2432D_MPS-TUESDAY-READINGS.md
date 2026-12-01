READINGS B2432D: 5 owed, 4 Tuesday's, 1 Kam's

# B2432 lane D: MPS Commercial Calculator, the readings Tuesday has owed since 2026-11-19 (read-only analysis, no seat, no kit)

Drafted for Tuesday s359 under commission `2026-12-02_B2432_OXPD-OL1-OL5-OL12-AND-MPS-READINGS_COMMISSION.md` (read whole) and `DRAFTER_RULES.md` (read whole). Clocks by `date`: first `Wed  2 Dec 2026 09:33:55 AEDT`, last read before writing `09:36:56 AEDT`. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s359/d2432D/` (`t.json` 15 tickets with all comments, `t253.json`, `new.json` the 19 MPSCALC keys created since 11-19, `tree.txt` main's 823 paths, raw `docs_ENGINE.md`, `PurchaseInput.cs`, `PurchaseCalculator.cs`, `QuoteEvents.cs`, `Dtos.cs` at main). Nothing written to any project, repository, tracker, board or mail; no card read or listed. Marks: MEASURED (printed by this drafter), RELAYED (read in another file, not re-run).

**Pickup pointer note:** the commission names `NEXT-PICKUP-TUESDAY.md` line 1575. At 09:33:55 `awk NR==1575` printed the OWED line; at 09:36:56 `grep -n -F 'OWED BY TUESDAY (mine to rule or to do)'` printed 1576. The file grew by one line above it between the two reads (a live writer); the text is the same.

**Source of state:** MPS main `10b7bbdcec0f0da1b9cb5754902a5f0f90ca0596` (PR 233, 2026-11-30T08:46:59Z), open PRs 0 (`gh api -X GET`, project `GH_CONFIG_DIR`; control: the 30 newest PRs listed, 233 to 204). Jira by GET through a copy of the s293 `jira_fetch.py` (token read by name in-process, never printed).

## 1. BLUF

The pickup line lists seven things. **Two are closed at source and are no longer owed:**
- **MPSCALC-314: DONE.** Built by kit B1790 (seat M169) as MPS #223 (merged 2026-11-20T08:34:00Z) plus cells by kit B1901 (M174) as MPS #227 (MPSCALC-429, merged 2026-11-22T07:27:34Z); Jira MPSCALC-314 reads **Done**, comment 41422 (2026-11-20): "AUTOSAVE_MIN_GAP_MS (10 seconds) beside AUTOSAVE_QUIET_MS"; CLARIFICATIONS C-189 and C-192 record both landings. The pickup line's "draft its kit when an MPS slot is free" is stale.
- **MPSCALC-195's accepted sentence: CLOSED BY KAM.** Jira MPSCALC-195 reads **Done**, comment 41508 (2026-11-26): "the product owner ruled on 2026-11-26 that the engine-target sentence is dropped ... option b, Drop it ... Close MPSCALC-195's sentence part as not needed". Nothing to re-draft or card.

**Five are still owed** (none recorded anywhere since 11-19: the 12-01 sweep's scan of the notes reads 0 for "Approved-to-Issued" and for the C-116 reading, RELAYED from `2026-12-01_SWEEP-0450`:110; MPSCALC-360 has 0 comments, MEASURED):

| # | Item | State at source | Whose | Recommended |
|---|---|---|---|---|
| R1 | MPSCALC-360 usageOnly reading | not confirmed; Backlog, 0 comments | **Tuesday's** | confirm reading (a), section 2 |
| R2 | Lane 4 M1a: when Approved becomes Issued (MPSCALC-237) | not read; Backlog, 0 comments; main has no Issued status | **Tuesday's** | (a) a non-draft proposal-generated event |
| R3 | Lane 4 M1b: C-116 narrow or wide | not read | **Tuesday's** if wide (the stricter one); narrowing it is Kam's | (b) wide: one names card, build on a branch meanwhile |
| R4 | Ticket the V4 Api halves | not done: 0 of 19 MPSCALC keys created since 11-19 carry it | **Tuesday's** (a records seat; no ruling) | commission it now; fold the names into R3's card |
| R5 | Open-questions sheet + MPSCALC-121's sentence -> one document, one card | not sent; the 11-12 mark line still unticked | **Kam's** (customer words, brand, policy, outside data) | one document, 8 questions, one card |

Rule that sorts them (`0_Brain/learnings/2026-10-27_design-changes-inside-a-ruling-are-mine.md`:14-15): "does the new design still deliver the outcome he ruled, with no new signature-class element (production, money, external comms to a human, anything irreversible, a credential handled)? If yes: decide, act, and post one panel line" / "If the redesign changes the OUTCOME he chose, or adds a signature-class element, it is a new decision: card it with options".

## 2. R1: MPSCALC-360, usageOnly (a worked reading)

**Question.** Under D-06 a, what exactly does a usage-only purchase line count, so the engine can add it as a quantity rule?

**Evidence.**
- Ticket (Jira GET, MEASURED): "under the single deal-level calculation (ruling D-06 a) usage-only lines carry volume only. Tier 1 (number-affecting). The reading needs the coordinator's confirmation before any build." Acceptance: "The reading is confirmed in writing; usage-only lines carry volume only into the one deal calculation; a register row and a red-first test exist; the three rules of MPS #137 are unchanged."
- MPSCALC-253 (Done) Detail: "Reading to confirm with the coordinator: under D-06 a, usageOnly lines carry volume only, into the single deal-level calculation."
- D-06 a, `CLARIFICATIONS.md:674`: "a) keep one deal-level calculation (K-09) fed by group volumes, keep book-derived costs, no unassigned pool"; Lets: "T-V4-3 and T-V4-2's usageOnly rule feed one deal-level calculation."
- Engine at main (`docs/ENGINE.md`, MEASURED): X-25 (:152) deal monthly pages = sum of quantity x estimate over "the non-optional, non-credit device lines", devices = sum of their quantity; X-27 (:154) shortfall "per line, per device"; X-28 (:155) deal supplies profit; X-38 (:165) the fee reads N on a group and the device quantity off a group; X-40 (:167) "`usageOnly` is not a member, so it is an unknown rule today" (it is refused as `INVALID QUANTITY RULE`, the quote prices nothing). `ComponentQuantityRule` (`PurchaseInput.cs:40-50`) holds PerDevice, FixedPerGroup, Manual, PerSite; PerSite was appended "so stored numbers keep their meaning" and is engine only (X-45 :172).
- Ordering condition (RELAYED, sheet :206-220): 361 Done; 359's engine half landed (#155). Measured today: 360 Backlog.

**Options.**
- (a) **Volume only, per device.** A new fifth member `UsageOnly`, appended. Its quantity extends like PerDevice (N x typed on a group, as typed off a group; a stated X-34 fleet total counts once). It counts in X-25 pages AND devices, X-26, X-27 shortfall and X-28; it counts **0** in line cost, margin and sell, section and purchase totals, rebate base (X-11), tier pool (R-03), the quote's device count, and the X-38 device quantity off a group (on a group the fee still reads N). Only on a device line; on any other item it is the existing `INVALID QUANTITY RULE` (no new message). Engine only, as X-45 was: the Api does not spell it (that is MPSCALC-358's spelling, the product owner's word).
- (b) As (a) but counted as typed (Manual-style), never x N.
- (c) Volume plus devices everywhere (tier pool and fee too).
- (d) Hold.

**Worked examples** (illustrative inputs; no price or figure from any book):
- *E1, a section that is not a group:* line 1 device A, qty 2, PerDevice, mono 1,000 pages/device/month; line 2 device B, qty 3, UsageOnly, mono 500. Today: line 2 is `INVALID QUANTITY RULE`, nothing prices. Under (a): X-25 deal pages = 2 x 1,000 + 3 x 500 = 3,500 a month, devices 5; X-27 forms a shortfall for both lines per device x qty; upfront purchase total, cost and tier pool read line 1 only (pool 2, not 5); X-38 fee (if stated) x 2. Under (c): pool 5 and fee x 5, so line 1's tier price and the fee can move: a price change the ruling never named.
- *E2, a group of N = 4:* line C, qty 1, PerDevice, mono 800; line D, qty 1, UsageOnly, mono 300. Under (a): pages = 4 x 800 + 4 x 300 = 4,400, devices 8; hardware = C x 4 only; fee = fee x 4 (N). Under (b): pages = 3,200 + 300 = 3,500, devices 5. (a) keeps X-35's "a component is per device unless its line states another rule"; a seller who means one total uses the existing X-34 fleet-total basis on line D (300 counted once) under (a) too, so (b) adds nothing (a) lacks.

**Recommended: (a).** It is the ticket's own words ("volume only, into the one deal calculation"), it changes no stored quote (a new appended member; a quote without it calculates byte for byte as before, the X-40/X-45 pattern), adds no word, and keeps the three #137 rules unchanged. **Cost:** an S-M engine lane, G1 (tier 1); a red-first row per counted figure (pages, devices, shortfall) and per zero figure (cost, sell, pool, fee off a group), plus the reconciliation expression. Residual risk: the X-38 choice off a group (fee not charged on usage-only devices) is the one number a reviewer might read differently; it follows "volume only" literally.

**Whose: Tuesday's.** The ticket says the confirmation is the coordinator's; the outcome (one deal-level calculation, usage-only lines carry volume) is Kam's D-06 a; (a) adds no signature-class element: it moves no existing quote's number and no money is spent. Option (c) would move existing tier prices: that would be Kam's.

## 3. R2: lane 4 M1a, when does Approved become Issued (MPSCALC-237)

**Question.** Which recorded act moves a quote from Approved to Issued?

**Evidence.**
- 237 (MEASURED): "Reading to confirm with the coordinator: Approved moves to Issued when the "issued" event of T-V0-6 is recorded." Acceptance: "a quote reaches Issued by the stated rule and the follow-up rule counts Approved or Issued".
- D-12 a, `CLARIFICATIONS.md:680` (row start MEASURED by `grep -n -F '| D-12 |'`; its words RELAYED from B1744's table): "a) Issued + PO yes, footer C-13 stays".
- MPSCALC-236 comment 39794 (2026-10-20, MEASURED): "issued is not a separate event kind (a proposal-generated event with isDraft false already is a proposal printed from an approved snapshot)", the coordinator's ruling of comment 39742; gate comment 39772 calls it "no separate issued kind by ruling".
- Main (MEASURED): `QuoteEvents.cs:23` `ProposalGenerated = "proposal-generated"`; `:25` `Accepted = "accepted"; ... recorded by T-V0-7 ..., by nothing yet`; `:30` the kind list has no `issued`. `Dtos.cs` holds no Issued status (`grep -i issued` hits only `IssueDto`/`Issues`, 4 lines; control: `approved` 10 lines).

**Options.** (a) Approved -> Issued when a `proposal-generated` event with isDraft false is recorded on the approved version (the existing ruling of 39742, no new kind). (b) A new explicit "mark as issued" action (a new endpoint, a new event kind, a new button word). (c) Issued only when sent to the customer (the product has no send; not buildable).

**Recommended: (a).** It completes 236 clause 1 the way 39742 already ruled, adds no word beyond the ruled "Issued", and the follow-up rule counts Approved or Issued anyway. **Cost:** a preview printed from the approved snapshot also issues it (a status a seller cannot undo without a new version); the kit states it as a limit. (b) costs a new contract member and a new screen word, both the product owner's.

**Whose: Tuesday's.** D-12 a rules Issued in; the trigger is the design inside it, and 39742 is the coordinator's own earlier ruling being applied.

## 4. R3: lane 4 M1b, C-116 narrow or wide

**Question.** Does "every contract change until you approve the exact name" stop only MPSCALC-169, or every new contract member (237, 236's accepted half, 273, 274, 275, the V4 Api halves, 258, 288, 315, 358, and now MPSCALC-424's stored priced/unpriced choice)?

**Evidence.**
- C-116, `CLARIFICATIONS.md:2779` (MEASURED, read at :2779-2784): accepted recommendation "Approve. Your earlier ruling holds every contract change until you approve the exact name."; settles: "The field is approved as proposed; under entry C-68 its exact name and words still come to the product owner before any contract change."
- C-68, `:1348` (RELAYED via B1744 :2.1): option a detail "No contract change is made until you approve the exact text on that card."
- B1744 :171: "My reading: C-116's sentence is about 169 ... Not settled by any ruling." Practice: #85, #150, #174 merged new members before their names were approved (B1744 2.3, RELAYED). The 12-01 sweep defaulted narrow (`SWEEP-0450`:146).

**Options.** (a) Narrow: 169 only; new members merge and their names ride the word pack before the hosted deploy (the C-45 practice). (b) Wide: a new member's exact name goes to the product owner on a card before it is merged; the build may run on a branch meanwhile. (c) Ask him which.

**Recommended: (b), with one combined names card** (lane 4's members plus the V4 Api-half members of R4, each with a proposed name and the one-line contract sentence). **Cost:** one card round trip before lane 4 lands; a rename after his tap is a small rework on an unlanded branch. Narrow saves that wait but reads his accepted words ("every contract change") as less than they say.

**Whose: Tuesday's for (b); (a) is Kam's.** (b) is the literal reading and adds a gate, so it cannot change his outcome. (a) would let contract changes land before he approves the names, which is a narrower outcome than the sentence he accepted: by the rule above, that is his card.

## 5. R4: ticket the V4 Api halves

**State (MEASURED).** No ticket: the 19 MPSCALC keys created since 2026-11-19 (JQL `project = MPSCALC AND ( created >= "2026-11-19" )`, 19 returned, control: 433 to 415 listed) are records, infra and proposal items; none carries the Api, DTO, contract or web half of fleet quantity, volume basis, managed-service fee, tier override, sell method or sites. `CLARIFICATIONS.md` (RELAYED from its :2090 records entry) still says rows [B1013-HELD-1], [B1024-OPEN-1], [B1026-OPEN-1], [B1057-OPEN-1] "say no open Jira ticket holds that work". They block 264, 265, 268, 270, 271, 279 (and 248, 258), B1744 section 1.

**Whose: Tuesday's** (filing tickets from records is a records seat's work; no ruling). **Recommended:** commission a records kit now, Jira creates only, one ticket per member group, each saying its member names wait on the product owner's names card (R3 b).

## 6. R5: open-questions sheet + MPSCALC-121's sentence (Kam's)

**State.** The sheet (`2026-11-19_B1742_decision_pack/MPS_open_questions_sheet.md`, Index :26-40) lists 11 rows; today: 110 and 288 answered (sheet), **314 now Done**, **360 is R1 above**. Left for him: Q-03 brand (MPSCALC-69), Q-09 pricing roles and golden cases (75), Q-10 policy half (76), Q-13 service costs (79), Q-14 device rules and data (80), Q-16 retention (82, a keep-everything default built), Q-17 fleet size (83), and MPSCALC-121's sentence: `2026-11-12_mps-words-review-page.md`:93 still reads "Mark: [ ] Suggested  [ ] Alternative  [ ] Keep today's sentence  [ ] Other" (this copy; the board may hold a later reply, not read by the fences). MPSCALC-121 is Backlog, last comment 41137 (2026-11-11): "the sentence shown ... does not read true for a PNG the browser cannot read".

**Whose: Kam's** (customer-visible words; brand; policy; outside data). Tuesday owes only the document and the card. **Recommended:** one document of 8 questions, each quoted from its source, the sheet's note that six have no options in their source kept, and defaults where a source gives one (121: the "Suggested" sentence; Q-16: keep the built keep-everything default; the rest "no change until answered"). Run `decision_queue.sh prior` on each subject first (SWEEP-1630 answers :62-63).

## 7. Kits draftable once Tuesday rules (owned paths MEASURED present at main `10b7bbdc` in `tree.txt`, except where marked new)

1. **M2, MPSCALC-360 (after R1).** S-M, tier 1, G1. Owns `src/MpsCalc.Engine/Input/PurchaseInput.cs`, `src/MpsCalc.Engine/Calculation/PurchaseCalculator.cs`, `src/MpsCalc.Engine/Reconciliation/PurchaseRecomputation.cs`, `docs/ENGINE.md`, `tests/MpsCalc.Engine.Tests/ComponentQuantityRuleTests.cs`. STOP if the Api must name the member (joins M1 and MPSCALC-358's spelling).
2. **Records kit, the V4 Api-half tickets (R4; draftable now, no ruling).** Jira creates and a BACKLOG/CLARIFICATIONS records entry only; no repository path.
3. **M1, lane 4: MPSCALC-237, 236 (accepted half), 273, 274, 275 (after R2 and R3; under R3 b it builds and pushes a branch, and its landing waits for the names card).** L, tier 1, G1. Owns `src/MpsCalc.Api/Contracts/Dtos.cs`, `docs/api/openapi.json`, `docs/API.md`, `web/src/api/generated/**`, `src/MpsCalc.Api/Quotes/QuoteEndpoints.cs`, `QuoteStore.cs`, `Mapping.cs`, `QuoteEvents.cs`, `PriceAudit.cs`, `web/src/api/client.ts`, `web/src/api/stub/stubApi.ts`, `web/src/screens/Lifecycle.tsx`, new `web/src/screens/review/**` (absent at main, `tree.txt` 0). Its screen words (about 17, RELAYED from the prototype via B1744 :339) go in the pack before any hosted deploy. 246 (Issued queue) follows it. Disjoint from M2 by file. No live MPS seat or open PR (open PRs 0).
4. **MPSCALC-121 (after Kam's mark in R5).** XS, G2: `web/src/feedback/words.ts`, `web/src/feedback/FeedbackDialog.tsx`, `web/src/feedback/FeedbackDialog.unreadable.test.tsx`, plus the folder-drop browser step (clause NOT MET per comment 41137).

## 8. UNMEASURED and outside the fences

- The board's decision store was not read (fences): whether Kam marked 121 or answered any sheet question on the board since 11-19 is UNMEASURED; `decision_queue.sh prior` is Tuesday's step.
- D-12 a's text and C-68's detail were taken from B1744's quotes (RELAYED); C-116 and D-06 were printed at source.
- The X-38 fee choice inside R1 (a) and the preview-issues limit in R2 (a) are this drafter's readings, not tested by any build.
- No build, test, server, `az`, mail or tracker write. Every Jira read was a GET; the token was never printed.
