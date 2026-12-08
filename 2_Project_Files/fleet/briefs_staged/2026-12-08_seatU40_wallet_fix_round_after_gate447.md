# BRIEF: Seat U 40th, Secuura/Blockchain-U. FIX ROUND on PR 2317 (KS-1831, wallet key belongs to address) after QA gate 447. ONE TEST CELL, TWO BODY SENTENCES, SAME BRANCH. PLAN FIRST, THEN READY FOR GATE.

CONTEXT: Seat U 39th built PR 2317 (Secuura/Distributed_Secuura, base develop): a wallet's key must belong to the claimed address at registration (/link) and sign-in (/verify, /authenticate). Tier 1 gate 447 judged it at head 2430a17fb8ef9aa5cac66dc58bb284d7f8bc7cfc and returned a verdict that is NOT a pass: the CODE is right; one Major is a TEST GAP (two mutants of the central comparison survive all 84 new cells), and two Mediums are PR-body sentences. The gate says that after these three the PR stands at GO WITH NOTES, and a re-gate needs only the new test cells and the body re-read. YOU do exactly those three things and nothing else: one near-miss test cell, proven by the two surviving mutants; two counted body edits; one push to the SAME branch. Your first act after reading is a PLAN as a QUESTION mail; no push and no PATCH before the coordinator's written answer. You do not merge, deploy, or post on Linear.

Marks: [R] read by the drafter (GitHub GET at Tue 8 Dec 2026 01:19:38 UTC, or the file named). [H] inferred, NOT read or run.

## CONTEXT RULES
- Read your pane statusline at boot, after the plan, after each test run, before the push. At 78 percent: write your STATE (HANDOVER.md in your record folder), send ONE CHECKPOINT mail saying exactly how far you got, and WAIT. 85 percent: STOP, mail, WAIT.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); never `--no-verify`, no force push, no `--admin`, never `git commit --amend`, no rebase; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control; never pass a count through `head` or `cut`.
- Read `uptime` before every heavy run; wait while load1 is 24 or more.

## model: claude-opus-5-5
Lane U, model Opus. If your pane's model differs, say so first.

## IDENTITY
Seat U 40th (lane U, pane `Secuura/Blockchain-U`). Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatU-40th/`. Ordinal: list that parent folder for `seatU-4` names; at the drafter's read seatU-39th was last and no seatU-40th existed [R]. If a 40th exists take the next free one and say so. Mail to Wednesday only: `[Secuura/Blockchain-U -> Wednesday] <KIND> ... (Seat U 40th)`, body line 1 exactly `Seat U 40th`, no at-sign. Every launcher warning goes VERBATIM into your first mail.

## AUTHORITY
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 12 at the drafter's read (it was line 11 in the U 39th brief; find it by its card id, below): close, merge and archive and clear the Secuura board, renewed; build lanes on tickets with real work left, each behind its QA gate; ends END OF SUNDAY 2026-12-13; the DEPLOY grant stays DEAD. Re-read it at boot. NOT covered: any deploy; any message to a person; merge; any Linear state change or comment; any query against a box or a database.

## RULED BY KAM
RULED BY KAM, NOT YET IN AN ARTEFACT: none new for this round. The cards that bind it, each already landed:
1. `secuura-ks1831-wallet-registration-not-proven-1208`, status ruled, choice a ("Fix registration as its own lane now"); lands in: the U 39th brief (the card's delivered artefact) and PR 2317's body, in his words. This round does not touch those lines.
2. `secuura-wallet-signin-key-not-tied-to-address-1208`, status ruled, choice c ("Close all three, and measure both boxes"); lands in: the U 39th brief (delivered artefact) and PR 2317's body, in his words. Untouched by this round.
3. `secuura-grants-reask-after-stop-1206`, status ruled, choice b ("Renew close and board-clear only; card each deploy"); lands in: `0_Brain/tasks/EXPIRING-GRANTS.md`, the row named under AUTHORITY.
OPEN, NOT RULED: `secuura-wallet-fix-what-it-newly-refuses-1208` (what the fix newly refuses). Unanswered; its default is a, "build as planned". Nothing in this round waits on it, and nothing in this round answers it.
Re-read each at boot, output to a file: `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <card id>`. Cards 1 to 3 must read ruled with the choices above; card 4 open or ruled a. Any other reading is a STOP and a mail.

## WHERE YOU WORK
- PR 2317 at the drafter's read [R]: open, not a draft, not merged, mergeable true, state unstable; head 2430a17fb8ef9aa5cac66dc58bb284d7f8bc7cfc; branch `kamilkreiser/ks-1831-wallet-key-belongs-to-address`; base sha 4525dd2183c57d02892ce1d4d1175eee15f997c1; 2 commits, 4 files; body 7498 bytes raw, sha256 of the `--jq .body` copy (7499 bytes, trailing newline) ef021545706e417f11344985823b20b82131ab5ea2ecbf582362448e0a4005f2, the same value the gate recorded.
- DEVELOP HAS MOVED since the gate [R]: tip 2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3, one commit ahead of the base: PR 2316's merge (01:17:46Z), files only under `.github/workflows/` and `Blockchain/Dev/scripts/__tests__/`; none of PR 2317's four files. You do NOT rebase or merge develop into the branch. Your new commit goes on top of 2430a17f. Read develop's tip yourself and name it in the plan; a tip other than 2ce4a5aa at your read, or a move between plan and push, is a QUESTION.
- YOUR OWN full clone of the branch, at 2430a17f. Do not write into U 39th's clone `worktrees/s-u39-a` (left clean at the head [R]). Set-up traps from U 39th's HANDOVER.md: build `packages/shared` (tsc) before the auth suite (else 153 of 171 files fail); vitest is hoisted (root `.bin`); Ed25519 certificates need Homebrew OpenSSL on PATH, not LibreSSL (gate's harness fault 2).
- Node 24 first on PATH for every run: `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/node24/x/node-v24.23.0-darwin-arm64/bin` (v24.23.0 at the drafter's read [R]). Name `node --version` in every count.

## THE FIX, AS THE GATE NAMES IT (verdict.md, read whole by the drafter)
A. G447-2317-1 (Major, a test gap). The comparison at `Blockchain/Dev/services/auth/src/utils/cip8.ts` line 184 at the head [R]: `if (!credential || credential.length !== keyHash.length || !timingSafeEqual(credential, keyHash)) {`. Every refusing cell uses an unrelated key or a random script hash, so the hashes already differ in byte 0. Two mutants survive 84 of 84 [R, g447_mutants.out]:
  - G2b, compare only the first 27 of 28 bytes: `timingSafeEqual(credential.subarray(0, 27), keyHash.subarray(0, 27))`
  - G2c, compare only the first byte: `timingSafeEqual(credential.subarray(0, 1), keyHash.subarray(0, 1))`
  ADD to `Blockchain/Dev/services/auth/src/__tests__/wallet-key-belongs-to-address.cip8.test.ts` (F1; 30 cells per the gate and the PR body) a near-miss cell: an ENTERPRISE address whose key credential is the signer's own key hash with ONE byte flipped (XOR 0x01) at byte 0, at byte 13 and at byte 27, each REFUSED (`valid` false); beside them, per your file's rule, the must-succeed twin (the exact hash, ACCEPTED). The gate's runnable form, 4 cells, green at the head: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate447-ks1831-wallet-key-belongs-to-address/_work/g447_tests/g447-nearmiss.test.ts`. Adapt it into F1 in F1's own style and helpers; do not add the gate's file as a separate file. NO SOURCE CHANGE.
  PROOF, in your record folder: (1) the suite green on the unmutated head with the NEW counts (F1 cells, the F1 plus F2 pair, the auth suite files and tests); (2) apply G2b, show it landed (marker and a one-file diff), run the pair, show at least the byte-27 cell red; restore by sha256; (3) the same for G2c, at least bytes 13 and 27 red; restore by sha256; (4) the clone clean after. The gate's own run for comparison: G2b red 1 (byte 27), G2c red 2 (bytes 13, 27), at 88 cells [R, g447_mutants_nearmiss.out]. U 39th's `tools/mutants.py` holds the anchors pattern.
B. G447-2317-2 and G447-2317-3 (Medium, body). Two counted edits of the PR body, the gate's smallest-change wording, NOT extracting a function:
  1. Body line 28 [R], in the (i) cell: replace "It is one named step in the routine" with "It is one inline condition, `cip8.ts` lines 179 to 181" (the rest of the sentence stays). Confirm lines 179 to 181 in your clone first [R at head: the mixed-case `if`].
  2. Body line 57 [R], the "NOT run:" line: add "pre-push preflight legs 3, 4 and 8 (local stack not up; the hook reported PREFLIGHT INCOMPLETE, 13 of 16)".
  The body must carry no card id and no closing keyword (fix, fixes, fixed, close, closes, closed, resolve, resolves, resolved) next to a ticket id; Kam's two quoted answers stay verbatim. Body lines 50, 51 and 54 carry the 30-cell, 84-cell and 2571-test figures [R] that your new cells make out of date: the coordinator has decided: they are updated to YOUR measured figures, as further counted edits shown in the same dry-run diff, each new figure with its evidence file; like the other two, applied only after the answer.

## PLAN: send it as a QUESTION mail before ANY push or PATCH (topic `plan confirmation`)
Subject `[Secuura/Blockchain-U -> Wednesday] QUESTION: plan confirmation (Seat U 40th)`. Body: Context / Question / Meanwhile / Needed-by. It must carry:
1. Head and develop tip, your own reads with `date -u`; the four cards as read.
2. The cell(s) you add: file, cell names, the count before and after.
3. The two body edits as a DRY-RUN DIFF of the body file (`diff` of current against proposed), with the proposed body's byte length and sha256; the closing-word and card-id scans over the proposed body, with a positive control; the updates of lines 50, 51 and 54 in the same diff.
4. The push tool change (next section) as a diff of your copy.
5. Node, statusline, launcher warnings verbatim.
LAST LINE, the one question: "Confirm the plan and the body edits as diffed?"
Meanwhile you may write the cell and run the proof locally; that is not a push. Re-check the inbox every 3 minutes.

## THE PUSH TOOL
Copy `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-39th/tools/u39_push.py` into your record folder's `tools/`. Change, and show the diff in the plan:
- Lines 21 and 22: today `if ls0.split()[:1] != [DEVELOP] or BRANCH in ls0:` refuses when the branch EXISTS on origin, so it refuses every fix-round push. Replace it with a parse of the ls-remote lines into ref to sha, and refuse unless `refs/heads/develop` equals DEVELOP AND `refs/heads/<branch>` equals OLD_HEAD (2430a17fb8ef9aa5cac66dc58bb284d7f8bc7cfc). This also drops the reliance on develop being the first line.
- Lines 2, 9, 10: a third argument OLD_HEAD, checked as 40 hex like the other two.
- Lines 6 and 7: REC and C to your record folder and your clone. Line 8 (branch) unchanged. Line 13 already carries ServerAliveInterval=30; line 25 carries no force flag: keep both so.

## BUILD (only after the plan ANSWER)
1. Commit order that leaves a pushable state at 78: FIRST the test cell alone, one local commit, message starting `Refs KS-1831:` (no closing keyword, no card id; author and hooks path per command, as U 39th did; no git config written). The body PATCH is not a commit and comes after the push.
2. Before the first push, from `Blockchain/Dev` in your clone: `npm --prefix services/originate run generate`, rc to a file.
3. Push with your changed tool, args HEAD (your new commit), DEVELOP (the tip you read), OLD_HEAD; through the pre-push hook (about 15 minutes), run in the background with all output to a file, read its last lines only. ls-remote before and after (the tool prints both). No force push; a refusal is mailed, never retried, never bypassed. Confirm the branch on origin at your new head in the same action before saying it landed.
4. Then the body PATCH exactly as the answer confirmed it (`gh api -X PATCH repos/Secuura/Distributed_Secuura/pulls/2317` with the body from your file, `GH_CONFIG_DIR` as your launcher sets it); read the body back and show byte length and sha256 equal to your plan's prediction. A mismatch is a QUESTION.
5. READY FOR GATE (next section). Then HANDOVER.md and WAIT.

## READY FOR GATE
`[Secuura/Blockchain-U -> Wednesday] READY FOR GATE: PR 2317 fix round, KS-1831 near-miss cell and body (Seat U 40th)`, body line 1 `Seat U 40th`. First lines: what was NOT run (the platform suites; other services' suites; any box or database; a real wallet extension; any hook leg skipped, by number). Then: the new head as GitHub reports it, read in the same action; develop's tip; the commit count on the PR; F1 cells and the F1 plus F2 pair before and after; the auth suite files and tests before and after, with node; the mutant proof (G2b and G2c red counts and cells, restore sha256 matched, clone clean); the hook's verdict line VERBATIM with its leg count, and if any leg was skipped the words PREFLIGHT INCOMPLETE, never "pass"; the body's byte length and sha256 before and after, and the two scans' counts; the check rows as they stand.

## STOP (mail a QUESTION, do not decide)
- Any source change (`cip8.ts`, `wallet.ts`, anything outside the two test files); F2 changes; a new dependency; anything under `.github/`.
- develop moved from the tip you named; origin's branch not at 2430a17f when you push; a hook refusal; the green suite red at the unmutated head; a mutant that does NOT turn red with your cell.
- A card reading differently; a HOLD mail from the coordinator stops you at the next step boundary.

## NOT YOURS (name only, do not drift)
The gate's Notes G447-2317-4 to G447-2317-9 (all-upper on /link, the kept challenge, COSE kty and kid, the cbor and node 26 note, the equivalent mutant G4, the commit-message card ids); any source change; extracting the mixed-case step into a function; the open card `secuura-wallet-fix-what-it-newly-refuses-1208`; merge; deploy; Linear writes; any box or database; the listing of registered wallets; the issuer frontend; the malformed-pointer difference; rebasing on develop. Do not redo U 39th's oracle probe, call-site grep, base figures or M1 to M8.

## ORDER
Read; cards; own clone and set-up; develop and head reads; the cell and its local proof; tool diff; body dry-run; plan QUESTION; ANSWER; commit; generate; push; body PATCH and read-back; READY FOR GATE; HANDOVER.md; WAIT. Wrap on Wednesday's word.

## NOT READ BY THE DRAFTER
The contents of F1 beyond its line count (197) and `it(` count (25; the 30 cells include loops [H]); U 39th's `mutants.py`; the pre-push hook's own code; whether a new push changes the check rows. Nothing was run; GitHub was read by GET only.

## READ BY THE COORDINATOR
The coordinator read this brief, the drafter's report and gate 447's verdict whole, and read PR 2317 (open, not merged, head as above) and develop's tip (as above) on GitHub as kksecura at 2026-12-08T01:23:17Z. She did not read the diff, the test files, the push tool or U 39th's HANDOVER.

PROVENANCE:
- Gate verdict: findings -1, -2, -3, Notes -4 to -9, smallest-change wording | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate447-ks1831-wallet-key-belongs-to-address/verdict.md | read 2026-12-08
- Near-miss cell, bytes 0, 13, 27 plus twin, 4 cells | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate447-ks1831-wallet-key-belongs-to-address/_work/g447_tests/g447-nearmiss.test.ts | read 2026-12-08
- G2b and G2c text | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate447-ks1831-wallet-key-belongs-to-address/_work/g447_mutants.py | read 2026-12-08
- G2b and G2c survive 84 of 84 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate447-ks1831-wallet-key-belongs-to-address/_work/g447_mutants.out | read 2026-12-08
- G2b red 1, G2c red 2 with the near-miss cell | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate447-ks1831-wallet-key-belongs-to-address/_work/g447_mutants_nearmiss.out | read 2026-12-08
- Predecessor state, clone, node path, traps | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-39th/HANDOVER.md | read 2026-12-08
- Push tool lines 2, 6 to 10, 13, 21, 22, 25 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-39th/tools/u39_push.py | read 2026-12-08
- cip8.ts 179 to 184 and F1 line count at 2430a17f | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-u39-a/Blockchain/Dev/services/auth/src/utils/cip8.ts | read 2026-12-08
- Form mirrored | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatU39_wallet_key_belongs_to_address_registration_and_signin.md | read 2026-12-08
- Coordinator's mail forms and READY lines | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatU39_ANSWER_push_now_yes.md | read 2026-12-08
- Grant row, line 12 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-08
- Four cards | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh | read 2026-12-08
- PR 2317 head, base, body bytes, sha256, lines 28, 50, 51, 54, 57; develop tip; PR 2316 merge | /private/tmp/claude-501/s/799626098992/scratchpad/pr2317.json | read 2026-12-08


SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 12:23
