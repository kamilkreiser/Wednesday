# Items for Kam's meeting with Stuart (compiled Monday 30 Nov 2026, read-only)

**BLUF:** Fourteen items, and nothing read shows a live outage. The three that most need Stuart in the room: (1) tell him your KS-1385 choice, (a), because his side has been waiting since 10 Nov, and close off his two KS-1384 questions; (2) his failed demo anchor (KS-2196) can only be re-sent from his side, by a seat's measure on 25 Nov; (3) the new KS-1688 access check will refuse some Platform S calls after an organisation merge until a transfer-issuer call is agreed and built.

**How measured.** Linear, team KS, snapshot read 30 Nov 08:00:38 +1100. "Open" means: team KS, state type not completed and not canceled, pages of 20 followed until hasNextPage was false (43 pages). 847 open issues: 706 on the board account, 133 unassigned, 8 Stuart, 0 Peter. Positive control: the Stuart filter matches by name or email substring and returns 8; the Peter zero is a real zero only on that control and on Peter being known to be assigned nothing. 59 open issues have a newest comment from a human who is not the board account (Peter 46, Stuart 13). Newest comment is the last of up to 50 comments per issue, sorted by update time. KS-1868, KS-772 and KS-485 have more comments than were read, so their newest comment is unmeasured. Card facts come from the staged decision cards. A seat's code finding quoted from a card is the seat's read, not run.

## A. Decisions only Stuart can make

1. **KS-2366: demo has 37 stuck certifications, and repairing them needs Stuart's nod.** Ask Stuart whether, if the chain lookup supports it, we may repair demo, and whether demo may be updated to the fix.
Why: the repair took Kintsugi from 10 stuck to 0. On demo the dry run would repair 36 and refuse 1. The script's own rule needs proof that anchoring was not in demo mode (shown for 8 of the 37) or that the transactions are on chain (not checked at the 29 Nov card). Kam ruled on 30 Nov: one read-only chain lookup first, then the numbers and a draft line for Stuart. Demo's recorded build was 52 commits behind the fix on 29 Nov. A refused row is a stop for a ruling before any apply. The KS-1991 registry backfill on demo would also be its own card with his nod.
Source: KS-2366 In Progress, Medium, board account, newest comment board account 2026-11-25 23:24Z; card `secuura-ks2366-repair-demo-1129` ruled **a** 2026-11-29 22:47; card `secuura-ks2366-demo-chain-lookup-before-stuart-1129` ruled **a** 2026-11-30 06:55; card `secuura-ks1991-registry-backfill-kintsugi-1129` ruled **a** 2026-11-29 22:49; pickup block (Seat D 92nd live on the lookup, plan question not yet in).
**Measured** for the card figures (seat measures). **Unmeasured:** the lookup result (not in the inputs at staging), so check for it before asking.

2. **KS-2071: is a staker rewards product planned?** Ask Stuart, yes or no.
Why: the reward routes have no table. Adding it is a migration that cannot be undone and would switch on routes with no role or owner check. The card says the routes go behind a flag that is off by default. Only the product owner knows whether rewards are planned. It was on the 23 Nov list and no answer is on record in the inputs.
Source: KS-2071 In Progress, High, board account, newest comment board account 2026-11-06 18:28Z (PR 2067, not merged at that time); card `secuura-ks2071-is-a-staker-rewards-product-planned-1106` ruled **a** 2026-11-06 21:04 (take it to the meeting with Stuart).
**Measured** for the card and ticket (code finding is the seat's read, not run). **Unmeasured:** whether PR 2067 has since merged, and whether Stuart answered in person.

3. **KS-1807: three scope choices were ruled to go to the meeting with Stuart.** Ask Stuart to agree the K side on three lines: `documents:revoke` stays minted although nothing reads it; anchor reads have no scope check; a provisioning key can still mint keys directly with a broad scope set.
Why: Stuart answered S's side on 9 Nov and the card says each choice costs S nothing either way. The docs keep them marked UNDECIDED until the meeting. These were not on the 23 Nov list.
Source: KS-1807 In Progress, Urgent, board account, newest comment board account 2026-11-09 08:12Z (PR 2135, awaiting review then); cards `secuura-ks1807-undecided-k-side-1109` ruled **a** 2026-11-09 17:21 and `secuura-ks1807-lines-2to4-kept-undecided-1109` ruled **a** 2026-11-09 20:21.
**Measured** for the cards and ticket. **Unmeasured:** whether PR 2135 has merged, and today's code behaviour on the three lines.

4. **KS-239: the erasure decision assigned to Stuart.** Ask him whether it is still waiting, and what it now waits on.
Why: it is High and in Backlog. The newest comment (12 Aug) advised not asking for sign-off until KS-291 was built, because the per-person key mechanism the decision assumes did not exist. KS-291 is no longer in the open list, so that reason may have moved.
Source: KS-239 Backlog, High, assignee Stuart, newest comment board account 2026-08-12 07:50Z; KS-291 absent from `board_open.jsonl` (control: the same kind of search found KS-1701).
**Measured** for states. **Unmeasured:** whether KS-291 was completed or canceled, and whether the mechanism exists now.

## B. Things waiting on Peter or Stuart (or owed to them)

5. **KS-1385 and KS-1384: Stuart's questions of 10 Nov have no reply on the tickets.** Tell him KS-1385 is (a): S sends the identity block on the anchor call. Then settle his two KS-1384 questions.
Why: his words, quoted in the card: "S holds its side (PS-1651) until you choose." Kam ruled (a) on 29 Nov. By a seat's code read, (a) needs no change on K. No agent posts on this; the choice goes to him from Kam. On KS-1384, the 23 Nov list recorded the questions as: does a custody transfer emit a chain anchor at all, and is the declare's on-chain hash (`6455da02...`) the certification data hash.
Source: KS-1385 In Progress, High, newest comment Stuart 2026-11-10 07:22Z; KS-1384 In Progress, High, newest comment Stuart 2026-11-10 06:41Z; card `secuura-ks1385-version-anchor-identity-a-or-b-1129` ruled **a** 2026-11-29 22:48; prior items (23 Nov) item 4.
**Measured** for ticket states, authors and the ruling. **Unmeasured:** whether Kam has already sent (a) or answered outside Linear. The snapshot cuts the KS-1384 comment before its questions, so their wording is from last week's list. No answer to them is in the inputs.

6. **KS-2196: Stuart asked us to re-send demo anchor `anchor_c3d42601`, and only his side can.** Tell him to re-send from S: the same `POST /api/anchors` call, same document and content hash, with S's connector key. Then we watch.
Why: a seat measured on 25 Nov that the fix was running on demo, the anchor was failed and nothing had landed on chain. There is no requeue route and we hold no such key. S's visits are reads only, so waiting does nothing. He says S rows 131, 132, 134, 135 and 140 are parked. He asked for the re-send time and transaction hash. Related: KS-2365, where demo answered 404 to an S anchor call on 20 Nov.
Source: KS-2196 In Progress, Urgent, newest comment Stuart 2026-11-24 06:05Z; KS-772 Todo, High, comments capped (Stuart's 2026-11-24 06:01Z request is the latest read); card `secuura-demo-pk-anchor-only-stuart-can-resend-1125`, **withdrawn**, not ruled (created 25 Nov 07:22; its measures are the seat's); card `secuura-demo-pk-anchor-resubmit-1125`, withdrawn; KS-2365 Backlog, Medium, unassigned, no comments.
**Measured** on 25 Nov by a seat. **Unmeasured:** the anchor's state today; whether Stuart has been told (KS-772 newest comment unmeasured; the card gives no reason for its withdrawal).

7. **Connector re-key: his rotated-key question is answered, and his KS-2114 answers have no reply.** Ask Stuart when S will re-key the 7 oldest dev-ps keys, and thank him for the KS-2114 facts.
Why: the board account posted on KS-843 that a rotated key carries `subjects:erase` and 3,000 requests an hour (a code read; no live key read). The 25 Nov card records that S would do nothing until this was answered. Stuart says 7 of 12 dev-ps organisation keys predate stored connector ids; by the card's code read, such a key stays live after a rotate until revoked by its id. He ruled instant cutover with no grace period on 12 Nov (recorded on KS-577, 24 Nov). The 25 Nov card also records that the erase route did not yet enforce the scope.
Source: KS-843 In Progress, Medium, newest comment board account 2026-11-24 23:15Z; KS-2114 Backlog, High, newest comment Stuart 2026-11-24 06:05Z; KS-577 In Review, High, newest comment Stuart 2026-11-24 06:05Z; KS-576 Todo, High (Kam ruled grant-driven shape, card `secuura-ks576-bulk-rekey-shape-1109` **a**; sizing not started per its 9 Nov comment); cards `secuura-rotated-key-erase-scope-1125` **a** and `secuura-rotated-key-reply-to-stuart-1125` **a**.
**Measured** for comments and cards. **Unmeasured:** whether S has re-keyed; live keys on any host.

8. **Stuart's facts on KS-1696 (High), KS-1693 (Medium) and KS-1655 (Low) still sit unanswered on unassigned Backlog tickets.** Tell him what happens next.
Why: he supplied S's facts on 19 and 20 Oct. KS-1696 reads every tenant's deletion log. The fourth ticket from last week, KS-1688, has moved (item 10).
Source: KS-1696, KS-1693, KS-1655: each Backlog, unassigned, newest comment Stuart (20 Oct 05:40Z, 20 Oct 02:10Z, 19 Oct 09:56Z).
**Measured** for states. **Unmeasured:** whether a fix exists under another ticket.

9. **KS-1076: Peter's proposal of 12 Nov still has the last word.** Ask Stuart to help get Peter's agreement to one local slot Playwright run, and confirm the documented end-to-end test command.
Why: it is Urgent. Peter wrote that the browser suite has no recorded run since 7 Sep and suggested the CI half wait in KS-418 until GitHub Actions is back.
Source: KS-1076 Todo, Urgent, board account, newest comment peter@obeden.com 2026-11-12 08:29Z; prior items (23 Nov) item 5 (command question: `npm test` or `test:all`).
**Measured** for the ticket. **Unmeasured:** whether a run has happened without a ticket comment; the command question is carried from last week.

## C. Things Stuart should know

10. **KS-1688: the access check on new versions is merged, and S organisation merges need a call that does not exist yet.** Tell him: until K's receiving end for S's transfer-issuer call is built, a surviving organisation's version calls on a dissolved organisation's documents are refused once the check is deployed, and S falls back to its flat anchor. Ask to agree the contract.
Why: it closes a High cross-tenant gap. Kam ruled on 30 Nov to merge the check first and build the receiving end second. The card says no contract with S has been seen. Kam also ruled that a verified recipient may version an owned document, as a second change after this one. Kintsugi gets the check under Kam's standing words; demo still needs its nod.
Source: KS-1688 In Progress, High, unassigned, newest comment Stuart 2026-10-20 02:10Z; cards `secuura-ks1688-merge-gate-before-receiving-end-1130` **a** 2026-11-30 06:55 and `secuura-ks1688-recipient-may-version-1130` **b** 2026-11-30 06:55; pickup block (PR 2298 squash c3c630d31525 on develop; "NOTHING DEPLOYED"; recipient brief still being drafted).
**Measured** for the merge (pickup) and rulings. **Unmeasured:** whether a receiving-end ticket exists; what any box runs now.

11. **Access rules Kam has ruled that change what callers can do.** Tell him: (a) five kinds of shared configuration, including each connector's allowed document types, become platform admin only (KS-2314); (b) on owner-less certification records, the issuing connector reads through the certification route, not the general documents route (KS-1695); (c) data exports become readable by the creator and administrators only, not company-wide (KS-1703). Ask whether S reads certifications through the documents route.
Why: any of these could refuse a call that works today. Whether S uses the documents route for certifications is unmeasured.
Source: cards `secuura-platform-config-who-may-write-ks2314-1122` **a** 2026-11-23 10:13, `secuura-ks1695-gap2-certification-rows-issuer-1129` **a** 2026-11-29 22:47, `secuura-ks1703-same-company-export-reads-1129` **b** 2026-11-29 22:48; KS-1695 In Progress, High; KS-1703 In Progress, No priority; KS-2314 not in the open list.
**Measured** for the rulings. **Unmeasured:** what is merged or deployed for each; whether KS-2314 was completed or canceled.

12. **Account mail is still the open piece behind the invite fix (KS-2294, KS-2272).** Tell him: originate was ruled to ship to Kintsugi without mail on 23 Nov, auth stayed held, and mail delivery on the boxes is still open.
Why: KS-2272 (register claiming an invited account on an email match alone) is High and still In Progress. Moved since last week: KS-2294 is now High, and KS-2275 is no longer open.
Source: KS-2294 In Progress, High, newest comment board account 2026-11-29 09:25Z (quotes the 23 Nov ruling and a 27 Nov deploy record with auth held at `d4ffc8308249`); KS-2272 In Progress, High, newest comment board account 2026-11-20 01:11Z; KS-2275 absent from the open list.
**Measured** for ticket text. **Unmeasured:** the state of the three missing pages (the comment is cut off in the snapshot); what the boxes run today.

13. **KS-1410 / KS-2104: customer packages already issued may keep the server-file hash hole.** Ask whether any customer package was ever generated by the mcp-server package generator.
Why: the fix does not reach packages already issued. A caller could get the hash of a server file, not its contents, sent upstream.
Source: card `secuura-ks1410-issued-packages-keep-hole-1107` **a** 2026-11-08 20:32; KS-2104 Backlog, Medium, newest comment board account 2026-11-22 13:04Z; KS-1410 In Progress, High.
**Measured** for the card and states. **Unmeasured:** how many packages exist; whether PR 2059 merged. Asked on the 23 Nov list; no answer on record.

**Settled, not an item:** the four merge rules Stuart agreed on 16 Nov (prior items, item 10; not re-read today). Instant key cutover, ruled by Stuart 12 Nov (KS-577, his comment 24 Nov).

## D. Long-term topics

14. **Stuart's other seven open tickets.** Ask which to schedule and which to close.
KS-135 (S+ refactor, Todo, Medium, no comments). KS-101 (K billing onto S's Stripe, Backlog, Medium; decided 25 May that the work stays with him). KS-139 (upload S's test suite, Backlog, Medium, no comments). KS-188 (OpenAPI links, Todo, High). KS-61 (OpenAPI docs gaps, Todo, Medium). KS-441 (Akto throughput, Blocked, Medium; newest comment Peter 28 Sep). KS-1366 (PR template, In Progress, No priority). Also KS-1387 (clean build failure, In Progress, High, board account): Stuart wrote on 19 Oct that his warm-cache rebuild does not close it. Kam ruled on 29 Nov: one no-cache build, then close with a line for him.
Why: the eighth ticket assigned to him is KS-239 (item 4).
Source: `board_summary.json` Stuart list (8 of 8); KS-1387 newest comment Stuart 2026-10-19 06:37Z; card `secuura-ks1387-close-or-cold-build-1129` **a** 2026-11-29 22:48.
**Measured** for states. **Unmeasured:** whether the no-cache build has run.

## Not verified / limits
- No WhatsApp, email or in-person history was read. Any item may already have been raised there, including last week's.
- GitHub was not read. Merge facts come from the pickup block, cards or ticket comments.
- What is deployed on any box today was not checked.
- Newest comment on KS-772, KS-485 and KS-1868 is unmeasured.
- Some long comments are cut off in the snapshot (KS-1384 questions, KS-2294 item 1, KS-2114 demo keys).
- Only cards relevant to these items were opened, not every card in the index.
- Peter has no assigned open issues on the stated control. Item 9 is the one waiting item of his carried here; his other comments were not all reviewed.
- Last week's item on the 19 Oct list is dropped: nothing read today re-measures it. KS-1384 is covered in item 5.
- Last week's demo nod item is replaced by item 1. The 33-merge count was not re-measured.
