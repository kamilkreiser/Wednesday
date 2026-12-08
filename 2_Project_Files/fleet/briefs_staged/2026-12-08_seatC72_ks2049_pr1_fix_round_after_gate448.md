# BRIEF: Seat C 72nd, Secuura/Blockchain-C. FIX ROUND on PR 2318 (KS-2049 PR 1, only the owner on record may open an ordinary transfer) after QA gate 448. SEVEN FINDINGS, SAME BRANCH. PLAN FIRST, THEN READY FOR GATE.

CONTEXT: Seats C 70th and C 71st built PR 2318 (Secuura/Distributed_Secuura, base develop). Tier 1 gate 448 judged it at head a8fe467136192e14c335977e946b4d4b90ac1e07: NOT a pass (three Majors, three Mediums, one Low). YOU fix G448-2318-1 to 7 and nothing else, on the SAME branch, in ONE PR. First act after reading: a PLAN as a QUESTION mail; no code change, push or PATCH before the coordinator's written answer. You do not merge, deploy, or post on Linear.

Marks: [R] read by the drafter in the file named (code in the clone below, at a8fe4671; paths under its `Blockchain/Dev/`). [V] the gate's verdict says so, not re-run by the drafter. [H] inferred, NOT read or run.

## CONTEXT RULES
- Read your pane statusline at boot, after the plan, after each suite run, before the push. At 78 percent: stop at a step boundary, write your STATE (HANDOVER.md in your record folder), send ONE CHECKPOINT mail saying exactly how far you got, and WAIT. 85 percent: STOP, mail, WAIT.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign; quote every glob); never `rm` (`mv -n`); never `--no-verify`, no force push, no `--admin`, never `git commit --amend`, no rebase; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control; never pass a count through `head` or `cut`.
- `uptime` before every heavy run; wait while load1 is 24 or more. Long outputs to files.

## model: claude-opus-5-5
Lane C, routing row C3, Opus. If your pane's model differs, say so first.

## IDENTITY
Seat C 72nd (lane C, pane `Secuura/Blockchain-C`). Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatC-72nd/`. Ordinal: list that parent for `seatC-7` names (C 71st last at the drafter's read [R]); if a 72nd exists, take the next free one and say so. Mail to Wednesday only: `[Secuura/Blockchain-C -> Wednesday] <KIND> ... (Seat C 72nd)`, body line 1 exactly `Seat C 72nd`, no at-sign. Every launcher warning goes VERBATIM into your first mail.

## AUTHORITY
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 12 at the drafter's read (found by its card id): build lanes on tickets with real work left, each behind its QA gate; ends END OF SUNDAY 2026-12-13; the DEPLOY grant stays DEAD. Re-read it at boot. NOT covered: deploy; any person; merge; Linear; any GitHub comment (the body PATCH is the one GitHub write besides the push); any box or database.

## RULED BY KAM, NOT YET IN AN ARTEFACT
Kam, live board 2026-12-08, verbatim, with the card ids (copied from the C 70th and C 71st briefs, identical there; clock prefixes left out):
- "Decision secuura-ks2049-who-may-open-inheritance-handover-1207: c — Only the owner, ahead of time | note: build it now". Option c detail: "The owner names executor and heir while alive. More building: the executor is not stored today."
- "Decision secuura-ks2049-what-current-owner-means-1208: a — The owner on the document's record". Detail: "The transfer service asks the document service who owns the document and admits only that person. Where no owner is recorded, the issuer counts as the owner, as the document service already treats it."
- "Decision secuura-ks2049-who-opens-inheritance-after-naming-1208: b — The named executor or the named heir". Detail: "Either may start it; the other still has to approve."
- "Decision secuura-ks2049-protection-while-owner-alive-1208: a — A waiting period the owner can stop". Detail: "After the executor starts it, nothing counts for a set number of days (I suggest 14). The owner is notified and can reject at any point in that time."
NOT chosen: card 1 a "Nobody, until there is a proper process" and b "Only a Secuura platform administrator"; card 2 b and c; card 3 a "Only the named executor"; card 4 b "A platform administrator confirms first" and c "Nothing more".
The 14 days is the COORDINATOR'S SUGGESTION on card 4, NOT a number Kam chose separately. It is PR 3's matter; PR 1 builds no waiting period.
This round adds no ruling. G448-2318-2 serves `secuura-ks2049-what-current-owner-means-1208` = a: an owner on the record in ANY tenant must be admitted. The gate's alternative, "only the default tenant opens", would need a NEW ruling by Kam; you never choose it.
Grant card: `secuura-grants-reask-after-stop-1206`, choice b ("Renew close and board-clear only; card each deploy").
Re-read all five at boot, output to a file: `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <card id>`. At the drafter's read all five were ruled as above [R]. Any other reading is a STOP and a mail. No card id ever goes into a commit message or the PR body.

## WHERE YOU WORK
- PR 2318 per the gate [V]: open, head a8fe4671, base 4525dd2183c57d02892ce1d4d1175eee15f997c1, branch `kamilkreiser/ks-2049-pr1-ordinary-opening-owner-only`, 8 commits, 16 files, body 7204 bytes. Read it yourself (GET only).
- DEVELOP HAS MOVED past the base [V]: tip 2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3 (PR 2316, CI files only); the PR merges onto it cleanly. You do NOT rebase or merge develop in; your commits go on top of a8fe4671. Name the tip you read in the plan; a tip other than 2ce4a5aa, or a move between plan and push, is a QUESTION.
- Clone: you MAY reuse `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c69-a` (on the branch, HEAD a8fe4671, 0 dirty at the drafter's read [R]) if no other seat uses it; re-check before your first write. Or your own full clone. Say which.
- Deploy key per command: C 71st's `scratch/g.sh` (ServerAliveInterval=30 [R]). Author and hooks path per command as C 71st's HANDOVER section 0 gives them; NO git config.
- Read WHOLE first: the verdict; C 71st's HANDOVER.md; the C 70th brief (it governs scope and STOP; read C 72nd for C 70th); the answers to C 70th's plan and C 71st's push-now (Q1 a, Q2 a, the no-user-id 403, Q-FIXTURE (B)).

## THE FIX, AS THE GATE NAMES IT (verdict.md is your source; this list points)
A. G448-2318-1 (Major, tests only). `services/transfer/src/__tests__/transfer.test.ts` 1188, the history cell, opens by `seedOpenedByCaller` [R]. (1) Open it with `openAsOwner` (739) and read the history AS THE OWNER (`asCaller` [R]); assertions byte for byte. (2) ONE new door cell in the ks2049 file: the owner opens; stored `initiatedBy` and `history[0]` read back as the owner. PROOF: the gate's two door mutants (`toStatus`, `initiatedBy`) turn your cells red; restored by sha256.
B. G448-2318-2 (Major). `services/transfer/src/services/documentOwner.ts` 26 to 35 calls originate unvouched; originate's `utils/requestTenant.ts` reads `x-tenant-id` only when vouched, else the default tenant [R]. Preferred fix (the gate's first): the owner read goes THROUGH THE API-GATEWAY (it verifies the Bearer token, sets `x-tenant-id` from it, vouches to originate); a cell whose owner's token names a NON-DEFAULT tenant; the false comment (4 to 7) corrected. READ THE CODE FIRST. The drafter's reads, to confirm or correct:
  - `services/api-gateway/src/routes/proxy.ts` 657 to 662: `/api/documents` = `authenticateToken(true)`, `attachScopes`, `requireScope('documents:read', 'documents:write')`, `proxy('originate')`; vouch to originate only (266 to 294). `middleware/auth.ts` 763 to 776 sets `x-tenant-id` from the token [R].
  - `middleware/scopes.ts` 23 to 64: `jwt`/`email` pass; OAuth and API-key principals need a documents scope, else 403 [R]. Name whom that newly refuses.
  - The gateway rate limiter runs (auth.ts 776 [R]): the read counts against the caller; 429 is a failed read (D).
  - Loop: the gateway proxies `/api/transfers` to transfer (1204 to 1207 [R]); the read hits `/api/documents` only, so no loop [H]; show it.
  - Precedent: mcp-server's `SECUURA_API_URL` (`services/mcp-server/src/api-client.ts` 1; compose 2155, `http://api-gateway:8080`) [R]. Compose's api-gateway depends on pgbouncer, redis, migrations only (540 to 546 [R]).
  - Azure: the gateway app has EXTERNAL ingress (services.bicep 596 to 605 [R]); transfer's address for it is NOT established [H]: establish it, or say you could not.
  - Transfer must NOT hold or send the vouch, nor forward `x-tenant-*` itself (proxy.ts 275 to 283 [R]).
  The PLAN states: the route; the variable, its compose default and bicep value; loop, scope and rate-limit analysis; the gateway middleware ahead of the router (its index.ts); what the tenant cell proves and cannot without a live stack. Route unsound: STOP with a QUESTION; never "default tenant only", never a third route.
C. G448-2318-3 and 7 (body only). Line 4 (C 71st's `pr_body_readback.md` [R]): the gate's replacement verbatim, elisions filled from line 4. Line 5: "The pre-merge acknowledgement boxes are left unticked." is false [V]; NOT RUN gains "any gateway path" and "pre-push hook legs 3, 4 and 8". Lines this round makes false change in the SAME diff, each named: at least 25, 28, 47, 48, 50 [R]. DRY-RUN DIFF in the plan; applied after the answer.
D. G448-2318-4 (Medium). `documentOwner.ts` line 40 makes every 4xx `refused` [R]. `refused` for 403 and 404 ONLY; every other non-200 `failed` (503). Cells: at least 400, 401, 408, 429 each 503, nothing saved, no notice; 403 and 404 still 403. Fix the type comment (lines 21 to 23) to match.
E. G448-2318-5 (Medium). M10 (`redirect: 'follow'`) survives a stubbed fetch. ONE cell, a REAL local server answering 302 to a second that would answer 200 with the caller as owner: 503, nothing saved, the second got no request. PROOF: M10 turns it red; restored by sha256.
F. G448-2318-6 (config only, NO deploy). The transfer app in `deployment/azure/services.bicep` (1914, env 1950 to 1954 [R]) lacks ORIGINATE_SERVICE_URL (the gateway has it, 663). Add it and B's variable there and in compose's transfer block (1377 [R]). `env.dev.json`/`env.demo.json` have no transfer entry [R]: say whether you add one, and why. If under your route transfer no longer reads ORIGINATE_SERVICE_URL, say so in the plan and ask whether to add it at all; do not add a variable nothing reads without the answer.

## STANDING LINES OF THIS LANE
- BEFORE the plan mail, list EVERY call site of `readDocumentOwner` and `admitOrdinaryOpening` and every caller that opens a transfer at your pin (base: the verdict's CENSUS and WHAT THE CHANGE NEWLY REFUSES), each with its fate under your route.
- Assertions in files that existed before PR 2318 stay byte for byte (Q-FIXTURE (B)); an assertion in the PR's own new file that moves is named in the plan with its reason.

## PLAN: send it as a QUESTION mail before ANY code change (topic `plan confirmation`)
Subject `[Secuura/Blockchain-C -> Wednesday] QUESTION: plan confirmation (Seat C 72nd)`. Body: Context / Question / Meanwhile / Needed-by. It must carry:
1. Head and develop tip, your own reads with `date -u`; the five cards as read.
2. Per finding A to F: files, cell names, predicted counts before and after, mutant proofs.
3. For B, everything B asks.
4. The body edits as a DRY-RUN DIFF (`diff` of current against proposed), the proposed body's byte length and sha256; the closing-word and card-id scans over it, each with a positive control.
5. The commit order and the push tool change as a diff of your copy.
6. The call sites and fates; node version; statusline; launcher warnings verbatim.
LAST LINE, the one question: "Confirm the plan, the route for the owner read and the body edits as diffed?"
Meanwhile: read code, run the base suite. Inbox every 3 minutes.

## THE PUSH TOOL
Copy `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-71st/push.sh` into your record folder's `tools/`; diff in the plan: lines 3 to 5 your paths; line 7 the develop tip you read; line 8 your new head; ADD a check that origin's branch equals a8fe4671 (full id) before the push (today it never reads the branch [R]). No force flag (line 19 [R]).

## BUILD (only after the plan ANSWER)
1. Commit order that leaves a pushable state at 78; each a local commit with the suite green, message starting `Refs KS-2049:` (no closing keyword, no card id): A; then D and E; then B; then F. The body PATCH is not a commit; it follows the push.
2. Gates at your head: the transfer suite at base and head (gate: 639 in 24, 660 in 25 [V]); tsc --noEmit; eslint on touched files (no --config); the gateway suite if touched. Mutants: the door pair, M10, the gate's M1, M3, M4b, M5; each landed, restored by sha256.
3. Before the first push, from `Blockchain/Dev`: `npm --prefix services/originate run generate`, rc to a file.
4. Push with your tool through the pre-push hook (about 15 minutes), in the background, output to a file, last lines only. A refusal is mailed, never retried or bypassed. Confirm origin's branch at your new head in the same action.
5. Body PATCH as answered (`gh api -X PATCH repos/Secuura/Distributed_Secuura/pulls/2318`, your launcher's `GH_CONFIG_DIR`); read back; bytes and sha256 as predicted, else a QUESTION.
6. READY FOR GATE. Then HANDOVER.md and WAIT.

## READY FOR GATE
`[Secuura/Blockchain-C -> Wednesday] READY FOR GATE: PR 2318 fix round, KS-2049 PR 1 owner read and body (Seat C 72nd)`, body line 1 `Seat C 72nd`. First lines: NOT run (platform suites; the Python fixture; originate and the gateway live; a non-default tenant live; hook legs skipped, by number). Then: the new 40-hex head as GitHub reports it, same action; develop's tip; commit count; each finding 1 to 7 with the commit (12-hex) or body edit answering it; suite counts before and after, with node; mutant proofs; config files and lines changed; call sites; the hook's verdict line VERBATIM with its leg count (any skip: PREFLIGHT INCOMPLETE, never "pass"); body bytes and sha256 before and after, with the scans; the check rows; C 71st's Q2 line (the squash message must not carry "not closed here (KS-2049 PR 2)").

## STOP (mail a QUESTION, do not decide)
- The route unsound; the vouch in transfer, a new credential, a direct SQL read of documents; "default tenant only".
- Any change to originate, `transferAccess.ts` or WHO_MAY, inheritance opening, or who is an owner; a migration; a new dependency; anything under `.github/`; a gateway change the answered plan does not name.
- A pre-existing assertion that would move; the suite red at the unmutated head; a mutant your cell does NOT turn red.
- develop moved from the tip you named; origin's branch not at a8fe4671 at the push; a hook refusal.
- A card reading differently; a HOLD mail stops you at the next step boundary.

## NOT YOURS (name only, do not drift)
The verdict's INHERITANCE AT HEAD and THE FORMER OWNER (PR 2 and later); originate's `transfer-custody`; the gate's Notes; the held e2e patch; the silent test.skip cells; Node 24 runs; the pre-existing red check rows; KS-2051; merge; deploy; Linear; rebasing.

## ORDER
Read; cards; clone; develop and head reads; call sites; base suite; plan QUESTION; ANSWER; A; D and E; B; F; gates and mutants; generate; push; body PATCH and read-back; READY FOR GATE; HANDOVER.md; WAIT. Wrap on Wednesday's word.

## NOT READ BY THE DRAFTER
The gateway's index.ts; transfer's Azure address for the gateway; whether an OAuth or API-key principal opens transfers today; the new test file beyond its fetch stub; the gate's `_work/`; the hook. Nothing run; GitHub not read.

## READ BY THE COORDINATOR
The gate 448 verdict whole; this brief whole. GitHub API as kksecura at 2026-12-08T01:54:46Z by date -u: PR 2318 open, not merged, not a draft, mergeable true, 8 commits, 16 files, head a8fe467136192e14c335977e946b4d4b90ac1e07 on the branch named above, base 4525dd2183c57d02892ce1d4d1175eee15f997c1; develop tip 2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3. The grant row at line 12 and the model id in the models file. NOT read by me: the code, the clone, C 71st's folder, the five cards' option details (Kam's four KS-2049 answers are in his rulings of today as quoted). Every [R] is the drafter's read.

PROVENANCE:
- Findings 1 to 7, smallest changes, census, newly refused, NOT RUN, PR and develop figures | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate448-ks2049-pr1-ordinary-opening-owner-only/verdict.md | read 2026-12-08
- Clone, commits, author form, hook verdict, Q1, Q2 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-71st/HANDOVER.md | read 2026-12-08
- Body lines 4, 5, 25, 28, 47, 48, 50 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-71st/pr_body_readback.md | read 2026-12-08
- Push tool lines 3 to 8, 19 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-71st/push.sh | read 2026-12-08
- Owner read, lines 1 to 53 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c69-a/Blockchain/Dev/services/transfer/src/services/documentOwner.ts | read 2026-12-08
- History cell 1188, helpers 739, 748 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c69-a/Blockchain/Dev/services/transfer/src/__tests__/transfer.test.ts | read 2026-12-08
- Gateway mounts and vouch | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c69-a/Blockchain/Dev/services/api-gateway/src/routes/proxy.ts | read 2026-12-08
- Vouched-only tenant | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c69-a/Blockchain/Dev/services/originate/src/utils/requestTenant.ts | read 2026-12-08
- Gateway ingress, transfer app | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c69-a/Blockchain/Dev/deployment/azure/services.bicep | read 2026-12-08
- Transfer block, depends_on, SECUURA_API_URL | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c69-a/Blockchain/Dev/docker-compose.yml | read 2026-12-08
- Rulings block, lane rules | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC70_ks2049_pr1_ordinary_opening_owner_only.md | read 2026-12-08
- Grant row, line 12 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-08
- Five cards ruled | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh | read 2026-12-08


SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 12:54
