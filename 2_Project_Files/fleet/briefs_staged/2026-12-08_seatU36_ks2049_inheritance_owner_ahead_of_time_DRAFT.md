# BRIEF: Seat U 36th, Secuura/Blockchain-U. BUILD seat (routing row C3, Opus). KS-2049 (High): who may open a handover in the transfer service. (1) the owner names an executor and an heir ahead of time, stored; (2) an inheritance handover opens only as such a designation names; (3) an ordinary handover opens only for its current owner. Needs a DATABASE CHANGE. PLAN QUESTION FIRST and WAIT for my written confirmation before ANY code; the migration is a STOP until then. Red then green, ONE PR against develop, READY FOR QA, STOP. No merge, no deploy, no migration run on any box, nothing posted on Linear.

Marks: [T] read by the drafter at develop `2345bb97c72f4a10594021034e4cb33ca23a7972` through the GitHub API (read only); the shared checkout is at `0e6479d7` (2026-11-10) and does not hold the tip. [G] reported by QA gate 229 in KS-2049's comment of 2026-11-06, measured at head cd44efa7ebb3, not re-run. [C] the coordinator's statement, not established by the drafter. Every line number is a pointer: re-read each with your own `grep -n` at your pin.

## CONTEXT RULES
- Statusline at boot and after each gate run. 70 percent: HANDOVER.md. 75 percent: ONE line mail and wrap. Say in the plan mail whether it fits, or should split into two PRs (store first, opening rule second).
- Open NO memory note. Long outputs go to files; read back counts and rc only. Every scratch file inside your record folder.
- NO `cd`; zsh rules (no word starting with an equals sign); never `rm` (`mv -n`); never `--no-verify`, no force push, no amend or rebase of a pushed commit, no `--admin`; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control; never pass a count through `head` or `cut`.
- Your OWN full clone from origin's develop, never the shared checkout `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files` (no git there). Prove it full (`git rev-parse --is-shallow-repository` false; `git config --get remote.origin.promisor` empty). List `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees` at boot; touch no tree that is not yours. State `git branch --show-current` before the first commit.

## model: claude-opus-5-5
If your pane's model differs, say so first.

## IDENTITY
Seat U 36th (lane U, pane `Secuura/Blockchain-U`). Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatU-36th/`. Ordinal: count 'seat u 36th' (drafter's count 0) and the control 'seat u 35th' (drafter's count 1) with `/usr/bin/grep -i -c` over `history.md` in that folder's parent; read each hit; if a 36th ENTRY exists take the next free ordinal and say so. Mail to Wednesday only: `[Secuura/Blockchain-U -> Wednesday] <KIND> ... (Seat U 36th)`, body line 1 `Seat U 36th`, no at-sign. Save the boot preflight; every warning goes verbatim into the plan mail.
KIT: `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-35th/`: read `HANDOVER.md`; copy what fits (`push.sh`, `jest_sum.py`) into YOUR folder and re-key it; never edit theirs; never run a push into a folder a push already used.

## AUTHORITY
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 11, `WEDNESDAY: close, merge and archive, and clear the Secuura board, RENEWED` (card `secuura-grants-reask-after-stop-1206` = b). EXPIRES: "END OF SUNDAY 2026-12-13". Build-lane words: "build lanes on tickets with real work left, each behind its QA gate". Same row: "NOT RENEWED: the DEPLOY grant (given 2026-11-23) stays DEAD."
NOT COVERED: any deploy; running a migration on any box; any message to Stuart, Peter or any person; the merge (a separate seat, on Wednesday's GO after the gate); Linear state changes and comments. Use the clone's remote; push only after the push-now step.

## RULED BY KAM, NOT YET IN AN ARTEFACT
- Kam, live board 2026-12-08 06:57 view=wednesday, verbatim: "Decision secuura-ks2049-who-may-open-inheritance-handover-1207: c — Only the owner, ahead of time | note: build it now". Option c, verbatim: label "Only the owner, ahead of time", detail "The owner names executor and heir while alive. More building: the executor is not stored today."
- NOT chosen: a "Nobody, until there is a proper process" ("Inheritance handovers are switched off; ordinary handovers are unaffected."); b "Only a Secuura platform administrator" ("The administrator opens it after seeing proof; executor and heir still approve as you ruled.").
- The card also told him, and he did not say otherwise: "Ordinary handovers are not part of this card: I read your 16 November rule and the contract as already saying only the current owner may open one, and will build that unless you say otherwise." [C] Wednesday's reading of 7 Dec (panel bf-5208deb5607f), not overruled: KS-2049 ordinary handovers owner-only; KS-2051 holder-only.
- Where it must land: this brief; your commit messages; the PR body (one plain sentence, card not named); a KS-2049 comment that a BOARD seat posts (you only draft it).
- NOT his words: what "the current owner" means in code (see PLAN item 2) and who opens an inheritance handover (item 4). Those are open; your plan proposes, I confirm or take them to Kam.

## THE TICKET
KS-2049, High, Backlog: "the initiator names both parties in the body and nothing checks the caller is the current owner". Its "For the owner to decide": "bind `currentOwnerId` to the authenticated caller (or check ownership of `documentId`) at initiate, and refuse otherwise." Its one comment (2026-11-06, gate 229) [G]: "an inheritance that names a real owner as deceased, the attacker as executor and an accomplice as beneficiary reaches `executing` with no act by the owner, whose reject then reads 400. [...] This form does not survive a restart, because the executor is not stored." Read it WHOLE at boot. KS-2051 (`routes/delegations.ts`) is a different code path: NOT in this brief.

## STATE OF THE WORLD [T], to re-read at your pin
- Develop tip at the drafter's GitHub read: `2345bb97c72f` ("Refs KS-1831: sign refuses a revoked document..."). Pin yourself with `git ls-remote origin refs/heads/develop`; re-run before the push.
- Opening, `services/transfer/src/index.ts`: `initiateTransferHandler` 539, mounted on `POST /api/transfers` 620 and `/api/transfers/initiate` 621. Refuses a key (542), parses (543), `initiatedBy` = token user, else the body's `currentOwnerId` (546). `currentOwnerId`, `newOwnerId`, `deceasedId`, `executorId` are body GUIDs (379, 380, 392, 394). NOTHING compares the caller with `currentOwnerId` or reads who owns `documentId`. Inheritance needs 2 approvals (553). Saved 595; notifications 598-601. So ordinary owner-only opening is NOT true in code: scope (3) is a CHANGE.
- Not stored: `executorId`, `deceasedId`, `probateReference` live only in memory (87-90, 571-573); the INSERT 184-189 and `rowToTransfer` 209 carry none; `transferAccess.ts` 34: "`executorId` has no column". DDL `docker/init/04-sprint2-service-tables.sql` 12-42, `deployment/azure/migrate/init.sql` 931-961: no executor, heir or deceased column. No designation store anywhere the drafter searched.
- Acting doors approve 727, reject 815, execute 881, cancel 952 read `memTransfers` (filled by `loadFromDb` 300, so without `executorId` after a restart). `transferAccess.ts` `WHO_MAY` 43-68, inheritance: approve executor+newOwner (47), reject currentOwner+newOwner+executor (53), execute executor (59), cancel initiatedBy (65).
- Carry-out: execute sets `executing`, then a 2 s `setTimeout` writes a `mock_tx_` hash and `completed` (index.ts 914-937). No chain call, wallet or outbound HTTP in the four transfer files the drafter searched. The validator line "Only current owner can transfer" (`contracts/secuura/validators/document_contract.ak` 256) is NOT called by this service.
- Document owner of record lives in originate: `documents.owner_user_id` (`docker/init/01-schema.sql` 143), read as `row.owner_user_id || row.issuer_user_id` (`services/originate/src/repositories/documentRepo.ts` 182, at 0e6479d7 only). The transfer service reads no document today.
- Migrations: SQL in `Blockchain/Dev/migrations/` (node-pg-migrate scripts, `package.json` 32-34). Newest on develop `058_ks1401_tenant_isolation_after_039.sql`; open PR 2099 adds `059_ks2060_...`, so the next free number is 060. TWO runners apply every unrecorded file: `scripts/run-migrations.sh` and the api-gateway at boot (`startup-migrations.ts` 125-150), as 058's header says: a migration on develop lands on the next box that boots the gateway from that tree.
- Callers of the opening routes (outside the transfer service at 0e6479d7): SDK `sdk/javascript/src/modules/transfers.ts` 88; gateway `services/api-gateway/src/routes/proxy.ts` 1108-1110, `src/index.ts` 394; e2e `tests/e2e/tests/api/transfer.api.spec.ts` 23, 37, 48, 86, `integration/full-certification-flow.api.spec.ts` 123; fixtures `fixtures/test-data.ts` 108, `recruitment/fixtures/recruitment-data.ts` 279. The issuer front end only LISTS (`TransferList.tsx` 86); no front end opens one. Unit tests opening as a NON-owner: `ks2038-transfer-doors-refuse-a-stranger-and-record-the-signed-in-actor.test.ts` `makeTransfer` 126-141 (opens as INITIATOR naming OWNER; EXPECTED 56-81 has an initiator column); also `transfer.test.ts` 766-1000, `ks2081-...`, `ks1703-transfer-get-doors-...`, `ks2055-...`: read each.
- Drafter's frame: `Blockchain/Dev` frontend, sdk, services, mobile, connectors, tests, scripts, packages (TS, TSX, JS, SQL), no node_modules, dist, build, deploy. OUTSIDE it: Platform S, the extranet, Python and shell clients, `MCP Deployment`, anything outside `Blockchain/Dev`, files added after 0e6479d7 outside the transfer service. Re-run it at your pin over the whole repo.

## SCOPE (numbered; each tied to the lines above)
1. DESIGNATION. Only the owner of a document, signed in as themselves (a person, not a key: as `refuseNonUserPrincipal` 529-533), can name an executor and an heir for that document ahead of time, and that designation is STORED (a database change). Nothing in the code knows "alive": read "while alive" as "the owner acts for themself while signed in"; say so in the plan.
2. INHERITANCE OPENING. `transferType: 'inheritance'` at 539 opens ONLY where such a stored designation exists for `documentId`, and ONLY as it names: `currentOwnerId` = the designating owner, `executorId` = the designated executor, `newOwnerId` = the designated heir; the caller as your plan proposes (item 4). Anyone else is refused with a clear error, the same shape on both mounts (620, 621), checked before the save at 595 and before any notification.
3. ORDINARY OPENING. `simple`, `sale`, `corporate` open only for the current owner (a CHANGE at 546: today anyone may name anyone). What "current owner" means is plan item 2.
4. TESTS. MUST FAIL (refused, nothing saved, no notification): a stranger naming a real owner as deceased, themselves as executor and a friend as heir (the card's attack), with no designation; the same with a designation naming someone else; a designated executor naming a different heir; a key; an ordinary transfer opened by a non-owner. MUST SUCCEED: the designated executor opens it exactly as designated and it walks approve and execute as `WHO_MAY` 43-68 says; the owner opens an ordinary transfer. Plus the designation route: owner may, non-owner, key and stranger may not.
5. NOTHING EXISTING IS DELETED OR ALTERED. No migration or code deletes, rewrites or back-fills any existing `svc_transfers` row, approval or notification. Rows already open stay as they are; what happens to them is a question I take to Kam. The `WHO_MAY` table is not edited unless my ANSWER licenses it.

## THE PLAN MUST ANSWER, FROM THE CODE AT YOUR PIN
1. Data model: what is stored (owner, document, executor, heir, when, by whom), which table, which database, the migration file name and number, its runner(s), and the matching DDL in the docker init and Azure init files. NAME what must be stored; I confirm before you write the migration.
2. "Current owner": the options you see (the token user equal to the body's `currentOwnerId`; the document's owner of record in originate; both), what each needs (a cross-service read is new: how, and whether RLS on `documents` allows it), and what each leaves open (gate 229's "owner is whoever the opener typed").
3. Designation route: path, verbs (create, replace, withdraw?), errors, where it is mounted, gateway proxy, OpenAPI and SDK changes.
4. Who opens an inheritance handover: the designated executor only, or the executor or the heir. Your recommendation; I take it to Kam if it is not obvious from the ruling.
5. EVERY call site of `initiateTransferHandler` and of each new route, across the whole repo, listed BEFORE any gating; per caller, what it sends and whether it still succeeds.
6. Existing rows, code path only: what an open inheritance row with no designation can still do after your change (approve, reject, execute, cancel; after a restart `executorId` is gone). Whether such rows exist on Kintsugi or demo is NOT measured and you do not query any box.
7. Existing cells that change because opening becomes owner-only (the ks2038 initiator column, transfer.test.ts openers): each by name, base and head expectation, and why it is a rule change and not a weakened assertion. Say what the initiator column means once the opener must be the owner.
8. Tests, red set predicted before the first run, mutants (drop the designation check; drop the owner check; accept a designation for another document), the files you will touch, fragment pair, launcher warnings verbatim, statusline figure, one PR or two.

## STOP (mail a QUESTION, do not decide)
The migration before my written confirmation; a destructive migration (DROP, DELETE, UPDATE of existing rows, a NOT NULL on an existing column): STOP to Kam. Any chain write, any wallet, any contract change; any change to who is an "owner" of a document in originate; any edit to `WHO_MAY` without a licence; any new dependency; any change to originate's transfer-custody route; anything you cannot establish from code; a rule choice my ANSWER did not make.

## STEPS
1. Boot: preflight saved; ordinal; identity (`gh api user --jq .login` prints `kksecura` under the project gh config); card re-read (`bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-ks2049-who-may-open-inheritance-handover-1207`, to a file); develop pinned; own clone proven full; worktree list; KS-2049 read whole; open PRs touching `services/transfer/` or `migrations/` listed (read only).
2. Run `npm --prefix services/originate run generate` from `Blockchain/Dev` in the fresh clone before the first push (the pre-push hook's leg 14 fails without the generated Prisma client). Build `packages/shared` before the first test. BEFORE figures: the whole transfer suite at base, failing SET recorded.
3. PLAN mail (QUESTION, topic `plan confirmation`), items 1-8, then WAIT for my written ANSWER before ANY edit; re-check the inbox about every 3 minutes.
4. Build: tests first, RED for the stated reason, then the change, then GREEN. Mutants each turn a named cell red; runs saved. No assertion weakened: shown by program over every touched existing test (assertion lines and cell names, base vs head). Whole transfer suite after; tsc, lint, `npm run check:openapi`, `node scripts/docs-fragments.mjs check`, the audit gates. Commits `Refs KS-2049: ...`.
5. Ask `push now? (Seat U 36th)` and WAIT. Push through the hook, no bypass, `ServerAliveInterval=30` on the ssh command of every push; quote the verdict verbatim and the legs run; PREFLIGHT INCOMPLETE is never called a pass; a REFUSAL is mailed, never retried. `git ls-remote origin <branch>` in the same action before saying it landed.
6. ONE PR into develop, title `Refs KS-2049:`, Test Evidence (touched / ran / NOT run), one plain sentence of the rule, the line "the migration is on this branch and has been run on no box", no closing word.
7. READY FOR QA mail: PR, head 40-hex read from origin in the same action, diff stat, red-proof table, mutants, suite counts before and after, every call site and its fate, the migration file and what it creates, the hook verdict, what was NOT run. Draft ONE KS-2049 comment (BLUF first) in your folder; mail path, bytes, sha256; leave it UNPOSTED. WAIT; wrap on my word.

## ORDER
Boot; pin; card; ticket; call sites; BEFORE; plan QUESTION; WAIT; red; green; mutants; gates; push now?; WAIT; push; PR; READY FOR QA; draft; WAIT; wrap.

## OUT OF SCOPE
KS-2051 and `routes/delegations.ts`; `WHO_MAY` unless licensed; originate's `/transfer-custody`; the contract, chain, wallet, anchoring; the front end; proof of death; any existing row; running any migration; merge; gate; deploy; Linear; messages to people.

NOT read by the drafter: the 16 November rule; panel bf-5208deb5607f's text; `delegationService.ts`; `scripts/run-migrations.sh`; originate at the tip; RLS on `documents`; e2e specs beyond the lines named; Platform S; any box.

PROVENANCE:
- Card text, options a b c, BLUF, ruled_choice c | /Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/decisions.json | read 2026-12-08
- Grant row line 11 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-08
- Panel bf-5208deb5607f on line 186 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/daily/2026-12-07.md | read 2026-12-08
- Opening handler, schema, save, doors, execute timer at 2345bb97c72f | GitHub API, Secuura/Distributed_Secuura Blockchain/Dev/services/transfer/src/index.ts | read 2026-12-08
- WHO_MAY, executorId has no column at 2345bb97c72f | GitHub API, Blockchain/Dev/services/transfer/src/services/transferAccess.ts | read 2026-12-08
- svc_transfers DDL, documents.owner_user_id at 2345bb97c72f | GitHub API, Blockchain/Dev/docker/init/04-sprint2-service-tables.sql, 01-schema.sql, deployment/azure/migrate/init.sql | read 2026-12-08
- Migration 058, runners, scripts at 2345bb97c72f | GitHub API, Blockchain/Dev/migrations/058_ks1401_tenant_isolation_after_039.sql, package.json, services/api-gateway/src/startup-migrations.ts | read 2026-12-08
- PR 2099 adds 059 | GitHub API, open pull requests of Secuura/Distributed_Secuura | read 2026-12-08
- ks2038 opener and table at 2345bb97c72f | GitHub API, Blockchain/Dev/services/transfer/src/__tests__/ks2038-transfer-doors-refuse-a-stranger-and-record-the-signed-in-actor.test.ts | read 2026-12-08
- Contract line 256, same bytes at tip | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/contracts/secuura/validators/document_contract.ak | read 2026-12-08
- Owner with issuer fallback, at 0e6479d7 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/originate/src/repositories/documentRepo.ts | read 2026-12-08
- Callers outside the service, at 0e6479d7 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev | read 2026-12-08
- KS-2049 and its comment, KS-2051 | Linear GraphQL API | read 2026-12-08
- Ordinal counts | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08
- Form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatU34_ks1882_issue_rule_person_or_admin.md | read 2026-12-08

COORDINATOR'S STAMP: <<COORDINATOR STAMP>>

SELF-CHECK: re-read end-to-end for contradictions | <STAMP>
