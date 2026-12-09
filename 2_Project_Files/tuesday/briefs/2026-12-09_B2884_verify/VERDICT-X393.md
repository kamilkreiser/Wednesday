# VERDICT B2884 / X393: G1 gate (sign-in security surface, tests only), round 1 of 2

Head `7126591640666ed52e14cd0baf95110b76c6dda6` on `b2882a/x393-issuer-compared-as-received`; main `bc33a0fb5c27ff5744dc1c5ca3d07c7fcd708ab1`. Read only: no build, no test run, no fetch, no push, no comment, no message.
`ET` = `tests/Datasec.Suite.Identity.Entra.Tests`, `EN` = `src/Datasec.Suite.Identity.Entra`.

## FOUND

- **F1 INFO (premise strength, `ET/EntraTests.cs:~719-723`).** The `upper` premise assert (`OrdinalIgnoreCase` equality) is true by construction of `given`, so it adds little; the real proof that the refusal comes from `EN/IdTokenReader.cs:81` is the mutants (each flips exactly the rows it should). Not a defect.
- **F2 INFO (named limits, kit Stamp S1 item 11).** Not pinned: trailing slash, surrounding white space, percent-encoded host in the issuer. Declared by the kit; `:81` is an ordinal whole-string compare so each is refused by construction (reasoned, not run).
- **F3 INFO (cosmetic).** `Synthetic.Tenant` is all digits (`EntraFakes.cs:24`), so `upper` changes only scheme, host and `/v2.0`. The tenant part of the case-fold is therefore not exercised. No product consequence (tenant is parsed as a Guid and compared separately).

No Blocker. No Major. No Minor.

## QUESTIONS ANSWERED

**(1) Does E29 close gate B2880 F1?** Yes. Mutant logs read whole (`logs/mt-*.log`, `mutants.out`, `mb-*.log`):
- mIssuerIgnoreCase: Total 151, Failed 2. Both E29 rows `form: "upper"` (authority `login.example.test` and the full-width microsoftonline row) fail with `Assert.Throws() Failure: No exception was thrown` at `EntraTests.cs(725)`, which is the `Assert.Throws` line (read at the head, :725). Build 0 warnings, 0 errors.
- mIssuerMapped: Total 151, Failed 2. Both `form: "fullwidth"` rows, same assertion, same line. Build 0 warnings, 0 errors.
- No time-out, load or compile error; no other `[FAIL]` line. `mutants.out`: 2 of 2 MATCH, undone equal True; `IdTokenReader.cs` sha restored (dd80422e...).
- Hosted and local base totals agree (151 = 147 + 4).

**(2) Can E29 pass for the wrong reason?** No.
- Control: `claims["iss"] = expected` then `Assert.Equal(ObjectId, Read(...).ObjectId)` runs before the refusal on every row, so the expected issuer reads (the base run is green on all 4 rows; the mutant runs reach :725, so everything before it, including the control and premise asserts, passed).
- `Assert.NotEqual(expected, given)` and the `sameButForm` premise are green on all rows (same reasoning).
- Earlier checks (`:60-80`: audience, tenant Guid) read `aud` and `tid`, which are unchanged between the control and the refused read; only `iss` changes. The only difference between a green control and the refusal is `iss`, and the two mutants that touch only `:81` turn the refusal into a pass, so the refusal comes from `:81`.

**(3) Any existing cell changed, skipped or no longer reaching its check?** No. The diff is the `:18` doc word (E26 to E28 becomes E26 to E29), one blank line before E26's summary, and the new E29. E06, E19, E24-E28, DeviceCode U04, Server S28 and the phone cells are byte-untouched (`git diff` read whole; only 1 file changed). `EN` untouched (0 lines in `git diff --stat -- src`). Hosted succeeded rose by exactly 4 per OS, skipped unchanged (4 and 21), so nothing was skipped.

**(4) Hosted proof by GET** (run 48192007123, event push, head_sha = the head, attempt 1, success; jobs linux 147922004695, windows 147922004571, secret-scan 147922004109, rules 147922004708, all success, attempt 1). Job logs by `gh api -X GET --allow-escape-sequences`:
- linux: `total: 5949` x2, `succeeded: 5945`, `skipped: 4`, `failed: 0`, 0 Warning(s), 0 Error(s), `GUARD: clean (48 files)`, oxpd1 `(46 files)`.
- windows: `total: 5949` x2, `succeeded: 5928`, `skipped: 21`, `failed: 0`, 0 Warning(s), 0 Error(s), `GUARD: clean (49 files)`, oxpd1 `(47 files)`.
- rules: `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1172 files)`.
- secret-scan: `no leaks found` x3.
- Current state by GET: compare main...head merge base bc33a0fb, ahead 1, behind 0, one file `EntraTests.cs` +30 -1; main still bc33a0fb; branch ref = head; 0 open PRs.

**(5) Non-ASCII, secrets, names.** Non-ASCII in added lines: 0; in the commit message and author: 0; `git diff --check` clean. Unicode hosts are `\uFFxx` escapes. A grep of the added lines for B-numbers, `x39`, seat, tuesday, kam, `ghp_`, secret, password found nothing (the grep ran in the same command as a failed `git show`, but the diff grep itself printed no line; the diff-only non-ASCII counts are separate and 0). The real host `login.microsoftonline.com` appears only as a constant in a cell that sends nothing; the file's doc at `:18-19` declares that. Commit message is the subject plus one body line, no attribution trailer, author identity at datasec.com.au.

**(6) Is PRIOR WORK true?** Yes. `git grep E29_` at main bc33a0fb over `ET`: empty (rc 1); control `E28_`: 1. 0 open PRs by GET. The kit's Stamp S2 (main = bc33a0fb with X391's tree; total 5945, rules 1172) matches what the hosted run read (5949 = 5945 + 4; 1172). Stamp: the kit's claims (diff shape `30 1`, `:18`, E29 28 lines) match the diff.

## TESTED
- Diff whole; kit whole; STATUS whole; B2880 F1 whole; `IdTokenReader.cs` :40-100 and `EntraOptions.cs` :25-60 at the head; `EntraFakes.cs` tenant constant.
- Mutant logs (`mt-`, `mb-`, `mutants.out`) whole.
- Hosted run, jobs and four job logs by GET; compare, main ref, branch ref and open PRs by GET.
- Non-ASCII, whitespace and name greps on the diff and the message; PRIOR WORK grep at main.

## NOT TESTED
- No build or test run by me: the mutant outcomes are read from the seat's logs, not re-executed.
- CodeQL (no check run on a branch push).
- The seat's local gitleaks/words controls (relied on the hosted secret-scan).
- Issuer shapes outside the frame (F2).

## HOW
Read-only git verbs on the named clone with absolute paths; `gh api -X GET` with the named `GH_CONFIG_DIR`; job logs saved only to the scratchpad `/private/tmp/claude-501/s/070793710568/scratchpad/b2884/`. No file under `4_Credentials` or `3_Access_Keys` opened. This file is the only write.

GATE B2884-X393: GO
