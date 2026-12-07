# Items for Kam's meeting with Stuart (compiled Mon 7 Dec 2026, read-only)

**BLUF:** Fourteen items, and nothing read shows a live outage. The three that most need Stuart in the room: (1) tell him your KS-1385 choice, (a), and close off his KS-1384 questions, because neither ticket shows a reply since 10 Nov; (2) KS-1688: the new access check was running on Kintsugi on 1 Dec, and the fix for S organisation merges needs S's half and an agreed call; (3) demo: his failed anchor can only be re-sent from his side (a seat's measure, 25 Nov), and repairing the stuck certifications there needs his nod.

**How measured.** Linear, team KS, snapshot read 7 Dec 08:00:34 +1100. "Open" means: team KS, state type not completed and not canceled, pages of 20 followed until hasNextPage was false (43 pages). 842 open issues: 694 on the board account, 140 unassigned, 8 Stuart, 0 Peter. Positive control: the Stuart filter matches by name or email substring and returns 8. The Peter zero is a real zero only on that control and on Peter being known to be assigned nothing. 60 open issues have a newest comment from a human who is not the board account (Peter 46, Stuart 14). Newest comment is the last of up to 50 comments per issue, sorted by update time. KS-1868, KS-772 and KS-485 have more comments than were read, so their newest comment is unmeasured. A search for newest comments by Stuart or Peter dated 25 Nov or later found two, both Stuart's (KS-2397 and KS-329). A seat's code finding quoted from a card is the seat's read, not run.

## A. Decisions only Stuart can make

1. **Demo: his failed anchor needs a re-send from S, and the stuck certifications need his nod to repair.** Ask Stuart to re-send `anchor_c3d42601` from S, and whether we may repair demo and update it to the fix if the chain check supports it.
Why: a seat measured on 25 Nov that the anchor fix was running on demo, the anchor was failed and nothing had landed on chain. There is no requeue route. The re-send is the same `POST /api/anchors` call, same document and content hash, with S's connector key, which we do not hold. He says S rows 131, 132, 134, 135 and 140 are parked. Separately, demo had 37 stuck certifications on 29 Nov. A dry run would repair 36 and refuse 1. The repair script's own rule needs proof first, and you ruled a read-only chain lookup on 30 Nov. A refused row is a stop for your ruling before any repair. Demo's recorded build was 52 commits behind the fix on 29 Nov.
Source: KS-2196 In Progress, Urgent, board account, newest comment Stuart 2026-11-24 06:05Z; card `secuura-demo-pk-anchor-only-stuart-can-resend-1125` (withdrawn, not ruled; its measures are the seat's); KS-2365 (demo answered 404 to an S anchor call) Backlog, Medium, unassigned, no comments; KS-2366 In Progress, Medium, newest comment board account 2026-11-25 23:24Z; card `secuura-ks2366-repair-demo-1129` ruled **a** 2026-11-29 22:47; card `secuura-ks2366-demo-chain-lookup-before-stuart-1129` ruled **a** 2026-11-30 06:55.
**Measured** for ticket states and card figures (seat measures). **Unmeasured:** the chain lookup result (not found in the inputs, so check before asking for the repair nod); the anchor's state today; whether Stuart has already been told how to re-send (KS-772 newest comment unmeasured).

2. **KS-2071: is a staker rewards product planned?** Ask Stuart, yes or no.
Why: the staking reward routes have no database table. Adding one is a migration that cannot be undone and would open routes with no role or owner check. You ruled on 6 Nov to bring this to him.
Source: KS-2071 In Progress, High, board account, newest comment board account 2026-11-06 18:28Z (PR 2067 puts the routes behind an off-by-default flag, not merged at that time); card `secuura-ks2071-is-a-staker-rewards-product-planned-1106` ruled **a** 2026-11-06 21:04.
**Measured** for the card and ticket (code finding is the seat's read, not run). **Unmeasured:** whether PR 2067 has merged; whether Stuart has answered in person.

3. **Platform K payment work is being retired: what happens to KS-101 and the metering tickets?** Ask Stuart whether KS-101 (move K billing onto S's Stripe) should close, and whether S uses or wants K's metering feed.
Why: you ruled on 30 Nov to retire K's payment work. The open double-credit fix was closed unmerged and 11 more tickets were ruled for retirement; none of them is in today's open list. Left out of that batch: 5 metering tickets (a metering feed was written for S), 3 with Stuart or Peter on them including KS-101, and 6 only partly about payment. Whether any box takes real payments through K is not established.
Source: cards `secuura-platform-k-payment-tickets-retire-1130` **a** 2026-11-30 10:12 and `secuura-platform-k-payment-retire-batch-1130` **a** 2026-11-30 10:52; KS-101 Backlog, Medium, assignee Stuart, newest comment board account 2026-06-03 (25 May decision: billing goes through S, and the work stays with Stuart).
**Measured** for the rulings, KS-101 and the 11 being absent from the open list. **Unmeasured:** whether S reads the metering feed; whether any box takes real payments.

4. **KS-1807: three scope choices were ruled to go to the meeting with Stuart.** Ask him to agree the K side: `documents:revoke` is still issued on keys although nothing reads it; anchor reads have no scope check; a provisioning key can still mint keys directly with a broad set of scopes.
Why: he has answered S's side, and the card says each choice costs S nothing either way. The docs keep all three marked UNDECIDED until the meeting.
Source: KS-1807 In Progress, Urgent, board account, newest comment board account 2026-11-09 08:12Z (PR 2135, awaiting review then); cards `secuura-ks1807-undecided-k-side-1109` **a** 2026-11-09 17:21 and `secuura-ks1807-lines-2to4-kept-undecided-1109` **a** 2026-11-09 20:21.
**Measured** for the cards and ticket. **Unmeasured:** whether PR 2135 has merged; today's code behaviour on the three lines.

5. **KS-239: the erasure decision assigned to Stuart.** Ask him whether it is still waiting, and on what.
Why: it is High and in Backlog. The newest comment (12 Aug) advised not seeking sign-off until KS-291 was built, because the per-person key it assumes did not exist. KS-291 is not in today's open list, so that reason may have moved.
Source: KS-239 Backlog, High, assignee Stuart, newest comment board account 2026-08-12 07:50Z; KS-291 absent from `board_open.jsonl`.
**Measured** for states. **Unmeasured:** whether KS-291 was completed or canceled; whether the mechanism exists now.

## B. Things waiting on Peter or Stuart (or owed to them)

6. **KS-1385 and KS-1384: Stuart's questions of 10 Nov show no reply on the tickets.** Tell him KS-1385 is (a): S sends the identity block on the anchor call. Then settle his two KS-1384 questions.
Why: the card quotes him: "S holds its side (PS-1651) until you choose." You ruled (a) on 29 Nov. By a seat's code read, (a) needs no change on K. The choice goes to him from you. His KS-1384 questions, as recorded on 23 Nov: does a custody transfer write a chain anchor at all, and is the declare's on-chain hash (`6455da02...`) the certification data hash.
Source: KS-1385 In Progress, High, newest comment Stuart 2026-11-10 07:22Z; KS-1384 In Progress, High, newest comment Stuart 2026-11-10 06:41Z; card `secuura-ks1385-version-anchor-identity-a-or-b-1129` **a** 2026-11-29 22:48; prior items (30 Nov) item 5.
**Measured** for ticket states, authors and the ruling. **Unmeasured:** whether you have already told him outside Linear. The KS-1384 question wording is carried from an earlier list.

7. **KS-1688: your answer on organisation merges is now on the ticket, and K's half is not built.** Ask Stuart whether S's half (a "transfer issuer" call before it versions) is filed, and agree the shape of that call.
Why: the board account posted your 20 Oct choice on 6 Dec. K's receiving end is KS-2383, Backlog. The access check was running on Kintsugi on 1 Dec. Until both halves exist, after an S organisation merge the surviving organisation's new-version calls on the dissolved organisation's documents are refused, and S falls back to its flat anchor. Demo still needs its nod for this check.
Source: KS-1688 In Progress, High, unassigned, newest comment board account 2026-12-06 02:42Z; KS-2383 Backlog, Medium, board account, no comments; cards `secuura-ks1688-merge-gate-before-receiving-end-1130` **a** 2026-11-30 06:55 and `secuura-ks1688-stuart-line-merge-edge-1201` **b** 2026-12-01 18:02.
**Measured** for the tickets and rulings; the Kintsugi state is from the 1 Dec card. **Unmeasured:** whether S's half is filed (S's board is not in the inputs); what demo runs.

8. **Connector re-key: his question is answered, and the 7 oldest dev-ps keys need a date.** Ask Stuart to agree who runs the rotate for those keys, and when.
Why: the board account answered on 24 Nov that a rotated key carries `subjects:erase` and 3,000 requests an hour (code read, no live key read). The 25 Nov card had recorded that S would do nothing until then. Stuart says 7 of 12 dev-ps organisation keys predate stored connector ids, and that S never calls rotate: a platform admin does. By a seat's code read, such an old key stays live after a rotate until it is revoked by its id. His KS-2114 answers show no reply.
Source: KS-843 In Progress, Medium, newest comment board account 2026-11-24 23:15Z; KS-2114 Backlog, High, newest comment Stuart 2026-11-24 06:05Z; cards `secuura-rotated-key-erase-scope-1125` **a** 2026-11-25 06:57 and `secuura-rotated-key-reply-to-stuart-1125` **a** 2026-11-25 09:57.
**Measured** for comments and cards. **Unmeasured:** whether the keys have been re-keyed; live keys on any host.

9. **Stuart's comments that show no reply from us.** Tell him what happens next, starting with KS-2397.
Why: KS-2397 (demo verify says a new version is anchored before its anchor is confirmed): he gave the screenshot time on 2 Dec and said "cause 2 is the one to check first". KS-329 (post-quantum sign-in tokens): he posted S's side on 3 Dec UTC. KS-1696 (High, one read returns every tenant's deletion log), KS-1693 and KS-1655: S's facts have sat since 19 and 20 Oct, and all three are unassigned.
Source: KS-2397 Backlog, Medium, board account, newest comment Stuart 2026-12-02 09:18Z; KS-329 Backlog, High, board account, newest comment Stuart 2026-12-03 20:21Z; KS-1696 Backlog, High, newest Stuart 2026-10-20 05:40Z; KS-1693 Backlog, Medium, newest Stuart 2026-10-20 02:10Z; KS-1655 Backlog, Low, newest Stuart 2026-10-19 09:56Z.
**Measured** for states and authors. **Unmeasured:** whether anyone is checking KS-2397; whether a fix exists under another ticket; the end of the KS-329 comment, which is cut off in the snapshot.

10. **Two test agreements: Peter's local browser run (KS-1076) and a seventh pre-push check (KS-630).** Ask Stuart to help get one local Playwright (browser test) run agreed with Peter, and whether he agrees to adding the status-page security probe to every developer's push.
Why: KS-1076 is Urgent. Peter wrote on 12 Nov that the browser suite has no recorded run since 7 Sep and suggested the CI half wait in KS-418. KS-630 was ruled to be agreed at the meeting before it is built, because it changes everyone's push.
Source: KS-1076 Todo, Urgent, newest comment peter@obeden.com 2026-11-12 08:29Z; KS-630 Backlog, Medium, newest comment board account 2026-11-09 03:33Z.
**Measured** for the tickets. **Unmeasured:** whether a run has happened without a ticket comment.

## C. Things Stuart should know

11. **Where develop and Kintsugi stand.** Tell him: (a) a security lockfile update (PR 2302), which was needed to unblock Secuura pushes, merged on 6 Dec; (b) PR 2304, PR 2305 and PR 2306 also merged and are waiting for a Kintsugi deploy; (c) a CI image build fails for originate, migrations and demo-service (KS-2400); (d) when the new sign-in code ships to Kintsugi, its 3 organisation admins lose user management, which then sits with the 2 system admins.
Why: he and Peter share these. Sign-in waits on mail being set up (KS-2294). Work was paused from the evening of 1 Dec to 6 Dec on a usage limit. The deploy waits on your open grants card.
Source: pickup block (merges carried, not re-read on GitHub; no seat live); card `secuura-grants-reask-after-stop-1206` (open); card `secuura-kintsugi-orgless-admins-after-signin-1130` **a** 2026-12-01 06:35; KS-2400 Backlog, No priority, unassigned, created 2026-12-06, no comments; KS-2294 In Progress, High, newest comment board account 2026-11-29 09:25Z.
**Measured** for cards, tickets and the pickup block. **Unmeasured:** GitHub state today; whether KS-2400 affects local builds; what Kintsugi runs today.

12. **Access rules you have ruled, with two things only he may know.** Tell him: five kinds of shared configuration become platform admin only (KS-2314); data exports become readable by the creator and administrators only (KS-1703); on records with no owner, an issuing connector reads its certification through the certification route, not the documents route (KS-1695). Ask: does S read certifications through the documents route, and has any customer package ever been generated by the mcp-server package generator?
Why: the first could refuse calls that work today. Packages already issued keep a hole that returns the hash of a server file, not its contents, and our deploys do not reach them.
Source: cards `secuura-platform-config-who-may-write-ks2314-1122` **a** 2026-11-23 10:13, `secuura-ks1703-same-company-export-reads-1129` **b** 2026-11-29 22:48, `secuura-ks1695-gap2-certification-rows-issuer-1129` **a** 2026-11-29 22:47, `secuura-ks1410-issued-packages-keep-hole-1107` **a** 2026-11-08 20:32; KS-1695 In Progress, High, newest comment board account 2026-11-03; KS-2104 Backlog, Medium, newest comment board account 2026-11-22 13:04Z; KS-2314 absent from the open list.
**Measured** for the rulings. **Unmeasured:** what is merged or deployed for each; whether S uses the documents route; how many packages exist.

## D. Long-term topics

13. **Three product questions parked for this meeting.** Ask: when should the certification model start (KS-602); should an organisation be a hard wall between documents (KS-621); has S started its privacy token (KS-304)?
Why: each ticket records that it waits on a meeting or a status check. K's work on KS-304 waits for S to go first.
Source: KS-602 Backlog, High; KS-621 Backlog, Medium; KS-304 Backlog, High; each newest comment board account 2026-11-09.
**Measured** for the ticket text. **Unmeasured:** whether any was answered at an earlier meeting.

14. **Stuart's other open tickets.** Ask which to schedule and which to close.
KS-135 (S+ refactor, Todo, Medium). KS-139 (upload S's test suite, Backlog, Medium). KS-188 (OpenAPI links, Todo, High). KS-61 (OpenAPI docs gaps, Todo, Medium). KS-441 (Akto scan speed, Blocked, Medium; newest comment Peter 28 Sep). KS-1366 (PR template, In Progress, No priority). KS-101 is item 3 and KS-239 is item 5. Also KS-1387 (clean build, In Progress, High, board account): you ruled one no-cache build, then close with a line for him.
Why: together with items 3 and 5, the first six are the 8 tickets assigned to him.
Source: `board_summary.json` Stuart list (8 of 8); KS-1387 newest comment Stuart 2026-10-19 06:37Z; card `secuura-ks1387-close-or-cold-build-1129` **a** 2026-11-29 22:48.
**Measured** for states. **Unmeasured:** whether the no-cache build has run.

**Settled, not an item:** the four merge rules Stuart agreed on 16 Nov (carried from earlier lists, not re-read). Instant key cutover with no grace period, ruled by Stuart on 12 Nov (carried from the 30 Nov list). Your merge-edge answer on KS-1688, now written on the ticket.

## Not verified / limits
- No WhatsApp, email or in-person history was read. Any item may already have been raised or answered there, including at the 30 Nov meeting.
- GitHub was not read. Merge facts come from the pickup block, cards or ticket comments.
- What is deployed on any box today was not checked.
- Newest comment on KS-772, KS-485 and KS-1868 is unmeasured.
- Some long comments are cut off in the snapshot (KS-1384, KS-329, KS-2114, KS-2397).
- Only cards relevant to these items were opened, not every card in the index.
- Peter has no assigned open issues on the stated control. Item 10 is the one item of Peter's carried here.
