PR 2317: NO GO (at head 2430a17fb8ef9aa5cac66dc58bb284d7f8bc7cfc; tier 1)

Gate 447 (tier 1, Opus), 2026-12-08. Findings only. Nothing was fixed, pushed, posted, commented, mailed, merged, deployed, or written to Linear or GitHub. GitHub was read by GET only, as `kksecura`, plus a full clone into this lane. Neither the head nor develop moved between my two reads.

**Why NO GO, and the exact fix.** The code does what the rulings say, and every builder figure I re-ran reproduces. There is one Major, and it is in the TESTS, not the code (G447-2317-1). Two of my mutants of the central comparison survive all 84 new cells. **Fix:** add one near-miss cell to `wallet-key-belongs-to-address.cip8.test.ts`, which I have run (`_work/g447_tests/g447-nearmiss.test.ts`, 4 cells, green at head). It uses an address whose credential is the signer's key hash with one byte flipped (bytes 0, 13 and 27), and it must be REFUSED. Also fix the two body sentences in G447-2317-2 and -3. After that the PR stands at GO WITH NOTES on the measurements below. A re-gate needs only the new test file and the body re-read.

**Pins** (`date -u`): `Tue  8 Dec 2026 00:55:44 UTC` (before the first measurement) and `Tue  8 Dec 2026 01:09:12 UTC` (before this verdict).
- PR 2317: open, not draft, not merged, mergeable true, `unstable`. 2 commits, 4 files, +503 -2, updated_at 00:40:33Z. Head 2430a17f…, base 4525dd21…; develop's tip 4525dd21… at both reads.
- Body: 7498 bytes raw, sha256 of the `--jq` copy ef021545…05f2. Read three times; `cmp` rc 0 each time. 0 at-signs.
- Check rows at the head: 19 at both of my reads; no row changed.

**BLUF.**
- The key-to-address binding is correct and reaches all three routes. My 66 own cells and 43 route cells show no newly accepted form and 30 newly refused forms. Each of those is the intended kind of refusal.
- Every builder figure reproduces on node v24.23.0: 171/2487 at base and 173/2571 at head, 0 failed; 30 + 54 new cells; tsc rc 0; the 41-error test-config set is identical at base and head and equal to the builder's; eslint clean.
- Findings: 1 Major (a test gap: slice mutants survive), 2 Medium (body wording), and Notes. Nothing is red at the head that is not red on develop or on an unrelated PR.

## FOUND

**G447-2317-1 (Major; a surviving mutant of the central comparison). MEASURED AT RUNTIME.**
- `cip8.ts:184` at head. I mutated the comparison to `timingSafeEqual(credential.subarray(0,27), keyHash.subarray(0,27))` (G2b) and to the first byte only (G2c). Both left the builder's pair at 84 of 84 passed, rc 0.
- Why: every refusing cell uses an unrelated random key or a random script hash, so the hashes already differ in byte 0.
- My near-miss cell kills G2b (byte 27 red) and G2c (bytes 13 and 27 red). It is green on the unmutated head (4/4).
- Smallest change: add that cell. No source change is needed.

**G447-2317-2 (Medium; a body claim stronger than its evidence). READ ONLY.**
- Body line 28 says the mixed-case rule "is one named step in the routine". The brief asked for ONE NAMED STEP. The diff has an anonymous inline `if` (`cip8.ts:179-181`), named only by its error string.
- What a flip to accept touches: those 3 lines, the comment at 172-178, and 4 cells (the cip8 `(i) REFUSES mixed case` cell and `R8` on /link, /verify and /authenticate; my mutant G5 turns exactly these red). It is still a one-place source change.
- Smallest change: say "one inline condition, `cip8.ts` lines 179 to 181", or extract it into a named function.

**G447-2317-3 (Medium; an omission in NOT RUN). READ ONLY.**
- Body line 57 leaves out pre-push legs 3, 4 and 8. The READY mail names them, and the hook said "PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED".
- Smallest change: add "pre-push preflight legs 3, 4 and 8 (local stack not up; the hook reported PREFLIGHT INCOMPLETE, 13 of 16)".

**G447-2317-4 (Note). Measured with my route cells; the database is mocked.**
- In the routine, all-upper is ACCEPT, but no route can reach it.
- `/challenge` refuses `ADDR1…`/`ADDR_TEST1…` at base and at head (400, "Invalid Cardano address format"; `isValidCardanoAddress` matches the prefix case-sensitively). So /verify and /authenticate can never see an all-upper claim.
- On /link, an all-upper claim with a challenge issued in lower case was 200 at base and is 400 at head ("Wallet address does not match challenge").
- I do not judge cell (i). This is reported for the open card.

**G447-2317-5 (Note). MEASURED AT RUNTIME.** After a failed key check the challenge is kept, and the owner can then use it (200) on /link and on /verify. This matches sign-in at base, and the builder's cells assert it. Only the address's own key can complete it.

**G447-2317-6 (Note; unchanged). PROBED.** The COSE key's kty, crv and alg are never read. A COSE key marked EC2/crv 1 that carries Ed25519 bytes under -2 is accepted at base and at head (cell c2). A protected `kid` naming another key is ignored (c3).

**G447-2317-7 (Note). PROBED.** The body's line 48 is true as scoped. On node v26.8.1, `packages/shared` `verifyMessageSignature` (the `cbor` package) returns false for a genuine signature, and it returns true on v24.23.0 (`_work/g447_tests/g447_cbor_node.cjs`). Auth's own routine uses the emurgo libraries and verifies genuine signatures on node 26 too (probe cells a2 and b-type6, `true`). Node 24 is required here by the LTS rule, not by `cbor`.

**G447-2317-8 (Note). MEASURED AT RUNTIME.**
- Mutant G4 (accept when the lengths differ) survives. It is an equivalent mutant: `to_keyhash()` and `hash()` are always 28 bytes, so the length test is unreachable.
- G6b, the same key re-parsed, survives as the control expects.
- The digest-length mutant G2d (sha256, 32 bytes) is red, 39 cells.

**G447-2317-9 (Note).** The commit messages carry two RULED card ids. The body carries none; my regex control finds the planted one. The open card's id appears nowhere.

## THE CENSUS (G2)
Frame: `git grep -i` at the head over `Blockchain/Dev/services/auth` (src, tests, scripts). The patterns were verifyCIP8, COSESign1, ed25519, `.verify(`, /wallet, challenge and `utils/cip8`; 662 hit lines, in `_work/g447_census_auth.txt`. Control: `routes/wallet.ts:325` and `:491` are found.
- Only `routes/wallet.ts` imports `cip8.ts`. It is called from `handleWalletVerify` (line 325), which is mounted at `/verify` and `/authenticate` (409 and 410), and from `/link` (491). Both call sites reach the new check.
- The other `.verify(` hits are not wallet verifiers: jwt, argon2 in password.ts and totp.ts, and the issuerCert X.509 check.
- auth.ts, mfa.ts and users.ts mention wallets only for the reserved email domain and MFA. None of them verifies a signature.

OUTSIDE the PR's change (not mine to judge):
- `packages/shared/src/cardano/wallet.ts:352` `verifyMessageSignature` has no binding of its own. Originate uses it together with `walletKeyBinding` (`documents.ts:42`, `:1464`).
- `services/wallet-connector/src/routes/walletVerify.ts:59` is fail-closed (NOT_IMPLEMENTED).
- The mobile and frontend hits are signers only.

Not searched: systemTest, other repositories, and runtime routing beyond source.

## WHAT THE CHANGE NEWLY REFUSES (G6; the open card; no recommendation)
Key: P = my `g447-probe-cip8` cell, R = my `g447-probe-routes` cell (×3 routes), B = the builder's cell. Each row gives refused at base / refused at head.
| Row | Base | Head | Shown by |
|---|---|---|---|
| base addr, payment key | no | no | P b-base0 payment; B (a) ACCEPTS |
| base addr, stake key | no | **yes, NEWLY REFUSED** | P b-base0 stake, e-base; R e; B R1 |
| base addr, other key (key A, address B) | no | **yes, NEWLY** | P a1 / b-base0 other; R a; B R2 |
| base type 2 (key pay, script stake), payment key | no | no | P b-type2 |
| enterprise, payment / other key | no / no | no / **yes, NEWLY** | P b-type6; B R3 |
| pointer well-formed, payment / other key | no / no | no / **yes, NEWLY** | P b-type4; B R4 |
| pointer, malformed pointer part | yes | yes (unchanged, library parse) | P d5, d6 |
| reward, stake key / payment key | no / no | no / **yes, NEWLY** | P e-type14; B R5 |
| script types 1, 3, 5, 7, 15 | no | **yes, NEWLY** (each) | P b-type1/3/5/7/15; R script; B (f), R6 |
| Byron, claimed as the library's bech32 render | no | **yes, NEWLY** | P b-byron ×2; R byron; B (g), R7 |
| Byron, claimed as base58 | yes | yes (unchanged) | P b-byron base58 |
| hex form | yes | yes (unchanged, as the body says) | P b-hex; B (e) |
| malformed or truncated bytes | yes | yes (unchanged) | P d1–d4, d7 |
| wrong-network prefix | yes | yes (unchanged, as the body says) | P b-prefix; B (h) |
| mixed case | no | **yes, NEWLY** | P b-case mixed ×2; R mixed; B (i), R8 |
| all upper (see -4) | /challenge 400 at both; /link with a lower-case challenge 200 | /link **400, NEWLY** | R all-upper |
| all lower | no | no | P / R |
| /link expired challenge | no (200) | **yes, 400, consumed** | R f1; B L1 |
| /link used challenge | no (200) | **yes, 400** | R f2; B L2 |
| /link other-address challenge | no (200) | **yes, 400** | R f3; B L3 |
| /link missing challenge | yes, 404 | yes, 404 | R f4 |

**Lockout.** Every NEWLY row above is refused before `getOrCreateWalletUser` runs (`wallet.ts:341`), and a wallet account has no password (see the `mfa.ts:340` comment). So a wallet-ONLY account whose address is any of these is locked out of wallet sign-in: script, Byron, base signed by its stake key, reward signed by its payment key, or another key.
- A legacy row stored in mixed case can no longer be presented in that casing. If the wallet presents lower case instead, a second account is created (`wallet.ts:185-205`, read). The builder's route mock always finds a user, so no cell shows this.

**The card's four items, confirmed:** script, Byron, a base address signed by its stake key, and mixed case.
- **Fifth:** a reward address signed by its payment key.
- **Sixth:** all upper on /link with a challenge issued in lower case.

## ERROR SURFACE (G7)
- Each new refusal returns 401 `{"code":"UNAUTHORIZED","message":"<routine string>"}` on all three routes. This is the same mechanism base uses for "Signed address does not match claimed address" and the other routine strings.
- The /link challenge refusals return 400 with sign-in's own strings.
- Script, Byron and other-key all give the SAME string, so they cannot be told apart.
- Every new refusal fires only after a genuine signature by the caller's own key, and it says only whether that key hashes to a credential that is public on chain. Nothing is learned that could not be learned at base.

## THE MERGE RESULT
- `git merge-tree --write-tree develop head`: rc 0, tree bdf1955e…. That is the tree of `refs/pull/2317/merge` (parents 4525dd21 and 2430a17f) and also the head's own tree, because develop equals the base.
- My numstat from the merge base to the head equals `pulls/2317/files`; a perturbed copy does not.

## ANY RED CHECK (G9)
- At the head there are 19 rows on one page (total_count 19). The drafter read 15; the rows added since are the four suite rows (Playwright, Akto, Schemathesis, k6).
- **Red:** Playwright, Akto (PR) and k6 (`pr-platform-suites.yml`), each also red on develop's push run. Code Security Gates (`pr-security-gates.yml`, failing step 12 "All shell test suites", the same step that is red on develop). Dependency Audit (`security-scan.yml`, PR-only, no develop row).
- **Dependency Audit, failing line:** `Cannot find package 'semver' imported from …/scripts/audit/audit-locks.mjs` (75 tests, 68 pass, 7 fail). This matches gate 446's PR 1965 control. PR 2318, whose files touch none of these, is red there too. PR 2316 (open, unmerged) adds the missing install, so the red is not this PR's doing.
- **The two Code Security Gates rows:** one is a job in `security-scan.yml` (skipped); the other is `pr-security-gates.yml` (failure).
- This PR turns no check red that is green on develop.

## THE HOOK
"PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED" (legs 3, 4 and 8; local stack not up). That is not a pass, and the body omits it (-3).

## NOT RUN BY ANYONE
The four platform suites; hook legs 3, 4 and 8; the other services' suites; any box or database; a real CIP-30 wallet extension.

## TESTED / HOW (instrument; rc)
- **G1.** `git show --stat` and the full diff of both commits. `publicKey` (`cip8.ts:141`) is the object that verified (147) and the one hashed (183). Cells a1 and b-type6 confirm it, and mutant G6 (hash something else) is red, 24 cells.
- **The `??` chain.** A script credential does NOT fall through: `BaseAddress.from_address` returns the address, `to_keyhash()` gives undefined, and the result is null. Cell b-type1 is refused.
- **G3.** vitest at base: rc 0, 171/2487. At head: rc 0, 173/2571. ks942 is 6 green at both. The new files have 30 and 54 cells; run alone twice, 84/84 each time, rc 0. tsc on the source config: rc 0 at both. tsc on the test config: rc 2 at both, 41 errors, identical sets, equal to the builder's per-file lists (diff rc 0), and none in a touched file. eslint on the four files: rc 0 (control file rc 1).
- **G4.** Probes rc 0 at base and at head.
- **G5.** 14 mutants. Each was proven landed (marker 1, diff 1 file) and restored by sha256; the worktree status is clean afterwards. Survivors: G2b, G2c, G4 (equivalent) and G6b (control). Red: G1 34, G2a 15, G2d 39, G3 10, G5 4, G6 24. G7a, b, c and d each turned L1, L2, L3 and L1 red respectively.
- **G8.** The figures, "unchanged" rows, the tsc sentence, api.ts 429-432 (only the definition, no caller of `walletAuthenticate`), KS-806 185-197 and the cbor sentence are all confirmed. Closing words: 0 next to a ticket id in the title, the body or the commits. The body has 2 hits, both inside Kam's quoted words ("Fix…", "Close…"); the control finds 2.

## NOT TESTED
The builder's 1200-check oracle and their M1–M8 (claims; not re-run). `originate generate`. "No account with a wallet on Kintsugi or demo". The legacy mixed-case lockout against a real database. The platform suites. The full Dependency Audit log of PR 2318.

## HARNESS FAULTS (first attempt)
1. `vitest` was called from `services/auth/node_modules/.bin`, but it is hoisted. Fixed by using the root `.bin`.
2. A base suite run gave 4 issuerCert failures because `/usr/bin/openssl` (LibreSSL) cannot make Ed25519 certificates. I put Homebrew OpenSSL 4.1.0 on PATH and re-ran; the clean run is the one recorded. The first run is kept as `g447_suite_base_attempt1_libressl.out`.
3. The first "mixed, one letter" cell upper-cased a trailing digit, so it was not mixed case. I fixed it to pick a letter and re-ran.

## WRITES OUTSIDE THE LANE
- The session scratchpad file `g447_user.txt` (the gh login check).
- The offline `npm ci` runs read the shared `~/.npm/_cacache` and probably updated index entries there (files timestamped 11:58). Other sessions are active, so I cannot attribute every one of the 3877 newer files.
- Nothing else. Both worktrees are clean.

## PROVENANCE
- PR 2317 state, head, body | `_work/g447_pr1.json`, `g447_pr2.json`, `g447_body1.md` | read Tue 8 Dec 2026 00:55:44 UTC and 01:09:12 UTC
- Clone, merge-tree, numstat | `_work/g447_clone.out`, `g447_numstat.txt` | read 2026-12-08
- Suites, tsc, eslint | `_work/g447_suite_{base,head}.out`, `g447_tsc_*`, `g447_eslint_*` | read 2026-12-08
- Mutants | `_work/g447_mutants.out`, `g447_mutants_nearmiss.out` | read 2026-12-08
- Check rows and the Dependency Audit log | `_work/g447_checks_*.json`, `g447_log_depaudit.txt` | read 2026-12-08
- Builder's mail | `/private/tmp/wed_newmail/batch_20261208T004148Z.txt` | read 2026-12-08
- Kam's rulings | cited from the commission, not re-read by me | read 2026-12-08
