PR 2318: NO GO (at head a8fe467136192e14c335977e946b4d4b90ac1e07; tier 1)

Gate 448 (tier 1, claude-opus-5-5), 2026-12-08. Findings only. Nothing was fixed, pushed, posted, commented, mailed, merged, deployed, or written to Linear or GitHub. GitHub was read by GET as `kksecura`, plus a full clone into this lane. The head did NOT move. Develop was already at `2ce4a5aa` (PR 2316) at my first read and did not move after that. The PR still merges cleanly onto it (below).

**Pins.** `Tue  8 Dec 2026 01:20:36 UTC` (first) and `Tue  8 Dec 2026 01:41:58 UTC` (before this verdict).
- At both reads: open, not draft, head a8fe4671, base 4525dd21, 8 commits, 16 files, +669 -49, mergeable true, unstable, updated 01:01:52Z. Develop is 2ce4a5aa.
- Body: 7204 bytes with gh's trailing newline (the drafter's 7203 without it). sha256 00131437…b56, 0 at-signs. Read three times; `cmp` rc 0 each time.

**BLUF.**
- The owner check itself is correct and tight. I ran 60 adversarial cells against a real local stand-in for originate (fetch not stubbed), and every failed read fails closed. I made 15 mutants: all are killed except M4a, which is equivalent, and M10, which only my cells kill. The builders' figures reproduce exactly.
- **Three Majors:**
  - Seeding moved one cell's subject off the door, and the door's ordinary `initiatedBy` is now pinned by no cell.
  - The owner read is never gateway-vouched, so originate reads it in the default tenant. An owner in any other tenant is refused.
  - One body sentence is contradicted by the diff.
- Fixes: two in tests, one routing or ruling decision, one body sentence (detailed under FOUND).

## FOUND

**G448-2318-1 (Major; a fixture change weakens what a cell proves). MEASURED AT RUNTIME.**
- File and line: `transfer.test.ts:1188` at head ("should return status history with initial entry"). It now uses `seedOpenedByCaller`, so the initial history entry it reads is the seed's literal, not the door's.
- I mutated the door's initial entry (`toStatus: 'g448'`):
  - base: 1 of 639 red (exactly this cell);
  - head: 0 of 660 red.
- I mutated the door's stored `initiatedBy`:
  - base: 122 red;
  - head: 16 red, all inheritance.
  - So no cell at head pins what the door writes as opener for a simple, sale or corporate opening. This contradicts Q-FIXTURE (B) and "no cell's subject may move from the door to the seed".
- Smallest change: open that cell with `openAsOwner` and read the history as the owner. Add one door cell (in the ks2049 file) in which the owner opens and the stored `initiatedBy` and history[0] are read back as the owner.

**G448-2318-2 (Major; an owner card 4 admits is refused; a code claim contradicted). MEASURED AT RUNTIME (resolution) plus READ ONLY (lookup).**
- `documentOwner.ts:26-31` sends only Accept and Authorization, straight to originate. That request carries no gateway vouch.
- originate resolves the tenant from a vouched `x-tenant-id` only (`utils/requestTenant.ts`; its provenance middleware strips unvouched `x-tenant-*`).
- My probe ran originate's real middleware and resolver:
  - P1, the request shaped as transfer sends it: tenant a0000000-…0001 (the default).
  - P2, the same with `x-tenant-id` but no vouch: the default.
  - P3, the control (vouched): the caller's tenant.
- `getDocument` filters `AND tenant_id = $tenant` (`documentRepo.ts:247-257`). So, wherever the gateway vouches:
  - a document in any tenant but the default reads 404, and the transfer service answers 403, owner or not;
  - with MULTI_TENANCY_ENABLED=true and NODE_ENV=production, `extractTenantContext` answers 400 on a missing `x-tenant-id` (`packages/shared/src/db/tenant-context.ts:67-72`), which is also 403. Every ordinary opening would be refused.
- Not established: whether live owners sit outside the default tenant.
- The module's own comment (lines 5-7, "its tenant scope … apply unchanged") is false. Every test uses the default tenant.
- Smallest change: send this read through the api-gateway (it verifies the same Bearer token, sets `x-tenant-id` from it, and vouches to originate), and add a cell whose owner's token names a non-default tenant. Or get a ruling that only the default tenant opens.

**G448-2318-3 (Major; a body claim contradicted by measurement). MEASURED.**
- The body's first NOT RUN bullet says the Playwright fixture `tests/api/transfer.api.spec.ts` is "written, linted and parsed, NOT RUN".
- The PR's 16 files (my numstat equals `pulls/2318/files`, `cmp` rc 0; a perturbed control differs) do not include it, and the same bullet then says "NOT changed". The second is true. The patch lies unapplied in the builder's folder (C 71st Q1 = a).
- Smallest change, body only: "The Python fixture (…): written, parsed and ruff-checked, NOT RUN. tests/api/transfer.api.spec.ts is NOT changed (a held patch is in the builder's record, not in this PR): …"

**G448-2318-4 (Medium; a 4xx answered 403 where a failed read was meant). MEASURED AT RUNTIME.**
- `documentOwner.ts:40` makes any 4xx `refused`. My A8 cells: originate 400, 401, 408, 409, 410, 429 and 451 each give 403 FORBIDDEN, nothing saved.
- Under the ruled "403 for every refusal that is not a failed read, 503 for a failed read":
  - 408, 429 and the 400 of G448-2318-2 are failed reads;
  - a 401 (the token is rejected at originate after transfer accepted it) is too.
- Fix: `refused` for 403 and 404 only; every other non-200 `failed`.

**G448-2318-5 (Medium; a surviving mutant).** M10 (`redirect: 'follow'`) survives all 660 builder cells, because the stubbed fetch cannot redirect. My A8 cells (301, 302, 307 against a real server) kill it. So G1(f), the token never going to another host, is unpinned in the PR. Fix: one cell with a real local server answering 302. MEASURED.

**G448-2318-6 (Medium; deployable config incomplete). READ ONLY.**
- The transfer container app in `deployment/azure/services.bicep` (line 1914 on) sets no ORIGINATE_SERVICE_URL. Only the gateway does (line 663), and the env.*.json files carry it for the gateway alone.
- An Azure build from this tree would read `http://originate:4000`, so every ordinary opening would be 503.
- The body does say "Any deployment of this PR needs it". Fix: add the variable to the transfer app.

**G448-2318-7 (Low; the body omits two NOT RUN items).**
- It drops two NOT RUN items the mail has: "any gateway path" and hook legs 3, 4 and 8.
- "The pre-merge acknowledgement boxes are left unticked": the body holds no ack box at all (0 `ack:` markers). Both "Pre-merge acknowledged" rows pass only with a `##[warning]` because ENFORCE_PREMERGE_ACK is unset (job logs read).

**Notes (not blocking).**
- M4a (owner compared with currentOwnerId) is equivalent: the cheap check already gives fold(currentOwnerId) = fold(caller), both non-empty, and the fold is transitive.
- R14 pins only that a signal exists. My A8t measured the 503 at 5014 ms.
- The KS-2081 key refusal keeps its own body (G5, A6), which predates this PR.

## TESTED, and HOW (instrument, rc)
- **Clone.**
  - Full: shallow false; promisor rc 1, and the key list holds no promisor key.
  - The refs equal the pins. The merge ref is 163e0dbf with parents 4525dd21 and a8fe4671, so it is head merged into the OLD develop; its tree 1299330e equals my merge-tree against the base.
  - `merge-tree --write-tree develop head` rc 0, tree e67c2340. That merge commit (517fde1a, local) differs from the head only by PR 2316's 3 CI files, so services/transfer is byte-identical to the head.
  - Lock sha256 0340591c… at base, head and develop. `npm ci --offline --ignore-scripts` rc 0 at both; shared build rc 0.
- **G1.**
  - (a), (b): the owner comes from originate's answer and the caller from `signedInCaller(req.user)`; my mutants M1, M3 and M4b go red.
  - (c): every failed path gives 503 with 0 rows (A7, A8, A8t, A8u).
  - (d): `sameId` is empty-safe and folds ASCII case; spaces give 403.
  - (e): see G448-2318-4.
  - (f): only the Authorization header and the URL; header names `accept, accept-encoding, accept-language, authorization, connection, host, sec-fetch-mode, user-agent`; cookie, x-tenant-id, x-gateway-vouch and x-api-key were not forwarded (A9).
  - (g): the KS-2081 edit is comment text only.
- **G3.**
  - Suite: base 639/639 in 24 files; head 660/660 in 25 files. The only difference is the new file.
  - The new file at base, run twice: R1-R14 fail by AssertionError, G1-G7 pass.
  - The new file at head, run twice: 21/21.
  - `tsc --noEmit` rc 0 at head and base.
  - ESLint (API, cwd Blockchain/Dev), 11 files: 0 errors and 1 warning, index.ts:666 `no-useless-assignment`. The same warning is at base index.ts:630, so it predates the PR.
  - Node v26.8.1 on every run.
  - No CI job runs this suite on a PR (`ci.yml` is workflow_dispatch only, `lts/*`). The APIs used (fetch, AbortSignal.timeout) exist on Node 24; I did not run on 24.
- **G4.** 15 mutants, each proven landed (marker 1, git diff numstat) and restored (sha256 equal; `index.ts` 31533ade… = the builders' pre-mutant sha). Whole suite plus my file each time:
  - M1: 16 red. M2: 27. M3: 56. M4a: 0 (equivalent). M4b: 15.
  - M5 simple: 55. M5 sale: 6. M5 corporate: 6.
  - M6: 3. M7: 1 (R8). M8: 2. M9 (check after the save): 34.
  - M10: 3, mine only. M11: 2. M12: 2. M13: 2.
- **G5.** Cells A0-A12, 60 in all: head 60/60, base 9/60.
  - Non-owner on each type and both mounts: base 201, head 403, 0 rows.
  - Another document's owner: 403. A body naming the owner, sent by someone else: 403, no notice.
  - documentId: missing, `..`, `/`, a leading dot or dash, `%`, `?`, a space and 129 characters each give 400 with no read; 128 characters gives a read.
  - Administrator not owner: 403. Administrator who is the owner: 201. `system` token: KS-2081 403, no read.
  - Owner `''`: 403. Owner null, numeric, missing, wrapped, array, null body or non-JSON body: 503.
  - Upper-case owner id: 201.
- **G6.**
  - Re-derived by my program: titles equal in 24 files; expect lines 35/35, 82/82, 11→10, 26→25, 61/61, 106/106. The only removed line is `expect(res.status).toBe(201);` (both ks2055 files).
  - (a): the seeded row and notices read byte-equal (normalised ids and times) to the door's at base, for all 3 types, through by-id ×3, document list, notices ×2 and lists ×2.
  - (b): `seededDb` answers only while `on`, and throws on any other query.
  - (c): at base, 25 door POSTs. At head: 8 `openAsOwner` (7 cells), 15 `seedOpenedByCaller` and 2 left on the door (400 cells). C 70th's 25 is right. One subject moved: G448-2318-1.
  - (d): P5's expect lines are byte-equal. It now pins that inheritance opens with no user id.
  - (e): Python AST: 6 test functions, bodies equal (a perturbed control differs).
    - originate's 201 has top-level `id`, `doc-<ms>-<8hex>`, matching the pattern.
    - `/users/me` and `/documents` are used by sibling tests under the same client.
    - GET /:id looks that external_id up first.
    - ruff is not installed: NOT TESTED.

## THE CENSUS
I grepped services/transfer/src, excluding `__tests__` (rc 0).
- `dbSaveTransfer` at 631 runs after `admitOrdinaryOpening` (579). The others write rows that already exist:
  - 822 approve, 898 reject, 971 execute completion and 1023 cancel;
  - `memTransfers.set` 171/308.
- `INSERT INTO svc_transfers` appears once (185; positive control).
- `loadFromDb` is boot and tests only. Mounts 656/657 both use the handler (control).
- delegations.ts and workflows.ts write no transfer. The "initiate" at 505 is the index text.
- Migrations and init SQL only CREATE (0 INSERT).
- Outside the PR: originate `/:id/transfer-custody` (documents.ts:2229) sets `owner_user_id` (2593) by role or scope. Reported.

## WHAT THE CHANGE NEWLY REFUSES
| Caller (file:line) | Opens as | Base | Head | Evidence |
|---|---|---|---|---|
| SDK `sdk/javascript/src/modules/transfers.ts:88` | caller's token | 201 for anyone | **NEWLY REFUSED** unless the owner on record; 503 if originate unreadable | source + A1/A4 |
| Gateway proxy `api-gateway/src/routes/proxy.ts:1204` | forwards Authorization unchanged (312-313) | — | owner only | READ ONLY |
| Owner whose document is in a non-default tenant | owner | 201 | **NEWLY REFUSED** (G448-2318-2) | probe P1-P3 |
| Python fixture `test_get_by_id_object_authorization.py` | owner of a created document | — | NOT RUN | AST |
| `tests/api/transfer.api.spec.ts:23,37,48,86` | issuer, no transferType or currentOwnerId | 400 | 400 | source |
| `full-certification-flow.api.spec.ts:123` | no transferType | 400 | 400 | source |
| `local-platform-smoke.spec.ts:318`, `full-stakeholder-browser.spec.ts:793` | no token | 401 | 401 | source |
| `test-data.ts:108`, `recruitment-data.ts:279` | path constants only | — | — | source |

- The issuer frontend only lists (`TransferList.tsx:86`, GET).
- Gateway batch sends delegations only.
- Platform S, Extranet and the MCP server: 0 files name `api/transfers`. Controls: `api/documents` 8, `/api/` 13, `documents` 21.

## INHERITANCE AT HEAD (reported, not judged)
A10, both at head:
- A stranger opens inheritance: 201, no read.
- A token with no user id opens inheritance: 201, no read.

The same token opening simple gets 403 with the one body.

## THE FORMER OWNER (measured, not judged)
A11 at head:
- open 201, approve 200, execute 200, then `completed`.
- During approve and execute the transfer service sent 0 requests to originate (0 non-GET), so nothing tells originate the owner changed.
- With originate's record therefore unchanged, the old owner opens again: 201. The new owner is refused: 403. At base both get 201.

## THE MERGE RESULT
- Clean onto 2ce4a5aa (rc 0). `refs/pull/2318/merge` is stale (built on 4525dd21).
- The move adds only PR 2316's workflow and shell-test changes. No transfer figure changes.
- Develop's Code Security Gates list shrank (3 FAILED, against 6 at the head), so a re-run may change that row. It stays red on develop.

## THE HOOK
"PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED." Legs 3, 4 and 8 did not run. That is not a pass.

## NOT RUN BY ANYONE
- The Python fixture. The CI Schemathesis row's log never names the file (0 mentions against 392 for "schemathesis"); its provisioning was DEGRADED.
- The four platform suites, against a stack.
- originate live. Any gateway path. Hook legs 3, 4 and 8.
- A non-default tenant.

## ANY RED CHECK
Head, 19 rows, no next page, both reads. The reds are Akto, Code Security Gates, Dependency Audit, k6 and Playwright. Each failing line is the same on the control 2430a17f, and none is this PR's doing:
- **Akto:** "REFUSED: config.aktoImageVersion 2.46.5 is behind … 2.50.8".
- **k6:** "2 run account(s) cannot log in".
- **Playwright:** "systemTest/oxlint is not installed".
- **Dependency Audit:** "audit-contract suites are red".
- **Code Security Gates:** 6 FAILED, a subset of the control's 7.

Develop, old and new tip: 7 rows, the same 4 reds, and no Dependency Audit row. PR 2316 does not explain these four. No red at the head is green on both develop and the control.

## NOT TESTED
- ruff. Node 24.
- originate, the gateway and the tenant path live.
- Linear's parsing of "not closed here (KS-2049 PR 2)": its published page (linear.app/docs/github) lists "closed" as a magic word but does not say whether words in between count. The commit stays; the squash message must drop it. Closing words in title and branch: none (planted control found). Body: "NOT closed by this PR" (no id after it). No card id in the body (control found).
- Card 4 in the live body: yes, in substance ("the owner is the owner on the document's record, with the issuer counting as the owner where none is recorded"), with no card id. I did not read the store's delivered mark.

## PROVENANCE
- PR object, both pins | `_work/g448-gh/pr1.json`, `pr2.json` | read 2026-12-08 01:20 and 01:41 UTC
- Body ×3 | `_work/g448_body1.md`, `g448_body2.md`, `g448_body3.md` | read 2026-12-08 01:26 and 01:41 UTC
- Clone, merge-tree, numstat | `_work/g448_clone.out`, `g448_numstat.txt` | read 2026-12-08 01:21 UTC
- Suites, tsc, eslint | `_work/g448_suite_*.out`, `g448_tsc_*.out`, `g448_eslint_*.out` | read 2026-12-08 01:23 to 01:25 UTC
- Cells | `_work/g448-adversarial.test.ts`, `g448_adv_cells.txt` | read 2026-12-08 01:29 UTC
- Tenant probe | `_work/g448_tenant_probe.*` | read 2026-12-08 01:26 UTC
- Mutants | `_work/g448_mutants.out`, `g448_mutants_m9.out`, `g448_mut_door.out` | read 2026-12-08 01:30 to 01:36 UTC
- Seed compare, fixtures | `_work/g448_seed_*.out`, `g448_fixtures.out` | read 2026-12-08 01:34 UTC
- Check rows, job logs | `_work/g448_checks*.out`, `g448_log_*.txt` | read 2026-12-08 01:37 to 01:42 UTC
- Linear magic words | https://linear.app/docs/github | read 2026-12-08

**First-attempt harness faults (11, in `_work/g448_faults.txt`):**
1. An `=`-word refused by a hook.
2. A `git -C $C worktree` with a variable path refused by a hook.
3. A `cd` in the first suite script, replaced by `--root` and base re-run.
4. The eslint CLI used the wrong cwd, so I used the API.
5. An unquoted `--include` glob.
6. The json reporter hid the cell logs.
7. M9's anchor was not unique.
8. An `mv -n` to a trash name that already existed skipped silently, leaving my file in the base worktree; it was found and moved, and no base whole-suite run followed.
9. The AST count first saw only module-level functions.
10. A `set -- $p` was refused.
11. gh needed `--allow-escape-sequences` for logs.

**Writes outside this lane: none.** Everything (clone, 4 worktrees, node_modules, probes, logs) is under `_work/`. Builder folders were read with cat and sed only.
