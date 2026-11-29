STARTABLE: YES (after the stamp answers Q1, STOP-CLASS, in words; its default "a" is already built into the kit)

# B2295 DRAFTER REPORT: kit X136, lane N5 (Microsoft sign-in round 2: owed 170 and 171)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2295_SEAT-X136_oxpd2-n5-entra-round2.md` (94243 bytes, MEASURED by `wc -c`), sidecar `...md.measured` (193 claims, 193 measured: `stamp_check.py <kit>` rc 0, last line `stamp_check: 193 claims, 193 measured, 0 not measured`). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s345/d2295/` (below `<d>`); seat tools `<d>/seat-tools/` (10 files). Clocks by `date`: first `Mon 30 Nov 2026 07:14:14 AEDT`; GitHub reads 07:14:38 to 07:33:50; kit write began after 07:26:39; sidecar and checks done 07:35:09.

## BLUF
1. **The round is small and all inside the two Entra folders: six files modified, none added or removed** (four source: refresher, token client, exception doc lines, README; two test files). The change is frozen in `apply2295.py` (two stages, `tests` then `code`, X134's apply form) and was run over two clean copies of BASE's folders with its refusal paths (MEASURED).
2. **Owed 170, fail closed** exactly as the commission rules: the refresher RETURNS a grant whose subject is the id token's other `oid`, with an empty access token, an empty renewal state and an expiry of now; the landed broker compares the subject first (`TokenBroker.cs:457`) and ends the session (`:459`). No Sessions file changes. The grant carries none of the other user's tokens, so even if the broker's check order changed, `:463` (empty access) and `:476` (expiry) would refuse it (DERIVED).
3. **Owed 171's credential Minor:** `PostAsync` keeps `catch (EntraException) { clear; throw; }` and adds `catch (Exception) { clear; throw new EntraException(CredentialMissing); }`. The host guarantees in 171 stay the host lane's (stated in FOR RECORDS).
4. **Cells:** E13 loses its `otheroid` row (the old expectation; 9 lines removed, pinned by check 4); E20 (the refresher alone), E21 (the whole chain: Graph 401, `SessionGraphTokens`, broker refresh, one `SignedOut`/`SubjectMismatch` event, the record gone, `SessionNotFound`), E22 (five rows of credential failure). Red first at BASE, PREDICTED `Total: 58, Failed: 7`; green `Total: 58, Failed: 0`; six mutants, `--list` MEASURED `LIST: 6 mutants, 1 suites, 23 cells`, apply/undo of all six MEASURED `equal True`.
5. **Pull request 89 calls both changed paths** (it wires `EntraTokenRefresher` as the broker's refresher and redeems codes through a `SecretClientCredential`). No signature changes (check 3 PASS); the behaviour changes only on the two failure paths. That is Q1, STOP-CLASS, default a (proceed). Its counts by name: `SubjectMismatch`/`CredentialMissing` 0 in its Server, Server tests and agent files (MEASURED).

## Facts re-measured (instrument; control)
- `main` = `ca735b72b52112065bf39007f09b6273991de23e`, tree `dd1a338a...`, parent `21bf8ff8` (PR 87): `gh api -X GET repos/datasecau/OXPd_2/commits/main`, read again at 07:33:50 (`<d>/gen/gh-reads.out`), unchanged.
- Open PRs: one, 89 (`b2280/x131-n1-round2`, head `338f49e8`); `compare/main...338f49e8` ahead 2, behind 0, 21 files, NONE under the two Entra folders.
- Entra folders' history on main: `d9f89115` (PR 62) and `0ee3b091` (PR 60) only (`commits?path=`).
- `contents/...Identity.Entra?ref=ca735b72` 19; tests 5; control OneDrive 10. `.private`/`.permissions.push` true/true. `matching-refs/heads/b2295` 0 (control main 1). X134's branch not on origin (compare 404).
- BASE hosted: `hosted3.py ca735b72 --total 3408 --rules 883 --guard-linux 30 --guard-windows 31 ...` -> `HOSTED ...: PASS`; control `--total 3409` -> `FAIL 4` rc 1 (`<d>/gen/hosted-main.out`, `hosted-main-ctl.out`). The first probe (`--total 1`) printed the numbers: `every total line: ['total: 3408', 'total: 3408']` per leg, `GUARD: clean (30 files)`/`(31 files)`, `RULES: clean (883 files)`; 883 equals the tarball's file count.
- Only the Entra test project references the Entra project at BASE (`grep -l` over every `.csproj`; control: three projects reference Sessions). So the release guards do not move unless PR 89 lands first (its head adds the reference: `Server.csproj:11` at `338f49e8`).
- Six BEFORE/AFTER sha256 and line counts: `<d>/gen/beforeafter.out` (`hashlib`, `difflib`): total +185 -21; `<d>/applycheck` and `<d>/applycheck2` byte-equal 6 of 6.
- Cell counts (indented patterns, column-1 0): BASE 14/6/38, AFTER 16/7/42 (`<d>/gen/counts.out`).
- `checks_x136.py --dirs BASE AFTER` -> `CHECKS: 5 of 5 PASS, controls 5 of 5 FIRED` rc 0; `--dirs BASE BASE` -> `2 of 5` rc 1.
- `words.py --control` -> `CONTROL FIRED: 13 of 13`; over the 185 added lines and the commit message -> `WORDS: clean (2 files)`. Drafter's extra scan (B2xxx, X1xx, non-ASCII) over the same: 0 hits, control 3 (a first pattern hit `X509` as a false seat id; the pattern was narrowed to `X1[0-9]{2}` and the narrowed one is check 5).
- Name scan of the KIT text, underscore-aware, ban-list names: one hit (a quoted plan line naming the product owner), replaced by the role and disclosed in the kit; card ids 0; control `x_by_Kam_y` fired.
- Tool hashes: `clone.py`, `hosted3.py`, `mutants_c3.py`, `run_step.py`, `words.py` byte-equal to kits B2286's and B2239's copies; `heavy.py` = runner v3 `df9add82...`.
- Machine at 07:24:24: load `7.15 10.59 9.03`; `heavy-slots` = `2\n`; no slot folder held; panes: `%0 tuesday`, `%770 Datasec/OXPd2-X134`; `<lane>` absent (173 entries in `.tools`, none with x136/b2295).

## D-decisions (each Tuesday's default; each a Question in the kit)
- D1 fail closed through the broker's own subject rule (no Sessions change). D2 the grant of another subject carries nothing (empty, expiry now). D3 `EntraError.SubjectMismatch` kept (public member), doc line rewritten. D4 every non-module exception of a credential -> `CredentialMissing` (no type list). D5 E13's `otheroid` row moved to E20/E21. D6 red first: cells compile against BASE. D7 README rewritten on two rules, one line added.

## Q-questions for Tuesday (defaults)
- **Q1 (STOP-CLASS): PR 89 calls both changed paths.** Default a: proceed. Your whole-solution runs are the check, and after a moved `main` that holds PR 89 they run its Server cells against round 2 (a red there is a STOP). Alternatives: b, hold until PR 89 lands; c, build 171 now and 170 later.
- Q2: fail closed through the broker's rule. Default yes; the alternative is a Sessions change in another lane.
- Q3: the grant carries no token. Default yes; the alternative hands over the other user's tokens.
- Q4: `SubjectMismatch` kept. Default yes; removing it is an API change.
- Q5: every non-module credential exception maps to `CredentialMissing`. Default yes; the alternative is a closed type list.
- Q6: one G1 gate, round 2 of 2 of lane L2 (PR 62's gate was round 1, GO WITH FINDINGS at `57b6f6e`, RELAYED from BACKLOG). READY at Step 0 + 180, push by + 160 (about 27 heavy jobs).
- Q7: names (`b2295-x136`, `b2295/x136-entra-round2`), runner v3, `heavy-slots` 2.

## UNMEASURED / NEVER RUN
- **No compile of the tool's output, no test, no mutant run.** The commission's shared form (B2259-B2261 Fences: "No dotnet, test, bicep or az run by YOU") forbids them, so every Total, Failed and MUTANTS line is PREDICTED. The kit carries a build rule: non-frozen lines may get a minimal fix named under DEVIATIONS; frozen lines STOP. Compile risks I can see (DERIVED, not run):
  - a target-typed conditional `Exception thrown = row == "io" ? new IOException(..) : new InvalidOperationException(..)` (C# 9 or later);
  - expression-bodied `TryGet(..., out SecretValue? value) => throw _failure;`;
  - `Assert.Equal(SignOutReason.SubjectMismatch, ended.Reason)`, where the actual is `SignOutReason?`;
  - xUnit analyzer rules on the new asserts. `IsEmpty` is used rather than `Equal(0, Length)` to avoid xUnit2013.
- **`disposedcert`'s colour at BASE:** RELAYED red (the PR 62 review measured that a disposed certificate makes calls throw the platform's exception). The kit allows it to be green at BASE (then `Failed: 6`), and it is green after `code` either way (DERIVED).
- **E21's reliance on the landed broker:** one record after the sign-in; the event raised before the waiter resumes; `SessionGraphTokens` null on the broker's refusal. DERIVED by reading `TokenBroker.cs` and `SessionGraphTokens.cs`. A red after `code` caused by one of these readings is a STOP in the kit.
- `checks_x136.py --git` is never run (only its `--dirs` form was run). gitleaks 8.30.1 is RELAYED from kit B2239. The BASE Entra `Total: 52` is DERIVED from the cell counts.
- How Microsoft Entra answers a refresh (an id token of another user, or any id token) is UNMEASURED.

## Outside-the-fences disclosure
- **`'<project>/.tools/dotnet/dotnet' --version` was invoked twice** (07:24, printing `10.0.404`; and once more inside a compound command at about 07:33, with its output discarded). That is a dotnet call where the form says "no dotnet run by you". It was not a build, restore or test, and took no slot or lock. Disclosed in the kit's header line.
- GitHub reads were by `gh api -X GET` only, under the project `GH_CONFIG_DIR`. They include two tarball GETs (main and PR 89's head) into scratch and `hosted3.py`'s log GETs of main's push run. No HTTP to any other host.
- Read: `tmux list-panes`, `od -c` of `heavy-slots`, and a `python3` listing of `<project>/.tools` names (no folder opened). Nothing was written in the project folder, the repository, Jira, Azure, cards or mail. No `Source_Documents/` read, and no `4_Credentials/` content read beyond pointing `GH_CONFIG_DIR`. No `cd`, nothing deleted.
- **One quoted plan line in the kit was altered:** its single personal name was replaced by the role, as fence 7 requires.
