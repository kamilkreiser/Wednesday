# DRAFTER REPORT: Seat U 39th brief (wallet registration must prove the key belongs to the address)

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatU39_wallet_registration_key_belongs_to_address_DRAFT.md, 19993 bytes by wc -c (cap 20,000: tight, no room to add). At-sign count 0.

## Reads (all GitHub GET at develop tip 4525dd2183c57d02892ce1d4d1175eee15f997c1, via the contents API with the Blockchain GH_CONFIG_DIR; saved to the scratchpad)
- WHOLE: services/auth/src/utils/cip8.ts (222 lines); services/auth/src/routes/wallet.ts (569 lines: I read 85-180 and 255-569 and grepped the rest; lines 1-84 and 181-254 only through grep and the sed excerpt of 184-258); services/originate/src/utils/walletKeyBinding.ts (108 lines).
- WHOLE (local): the C 68th brief and its report; the card (decision_queue.sh show).
- PART: PR 2315 file list and the shared patch (one line: export on extractPublicKeyFromCOSEKey, packages/shared/src/cardano/wallet.ts line 271); shared wallet.ts by grep of its exports; migrations/001_initial-schema.sql by grep and small excerpts (wallet_registrations 297-310, users.wallet_address 528, wallet_auth_challenges 649-656); auth package.json by grep (CSL 12.0.0-alpha.30 line 16).
- NOT read: auth.integration.test.ts content, tests/connectors/wallet-cip8.test.ts beyond a grep (it has the verify import commented out), userRepo, later migrations, the originate routes, KS-1831.

## Is the gap real? YES by my read (nothing run)
cip8.ts verifyCIP8Signature, lines 60-187. Lines 124-150 take the key from the COSEKey and verify the Ed25519 signature with it. Lines 155-169 take the address from the COSESign1 protected header (chosen and signed by the key holder) and require it to equal the claimed address, lower-cased. Lines 171-176 answer valid. Nowhere in 123-176 is the key hashed and compared with the credential inside the address. The signing-time check that does that is walletKeyBinding.ts keyBelongsToAddress (103-108), in originate only.

## Call sites of the verify routine (code search plus my own read; search can miss, so the brief tells the seat to re-prove with a grep in its clone)
1. routes/wallet.ts line 478-483, POST /link (registration; write at 496).
2. routes/wallet.ts line 325-330, handleWalletVerify, sign-in (POST /verify and /authenticate), which then calls getOrCreateWalletUser (184; createUser at 225) and mints tokens. Same gap, and wider: [H] a key signing a header that names a registered user's address could sign in as that user. This is OUTSIDE Kam's card wording. The brief makes it a design question to the coordinator with a registration-only default.
3. __tests__/auth.integration.test.ts (name from code search, content unread).
Extra finding: /link (463-518) does not compare the challenge's stored address to the claimed address and does not test the challenge's used flag or expiry (/verify does, 308-322). Impact not assessed; the brief lists it for the seat's plan.

## The shared helper
There is NO shared helper that ties a key to an address. PR 2315's only shared change is a one-word export of a COSEKey reader. The key-to-address code is in originate (needs the noble hashes dependency, which is originate's only). The brief therefore offers three reuse routes: (i) the serialization library already a direct dependency of auth, cross-checked against keyCredentialOf; (ii) copy into auth (new dependency, STOP); (iii) move to shared (STOP). The order wording "reuse rather than re-implement" is met by the same decision table, not the same code. Recommendation in the brief is left to the seat's plan; mine is (i).

## Token sites (two, both __TIME__)
1. The RULED BY KAM section: the time of Kam's answer (your task text and the card's ruled_ts differ in the seconds, so the coordinator should check which she wants stated). 2. The SELF-CHECK line. Placeholder __TICKET__ (number only) appears in the plan item 9, the build steps and the PR rules.

## Doubts
- 19993 of 20,000 bytes: any coordinator edit must cut as much as it adds.
- The grants row (EXPIRING-GRANTS.md line 11) was NOT re-read by me; the brief quotes the words from the C 68th brief and tells the seat to re-read.
- Ordinal: grep of history.md for 'seat u 39th' gave 0 but its control 'seat u 38th' also gave 0, so I used the record-folder listing (seatU-37th, seatU-38th last) and said so in the brief.
- Node 24 is carried from the C 68th brief as a machine fact; not verified for auth.
- Whether auth may import across services, and whether the serialization library's API (public key hash, address credential) works on all address types in alpha.30, are hypotheses.
- Hex-form address behaviour at lines 155-169 is read as bech32-only, a hypothesis; the seat must show it.
- The brief does not state the model row: it names claude-opus-5-5 as "to be confirmed".

## Model row recommendation
The surface is authentication and the change decides who may log in or register as an address. Same row as the C 68th (claude-opus-5-5, routing row C3 there); do not drop to a cheaper row. The plan-before-edit gate and the written YES before push are kept.
