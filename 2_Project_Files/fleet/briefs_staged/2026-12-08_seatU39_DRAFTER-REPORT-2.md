# DRAFTER REPORT 2: Seat U 39th brief, amended to registration + sign-in + link route

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatU39_wallet_key_belongs_to_address_registration_and_signin_DRAFT.md
Size 19993 bytes by wc -c (cap 20,000). At-sign count 0. Source files untouched.

## Card check
Ran decision_queue.sh show secuura-wallet-signin-key-not-tied-to-address-1208 to a scratch file: status ruled, choice c, ruled_ts 2026-12-08T10:40:30+11:00. Options a and c detail strings were copied from that output and confirmed by exact-string grep (1 hit in the brief, 1 in the card output each).

## Changes (9)
1. Title and CONTEXT: one lane, one PR, one tier 1 gate, closing registration, sign-in and the link route's challenge checks.
2. Check placed INSIDE verifyCIP8Signature (ruled); the "or /link only" option removed. Call site 2 marked IN SCOPE.
3. Plan item 4 now: state from the code what the change does to a wallet user who signs in today (address types and key choices refused), name lockout risks for the coordinator to take to Kam; the seat neither decides nor narrows the check.
4. /link challenge checks: the coordinator's read (sign-in 308-322 has expiry, used flag, stored-address equality; /link 463-518 has none in the handler) added, with "getChallenge NOT read: you read it and say"; plan item 2 asks for it.
5. Tests: refusals on each of link, verify, authenticate with must-succeed twins; /link challenge cells; mutants per route; ks942-public-wallet-routes-stay-open.test.ts must stay green (plan item 6, build step 4).
6. STOP list: "Whether sign-in is in scope" removed; added account gate (assertAccountMayReceiveCredential), getOrCreateWalletUser, which routes are public, stored wallet values.
7. RULED BY KAM section now holds both cards, the verbatim answers, option a detail (registration card) and option a and option c details (sign-in card). Both land verbatim in the PR body.
8. PR body: sign-in covered, link route challenge checks, stored wallets unchanged, wallet types refused at sign-in as a stated limit.
9. NOT YOURS: read-only count on Kintsugi and demo (another seat); any deploy (already present). PROVENANCE gained one line for the sign-in card; READY FOR GATE subject reworded; NOT READ gained getChallenge and the auth test files.

## Cut to make room (about 1.7 KB over the first rewrite)
Wording tightened in CONTEXT, code section, PR 2315 paragraph, listing proposal, plan items, build steps, PROVENANCE fact text. No rule, STOP item, line pointer or provenance line dropped, with two exceptions of form: the parenthetical "so the title starts Refs KS-", and the separate "each /link challenge check removed" mutant clause (now covered by "per route and new refusal" in plan item 7). Restore the latter if you want it explicit.

## Token sites
__TIME_REG__ line 23 (registration answer), __TIME_SIGNIN__ line 24, __TIME_SELF__ line 100 (last line). __TICKET__ kept (3 lines). No hand-typed clock (grep for hh:mm found none).

## Read / not read
Read whole: both source files, the card output. NOT read: any GitHub code (no new line numbers; every line number is carried from the source, with the [R] marks; the coordinator's 308-322 and 463-518 figures are stated as her read), the grants row, the ks942 test file (its path is not known to me; the brief gives the name only).

## Doubts
- Kam's sign-in answer string is quoted from your task text; the card output shows only "choice='c'", so that exact sentence is not confirmable from the card. The registration answer string is carried from the source.
- 19993 of 20,000: any coordinator fill-in is tokens only, but any edit must cut as much as it adds.
- The brief says the 308-322 and 463-518 reading carries [R] from the source marks although the coordinator, not the drafter, made it; I wrote "the coordinator's own read" in the text.
- "Stuart and Peter" appears in option c's verbatim detail; it is verbatim, so kept.
