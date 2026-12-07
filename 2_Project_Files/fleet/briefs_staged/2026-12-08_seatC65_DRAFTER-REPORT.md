# DRAFTER REPORT: Seat C 65th brief (KS-1831, parts 1 and 2 only)

Brief: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC65_ks1831_sign_refusal_and_signature_check_DRAFT.md`
Stamp and SELF-CHECK time left as placeholders. Nothing launched, mailed or posted; no write outside these two files; no git write, install or test run.

## CODE COMMIT READ
The shared checkout `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files` is at HEAD `0e6479d7b6c06b6f8a77aae1cbad167afbdaa089` (branch develop, committed 2026-11-10, "Refs KS-2127: ..."). It is about four weeks old. `git cat-file` cannot find either a884cf7f3765 (S 166th's read) or c629ea9d (the tip): the checkout has never fetched them. Every code line number in the brief is from my own grep at 0e6479d7, marked [R], and the seat is told to re-read all of them.

## OPEN DESIGN QUESTIONS (most important first)
1. WHICH MESSAGE IS SIGNED. At 0e6479d7 there are three different "messages": `/sign/request` returns `Sign this document hash: <contentHash>`; `/sign-wallet` verifies against the raw contentHash; the issuer front end signs hex of `JSON{documentId, contentHash, signedAt}` with a client clock in it, so the server cannot rebuild it, only parse and check it. Part (2) cannot be built without choosing one, and any choice other than the front end's payload leaves the Sign button failing.
2. THE KEY-TO-ADDRESS BINDING. `verifyMessageSignature` (packages/shared wallet.ts 352) checks `address` only for non-empty (358). In what I read it does not tie the COSE key to the address. So with that helper as is, "verified" means only "someone's key signed this message": anyone can sign with their own wallet and pass. A real binding needs either a change to packages/shared (the same helper whose test file has the red cell; a STOP in the brief) or code in originate. And WHICH address is authoritative is close to the who-may line: the request's stored address comes from the request body or `user.walletAddress`; the sign body's `walletAddress` overrides it in the stored record (1355). Binding to the user's registered wallet would refuse callers with none, which changes who is admitted (STOP). This is the most likely place for the seat to have to stop and ask.
3. THE ROUTE HAS NO `key` FIELD. CIP-8 verification needs the COSE key. `/sign` takes `signature`, `nonce`, `walletAddress`; the front end sends `signature: JSON.stringify(signedData)` (which probably carries both signature and key, not established) plus `payload`. Accepting a key means changing the request contract, or parsing it out of the JSON-stringified signature. Either needs a ruling from the coordinator; the brief makes it a STOP unless the ANSWER licenses it.
4. THE FRONT END'S SIGN BUTTON MAY ALREADY FAIL. At 0e6479d7 it never calls `/sign/request` and sends no `nonce`, while the route's validator requires `nonce` (1310). If that holds at the tip, the button has been answering 400 already, so (2) breaks no working UI path, but making it work needs a front-end change (out of scope unless licensed). Not established at the tip.
5. "WITHDRAWN" IS NOT A DOCUMENT STATUS IN THE CODE. The ticket and gate 19 say "revoked". At 0e6479d7 the document status union is `draft | pending_signature | signed | anchored | revoked`; 'deleted' is not in the union but the repo's terminal guard treats `revoked` and `deleted` as terminal. A case-insensitive search for 'withdrawn' in originate src finds only GDPR consent and tests (24 hits; positive control 'revoked' 18 in documentRepo.ts). The card's and the mail's "withdrawn" is plain language for "revoked". The brief says revoked or deleted, as found at the seat's base. Also open: whether 'expired' (excluded in a verification.ts query at 1766) counts as refused; whether `signed` written over `anchored` (a downgrade) is touched (the brief says no, report it); whether `/sign/request` should also refuse terminal documents (that is KS-1832's route; out of scope in the brief).
6. MOCK USERS. `mock_signature_` is used by the e2e helper `mockWalletSignature` (recruitment-helpers.ts 292) in happy-path-wallet.spec.ts, which expects signing to succeed; refusing the prefix turns that e2e red. `documents.api.spec.ts` 131-160 already posts with no signature or nonce and expects 200, so it looks stale. Whether CI or a demo runs these e2e specs: not established. The gateway's mock wallet authenticate route (api-gateway index.ts 909) has the same lax check; it is a different route and out of scope, reported only.
7. THE ADMISSION TABLE'S CLAIM. "Admitted callers unchanged except what (1) and (2) refuse" holds only if (2) refuses by signature, never by identity. If the binding chosen in question 2 is identity-shaped, the table will show newly refused callers, which is exactly the STOP.

## THINGS IN THE COMMISSION I FOUND WRONG OR UNSUPPORTED
- "withdrawn": not a status in the code (see 5). The card's default line says "withdrawn" too, so I quoted it verbatim and marked the difference [D] in the brief.
- "one cell ... RED on untouched develop by two seats' runs": I found ONE seat's run (C 64th HANDOVER lines 36 and 42, history.md line 14), at base 9e21b3b3c20d, and it gives a count (1746 of 1747), not the cell's name. The cell name and "two seats" are marked as the coordinator's statement in the brief.
- "the issuer's Sign button does send a wallet signature": true at 0e6479d7, but it sends it to a route it cannot pass (no nonce). See question 4.
- The ordinal: history.md already contains 'seat c 65th' once (line 14), as the 64th's forward mention of a NO GO fix round. PR 2313 merged (the 01:45 line), so that fix round did not happen; the brief tells the seat to read the hit, not just count it.
- Model: the commission says Opus 5.5, so the brief's model line reads `claude-opus-5-5`. The 64th's brief was Sonnet.
- Wrap line: the commission says 75 percent. The 64th's HANDOVER records a raised wrap line of 85 percent for its own build. The brief uses 75.

## WHAT I READ (2026-12-08)
- The 64th's brief, whole (the form).
- `/private/tmp/wed_newmail/batch_20261207T113029Z.txt`, whole (124 lines).
- Card `secuura-ks1831-who-may-sign-a-document-1207` via `decision_queue.sh show`, and its record in `0_Brain/dashboard/data/decisions.json` (status open, ruled_choice None, default_action as quoted).
- S 166th's saved KS-1831 description and comments (whole) and the JSON's state, priority and labels.
- EXPIRING-GRANTS.md line 11 (the renewed board-clearing row).
- The daily note line beginning `- 01:45` (tip c629ea9d).
- C 64th's record listing, its HANDOVER.md whole, its tools/ and evidence/ listings; history.md hits for 'seat c 64th', 'seat c 65th', 'seat c 66th' (1, 1, 0).
- At 0e6479d7: documents.ts 1240-1390, 1520-1550, 3515-3644 and grep hits; documentRepo.ts grep hits; wallet.ts 330-425; the wallet-signature.test.ts cell names; DocumentDetail.tsx 225-275; api.ts 322-332; api-gateway index.ts 880-935; the gateway verification.ts mount lines (grep); originate.openapi.ts 2272-2290; e2e happy-path-wallet 110-165, documents.api.spec 125-165, recruitment-helpers 285-295; a grep of call sites over Blockchain/Dev (53 lines, saved to my scratchpad).

## WHAT I DID NOT READ
- Develop at c629ea9d or a884cf7f3765 (not in the checkout); every line number may have moved.
- KS-1831 on the live board (only S 166th's saved copy of 2026-12-07); KS-1832.
- api-gateway proxy.ts and `requireScope`; the connector token code (`generateConnectorToken`); Platform S.
- Seeds, scripts, demo data, the CI config (whether e2e runs); stored signatures in any database.
- The body of wallet-signature.test.ts beyond its cell names; `extractPublicKeyFromCOSEKey`; whether the COSE protected header carries an address the helper could compare.
- signatories.ts (the signatory register S 166th mentions; who-may territory).
- Any PR, open or merged, touching documents.ts.

## COULD NOT ESTABLISH
- Whether the Sign button works at the tip (question 4).
- Whether any demo flow uses `mock_signature_` on this route.
- The repo name `Secuura/Distributed_Secuura`: carried from the 64th's brief only, marked [C].
- The "gate 19 chain" closing with (1) alone: the gate 19 comment names a refusal PLUS `preserveTerminalStatuses` on the write; the brief requires both.

## SIZE
20,457 bytes, 110 lines. That is under 20 KiB (20,480) but OVER 20,000 bytes. Most of the size is the 20-line PROVENANCE block with long absolute paths; I trimmed the prose rather than drop provenance.

## SEND-GATE ITEMS CHECKED
- The `RULED BY KAM, NOT YET IN AN ARTEFACT` line is present once, at the start of its line, and quotes the card's default verbatim.
- Every PROVENANCE line has the form `fact | absolute path | read 2026-12-08` (three fields checked by program), and every path exists. The not-read sentence sits above the block.
- No clock typed except the daily note's line label `01:45`, a pointer, as the 64th's brief cited `17:48`.
