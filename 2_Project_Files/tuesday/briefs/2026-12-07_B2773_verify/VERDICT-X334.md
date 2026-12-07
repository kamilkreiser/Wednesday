# VERDICT B2773-X334: G1 SECURITY gate, round 1 of 2

Gate: read-only, claude-opus-5-5. Written after the 23:40:57 AEDT clock read, Mon 2026-12-07 (read when this folder was made).
HEAD `0508c91f51b16d1d2d78898245aeaf19d88aedd1` on `b2767b/x334-authority-allow-list`, BASE `3db58c9373fb271efa0d5e91b60f7a2de907354d`.
Folder used: `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2767b-x334/clone'`. The commission's path (`.../b2767b-x334/`) is the lane, not a git repo. `ls` shows `clone`, `gate`, `logs`, `scratch` and others; the clone is the repo.
Read whole: the commission, kit B2767B (S1-S7), the seat STATUS, and the diff `3db58c93..0508c91f` (6 files, 179 added, 6 removed).
File:line references are at HEAD `0508c91f` unless they say BASE.

## FOUND

| # | Sev | Where | Finding | Instrument |
|---|---|---|---|---|
| F1 | Minor | `src/Datasec.Suite.Identity.Entra/EntraOptions.cs:157-161` (with `:22`) | The `.test` seam is product code. Production builds compile it and run it unconditionally: no `#if`, `DEBUG` or `Conditional` is in `src/Datasec.Suite.Identity.Entra` (grep rc 1). A production server therefore accepts any `https://<x>.test/` authority, for example `https://attacker.test/`. It is reachable **only** through the operator's configuration (`SuiteHostOptions.cs:103`, which reads `IConfiguration`, then `LibraryWiring.cs:138-143` → `:160`). No request, header or query reaches it (see Q2). This is accepted under Tuesday's ruling Q-2 (a). The residual risk is a corporate split-horizon DNS that resolves `.test`, plus an operator-trusted certificate. | git show, git grep |
| F2 | Minor | `EntraOptions.cs:22,161`; cells `EntraTests.cs` E19 / E24 | No cell pins the **dot** of the seam suffix. A mutant `EndsWith("test")` without the dot would accept hosts such as `https://evil.latest/` or `https://eviltest/`, and every cell would stay green: `bare` (`https://test/`) is still refused by the length guard, and `seam` (`login.test.evil.example`) does not end in `test`. The seat's `mSeam` mutant (Contains) is a different mutant. Fix: add one E19 row such as `https://login.example.latest/` or `https://eviltest/`. | Read the code against each E19 row (no mutant run here: a run is out of scope) |
| F3 | Minor | `src/Datasec.Suite.Identity.Entra/README.md` (added line "A DoD or `Custom` cloud still needs the setting, and its host must be on the list, so today it is refused"); STATUS FOR TUESDAY claim | The code does **not** refuse DoD or `Custom` as such. `LibraryWiring.cs:138-143` takes `Suite:Entra:Authority` without consulting the cloud. A DoD or Custom deployment whose setting names a listed host (for example `https://login.microsoftonline.us/`) is **accepted** by `EntraOptions.cs:45`. The refusal applies only when the setting is absent (the preset throws, `EntraOptions.cs:115` → `LibraryWiring.cs:154`, the same as BASE) or names an unlisted host. The sentence should say that. The claim the seat makes (every cloud with no listed host is refused also when a setting names a host) is true only for a setting that names an unlisted host. | git show |
| F4 | Info | `src/Datasec.Suite.Identity.Entra/DeviceCode/DeviceCodeOptions.cs:17` | The `<param name="authorityHost">` text still lists only the address checks and does not name the allow-list. The STATUS discloses this as owed. It is documentation only: `:26` routes the host through `EntraOptions`. | git show |
| F5 | Info | `EntraOptions.cs:45` | NOT TESTED: Unicode forms that IDNA (UTS 46) maps to ASCII, such as full-width letters or U+3002 as the dot. `IdnHost` should normalise them to the listed ASCII host. If it does, the form is accepted, it equals a listed host exactly, and the connection goes to that host. That is acceptable under the commission's rule. The cell `idn` (Cyrillic o) covers only a lookalike, which is refused. | Reading only |
| F6 | Info | hosted run 47820070508 | No CodeQL check ran on the push run. It is owed on the pull request (the STATUS says so too). | gh api GET |

No Blocker. No Major.

## ANSWERS (from code, file:line)

1. **Is the match exact? Yes (refuse closed).**
   - `EntraOptions.cs:35-43` (landed) refuses three things: a scheme other than ordinal `https`, any user info, and any query, fragment or path other than `/`.
   - `:45` checks `IsDefaultPort` (an explicit `:443` is the default, so it is accepted; `:8443` is refused) and `IdnHost.ToLowerInvariant()`.
   - `:158` then tests `KnownAuthorityHosts.Contains(host, StringComparer.Ordinal)`. That is whole-string equality, so there is no suffix or prefix match.
   - Case: the host is lower-cased before the compare.
   - IDN: the compare uses the punycode form, so the Cyrillic lookalike is refused.
   - Trailing dot: `login.microsoftonline.com.` does not equal the listed host, so it is refused. E19 `trailingdot` was green in the hosted run (failed 0).
   - Every accepted listed form has `AuthorityHost.Host` equal to the listed host. E24 asserts this for the upper-case forms and the `:443` form.
2. **The `.test` seam.**
   - **Who can reach it:** only the operator's configuration (`Suite:Entra:Authority`, read at `SuiteHostOptions.cs:103`) or a caller that is code (`DeviceCodeOptions.cs:26`, `LibraryWiring.cs:160`). No request, header or query sets the authority: `EntraOptionsOf` takes only `SuiteHostOptions`, `LibraryWiring.cs:132-171`.
   - **Production builds:** it is compiled in and enabled (F1).
   - **Could a real deployment resolve to `something.test`?** Only through private name resolution. Public DNS does not delegate `.test` (RFC 2606/6761; general knowledge, UNMEASURED).
   - **Could the seam be removed?** Yes, without breaking the synthetic-host rule (`EntraFakes.cs:12` at BASE, "Every host is under example.test"), but only by replacing it with an injection that only code can reach:
     - the Identity tests already have `InternalsVisibleTo` (`Datasec.Suite.Identity.Entra.csproj:8`);
     - the Server.Tests rig goes through configuration (`LibraryWiring.cs:160`), so it would also need `InternalsVisibleTo` from Identity.Entra to `Datasec.Suite.Server.Tests`, or a hook that only tests can set.
     - Recommendation: a follow-up change, not a bar to this one.
3. **Do accepted hosts differ from the presets? No.**
   - `KnownAuthorityHosts` (`EntraOptions.cs:63-64`) holds exactly `login.microsoftonline.com` and `login.microsoftonline.us`, which equals `PresetAuthorityHost` (`:113-114`).
   - It is a `ReadOnlyCollection<string>` over an array that no caller can reach, behind a get-only static property. No caller can add to it at run time.
   - E24 asserts the type, the exact contents and that every preset is in the set.
   - The only other accepted hosts are the `.test` seam (F1).
4. **Behaviour change.**
   - The widened refusal covers any `Suite:Entra:Authority` whose host is not one of the two hosts and not `*.test`, for any cloud. Examples: `login.microsoft.com`, `login.windows.net`, a port other than 443. Each of these was accepted at BASE.
   - DoD or Custom with no setting is refused exactly as at BASE. DoD or Custom with a listed host is still accepted (F3).
   - Shipped configuration: the repo holds **no appsettings file** (`ls-tree | grep -i -c appsettings` → 0).
   - Grep of `deploy/`, `packaging/` and `.github/` for `Authority`/`Cloud`:
     - only "cloud-init" text: `deploy/azure/README.md:21,68`, `deploy/azure/main.bicep:406,427,539`, `packaging/linux/README.md:9,16,19,58,138`, `packaging/linux/cloud-init.yaml:1`;
     - no `Authority` setting;
     - for `Entra|Suite__|Graph__`: `main.bicep:101,150` (an NSG rule), `azbridge/README.md:12`, and `packaging/linux/compose.json:19-20`, which sets only `Suite__HostName` and `Suite__Jobs__SpoolRoot`.
   - So the shipped config sets neither the authority nor the cloud, and nothing it holds breaks. Configuration outside the repo on the deployed server is NOT TESTED. Its sign-in host `login.microsoftonline.com` (RELAYED, X331) is listed.
5. **Where the check runs:** only at construction (`EntraOptions.cs:45`).
   - `AuthorityHost` is get-only (`:67`) and the class is sealed, not a record, with no `with`. The server builds it once as a singleton at first resolve (`LibraryWiring.cs:50`), which is "first use".
   - Every authority URL derives from a constructed `EntraOptions`:
     - `EntraOptions.cs:53-54`;
     - `DeviceCodeOptions.cs:40` (via `:26`);
     - `DeviceCodeUserSignIn.cs:42` (takes `EntraOptions`);
     - `IdTokenReader.cs:81` (issuer compare).
   - `DeviceCodeSignIn.Endpoint` is `internal` (`DeviceCodeSignIn.cs:449`) and is built only from options (`:51`, `DeviceCodeUserSignIn.cs:41`).
   - Other `login.microsoft` hits in `src/`: only `PhoneSignInPage.cs:65` (`QrHosts`, unchanged per Q-3, not an authority).
   - No bypass found.
6. **Were landed cells weakened? No.**
   - E19: every changed line is an added `InlineData` or switch arm (`EntraTests.cs:572-579,587-594`). The six landed rows and `Assert.ThrowsAny<ArgumentException>` are unchanged.
   - DC19 (`DeviceCodeTests.cs:402-433`): only the `overbound` bytes change, from 1025 `'a'` to `PaddedStart(1025)` (`:414,:479-483`). The assertions are unchanged: AnswerInvalid, 1 request, length and clearing. The row is stronger, because without the bound only the bound would refuse it, and parsing would not.
   - The class summaries are reworded to "every host called", which is accurate because E19, E24 and DC21 name Microsoft hosts but send nothing.
   - No cell was deleted.
   - Mutants: the STATUS reports six of six MATCH (RELAYED; not re-run, because the commission forbids test runs). Read against the code:
     - `mSuffix` reds `prefix` (`xlogin.` ends with the listed host);
     - `mPort` reds `port`;
     - `mSeam` reds `seam`;
     - `mNoBound` reds DC19 `overbound`;
     - `mNoList` reds the unlisted rows, DC21 and EA01;
     - each is consistent.
   - Gap: F2.
7. **README lines.** They match the code, with one exception: the DoD/Custom sentence (F3). `DeviceCode/README.md:103-106` is true.
8. **Hosted proof (re-read by GET).** Run 47820070508:
   - push, branch `b2767b/x334-authority-allow-list`, attempt 1, completed **success**;
   - jobs `linux`, `windows`, `rules` and `secret-scan` all success, each on head_sha `0508c91f…`;
   - the job logs (fetched by GET into the scratchpad) show:

| Job | What the log shows |
|---|---|
| linux | `total: 5568` (×2), `failed: 0`, `skipped: 4`, `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`, `0 Warning(s)`, `0 Error(s)` |
| windows | `total: 5568` (×2), `failed: 0`, `skipped: 21`, `GUARD: clean (49 files)` and `(47 files; edition oxpd1)`, `0 Warning(s)`, `0 Error(s)` |
| rules | `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1149 files)` |
| secret-scan | `no leaks found` ×3; planted controls fired (`leaks found: 1`, rc 1; neutral-scan 25 of 25, rc 1) |

   - Compare against BASE: ahead 1, behind 0, 6 files.
   - `main` is still `3db58c93`; the branch ref is `0508c91f…`.
   - Every figure the seat relayed matches.

## TESTED
- The diff `3db58c93..0508c91f`, read whole.
- `EntraOptions.cs` at HEAD, read whole.
- At HEAD: `LibraryWiring.cs:115-185`, `DeviceCodeOptions.cs:1-50`, `DeviceCodeUserSignIn.cs:20-60`, `DeviceCodeSignIn.cs:420-445`, `DeviceCodeTests.cs:395-440` and `SuiteHostOptions.cs:85-130`.
- `EntraFakes.cs:1-35` at BASE.
- `git grep` across `src` for `Authority|login.microsoft|AuthorityHost`, `oauth2/v2.0`, the constructors and `EntraOptionsOf`.
- `git grep` across `src/Datasec.Suite.Identity.Entra` for `#if|DEBUG|Conditional` (rc 1).
- `git grep` across `deploy`, `packaging` and `.github` for `Authority|Cloud` and `Entra|Suite__|Graph__`; `ls-tree` for appsettings (0).
- GitHub by GET: the runs for head_sha, the run jobs, the four job logs, the compare, `main`, and the branch ref.

## NOT TESTED
- No build, test run or mutant run (forbidden by the commission). The mutant MATCH lines and the local totals are RELAYED from the STATUS.
- The IDNA-mapped Unicode forms (F5).
- Configuration outside the repo on any deployed server.
- CodeQL (F6).
- Public DNS behaviour for `.test` (general knowledge only).

## HOW
- Read-only git verbs (`show`, `diff`, `log`, `grep`, `ls-tree`) in the clone above, with `--no-optional-locks`.
- `gh api -X GET` under the project's `GH_CONFIG_DIR`.
- Job logs saved only in the session scratchpad `/private/tmp/claude-501/s/651478902364/scratchpad/b2773/`.
- No write anywhere except this file. No push, no comment, no `cd`.

GATE B2773-X334: GO WITH FINDINGS
