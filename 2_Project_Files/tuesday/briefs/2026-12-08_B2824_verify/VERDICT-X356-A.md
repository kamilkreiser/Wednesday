# VERDICT X356, lane A (B2824, G1 whole-lane reader), Tue 2026-12-08

Head `b1370dbf94c4b47228e4125930607286a46d2a64` on `b2817/x356-phone-link-table`, parent main `f0daf6364d1875f34ad496c4165d104d343b619b`. Reader: claude-opus-5-5, read-only. Lane B's file was not opened.
STATUS last line: `READY B2817A-X356: b1370dbf94c4b47228e4125930607286a46d2a64`, as required.

## FOUND

1. **Minor, PhoneLink.cs:249-262 against design note line 20 (the callback branch order: cookie first, then `error`, then the code). No cell pins the order.** The code checks the key first, which is correct. But swapping in "error first" would leave all 14 cells green: K05 always sends `error: false`, and K07 always sends the right key. Under that mutant, a callback with no phone key and `error=true` would end the link `Declined` rather than `Refused`. Nothing would be redeemed either way, but the end state would be wrong. Instrument: read the code and the cells. Suggested cell: a wrong key with `error: true` must end `Refused`.
2. **Minor, PhoneLink.cs:322-340 against design note line 21 (N from `RandomNumberGenerator.GetInt32(10, 100)`, two decoys). No cell pins that the number or the decoys are random.** The code draws all three from `RandomNumberGenerator`, which is correct. K08 only checks the range, that the three differ, that N appears once, and that every place is hit over 600 draws. So a fixed N (for example `int number = Least;`) or decoys built from N (N+1, N+2) would pass every cell. Decoys built from N would let someone tapping blind at the printer spot N. Instrument: read the code and the cells. Suggested cell: across the 600 draws, more than a handful of distinct N, and decoys that do not follow from N.
3. **Minor, PhoneLink.cs:347-361 and 364-366 against design note line 49 ("the authorization CODE (memory, at most 2 minutes ...)") and the kit's token-custody line.** The code is dropped only lazily. `Tick()` runs only when the link is touched, so after the 2 minutes `_code` stays referenced until the next call on the link, or until the link itself is gone. In behaviour it is still correct: nothing is ever handed over after the deadline (`Pick` returns `Expired`, as K12 shows). But "at most 2 minutes in memory" holds only once L3b's table sweeps or touches its entries. Instrument: read the code. L3b's kit should own a sweep that calls `State` or `End()` on every entry.
4. **Info, PhoneLink.cs:185, 229 and 249 (`CryptographicOperations.FixedTimeEquals`).** Correct, and the same form as the binder's `Find` (PanelPhoneSignIn.cs:247-266 at head). No cell can tell fixed time from ordinal equality, so this rests on reading the code alone. `Find` also keeps the last equal link with no early exit (PhoneLink.cs:183-189), and no cell pins that either.
5. **Info, PhoneLink.cs:176 against PanelPhoneSignIn.cs:250.** `Find` adds an early refusal on length (not 22 characters), which the binder form does not have. Harmless: the length of a link is public. A small divergence from "the binder's form" as the design (line 16) and the kit name it.
6. **Info, PhoneLink.cs:98 against 349.** `ExpiresAt` is taken from `GetUtcNow()` (the wall clock), while expiry itself runs on `GetTimestamp()` (the monotonic clock). Both come from the injected clock and are equal in SignInClock (SignInFakes.cs:221-238), but on a host whose wall clock steps they can drift apart. `ExpiresAt` only reports and decides nothing. L3b should not use it to decide anything.
7. **Info, PhoneLink.cs:229 and 249.** `Encoding.ASCII` turns any character outside ASCII from the caller into `?`. The values held are base64url (state from `Pkce.NewValue`, Pkce.cs:37-40; the key from PhoneLink.cs:210) and never contain `?`, so no false match is possible.

**Q1 (the design against the code).** Everything else matches the design:
- Link: 16 bytes from `RandomNumberGenerator`, base64url, 22 characters (PhoneLink.cs:52, 55, 166). Design line 16.
- Lifetimes: link 5 minutes from its start (:70, 349); callback 10 minutes from the spend (:73, 353), equal to the cookie's Max-Age=600 (design line 19); match 2 minutes from the hold (:76, 266, 357).
- Single spend by `TrySpend` only; `IsLive` and `State` spend nothing (:121, 198-217).
- Key binding: 32 bytes (:58, 210), compared in fixed time (:249); a wrong key ends the link `Refused` (:251), as design line 20 says.
- Number match: N from 10 to 99, two distinct decoys, N at a random place (:322-340). The decoys fill the other places in place order, which gives the same distribution as "a CSPRNG order".
- ONE pick, exactly "0", "1" or "2" (:317); a wrong pick ends `Mismatch` and drops the code (:296, 364-370); the right pick hands the code over once (:290-292). Design line 23.
- `ToString` is fixed (:314). No log call and no exception text carries a value; the only throws are `ArgumentNullException` from parameter names (:165, 175, 200).

**Q2 (cells and mutants).** 11 facts, plus theories of 4, 3 and 10 rows, make 28 cases: Server 1121 + 28 = 1149.
- Every one of the 14 cells has assertions that a plausible fault turns red: K06 if `HoldsState` ignores the state, K07 if `error` is ignored, K09 if the state stays Matching, K13 if `AwayLife` is changed, K14 if `ToString` echoes a value or `End` keeps the code.
- By the code's logic, all 9 mutants red exactly the cells the kit names. Each one's needle occurs once in the frozen file (counted by program).
  - mLinkShort: 16 characters fail the K01 pattern, and K02's `Find` length check fails.
  - mFindPrefix: K02's changed-last-character row matches.
  - mLifeLong: K03's `ExpiresAt` check fails.
  - mSpendTwice: K04's second spend returns true.
  - mKeyIgnored: K05 rows empty, other and cut fail (3); the "none" row stays green because the null check stays.
  - mNumberFirst: K08's places stay at 0, and `MatchingAt` throws in all 10 K11 rows (11).
  - mRetry: a wrong pick returns Matching, failing K10 and all 10 K11 rows (11).
  - mPickLoose: `int.TryParse` with Integer style accepts "00", " 0", "1 " and "+2" (4), but not the Arabic-Indic digit.
  - mNoMatchDeadline: K12's late pick is still Matching.
- This agrees with the seat's failure counts: 2, 1, 1, 1, 3, 11, 11, 4, 1.
- Properties the design states that no cell pins: findings 1, 2 and 4, plus concurrency (the `_sync` lock, PhoneLink.cs:78, and every member takes it; no cell runs two threads).

**Q3 (scope).**
- Changed files: exactly the 2 owned paths, both `A`, by `git diff --name-status` and by the GitHub compare (ahead 1, behind 0).
- Blob sha256 equals the kit's S6 for both (74c5c7ed...3f21 and 143d340a...28d1); git blobs 1dafcc49 and 99126e09 equal the compare.
- No match on added lines or the commit message for B-numbers, X-seat ids, C-numbers, person or agent names, `ghp_`, `secret`, `password`, JWT, PEM, AWS key shapes or email addresses. 0 bytes outside printable ASCII.
- The test literals are synthetic (`SYNTHETICstate...`, `SYNTHETICcode...`).
- Public surface: every type and member is `internal`, apart from the `ToString` override. The tests reach it through the existing `InternalsVisibleTo` (Datasec.Suite.Server.csproj:24). Nothing beyond what L3b needs.

**Q4 (hosted proof, read by GET).**
- Run 48023362968 on the head: 4 check runs (secret-scan, rules, windows, linux), all completed success, all with head_sha b1370dbf.
- linux: total 5851, succeeded 5847, skipped 4, failed 0, 0 Warning(s), GUARD clean (48), oxpd1 edition (46).
- windows: total 5851, succeeded 5830, skipped 21, failed 0, GUARD clean (49), oxpd1 edition (47).
- rules: Ran 162, floor 162, `RULES: clean (1169 files)`.
- secret-scan: "no leaks found" 3 times, plus the planted controls (1, and 25 of 25 found); 524 commits scanned.
- Base f0daf636 (jobs 147304882085 and 147304882429): total 5823 and `RULES: clean (1167 files)`. So +28 and +2, which confirms the DERIVED values in S2.
- Server 1121 -> 1149: the hosted logs print no per-assembly count (only "passed"), so this rests on the seat's local runs.
- No PR exists (GET of pulls by head: 0). main is still f0daf636.

## TESTED
- Read whole: the kit, design note sections 1.1, 1.2, 3 and 6, the X356 STATUS, both added files at head, the frozen mutants and the owned list.
- Read in part: PanelPhoneSignIn.cs:244-268, SignInFakes.cs:212-242, Pkce.cs:37-43.
- By GET: branch, main, compare, the check runs of head and base, and the job logs of linux, windows, rules and secret-scan (head) and linux and rules (base).
- Needle counts for the 9 mutants.
- sha256 of the head blobs against S6.
- grep of added lines and the commit message.

## NOT TESTED
- No build, no test and no mutant run (forbidden): the mutant outcomes are reasoned from the code.
- CodeQL on head (it ran on base only).
- The per-assembly Server count on the hosted runners.
- Concurrency under real threads.
- The seat's local logs in `<lane>/logs` (not opened).

## HOW
- `gh api -X GET` with the project's GH_CONFIG_DIR, as an env var only.
- Read-only `git show`, `diff`, `grep`, `log` and `ls-tree` in the seat's clone.
- `shasum`, `python3 -I` (needle counts), `grep` and `sed`.
- Job logs went to the session scratchpad only.

GATE B2824-X356-A: GO WITH FINDINGS
