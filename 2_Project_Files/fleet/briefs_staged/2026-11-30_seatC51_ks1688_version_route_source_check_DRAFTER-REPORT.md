# DRAFTER-REPORT: Seat C 51st brief, KS-1688 (POST /:id/version source check), 2026-11-30

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_seatC51_ks1688_version_route_source_check.md
Code read at: /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-k96-m2, HEAD 5e6310bd2b4b, tree dc667f80dcde (equal to 90b085d96dd1's tree), porcelain empty. Lines below are that tree's, under Blockchain/Dev/services/originate/src/.

## (1) Commission points measured wrong, overstated or unverifiable
- C1. Worktrees path: the commission named `.../Blockchain/2_Project_Files/worktrees/`; it does not exist. The trees are under `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/`.
- C2. Candidate HEADs: s-k96-m2 and s-c50-fix both 5e6310bd2b4b (tree dc667f80, as stated); s-k96-base, s-k96-b0, s-c49-base, s-c49-mut, s-c49-a at 5e6f287b591a; s-c49-fix and s-c50-base at 6c4e93b4b957; s-c50-t and s-c49-moved are not git trees. Only s-k96-m2 holds the 90b085d commit object (the c49/c50 trees answer "could not get object info").
- C3. s-k96-m2 is a PARTIAL clone (`remote.origin.promisor true`, filter `blob:none`): a `git grep` or `git log -S` there would fetch from GitHub. I read checked-out files and commit messages only. The brief warns the seat.
- C4. "#1619": no develop commit subject carries `#1619` (`git log --grep='#1619'` empty). The lineage certify check is commit 52f8777b "Refs KS-1557: The lineage certify path needs access to the PARENT document" (2026-10-19). Number unverified.
- C5. The certify predicate the title calls the sibling (certifications.ts 139-150) is NOT the read decision: it admits a verified designated recipient on ANY document, owner-less included (144-148). A third predicate, `callerMayAnchorDocument` (documents.ts 1559-1567), already exists with no recipient arm and already cites card secuura-ks1688-org-merge-edge-which-side-1020 in its comment (1554-1557). So "reuse the reader decision vs the certify predicate" is a three-way choice.
- C6. The org-merge card has no delivered line in the store (confirmed), but develop's code comment at documents.ts 1556-1557 names it and its choice. A comment, not a receiving end.
- C7. (b) of the commission: yes, a connector-minted child gets its own `create:connector` row (documents.ts 2782), BUT only for `role === 'connector'` (172) and fire-and-forget: not awaited, failure logged at warn (170-183); the 201 at 2803 does not wait. A person-minted child gets no row.
- C8. The commission names only `/version`; two more minting routes have the same missing source check: `/:id/sign-cert` (3331, load 3372) and `/:id/sign-wallet` (3605, load 3648), and write no provenance at all. KS-1693 was filed for their provenance (history.md 14697, 14711).
- C9. The board grant: KS-1688 is Backlog by Wednesday's read; the 27 Nov renewal (EXPIRING-GRANTS.md line 46, not 45 as in the C 49th brief) says "build lanes only on the real-work pile" of the In Progress sort. Whether this lane is inside that grant is open (STAMP slot G).
- C10. Stuart's "owning organisation's connector key": K's principal is `connector:<connectorId>` per key mint (jwt.ts 289, api-gateway auth.ts 633). Whether S's organisation key keeps one connector id across a re-mint is unmeasured; a per-document gate depends on it.
- C11. History line 14710 (Seat C 31st): "`/version` has no source-access check (KS-1688), so a lineage can legitimately span organisations — which invalidates any "trust the lineage root" reasoning". Line 14693: "This is why Stuart's shape (b) — the lineage-root walk — was refused." The commission presents the lineage root as one live option; the record argues against it.
- C12. The 2026-10-20 ask-Stuart card's delivered line contains a clock with a placeholder digit; the brief quotes only the part after it.
- C13. The ordinal counts: 'seat c 51st' 0, 'seat c 50th' 1 (and 'seat c 49th' 1, 'seat c 52nd' 0) in history.md: 51st is right.
- Verified as stated: develop tip tree equals the squash's (dc667f80); PR 1654 = 32964477fe88, ancestor of the head (rc 0, control rc 1); both cards' choices and times; gate 425's recipe (60 migration .sql files, 11 init files at the tree).

## (2) The rule table, TODAY at dc667f80 (evidence lines)
TODAY is source-independent: 401 if no user id (280-292, 2660-2663); 403 if not ISSUER_ADMIN/ORG_ADMIN/SYSTEM_ADMIN/SUPER_ADMIN and no `documents:write` (2644, 2665-2670; documentWriteRoles.ts 37; rbac.ts 47-64; OWNER gets the scope, scopes.ts 287-295); 404 "Document not found in this tenant" if absent in tenant (2705-2709); else 201 (2803) on ANY source.
| caller | today | fix, drafter's marks |
|---|---|---|
| owner | 201 | ALLOW everywhere (NC) |
| creating connector | 201 | ALLOW on owned and owner-less-with-row (RULED: Stuart (a), KS-1695 b); on its own minted child ALLOW (RULED: Stuart (b); needs 2782 row); owner-less without row U4; certification document U5; child minted by another key from its root U3 |
| another connector, write scope | 201 (G425-1 measured; BN1 step 2) | REFUSE (RULED by Stuart's answer) |
| surviving key after an S merge | 201 | REFUSE until receiving end (slot T) |
| ISSUER/ORG_ADMIN of another org | 201 (history 14693) | REFUSE (NEAREST: trust-boundary card bind; N1) |
| owning-org non-owner | 201 | U2 |
| verified recipient with write role | 201 (BN1) | U7 (R admits on owned only, C on any, A never) |
| platform admin | 201 | ALLOW (KS-1695 b on owner-less; NC otherwise) |
| no-userId token | 401 | 401 |
| other tenant | 404 (2708) | unchanged |

## (3) UNDECIDED, conservative reading and its cost
- U1/U7 predicate R, C or A: conservative A (documents.ts 1559-1567). Cost: a verified recipient holding a write role, 201 today, refused.
- U2 owning-org non-owner: REFUSE until KS-2373. Cost: ORG_ADMIN/ISSUER_ADMIN/OWNER-role colleagues, 201 today, refused.
- U3 per-document vs lineage root: per-document. Cost: an S key re-minted with a new connector id, or a lost fire-and-forget row at 2782, refuses S's sign-cert after a watermark (flat anchor).
- U4 owner-less with no creation row: REFUSE. Cost: S's bare pre-KS-1557 documents 055 did not credit (nearest: 20 Oct read counts Kintsugi 9, demo 48).
- U5 certification's document: REFUSE. Cost: unmeasured (whether S's tip can be one is in S's code).
- U6 foreign children minted before the fix: no data change, residue named. Cost: none lost; B keeps reading and versioning children it minted (BN1 step 5 not closed for old rows).
- N1 persons of another org: REFUSE on the nearest ruling.
- R refusal: 404 byte-identical to 2708. Cost: none; 403 would be an existence oracle beside 2708's 404.
- Also STAMP slots S (sign routes, OUT), T (receiving end, second PR), G (grant), L (licences), G425-4/6 (inherited).
Count: 7 U-cells (U1-U7) plus N1 and slot R = 9 undecided items in the STAMP's cell list.

## (4) One PR or two
One PR for the gate on `/version`. The transfer-issuer receiving end as a SECOND ticket and PR: K has 0 code for it (search over services and packages, control 32 files); S's half is unfiled on disk; the caller rule (dissolving key before erasure, or a platform admin) needs a ruling; it also changes the anchor predicate (1566). Consequence of shipping the gate first: merged-organisation version calls refused, S falls to flat anchor, which is option c's text while Kam chose a: a STAMP question.

## (5) Tickets or cards already owning part of this (files on disk only)
- KS-1693 (filed by Seat C 31st, history.md 14697/14711): the two sign routes' missing provenance; nearest owner of their source check.
- KS-2373 (card secuura-ks1814-company-admin-reanchor-1030 delivered line): the company-admin rule; owns U2's widening.
- KS-2376, KS-2377 (history.md line 36): no-userId reads and list; sig-json and anchor reads. Out.
- The custody-transfer route: no ticket on disk; card secuura-ks1695-ownerless-records-who-reads-1020's delivered line names it open.
- secuura-ks1695-gap2-shared-connector-identity-1129: the shared `connector:api-key` width (inherited by any creation-row gate).

## (6) Could not read
- KS-1688's description and the cut tails of comments 1 and 2 (Stuart's two named ways for the merge edge); no Linear access.
- S's code (whether S's tip id can be a certification document; key re-mint behaviour).
- Any box figure; develop's live tip (no fetch); the number #1619; any S ticket for the transfer-issuer half.
- Test cells were found by string census only (21 blocks with `/version`, 12 with `201`, 5 files; it missed ks1228's helper-based control near 254). Nothing was run.

## (7) Sizes
- Brief: 239 lines, 49962 bytes (wc -l -c).
- This report: 67 lines, 8749 bytes (wc -l -c, measured after this line was written).
