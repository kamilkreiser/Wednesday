# Secuura "waits on Kam" rows: has Kam already ruled each one?

Written 2026-11-29 13:12 AEDT (from `date`). Read-only research for Wednesday. Client: Secuura only.

**List check:** the 18 tickets in the brief match the "Pile 3 by person" rows for Kam in SUMMARY.md and the pile-3 rows in PILES.tsv exactly. No difference. (PILES.tsv columns: ticket, title, pile, evidence, source_read, read_time. Line numbers below count the header as line 1.)

## Summary
- ALREADY RULED 3 (KS-1336, KS-1695, KS-1677). PARTLY RULED 6 (KS-1814, KS-1087, KS-1703, KS-1807, KS-1991, KS-2294).
- OPEN 4 (KS-1387, KS-678, KS-2322, KS-1981). NOT A DECISION 4 (KS-1384, KS-1385, KS-1933, KS-1934). COULD NOT ESTABLISH 1 (KS-1511).
- Do not re-ask: KS-1336, 1695, 1677, 1807, and the shape questions on 1814, 1087, 1703, 1991, 2294. The remaining work on the three ALREADY RULED rows is delivery (a seat comment on the ticket), not a question.

## Table

| Ticket | Asked of Kam (PILES.tsv line) | Class | Card and ruling, or quoted words | What is left |
|---|---|---|---|---|
| KS-1384 | Stuart's two questions of 11-10 (did the lifecycle anchor post and fail, or does transfer-custody not emit); answer owed to Stuart (L74) | NOT A DECISION | No card rules this. Neighbouring: secuura-ks1384-anchor-per-event-1009 = a "One anchor per lifecycle event" (2026-10-09 10:06) | Facts-only reply to Stuart; a seat can read the code. Messages to Stuart stay Kam's say (EXPIRING-GRANTS.md:24) |
| KS-1385 | Stuart's PS-1651 question of 11-10: does the route anchor the identity block today (L75) | NOT A DECISION | No card rules this. Neighbouring: 1013 ruled b, 1013-custodian c, 1015 b, 1018 b (identity rules, all ruled) | Same: a factual answer to Stuart |
| KS-1814 | Peter 11-12: "Is anything left, or can it close?" (L136) | PARTLY RULED | secuura-ks1814-company-admin-reanchor-1030 = a "Merge #1814 now; company rule + transfer-custody check as a follow-up" (2026-10-30 07:18) | Reply to Peter: the ruling says a follow-up is owed, so it cannot simply close. Whether that follow-up ticket exists was not checked. Peter's KS-492 R3 regression is not a Kam question |
| KS-1511 | Peter's hand-off of 10-22: branch e181bf6db, two questions before the live sweep (L99) | COULD NOT ESTABLISH | No card, lesson or grant names KS-1511 | Peter's two questions are in Linear comments (24193381, 0059e991), which I cannot read. Needs a seat to quote them |
| KS-1387 | Stuart's 10-19 rebuild evidence; read and decide (L76) | OPEN | None | Draft question below |
| KS-678 | PR 2190 "leaves it to Kam to say whether that is the whole ticket" (L9) | OPEN | None | Draft question below |
| KS-1087 | Item 2 held by Kam's card; the measure is in; no later ruling (L37) | PARTLY RULED | secuura-ks1087-workflow-approve-credential-1102 = b "Wait: measure read-only whether workflow-gated document types exist; no build" (2026-11-02 12:44) | The wait is ruled. The follow-up (build or close, now the measure reads 0) is not. Draft question below |
| KS-1336 | Parent parked by Kam's ruling until per-tenant DBs are planned (L62) | ALREADY RULED | secuura-ks1336-per-tenant-db-priority-1102 = a "Downgrade to Medium and keep parked until per-tenant DBs are planned (board-only)" (2026-11-02 12:44). No delivered_artefact | A seat sets Medium and comments the ruling. Nothing to ask |
| KS-1695 | Gap 2 (owner-less documents) waits on Kam's card (L125) | ALREADY RULED | secuura-ks1695-ownerless-records-who-reads-1020 = b "Platform S's connectors and platform administrators only" (2026-10-20 15:02); then secuura-ks1695-gap2-sized-confirm-b-1020 = a "Proceed with option b as ruled" (2026-10-20 18:56). Neither has a delivered_artefact | Build gap 2, and a seat comment on the ticket. Only PR 1667 (gap 1) is listed as merged |
| KS-1703 | Whether same-tenant reads of analytics exports and governance participants are intended (L126) | PARTLY RULED | Card secuura-ks1703-ac4-same-company-reads-1115 was WITHDRAWN (no choice). Kam's note: learnings/2026-11-16_audit-records-and-verification-public-read-creator-write.md:14 | Audit records and verification: ruled public read. Exports and participants: not named. Draft question below |
| KS-1807 | UNDECIDED K-side lines need a ruling before the docs PR (L135) | PARTLY RULED | secuura-ks1807-undecided-k-side-1109 = a "Docs record today's behaviour now" (2026-11-09 17:21); secuura-ks1807-lines-2to4-kept-undecided-1109 = a "Keep as built" (2026-11-09 20:21) | Lines 2-4 are deliberately parked for the monthly meeting with Stuart. No new question; the meeting is the next step |
| KS-1991 | Running the registry backfill on a shared environment waits for Kam's word (L159) | PARTLY RULED | secuura-ks1991-verify-presents-later-copy-fix-1110 = a "Fix the registry (recommended)" (2026-11-10 09:04) | The fix is ruled, including a one-time backfill. Running it on a shared box is not clearly covered. Draft question below |
| KS-2322 | ddd017dc (11-22): "which of b1, b2 or b3, before any build" (L200) | OPEN | None | Draft question below; the b1-b3 texts are in Linear and were not read |
| KS-1677 | Redirect-URI registration "remains Kam's open card" (L123) | ALREADY RULED | secuura-ks1677-entra-redirect-uri-registration-1020 = a "Wait until Microsoft 365 goes live" (2026-10-20 10:34). delivered_artefact: KS-1677 comment 81993547 carries the precondition | Nothing to ask. Done waits on M365 go-live plus a deploy and live sign-in check |
| KS-1933 | The ruled one-time read of the Stripe endpoint's event list is not recorded done (L149) | NOT A DECISION | secuura-billing-possible-double-credit-two-stripe-events-1102 = a (2026-11-02 11:02) puts the check on Kam | Kam looks once in the Stripe dashboard at which events the live endpoint receives, then a seat records it |
| KS-1934 | Stays open until Kam's Stripe check (delayed methods, live endpoint events) is recorded or ruled out (L150) | NOT A DECISION | Same card 1102 (it does not name KS-1934) | Same dashboard visit, plus whether delayed payment methods are enabled |
| KS-1981 | Keep dormant, revive or remove the mobile audit exclusion, due 2026-12-15 (L157) | OPEN | secuura-ks769-close-keep-owner-1104 = a created this ticket as a dated review; it did not rule keep/revive/remove | Draft question below |
| KS-2294 | Item 2, mail delivery on the boxes; mail-delivery card option a not ruled (L196) | PARTLY RULED | secuura-kintsugi-mail-delivery-1123 = b "Ship originate without mail" (2026-11-23 16:18) | He declined mail setup for now (a, set up mail, is not chosen). Whether to set it up later is open. Draft question below |

## Per ticket

**KS-1384.** The ticket asks for a factual answer to Stuart, not a ruling. Cards printed with `show`: anchor-per-event-1009 (a, one anchor per lifecycle event, delivered to the ticket 2026-10-19); schedule-per-event-anchors-1019 (b "Design now, merge after the Kintsugi round lands"); giveup-retry-risk-1029 (a); f0-build-approval-1029 (a "Build F-a, F0, F-b and R"); stuart-asks-a-date-1030 (a "No date yet", delivered to the ticket 2026-10-30); stuart-reanchor-1d322cb1-1031 (a); share-pays-second-tx-before-stage2-1106 (a "Leave it until stage 2"). All settle shape, schedule and money. None answers "did the lifecycle anchor post and fail". The 11-10 questions are in Linear comment 07551c91, not read.

**KS-1385.** Four ruled cards (1013 b "Latest event's identity wins"; 1013-custodian c; 1015 b; 1018 b "Holder may update, but not the issuer fields") plus ks1612-third-round-after-cap-1018 (a). They are rulings on identity rules. The open item is Stuart's PS-1651 factual question.

**KS-1814.** Card ks1814-owner-role-reanchor-1030 was withdrawn: Kam answered with a note outside the options ("the solution must cater for all possible scenarios..."). The replacement card company-admin-reanchor-1030 was ruled a. Peter asks whether the ticket can close. By the ruling a follow-up (company rule plus transfer-custody check) is owed.

**KS-1511.** No card id or title carries KS-1511. Lessons and EXPIRING-GRANTS.md have no line on it; CLARIFICATIONS.md does not exist. Facts from the census (not a ruling): PR 1520 merged part 2 only; part 1 (retire the baseline entry after a live sweep) is not built. The card-store title search on "limit" found rate-limit cards on other tickets only, not read.

**KS-1387.** No card, lesson or grant. Ask: Stuart's rebuild evidence says it "does not close this ticket" on Kam's own criterion.

**KS-678.** No card, lesson or grant. PR 2190 (rule E10, a URL example must carry a reserved example host) is merged. It "leaves it to Kam to say whether that is the whole ticket".

**KS-1087.** One card, ruled b on 2026-11-02. A ledger row (learnings/_ledger_archive.md:436) records Wednesday sending a seat to ask this as open after it had been ruled. The ruling was "wait and measure"; PILES says the measure is in (0 gated types on both boxes). The ruling's own default said item 2 stays open until reachability is measured.

**KS-1336.** The ruling a matches what PILES already quotes. The row is mis-filed as waiting on Kam: it waits on per-tenant DBs being planned. Kam's earlier 2026-09-26 note "start planning the database" is quoted in the card's bluf (I did not open the KS-1304 card).

**KS-1695.** Two cards ruled (b, then a). The delivered_artefact line is absent on both. A third, secuura-platform-admin-spelling-certification-reads-1020 (a), concerns gap 1 and is delivered. secuura-ks1906-ownerless-credentials-connectors-1101 (a) is a neighbouring rule on credentials.

**KS-1703.** Quote, learnings/2026-11-16_audit-records-and-verification-public-read-creator-write.md:14: "Audit records and verification can be read by anyone in the world. writing can only be done by the creator and other uses expressly allowed in the smart contract". Line 22 of that file: "Data EXPORTS are not named and stay as they are". The ticket's two items are analytics exports and governance participants; neither is covered. Do not apply the public-read rule to them by inference.

**KS-1807.** Two cards, both a. The second's bluf says PR 2135 keeps lines 2-4 marked UNDECIDED because they go to the monthly meeting. The lesson 2026-10-30_kam-and-stuart-meet-monthly-on-long-term-development.md exists; I did not check whether KS-1807 is on its agenda.

**KS-1991.** One card, ruled a. Its option text includes "a one-time backfill writes the missing registry rows". EXPIRING-GRANTS.md:24 lets Wednesday deploy merged and gated work to Kintsugi through 2026-11-29, but says demo needs Stuart's nod and anything irreversible stays Kam's. Whether a backfill run is covered is not stated.

**KS-2322.** No card, lesson or grant. PR 2281 is merged. The b1/b2/b3 texts are in Linear comment ddd017dc; not read.

**KS-1677.** Ruled a with delivery on the ticket. The "open card" wording in the evidence is stale.

**KS-1933 / KS-1934.** Card 1102 ruled a: file a ticket, a seat designs the fix, "you check the Stripe endpoint's event list once". No lesson or grant records him doing it (searched all non-conflict lessons, the ledger archive and EXPIRING-GRANTS.md). That is an absence in those files only; he may have looked without writing it down.

**KS-1981.** The ticket was created by Kam's 11-04 ruling on KS-769 (card ks769-close-keep-owner-1104 = a, delivered: exclusion row on develop ed170905fddc names KS-1981). Earlier, secuura-mobile-dormant-fuse-lapses-1019b = a re-dated the exclusion. Neither rules keep, revive or remove.

**KS-2294.** Card 1123 ruled b, delivered 2026-11-23: originate shipped, auth HELD, no mail transport. PR 2285 (the pages) is merged. EXPIRING-GRANTS.md:24 notes KS-2275 waits on KS-2294's pages.

## Draft questions (for the OPEN items and the open halves)

- **KS-1387 (OPEN).** "Stuart's rebuild evidence (19 Oct) says a clean build still does not close KS-1387 on your criterion. Keep it open, or close it?" Options seen: close / keep open (the PR 1581 fix is merged). Default if no answer: keep open, nothing changes.
- **KS-678 (OPEN).** "PR 2190 adds a guard rule so URL examples must use a reserved example host. Is that the whole ticket, or must the 17 URLs already published on secuura.io also be fixed?" Options: close as whole / keep open for the 17 published URLs. Default: keep open.
- **KS-2322 (OPEN).** "Which of b1, b2 or b3 for the ratchet leg suite?" The options' text must be copied from Linear comment ddd017dc before it goes to him. Default: none stated; no build.
- **KS-1981 (OPEN).** "The mobile app audit exclusion lapses 2027-01-01. Keep it dormant (and re-date), revive the tree, or remove it?" Default if no answer by 2026-12-15: nothing changes and it stays open; at lapse the push gate scans the mobile tree (the 1019b card says 81 advisories, 2 critical) and may refuse pushes.
- **KS-1087 (open half).** "The read-only measure found no workflow-gated document types on either box. Close item 2 as out of scope (card option c), or build it anyway?" Default: stay as is (item 2 open, no build).
- **KS-1703 (open half).** "Your 16 Nov rule makes audit records and verification public to read. Are analytics exports and governance participants readable by anyone in the same company (a), or only the creator and admins (b)?" Default: company-wide stays, cross-company refused.
- **KS-1991 (open half).** "May a deploy seat run the one-time registry backfill on Kintsugi (demo only with Stuart's nod)?" Default: not run.
- **KS-2294 (open half).** "Kintsugi still cannot send email, so auth stays held. Set up a mail sender now (cost possible), or keep auth held?" Default: held.

## FOUND / TESTED / HOW

**FOUND.** See the table. Of the 8 tickets with no card carrying their key, two have a card by another route (KS-1981 via KS-769; KS-1933/1934 via the double-credit card) and one (KS-2294) via the mail-delivery card, found by topic search. Those three are not matches by key; the link is stated in each row.

**TESTED.** Matcher: regex `ks-?<n>(?!\d)` (ignore case) on card id and title only, after filtering `client_project` starting "Secuura" in code (591 of 1755 cards). Positive control: KS-2366 returned 5 Secuura cards (4 with "ks2366" in the id, as required, plus ks2366-pr2296-second-nogo-fix-or-accept-1129 which is status open). Negative control: the same pattern on `secuura-ks6780-x` and `KS-6780: y` returned False, `KS-678: z` True; no Secuura card id or title matched `ks-?67\d\d` at all. Every card described above was printed whole with `decision_queue.sh show`. Lessons: 351 files (non-conflict `.md` under learnings plus EXPIRING-GRANTS.md) searched with `KS-?<n>(?!\d)`.

**NOT TESTED.** Linear (no access: comment texts for KS-1384, 1385, 1511, 1387, 2322 were not read). Whether any ticket comment was posted after the dates shown. Whether any card ruled after 2026-11-29 morning. Cards matched only by topic words, other than those printed. Other clients' cards were filtered out before printing and none was read. Lessons 1814/1387/678/1807/1991/2322/1933/1934: zero matches by key.

**HOW.** PILES.tsv read with python csv; decisions.json read with python `-I`; `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>` for each kept card. **Instrument errors:** (1) my first grep over learnings failed on a zsh glob (`--include=*.md` unquoted), so I redid it in python; (2) the brief's CLARIFICATIONS.md path does not exist (1_Project_Definition holds architecture/, PROJECT.md and two roadmap HTML files), so source 4 was empty; (3) first output of `show` was cut at 1500-2600 characters in my terminal view, which may hide the tail of long blufs; the ruling lines and options I quote were all inside the visible part.
