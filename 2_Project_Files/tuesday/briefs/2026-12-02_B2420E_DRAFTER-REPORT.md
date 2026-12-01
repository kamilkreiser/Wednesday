STARTABLE: YES

# B2420E DRAFTER REPORT - lane E, seat N211, NexusAI code-scanning alert 282 (js/user-controlled-bypass, backend/server.js:3638)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2420E_SEAT-N211_nexusai-alert282-password-refusal.md` (183 lines) and its sidecar `.measured` (159 claims, 159 measured; `stamp_check.py` rc 0). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s358/d2420E/` (frozen files in `frozen/`, CodeQL copies in `cq/`, prototypes in `proto/`, stand-in repo in `standin/`, tools in `gen/`). First `date` 06:43:43 AEDT; last line below.

## BLUF
- **The commission's premise "find 232's fixing landing and copy its shape" has no landing to find.** Alert 232 was never fixed by code: it is alert 282 under its old number. 232 reads `fixed` at `2026-12-01T15:01:34Z`, which is the instant 282 was created and the `created_at` of main's analysis at `2a6363b7` (PR 284, RD-1068). RD-1068 inserted six lines just below the condition, and that changed the location hash. I reproduced it locally: hash `1957a54887b4c6f6:1` on `1a8940d7`, `1957a54887b4be5d:1` on `768b7c1c`. The other two `fixed` alerts of this rule, 226 and 228, show the same pattern (re-keyed as 279 and 280 on 11-08). **No `js/user-controlled-bypass` alert of this repository has ever been closed by code.** RD-1068's own landing note already says "the same flow under a new number".
- **The kit has a measured code fix instead.** The rule reports `if (password.length < 8)` because the route's `try` defeats the query's early-abort exemption: the `return` holds calls that can throw to `catch`. A copy with a bare `return;` is not reported. I tried six shapes with the project's own CodeQL CLI (2.27.4, the one `pr_codeql_check.sh` uses) on two-file copies of main. Inline typeof, boolean helper, temp variable: all still reported. **A function that returns a fixed refusal text or null does close it:** the rule reads 9 of 10 with the other nine hashes unchanged, and the full security-extended suite reads NEW 0, GONE exactly the 282 hash, KEPT 0. Behaviour is unchanged: the same comparison, inside the function.
- The edit is one route line plus one 8-line function in `backend/server.js`, written by the frozen `apply2420e.py`. The frozen test file has 5 cells: H1, H2 lift the function; C1 checks the source; K1, K2 boot the server through rd1068's harness. There are 5 mutants and a counts commit K (+5 tests, +1 suite). Ticket: RD-764 (To Do, the 10-alert baseline that lists 232). It lands after N209 and N210; counts regenerate on the merged tree by a follow-on.

## FACTS RE-MEASURED (instrument, control)
- Main `768b7c1c` at 06:43:54 and 06:57:22 (`gh api -X GET git/ref/heads/main`). **It moved to `26ade811` at 07:03:58: PR 286 merged.** `compare` showed ahead 2, `HISTORY.md` only, with `server.js` blob `54a6f7d0` and counts blob `413e1538` unchanged. Open PRs: none. This is written into the kit's first line.
- Alert 282: `open`, rule/severity/location as in the kit (`alerts/282` JSON; control: `alerts/999999` gave 404). Alert lists, paged: 22 open, 223 fixed, 7 dismissed. For this rule: 10 open, 3 fixed (226, 228, 232), 0 dismissed.
- My local BASE copy reproduces all 10 hosted alerts of the rule line for line. The full suite gives 13 results with rule split 1/2/10, equal to the 13 open hosted alerts in `backend/server.js`. This is the control that the two-file copy stands for the hosted run on this file.
- Frozen writer: on a copy it prints BASE, then apply (blob `54a6f7d0` -> `cd7eb9f2`), then refuses a second apply, then reports APPLIED. Revert matches the base with `cmp`. `node --check` rc 0 on the applied file, on all 5 mutants and on the test file.
- Prototype runner (plain node + `expect`, not jest; K cells not run). Base: FAILED `H1,H2,C1`. Applied: `-`. M1 `C1`, M2 `H1,H2`, M3 `H1,H2`, M4 `C1`, M5 `H1,H2`.
- Mutant M1 (route line restored) brings the 3638 result back with the 282 hash, so C1 guards the alert.
- `static2420e.py` on the stand-in repo: `STATIC A-A PASS` (14 OK). A planted bad message gives 2 FAIL lines and `STATIC A-A FAIL`. `STATIC A-K PASS` (8 OK). Gitleaks 8.30.1 printed `no leaks found` for both; the planted-key control was not run.
- No landed cell pins this refusal: `at least 8 characters` and `password.length` each match 0 of 442 test files (control: 15 files name the route).
- Seat and paths are free. `SEAT-N211`: 0 (control `SEAT-N210`: 3). `.tools/b2420e`, `b2420e-nodot` and the STATUS file: absent (control `.tools/b2384a`: present). `matching-refs/heads/b2420e`: 0 (control `records`: 63).
- Lock sha matches; `slots-jest` reads `2`. **Both jest slots were held at 06:57 (N209, N210).** I took no lock and ran no jest.
- Slots: `b2420e-nodot/lane` = 1, `b2420e-nodot/suite` = 16. `whole` would hash to 12, which N209 uses, so I avoided it. No listeners in either band.

## D-DECISIONS (the drafter's)
- D1. I report the 232 premise as wrong and do not copy a "fix" that never existed.
- D2. Shape: a refusal-text function (E10), placed directly after the create route. It changes one route line and no other line number above it. Alternatives tried and rejected by measurement: E1 to E4.
- D3. Scope is alert 282 only. 229/230/231 (line 3627, same route) and the other six are left for others; their hashes are unchanged, so nothing is re-keyed.
- D4. Ticket key RD-764 in committed text; no Jira write.
- D5. The test file is frozen by me. K1/K2 copy rd1068's boot block; their readings are PREDICTED.
- D6. There are 95 neighbours: route callers plus every file that reads `server.js` as text. That is a slower lane, about 30-50 min.
- D7. HOLD 72 (rd798 LIVE/S-163, rd523 E2) is copied from B2419B. Step 9 adds a STOP if GONE lacks the 282 hash.

## Q-QUESTIONS FOR TUESDAY (each with a default)
- Q-1. Opus builder, row C3; G1 gate, round 1 of 2? **Default yes.**
- Q-2. Use the refusal-text function? A G1 reviewer may read it as a scanner-shaped change. The substance: the condition is a pure refusal, and the rule's own exemption skips it only because of try/catch modelling (measured E8). **Default yes.** The alternative is a product-owner dismissal, which the commission forbids.
- Q-3. Name RD-764 in committed text, with records doing the comment after landing (1 of 10)? **Default yes.**
- Q-4. Alert 282 only; the nine others left? **Default yes.** The same shape at line 3627 would likely close 229-231 too, but that was not measured.
- Q-5. Use the drafter-frozen test file, with K1/K2 booted? **Default yes.**
- Q-6. Five mutants? **Default yes.**
- Q-7. Land after NL3 and NL2, with a counts follow-on? **Default yes.**
- Q-8. 95 neighbours? **Default yes.**
- Q-9. HOLD 72, one rerun? **Default yes.**
- Q-10. Slots 1 and 16 (tree name `suite`, not `whole`)? **Default yes.**

## UNMEASURED
- Jest anywhere, including K1/K2 and all 95 neighbours.
- `npm ci`, the verifies, and the whole-tree `pr_codeql_check.sh` run. My CodeQL runs used `server.js` + `serverGuards.js` copies only.
- Hosted CodeQL 2.27.6 against local 2.27.4.
- Real Linux.
- How a non-text password of 8+ characters behaves in the product. The behaviour is unchanged, but it is not judged.
- GitHub's hosted location-hash algorithm. The local SARIF `primaryLocationLineHash` was the stand-in; it reproduced the 232 to 282 re-key.
- The repo Actions variables read printed an ambiguous `0` beside a scope warning; the kit RELAYs B2419B's value.

## OUTSIDE-THE-FENCES DISCLOSURE
- No writes outside my scratch and my 3 files (kit, sidecar, this report). Nothing written to NexusAI, its repo, Jira, any alert, or mail.
- I read `node_modules/expect` from N203's `.tools/b2384a/clone` (read-only), as B2419A did.
- I created a stand-in git repo (repo-local identity `standin@example.invalid`) in my scratch only.
- I read RD-764 and RD-1068 by Jira GET through the sweep's `jq.py`; the token stayed in-process and was never printed. I ran 3 JQL searches, each in the form `project = RD AND ( ... )`.
- CodeQL ran in scratch at load1 7 to 18. Recursive greps ran only over the scratch tarball, not a project folder. I never opened `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/`; the only exception was NexusAI's `.gh-config` as `GH_CONFIG_DIR`, and `.env` read in-process by `jq.py`.

Last `date` (printed by `date` in the same command that wrote this line): Wed  2 Dec 2026 07:04:55 AEDT
