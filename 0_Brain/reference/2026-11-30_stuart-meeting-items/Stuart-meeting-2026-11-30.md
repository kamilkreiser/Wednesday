# Secuura: items for the meeting with Stuart, Monday 30 Nov 2026

## BLUF

Fourteen items, and nothing read shows a live outage. Three most need Stuart in the room:

1. **KS-1385 and KS-1384:** tell him we choose (a), and settle his two anchor questions.
2. **Failed demo anchor (KS-2196):** it can only be re-sent from his side. Ask him to send it.
3. **KS-1688:** agree the transfer-issuer call that S organisation merges will need.

Settled, no need to reopen: the four merge rules (16 Nov) and instant key cutover (12 Nov).

## A. Decisions only Stuart can make

### 1. KS-2366: repairing stuck certifications on demo

**Ask:** if the chain lookup supports it, may we repair demo, and update demo to the fix?

**Why:** demo had 37 stuck certifications; the dry run would repair 36 and refuse 1, which needs a ruling before any apply. Kintsugi went from 10 stuck to 0. We still owe proof that the demo anchors are real.

**Not checked:** the chain lookup result. Get it before asking.

**Stuart's answer:** ______________________________________________

### 2. KS-2071: is a staker rewards product planned?

**Ask:** is it planned, yes or no?

**Why:** the reward routes have no table. Building it cannot be undone and would open routes with no owner check. You ruled on 6 Nov to bring this to him.

**Not checked:** whether the off switch has merged, or whether he already answered in person.

**Stuart's answer:** ______________________________________________

### 3. KS-1807: three scope choices left UNDECIDED

**Ask:** what should K do about these? `documents:revoke` is issued but nothing reads it. Reading anchors needs no scope. A provisioning key can still create broad keys directly.

**Why:** he has given S's side, and the card says none of these costs S either way. You ruled on 9 Nov to bring them to this meeting with him.

**Not checked:** whether the docs change has merged, and today's behaviour.

**Stuart's answer:** ______________________________________________

### 4. KS-239: the erasure decision assigned to him

**Ask:** is it still waiting, and on what?

**Why:** it is High and in Backlog. On 12 Aug we advised waiting for KS-291 first. KS-291 is no longer open.

**Not checked:** whether KS-291 was finished or cancelled.

**Stuart's answer:** ______________________________________________

## B. Waiting on Stuart or Peter, or owed to them

### 5. KS-1385 and KS-1384: his questions of 10 Nov

**Tell him:** KS-1385 is (a). S sends the identity block on the anchor call. By code reading, K needs no change.

**Ask:** on KS-1384, does a custody transfer make a chain anchor at all, and is the declare's on-chain hash the certification data hash? Give our answers if you have them.

**Why:** his side (PS-1651) waits on our choice. Neither ticket shows a reply.

**Not checked:** replies outside Linear. The KS-1384 question wording is from last week's list.

**Outcome:** ______________________________________________

### 6. Failed demo anchor anchor_c3d42601 (KS-2196)

**Ask:** please re-send it from S, using the same anchor call, document and content hash. We will watch and confirm.

**Why:** on 25 Nov the fix was on demo, the anchor was still failed and nothing was on chain. We have no way to re-queue it and no S key. His rows 131, 132, 134, 135 and 140 are waiting. KS-2365 (a 404 to an S anchor call on demo) is related and open.

**Not checked:** the anchor's state today, and whether he has already been told.

**Stuart's answer:** ______________________________________________

### 7. Connector re-key (KS-843, KS-2114)

**Ask:** when will S re-key the 7 oldest dev-ps keys?

**Why:** we answered his question: a rotated key keeps the erase scope and 3,000 requests an hour (code read only). Old keys with no connector id stay live until revoked by id. His KS-2114 answers of 24 Nov have no reply; thank him.

**Not checked:** whether S has re-keyed, and any live key.

**Stuart's answer:** ______________________________________________

### 8. His facts on KS-1696, KS-1693 and KS-1655

**Tell him:** what happens next.

**Why:** he sent facts on 19 and 20 Oct. All three are unassigned in Backlog. KS-1696 (High) lets the deletion log of every tenant be read.

**Not checked:** whether a fix exists under another ticket.

**Outcome:** ______________________________________________

### 9. KS-1076: Peter's browser test proposal

**Ask:** can Peter do one Playwright run on a local slot, and which command is the documented one, `npm test` or `test:all`?

**Why:** it is Urgent. Peter wrote on 12 Nov that there is no recorded run since 7 Sep, and suggested the automated pipeline half waits for GitHub Actions.

**Not checked:** any run not recorded on the ticket.

**Outcome:** ______________________________________________

## C. Things Stuart should know

### 10. KS-1688: new version access check and S organisation merges

**Tell him:** the check is merged, not yet deployed. After an S organisation merge, the surviving organisation's version calls on the old documents will be refused until we build the receiving end of S's transfer-issuer call. S falls back to its flat anchor. We need to agree that call. A verified recipient will also be allowed to make versions, in a later change.

**Why:** it closes a High access gap. You ruled today to merge first and build the receiving end second. Demo still needs its nod.

**Not checked:** whether a ticket exists for the receiving end, and what any box runs now.

**Outcome:** ______________________________________________

### 11. Access rules that change what callers can do

**Tell him:** shared configuration, including connector document types, becomes platform admin only (KS-2314). An issuing connector reads owner-less certification records through the certification route only (KS-1695). Data exports become creator and administrators only (KS-1703).

**Ask:** does S read certifications through the general documents route?

**Why:** any of these could refuse a call that works today.

**Not checked:** what is merged or deployed for each.

**Stuart's answer:** ______________________________________________

### 12. Account mail and the invite fix (KS-2294, KS-2272)

**Tell him:** originate was ruled to ship to Kintsugi without mail, sign-in service changes stayed held, and mail delivery is still open.

**Why:** the fix for claiming an invited account by email alone (KS-2272, High) is still In Progress. KS-2294 is now High. KS-2275 is no longer open.

**Not checked:** the state of the missing email link pages, and what the boxes run today.

**Outcome:** ______________________________________________

### 13. Issued customer packages (KS-1410, KS-2104)

**Ask:** was any customer package ever generated by the mcp-server package generator?

**Why:** our fix does not reach issued packages. They could expose the hash of a server file, not its contents.

**Not checked:** how many packages exist, and whether the fix has merged.

**Stuart's answer:** ______________________________________________

## D. Long-term topics

### 14. His other open tickets

**Ask:** which to schedule and which to close?

- KS-135: Platform S "S+" refactor
- KS-101: move K billing onto S's Stripe
- KS-139: upload S's test suite
- KS-188 (High) and KS-61: OpenAPI links and docs gaps
- KS-441: Akto scan speed (Blocked)
- KS-1366: pull request template

**Why:** with KS-239 (item 4), these are the 8 open tickets assigned to him. Also mention KS-1387: we will run one clean build, then bring him the close.

**Not checked:** whether that build has run.

**Stuart's answer:** ______________________________________________

## Sources and limits

- Compiled on Monday 30 Nov 2026 from Linear, team KS, snapshot read that morning: 847 open issues, all pages read. Also decision cards, Wednesday's pickup block and last week's list.
- Full working with every source: `0_Brain/reference/2026-11-30_stuart-meeting-items/items.md`.
- Not read: WhatsApp, email or anything said in person. GitHub and the boxes were not checked.
- Not checked, by item: (1) chain lookup result; (2) off switch merge, any spoken answer; (3) docs merge, today's behaviour; (4) how KS-291 ended; (5) replies outside Linear, KS-1384 wording; (6) anchor state today, whether he was told; (7) S re-key, live keys; (8) fixes elsewhere; (9) unrecorded test runs; (10) receiving end ticket, deployed state; (11) merge and deploy state; (12) email pages, deployed state; (13) package count, fix merge; (14) clean build.
- The newest comment on KS-772, which bears on item 6, is unmeasured because it has more comments than were read.
