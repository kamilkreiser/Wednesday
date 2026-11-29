# DRAFTER REPORT: Seat C 49th brief, KS-1695 gap 2 (owner-less document reads)

Brief: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-29_seatC49_ks1695_gap2_ownerless_reads.md`, 198 lines, 42225 bytes with an empty STAMP (`wc -lc`).

Source tree read: `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/_quarantine_2026-11-29_s-d89-base`, `rev-parse HEAD` = `5e6f287b591a34129e34bfd7ec503e9af00f9b92` (the pin S 136th named). Every code line below was read with `GIT_OPTIONAL_LOCKS=0 git -C <that tree> show HEAD:<path>` into the drafter's scratchpad. That tree's working copy shows deleted files in `git status`; it was never read as a checkout, only via `git show HEAD:`. Paths below are under `Blockchain/Dev/services/originate/src/`.

## Q1. The code at the pin
- **The by-id read and its cloak:** `routes/documents.ts` 1159-1302 (`GET /api/documents/:id`). Router auth at 229 (`documentsRouter.use(authenticate())`); no bearer is a 401 at `middleware/auth.ts` 87-89. The cloak is 1232: `const cloaked = Boolean(userId && document.owner?.id && document.owner.id !== userId && !isAdmin);`, so an empty owner makes it false and every signed-in tenant caller reads the row. The refusal body is 1221 and 1243 (404, `NOT_FOUND`, `Document not found`), the same as an unknown id. The creating-connector arm is 1240 (`userRole === 'connector' && await wasCreatedByConnector(document.id, userId)`), reached only for an OWNED row. The verified-recipient arm is 1233 (KS-2275). The read side effects come after it: `reconcileDocumentAnchorState` at 1252 and `getCreationProvenance` at 1265, echoed as `createdOnBehalfOf` at 1295.
- **The owner:** `repositories/documentRepo.ts` 182, `id: row.owner_user_id || row.issuer_user_id || ''`, with no metadata fallback. The insert folds a non-UUID principal to NULL (379-380) and retries with a NULL owner after an FK miss (around 507).
- **The creation record:** table `action_provenance`, column `connector_id` (written at `services/provenance.ts` 233-252) plus column `action`. The predicate is `wasCreatedByConnector` at `services/provenance.ts` 321-334: `action IN ('create', 'create:connector')`, `connector_id` equal to the caller, and false on any error. `CONNECTOR_CREATE_ACTION` is exported at 65. Writers:
  - `routes/documents.ts` 826-835: the `create` row, only with onBehalfOf.
  - `routes/documents.ts` 843 (create) and 2766 (`/version` child): the unconditional `create:connector` row, through `recordConnectorProvenance` at 170-183 (connector role only).
  - Certify writes only `certify`, and only with onBehalfOf (`routes/certifications.ts` 786-795). No `create:connector` writer exists in certifications.ts.
- **Connector identity:** the JWT `role` is `connector` and `userId` is `connector:<platform>:<key-id>` (`utils/principalId.ts` 5-8). `req.user` is set at `middleware/auth.ts` 114. A signed token with no userId passes `authenticate` (97-115).
- **Platform administrator:** `isPlatformRole`, `packages/shared/src/security/keyRevokePolicy.ts` 140-145 (SYSTEM_ADMIN and SUPER_ADMIN, ASCII fold, a non-string is refused, never platform_admin). It is used at `routes/documents.ts` 1183 and in PR 1667's `callerMayReadCertification` (`routes/certifications.ts` 186-198), where ORG_ADMIN is deliberately not admitted. Census of `platform_admin` in originate's source: `db.ts` 169, 193, 372 and 415 (the GUC value), `routes/documents.ts` 2324 (a policy comment), and comments in auth.ts 141, adminConfig.ts 66-67, gdpr.ts 187 and 190, and signatories.ts 63 saying every check refuses it. Control: `isPlatformRole` appears 7 times in adminConfig.ts.
- **Other read paths:**
  - List, `routes/documents.ts` 327-414: owner-less rows are hidden from non-platform callers at 377-390.
  - Lifecycle-events GET, 3258-3286: no owner check.
  - `POST /:id/sign/request`, 1308-1356: returns the content hash with no owner check.
  - `/:id/sig-json`, 3783-3830: public, no auth.
  - `GET /api/anchors/:documentId`, `routes/anchors.ts` 149-225: no owner check, and the lookup at 89-93 has no tenant term in its SQL.
  - The verifiers, `routes/verification.ts` 1124 and `routes/verificationV2.ts` 448 (auth optional at 73): public by design.
  - The certification by-id reads, `routes/certifications.ts` 1179, 1758 and 1851: bound by PR 1667.
  - Every write route loads the row (listed in the brief) and is out of scope.
  - No download, versions-read or search route exists (a grep of the route strings in `routes/*.ts` hit only the two `/verify-file` routes).
  - **Only `GET /:id` is owner-less-specific. The other open paths serve OWNED rows too.**

## Q2. PR 1654
**Merged.** PR 1654 is KS-1557 round 3. It was squash-merged as `32964477fe8828eb78240150e8ab59bd8179f339`, dated 2026-10-20 15:29:44 +1100, with one parent (`e84971b3504c`) and **no `(#1654)` in the subject**. That is why `git log --grep=1654` finds no merge: its three hits are unrelated (a0da739b names KS-1654 in its body; 691bb93e and 8c810023 are #1349 and #1347). The control `--grep=#1667` finds 88933d5c7ebb.
- Identity sources: history.md line 14410 ("KS-1557 ROUND 3 MERGED as `32964477fe88`") and 14413, Wednesday's daily note of 2026-10-20 (lines 191, 216, 339: "#1654 KS-1557"), and history 14636.
- 32964477 is in `git log HEAD` at the pin. `merge-base --is-ancestor` was not run; the brief asks the seat to run it.
- **Not blocked.**

## Q3. The 20 Oct PLAN (read whole, 176 lines)
- **Still holds:**
  - The gap's shape: an empty owner skips the cloak.
  - Owner-less rows are hidden from human lists.
  - The tenant default fallback (`getReqTenantId`, now `routes/documents.ts` 314-317).
  - The FK-retry third population.
  - `issuer_organization_id` is not mapped by `fromDbRow`.
  - The KS-1685 shared-principal caveat (carried, not re-read).
  - Platform S reaches rows by id, not by listing.
- **Changed since:**
  - The cloak line moved 1124 to 1232.
  - `isAdmin` is now `isPlatformRole` (KS-1701), not three literal spellings.
  - The creation row is no longer only `if (onBehalfOf)`: KS-1557 (#1654) added the unconditional `create:connector` at create and at `/version`, and migration 055 backfilled `/version` children.
  - The recipient arm needs a verified address (KS-2275).
  - Gap 1 is built and bound on three certification routes (PR 1667, 88933d5c7ebb), so the PLAN's lineage and evidence-bundle concern is closed.
  - The certify route now writes a `certify` provenance row only with onBehalfOf.
  - Option b's detail text differs from the PLAN's draft option b: the PLAN's said another organisation's connector could still read; the ruled text says only the creating connector can.

## Q4. The model brief
- Read WHOLE: `2026-11-29_seatW81_ks2366_repair_fix_round3.md`. It is a fix round on an EXISTING branch.
- For a NEW branch the brief points at Seat W 77th's build instead:
  - `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-11-26_seatW-77th/HANDOVER.md` (read whole, 50 lines).
  - The listing of its `tools/`: newbranch pushlock, `launch_driver_w77_newbranch.py`, `create_pr_w77.py`, `mk_base_w77.sh`, `mk_deps_w77.sh`, `mutants_w77.py`, `redfirst_w77.py`, `ctx_usage_w77.py`, `am_*_w77.py`, `pr_census_w77.py`.
  - The W 77th brief (by grep): branch from Linear's branchName, licence (a) for config writes, Test Evidence, the fragment pair, and the hook text.
- Lane C mail form from C 48th's brief, lines 81-82, by grep.
- The carried rules are lists in the brief's STANDING LINES, TREES, MAIL and WRAP sections.

## Q5. Tests
- **Census by program** over the 287 files in `__tests__` at the pin: the empty-owner fixture `owner: { id: '' }` is in exactly 3 files.
  - ks2275-a-recipient-email-admits-only-a-verified-address.test.ts: R6 at 283-288 asserts **200 for an owner-less row read by an OWNER-role registrant: the OLD answer, it must be rewritten to 404**.
  - ks1538 at 174 and 180 (legacy certify, a write).
  - ks1814 at 130 (anchor, a write).
- Files naming `wasCreatedByConnector`: 26, all mocks on write and certify paths. Files driving `GET /api/documents/<id>`: ks2275, ks1701 (owned fixture, owner 11111111-…), ks466 (malformed id), ks1868-documents-lookup (throws).
- `ks1695-certification-reads-need-issuer-holder-or-admin.test.ts` holds gap 1's cells, R1-R18 and C1-C11. Its R18 comment at 369-386 is the owed correction.
- **Red-first cells:** every REFUSE cell in columns A, B and C of the brief's table, plus the side-effect ordering, the no-query, the error-path and the byte-identical body cells.

## Q6. What it takes from Platform S
- In the option's own words: records with no creation record become unreadable to S too.
- The brief quotes the 20 Oct counts as that day's, and also gives:
  - **the same-day Kintsugi recount 24 of 36 (12 and 12)**, from history 14406 and the daily note line 367;
  - **055's applies** (Kintsugi 7 rows on 20 Oct, demo 31 on 21 Oct; history 14388 and 14337), so today's figures differ;
  - a deploy seat recounts read-only before any deploy, in a later round.
- It also has a plain "Who can no longer read what" section.

## C points (commission facts measured wrong, overstated or unsupported)
- **C1 (weight):** "grep the log for 1654" cannot find PR 1654: it was squash-merged with no number (32964477fe88). It IS merged; the build is not blocked.
- **C2 (weight):** the counts in the second ruling's bluf were superseded the same day. D 27th recounted Kintsugi at 24 of 36 (12 without a creation row), and its own record says "the later figure is the one for the card" (history 14406). 055 then added creation rows on both boxes, so 9 and 48 are stale twice over. Whether the count treated `create:connector` as a creation record is not on the record.
- **C3 (weight):** the commission lists the read paths as list, search, download, versions, verify and anchors.
  - No search, download or versions-read route exists in originate.
  - The list already hides owner-less rows.
  - Verify, anchors, lifecycle-events GET, sign/request and sig-json serve owned rows too, so they are a wider gap than gap 2.
  - The brief recommends GET /:id only and puts the rest to the STAMP as S2.
- **C4 (weight):** a third ruling bears on this PR. On secuura-platform-admin-spelling-certification-reads-1020 (ruled a), the delivered line says the R18 comment correction is "still OWED inside the gap-2 PR". Its 20 Oct premise (a config route admits platform_admin) is no longer true at the pin (KS-1536, adminConfig.ts 66-67). This is STAMP S6.
- **C5 (weight):** the option text does not settle certification rows. The certify route writes no `create` or `create:connector` row, so a strict build refuses an issuing connector on GET /api/documents/:id for its own owner-less certification row (U1). It also does not settle the shared `connector:api-key` principal (U2), or the owned-row hole for a token with no userId (U3).
- **C6:** the named model brief (W 81st) is an existing-branch fix round. The new-branch kit is W 77th's (derived from W 75th's), so the brief points there.
- **C7:** S 136th's code facts are CONFIRMED at the pin (documents.ts 1232, documentRepo.ts 182). "PR 2228 attached is KS-1699's": the attachment title is KS-1699's (census). "Closed unmerged" was NOT verified (no GitHub call).
- **C8:** comment c2e3c4da (3 Nov) says gap 2 "waits on Kam's card". Both rulings were already made on 20 Oct, so the ticket text was stale when written. Stuart's 06144abb (20 Oct) and his subscription are confirmed in the census.
- **C9:** KS-1695's branchName is not in S 136th's census (no such key). The seat reads it.
- **C10, a fault of mine:** two read commands in the partial-clone worktree (`git grep` over the whole tree, and `git log -S`) made git try a promisor blob fetch from GitHub. Both failed on publickey, so nothing was fetched and nothing was written. That was a network attempt the commission forbade. Afterwards I read file by file with `git show`. The brief carries the trap for the seat.

## Read whole / in part
- **Whole:** both ruling `show` outputs, plus the spelling ruling's; PLAN.md; the W 81st brief; W 77th's HANDOVER; provenance.ts; principalId.ts. Also these line ranges: documents.ts 120-200, 327-431, 820-870, 1159-1308, 1312-1360, 1520-1560, 3255-3315 and 3770-3831; anchors.ts 60-80 and 120-231; certifications.ts 130-240, 775-800 and 1160-1200; auth.ts 60-137; the KS-1695 census entry and two of its comments, read by program.
- **In part:** documentRepo.ts 160-215 plus a grep; verificationV2.ts 160-200 plus a grep; verification.ts 1867-1891 plus a grep; keyRevokePolicy.ts 120-160; the ks2275 test (140-176 and 283-290); ks1695 cert test 340-397; the C 48th and W 77th briefs (grep); S 136th's plan mail (45-52 and 170-197); history.md (targeted greps and lines); daily note 2026-10-20 (grep); EXPIRING-GRANTS.md line 45; CLAUDE.md lines 187, 230 and 237 (grep).

## Could not establish
- develop's live tip and drift (no network).
- PR 2228's state.
- KS-1695's branchName.
- Whether any token is minted without a userId.
- Whether Platform S reads certification rows through GET /api/documents/:id.
- Whether KS-1685 is fixed. The drafter found no commit, but that is not proof it is unfixed.
- The pre-push hook's leg list at the tip.
- Whether the anchors lookup is tenant-bounded by RLS.
- The originate test count at the pin.

## Ordinal
`/usr/bin/grep -o -i` over history.md: 'seat c 49th' 0; control 'seat c 48th' 1; 'seat c 47th' 1. No `worktrees/s-c49*` and no `*seatC-49th` REC exist.
