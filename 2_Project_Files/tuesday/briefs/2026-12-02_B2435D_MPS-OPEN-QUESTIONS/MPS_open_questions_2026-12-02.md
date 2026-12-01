---
title: "MPS Commercial Calculator: eight questions only you can answer"
subtitle: "Prepared 2 December 2026 for Kam. Nothing changes in the product until you answer."
---

# Bottom line

- **Eight questions are waiting on you for the MPS calculator.** None of them blocks today's work: each has a safe placeholder in the product, or nothing is built until you answer.
- **Two are quick and have a suggested answer:** the sentence shown for a file that cannot be read (question 8) and how long records are kept (question 6, where the product already keeps everything).
- **The other six need information only Datasec holds** (brand, people, policy values, service costs, device data, expected scale). Their sources give no options, so none is invented here: a short answer in your own words is enough.
- **Checked against your earlier rulings:** none of the eight has been answered before (see the last section).
- **If you do nothing:** the product stays exactly as it is, and the eight tickets stay open.

| # | Subject | Ticket | Options in the source | What happens if you do not answer |
|---|---|---|---|---|
| 1 | Brand and ownership | MPSCALC-69 | none (a two-part yes/no) | Datasec name by default, a per-quote setting, logo and image placeholders |
| 2 | Pricing roles and golden cases | MPSCALC-75 | none | No named owners; no golden-case values |
| 3 | Approval thresholds (policy half) | MPSCALC-76 | none for the open half | Warnings (not blocks) at 12% upfront GP, 10% contract GP, 10% discount |
| 4 | Service costs and service levels | MPSCALC-79 | two readings in the ticket | Service costs stay at 0 unless typed |
| 5 | Device recommendation rules and data | MPSCALC-80 | none | No recommendations built |
| 6 | Retention and audit periods | MPSCALC-82 | none beyond the built default | Everything is kept; nothing is deleted |
| 7 | Fleet size and concurrent users | MPSCALC-83 | none | No performance target set |
| 8 | Sentence for an unreadable file | MPSCALC-121 | four marks on the 12 Nov review page | Today's sentence stays |

**Suggested:** answer 6 and 8 now (keep everything; the "Suggested" sentence), and the other six when you have the facts.

Each question below is quoted word for word from its ticket (read from Jira today). Tickets marked "Backlog" are all still Backlog today.

\newpage

# 1. Brand and ownership (MPSCALC-69)

**The question, word for word:** "The spec and guide are branded "HP Solutions Centre" with owner "HP Solutions Centre / Datasec Solutions". Is HPSC a Datasec brand, and is HP branding approved for this product (spec §30 brand assets, §38)?"

**Why it matters:** it decides the design system, the exports and IP (the ticket: "UI design system, exports, IP").

**Options in the source:** none. It is two yes/no questions:

- Is "HP Solutions Centre" a Datasec brand?
- Is HP branding (logo, photos, font) approved for this product?

**What the product does today (the default):** your 20 Oct ruling made the trading name a setting on each quote, with Datasec as the default; that ruling says it "does not choose a brand" for you. The proposal uses a plain "LOGO" and "IMAGE" placeholder, no HP logo, photo or font (Arial stands in). Switching to licensed assets is one setting each once you supply them.

**Your answer:** ______________________________________________

# 2. Pricing roles and golden cases (MPSCALC-75)

**The question, word for word:** "Who fills the spec's Pricing Owner / Pricing SME / Approver roles, and who will produce the golden-case expected values in Excel?"

**Why it matters:** golden cases are worked examples with known right answers; they are how the calculator is proven against the workbook. The ticket says this blocks "Golden tests and approvals".

**Options in the source:** none.

**What is already settled (not this question):** your 16 Oct ruling decided who may approve inside the product ("All roles + owner self-approval, audited"). It did not name the people for the spec's roles, or who produces the expected values.

**Default:** none. No golden-case values exist until someone is named.

**Your answer:** Pricing Owner ________ Pricing SME ________ Approver(s) ________ Golden cases produced by ________

# 3. Approval thresholds and exception policy (MPSCALC-76)

**The question, word for word:** "What margin thresholds route a quote for approval, who approves, and which warnings may be exceptioned? The workbook only flags MARGIN REVIEW below the target GP."

**Half of it is already answered.** On 20 Oct you ruled "a) Review warnings at those values" for the workbook's limits (below 12% upfront GP, below 10% contract GP, above a 10% discount). That decided *warn, not block*. The same record says Q-10 "stays open as the policy question".

**Still open:**

- Are 12% / 10% / 10% the real values? (The records call them "prototype defaults, not a ruled policy".)
- Who approves a quote that breaks them?
- Which warnings may be accepted as an exception?

**Options in the source:** none for the open half.

**Default (built):** a Review warning at 12% / 10% / 10%; no quote is blocked.

**Your answer:** ______________________________________________

# 4. Service costs and service levels (MPSCALC-79)

**The question, word for word:** "The workbook template has fixed service, per-click service reserve and install/freight all at 0 (the spec says to confirm them). What are the real values, who sets them, and are service levels (SLA) priced anywhere?"

**Added on the ticket (1 Oct), word for word:** "The Synnex book contains two care-pack BIDs (A4 Platinum Carepack, 248 rows; A3 Carepack, 111 rows) and a care-pack/service block in its Price List (rows 518–947). The workbook uses none of them, and its service costs default to 0. Are care packs the intended source of 'fixed service / device / month', or are service costs set some other way?"

**Options in the source (the 1 Oct note's two readings):**

- (a) Care packs from the Synnex book are the source of the fixed service cost per device per month.
- (b) Service costs are set some other way (please say how, and by whom).

**Default:** service costs stay at 0 unless a user types them. A seller can already type a managed-service cost and sell per device per month (built since); that does not answer this question.

**Your answer:** ______________________________________________

# 5. Device recommendation rules and capability data (MPSCALC-80)

**The question, word for word:** "The spec asks for rule-based recommendations by format, colour, volume and authentication needs but gives no thresholds, and the workbook's device data has no speed, duty cycle or volume range. Who supplies the rules and device capability data?"

**Options in the source:** none.

**Default:** no device recommendations are built.

**Your answer:** ______________________________________________

# 6. Retention and audit periods (MPSCALC-82)

**The question, word for word:** "How long are quotes, source versions, exports and audit events kept?"

**What the product does today (the default):** it keeps everything. The developer document at the current code says: "Retention: events are kept for the life of the quote file; nothing is pruned, expired or deleted. Default pending Q-16 (MPSCALC-82)", and the same for price-book versions. For feedback you already ruled on 12 Oct: "(a) Keep everything; no hosted Jira for now."

**Options in the source:** none beyond that default.

- (a) Keep everything (confirm today's default). *Suggested: nothing to build, and it matches your feedback ruling.*
- (b) Set a period (say which records, and for how long). This would need a build that deletes records.

**Your answer:** ______________________________________________

# 7. Fleet size and concurrent users (MPSCALC-83)

**The question, word for word:** "The workbook caps a quote at 20 fleet lines, 80 hardware and 40 software lines; the spec assumes ~100 lines typical. What maximum fleet size and how many concurrent users?"

**Options in the source:** none.

**Default:** no performance target is set. (The product's own current limits were not compared with the workbook's for this document.)

**Your answer:** largest fleet per quote ________ users at the same time ________

# 8. The sentence for a file that cannot be read (MPSCALC-121)

**The problem:** in the feedback box, a file the browser cannot open (for example a PNG it has no permission to read, or a folder dropped on the box) is refused with the sentence for a wrong file type. That reads wrongly when the file *is* a PNG. The fix is built (one browser test step is still to be added); only the words wait on you. The ticket, word for word (11 Nov): "the sentence shown, Only PNG, JPEG or PDF files can be attached., does not read true for a PNG the browser cannot read; no new word was added."

**The three sentences, side by side** (from the 12 Nov words review page):

| | Today (approved 13 Oct for wrong file types) | Suggested (new) | Alternative (new) |
|---|---|---|---|
| Sentence | Only PNG, JPEG or PDF files can be attached. | This file could not be read. Check that you can open it, then attach it again. | The file could not be read. |
| Note | Reads wrongly for a real PNG | Tells the user what to do | Shorter; matches the approved "The file could not be downloaded." |

**Options in the source** (the review page's marks): Suggested / Alternative / Keep today's sentence / Other (your own words).

**Suggested:** the "Suggested" sentence. **Default if you do not answer:** today's sentence stays.

**Your answer:** [ ] Suggested [ ] Alternative [ ] Keep today's sentence [ ] Other: ______________

\newpage

# Checked against your earlier rulings

Before this document was written, each subject was run through the decision queue's prior-ruling check (read only). Nothing below answers any of the eight, so none was dropped.

| # | Nearest earlier ruling found | Why it does not answer the question |
|---|---|---|
| 1 | 10 Oct, proposal wording and HP brand assets: you chose "Reuse the generic wording from my example" | It chose the wording, not the brand; the 20 Oct per-quote setting says it does not choose a brand |
| 2 | 16 Oct, who can do what in the calculator | Settles who may approve inside the product, not who fills the spec's roles |
| 3 | 20 Oct, warnings at 12% / 10% / 10% | Answers warn-or-block only; the record keeps the policy question open |
| 4 | none | |
| 5 | none | |
| 6 | 12 Oct, feedback: keep everything | Feedback only, not quotes, versions, exports or audit events |
| 7 | none | |
| 8 | 12 Nov, "put both on the next words review" | Sent the review page; no mark has come back |

A 10 Sep message of yours about branding being flexible was about the HPSM / Policy Composer phase, not this calculator, so question 1 (Q-03) is still open.
