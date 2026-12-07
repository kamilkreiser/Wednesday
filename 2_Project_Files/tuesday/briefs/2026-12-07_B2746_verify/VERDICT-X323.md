VERDICT: GO WITH FINDINGS

# G1 SECURITY gate, new round: seat X323 (B2745A), datasecau/OXPd_2
Gate B2746, read-only reviewer, 2026-12-07. Range `e55841fad2769d1b97d2edaef437789b83c6b51c..b2a01b2a7cd6593464c6bada1e46da3c165f11e1` (one commit, `rev-list --count` 1, `merge-base --is-ancestor` rc 0). BASE = main `b64af75fa9659607a5af1d027868810cb6ae1188`. `PPS` = `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs` at b2a01b2a; `PR` = `src/Datasec.Suite.Server/Panel/PanelRoutes.cs`; `SH` = `src/Datasec.Suite.Server/ServerHost.cs`; `CT` = `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs`. Instrument for every finding: reading the code (`git show`, `git diff`, `git grep`) in the lane clone, unless named otherwise.

Read whole: the commission; kit B2745A; STATUS B2745A_X323 and ANSWER-1; VERDICT-X322; the diff e55841fa..b2a01b2a (9 files, +132 -84); the diff main..b2a01b2a for the five restored paths and `SH`.

## Q1 `POST /panel/entry` is main, byte for byte
- `git diff --quiet BASE b2a01b2a --` the five restored paths (`PR`, `Panel/PanelDevices.cs`, `PanelEntryPageCellTests.cs`, `SignInAgainPageCellTests.cs`, `SignInOnOpenCellTests.cs`): rc 0. Control: the same over HEAD1 rc 1. HOLDS.
- `SH` main..head: the existing `MapPost(PanelRoutes.EntryPath, PanelRoutes.EntryAsync)` (`SH:201`) untouched; added only the phone singleton (`SH:106`), the new phone entry (`SH:202`) and the three phone GETs (`SH:206-208`, X319's, unchanged this round). No middleware, filter or other route changed. The other 12 main..head rows are X319/X322 code (Entra device code, Hub page/QR/strings, tests), none on the existing entry's path; `HubStrings` main..head adds enum members and texts only, no existing text changed (so SignInAgain's page is main's). HOLDS.

## Q2 `POST /panel/entry/phone`
- `PPS:403-432`. Order: not HTTPS 403 no body (`PPS:405-409`), not a form 415 General, `ReadFormAsync` null 413 General, then the start condition (`PPS:421-426`), else 400 SignInAgain (`PPS:431`). Instrument: `diff` of `PR` main lines 70-98 against `PPS:405-429` with the `PanelRoutes.` qualifier stripped: the only differences are the brace alignment and the start call. So HTTPS, form, size and proof checks are word for word (D2's `PanelRoutes.One` qualifier only). HOLDS.
- Refusals: no `panelkey` (`ProvesDevice` null), wrong key, unknown device (`TryGet` false), non-empty token (first clause false) all fall to `PPS:431` 400 SignInAgain before `StartAsync`, so no window take, no binder, no Entra call, no redirect flow. C13 asserts 400, SignInAgain text, no Set-Cookie, Entra starts 0, phone 0, redirect flow 0 (`CT` C13). A device with no `PanelKeySha256` cannot prove and is 400. HOLDS.
- `StartAsync` (`PPS:439-472`): body unchanged against HEAD1 (only its summary line changed in the range): resume first, then X322's `StartTable` window (6 / 60 s, 429 TryLater), then start. HOLDS.

## Q3 Phone page / QR without a binder
The range changes no page/QR/script code. `PageAsync` looks up by `BinderOf(context)` (`PPS:484`); `QrAsync` needs HTTPS and `QrAddress(BinderOf(...))` else 404 (`PPS:513-519`). The new entry sets the binder only through `StartAsync` after proof, or resumes only with a live binder of the same device. No route reachable without a binder from this entry. HOLDS (C04, C07 cover page/QR, relayed green).

## Q4 `UserSignIn` left
`git grep -i -c -E '[^e]UserSignIn' b2a01b2a -- src tests`: nothing, rc 1. Control over HEAD1: 8 files (1+9+1+4+1+6+1+1 = 24 lines). Wider: `git grep -i -n UserSignIn` at head minus `DeviceCodeUserSignIn` lines: nothing; `git grep -i -c PanelUserSignIn` at head over the whole tree: rc 1. The enum, the property and the configuration key are gone (`PanelDevices.cs` = main). HOLDS.

## Q5 Nothing public, nothing else changed
`git diff --name-status --no-renames e55841fa b2a01b2a`: exactly the 9 rows of the kit, all M. `/usr/bin/grep -i -E '^\+.*\b(public|internal)\b'` over the diff: 5 hits = `internal const EntryPath`, `internal static EntryAsync`, and three `public` test methods (C02, C03, C13). No public product member, no setting (one removed), no package. README: the existing entry's row, the sign-in-on-open bullet and the device table back to main's text, one new route row, the phone paragraph rewritten. main..head 17 rows. HOLDS.

## Q6 Cells and M4
Relayed from STATUS (logs not re-run): red on HEAD1 with the cell file compiling (`x323-red1-build.log` 0 errors), so every red is at run time: C02 `Expected: Found Actual: SeeOther`; C03 `Expected: ["POST"] Actual: []`; C12 `Expected: SeeOther Actual: NotFound` (its helper's path unmapped on HEAD1); C13 four rows `Expected: BadRequest Actual: NotFound`. Green `Total: 818, Failed: 0`; named C01/C02/C03/C12/C13 9 of 9; restored classes 44 of 44. M4 (`ProvesDevice(...)` to `true` in the new `EntryAsync`): Server `Failed 2`, red C13 no-panelkey and wrong-panelkey, MATCH, undone equal. Code reading agrees: under M4 unknown-device and token still refuse by the other clauses. C12's added lines (`CT` C12, `ExistingEntryAsync` 302 after the phone 429) show the windows counted apart.

## Q7 Hosted
`gh api` GET `commits/b2a01b2a.../check-runs?filter=all`: `total_count` 12, all `completed success`: push run 47761223035 (linux, windows, rules, secret-scan), pull_request run 47761230731 (linux 06:13:26Z, windows, rules, secret-scan), dynamic 47761223957 (Analyze actions, csharp, python), CodeQL. `actions/runs?head_sha`: 3 runs, each `completed success`, attempt 1. Branch ref GET = b2a01b2a; main GET = b64af75f; compare main...b2a01b2a `ahead 3 behind 0`. Totals 5406 RELAYED from the seat's job logs. hosted3.py `FAIL 1 (a job name twice)` is the tool's two-suite case, not a failed job (agrees with ANSWER-1).

## Findings
- **Critical:** none. **Major:** none.
- **Minor-A (carried from X322, `PPS:447`):** caller = connection remote IP; behind one relay every printer shares one phone window, so one panel-key holder can hold the phone path at 429 for the fleet behind it. Unchanged by this round; still owed a named line in the lane plan.
- **Info-1 (coverage, `PPS:405-419`):** the new entry's 403 / 415 / 413 branches are proved by reading and the word-for-word diff only; no cell posts plain HTTP, a non-form or an oversized body to `/panel/entry/phone`.
- **Info-2 (coverage, M4):** M4 shows run-time power for the panel-key clause only; the token and unknown-device rows of C13 have no mutant (their red on HEAD1 is route-unmapped 404, not the condition).
- **Info-3 (design, `SH:201-202`):** a holder of a device's panel key can choose either sign-in by URL. Same proof gates both; no new exposure against HEAD1 (where phone was the default). The button target string carries the panel key as before.
- **Info-4 (tool):** hosted3.py two-suite case owed a fix (STATUS FOR TUESDAY); pull request 223's text still describes the old design.

## TESTED (by this gate)
- Clone HEAD = b2a01b2a, porcelain 0 lines; range 1 commit, ancestor rc 0.
- Name-status e55841fa..b2a01b2a (9 rows, M) and main..b2a01b2a (17 rows); five-path `diff --quiet` against main rc 0, control over HEAD1 rc 1.
- Word-for-word `diff` of main's entry checks against `PPS:405-429`.
- `git grep` `[^e]UserSignIn` (rc 1; control HEAD1 8 files, 24 lines), `PanelUserSignIn` rc 1.
- public/internal grep over the range diff; main..head diffs of `SH`, `HubPaths`, `HubStrings`, `DeviceCodeSignIn.cs`.
- `gh api` GET: check-runs (12 success), runs by head_sha (3 success, attempt 1), branch ref, main, compare.

## NOT TESTED
- No build, test run, mutant or hosted re-run by this gate (read-only); red/green/M4/5406 RELAYED from STATUS.
- Seat log files not opened; the restored-files control's 500 (STATUS D5) not investigated.
- Relay behaviour (Minor-A), M577, Entra, browser, the second home-screen button: UNMEASURED, outside the frame.
