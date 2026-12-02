# B2495 DRAFT: the ONE combined MPS names card (for Tuesday to post; nothing here is posted)

Drafter: B2495 (Opus, read-only). Scratch: `2_Project_Files/fleet/state/s365/d2495/` (`card.json` = the card below as one JSON object for `decision_queue.sh add --json`, validated by `json.loads`: keys a/b/c, recommended a, all ASCII). `decision_queue.sh prior` NOT run (Tuesday's step before posting).

**Read first, Tuesday: the lane-4 branch has MOVED since the landing text was written.** `b2435/m182-mps-lane4-issued-acceptance` reads `9af7263f6fcda8ec7b388cc258fe9a545f61c663` (gh api GET, this session), one commit ahead of `a2cb2fd3` (the round-2 fix of F1 and F2: `QuoteEndpoints.cs` +2 -2, `QuotePersistenceTests.cs` +1 -1), gated **GO @ 9af7263** (P15). `landing.txt` still pins `--match-head-commit a2cb2fd3...` (P16): re-pin before landing. Open PRs: 0; main `52121bed` (P14).

---

## THE CARD (text as Kam reads it)

- **id:** `datasec-mps-names-card-1202`
- **client_project:** `Datasec/MPS Commercial Calculator`
- **title:** MPS: approve the names the quote screen and its data use
- **BLUF:** Please approve the exact names (and seven screen words and messages) that the quote's new Issued status, the customer acceptance record on Won, the approval reference and the next device-group fields will use in the quote data. The finished Issued / acceptance change waits on this answer before it merges; with no answer nothing merges and it waits on its branch.
- **Options:**
  - **(a) Approve all as proposed.** The 8 built names and 7 words and messages, plus the proposed names for the approval checklist and the five device-group fields. The Issued / acceptance change merges; the later builds use these names.
  - **(b) Approve the built ones only, hold the rest.** The 8 built names and 7 words and messages. The Issued / acceptance change merges; the checklist and device-group names come back to you on a later card before any of them merges.
  - **(c) I want changes.** Write the names you want changed. A renamed built name means one more short round on the branch before it merges.
- **Recommended:** (a). The proposed names copy the names the calculation already uses inside, and the spelling the quote data already uses for its neighbours, so one tap now saves a second card later; a build that finds a better name still has to come back to you.
- **Default (no answer):** Nothing merges. The Issued / acceptance change stays on its branch; builds of the other fields may run but none of them merges until you answer.

### Detail (below the BLUF)

**Built and tested (waiting only on you):**

| # | Name | Where it shows | What it means | Built? |
|---|---|---|---|---|
| N1 | status `Issued` | Quote screen badge, version list, quote list badge, quote list CSV | "Issued: the version is Approved and a proposal has been generated from its approved snapshot (a proposal-generated event with isDraft false)." | Built |
| N2 | `acceptanceReference` (when recording the outcome) | Won step of the quote | "With outcome won only, and only with acceptanceDate: the customer's PO or acceptance reference, 1 to 100 UTF-16 code units, no control character." | Built |
| N3 | `acceptanceDate` (when recording the outcome) | Won step of the quote | "With outcome won only, and only with acceptanceReference: the date the customer accepted (YYYY-MM-DD)." | Built |
| N4 | `acceptanceReference`, `acceptanceDate` (on the quote) | Outcome badge on the quote | "The acceptance recorded with the Won outcome; absent when none was recorded, and removed by an outcome correction." | Built |
| N5 | `acceptanceReference`, `acceptanceDate` (on the history event) | Quote history (events) | "accepted only: the reference and date recorded with the Won outcome." | Built |
| N6 | event `accepted` (name unchanged, new meaning text) | Quote history (events) | "accepted: POST …/outcome answered 200 with outcome won, an acceptanceReference and an acceptanceDate; appended after outcome-recorded, with the same snapshotId." | Built |
| N7 | `authorisationReference` (when approving) | Approve panel, beside the comment | "Optional: the approval's authorisation reference, at most 100 UTF-16 code units, no control character. The approver recorded is always the signed-in caller." | Built |
| N8 | `authorisationReference` (on the history event) | Quote history (events) | "approved only: the authorisation reference sent with the approval." | Built |

**Screen words and messages (built; shown as typed):**

| # | Words | Where |
|---|---|---|
| W-1 | Authorisation reference (optional) | Approve panel, input label |
| W-2a | Customer acceptance reference | Won step, input label |
| W-2b | Acceptance date | Won step, input label |
| W-3 | An acceptance reference and date are recorded with Won only. | Message when sent with Lost |
| W-4 | Send an acceptance reference and an acceptance date together, or neither. | Message when only one is sent |
| W-5 | An acceptance reference is 1 to 100 characters, with no control character. | Message on a bad reference |
| W-6 | An authorisation reference is at most 100 characters, with no control character. | Message on a bad approval reference |

**Proposed (not built yet; each build will use the name you approve):**

| # | Name | Where it shows | What it means (plain) | Built? |
|---|---|---|---|---|
| N9 | `checklist` (a list of the ticked item ids `c1` to `c7`) on approving and on the history event | Approve panel | "The pre-issue checklist: every item must be ticked before approval; the ticked ids are written to the approved event." | Proposed |
| V1 | `fleetQuantity` on a purchase section | Device group editor | How many devices the section stands for, so its per-device lines are multiplied by it (a billable device group). | Proposed |
| V2 | `volumeBasis`, values `PerDevice` (default) and `FleetTotal`, on a rental fleet line and a purchase device line | Fleet line and device line | Whether the typed page volumes are one device's (multiplied by the quantity) or the whole line's (counted once). | Proposed |
| V3 | `managedServiceCostPerDeviceMonth`, `managedServiceSellPerDeviceMonth` on a purchase section (internal) | Device group editor, internal view | The managed-service cost and sell per device per month that the section charges. | Proposed |
| V4 | `pricingMethod` on a purchase section (internal), values `markupOnCost`, `marginOnPrice` (the line's two today) | Section settings, internal view | Whether the section's percent is markup on cost or margin on price, for lines that use the section's percent. | Proposed |
| V5 | `sites`, each with `site` and `devices`, on a purchase section; and quantity rule value `PerSite` | Site allocation screen; line quantity rule | Which named sites hold how many of the group's devices; and a line counted once per site that holds a device. | Proposed |

**What a deploy would change for stored quotes:** after the change is deployed, every stored quote that was approved and printed as a final (non-draft) proposal reads "Issued" instead of "Approved" the next time it is opened (quote screen, version list, quote list, list CSV). No number moves: no price, total, filter, group or home-screen figure changes. A quote printed before the print was recorded keeps reading Approved.

**Merging is not deploying:** your tap lets the change merge into the code's main line. A merge runs the build, the tests and the security scan and keeps a deploy package for 7 days; it deploys nothing. Deploying stays a separate step on the laptop under your own login, and the new screen words also go through the word pack before any hosted deploy.

---

## F1 / F2 (M182's gate findings) and where they ride

- **F1 (Minor):** the restart test's guard on "a proposal GET never moves updatedAt" had been switched off by a new warm-up read (P12). **F2 (Minor):** the new `WORDS-PENDING B2435` block sat inside the open `WORDS-PENDING B444` block (P12).
- **VERDICT's words:** "F1 and F2 are small, test-and-comment-only fixes that can ride round 2 or a follow-up; they do not change shipped behaviour" (P12).
- **Where they went:** Tuesday chose round 2 (daily note: "close F1 and F2 in a small round-2 fix on M182's branch before landing", P17). Round 2 is on the branch at `9af7263f`, gated **GO @ 9af7263** (F1 "re-arm the guard? YES", F2 "markers: PASS"; P15). **So F1 and F2 ride the landing**, already fixed; no follow-up is owed for them. F3 to F9 are Info (Tuesday: "Info items to the next MPS records kit", P17).

## NOTES FOR TUESDAY (not on the card)

1. **Re-pin the landing:** `landing.txt` (P16) names head `a2cb2fd3`; the branch is `9af7263f` (P15). Its BODY's test counts are round-1's; the round-2 diff is two moved lines and one swapped pair (P15), so counts are unchanged (DERIVED from P15 lines 8-9, not re-run).
2. **The words:** the card shows W-1..W-6 for approval because the commission's option (b) names them. Whether Kam's tap also serves as the C-45 word pack for these seven strings, or the word pack still follows before deploy (landing BODY line 11 says the words "go to his word pack before any hosted deploy"), is your call; the card text says the word pack still follows.
3. **V2 value spelling is a choice I made:** the contract spells some enums with the engine's exact member names (`quantityRule` `PerDevice/FixedPerGroup/Manual` at `openapi.json:1706`, `tierOverride` `Auto/Core/Growth/Scale` at `:958`) and others lower camel case (`pricingMethod` `markupOnCost/marginOnPrice` at `:1700`, `deviceClass` at `:1683`). I proposed the exact engine names `PerDevice`/`FleetTotal` (`QuoteInput.cs:20,22` at 52121bed), the same as `quantityRule`, its nearest neighbour; MPSCALC-358 records that the Api reads enums by exact member name and refuses the lower-camel reading (gate finding B1075-8, P13). If you prefer lower camel case, change V2's values before posting.
4. **V5 `PerSite` and MPSCALC-358:** MPSCALC-358 (Backlog) says the quantity rule's wire spelling "is the product owner's to give before the build" (P13). The contract file already lists the three values PascalCase at `:1706` and `:1918`. Proposing `PerSite` in that spelling effectively answers 358's spelling point too; say so on the card or leave V5's value off if you want 358 decided separately. `UsageOnly` is NOT on the card (R1: engine only; R385 NEW 5 says its contract spelling is MPSCALC-358's).
5. **Not on the card, by scope:** MPSCALC-258 (quote-level tier override, Api half) and MPSCALC-368 (purchase projection; R385 says "its name owed") hold V4 Api halves but are not among the five R385 created (P10). R3 lists "the V4 Api-half members"; if you read that as including 258 and 368, they need names added before posting.
6. **N9's seven checklist sentences** are not available to any seat (M182 kit Q1: "its seven sentences are only in a file no seat may read", P5); only the member name `checklist` and ids `c1`..`c7` are proposed. The words come by word pack (MPSCALC-273: "The seven sentences come to the product owner as a word pack before they ship", P11).
7. **V1 bound:** MPSCALC-434 leaves the fleet quantity's bound as a design point of the build (P10); the card names only the field.
8. **Unmeasured:** how many stored hosted quotes would turn Issued on deploy (no hosted read; not allowed). Whether the hosted build is current with main (relayed only).

---

## PROVENANCE (every claim above, with its source line)

All reads this session (2026-12-02), read-only. `<T>` = `TUESDAY/2_Project_Files/tuesday/briefs`; `<MPS>` = `!CODING/Datasec/Datasec MPS Commercial Calculator`. GitHub reads by `gh api -X GET` under the project's `GH_CONFIG_DIR` (account `kamilDatasec`); Jira reads by GET with the project's `.env` (script `d2495/jget.py`, outputs `d2495/tickets.txt`, `d2495/t358.txt`).

- **P1 (one card before any merge, R3 (b) WIDE):** `<T>/2026-12-02_B2432D_TUESDAY-RULINGS.md:9` ("a new contract member's exact name goes to the product owner on ONE combined names card (lane 4's members plus the V4 Api-half members) BEFORE any of them merges; builds run and push branches meanwhile; nothing that adds a contract member lands until he taps"). Member list: `<T>/2026-12-02_B2464_SEAT-R385_mps-records-v4-api-tickets-and-readings.md:40`.
- **P2 (R2, how Issued is reached; R1 UsageOnly engine only):** RULINGS `:8` and `:7`.
- **P3 (N1-N8 as built, N9 not built):** `<MPS>/1_Project_Definition/Briefs/2026-12-02_B2435B_M182_STATUS.md:173` ("Every sentence is the names table's, verbatim. N9 `checklist` (MPSCALC-273) NOT built").
- **P4 (the N1-N9 sentences quoted verbatim in the card tables):** M182 kit `<MPS>/1_Project_Definition/Briefs/2026-12-02_B2435B_SEAT-M182_mps-lane4-issued-acceptance-authref.md:45-53` (the names table).
- **P5 (273 held, names on the same card; seven sentences unreadable):** M182 kit `:163` (Q1).
- **P6 (W-1..W-6 strings):** M182 STATUS `:175`. Where each shows: STATUS `:98` (W-1 beside the comment on approve, W-2a/W-2b on Won) and `:94` (W-6 on approve, W-3/W-4/W-5 on record outcome: Lost-with-acceptance, one-of-two, bad reference; confirmed by gate VERDICT `:18`).
- **P7 (deploy consequence, DESIGN 2):** M182 STATUS `:176` ("every stored quote that was approved and printed non-draft before this change reads `Issued` on its first read after the deploy ... No number moves"); gate VERDICT `<T>/2026-12-02_B2452_verify/VERDICT.md:20` ("Confirmed from the code: no figure, filter or group moves; only the displayed word (screen badge, version line, list badge, list CSV) reads `Issued` ... a quote whose print predates the `proposal-generated` event ... keeps reading Approved"); landing text `<T>/2026-12-02_B2452_verify/landing.txt:26`.
- **P8 (merge is not deploy):** `ci.yml` at main 52121bed (sha256 `aa320758...`, 150 lines, saved `d2495/ci.yml`): `:1` "NO cloud credentials, NO deploy job, NO repository secret"; `:2-3` "On main (push or a manual run), the package job also KEEPS the deploy package of what it built (deploy-mpscalc-<sha>, 7 days); deploying it is a runbook step on the laptop under Kam's login (infra/README.md; scripts/deploy-from-ci.sh)"; `:5` CodeQL is the org's default setup; triggers `:10-14` (push to main, pull_request, workflow_dispatch); package kept only `:142-149` (`if: github.ref == 'refs/heads/main' && github.event_name != 'pull_request'`, `retention-days: 7`). It is the only workflow (contents of `.github/workflows` at main: `ci.yml`). Gate VERDICT `:47` agrees ("Nothing deploys on merge; merge to main keeps a 7-day package artifact only"). Project `<MPS>/CLAUDE.md:50-51` ("Seats push a branch only; Friday opens the PR and merges once CodeQL is green. Never push to `main`") and `:56-57` ("no GitHub push to `main` without a brief that says so"). Word pack before hosted deploy: landing.txt `:11` (C-45).
- **P9 (house style of the contract, openapi.json at origin/main 52121bed, sha256 `6556f1df...`, 2469 lines, saved `d2495/openapi.json`):** `PurchaseSectionInput` `:1676-1687` (five members; `markupPercent`/`rebatePercent` "internal input"); `PurchaseBomLineInput` `:1688`; `pricingMethod` `["markupOnCost", "marginOnPrice"]` "internal input" `:1700`; `quantityRule` `["PerDevice", "FixedPerGroup", "Manual"]` `:1706` and `:1918`; `deviceClass` lower camel `:1683`; `FleetLineInput` `:946`, its `site` (string) `:954`, `tierOverride` PascalCase `:958`; per-device-month money names `a4FixedServicePerDeviceMonth` `:921`, `otherRecurringSoftwareCostPerDeviceMonth` `:927`; `monoPagesPerDeviceMonth` `:956`, `:1704`; `deviceQuantity` already means "Devices the supplies profit is multiplied by" `:1743` (so the group's count is proposed as `fleetQuantity`, not `deviceQuantity`); `devices` as an integer count `:1426`; status enums `:1083`, `:1117`, `:1492`.
- **P9a (engine names the proposals copy, at 52121bed, saved `d2495/`):** `PurchaseInput.cs:74-78` (`FleetQuantity`, `PricingMethod`, `ManagedServiceCostPerDeviceMonth`, `ManagedServiceSellPerDeviceMonth`, `Sites`), `:83` (`SiteAllocation(string Site, int Devices)`), `:49` (`PerSite`), `:52` (`UsageOnly`), `:59-72` (meanings used for V1, V3, V4, V5); `QuoteInput.cs:17-23` (`VolumeBasis` `PerDevice` default, `FleetTotal` "the whole line's ... never multiplied by the quantity"; "stored and exchanged by name").
- **P10 (the five V4 tickets and their proposed names):** R385 STATUS `<MPS>/1_Project_Definition/Briefs/2026-12-02_B2464_STATUS.md:9` (MPSCALC-434..438 created) and `:239` (proposed names; 258/368/358 hold the other halves per `:222`). Jira GET this session, each Backlog, label `records-pass-1202`, "Proposed for that card, not ruled": 434 `fleetQuantity` (bound "a design point of the build"); 435 `volumeBasis` ("the spelling of its two values goes on the same card"); 436 `managedServiceCostPerDeviceMonth` and `managedServiceSellPerDeviceMonth` (internal inputs); 437 "pricingMethod on the section, with the line's two existing values"; 438 "sites, site and devices; the spelling of the new rule value follows ... MPSCALC-358".
- **P11 (N9 ticket):** MPSCALC-273 GET: "Approve stays disabled until all ticks are set; the ticks are written to the quote events"; "The seven sentences come to the product owner as a word pack before they ship."
- **P12 (F1, F2 and the VERDICT's words):** gate VERDICT `:66-69` (F1), `:71-74` (F2), `:95` ("can ride round 2 or a follow-up"), `:97` ("GATE B2452: GO WITH FINDINGS @ a2cb2fd").
- **P13 (quantity rule spelling open):** MPSCALC-358 GET (Backlog): "the wire spelling is the open design point"; "state each rule by its exact member name through the exact-enum-name converter factory the Api already uses"; "The wire spelling and the words are the product owner's to give before the build."
- **P14 (main, open PRs):** `gh api -X GET .../commits/main` -> `52121bed16c65a65c9d221b480b50d93260bf4d1`; `.../pulls?state=open` -> 0.
- **P15 (branch moved; round 2 gated):** `gh api -X GET .../git/ref/heads/b2435/m182-mps-lane4-issued-acceptance` -> `9af7263f6fcda8ec7b388cc258fe9a545f61c663`; `compare a2cb2fd3...9af7263f`: ahead 1, behind 0, `QuoteEndpoints.cs +2 -2`, `QuotePersistenceTests.cs +1 -1`, message "Restore the restart test's updatedAt guard and keep the two pending-word blocks apart (MPSCALC-237)". `<T>/2026-12-02_B2462_verify/VERDICT.md:1` (G2 re-check at 9af7263f), `:8-9` (the two diffs), `:12` (F1 "YES"), `:20` (F2 "PASS"), `:31` ("GATE B2462: GO @ 9af7263").
- **P16 (landing text still pins round 1):** landing.txt `:6` (HEAD `a2cb2fd3...`), `:41` (gate to land includes "the names card tapped"), `:43` (`--match-head-commit a2cb2fd3...`).
- **P17 (Tuesday's choice for F1/F2):** `TUESDAY/0_Brain/daily_tuesday/2026-12-02.md` (the s362 entry: "DECISION (Tuesday's): close F1 and F2 in a small round-2 fix on M182's branch before landing ...; Info items to the next MPS records kit", and the 14:53 entry "M183 READY ... 9af7263f").
- **P18 (card shape):** `TUESDAY/2_Project_Files/tools/decision_queue.sh:13-16` (fields id, client_project, title, bluf, options[{key,label,detail?}], recommended, default_action); id style from today's cards in the daily note (`datasec-mps-...-1202`).
