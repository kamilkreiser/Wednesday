# DRAFTER-REPORT: Seat S 138th brief (drafter, 2026-11-29, clock 22:40 from date)

Brief: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-29_seatS138_file_two_ks1695_followups.md`, 130 lines, 30,511 bytes (wc -lc; 29.8 KiB, 511 bytes over a decimal 30 KB), STAMP empty. Wrote only the two files in briefs_staged; no mail, no API, no write git command, no cd. Code read by `git show` of develop `5e6f287b591a` from `BCH/worktrees/s-c49-fix` (HEAD of that tree is the PR head `6c4e93b4b957`, porcelain clean), saved to my scratchpad.

## C points (commission facts measured wrong, overstated or unverifiable)
- C1. "Five paths" is five FAMILIES, not five routes. Handlers found: lifecycle GET (`documents.ts` 3258 to 3286), sign request POST (1308), sig-json GET (3783 to 3830), anchors GET (`anchors.ts` 149 to 225, mounted twice: `index.ts` 291 and 292) and the verifiers: `verification.ts` 1124 (/verify) and 922 (/verify-file), `verificationV2.ts` 448 (/verify) and 540 (/verify-file). That is 8 handlers on 9 mounts. Other routers (signatories, gdpr, thirdPartyVerifiers) not searched, so "exactly five" is NOT ESTABLISHED even as families. No other GET on `documentsRouter` serves a document (GET routes: 327, 1159, 3258 and the public 3783).
- C2. "sign request" is not a read: it is `POST /api/documents/:id/sign/request` (1308) and calls `saveSigningRequest` (1330), so it discloses the contentHash and records a request. Where the request is stored: not read.
- C3. "The verifiers serve every document to non-owners" is overstated as a gap: they are public by Kam's rulings, which the code itself cites: `verification.ts` 467 to 480 (decisions `secuura-verify-public-withheld-names-1116` = b, `secuura-verify-names-personal-data-1116` = a; user ids and certifier names withheld from every public answer) and `verificationV2.ts` 23 to 25 ('Kam ruling: anonymous verify is a supported public path'). The brief frames them as a ruling question only. Side note: the code comment's times (09:17:09, 11:12:46) differ from the queue's ruled_ts (09:17:51, 11:13:58) by about a minute; not material, not resolved.
- C4. Unstated in the commission and material: a token with no user id gets 401 on lifecycle GET, sign request and anchors GET (`getUserFromRequest` returns null, `documents.ts` 280 to 291; `anchors.ts` 149 to 160). T1 is therefore only the by-id read and the list; the sibling paths do not serve that token (sig-json and the verifiers do not need a user id at all). The brief says so.
- C5. "Listed every row of its tenant" is CONFIRMED for the filter (`documents.ts` 377 `if (userId && !isAdmin)` is the only owner filter on `GET /api/documents`, route 327), but `listDocuments` was not read and the answer is paged (limit up to 100, 328 to 332): "every row the tenant read returns, a page at a time". The brief says this and lists it under NOT established.
- C6. CONFIRMED at the pin: `documents.ts` 1232 (the cloak, `userId &&` first term) and 1234 (`if (userId && cloaked && !isRecipient)`); 377; `middleware/auth.ts` 97 to 115 (`setUser`, no user id required). The builder's signing-site list (jwt.ts 194, 220, 289; token-rotation.ts 159, 183) is quoted from `C49_q_plan.txt` lines 140 to 145 and NOT re-measured by me (its callers grep had no control, by its own text). Whether such a token can exist: not established.
- C7. Line numbers in the commission are at the pin. PR 2297's head differs from the pin only in `documents.ts` (+16 lines, git diff --stat): lines up to 1246 equal, later ones +16 (sign request 1324 at the head). The brief states this and tells the seat to re-read at develop's tip, not at either sha.
- C8. Anchors: `getAnchorByDocumentId` 89 to 93 runs `SELECT * FROM anchor_store WHERE document_id = ...` (SQL at 92) with no tenant term; whether RLS bounds it is NOT ESTABLISHED (the drafter's earlier report said the same). It never reads the documents table, so an owner check there would need a join the route does not make.
- C9. sig-json: public router mounted before the authenticated one (`index.ts` 280 and 281); the tenant of an unauthenticated call comes from `resolveRequestTenantId` (`index.ts` 265; gateway header only if vouched, per the comment at 253 to 263, which I read but did not follow into the function). Whether a stranger reaches it through the gateway: NOT ESTABLISHED.
- C10. `BCH/CLAUDE.md` (306 lines): I read lines 185 to 194 and grep hits only. It has NO rule on filing tickets; it does say the extranet is not a channel (186 to 188) and names Stuart and Peter as the tickets' readers (190 to 194). The filing rules in the brief come from the S 137th brief, not from that file.
- C11. GitHub facts (PR 2297 open, head `6c4e93b4`, base `5e6f287b`, gate 425 judging) are carried from the commission, not re-read.
- C12. Size: the target was under 30 KB; the brief is 30,511 bytes. Under 30 KiB (30,720), over 30,000 decimal. Cuts to reach 30,000 are available in the PROVENANCE wording and Part A step 2 if you want it exactly under.

## Card search (decision_queue `list`, `list ruled`, `list ruled --undelivered secuura-`, and `show` on ids named; each option's label is the option he chose, not his words)
Hits that name KS-1695 or owner-less records:
- `secuura-ks1695-ownerless-records-who-reads-1020`: ruled b, 'Platform S's connectors and platform administrators only'; listed undelivered. OWNER-LESS records only (its BLUF names "records with no named owner").
- `secuura-ks1695-gap2-sized-confirm-b-1020`: ruled a, 'Proceed with option b as ruled'; listed undelivered. Owner-less only.
- `secuura-platform-admin-spelling-certification-reads-1020`: ruled a (delivered line present).
- `secuura-ks1695-gap2-certification-rows-issuer-1129` and `secuura-ks1695-gap2-shared-connector-identity-1129`: both OPEN, no choice; owner-less certification rows and the shared connector identity.
- `secuura-ks1851-ownerless-credentials-who-1031` a; `secuura-ks1906-ownerless-credentials-connectors-1101` a; `secuura-ks1116-null-owner-who-reads-1020` a (all owner-less).
Hits on the public verifier subject (listed undelivered unless noted): `secuura-verify-public-withheld-names-1116` b; `secuura-verify-names-personal-data-1116` a; `secuura-ks590-verify-disclosure-four-questions-1102` a; `secuura-ks1114-title-lookup-needs-authentication-1013` b ('Title lookup open to anyone, one tenant'); `secuura-ks1114-title-reply-leaks-details-fix-now-or-wait-1015` and `secuura-ks1114-deleted-status-found-by-title-1018` (listed only, not shown); `secuura-public-audit-personal-fields-1116` a. `secuura-org-trust-boundary-within-tenant` (ruled 'bind', undelivered): whether an organisation is a trust boundary inside a tenant; I read its title and BLUF start only; it may bear on both tickets.
Lifecycle and anchors hits are all KS-1384 or KS-1404 (anchor wiring and per-event anchors), none about who may read.
No card names sig-json, the sign request, or a token with no user id. No ruling was found that settles either ticket's subject.

## Questions for the STAMP (also in the brief, Q1 to Q5)
- Q1: frame the verifiers as a ruling question (as drafted), or leave them out and name them only as ruled public?
- Q2: one LICENCE FILE for both, order A then B?
- Q3: may the list claim be filed with its limit stated, or must the seat read `listDocuments` first?
- Q4: may the seat cite the two verify decisions by id as the code does, without the decision queue?
- Q5: any priority ceiling?
- Extra for Wednesday: `secuura-org-trust-boundary-within-tenant` (bind) may bear on how both tickets are framed; I did not read its options.

## Could not read or establish
Any live Linear fact (no duplicate search possible; the seat does it); PR 2297 and develop tip live state; `listDocuments`, `listLifecycleEvents` and `saveSigningRequest` bodies; RLS on `anchor_store`; the gateway path to sig-json; other routers; the S 137th tool files (I listed names only and measured six sha256 values that I did not put in the brief, so the seat measures its own); the option texts of the verify decisions beyond the two ks1695 ones.

## Read whole
`C49_q_plan.txt` (162 lines), `C49_ready_for_qa.txt`, the C 49th HANDOVER, `C49_answer_plan.md`, the model brief (123 lines) and its report, the PR brief lines 68 to 119 and 184 to 211 (the `show` text of the three ks1695 and ks1114 decisions too).
