# BRIEF: Seat C 70th, Secuura/Blockchain-C. BUILD seat (routing row C3, Opus). KS-2049 PR 1 of 3: ORDINARY handover opening (simple, sale, corporate) becomes owner-only. NO database change. PLAN QUESTION FIRST and WAIT for my written answer before ANY edit. Red then green, ONE PR against develop titled `Refs KS-2049:`, READY FOR GATE, STOP. No merge, no deploy, no migration, nothing posted on Linear, no message to any person.

Marks: [H] by C 69th's HANDOVER (section number given), unverified by the drafter: re-read each with your own `grep -n` at your pin; line numbers are pointers only. [A] the coordinator's ANSWER to C 69th's plan. [K] Kam's words. [C] the coordinator's statement.

## CONTEXT RULES
- Statusline at boot and after each gate run. 78 percent: write STATE (HANDOVER.md in your record folder), send a CHECKPOINT mail, do NOT start the push or any new step; WAIT. 85 percent: stop and mail.
- Load: read `uptime` before every heavy run (a suite, the gates, the push); while load1 is 24 or more, wait.
- No memory note. Long outputs to files; read back counts and rc. Scratch in your record folder.
- NO `cd`; zsh rules (no word starting with an equals sign); never `rm` (`mv -n`); never `--no-verify`, no force push, no amend or rebase of a pushed commit, no `--admin`; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control (git grep -E has no word-boundary escape, so such a pattern reads 0 [H 6]); never pass a count through `head` or `cut`.
- Write NO git config. Author and hooks path are passed by `-c` (see STEPS).

## model: claude-opus-5-5
Routing row C3. If your pane's model field differs, say so first.

## IDENTITY
Seat C 70th (lane C, pane `Secuura/Blockchain-C`). Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatC-70th/`. Ordinal: count 'seat c 70th' and the control 'seat c 68th' with `/usr/bin/grep -i -c` over `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md`; read each hit; if a 70th ENTRY exists take the next free ordinal and say so. Mail to Wednesday only: `[Secuura/Blockchain-C -> Wednesday] <KIND> ... (Seat C 70th)`, body line 1 `Seat C 70th`, no at-sign. Kinds: QUESTION (topic `plan confirmation`), CHECKPOINT, QUESTION `push now? (Seat C 70th)`, READY FOR GATE, STATUS. Save the boot preflight; every launcher warning goes VERBATIM into the plan mail (C 69th's were F-02 and KS-907 [H 9]; yours may differ).
KIT: C 69th's record folder (path under READ ORDER; read and copy only): `scratch/g.sh`, `vt_sum.py`, `callsites_raw.txt`. Push model: `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-35th/push.sh`, re-keyed to your clone, branch and commit.

## AUTHORITY
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 11, card `secuura-grants-reask-after-stop-1206`. EXPIRES: "END OF SUNDAY 2026-12-13". Build-lane words: "build lanes on tickets with real work left, each behind its QA gate". Same row: "NOT RENEWED: the DEPLOY grant (given 2026-11-23) stays DEAD."
NOT COVERED: any deploy; running a migration on any box; any message to Stuart, Peter or any person; the merge (a separate seat, on Wednesday's word after the gate); Linear state changes and comments. Push ONLY on the coordinator's written YES to `push now?`. Re-read the grants file at boot.

## RULED BY KAM, NOT YET IN AN ARTEFACT
Kam, live board 2026-12-08, verbatim, with the card ids:
- 06:57: "Decision secuura-ks2049-who-may-open-inheritance-handover-1207: c — Only the owner, ahead of time | note: build it now". Option c detail: "The owner names executor and heir while alive. More building: the executor is not stored today."
- 10:14:00: "Decision secuura-ks2049-what-current-owner-means-1208: a — The owner on the document's record". Detail: "The transfer service asks the document service who owns the document and admits only that person. Where no owner is recorded, the issuer counts as the owner, as the document service already treats it."
- 10:13:48: "Decision secuura-ks2049-who-opens-inheritance-after-naming-1208: b — The named executor or the named heir". Detail: "Either may start it; the other still has to approve."
- 10:13:40: "Decision secuura-ks2049-protection-while-owner-alive-1208: a — A waiting period the owner can stop". Detail: "After the executor starts it, nothing counts for a set number of days (I suggest 14). The owner is notified and can reject at any point in that time."
NOT chosen: card 1 a "Nobody, until there is a proper process" and b "Only a Secuura platform administrator"; card 2 b and c; card 3 a "Only the named executor"; card 4 b "A platform administrator confirms first" and c "Nothing more".
The 14 days is the COORDINATOR'S SUGGESTION on card 4, NOT a number Kam chose separately. It is PR 3's matter; PR 1 builds no waiting period.
Card 1 also told him, and he did not say otherwise: "Ordinary handovers are not part of this card: I read your 16 November rule and the contract as already saying only the current owner may open one, and will build that unless you say otherwise." [C] KS-2049 ordinary handovers owner-only; KS-2051 is holder-only and not in this brief.
Where it must land: your commit messages and the PR body, as one plain sentence per rule (cards not named). PR 1 builds the ordinary-handover rule and card 2's meaning of owner only; cards 1, 3 and 4 on inheritance are PR 2 and PR 3 and are NOT claimed as built. A KS-2049 comment is for a board seat; you post none.

## THE COORDINATOR'S READING, NOT KAM'S WORDS (never write these as his)
- Q-DELEGATE [A]: no delegate arm; a delegate is refused like anyone else. MY READING, told to Kam.
- Q-OWNERLESS [A]: where both owner and issuer are empty nobody may open. Follows from his card 2 words and adds no rule; still the coordinator's reading of them.
- Q-INTERIM [A]: between PR 1 and PR 2 inheritance opening stays as today; no interim rule is invented.
- The platform administrator who reads a document but is not its owner is refused (plan reading, accepted [A]; card 1 option b was not chosen).
- The 403 for a cloaked 404, a not-found and an empty owner; the 5 s timeout (only "proposed" [H 3]; state your value in the plan); requiring the body currentOwnerId to equal the caller: plan design accepted by [A], not Kam's words.
- Q-HEIR, Q-READ, Q-STALE, Q-DISTINCT are PR 2 and PR 3: do not build them.
Write none of these as Kam's ruling in a commit or the PR body.

## THE TICKET
KS-2049, High: "the initiator names both parties in the body and nothing checks the caller is the current owner". Read it WHOLE at boot. KS-2051 is a different path: NOT in this brief.

## READ ORDER
1. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-69th/HANDOVER.md` (20921 bytes, sha256 f1b7a4d441b59a7ec3e85c166645d913a9ec8854d831e94621ae571d93cb2a49 when this brief was drafted; `shasum -a 256` it first and say in the plan mail whether it matches). Read WHOLE. Its section 3 PR 1 and section 1 are your scope and pointers; sections 3 PR 2 and PR 3 are NOT yours.
2. In that folder: `answer_plan.txt` (the answer, which wins over the plan where they differ [H 0]), `plan_mail.md`, `callsites_raw.txt`, `before_figures.txt`.
3. The call-site list before you gate the route: `callsites_raw.txt` (117 lines, 36 files) [H 2]. List every call site of `initiateTransferHandler` and of the opening routes again at YOUR pin; per caller, what it sends and whether it still succeeds. Do this BEFORE the plan mail.

## SCOPE (PR 1, from HANDOVER section 3 [H 3] and the answer [A])
1. NEW module `Blockchain/Dev/services/transfer/src/services/documentOwner.ts`: GET `{ORIGINATE_SERVICE_URL}/api/documents/{encodeURIComponent(documentId)}`, forwarding the CALLER's own Authorization header. No new service credential [A].
2. In the opening handler (`initiateTransferHandler`, index.ts, around 539 [H 1]): admit an ORDINARY type (simple, sale, corporate) only when the read answers 200 AND owner.id is non-empty AND equals the caller (sameId) AND the body's currentOwnerId equals the caller.
   - Every other refusal is 403 FORBIDDEN, the SAME BYTES on both mounts (the two mounts near 620 and 621 [H 1]), including not the owner, not found, cloaked, empty owner.
   - A failed read (network error, 5xx, timeout, unparsable body) is 503, never an allow.
   - Refusal happens BEFORE the save (around 595) and BEFORE any notice (around 598 and 600). Existing refusals (a key, validation) keep their answers.
   - Where both owner and issuer are empty, nobody may open (originate reads owner_user_id, else issuer_user_id [H 1]).
3. INHERITANCE opening is NOT changed. Its fixtures keep opening through the door. The PR body says in plain words: the inheritance attack on KS-2049 is NOT closed by PR 1.
4. No delegate arm. No edit to WHO_MAY (`transferAccess.ts` is edited by no PR [H 1]). No migration, no new table, no new column, no change to originate.
5. OpenAPI: `transfer.openapi.ts` gains the 403 and 503 on POST /api/transfers [H 3]; regenerate `docs/openapi/secuura-api.yaml`; run `npm run check:openapi` and the spec-examples check. Also the fragment pair under `Projects Documents/fragments/flow/` and `cheat/`, checked with `node scripts/docs-fragments.mjs check` (that script was NOT read by C 69th [H 6]; read it first).
6. `docker-compose.yml`: add ORIGINATE_SERVICE_URL to the transfer block (about 1361-1378 [H 1]), code default `http://originate:4000`. Name it in the PR body as a deployable config change.
7. FIXTURES, option (B) [A]: every existing EXPECTED cell and assertion stays byte for byte; only fixtures change. Show, by program over every touched existing test, that the cell count and the assertions are equal at base and head. Unit tests mock documentOwner with vi.mock (no network). Door files may seed ordinary transfers as rows already open through the exported `loadFromDb` with a mocked db. TRAP [H 3]: there is no executor_id column until PR 2, so an INHERITANCE row seeded through `loadFromDb` loses its executor and the executor-column cells would move: in PR 1 inheritance fixtures keep opening through the door. Files that test opening itself open as the owner with the owner read mocked to answer the caller. Files in [H 2]: ks2038, ks2055 x2, ks2081, ks1703, transfer.test.ts, ks591 (read it).
8. The e2e `tests/api/transfer.api.spec.ts` openers and the Python `systemTest/schemathesis/tests/test_get_by_id_object_authorization.py` fixture go red under PR 1 [H 2]: fix them INSIDE PR 1 with fixture code only (create a real document first, open as its owner). If that needs more than fixture code (a helper outside tests, a stack you cannot start), that is a QUESTION, not a decision. Check the runtime `test.skip(!transferId)` cells do not hide a red.
9. NEW test file, for example `services/transfer/src/__tests__/ks2049-ordinary-opening-owner-only.test.ts` (name it in the plan).

## TESTS AND MUTANTS [H 3]
MUST FAIL at base (refused, and each also asserts nothing saved and no notice): an ordinary type opened by a non-owner (one cell per type: simple, sale, corporate); body currentOwnerId differing from the caller; an owner read answering 404; an owner read answering an empty owner; a failed owner read (503); equal bytes on the two mounts.
MUST SUCCEED (green at base, controls): the owner opens ordinary naming themself; a key still 403 (KS-2081); an inheritance opening unchanged. Every must-fail cell has a must-succeed neighbour that differs in one thing.
MUTANTS, each turning named cells red: drop the owner check (the non-owner cells); treat a failed read as allow (the 503 cell); compare only the body field (the non-owner-with-matching-body cell); drop the body currentOwnerId check (the body-differs cell).
State the predicted red set and green set AT BASE in the plan mail, BEFORE the first run; then run, and show predicted against actual.

## STEPS
1. Boot: preflight saved; ordinal; pane model; identity (`gh api user --jq .login` prints `kksecura` under the project gh config); the four cards re-read to a file with `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>`; reading differently is a STOP and a mail; HANDOVER sha256; `git ls-remote origin refs/heads/develop` to a file; KS-2049 read whole.
2. Clone: you MAY reuse `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c69-a` on C 69th's conditions [H 0]: you are the only seat using it (list `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees` and touch no other tree); before your first write re-check 0 dirty paths and HEAD (it was the pin 4525dd2183c57d02892ce1d4d1175eee15f997c1); fetch; branch from the then-current origin develop; re-run root `npm --prefix <clone>/Blockchain/Dev ci` if package-lock.json moved, then build `packages/shared`. Or make your own full clone (recipe [H 0a]). Prove it full (`git rev-parse --is-shallow-repository` false; `git config --get remote.origin.promisor` empty). State `git branch --show-current` before the first commit. Say which you chose. C 69th's pin is old: develop may have moved; say so.
3. BEFORE figures: the whole transfer suite at base (`npm --prefix <clone>/Blockchain/Dev/services/transfer run test -- --reporter=json --outputFile=<file>`; at C 69th's pin 24 files, 639 tests, all passed, failing set empty [H 0]); re-run at YOUR pin, failing SET recorded.
4. PLAN mail (QUESTION, topic `plan confirmation`), SHORT. It only confirms: the pin; the clone choice; the file list for PR 1; the predicted red and green sets at base; the 5 s (or your) timeout value; the call sites at your pin and their fate; anything in the HANDOVER you found wrong; launcher warnings verbatim; statusline. Then WAIT for my written ANSWER (re-check the inbox about every 3 minutes).
5. Build: tests first, RED for the stated reason, then the change, then GREEN; mutants. Gates: the whole transfer suite at base and at head (counts, failing set); lint and typecheck over touched files; `npm run check:openapi`, spec-examples, `node scripts/docs-fragments.mjs check`; the by-program cell-count table for the touched existing tests. Commits `Refs KS-2049: ...`, each with `-c user.name=<..> -c user.email=<..> -c core.hooksPath=.githooks`, the author name and address read by YOU from the commits of PR 2316 on GitHub [A], and one plain sentence per rule in the message.
6. Before the first push, from `<clone>/Blockchain/Dev`: `npm --prefix services/originate run generate` (the pre-push hook fails without the Prisma client [H 0]); rc to a file.
7. Mail QUESTION `push now? (Seat C 70th)`: commits (40-hex) and branch; `git ls-remote` of develop and of the branch; whether develop moved since your pin; suite figures base and head; mutants; the cell-count table; the generate rc; statusline. WAIT for the written YES. Never start a push at 78 percent or more.
8. Push through the hook, no bypass, with `-c core.hooksPath=.githooks` and `ServerAliveInterval=30` on the ssh command (project deploy key `3_Access_Keys/github_deploy_rw`, IdentitiesOnly). The hook runs about 15 minutes. `git ls-remote origin refs/heads/develop` before the push and after the hook: moved at either read is a QUESTION, never a rebase. Quote the verdict verbatim. A refusal is mailed, never retried. `git ls-remote origin <branch>` in the same action before saying it landed.
9. ONE PR into develop, title `Refs KS-2049: ...`, NO closing keyword anywhere in title, body or commits. Body, written to a file first: Test Evidence (touched / ran / NOT run); one plain sentence per rule from HANDOVER section 5 (PR 1 lines); "the inheritance attack on KS-2049 is NOT closed by this PR"; ORIGINATE_SERVICE_URL named as a deployable config change; the e2e and Python fixtures changed and why; no delegate arm, no WHO_MAY edit, no database change; what was NOT run.
10. READY FOR GATE mail: PR number; head 40-hex read from origin in the same action; diff stat; red-proof table; mutants; suite counts base and head; every call site and its fate; the cell-count table; the hook verdict verbatim; what was NOT run. Then HANDOVER.md in your record folder (PR, head, evidence paths). WAIT; wrap on my word.

## STOP (mail a QUESTION, do not decide)
A migration, new table or column of any kind; any edit to `transferAccess.ts` or WHO_MAY; any change to originate or to who is an owner of a document; any new service credential or dependency; a direct SQL read of documents from the transfer service (ruled out [A]); a change to inheritance opening; an existing EXPECTED cell or assertion that would have to move; e2e or Python work beyond fixture code; develop moved; any card reading differently; anything you cannot establish from code; any Platform S, MCP Deployment or shell client you find outside the clone (name it, do not edit); the PR 2 and PR 3 matters. A HOLD mail from me stops you at the next step boundary.

## NOT ESTABLISHED by C 69th [H 6]: say what you did with each
Originate GET /:id answers (code only, never run); RLS on svc_transfers; ks591 openers; the body of full-certification-flow.api.spec.ts; docker-compose.local.yml at the repo root; Platform S and shell clients; scripts/docs-fragments.mjs; any box.

## ORDER
Boot; pin; clone; call sites; BEFORE; plan QUESTION; WAIT; red; green; mutants; gates; generate; push now?; WAIT for YES; push; PR; READY FOR GATE; HANDOVER; WAIT; wrap.

PROVENANCE:
- Scope, pointers, predicted sets, mutants, plain sentences, Kam's rulings | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-69th/HANDOVER.md | read 2026-12-08
- Answer to the plan, MY READING items | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC69_ANSWER_plan_confirmation.md | read 2026-12-08
- Plan, rule text, call sites, Q list | /private/tmp/wed_newmail/batch_20261207T233707Z.txt | read 2026-12-08
- Form, ruled section, authority, STOP | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC69_ks2049_inheritance_owner_ahead_of_time.md | read 2026-12-08
- Push, PR and READY steps | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC68_ks1831_pr1_table_probe_push_and_raise.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 10:51
