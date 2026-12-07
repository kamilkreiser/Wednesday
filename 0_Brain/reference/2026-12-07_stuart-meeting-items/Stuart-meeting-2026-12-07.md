# Secuura: items for the meeting with Stuart, Mon 7 Dec 2026

## BLUF

Fourteen items, and nothing read shows a live outage. Three most need Stuart in the room:

1. **KS-1385 and KS-1384:** give him choice (a) and settle his two questions from 10 Nov.
2. **KS-1688:** is S's half of the organisation merge call filed, and can we agree its shape?
3. **Demo:** ask him to re-send his failed anchor, and for a nod to repair the stuck certifications.

Settled, no need to reopen: the four merge rules (16 Nov), instant key cutover (12 Nov), and your merge answer on KS-1688, now written on the ticket.

## A. Decisions only Stuart can make

### 1. Demo: failed anchor and stuck certifications (KS-2196, KS-2366)

**Ask:** will he re-send `anchor_c3d42601` from S? If the chain check supports it, may we repair demo and update it to the fix?

**Why:** only S's key can re-send that anchor. Demo had 37 stuck certifications on 29 Nov. A dry run would repair 36 and refuse 1, and the refused one needs your ruling before any repair.

**Not checked:** the chain lookup result (look before asking), the anchor's state today, and whether he has been told how to re-send.

**Stuart's answer:** ______________________________________________

### 2. KS-2071: is a staker rewards product planned?

**Ask:** is it planned, yes or no?

**Why:** the reward routes have no database table. Adding one cannot be undone and would open routes with no role or owner check. You ruled on 6 Nov to bring this to him.

**Not checked:** whether the change that switches the routes off (PR 2067) has merged.

**Stuart's answer:** ______________________________________________

### 3. Retiring K payments: KS-101 and metering

**Ask:** should KS-101 (move K billing onto S's Stripe) close? Does S use or want K's metering feed?

**Why:** you ruled on 30 Nov to retire Platform K's payment work. KS-101 and the 5 metering tickets were left out of that batch.

**Not checked:** whether any box takes real payments through K.

**Stuart's answer:** ______________________________________________

### 4. KS-1807: three access choices for K

**Ask:** can we agree these?
- `documents:revoke` is still issued on keys, though nothing reads it.
- Anchor reads have no permission check.
- A provisioning key can still create keys with broad permissions.

**Why:** he has answered S's side, and none of the three costs S anything either way. The docs say UNDECIDED until this meeting.

**Not checked:** whether the docs change (PR 2135) has merged, and today's code.

**Stuart's answer:** ______________________________________________

### 5. KS-239: the erasure decision assigned to him

**Ask:** is it still waiting, and on what?

**Why:** it is High and in Backlog. In August we advised waiting for KS-291. KS-291 is no longer open.

**Not checked:** whether KS-291 was built or cancelled.

**Stuart's answer:** ______________________________________________

## B. Waiting on Stuart or Peter, or owed to them

### 6. His 10 Nov questions: KS-1385 and KS-1384

**Tell him:** KS-1385 is (a). S sends the identity block on the anchor call.

**Then settle KS-1384:** does a custody transfer write a chain anchor at all? Is the declare's on-chain hash the certification data hash?

**Why:** his side (PS-1651) waits on your choice, which you made on 29 Nov. Neither ticket shows a reply.

**Not checked:** whether you have already told him outside Linear.

**Outcome:** ______________________________________________

### 7. KS-1688: organisation merges

**Ask:** has S filed its half, a "transfer issuer" call before it makes a new version? Can we agree its shape?

**Why:** K's half (KS-2383) is not built. The new access check was on Kintsugi on 1 Dec. Until both halves exist, a merged organisation's new-version calls on the old organisation's documents are refused, and S falls back to its flat anchor.

**Not checked:** whether S's half is filed, and what demo runs.

**Stuart's answer:** ______________________________________________

### 8. Re-keying the 7 oldest dev-ps keys

**Ask:** who runs the key rotation, and when?

**Why:** we answered his question on 24 Nov: a new key keeps the erase permission and 3,000 requests an hour. Each old key may stay live until revoked by its id. Thank him for his KS-2114 answers.

**Not checked:** whether any key has been rotated. The answer comes from reading code, not live keys.

**Stuart's answer:** ______________________________________________

### 9. His comments with no reply from us

**Tell him:** what happens next on each.
- KS-2397: demo shows "anchored" before the anchor is confirmed. On 2 Dec he said which cause to check first.
- KS-329: S's side of the post-quantum sign-in work.
- KS-1696 (High, deletion log visible across tenants), KS-1693, KS-1655: unassigned since October.

**Not checked:** whether anyone is working on these under another ticket.

**Outcome:** ______________________________________________

### 10. Two test agreements (KS-1076, KS-630)

**Ask:** can he help get Peter's agreement to one local browser test run? Does he agree to adding a status-page security check to every developer's push?

**Why:** KS-1076 is Urgent, with no recorded browser run since 7 Sep. KS-630 waits for agreement at this meeting.

**Not checked:** whether a run has happened without a ticket note.

**Stuart's answer:** ______________________________________________

## C. Things Stuart should know

### 11. Where develop and Kintsugi stand

**Tell him:**
- The security update that unblocks pushes (PR 2302) merged on 6 Dec.
- PR 2304, 2305 and 2306 merged and still await a Kintsugi deploy.
- A CI image build is failing (KS-2400).
- When new sign-in ships to Kintsugi, its 3 organisation admins lose user management. The 2 system admins keep it.

**Why:** these affect shared code and a shared box. Work was paused from the evening of 1 Dec to 6 Dec on a usage limit.

**Not checked:** GitHub today, what Kintsugi runs, and whether KS-2400 affects local builds.

**Outcome:** ______________________________________________

### 12. Access changes, and two questions

**Tell him:**
- Shared platform configuration becomes platform admin only (KS-2314).
- Data exports become visible to their creator and administrators only (KS-1703).
- For records with no owner, an issuer reads its certification through the certification route only (KS-1695).

**Ask:** does S read certifications through the documents route? Has any customer package been generated by the mcp-server package generator?

**Why:** a working call could start being refused. Packages already issued can still reveal the hash of a server file, not its contents.

**Not checked:** what is merged or deployed, and how many packages exist.

**Stuart's answer:** ______________________________________________

## D. Long-term topics

### 13. Product questions parked for this meeting

**Ask:**
- KS-602: when should the certification model start?
- KS-621: should an organisation be a hard wall between documents?
- KS-304: has S started its privacy token? K waits for S to go first.

**Stuart's answer:** ______________________________________________

### 14. His other open tickets

**Ask:** schedule or close?
- KS-135: S+ refactor
- KS-139: upload S's test suite
- KS-188, KS-61: API documentation links and gaps
- KS-441: Akto security scan speed (Blocked)
- KS-1366: pull request template

**Also:** KS-1387 closes after one clean build, with a line to him.

**Not checked:** whether that clean build has run.

**Outcome:** ______________________________________________

## Sources and limits

- Compiled on Mon 7 Dec 2026 from Linear, team KS, read that day: 842 open issues, all pages read. Also used: decision cards and the pickup file.
- Full working with every source: `0_Brain/reference/2026-12-07_stuart-meeting-items/items.md`.
- Not read: WhatsApp, email or anything said in person. Any item may already have been raised there. GitHub and the servers were not checked.
- Marked "not checked" above:
  - Items 1 to 5: chain lookup, anchor state, PR 2067, real payments, PR 2135 and KS-291.
  - Items 6 to 10: replies outside Linear, S's half of the merge call, key rotation, other tickets and any unrecorded test run.
  - Items 11, 12 and 14: GitHub and server state, package count and the clean build.
- Card for this list: `secuura-stuart-meeting-items-1207` (not yet posted).
