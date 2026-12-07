VERDICT: GO WITH FINDINGS

# G1 SECURITY gate, B2756, PR 224 (seat X328), head 1a7a1a6a2337c4c3dbae46915799c159726dfc9c, base main f25abc4c2a6804722478b870312e1abab119fc0d
Reviewer: read-only G1 subagent for Tuesday, 2026-12-07 19:10 to 19:22 AEDT. Instruments: `git show` / `git diff` / `git grep` in the seat's clone `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2753a-x328/clone'` (the commission's path without `/clone` is not a repository; the clone is one level down), `gh api -X GET` under the OXPd_2 GH_CONFIG_DIR, WebFetch of one Microsoft Learn page, `cat` of the seat's lane logs. Nothing compiled or run by me.

None of the findings blocks the merge. F2 (the documentation gap) is the one a human should know about. Everything else is GO.

## Findings

**Q1. Does the match stay exact: YES.** Instrument: `git show 1a7a1a6a:src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`.
- `PhoneSignInPage.cs:108-116` (at head), `QrHostAllowed`: `IsAbsoluteUri` (:111), `Scheme == Uri.UriSchemeHttps` (:112), `IsDefaultPort` (:113), `string.IsNullOrEmpty(UserInfo)` (:114), `Array.IndexOf(QrHosts, address.IdnHost.ToLowerInvariant()) >= 0` (:115). That is an exact whole-string match of the lower-cased IDN host against the list. The diff does not touch these lines. Only `:65` changes, and it appends one element.
- `QrPng` (:119-135) still goes through `QrHostAllowed` first (:122). `RenderWaiting` (:74) uses the same gate for the `<img>`.
- Case handling is as it was at main: `ToLowerInvariant` at :115 is unchanged.

**Q2. Is the host documented by Microsoft: UNMEASURED. Does the change widen beyond one host: NO.** Instruments: WebFetch and the diff.
- F2 (finding, informational): I opened `https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-device-code` (updated_at 2026-12-05T08:34Z). It describes `verification_uri` only as "The URI the user should go to with the `user_code` in order to sign in". It names no verification host: not `login.microsoft.com/device`, and not `microsoft.com/devicelogin`. So whether Microsoft documents `login.microsoft.com` as a device-code verification host is **UNMEASURED**. I did not open any other Microsoft page. The only evidence for the host is RELAYED: X326's dry run (kit F2) saw a real start answer naming `https://login.microsoft.com/device`.
- Mitigating, DERIVED: `login.microsoft.com` is a subdomain of `microsoft.com`, and `microsoft.com` is already on the list at main. The trust boundary therefore stays inside Microsoft's own registrable domain.
- Widening: the diff adds exactly one string literal to `QrHosts` (`:65`, numstat 1/1). No suffix, wildcard or pattern logic is added. The new host matches only exactly `login.microsoft.com`.

**Q3. Can a caller choose the address: NO request caller can.** Instrument: `git show` / `git grep` at head.
- `verification_uri` is read only from the device-code start answer: `src/Datasec.Suite.Identity.Entra/DeviceCode/DeviceCodeSignIn.cs:192`. It is checked at `:207-211`: at most 2048 characters, absolute, https, no user info, no fragment.
- The answer is fetched from `DeviceCodeOptions.DeviceCodeAddress` (`DeviceCodeOptions.cs:40`). That is built from the configured `EntraOptions.AuthorityHost` (`EntraOptions.cs:24-39`), not from any request value.
- The address is kept in the entry at `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs:94`. It is returned only for the binder's own waiting entry (`:162-167`) and drawn only over https through `QrPng` (`:515`).
- Residual, pre-existing and not caused by this change (informational, F3): `EntraOptions` accepts any https authority host (`EntraOptions.cs:29-37`); it has no host allow-list. An operator who configures a hostile authority host could therefore supply any `verification_uri`. The QR list still limits the image to the six Microsoft hosts. With this change a hostile answer naming `https://login.microsoft.com/<any path or query>` would now be drawn. Path and query are not constrained, and that was already true for the other five hosts. An attacker could use this only by already controlling the configured authority or breaking TLS to it. A lookalike host (for example `login.microsoft.com.evil.example`) still fails the exact match.

**Q4. Does P05 pin the host and refuse the lookalikes: YES. Do M1 and M2 turn it red: YES (RELAYED from the seat's log; I did not re-run them).**
- Instrument: the diff, `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs:152-166` at head.
- P05 asserts the following for `https://login.microsoft.com/device`:
  - `QrHostAllowed` true
  - `QrPng` not null
  - the rendered page holds the QR `<img>` once and the address text once
- For each of the six lookalikes the commit message names, P05 asserts `QrHostAllowed` false AND `QrPng` null. The six are:
  - `login.microsoft.com.evil.example` (longer host)
  - `xlogin.microsoft.com` (prefixed host)
  - `login-microsoft.com` (hyphenated host)
  - `http://` (wrong scheme)
  - `:8443` (non-default port)
  - `user@` (user info)
- Mutants. Instrument: `cat` of `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2753a-x328/logs/mutants-run.txt'` and `scratch/mutants_x328.json`.
  - M1 (host removed): Hub Total 72, Failed 1, red P05, MATCH, undone equal True.
  - M2 (`EndsWith` suffix match in place of the exact match): Hub Total 72, Failed 2, red P01 and P05, MATCH, undone equal True.
  - Result line: `MUTANTS: 2 of 2 MATCH, 2 of 2 undone equal`.
- DERIVED check of M2: under a suffix match, `xlogin.microsoft.com` and `login-microsoft.com` both end with `microsoft.com`, so P05's lookalike loop must fail. That is consistent with the log.

**Q5. Are the README lines true to the code: YES.** Instrument: the diff.
- `src/Datasec.Suite.Panel/Hub/README.md:55-56` and `src/Datasec.Suite.Server/README.md:293` now list the same six hosts as `PhoneSignInPage.cs:65`, in the same order.
- The Hub README keeps "https ... default port ... host is exactly one of", which matches :111-:115.
- The Hub README moves its "or" one place. The seat recorded this as STATUS D-3; it is a wording deviation only.
- One small gap, informational (F5): both READMEs leave the no-user-info rule (:114) unsaid. That was already true at main and is not introduced by this change.

**Q6. Nothing else changed: CONFIRMED.**
- Instrument: `git diff --numstat` and `GET compare/main...1a7a1a6a` (ahead 1, behind 0, status ahead, merge base f25abc4c).
- 4 files, all modified, +20 -4: page 1/1, Hub README 2/2, Server README 1/1, test 16/0.
- `GET pulls/224`: open, head 1a7a1a6a, base main f25abc4c, 1 commit, changed_files 4, additions 20, deletions 4.
- No public surface is added. The only added non-test declaration line is the existing `internal static readonly string[] QrHosts`. The other added declaration is the `public void P05_...` test method.
- One commit: parent f25abc4c; author and committer are the repo's own @datasec.com.au identity; the message ends with the Co-Authored-By line.

**Q7. Hosted proof on this head: ALL GREEN.** Instrument: `GET commits/1a7a1a6a/check-runs` (12 runs, all completed) and `GET actions/runs?head_sha=`, read 19:19:32 AEDT.

| Workflow run | Event | Attempt | Conclusion | Check runs |
|---|---|---|---|---|
| ci 47776303804 | push | 1 | success | linux, windows, rules, secret-scan: all success |
| ci 47777912945 | pull_request | 1 | success | linux, windows, rules, secret-scan: all success |
| PR #224 47777909758 (CodeQL default setup) | dynamic | 1 | success | Analyze (csharp), (actions), (python): all success |

- CodeQL check run 146489758867: success, "No new alerts in code changed by this pull request". At 19:11 it read neutral ("1 configuration not found", `/language:csharp`) because the csharp analysis had not finished; I re-read it after the analysis completed.
- `GET code-scanning/alerts?ref=refs/pull/224/head&state=open`: 0.
- I did not read the hosted log totals (5407, rules 1145, guard 48/49, Ran 162) myself. They are RELAYED from the seat's STATUS Step 8 (hosted3.py PASS on the push run).

## TESTED
- The whole diff f25abc4c..1a7a1a6a, read in the clone.
- `QrHostAllowed`, `QrPng` and `RenderWaiting` at head (file:line above).
- The source of `verification_uri` traced through DeviceCodeSignIn, DeviceCodeOptions, EntraOptions and PanelPhoneSignIn.
- P05's text against the six lookalikes in the commit message.
- The mutant log and spec.
- The README lines against `:65` and `:111-:115`.
- Numstat, compare and the PR by GET.
- All 12 check runs, the 3 workflow runs and the CodeQL open-alert count by GET.
- One Microsoft Learn page (device-code flow).

## NOT TESTED
- Whether Microsoft documents `login.microsoft.com` as a device-code verification host: UNMEASURED. The one page opened names no host; no other Microsoft page was opened.
- The local build and tests, the mutants, and the hosted log totals: not re-run or re-read by me. They are RELAYED from the seat's STATUS and lane logs.
- Whether a phone reads the QR image, and behaviour on a real printer or the M577: UNMEASURED.
- The real Microsoft start answer naming `https://login.microsoft.com/device`: RELAYED (X326), not seen by me.
- The URI behaviour of a trailing-dot host or IDN (punycode) lookalikes against the exact match: not exercised. DERIVED: these fail closed under an exact `Array.IndexOf` match.
