# BRIEF: Seat C 67th, Secuura/Blockchain-C. BUILD seat. KS-1831 PR 1, THE SERVER SIGNATURE CHECK, BUILT FROM A HANDOVER.

CONTEXT: KS-1831 PR 1 makes originate `POST /api/documents/:id/sign` count a signature only if it is genuine, over the message the server issued, and made by the wallet registered on the signing user's own account; the screen, api.ts and the e2e flow are a later PR 2. Seat C 66th planned it, got it licensed, wrote the tests first and wrapped with NO commit, so YOU BUILD PR 1 from its HANDOVER: the earlier split (66th commits, next seat raises) is changed. No merge, no deploy, nothing posted on Linear.

Marks: [R] the drafter's read at 2345bb97 in the 66th's clone (lines are pointers: re-read at your pin). [H] by the C 66th's HANDOVER, unverified. [C] the coordinator's decision.

## CONTEXT RULES
- Read your statusline at boot, at the commit and after each gate run. HANDOVER.md written and current by 70 percent. Never work past 85 percent.
- No memory note. Long outputs to files; read back counts and rc. Scratch stays in your record folder.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); never `--no-verify`, no force push, no `--admin`; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control; never pass a count through `head` or `cut`.
- Machine load: read `uptime` before every heavy run (npm ci, a suite, the gates, the push); while load1 is 24 or more, wait.

## model: claude-opus-5-5
If your pane differs, say so first.

## IDENTITY
Seat C 67th (lane C, pane `Secuura/Blockchain-C`). Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatC-67th/`. Ordinal: in `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md` the drafter counts 'seat c 67th' 0, 'seat c 66th' 1 (a forward mention, not an entry); count and read each hit; if a 67th ENTRY exists, take the next free ordinal and say so. Mail to Wednesday only: `[Secuura/Blockchain-C -> Wednesday] <KIND> ... (Seat C 67th)`, body line 1 `Seat C 67th`, no at-sign. Save the boot preflight; every warning goes verbatim into the plan mail.

## AUTHORITY
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 11 (card `secuura-grants-reask-after-stop-1206`). EXPIRES words: "END OF SUNDAY 2026-12-13". Build-lane words: "build lanes on tickets with real work left, each behind its QA gate". The same row: "NOT RENEWED: the DEPLOY grant (given 2026-11-23) stays DEAD." NOT covered: any deploy; any message to a person; merge; any Linear state change or posted comment.

RULED BY KAM, NOT YET IN AN ARTEFACT
- Card `secuura-ks1831-signature-check-what-counts-1208` = a, 'The signer's registered wallet'. Option a's detail, verbatim as the C 66th's HANDOVER quotes it (relayed, not your source): "A signature counts only if it is genuine, over the message the server issued, and made by the wallet registered on the signer's own account. Someone with no registered wallet cannot sign until they register one. Made-up test signatures are refused outside test systems." BLUF sentence as the HANDOVER quotes it: "Whichever option you pick, the build also makes every path sign the one message the server issues and repairs the Sign button." Artefacts: this brief; your PR body (verbatim); the KS-1831 comment draft (unposted).
- Re-read it yourself at boot, to a file: `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-ks1831-signature-check-what-counts-1208`; also `show` the registration card (expected open) and the who-may card (expected ruled c), ids under STOP. Any card reading differently: STOP and mail.

## READ ORDER
1. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/HANDOVER.md`. FIRST `shasum -a 256` it: expected `08430c63f577a0a4a40089af162f75073c6454be835a96d9c56263c345154bbc`, 9361 bytes. A mismatch is a STOP and a QUESTION. Then read it WHOLE: it carries the design (DESIGN AS LICENSED), the five hash conditions (THE HASH RULING), the state and every log name. Where brief and HANDOVER differ, mail.
2. The two ANSWER texts the HANDOVER names: `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/ANSWER_plan.txt` (Q1 to Q8) and `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/ANSWER_blake2b.txt` (the five conditions). Then the 66th's brief `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/evidence/brief_c66.txt` (its BEFORE-AND-AFTER TABLE, STOP list and push steps are yours, with your ordinal).
3. The two untracked files, read-only: `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c66-a/Blockchain/Dev/services/originate/src/__tests__/ks1831-sign-counts-only-the-registered-wallet.test.ts` (drafter's sha256 `2b1a9fa4822b2574ae6ed5b58e1024b54cab97bbca18d2b5ae58fdc4814cc838`, 8519 bytes) and `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c66-a/Blockchain/Dev/services/originate/src/__tests__/helpers/cip30TestSignature.ts` (`1cdb011c2ca123e096c7d643fef856ce959fc5ee213a6f306daa4beb5fa85c1c`, 4300 bytes). Cells: [H] says 16; the drafter counts 14 (6 `it`, 8 `it.each` rows) [R]; count yourself. NO known-answer cell and NO library-load cell yet [R]. The 66th's PREDICTIONS are stale by its word: re-predict.

## WHERE YOU WORK
- [C] A FRESH full clone `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c67-a` from ORIGIN's develop at its tip as YOU read it (`git ls-remote origin refs/heads/develop`; the coordinator's GitHub read gave `45e0ad4bbd5d92b739b74ff514c898815a56052b`, PR 2312, KS-1890; say yours). The 66th brief's clone rules apply (CONTEXT RULES, its last bullet): never the shared checkout; prove it full; list the worktrees at boot; `git branch --show-current` before the commit. One config write at clone (core.sshCommand, as [H]).
- COPY the two untracked files into the same paths under `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c67-a/Blockchain/Dev`: sha256 of each source before and of each copy after, all four saved; unequal is a STOP. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c66-a` and the 66th's record folder are NOT yours: read and copy only, no write, no git or npm there.
- KIT: copy what fits from `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/tools/` into YOUR folder; edit only your copies. `gates.py` line 9 and `one.py` line 4 hard-code s-c66-a [R]: repoint your copies at s-c67-a before any run.
- In your clone: npm ci, then `npm --prefix services/originate run generate` run from `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c67-a/Blockchain/Dev` before the first push (a fresh clone lacks the Prisma client; the push hook fails without it); build the shared package before the first test. Nothing installed on the machine.
- NODE 24 for everything. The 66th's node 24.23.0 is at `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/node24/x/node-v24.23.0-darwin-arm64/bin` [R: present]. Check it still exists and `node --version` from it prints v24.23.0, then use it READ-ONLY by path (GATES_NODE_BIN as [H]). If gone or different, fetch your own into YOUR folder by ANSWER_plan Q1's method (official nodejs.org tarball, sha256 checked against the published SHASUMS256). Name the node in every count.

## THE PLAN MAIL (the plan is licensed already)
ONE QUESTION, topic `plan confirmation`, ONLY: (1) the HANDOVER's sha256 as you computed it, match or not; (2) the develop tip you cloned; (3) whether PR 2312's changes touch any file this lane edits, by your own `git diff --name-only 2345bb97c72f4a10594021034e4cb33ca23a7972 <tip>` (the drafter's read: 12 files, all tenant-provisioning or KS-1890 fragments); (4) any point where the HANDOVER and the code at your pin disagree (file, line, both texts). Add only launcher warnings verbatim, the four copy hashes, your statusline. Then WAIT for the ANSWER; re-check about every 3 minutes.

## ORDER OF WORK (after the ANSWER)
1. DEPENDENCY FIRST: noble/hashes with the npm scope sign into originate's package.json (`/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c67-a/Blockchain/Dev/services/originate/package.json`) at EXACT 1.8.0, no caret. Show the originate lock diff's package list: that one package only. A refused install (registry, engine-strict, audit gate) or anything else in the lock diff: STOP and QUESTION. Options (a) and (b) of the HANDOVER's BLOCKER are NOT fallbacks.
2. The helper's `keyHash` moves from native blake2 (helper lines 9 and 31-33 [R]) to that package's blake2b, 28-byte output, unkeyed. Add the known-answer cells (at least one REAL Cardano public key with its address key hash from a source NAMED in the test) and a cell that FAILS, not skips, if the library cannot be loaded. PREDICTIONS to your folder.
3. RED AT BASE on node 24: the suite LOADS and the new cells fail on the missing rule, not on a missing module. Save the run.
4. The edits exactly as DESIGN AS LICENSED names them [H] (its files, its refusal order, the new walletKeyBinding file, the ONE export word in the shared wallet file, the revoked test). The short-signature refusal stays at its ORIGINAL place.
5. GREEN on node 24; originate, shared and issuer suites before and after (counts, failing set); lint and typecheck over touched files; the shared diff shown to be one line.
6. The five MUTANTS [H], each turning a named cell red. NO assertion weakened, by program (cell names and assertion lines of every touched existing test, base vs head). The CSL oracle probe, probe only.
7. ONE commit on `fix/originate-sign-counts-only-the-registered-wallet`, message `Refs KS-1831: ...`, author and `core.hooksPath=.githooks` per command as [H] and ANSWER_plan Q7. Record its 40-hex.

## THE SPLIT [C]
Statusline read AT the commit.
- UNDER 55 percent: go on: THE BEFORE-AND-AFTER TABLE as the 66th's brief sets it (its control included), the gates, `push now? (Seat C 67th)` and WAIT, push, ONE PR into develop, READY FOR GATE in the 66th brief's step 7 form with your ordinal.
- 55 percent OR OVER: STOP with the commit UNPUSHED; write HANDOVER.md (the 40-hex, the branch, the node, every log name, what the next seat runs); mail ONCE; the next C seat raises.
- In every case HANDOVER.md by 70; never past 85.
PUSH: `git ls-remote origin refs/heads/develop` before the push AND again AFTER the hook (it runs about 16 minutes): develop moved at either read is a QUESTION, not a rebase. `ServerAliveInterval=30` on the ssh command of every push. Quote the hook verdict verbatim. A refusal is mailed, never retried; a second push uses the same commit. `git ls-remote origin <branch>` in the same action before saying it landed.

## PR BODY LINES OWED
Title `Refs KS-1831: ...`; NO closing keyword in title or body (PR 1 does not finish the ticket). Test Evidence block (touched / ran / NOT run). The HANDOVER's list: Kam's ruling verbatim; the `/sign/request` answer change in its own line; sign-wallet named as a signing path NOT brought under the rule; made-up values refused on every system; script and Byron registered wallets cannot sign (a limit); "who may sign is unchanged; card secuura-ks1831-who-may-sign-a-document-1207 is ruled (c) and is the next lane". Plus: noble/hashes (npm scope sign) is a NEW DIRECT DEPENDENCY of originate at exact 1.8.0 (already in the root lock at that version); the short-signature refusal kept at its original place, named as a deviation from the plan text. The READY states as NOT established: whether any demo or box flow sends the mock prefix to this route.

## STOP (mail a QUESTION, do not decide)
Everything on the 66th brief's STOP list, plus: `/:id/sign-wallet` and `/:id/sign-cert` untouched; the shared package gets ONLY the one export word; wallet registration untouched (auth `/link`, `/challenge`, `/verify`, cip8.ts, users.wallet_address writers). Card `secuura-ks1831-wallet-registration-not-proven-1208` is OPEN with Kam; its default lets this build go on; a HOLD mail from the coordinator stops you at the next step boundary. The native blake2 package is not used on this path. Who may sign (card `secuura-ks1831-who-may-sign-a-document-1207`, ruled c) is the NEXT lane: nothing of it is built here. No deploy; no ticket state change; no ticket comment posted (ONE draft in your record folder, its path, bytes and sha256 mailed).

## NOT YOURS (the coordinator routes them)
The ks860 red in the shared suite; whether originate's native blake2 import works in the image; cbor on Node 26. Name each in HANDOVER and READY only. Also out: PR 2, the gate 444 notes, migrations, any box.

## ORDER
Boot; cards; hash; pin; clone; copy; plan QUESTION; WAIT; ORDER OF WORK 1-7; SPLIT; comment draft; WAIT; wrap on Wednesday's word.

NOT read by the drafter: KS-1831; develop's tip tree (only PR 2312's file list); the 66th's logs. Nothing run.

PROVENANCE:
- HANDOVER sha256 08430c63f577a0a4a40089af162f75073c6454be835a96d9c56263c345154bbc, 9361 bytes | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/HANDOVER.md | read 2026-12-08
- 66th wrap: no commit | /private/tmp/wed_newmail/batch_20261207T203437Z.txt | read 2026-12-08
- Clone rules, STOP, table, push, form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC66_ks1831_signature_check.md | read 2026-12-08
- Q1 node 24 method, Q7 config, Q8 split | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC66_ANSWER_plan.md | read 2026-12-08
- Five hash conditions | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC66_ANSWER_blake2b_and_wrap.md | read 2026-12-08
- Develop tip 45e0ad4b, PR 2312 merged, line 104 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/daily/2026-12-08.md | read 2026-12-08
- PR 2312 diff: 12 files, tenant-provisioning and KS-1890 fragments | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-k108-base | read 2026-12-08
- s-c66-a: HEAD 2345bb97, not shallow, no promisor, 2 untracked paths | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c66-a | read 2026-12-08
- Test file sha256, 6 it, 2 it.each, 8 rows, no known-answer cell | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c66-a/Blockchain/Dev/services/originate/src/__tests__/ks1831-sign-counts-only-the-registered-wallet.test.ts | read 2026-12-08
- Helper sha256, blake2 import line 9, keyHash 31-33 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c66-a/Blockchain/Dev/services/originate/src/__tests__/helpers/cip30TestSignature.ts | read 2026-12-08
- Root lock noble/hashes 1.8.0, lines 7595-7596 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c66-a/Blockchain/Dev/package-lock.json | read 2026-12-08
- gates.py line 9 hard-codes s-c66-a | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/tools/gates.py | read 2026-12-08
- one.py line 4 hard-codes s-c66-a | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/tools/one.py | read 2026-12-08
- Node 24.23.0 bin folder present | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/node24/x/node-v24.23.0-darwin-arm64/bin | read 2026-12-08
- Signature card ruled a, detail equal to the HANDOVER's quotation; registration card open | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh | read 2026-12-08
- Grant row line 11, expiry, build-lane and deploy words | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-08
- history.md counts: seat c 67th 0, seat c 66th 1 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08

COORDINATOR'S STAMP: brief read WHOLE by the coordinator, with the drafter's report whole; nothing reworded. Her own reads behind it: the C 66th's HANDOVER.md whole and its sha256 by her own shasum (the value above); its QUESTION of 20:31Z and its wrap of 20:34Z, each whole; the root lock's noble/hashes entry at 1.8.0, the originate lock's count of 0 for it, and the originate Dockerfile's npm ci lines; Kam's board lines of 8 Dec by kam_rulings_today.sh. NOT read by the coordinator: the two untracked test files, the 66th's tools, any line of documents.ts or documentRepo.ts, PR 2312's file list (the drafter's read), the cards' show output in this seat. The hash choice, the fresh clone, the 55 percent split and the 70 and 85 lines are the coordinator's decisions, not Kam's. The drafter's count of 14 test cases against the HANDOVER's 16 is unresolved: yours to count and say in the plan mail. The store already names the C 66th brief as the artefact for the signature card; the heading above stands because your PR body is the artefact that matters next. The coordinator's seat may change hands while you wait and the next one answers.

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 07:43
