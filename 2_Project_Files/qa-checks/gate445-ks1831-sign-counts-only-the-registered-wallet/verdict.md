PR 2315: GO WITH NOTES (at head b11297a4125491f5d556ba5052a365aed7f2a072; tier 1)

Gate 445 (tier 1, claude-opus-5-5). Findings only: I fixed, pushed, commented, mailed, merged and deployed nothing. GitHub GET only, as `kksecura`. Head and develop did not move from the pins. Host: macOS 27.2.1, zsh, host node v26.8.1 / npm 11.19.0. **Every count below ran on node v24.23.0** (the seats' binary, by path). Its tarball sha256 `fceeebf5…57c6` equals nodejs.org SHASUMS256 (one GET), and the binary equals the tarball's `bin/node` (sha `894ae018…`). Docker: `docker info` rc 0 at start and end, first line `Client:`. I ran no container.

**Pins**: `Mon  7 Dec 2026 21:50:16 UTC` and `Mon  7 Dec 2026 22:07:38 UTC`. Both reads: open, not merged, not draft, mergeable true, `unstable`, 1 commit, 10 files, +535 -18, head as on line 1, base = develop = `45e0ad4bbd5d92b739b74ff514c898815a56052b`. Body: 8047 chars / 8050 bytes. `cmp` with the seat's `pr_body.md` rc 0 at both reads; pin1 against pin2 rc 0. Check rows: 16 at the first read, **20 at the second** (the image build went green; Akto, k6 and Playwright arrived red, see ANY RED CHECK).

**BLUF**
- **No signature counts outside the rule.** I ran 90 cells of my own over the real router and the real shared verifier. Signatures came from the EMURGO message-signing lib, keys and addresses from CSL; noble and the PR helper were not used. **0 violations at head**: 72 successes at base become 13 at head. Each of the 13 is a genuine signature, over the issued message, by the caller's registered key.
- The binding rests only on `users.wallet_address`, read by the caller's id. The body address, the JWT claim, a header, the COSE address header and the request-time address are all ignored (MEASURED). I made 6 mutants of my own: my harness kills 5, the PR's cells kill 5. The one survivor, timing-safe → `equals`, is invisible by nature. The KAT is real: CSL reproduces all 3 vectors without noble.
- Findings: 0 Major, 1 Medium (unreproduced figures), 3 Low (body), 9 Notes. Every red check fails identically on PR 2312's head, or on PRs 2312 and 1965.

## ANY SIGNATURE THAT COUNTS OUTSIDE THE RULE
**None found.** Code read line by line: `documents.ts:1443-1472`, `documentRepo.ts:1231-1251`, `walletKeyBinding.ts`, and shared `wallet.ts:271-420`. The key that is hashed and bound (`extractPublicKeyFromCOSEKey(key)`) is the same call, on the same input, as the key the verifier checks with. The payload must equal `signingMessageOf(storedRequest)`, rebuilt from the server's own record. Measured at head (`_work/gate445_table_head.json`; harness `_work/gate445_scripts/gate445-harness.test.ts`, rc 0):
- **(a)** Every key/sig/key-field mix with an intruder is refused (7 cells). So is a body/JWT/header/COSE/request address naming the intruder, a 33-byte key, and a raw non-COSE key.
- **(b)** Refused: the raw hash, the base-era message, a trailing newline, CRLF, hex of the message, another document's message, another nonce's message, a detached payload, a non-empty external_aad, and flipped signature bytes.
- **(c)** A second submit of a spent nonce is refused. So is an old signature on a new nonce, U2's nonce spent by U1, a pre-deploy request without `userId` (`SIGNING_REQUEST_NOT_YOURS`), and an expired request.
- **(d)** Refused (`WALLET_NOT_REGISTERED`): a network/prefix mismatch (4 cells), types 1, 3, 5, 7 and 15, type 7 carrying a key hash, Byron, mixed case, non-zero padding, a bech32m checksum, 30, 58 and 28 bytes, a trailing space, the hex form, and 2000 characters.
- **(e)** Another user's wallet is refused. The users query parameter was the caller's id in every cell. A connector principal is refused.
- **(f)** A non-string signature or key answers 400 and writes nothing. 2 MB answers 413.

READ ONLY: the users read has no tenant term (`WHERE id = $caller::uuid`). Whether row-level security on `users` hides a super-admin's own row under X-Tenant-Override is NOT TESTED (no Postgres); it could only refuse, never admit. The signing-request store is a per-process `Map` (`documentRepo.ts:131`), unchanged by the PR. A nonce issued by one instance is "Invalid or expired" at another (fails closed). The replica count is not established. Registration: `/link` stores any string (`auth/src/routes/wallet.ts:137-138,496`). It cannot let a user sign with another person's key, because `/sign` hashes the presented key against the registered credential. I judge nothing about registration.

## THE ORDER OF REFUSALS
MEASURED (6 cells): at a revoked document, head answers `WALLET_NOT_REGISTERED`, `INVALID_WALLET_SIGNATURE` or `Invalid signature` before `revoked`. A genuine registered signature still gets the revoked refusal. 0 writes either side.
- **Leak:** none new. Revocation is now learned only after a passing genuine signature (base: any string over 50 characters learned it). The wallet refusal describes only the caller's own account.
- **Callers:** the revoked text is read only by the route, the revoked test (whose cell uses a genuine signature and passes) and one cheat-sheet HTML (grep, 3 hits).
- **Audit:** **no refusal is logged, at base or head** (logger calls across 90 cells: the seed line only).
- **Recommendation: KEEP.** It discloses less, breaks no caller found, and writes nothing. The cost is UX only: a user with no wallet is told to register before learning the document is revoked. If the owner prefers honesty over minimal disclosure, put the revoked refusal first as a one-line move; nothing I measured depends on the order.

## WHO CAN NO LONGER SIGN
Frame: `grep -rn -I` over the whole head tree (node_modules, dist and .git excluded) for `mock_signature_` (8 hits) and for `sign/request` or a `/sign` path end (88 hits). stderr was empty both times. Positive control: the known hit `happy-path-wallet.spec.ts:148`. Callers of `/api/documents/:id/sign`:
- `frontend/issuer/src/components/DocumentDetail.tsx:255` (the issuer UI) sends no nonce and no key, over a JSON payload. It gets 400 (validator) at base and at head, so it was already broken (PR 2).
- `tests/e2e/tests/recruitment/happy-path-wallet.spec.ts:148`, test holder token, sends a 47-character `mock_signature_…` (`recruitment-helpers.ts:292`). Base 200; **head 400 "Invalid signature"**. No workflow runs the `recruitment` project: `deploy-demo.yml:595` runs `--project=api` (`*.api.spec.ts`) only.
- `tests/e2e/tests/documents.api.spec.ts:133,150` sends no nonce: 400 both sides (unchanged).
- The gateway `verification.ts:1041-1042` is a pre-guard only. The gateway mock at `index.ts:914` is `/api/auth/wallet/authenticate`, not `/sign`. The ks1868 originate test passes at head.
- Connector principals: no in-repo client signs as one.
- Wallets that sign with `hashed=true`, a base address's stake key, and hex-stored addresses are refused (MEASURED).

The `tests/e2e-v2` copy of documents.api.spec has no `/sign` caller (grep: 1 file, certify only). **Could not search:** running boxes, any database (who holds a wallet, in which format), Platform S, other repositories, and paths built at runtime.

## THE HOOK
"13/16 legs ran, 3 SKIPPED … This is NOT a pass." From `preflight.sh:11,14,32`: leg 3 checks spec-auth conformance (KS-375), leg 4 path resolvability (KS-473), leg 8 served-spec consistency (KS-656). `originate.openapi.ts` publishes **no** `/sign` or `/sign/request` path (`path:` 53 entries; only `sign-cert` and `sign-wallet`), and the PR touches no spec. So the skipped legs cover nothing this PR changes. The body never mentions the hook: `hook|preflight|pre-push|legs` 0 hits, control `Schemathesis` 1. That silence reads as a pass (gate445-2315-2).

## NOT RUN BY ANYONE
- **I ran:** clone and pins. Diff shape. 90 cells at base and head and on 6 mutants. The KAT with CSL plus a broken copy. Noble parked. The new file at base. The suites in G8. eslint and tsc with a control. The CI log comparisons.
- **Nobody ran:** a real Postgres (the users query, row-level security, the write), the originate image from its own lock (CI's image build is green; which services it built was not established), a multi-instance nonce, Schemathesis, Akto, Playwright or k6 locally, hook legs 3, 4 and 8, the issuer-screen flow, and Platform S.

## ANY RED CHECK
- **Dependency Audit**: failure at step `Audit-contract suites`, `Cannot find package 'semver'` (2 hits). It is identical on PRs 2312 and 1965: vulnerabilities `{low 6, moderate 8, high 0, critical 0}`, and the gate says "OK — no advisories outside the triaged baseline". `noble` 0 hits in all three logs (control `audit` 56). The audit proper RAN, over `Blockchain/Dev`'s root lock (`security-scan.yml`, working-directory). That lock holds noble 1.8.0 already at base. **originate's standalone lock is not audited by this job.**
- **Code Security Gates**: failure at `All shell test suites`. This PR's 6 FAILED suites are a subset of PR 2312's 7 and of PR 1965's 7. None is originate's.
- **Akto, k6, Playwright**: failure in the same steps as PR 2312's jobs (Akto boot/enforce; k6 enforce, "k6 was NOT started" 1 hit each; Playwright `Quality gate — static`, no results uploaded). None ran a `/sign` (0 hits).
- **Not caused by this PR.**

## FOUND (ranked)
- **gate445-2315-1, Medium, unreproduced figures.** Body line 58 says the issuer ran "41 suites". My run has 10 files, 235/235 (the tests match). Lines 60 to 62 give the seats' figures (288/136/72→4, 700/1900, five mutants). I did not re-run those; my own 90-cell table and 6 mutants agree in direction. READ ONLY. Not blocking: every claim they carry I measured independently. Smallest change: say "10 test files".
- **gate445-2315-2, Low, body silent on hook legs 3, 4 and 8.** Smallest change: one NOT-run line saying the hook skipped legs 3, 4 and 8 (stack down) and says it is not a pass. READ ONLY. Not blocking: the legs cover nothing this PR changes.
- **gate445-2315-3, Low.** Body line 26 says "noble/hashes (npm scope sign)"; the scope is `noble`. Smallest change: fix the word.
- **gate445-2315-4, Low.** Body line 38 says "all 36 answer … Invalid signature". That holds only for a mock value of 50 characters or fewer. `mock_signature_`+60 answers `INVALID_WALLET_SIGNATURE` (MEASURED; the PR's own cell asserts it). Smallest change: "(a short mock value; a longer one answers INVALID_WALLET_SIGNATURE)".
- **Notes** (none blocks):
  - N1. On node 26, 9 of 23 KS-1831 cells fail: shared `cbor.encode` returns 1 byte, so every genuine signature is refused. This fails closed. The image pins `node:24-alpine`, but a base bump to 26 would stop all signing.
  - N2. My m1 (drop the nonce line) is killed by the PR's cells only through the literal-message cell. My m5 (bind to the body address) is killed only incidentally. My harness kills both directly. m4 is invisible.
  - N3. A nonce refused once is still spendable by the same user for 5 minutes.
  - N4. The hashed payload, the stake key of a base address, and network nibbles 2 to 15 with an `addr` prefix (accepted): limits not named in the body.
  - N5. ks860's only offender is the revoked test this PR edits (line 49; line 44 at base). It is a one-line fix.
  - N6. The Lockfiles path-skip twin also ran, printing "No package files changed" (pre-existing). The real clean-room job runs `npm ci --dry-run` over every standalone lock on Node 24: it proves the originate lock resolves, not that the image installs it.
  - N7. No refusal is logged.
  - N8. Registration accepts any string, and a hex-form address cannot sign.
  - N9. A signature made while revoked counts if the document is un-revoked within 5 minutes.

## TESTED / HOW (instrument, rc)
- **G0**: `diff --numstat` against `pulls/2315/files`: rc 0. Perturbed control: rc 1. 1 commit, parent = base. No migration, workflow, compose, Dockerfile or spec change.
- **G1/G2/G5**: harness rc 0 at base and head. My view script (`gate445_show.js`) found 0 violations and 68 cells differing. Non-string signature: base 500 → head 400 `Invalid signature` (4 cells). Every string refused at base is still refused at head with the same answer (50-char, empty, null: identical).
- **G4**: `"@noble/hashes": "1.8.0"` exact. The originate lock diff adds only `node_modules/@noble/hashes` (+ the dependency line); no install script, no dependencies. The root lock changes by 1 line. Only `blake2b` imports, dkLen 28, no key. The native `blake2` is not imported on this path. KAT: CSL gives EQUAL ×3, and the broken copy turns 1 cell red. Noble parked: the suite fails (rc 1, "Cannot find module"), never skips; the cell itself fails by import, not by its body. Red at base: 15/18 and the suite loads. Short check at `:1445`. node 24.
- **G6**: 6 mutants, each restored with a sha256-equal file. PR cells red: m1 1, m2 13, m3 1, m4 0, m5 1, m6 1. My harness sees m1, m2, m3, m5 and m6. Revoked test: 6 `expect(` lines, identical text and order (diff rc 0), 0 removed.
- **G7**: closing keyword regex 0 hits, control 1. All four headings are present. The CSL/base-figure note sits under "Notes on the evidence" and has no heading of its own.
- **G8** (node 24, `uptime` load1 ≤ 6.04):
  - originate head: 256 suites, 3940/3940, rc 0. Base: 255, 3922/3922, rc 0.
  - shared head 1746/1747, base 1746/1747. The single red is ks860 (KS-2433), present at base.
  - issuer head: 10 files, 235/235, rc 0.
  - eslint: 0 errors, 3 warnings, rc 0, identical at base.
  - tsc `tsconfig.json` and `tsconfig.test.json`: rc 0 and 0. Control rc 2.

## NOT TESTED
The image build from originate's own lock; Postgres and row-level security on `users`; multi-instance; and the hook legs.

## WHAT A DOCKER DAEMON WOULD HAVE ADDED
The originate image built from its own lock (noble installed under `npm ci --omit=dev`). A real Postgres for the users query and its row-level security. The stack for hook legs 3, 4 and 8. All NOT TESTED.

## Harness faults (first attempt) and writes outside the lane
1. ts-jest TS6133 on an unused variable.
2. m2 and m3 did not compile (unused imports); fixed with `void`.
3. CSL `from_bech32` refused `addr_vk`; I switched to the `bech32` package.
4. shared/issuer first run: Dev-root guards rely on the working directory, and issuer had no own deps. Fixed with `npm --prefix` and an offline `npm ci` from the cache (lock-verified).
5. One grep sent stderr to /dev/null; it was re-run with stderr kept.

Also: a jest pattern `ks1831` matched my lane path, so a whole-suite run happened (counted as G8 head). Writes outside the lane: none. Scratch went only to the session scratchpad (one tar stderr file).

## PROVENANCE
- pins, body, checks | `_work/gate445_pin{1,2}_*.json` | read Mon 7 Dec 2026 21:50:16 / 22:07:38 UTC
- G1 table | `_work/gate445_table_{head,base}.json`, `_work/gate445_table_view.txt` | read 22:0x UTC 7 Dec
- mutants | `_work/gate445_mutants*.log`, `gate445_table_mut_*.json` | read 7 Dec UTC
- KAT, noble, red at base | `_work/gate445_kat_csl.log`, `_work/gate445_g4.log` | read 7 Dec UTC
- suites | `_work/gate445_{head,base}_{originate,shared,issuer}*.log` | read 22:03 to 22:05 UTC 7 Dec
- CI | `_work/gate445_ci*.log`, `gate445_ci_job_*.log` | read 22:05 to 22:08 UTC 7 Dec
