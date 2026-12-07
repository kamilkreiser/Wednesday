# BRIEF: Seat U 39th, Secuura/Blockchain-U. BUILD seat. WALLET REGISTRATION, SIGN-IN AND LINK ROUTE MUST PROVE THE KEY BELONGS TO THE ADDRESS. ONE PR. PLAN FIRST, BUILD, STOP AT READY FOR GATE.

CONTEXT: PR 2315 (ticket KS-1831, merged 2026-12-08) made a document signature count only from the wallet registered on the signer's own account; at signing, originate proves the key hashes to the credential inside that address. A gap sits UNDER that rule: auth proves the signature is genuine for the key sent and that the signed header's address equals the address claimed, but never that the key belongs to it. A person could register an address that is not theirs and (by the coordinator's read) sign in as the account holding it. YOU close all three in ONE lane, ONE PR, behind ONE tier 1 QA gate: registration (/link), wallet sign-in (/verify and /authenticate), and the challenge checks the link route lacks. Your first act after reading is a PLAN as a QUESTION mail; no edit before the coordinator's written answer. You do not merge, deploy, or post on Linear.

Marks: [R] read by the drafter at develop tip 4525dd2183c57d02892ce1d4d1175eee15f997c1, lines counted by the drafter. [H] inferred, NOT read or run.

## CONTEXT RULES
- Read your pane statusline at boot, after the plan, after each gate run, before the push. At 78 percent: write your STATE (handover file in your record folder), send a CHECKPOINT mail, and do NOT start the push. 85 percent: STOP, mail, WAIT.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); never `--no-verify`, no force push, no `--admin`, never `git commit --amend`; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control; never pass a count through `head` or `cut`.
- Read `uptime` before every heavy run; wait while load1 is 24 or more.

## model: claude-opus-5-5
Routing row to be confirmed by the coordinator (authentication). If your pane's model differs, say so first.

## IDENTITY
Seat U 39th (lane U, pane `Secuura/Blockchain-U`). Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatU-39th/`. Ordinal: list that parent folder for `seatU-` names (seatU-37th and seatU-38th were last, 2026-12-08 [R]); if a 39th exists take the next free one and say so. history.md is NOT a usable control for this ordinal (a grep of it for 'seat u 38th' counted 0) [R]. Mail to Wednesday only: `[Secuura/Blockchain-U -> Wednesday] <KIND> ... (Seat U 39th)`, body line 1 `Seat U 39th`, no at-sign. Every launcher warning goes VERBATIM into your first mail.

## AUTHORITY
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 11 (card `secuura-grants-reask-after-stop-1206`): build lanes on tickets with real work left, each behind its QA gate; expires END OF SUNDAY 2026-12-13; the DEPLOY grant stays DEAD (words as the C 68th brief quotes them: re-read at boot). NOT covered: any deploy; any message to a person; merge; any Linear state change or posted comment; any query against a box or a database.

## RULED BY KAM, NOT YET IN AN ARTEFACT
Two cards; both rulings land verbatim in YOUR PR body.
1. Card `secuura-ks1831-wallet-registration-not-proven-1208`, answered on the live board on 8 Dec 2026 at __TIME_REG__. Answer, verbatim: "Decision secuura-ks1831-wallet-registration-not-proven-1208: a — Fix registration as its own lane now". Option a's detail, verbatim: "The signature check is built as you ruled. A second lane makes registration prove the key belongs to the address, behind its own QA gate. Wallets already registered stay as they are and are listed for you."
2. Card `secuura-wallet-signin-key-not-tied-to-address-1208`, answered on the live board on 8 Dec 2026 at __TIME_SIGNIN__. Answer, verbatim: "Decision secuura-wallet-signin-key-not-tied-to-address-1208: c — Close all three, and measure both boxes". Option a's detail, verbatim: "The lane you ruled this morning puts the key-belongs-to-address check inside the shared routine, so registration and sign-in both get it, and gives the link route the challenge checks sign-in has. One PR, one tier 1 QA gate. Stored wallets are not changed. After a deploy, a wallet sign-in whose key does not belong to its address is refused." Option c's detail, verbatim: "Option a, plus one read-only check on Kintsugi and on demo: how many accounts carry a wallet, how many of those have no second factor, and whether the wallet sign-in route answers from outside. Counts only, no address or name leaves the box, nothing is changed. You then know how urgent the deploy is and whether Stuart and Peter need telling." The box check is ANOTHER seat's job.
Re-read both cards at boot, to files: `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <card id>`. Each must read status ruled; the first choice a, the second c. A different reading is a STOP and a mail.

## WHERE YOU WORK
- YOUR OWN full clone of Secuura/Distributed_Secuura (not another seat's worktree), branch from develop's tip. Re-read the tip with `git ls-remote origin refs/heads/develop` to a file; the drafter read 4525dd2183c57d02892ce1d4d1175eee15f997c1 [R]. Name the tip in the plan mail. If develop moves before your push: a QUESTION, never a rebase.
- Code under `Blockchain/Dev`. Node: the C 68th brief used node 24 (v24.23.0) because signature verification needs it on this Mac; read your own `node --version`, name it in every count and in the plan mail.

## THE CODE, AS THE DRAFTER READ IT [R] (develop 4525dd2183c5, GitHub GET only)
File `Blockchain/Dev/services/auth/src/utils/cip8.ts`, 222 lines. Routine `verifyCIP8Signature(address, message, signatureHex, publicKeyHex?)`, lines 60-187:
- 67-72 refuses an absent key. 124-141 reads the COSEKey (key bytes, header -2), builds the Ed25519 key. 142-150 verifies the signature with it.
- 155-169 takes the address from the COSESign1 PROTECTED header (built and signed by the key holder) and requires its bech32 form to equal the claimed address, compared in lower case (160).
- 171-176 answers valid with signerAddress and publicKey.
- THE GAP: nothing between 123 and 176 hashes the key (blake2b-224) and compares it with the key credential inside the address. A key that signs a header naming SOMEONE ELSE'S address passes.
- 203-222 `isValidCardanoAddress` accepts only addr1, addr_test1, stake, stake_test prefixes by length; NOT called from the link route.

Callers of the verify routine in services/auth [R]: ONLY `Blockchain/Dev/services/auth/src/routes/wallet.ts` (import line 32), two call sites, plus `Blockchain/Dev/services/auth/src/__tests__/auth.integration.test.ts` (name only; content NOT read). The search is an index: re-prove the list with your own full-clone grep, positive control stated, before changing a check.
1. `/link` (POST /api/auth/wallet/link, authenticated): handler lines 463-518, verify call at 478-483, write `userRepo.updateUser(req.user.userId, { walletAddress: data.walletAddress })` at 496. THIS IS REGISTRATION. `linkWalletSchema` (137-145): address min length 1, no address-format check. The coordinator's own read at this tip: sign-in checks expiry, the used flag and that the challenge's stored address equals the claimed one (308-322); /link has none of the three in the handler (463-518). What `getChallenge` itself filters is NOT read: you read it and say. Cover all three for /link.
2. `/verify` and `/authenticate` (sign-in, `handleWalletVerify`, 298-406): verify call at 325-330. A valid answer calls `getOrCreateWalletUser` (184; creates a user, role OWNER, createUser at 225) and mints session and tokens (375-384). SAME GAP, wider reach [H]: a key signing a header that names a registered user's address would pass sign-in as that user, any role (account found by the wallet address on the user record). IN SCOPE by Kam's second card.
`/challenge` (public) stores a challenge for any well-formed address (schema 101-108, isValidCardanoAddress at 105; handler 238-259).

The signing-time check from PR 2315 [R]: `Blockchain/Dev/services/originate/src/utils/walletKeyBinding.ts`, 108 lines: `keyCredentialOf(address)` (71-95) returns the 28-byte key hash or null; `blake2b224(publicKey)` (98-100); `keyBelongsToAddress(publicKey, address)` (103-108): true only for a 32-byte key whose hash equals the credential. Decision table (comment 8-12, code 75-93): types 0 and 2 (base, 57 bytes), 4 (pointer, over 29) and 6 (enterprise, 29) carry a payment key hash; type 14 (reward, 29) a stake key hash; script, Byron and malformed give null. Prefix must match type and network (addr or stake, _test when the network nibble is 0). It uses the noble hashes package's blake2b, a dependency of ORIGINATE only. PR 2315's shared change is ONE line, `export` on `extractPublicKeyFromCOSEKey` at `Blockchain/Dev/packages/shared/src/cardano/wallet.ts` line 271 [R, PR patch]; it checks NOTHING about an address. So NO shared helper ties a key to an address, and auth cannot import another service [H; read the repo's rules]. Auth already has emurgo cardano-serialization-lib-nodejs 12.0.0-alpha.30 as a direct dependency (auth package.json line 16 [R]), used in cip8.ts.

## PLAN: send it as a QUESTION mail before ANY edit (topic `plan confirmation`; one question per mail, so send the ticket question inside it as its last numbered line)
Subject `[Secuura/Blockchain-U -> Wednesday] QUESTION: plan confirmation (Seat U 39th)`. Body: Context / Question / Meanwhile / Needed-by. It must carry:
1. THE GAP, your own read, line numbers from YOUR clone at the tip you name; say if it differs from the drafter's.
2. EVERY CALL SITE of the verify routine, by your own whole-clone grep (positive control stated), file and line, test and non-test, marked registration or sign-in. Also what `getChallenge` filters (expiry, used, address) and so what /link still lacks.
3. THE PROPOSED CHECK, ruled: the key's blake2b-224 hash against the address's key credential, INSIDE `verifyCIP8Signature`, so /link, /verify, /authenticate all get it. STATED ONE BY ONE as ACCEPT or REFUSE with the reason: (a) a base address: which key counts (the drafter reads PR 2315 as payment key only; say what you will do for a signature made with the stake key); (b) an enterprise address; (c) a pointer address; (d) a reward (stake) address; (e) a hex-form address (the drafter reads the header comparison at 155-169 as bech32 only [H]; show what happens); (f) a script address; (g) a Byron address; (h) a malformed or wrong-network-prefix address; (i) mixed-case bech32.
4. WHAT THE CHANGE DOES TO A WALLET USER WHO SIGNS IN TODAY, STATED FROM THE CODE: which address types and key choices are now refused at sign-in (read getOrCreateWalletUser and the sign-in handler for what a user can present), and any account that could be locked out. Name each as a RISK for the coordinator to take to Kam; you do not decide it or narrow the check to avoid it.
5. REUSE of PR 2315's logic, and HOW. Options, with your recommendation: (i) the serialization library already in auth computes the key hash and reads the address credential (no new dependency; the C 68th brief treats it as the oracle, so agreement with `keyCredentialOf` is checkable); (ii) copy `walletKeyBinding.ts` into auth (needs noble hashes in auth: a NEW DEPENDENCY, a STOP item); (iii) move the helper into the shared package (a shared change beyond the export: a STOP item). Whichever you pick, the decision table is the SAME for registration, sign-in and signing; show it cell by cell.
6. TEST CELLS, each NEW refusal on EACH route (link, verify, authenticate) with a MUST-SUCCEED NEIGHBOUR (same route, same shape, only the key-to-address fact differs): for each of (a) to (i) where you refuse, name the refusing cell and its accepting twin; likewise the /link challenge checks (expired, used, other address). State cell count and file names. `ks942-public-wallet-routes-stay-open.test.ts` must stay green (the four public routes stay public); name its path in the plan.
7. MUTANTS, per route and new refusal (check removed; wrong hash slice; network prefix untested; stake slice for a payment key), each shown to turn a cell red, clone byte-equal after.
8. THE LISTING PROPOSAL (next section), as a proposal only.
9. LAST LINE: "Which ticket does the PR refer to: KS-1831 or a new one?" Until the answer, use the placeholder __TICKET__ wherever a ticket number goes. __TICKET__ stands for the number only. The brief invents no ticket number; neither do you.
Also in the plan mail: develop tip read; node; statusline; launcher warnings verbatim.
Do NOT idle: re-check the inbox every 3 minutes; do read-only work meanwhile. NO edit, commit, push or PR before the written answer.

## THE LISTING PROPOSAL (a deliverable for Kam, in the plan mail, NOT executed)
Registered wallets are NOT changed or migrated; Kam gets a LIST later. YOU only PROPOSE how, from your clone's schema: which table and columns hold a registered wallet and its owner, and what a safe read-only listing would select. Pointers to confirm or correct [R, migrations/001_initial-schema.sql at the tip]: `users.wallet_address` VARCHAR(255) (line 528; the field `/link` and sign-in write); `wallet_registrations` (297-310: user_id, wallet_address, stake_address, network, wallet_type, is_primary, verified, verification_signature, verified_at, UNIQUE on address and network); `wallet_auth_challenges` (649-656: not a registration). Which the services still write, and later migrations, are NOT read: find out by reading. State whether the list can separate a wallet a sign-in route created (auth_method wallet) from one linked by `/link`, and what row-level security or the pre-auth lookup `auth_find_user_by_wallet` means for who can read it [H]. State what it cannot tell: which address is not the holder's (a test needs a stored key [H that none is]). THE SEAT RUNS NO QUERY AGAINST ANY BOX OR DATABASE, local, test or live. The listing waits on the coordinator's word.

## BUILD (only after the plan ANSWER)
1. Before the first push, from `Blockchain/Dev` in your clone: `npm --prefix services/originate run generate` (the push hook needs originate's Prisma client; a missing one refused an earlier seat's push, per the C 68th brief). Its rc to a file.
2. List EVERY call site (plan step 2) BEFORE you change a check; after, re-run the grep and show each call site's behaviour on a refused and an accepted key.
3. One commit, or a few, message starting `Refs KS-__TICKET__:` with the real number once answered; author and hooks path as your launcher states. Never an amend.
4. Gates, on the node you named: the auth suite (ks942 test green), lint and typecheck over touched files and tests, and the suites of any package you touched. Base figures from a clean run at the tip, head after; failing set named. Red that is not yours is named, not fixed.
5. Mail QUESTION `push now? (Seat U 39th)`: commit(s) (40-hex) and branch; the develop tip you read, equal to the plan's or not; branch not on origin (ls-remote); cells added, mutant results, oracle agreement count, gate figures, generate rc, statusline. Then WAIT.
6. PUSH ONLY ON THE COORDINATOR'S WRITTEN YES to that mail. Push through the pre-push hook (about 15 minutes), `ServerAliveInterval=30` on the ssh command, statusline under 70. `git ls-remote origin refs/heads/develop` BEFORE and AFTER the hook; moved at either read is a QUESTION, never a rebase. Quote the hook verdict verbatim. A refusal is mailed, never retried. Confirm the branch on origin in the same action before saying it landed.
7. ONE PR against develop. Title begins `Refs KS-__TICKET__:`. NO closing keyword anywhere in title, body or commits next to a ticket id: not fix, fixes, fixed, close, closes, closed, resolve, resolves, resolved. Body, each on its own line: both rulings verbatim (block above); Test Evidence (touched / ran / NOT run); the decision table, accept or refuse each; "wallet sign-in IS covered: the check sits inside the shared routine"; "the link route now has the challenge checks sign-in has"; "wallets already registered are unchanged and no data was migrated; the listing is a separate step"; any wallet type now refused, at registration or sign-in (script, Byron and others), as a stated limit. Body to a file in your record folder first.
8. STOP at READY FOR GATE: `[Secuura/Blockchain-U -> Wednesday] READY FOR GATE: wallet registration, sign-in and link route prove the key belongs to the address (Seat U 39th)` with the PR number; the head 40-hex read from origin in the same action; every suite figure, base and head, with node; the evidence paths; the hook verdict verbatim; what was NOT run. Then your handover file and WAIT. A tier 1 QA gate precedes any merge; the merge is another seat's. No merge, no deploy.

## STOP (mail a QUESTION, do not decide)
- Anything under `.github/`; any migration or stored-data change; any change to a registered wallet's stored value; a NEW dependency in any package.json or lock (the oracle library stays a probe).
- The signing path merged in PR 2315: `services/originate` routes, `walletKeyBinding.ts`, its tests, `documentRepo.ts`; the shared package beyond reading it.
- Any change to the account gate (assertAccountMayReceiveCredential), to `getOrCreateWalletUser`, to which routes are public, or to stored wallet values.
- A design change after the plan ANSWER; develop moved; a card reading differently; any disagreement between your check and `keyCredentialOf` on the same address.
- A HOLD mail from the coordinator stops you at the next step boundary.

## ORACLE AGREEMENT (read-only probe, before you build)
Build addresses with the serialization library in your clone, from random keys, for base, enterprise, reward, mainnet and testnet; show your check and the library agree on the right key and refuse another. Output to a record-folder file: counts, agreements, disagreements.

## NOT YOURS (name only, do not drift)
The signing path; document signature rules; the sign-wallet route; any deploy; any box or database query, including the read-only count of wallet accounts on Kintsugi and demo (another seat); wallets already registered; the ticket comment on Linear; KS-2433 and KS-2434 (named by the C 68th brief).

## ORDER
Read; first acts; own call-site grep; oracle probe; plan QUESTION; ANSWER; build; gates; generate; push now? QUESTION; WAIT for the written YES; push; PR; READY FOR GATE; handover; WAIT. Wrap on Wednesday's word.

## NOT READ BY THE DRAFTER
KS-1831 on the board; the originate routes; the auth test files; userRepo and later migrations; getChallenge; the grants row; whether the repo forbids a cross-service import. Nothing was run; reads were GitHub GETs at the tip plus the files below.

PROVENANCE:
- Form of a sent build brief | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC68_ks1831_pr1_table_probe_push_and_raise.md | read 2026-12-08
- Where the signing-time check lives, earlier drafter reads | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC68_DRAFTER-REPORT.md | read 2026-12-08
- Registration card: id, option a, choice a | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh | read 2026-12-08
- Sign-in card: id, options a and c, choice c, coordinator's code reads | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh | read 2026-12-08
- Code reads at develop tip 4525dd2183c5 (cip8.ts, wallet.ts, walletKeyBinding.ts, shared wallet.ts line 271, auth package.json line 16, migration 001) | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatU39_DRAFTER-REPORT.md | read 2026-12-08
- Last lane U folders seatU-37th, seatU-38th; history.md control failed | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | __TIME_SELF__
