# VERDICT B2880 / X391: G1 gate (sign-in security), round 1 of 2

Head `26c7230c294f7e4438981d4204f31e9570c78916` on `b2875a/x391-unicode-authority-ascii-compare`; main `e1fca7a8a1c74120e03b0662b4fbe64591360dc4`.
Gate run 2026-12-09, about 10:21 to 10:30 AEDT. Read only. No build, no test run, no fetch, no push, no comment, no message.
`EN` = `src/Datasec.Suite.Identity.Entra`, `ET` = `tests/Datasec.Suite.Identity.Entra.Tests`.

## FOUND

- **F1 MINOR (test gap on Tuesday's Q2 property). `EN/IdTokenReader.cs:81`, `ET/EntraTests.cs:653-698`.**
  The Q2 ruling says the token's issuer is compared as received, and that is the property that keeps the change fail-safe. No cell pins it. Every issuer refusal cell differs from the expected issuer in host or tenant:
  - E06 `iss` (`ET/EntraTests.cs:193`, other.example.test)
  - DeviceCode U04 `other-issuer` (`ET/DeviceCode/DeviceCodeUserTests.cs:106`, other tenant)
  - E27 (`xn--` against `login`)

  So a mutant that makes `:81` `StringComparison.OrdinalIgnoreCase`, or one that maps the token's issuer through `new Uri(issuer).IdnHost` (Q2 option b), would very likely pass every cell. That is PREDICTED, not run (no test run is allowed here). The kit's three mutants never try to widen the issuer side. The product code is correct today, so this does not block the gate. Recommended follow-up: one cell (say E29) that refuses an issuer which is (a) the upper-case form and (b) the full-width Unicode form of the expected issuer, on an ASCII authority and on E26's Unicode authority, plus a matching mutant (`OrdinalIgnoreCase`).
  Instrument: `git grep` of `"iss"`, `issuer`, `OrdinalIgnoreCase` over `EN`, `ET` and `tests/Datasec.Suite.Server.Tests` at the head, then reading each issuer row.

- **F2 INFO (ruling wording against what was built). Kit Q2 and Stamp S1/S4, card `datasec-oxpd-unicode-authority-issuer-1209` option a.**
  The card's option a detail reads "converts both addresses to the standard ASCII form" (`0_Brain/dashboard/data/decisions.json`). The build converts only the configured authority. Tuesday told the product owner on the board (daily note 09:58, `bf-73162dfec6f3`), but I found no acknowledgement of that change.
  My judgement is that the ruling is right. Comparing as received is stricter than mapping, and it meets the card's own intent ("anything that does not match still fails safely"). Mapping the issuer would have widened acceptance to case-variant, full-width and other Unicode forms of the issuer, which Entra does not send. FOR RECORDS should say plainly that the card's "both" was built as one side, and why.

- **F3 INFO (STATUS accuracy).** STATUS Step 3 says Rule 3 adds "45 [lines] including 3 blank lines". The diff adds 5 blank lines (`grep -c '^+$'` = 5). The 47 lines added to ET and the 49 lines added in total are correct. This is a mis-statement only.

- **F4 INFO (cosmetic).** There is no blank line between E25's closing brace (`ET/EntraTests.cs:653`) and E26's `/// <summary>`; the original blank line now sits after E28. `EN/IdTokenReader.cs:9` is now 146 characters and `:81` is 159 (were 122 and 125), so the doc paragraph wraps unevenly. The text is the kit's dictated wording. The build had 0 warnings and repo rules are clean, so no rule is broken.

No Blocker. No Major.

## QUESTIONS ANSWERED

**(1) G1: does the new check accept anything the old one refused?**
No, apart from the intended class: a Unicode-configured host's own ASCII issuer.

The constructor (`EN/EntraOptions.cs:35-48`) admits only https, no user info, query or fragment, path exactly `/`, the default port, and a host whose `IdnHost.ToLowerInvariant()` is listed or ends in `.test`. Under those limits the old check `AbsoluteUri + tenant + "/v2.0"` was `"https://" + Host + "/" + tenant + "/v2.0"`. The new check is the same text with `IdnHost.ToLowerInvariant()` in place of the host. The two differ only where `AbsoluteUri` keeps a non-ASCII host. Case by case:

| Input | Result |
|---|---|
| Upper-case or mixed-case configured ASCII host | `Uri` lower-cases the host, so old and new are identical (E28 row 2) |
| Configured port | Any port other than the default is refused at `:45`. An explicit `:443` is dropped by both forms (E28 row 2) |
| Trailing dot | Unreachable. `login.example.test.` does not end in `.test`, and a listed host with a dot is not in the list, so `:45` refuses it |
| Host admitted under `.test` | Same as old for ASCII. For a Unicode `.test` host (E27's lookalike), its own `xn--` issuer is now accepted: the same intended class, on test-only names |
| Punycode (`xn--`) configured host | Same ASCII form either way. Not measured whether `AbsoluteUri` decodes ACE on this runtime (NOT TESTED); if it did, the change only aligns with the admitted form |
| Issuer that differs only in case | Refused by old and new (both expected forms are lower-case, compared ordinally). Not pinned by any cell (F1) |

Is the new form the constructor's form? Yes. `:81` uses exactly `AuthorityHost.IdnHost.ToLowerInvariant()`, the expression the constructor admits by at `:45`. The tenant is `options.TenantId` (lower-case D form) as before.

**(2) Q2: compare the token's issuer as received?**
Safe and consistent with the intent; see F2. The old check accepted a token whose `iss` was the `AbsoluteUri` Unicode form. The new one refuses it, so for that string the change narrows. Mapping the issuer would have widened acceptance.

**(3) Can E26 to E28 fail? Mutant logs read whole.**
Every kill is an assertion failure, not a time-out or a load error:

| Mutant | Totals | Kills |
|---|---|---|
| mRevert | Total 147, Failed 1 | E26 only: `EntraException` "The id token was refused." from `IdTokenReader.cs(83)` at `EntraTests.cs(669)`, assertion (b) |
| mIssuerTail | Total 147, Failed 2 | E06 row `"iss"`: `Assert.Throws() Failure: No exception was thrown` at `EntraTests.cs(208)`. E27: same failure at `EntraTests.cs(685)`, the `Assert.Throws` |
| mIssuerOriginal | Total 147, Failed 2 | E28 row `"https://LOGIN.Example.TEST:443/"` only: `IdTokenRefused` at `EntraTests.cs(697)`. E26 at `:669` |

Other checks on the mutant run:
- `mutants.out`: 3 of 3 MATCH and 3 of 3 undone equal. The changed-tree sha `dd80422e…07c3` is the pre-state for each mutant.
- The mutant JSON's sha256 `27153783…82a9` equals the STATUS.
- All three mutant builds (`mb-*`) had 0 warnings and 0 errors.

Premise controls:
- **E26 (a)** (`:668`, `Assert.NotEqual(Listed, AbsoluteUri)`) was green at BASE: `s2-sel.log` fails at `:669`, the line after it. It proves `AbsoluteUri` is not the listed text. It does not by itself prove the host stays Unicode, but that is enough for the premise.
- **E27 (a)** (`StartsWith("xn--", IdnHost)`) was green: E27 FINISHED in `s2-sel` and `s3-sel`.

The local run after the change has all 4 rows green (`s3-sel`).

**(4) Does any existing cell change, skip or stop reaching its check?**
No.
- The ET diff is the doc line `:18` (1 removed, 2 added) plus an insertion. E06, E19, E24 and E25 are byte-unchanged (diff read whole).
- The DeviceCode files and Server test files are untouched (compare: 2 files).
- U04 `other-issuer` (same host, other tenant) is still refused by the tenant part of `:81`.
- Server `SignInFakes.cs:41` and `PanelPhoneSignInCellTests.cs:1057` use ASCII `https://login.example.test/`, so S28 (`SignInCellTests.cs:975`) and the phone cells compute the same expected issuer.
- Hosted: linux and windows `failed: 0`, with skipped counts unchanged (4 and 21). Succeeded rose by exactly 4 on each, so the new cells ran and were not skipped.

**(5) Hosted proof by GET.**
Run 48183919210: event push, head_sha = the head, attempt 1, conclusion success. Jobs:

| Job | Id | Result |
|---|---|---|
| linux | 147893840578 | success |
| windows | 147893840908 | success |
| secret-scan | 147893841014 | success |
| rules | 147893841067 | success |

Job logs (`--allow-escape-sequences`, ANSI stripped):
- **linux:** `total: 5945` (x2), `succeeded: 5941`, `skipped: 4`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (48 files)`, oxpd1 `(46 files)`.
- **windows:** `total: 5945` (x2), `succeeded: 5924`, `skipped: 21`, `failed: 0`, `GUARD: clean (49 files)`, oxpd1 `(47 files)`.
- **rules:** `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1172 files)`.
- **secret-scan:** planted control rc 1 (leaks found: 1); 581 commits scanned, no leaks found. The neutral-scan control found 25 of 25 (rc 1); NEUTRAL-EXPORT wrong 0, objects not among 0, final `no leaks found`.

Current state by GET at 10:22:53: compare main...head is ahead 1, behind 0, merge base e1fca7a8, 2 files with the stated +/- counts. The branch ref equals the head, main is still e1fca7a8, and 0 PRs are open.

**(6) Secrets and non-ASCII.**
- Non-ASCII bytes in added diff lines: 0. Non-ASCII in the commit message: 0. Tabs: 0. `git diff --check` is clean.
- The Unicode hosts are `ｌ…` and `о` escapes.
- No B-number, seat id, name, tenant GUID, address, `ghp_`, key or secret word in the added lines or the message (grep). The real host `login.microsoftonline.com` appears only as a constant in a cell that sends nothing, which the doc at `:18-19` declares.
- Author and committer are the repo identity at datasec.com.au, one commit, parent e1fca7a8.

**(7) Is the PRIOR WORK section true?**
Yes, as far as re-checked:
- `git grep 'E2[6-8]_'` at e1fca7a8 is empty (rc 1); the control `E25_` is at `:645`.
- PRs #62, #91, #184, #227, #232 and #248 are each closed and merged (GET).
- 0 open PRs; `matching-refs heads/b2875a` = 1 (this branch only).
- There is no `b2855a` lane, branch or brief: only b2855b, c and d exist.
- The local fetch over 272 branches (D2) was not re-run.

## TESTED

- The diff whole.
- `IdTokenReader.cs` and `EntraOptions.cs` whole at the head.
- E06 and E26 to E28 source.
- DeviceCode U04.
- The issuer constants in the Server fakes.
- Mutant, selector and BASE logs, `mutants.out` and the mutant JSON with its sha.
- Run, jobs and four job logs by GET; compare, ref, main and open PRs by GET.
- PR states for the 6 prior branches.
- Non-ASCII, secret and name greps.
- The card's text and the board record of the Q2 notice.

## NOT TESTED

- No build and no test run, so F1's surviving mutants are PREDICTED.
- `AbsoluteUri` behaviour for an ACE (`xn--`) configured host on this runtime.
- CodeQL (not among the head's check runs).
- The seat's 272-branch fetch scan.
- The gitleaks and words local controls (relied on the hosted secret-scan instead).
- The seat's local whole-solution log beyond its STATUS.

## HOW

Read-only git verbs (`show`, `diff`, `grep`, `log`) on the named clone with absolute paths. `gh api -X GET` with the named `GH_CONFIG_DIR`; the job logs were saved only to the session scratchpad. No file under `4_Credentials` or `3_Access_Keys` was opened. This file is the only write.

GATE B2880-X391: GO WITH FINDINGS
