PR 2323: GO WITH NOTES (at head 5ee09513ec6647a3192a79e7d33a4b60bb6789e9; tier 1)

Gate 453 (claude-opus-5-5, G1), first and full gate, merge base 84fb5513 to head 5ee09513. **Scope:** this GO means both services accept `read-confirm` as asked and nothing more changed. Sibling parity holds. Payload and personal-data behaviour is as the body says, and the merged spec passes its checks. It does NOT cover any deploy, the served spec, Platform S or Linear. The merge waits on Wednesday's word. The gate never merges, pushes, or writes to Linear, a board or GitHub; GitHub was read by GET as `kksecura`. Neither the head nor develop moved during the gate.

**Pins.** First read `Tue  8 Dec 2026 22:02:49 UTC`; before this verdict `Tue  8 Dec 2026 22:16:10 UTC`. Both reads: open, not draft, not merged, mergeable true, unstable. Head 5ee09513; 1 commit, 10 files, +218 -4; develop 915092295c3b; body 2778 bytes, sha256 a7d4dda2…1a32 (two reads per pin, `cmp` rc 0; pin 1 vs pin 2 rc 0).

**BLUF.**
- Both endpoints accept `read-confirm` at the head and on the merged tree. Measured through the real originate router: 201, no document write, anchor on the current hash. On anchoring's flat schema: accepted, and `read-confirmed` is refused on both. The source change is exactly the two tuple entries plus comments.
- No Major, Medium or Low. Every builder figure reproduces exactly under Node v24.23.0. The merged tree's check:openapi is rc 0 and docs-fragments is OK, and the yaml diff from develop is exactly 3 verb lines.
- Personal data: K stores any payload key as sent (a synthetic email stored, encrypted), for every verb alike. Anchoring strips unknown identity keys, and `actorDid` reaches the chain, which is existing KS-1175 behaviour. Nothing is new with this verb. Notes 1 to 8.

## THE DIFF AGAINST THE ASK
`git diff --numstat 84fb5513 5ee09513`, sorted, equals GET `pulls/2323/files` (`cmp` rc 0; perturbed copy rc 1). The merge base is 84fb5513. One commit, parent 84fb5513.

| File | +/- | Why the ask needs it |
|---|---|---|
| originate `lifecycleActions.ts` | 4/0 | the verb last in `LIFECYCLE_EVENT_ACTIONS` + 3 comment lines |
| anchoring `anchorSchema.ts` | 3/0 | the verb last in `LIFECYCLE_VERBS` + 2 comment lines |
| `docs/openapi/secuura-api.yaml` | 3/0 | generated: three enum lines |
| `docs/VOCABULARY.md` | 7/1 | "25 verbs" to 26; the verb in the §2 and §3 blocks; one bullet |
| originate `lifecycleEventRepo.test.ts` | 10/2 | set pin, order pin, one KS-2425 cell |
| originate `ks2425-read-confirm-lifecycle-event.test.ts` | 171/0 | new route-level cell + control |
| originate `ks1293-…-hermetic.test.ts` | 1/0 | manifest line for the new test file |
| anchoring `anchorSchema.test.ts` | 9/1 | pin + one cell |
| `Projects Documents/fragments/{cheat,flow}/KS-2425-…html` | 3/0, 7/0 | docs fragments (approved, C 76th answers) |

`ACCEPTED_LIFECYCLE_VERBS` spreads `LIFECYCLE_VERBS`: READ at `anchorSchema.ts:101-104` (`...LIFECYCLE_VERBS, ...TRANSITIONAL_LIFECYCLE_VERBS`), and MEASURED: runtime `ACCEPTED_LIFECYCLE_VERBS.includes('read-confirm')` true; `read-confirmed` refused (`g453_aprobe_head.json` = `_mrg.json`, `cmp` rc 0).

## PARITY CENSUS
Precedent `0fd21361d` (PR 1059): 6 files, namely VOCABULARY.md, secuura-api.yaml, both tuples and both pin tests. This PR touches all six, plus the route test, the manifest line and the fragments.
**Frame:** `git grep` at 5ee09513 over the 3533 tracked files under `Blockchain/Dev`. Files and lines: `'note'` 11/21, `'certified'` 77/156, `'verified'` 44/86, `share-attach-consent` 7/14, `LIFECYCLE_EVENT_ACTIONS` 10/34, `LIFECYCLE_VERBS` 5/34, `ACCEPTED_LIFECYCLE_VERBS` 5/14; double-quoted forms 3, 8, 20 files. Positive control: `read-confirm` is found in 8 files.
- Every file naming `share-attach-consent` names `read-confirm` too, except `lifecycleEventRepo.ts:10`. That line is a header comment that replaced its list with pointers (KS-1275), so it does NOT need the verb.
- Every tuple consumer reads the tuple, not a copy: `documents.ts:3268,3273` (gate and 400 text), `originate.openapi.ts:1827,1857`, `anchoring.openapi.ts:246`, `anchorSchema.ts:241`. The tests `ks978` (order through the spec) and `ks1454` (per-verb loop) generate their cells from the tuple.
- The yaml has three enum blocks holding a sibling (lines 1296, 7368, 7416 on the merged tree), and all three hold `read-confirm`.
- C 76th's classes, re-read two per class by path:
  - A: `VOCABULARY.md:64` (verb block, has it) and `lifecycleEventRepo.ts:10` (comment).
  - B: `DocumentTypes.tsx:75` and `M365-Integration-Test-Guide.md:156`: webhook names, not verbs.
  - C: `billing/chargeable-events.ts:293` (`switch (toStatus)`, a document status) and `demo-service/…/documents.ts:54` (status).
  - D: `DocumentDetail.tsx:105` and `provenance/types.ts:9`: the issuer's own five-value set; `note` and `share-attach-consent` are absent too (Note 6).
  - E: `metricsCollector.ts:278`, an analytics DOCUMENT-category counter.
  - F: `vc/context.ts:142`, the `ProvenanceAction` VC enum.
  - All classes hold.
- Outside the frame, `share-attach-consent` is in 0 tracked files (rc 1, over 2897 files); the control (`read-confirm`) finds the 2 fragments.
- The api-gateway uses its spec copy for serving and for a path and method map only (`index.ts:633-641,723,732`); it does not validate body enums (READ).

## PAYLOAD AND PERSONAL DATA
READ `documents.ts:3242-3360` at the head. The route checks the verb against the tuple and requires that `payload`, if sent, is an object. It deletes only `payload.onBehalfOf`, and it stores `payload` through `createLifecycleEvent`, which encrypts at rest (`encodeLifecyclePayload`, `lifecycleEventRepo.ts:65`, READ, not run). It writes `actorUserId = toActorUuid(user.id, null)`. It sends anchoring `{documentId, contentHash, network}` plus `identity` verbatim (`anchorIdentity.ts:21-23`) and no documentType. There is no per-verb branch anywhere on this path.
MEASURED by in-process probe (`_work/g453_probe.test.ts`, the ks2425 file's harness: real router, connector principal, mocked repos, a loopback anchoring stub; placed in the head tree while running, then moved to `g453_trash`; 5/5, jest rc 0; cells in `g453_probe_cells.json`):
- documented payload: 201; stored exactly the three keys; `actorUserId` null; provenance `{connectorId, organizationId, tenantId, action: lifecycle:read-confirm, obo: null}`; anchor body `{documentId, contentHash: <current>, network}`; 0 document writes; log `{documentId, eventType, anchorId, txHash}` only.
- payload plus a synthetic email, name and personId: 201; **all three are stored as sent** (encrypted); none are in the anchor body or the logs.
- identity `{actorDid, actorLevel, actorEmail}`: originate forwards all three to anchoring. Anchoring's schema (MEASURED, head and merged) **strips** `actorEmail`/`actorName` and keeps `actorDid`, which `buildFlatAnchorMetadataPayload` puts on chain as `secuura.actorDid`.
- a JWT user: `actor_user_id` = that user's UUID, and no provenance row.
- `note` with the same extras (sibling control): identical storage and forwarding.
So nothing that lets a name, email or person id through is new with `read-confirm`. Payload pass-through and the identity forward are shared by every verb (Note 1). The body states it truly (lines 10 and 12).

## THE MERGED SPEC
- `git merge-tree --write-tree origin/develop 5ee09513` rc 0 gives tree 524a49807002…. That equals `refs/pull/2323/merge^{tree}` (merge f9f5c5f1, parents 91509229 and 5ee09513) and the pin.
- Merged tree, Node v24.23.0: `npm run check:openapi` rc 0 ("OK — every published example resolves to the fixture set."), yaml sha256 138b5d79… unchanged; `docs-fragments.mjs check` rc 0, "OK".
- Head: check:openapi rc 0 (yaml fd351cf8… unchanged); fragments rc 0, "OK".
- `git diff 91509229 524a4980 -- secuura-api.yaml` gives exactly `+ - read-confirm` ×3, in `FlatAnchorRequest.metadata.documentType`, `LifecycleEventRequest.action` and `LifecycleEventResponse.action`. The tree numstat develop to merged equals the PR's 10 rows.

## THE TESTS
All runs under Node v24.23.0 (`_work/g453-node24`, sha256 894ae018… equal to the original), one at a time, load1 at most 7.1.

| Run | Result | Figure claimed |
|---|---|---|
| originate, head | 257 files, 3943/3943, rc 0 | 3943/3943 (257) ✓ |
| anchoring, head | 67 files, 908 passed 1 failed (909), rc 1; only `threadTokenMint` | ✓ |
| originate, base 84fb5513 | 256 files, 3940/3940, rc 0 | ✓ |
| anchoring, base | 905 passed 1 failed (906); `threadTokenMint` red at base too | ✓ |
| RED, head with ONLY the two tuples reverted, originate | 4 failed: the ks2425 route cell (400 not 201), the set pin, the KS-2425 cell, the order pin; the three files 17 passed 4 failed | 4/17 ✓ |
| RED, anchoring, `anchorSchema.test` | 2 failed 65 passed (the pin, the KS-2425 cell); full suite 904/3 incl. threadTokenMint | 2/65 ✓ |

- Restored by sha256 (608feed5…, 24a4a51a…) both times; `git status --porcelain` empty.
- Every 🔴 cell is red with the source reverted. The cells green on reverted source are the ones titled CONTROL, by design.
- No cell is vacuous: the route cell asserts the 201, the stored payload, the null actor, the provenance, one anchor on the current hash and no document write.
- The 3 extra anchoring cells are `it.each` per-verb cells that exist only once the verb is in the tuple.
- `tsc --noEmit`: originate `tsconfig.json` rc 0, `tsconfig.test.json` rc 0; anchoring `tsconfig.json` rc 0 (no test config). Builder: "tsc build".
- eslint on the 6 `.ts` files: 0 errors 0 warnings, rc 0.

## CHECK ROWS (information)
GET at both pins, same answer: 19 check runs, one page. 11 success, 4 skipped, 4 failure: Playwright, Akto (PR), k6 smoke, Code Security Gates. Actions: 6 runs, all completed; `pr` and `PR Security Gates` failed.
The same four fail on develop's tip 91509229. Job logs:
- Playwright: "systemTest/oxlint is not installed".
- Akto: "No stack slot named, and AKTO_DASHBOARD_URL is not set".
- k6: KS-955 precondition, 2 accounts cannot log in, k6 not started.
- CSG: `ks1560_private_path_suites_link_jq`, `ks2366_legacy_cert_anchor_repair` (originate Prisma client not generated) and `package_format_gate`.

None of these touch a file in this diff. **"Build + push platform images (fresh)" succeeded and PUSHED 14 images** `ghcr.io/secuura/pk-ci-*:f9f5c5f1…` (the merge sha), originate and anchoring among them (Note 3).

## THE HOOK (13 of 16 legs is not a pass)
`push.out` (grep): legs 1, 2, 5-7 and 9-16 ran with nothing failed. Legs 3 (spec-auth), 4 (path resolvability) and 8 (served-spec consistency, KS-656) were each skipped with "local stack not up on http://localhost:6882". Leg 8 is the served-spec check this ticket will need after deploy.

## THE BODY, CLAIM BY CLAIM
`diff pr_body_approved.md live` = exactly one added line 35 (the docs-fragments Ran line), as expected.
- L4: K answers 400 "Invalid lifecycle action". ✓ red cell.
- L7 and L8: both endpoints accept it; it does not change the document. ✓ probe and aprobe.
- L10: payload not validated; object check only; stored as sent; encrypted. ✓ The route deletes `onBehalfOf` from any payload (Note 2). Encryption is READ.
- L12: identity forwarded and anchored, `actorDid` included, as for every verb. ✓
- L14: deploy order. A claim, not measurable here.
- L17-26: Touched equals the 10 files. ✓
- L29-36: every figure reproduced. ✓
No claim was contradicted or left unreproduced.

## THE SQUASH MESSAGE AND CLOSING WORDS
Scanner: keyword next to an id, either order; card ids; at-signs. Planted controls: `fixes KS-2425`, `Closes: #12`, `KS-2425 is resolved`, `Completed KS-2425`, `card-45f454ce…` and an at-sign were each caught.
Title, body, commit message and default squash text (repo `COMMIT_OR_PR_TITLE` / `COMMIT_MESSAGES`, one commit): 0 closing keywords, 0 card ids. Body and title have 0 at-signs. The commit message and default squash have 1 each, in the `Co-Authored-By: Claude Sonnet 5.5` trailer (Note 7).
**Use:** title `Refs KS-2425: accept the read-confirm lifecycle verb (#2323)`, message `Refs KS-2425`.

## FINDINGS
- **G453-2323-1 Note**, shared by every verb (ruling 3). Payload keys pass through unfiltered: a synthetic email, name and person id in `payload` are stored (encrypted) on the event row. Identity-block extras are forwarded to anchoring, which strips them. `actorDid` goes on chain via the flat path. Not new with this verb; the body says so. Fix if wanted: a separate ticket (per-verb payload allowlist). Evidence: MEASURED.
- **G453-2323-2 Note.** Body L10 says "stored as sent", but `documents.ts:3261-3263` drops `payload.onBehalfOf`. That key is irrelevant to S's documented shape. Evidence: READ.
- **G453-2323-3 Note.** On a pipeline the project calls retired, Actions built and pushed 14 CI images to ghcr tagged by the merge sha. These are CI images (`pk-ci-`), not a deploy. Evidence: job log.
- **G453-2323-4 Note** (for the deploy seat). The gateway bakes its own spec copy (`api-gateway/Dockerfile:33`), so the served spec lists the verb only after a gateway rebuild. Acceptance needs only originate and anchoring rebuilt: the gateway checks path and method, not body enums (READ). Hook leg 8 never ran.
- **G453-2323-5 Note**, not in scope. `VOCABULARY.md:169-173` still says originate's hops forward no identity and lists `/{id}/lifecycle-events`, but the probe measured the block forwarded. As C 76th noticed; no finding.
- **G453-2323-6 Note**, shared. The issuer UI (`DocumentDetail.tsx:105`) maps any action outside its five values to `created`. `note` and `share-attach-consent` are treated the same; where those events come from was not traced.
- **G453-2323-7 Note.** The squash default carries the Co-Authored-By trailer at-sign; use the message named above.
- **G453-2323-8 Note.** The red-before figure "17 passed" is per 3 files. My filtered run became the full suite (harness fault 4), so the per-file counts were read from its json: 17 passed, 4 failed.

## NOT IN SCOPE
Not judged: any deploy (Kintsugi, demo) and the served spec, any request from Platform S, Linear state (KS-2425 moved by the integration, no actor), and the VOCABULARY 168-172 wording (seen, Note 5).

## NOT RUN BY ANYONE
- Schemathesis: would fuzz the new enum value. Not needed for a GO: the value is generated from the same tuple the server checks.
- Akto: not needed; there is no auth surface change.
- Playwright: not needed; no UI change.
- k6: not needed; there is no performance-relevant path.
- Database suites (`test:integration`): migration 037's `action VARCHAR(50)` with no CHECK is a claim from C 76th that I did not read. It matters little: 12 characters fit. NOT TESTED.

## NOT TESTED
A real Postgres write and decrypt; anchoring's HTTP route with the emitter signature; the served spec; Platform S.

## HOW (instrument, rc)
- C1: numstat `cmp` rc 0.
- C2: `git grep` at 5ee09513; outside the frame rc 1 with control rc 0.
- C3: jest probe rc 0; vitest aprobe rc 0 on head and merged.
- C4: merge-tree rc 0; check:openapi rc 0 ×2; fragments rc 0 ×2.
- C5: suites as tabled; tsc rc 0 ×3; eslint rc 0.
- C6: GET rc 0, job logs rc 0 ×5.
- C7: grep.
- C8: `cmp` rc 0, `diff` rc 1 (one line).
- C9: `g453_scan.py`, controls caught.

## PROVENANCE
- Head, develop, body, state | GET pulls/2323, git/ref | read Tue  8 Dec 2026 22:02:49 UTC and 22:16:10 UTC
- Files list, commits, repo merge settings | GET | read Tue  8 Dec 2026 22:13:08 UTC
- Check runs, Actions runs, 5 job logs, develop check runs | GET | read Tue  8 Dec 2026 22:13:08-22:13:50 UTC
- Clone (from gate 452's, fetched), full, not shallow, no promisor, no alternates | `_work/g453_clone.out` | read Tue  8 Dec 2026 22:03:11 UTC
- node_modules copied from gate 452 (lock sha256 0340591c… equal on ctl, head, mrg and g452-head) | `_work/g453_wt.out` | read Tue  8 Dec 2026 22:03:51 UTC
- Suites, red, probes, spec, static | `_work/g453_*.out` | read Tue  8 Dec 2026 22:06:14-22:15:20 UTC
- Hook | C 77th `push.out` (grep) | read Tue  8 Dec 2026 22:14 UTC
- Census classes | C 76th `hits_certified_and_attach_consent.txt` | read Tue  8 Dec 2026 22:15 UTC

## HARNESS FAULTS (first attempt; `_work/g453_faults.txt`)
1. check:openapi failed `listen EINVAL`: tsx's IPC pipe path ran past the unix-socket limit under `_work/g453_t`. I re-ran with a relative TMPDIR inside each tree, then moved it to `g453_trash`.
2. The probe wrote the synthetic email (with an at-sign) into `g453_probe_cells.json`; I rewrote it in place as `(AT)`.
3. A header split in `g453_ghsum.py` (CRLF vs LF); fixed.
4. The jest path filters matched every file because the lane path contains `ks2425-read-confirm`; figures were taken from the json.

## WRITES OUTSIDE THE LANE
None. The npm cache was `_work/g453_home`; no git command ran in `!CODING/…/worktrees`; nothing ran in a seat's record folder.
