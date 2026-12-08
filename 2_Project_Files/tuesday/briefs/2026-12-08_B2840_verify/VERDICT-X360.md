# VERDICT B2840 X360 (G2 code gate, round 1 of 2, Opus; written 23:17 AEDT 2026-12-08)

Head `1ca1dd880a8526a072ec0f90c23123b602b270ee` on `b2821b/x360-authority-text-idna-row`, base main `36cfa7e3cb2cbde91e35959dae5dc8c9e288d62f`.
STATUS last line is `READY B2821B-X360: 1ca1dd880a8526a072ec0f90c23123b602b270ee` (MEASURED). No `2026-12-08_B2821B_X360_ANSWER-*` file exists beside it (ls, MEASURED).
Security-shaped finding: NONE. The authority still refuses every host it refused before, and the src change is text only.

## FOUND
- **F1 Info.** `src/Datasec.Suite.Identity.Entra/IdTokenReader.cs:81` compares the issuer to `options.AuthorityHost.AbsoluteUri + TenantId + "/v2.0"`. The drafter's probe (`gate/idn_probe_out.txt`) shows `AbsoluteUri` keeps the Unicode host for both E25 forms. A sign-in on an authority written in such a form would therefore refuse Microsoft's real `iss`. This fails closed, it was there before this commit, and it is outside the kit. E25's "accepted" holds at construction and token address only, and its summary claims no more than that. `EntraSignIn.cs:117` also sends the Unicode form in the authorize address, and a browser maps it to the same host. For the backlog: say whether such forms should be refused at construction (402's Q1 (b), a product change), or the issuer compared on `IdnHost`. Instrument: `git grep` of `AuthorityHost.` and `AuthorizeAddress.` at head, plus the probe file.
- **F2 Info (the seat disclosed it).** `tests/Datasec.Suite.Identity.Entra.Tests/EntraTests.cs:18`: the class summary says "The options cells E19 and E24 also name Microsoft's sign-in hosts". E25 (`:643`-`:644`) now names them too. Instrument: `git show` at head.
- **F3 Info.** The push run has no CodeQL check run. The check-runs GET on the head lists only linux, rules, windows and secret-scan. CodeQL is Tuesday's to read on the PR.

## Questions
1. **Src change = text only: YES.** The diff of `DeviceCodeOptions.cs` swaps one `///` line for two at `:17`-`:18`. Code lines changed: 0. `:24`-`:44` are byte-equal to base, so `:27` still routes through `EntraOptions`. The text matches the rule: `EntraOptions.cs:45` (default port, `IdnHost.ToLowerInvariant()`), `:63`-`:64` (the list), and `:157`-`:161` (whole-text ordinal compare, or ends in `.test` with a label before it). It uses the words of `:24`-`:25`, plus the IDN/lower-case clause the kit asked for. The seat's documentation build resolved both crefs (STATUS Step 2, RELAYED).
2. **The rows assert what they say, and they can fail: YES.**
   - E25 (`EntraTests.cs:642`-`:652`). It builds the options, then runs three checks:
     - `:649` checks that `AuthorityHost.Host` is not the listed text. This is the control: the row really is a Unicode form.
     - `:650` checks that `AuthorityHost.IdnHost` equals `login.microsoftonline.com`.
     - `:651` checks the same for `TokenAddress.IdnHost`.
   - Product line that reds E25: `EntraOptions.cs:45`. Judge on `Host` and the full-width or `U+3002` host is no longer listed, so the constructor throws. That is mutant mHostNotIdn, red E25 by logic and as measured (`logs/mutants_run.out`: Failed 2, E25 MATCH).
   - E19 `idntrailingdot` (`:582`, `:600`). `login.microsoftonline.us` IS listed (`:64`), so the only thing refusing this row is the trailing dot in `IdnHost` (`login.microsoftonline.us.`, per the probe). Trimming it (mutant mTrailingDotTrimmed) makes the host accepted, and `ThrowsAny<ArgumentException>` (`:605`) reds. It also reds the older `trailingdot` row (Failed 2, E19 MATCH). A `UriFormatException` is not an `ArgumentException`, so a parse failure could not pass this row by accident.
   - Both mutants were undone: sha256 after = before.
   - This matches item 401 (`BACKLOG.md:3165`), item 402 (`:3172`) and the kit's rules 1, 2a and 2b, including Q1 = a and Q2 = a.
3. **OS dependence: no, as measured on both hosted legs.** The rows hang on `Uri` IDNA mapping. The probe measured it on osx-arm64 only.
   - Linux job 147440279956: total 5861, failed 0, succeeded 5857, skipped 4. The Entra test dll passed.
   - Windows job 147440279686: total 5861, failed 0, succeeded 5840, skipped 21. The Entra test dll passed.
   - The skip counts equal base (4 and 21), and succeeded rose by exactly 3 on both legs (base 5858 - 21 = 5837 to 5840; 5858 - 4 = 5854 to 5857). So the three new rows RAN and passed on both OSes (DERIVED from the totals; per-test lines are not in the log).
   - The E25 control (`:649`) would red if a platform normalised `Host` to ASCII. It held on all three platforms.
4. **No landed assertion weakened.** The compare shows +19 -0 in `EntraTests.cs`. The one deleted line in the commit is the old `///` in `DeviceCodeOptions.cs`.
5. **Repository text: clean.** No secrets. The only ids are `Synthetic.Tenant` and `Synthetic.Client`. The Microsoft hosts are public sign-in names already in E19 and E24. No B-number, seat id or person's name appears in the diff or the commit message. Both files have 0 bytes outside printable ASCII (`LC_ALL=C grep -c '[^ -~]'` on `git show <head>:<path>`, 0 and 0, MEASURED). The `\uXXXX` escapes are ASCII.
6. **Hosted proof on this head (GET).**
   - Run 48055630339 (ci, push, attempt 1): completed success.
   - Check runs linux, rules, windows and secret-scan: completed success.
   - Totals from the job logs: linux 5861 and windows 5861 (= `--total 5861`). Rules job 147440279800: `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1169 files)` (= `--rules 1169`). GUARD clean on linux (48 files) and windows (49 files).
   - The compare GET: ahead 1, behind 0, two files M (+2 -1, +19 -0), as Tuesday read. The branch ref by GET = head. Main by GET = `36cfa7e3` (not moved).

## TESTED
Diff and commit message (git show and diff in the seat's clone, read verbs only). Head copies of `EntraOptions.cs` 1-175, `DeviceCodeOptions.cs` 1-45, and `EntraTests.cs` 1-25 and 560-655. The kit, the drafter report, STATUS, BACKLOG 401 and 402, the probe output, the mutants rows file and the run's tail. GET: compare, ref, main, runs by head_sha, check runs, and job logs for linux, windows and rules. A `git grep` of the address uses in src.

## NOT TESTED
No build, test or mutant run by this gate. The mutant results are RELAYED from the seat's log and confirmed by reading the code's logic. The cref resolution is RELAYED. The secret-scan job log was not read (conclusion success only). CodeQL was not available (F3). The per-test names of the new rows are not in the hosted logs (DERIVED from the totals). F1's issuer mismatch is DERIVED from the probe's `AbsoluteUri` and was not run.

## HOW
`git -C <clone> show|diff|log|grep` at the two shas. `gh api -X GET` with `GH_CONFIG_DIR` passed as an env var only. The job logs went to the session scratchpad. Never `cd`. No file under `4_Credentials` or `3_Access_Keys` was opened. One file written: this one.

GATE B2840-X360: GO WITH FINDINGS
