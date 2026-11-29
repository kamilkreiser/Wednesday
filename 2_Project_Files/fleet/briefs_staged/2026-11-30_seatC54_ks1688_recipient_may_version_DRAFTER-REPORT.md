# DRAFTER REPORT: Seat C 54th brief (KS-1688, a verified recipient may version an owned document)

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_seatC54_ks1688_recipient_may_version.md
Drafter: claude-opus-5-5, read-and-draft only. Nothing built, run, sent, posted or committed. The one unintended write is disclosed under PROCESS (P1).

**RATING: BUILDABLE WITH NAMED QUESTIONS.** The code change is small and its place is clear. Option b's text settles 17 of the 20 cells in the brief's table. Two cells stay open, plus three decisions Wednesday should own before the seat plans:
- U2: a non-string recipient address (the read rule as written answers 500 there).
- U3: what an admitted recipient may put into the child. This is the most important question.
- Slot P: every OWNER-role self-signup holds the write scope.
- Slot K: a recipient can certify a child it minted.
- U4: the unbounded users read.

Each has a default in the STAMP.

## THE RECORD (numbered as commissioned)

**1. The code at develop c3c630d31525, read as git objects.**
- **The tree.** I read the objects in `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-k97-base`. Only s-k97-base, s-k97-b0 and s-k97-m2 return `commit` for c3c630d (I looped over every worktree). All three are PARTIAL clones: promisor true, filter blob:none. See P1.
- **The commit.** One parent 90b085d96dd1, tree fd29c8214ae6, five files: documents.ts M, the two ks1688 test files A, the two KS-1688 fragments A. This matches Wednesday's GitHub read.
- **A fetch-free copy.** `worktrees/s-c52-fix` HEAD 26c79467e23e has the SAME tree, fd29c8214ae6. Its documents.ts sha256 daa31617a61b equals my git-show copy.
- **The version route's check** is at documents.ts 2736-2738: `callerMayAnchorDocument(req, source)`. It runs after the tenant-scoped load (2725) and before the type guard (2743). A refusal is the unknown-source 404, byte for byte. Its comment at 2729-2735 says "no recipient arm".
- **What the child gets:** `owner: source.owner` (2782); the source's data (2786); then the CALLER's metadata, which overrides any key (2788); then the server keys, with `versionedById` = the caller (2793).
- **The read route's recipient rule** (GET /:id, 1247-1251):
  - **Where the address comes from:** `req.user.email`, the JWT claim, compared with `document.data.recipientEmail`.
  - **Case and whitespace:** both sides go through `toLowerCase()`. There is no trim.
  - **List or one:** a single address, no list and no split.
  - **Verified:** `callerEmailIsVerified` (utils/callerEmailVerified.ts 27-41) reads `users.email_verified` by the caller's id within the tenant (or a NULL tenant). It is false for a non-uuid id, so connectors never qualify. A failing read throws, which gives a 500. It does NOT compare the stored address with the token's address.
  - **Owner-less documents:** the arm is asked only when `cloaked` (1250), which needs a non-empty owner id. Owner-less documents are refused separately (1273-1279). Owner = `owner_user_id || issuer_user_id || ''` (documentRepo.ts 182).
  - **A trap:** 1248 casts and calls `.toLowerCase()` on any truthy `recipientEmail`. A non-string address therefore throws for every caller with an email, the owner included: a 500 (from code, not run). The certify sibling (certifications.ts 139-150) has typeof guards.
- **The anchor predicate and every caller of it.** `callerMayAnchorDocument`, documents.ts 1578-1586:
  - Callers outside tests: exactly two, both in documents.ts. 1622 is `POST /:id/anchor`; 2736 is `POST /:id/version`. The `git grep` covered all of Blockchain/Dev/services.
  - Test files naming it: ks1688, ks1701 and ks1814.
  - Its JSDoc says the recipient is deliberately NOT an arm, because re-anchoring spends the fee.
  - **So the change must stay on the version route.** An arm inside the predicate would let recipients re-anchor. The brief's U1 default is a version-route-only helper, asked after the predicate refuses; the predicate and GET stay byte-unchanged.

**2. The cell set, and what option b settles.** The brief's THE CELL TABLE has 20 rows.
- **b's text settles these:**
  - Write role or scope: without one, still 403, decided before the load. With one, past the gate.
  - Owned document: allowed. Owner-less document: refused, matching the read route.
  - A certification's derived document: refused while its row has no owner. Gate 427 measured that row stored with a NULL owner.
  - A version-minted child, and a sign-cert or sign-wallet child: allowed, because they inherit the owner and copy the address.
  - Organisation: same organisation and another organisation are both allowed (the read rule has no organisation term).
  - Another tenant: refused at the load.
  - Unverified addresses, share recipients and connectors: refused.
  - Letter case: folded, so a case-only difference matches.
  - Source versus ancestor: per document. Only the source's own address counts.
- **Not settled, so in the STAMP with defaults:**
  - **U2, a non-string address.** Default: never matches, never throws.
  - **U3, the recipient's `metadata` and `title`.** The metadata spread at 2788 lets an admitted recipient rewrite `recipientEmail` on the owner's child, which hands GET access to a third address. It can also set `issuerName`, title and description. Default: refuse 400 when a recipient-only admission carries non-empty metadata or a title. This is a narrowing b's text does not name, flagged as Wednesday's.
  - **U4, the users read's bound.** Default: parity with GET, no timer. It states the fails case (500) and the never-returns case (held while a conflicting lock on users holds).
  - Also open: U1 (where the arm lives), U5 (real SQL), U6 (the fragments), U7 (the ticket).
- **Two facts the card did not carry:**
  - **Slot P:** every OWNER-role account holds `documents:write` by default (packages/shared scopes.ts 287-295). So b reaches every verified self-signup who is named as a recipient, not only administrators.
  - **Slot K:** a recipient can then certify the child it minted through certify's own recipient arm (certifications.ts 551), and certify anchors. Read from code; the ks2275 real-SQL cell "certifies it (201)" shows a recipient certifying today.

**3. Tests, red first, mutants, real SQL.**
- **What reaches the route today.** By gate 427's runtime census (verdict line 94):
  - unit files ks1213 (27 cases), ks1228 (4) and ks1508-server-set (9);
  - integration files ks1508-planted (2), ks1557-lineage (5) and ks695-ask3 (1);
  - plus the ks1688 pair (unit X1-X16 and C1-C18; real SQL I1-I12).
- **The unit mock.** The ks1688 unit file mocks `callerEmailIsVerified` as TRUE for everyone (lines 100-102), so it needs a per-id mock.
- **Expectations that flip.** Only X12 (a verified ISSUER_ADMIN recipient on an owned source) goes from 404 to 201. X13 (owner-less) stays 404.
- **Red first.** Arm A = develop plus the new test files only. The new ALLOW cells are red on A: R1-R3, R7, R8, R14, and U3's 400. Every refusal and every unchanged answer is a control on both arms; the anchor route and GET are pinned.
- **Mutants.** Ten are listed in the brief, each with its predicted killer. They include the arm inside the predicate (killed by the anchor cell) and the match computed before the predicate (killed by the owner's 500 cell).
- **A real-SQL arm is needed.** The unit file can only mock the verified read, so its SQL, uuid cast, tenant bind and secuura_app RLS go unproven. Proposed cells I13-I17 go in the existing integration file, modelled on the ks2275 integration file's users rows. I17 holds a lock on `users` and reports the never-returns case.

**4. The PR body's required sentences.** These are in the brief's THE PR BODY:
- The Linear line.
- A title with `Refs`.
- The card id with "the option he chose".
- One plain-words sentence on what opens to whom: a verified recipient holding a write role or the scope (every OWNER-role account by default), on an owned document. The child belongs to the owner, and the recipient chooses its hash.
- Who stays refused.
- What the strict default protected. This is the lesson's line: an issuer-owned child with recipient-chosen content, and the certify follow-on.
- The new wait's bound, fails case and never-returns case.
- NOT IN THIS PR: KS-2383, KS-2385 and KS-2380, each read at the seat's head.
- Test Evidence with a NOT run list.
- No person named and no at-sign.
- The "sentences about other routes" trap.

**5. Install and push traps.**
- **Leg 16** type-checks the tests of auth, api-gateway, vc-issuer, security, m365-integration and originate. It refused C 52nd's first push after about 15 minutes, when the tree had only root, shared and originate node_modules (C52 HANDOVER Traps; gate 428 line 222).
- **What worked:** `cp -c` copies of all 25 services/*/node_modules from the donor, after a blob check with a planted control. C 53rd also cloned `scripts/audit/node_modules`, because leg 5 otherwise runs `npm ci` there (C53 DECLARED lines 15-16). Run test-types-ratchet.sh yourself before pushing.
- **The donor:** s-c52-fix holds root, shared, 25 services and audit node_modules, and its tree equals develop c3c630d.
- **The branch:** PR 2298's branch still exists on origin, so the brief names a new one.
- **The kit:** C 53rd's new-branch kit. Every tool name was verified to exist.

**6. Rating.** BUILDABLE WITH NAMED QUESTIONS, as above. Not "BUILDABLE" because U3 and slot P change what the PR opens, and Wednesday, not the seat, should own them.

## C POINTS (facts in the commission measured wrong, overstated or unconfirmed)
- **C1 (Medium, process).** The commission said to find a tree holding c3c630d by `git cat-file -t` under worktrees/. The only trees that hold it are partial clones (s-k97-*). git show and git grep there fetch missing blobs from GitHub into that seat's object store, and mine did (P1). A fetch-free source with the same tree existed: the checked-out files of s-c52-fix, tree fd29c8214ae6. The C 51st brief had already warned against git grep in partial clones.
- **C2 (Medium).** "using the same recipient rule the by-id READ route already uses": copied literally, that rule carries a 500 on a non-string `recipientEmail` into the version route. Evaluated before the anchor predicate, it would also hit the owner. So "the same rule" cannot be a verbatim copy (U2).
- **C3 (Medium; the card, quoted in the commission's AUTHORITY).** The card names "an administrator role or the write scope". It does not say that every OWNER-role account holds that scope by default, so b's population is every verified self-signup named as a recipient. That is not wrong, but it is understated (slot P).
- **C4 (Medium; the card's option text).** "A small second change": the code is small, but what it opens is not. A recipient can mint an owner-owned child with a chosen hash and, through the metadata spread, chosen data, including a new recipient address. It can then certify that child. The size describes the diff, not the consequence (U3, slot K).
- **C5 (Low, form).** The commission's SELF-CHECK form (`| 2026-11-30 | ...`, date only, no typed clock time) does not satisfy send_brief.sh's SELF-CHECK gate, which needs `YYYY-MM-DD HH:MM`. A dry run refused it for that reason alone. With one stamp-style line appended in a scratch copy, every gate PASSED. As with C 51st and C 53rd, Wednesday's post-STAMP line carries the time.
- **C6 (Low).** "no typed clock time": the brief quotes the card WHOLE as instructed, and the card's ruling line carries `ruled_ts=2026-11-30T06:55:33...`. That is the only clock in the brief, and it is verbatim.
- **C7 (Low, unconfirmed).** KS-2383, KS-2385 and KS-2380 are confirmed only from records: the merge-gate card's delivered line (KS-2383), and a seat's Linear read in 2026-11-30_K97_ready_to_merge.txt lines 171-184 (all three). Nothing was confirmed on Linear.
- **C8 (Low).** Gate 425 is described as "the earlier read-route gate". It gated PR 2297 (KS-1695 gap 2, owner-less reads), not the recipient rule itself. That rule came from KS-2275, PR 2284, whose gate I did not read.
- **C9 (Note, confirmed).** These commission facts held as stated:
  - PR 2298's parent, tree and five files.
  - The carried claims "verified-address match" and "the anchor predicate on the version route".
  - Leg 16's six services.
  - The ks1688 integration file exists.
  - Routing row C3 (model-routing.md line 93).
  - The ordinal: no seatC-54th folder, no s-c54 tree, history counts 0, 1, 1.

## PROCESS
- **P1, an unintended write.** My `git show` and `git grep` in the partial clone `worktrees/s-k97-base` lazily fetched blobs from GitHub into its object store. Its `.git/objects/pack` gained a pack (idx 07:50, pack 07:54 local) and its multi-pack-index was rewritten, during my session. Nothing was deleted or reverted (no rm). The brief now tells the seat to read nothing there. The tree also shows 6317 porcelain lines and HEAD 90b085 against origin/develop c3c630d. Both were read with GIT_OPTIONAL_LOCKS=0, are not from me, and I did not touch them.
- **P2.** The dry run used `SEND_BRIEF_DRY_RUN=1`, which stops before any network call. It printed the fleet advisories; nothing was sent. The stamped test copy is in my scratchpad only.
- Two hooks refused my commands (a `cd`, and a word starting with `=`). I re-issued both without the fault.
- **Not read:** the C 52nd fix-round brief (named in the commission). I read C52's HANDOVER and the gates instead. Gate 425 was read in part (header, BLUF and recipient lines), not whole.
