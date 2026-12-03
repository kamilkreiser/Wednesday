# VERDICT, gate B2542: G1 review of OXPd seat X211 (OA2 Server round 2 of 2)

Reviewer: independent, read-only (Opus 5.5). Started 13:36 AEDT 2026-12-03 (`date`). Instruments: `gh api -X GET` under
OXPd's GH_CONFIG_DIR; git read verbs (`--no-optional-locks`) in the seat's clone `.tools/b2523a-x211/clone`; `sed`,
`grep`, `shasum`, `python3 -I` reads of the lane's logs and json. Nothing was built, run, pushed, opened or commented.
Scratch in this folder: four hosted job logs (head linux/rules/windows, main e59b171b linux/rules), fetched by GET.

## Heads and main (re-read by GET, 13:36)
- `git/ref/heads/b2523a/x211-oa2-server-round2` = `34ccd52e4fface6e9d9ca84f4fb6a4de503c2eec`; one parent `d4b212aa`.
- `git/ref/heads/main` = `e59b171b316cf4280231d1e0dcc32c1dbf1d73e7` (pull request 150, lane X215, parent `d4b212aa`;
  23 files, all under `src/Datasec.Suite.UniversalPrint/Release/` and `tests/Datasec.Suite.UniversalPrint.Tests/Release/`).
- `compare e59b171b...34ccd52e`: `diverged`, `ahead_by 1`, `behind_by 1`, merge base `d4b212aa` (as expected).
- **Overlap with PR 150: none.** X211's 9 paths are all under `src/Datasec.Suite.Server/` and
  `tests/Datasec.Suite.Server.Tests/`; PR 150's 23 are all under Universal Print `Release/`. No csproj, lock file or
  shared file in either. The merge is clean (DERIVED: disjoint paths; GitHub's `mergeable` is only readable on a PR).
- Open PR 151 (X217, `2fa0ba9d`): 9 paths under `src/Datasec.Suite.Identity.Entra/DeviceCode/` and its tests: disjoint too.
- Pre-rebase twin `2b2b9720`: `compare` by GET answers 404 (never pushed, as STATUS says). Read in the clone instead.

## The rebase and the mutants (Add item 3)
- `git diff --stat 2b2b9720 34ccd52e -- src/Datasec.Suite.Server tests/Datasec.Suite.Server.Tests`: 0 bytes.
- `diff --stat 7e2c053c 2b2b9720` and `diff --stat d4b212aa 34ccd52e`: the same 9 files, 392 +, 24 -.
- sha256 of the four product blobs, identical at `2b2b9720` and `34ccd52e`, and equal to the hashes `mutants_c3.py`
  printed as the files it applied to (`s5-mutants-rerun.out`, and STATUS RED PROOFS "mine saved"): `ServerHost.cs`
  bf518111, `LibraryWiring.cs` 9143b43f, `PanelSessions.cs` b9e18fab, `PanelRoutes.cs` c18ffb0e.
- **The rebase changed no line any mutant edits** (every OLD span sits in those four files). What PR 149 changed
  underneath (10 Panel-module paths) touches no `LauncherPage.cs` or `ErrorPage.cs`; G02/G03 compare against those
  pages rendered at run time, so the kill reasoning holds; the post-rebase Server run is `Total: 417, Failed: 0`
  (`s8r-server.log`). Not re-running the mutants is within the kit (line 82).

## mHandler503 (ANSWER-1 point 2): MATCH (superset) confirmed
`logs/mt-mHandler503.log` (ANSI stripped), `Total: 417 ... Failed: 8`, 8 `[FAIL]` blocks read whole:
- NS03 (`:39`): `answered 503, Cache-Control is no-store` at `PanelNoStoreCellTests.cs(85)`: the status clause.
- 7 extra blocks, every one `Assert.Equal() Failure: Values differ | Expected: InternalServerError | Actual: ServiceUnavailable`:
  N13 apps (`:45`), browse (`:80`), signoutask (`:115`) at `PanelTidyCellTests.cs(110)`; S13 tenant (`:148`), client
  (`:181`), authority (`:213`), hostname (`:245`) at `SignInCellTests.cs(428)`. Nothing fails on anything but the
  500/503 status. (ANSWER-1 quoted only N13 and S13 tenant/client; the other two S13 rows are the same line.)

## The four re-run rows (ANSWER-1 point 1)
`s5-mutants-rerun.out` rc 0, `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`; logs non-empty and whole:
mNoExceptionHandler 31785 B (`Total: 417, Failed: 1`, NS03 `Assert.NotNull() Failure` at `:86`, the NoStore clause);
mScopeNamed 35632 B (Failed 6: G01 x5, P20; `Collections differ at index 0`); mScopeFixedCommercial 33921 B (Failed 4:
G01 GccHigh, DoD, Custom, P20); mOffNever 31962 B (Failed 2: G02 and G03 othersession, launcher string at pos 253).
The stalled originals are quarantined, not deleted. **No evidence rests on a stalled run:** the other nine rows' logs
are whole (each prints `Total: 417`); mHttp3Logged's test run straddled 11:28 but its log is whole (Failed 1, F05 Http3).

## Every other mutant, against its own clause (logs read)
mIisAllowed F04 rows 1, 2 `No exception was thrown` (refused clause); mIisEitherKey F04 rows 3, 4 throw `setting TOKEN`
(accepted clause); mHttp2Logged / mHttp3Logged F05 one row each `Assert.Single() ... empty` (one-rule clause);
mOffOnFolder G03 folder, launcher string (launcher-TRUE clause); mForbiddenTryLater G02, G03 x2 `Expected: Forbidden
Actual: ServiceUnavailable`; mLauncherIgnoresOff G02, G03 othersession, launcher string; mOffCallsGraph G02 `Expected: 1
Actual: 2` (the Children-unchanged clause). Each row is one span over the four files (`mutants_x211.json` read), none a
constant condition. **The mutants are real; none is decided only by another clause.**

## The diff `d4b212aa..34ccd52e`, read whole (9 files), against the G1 brief
- **Forwarded headers.** `ServerHost.cs:118`-`:125` refuses PORT and TOKEN both non-empty, by `IisPairingTokenKey`,
  before `SuiteHostOptions.Read`; the round 1 refusal (`:113`-`:116`) unchanged. F04 proves both key cases, both singles,
  and that neither value is in the message. A hosting-startup assembly is the one remaining route: see I-2.
- **Malformed headers in logs.** `:80`, `:81` hold Kestrel Http2/Http3 at None beside BadRequests (`:79`); F05 pins all
  five rules by exact category, no provider, no filter. HTTP/1.1 is round 1's F03. Wire rows: UNMEASURED (named, Limits).
- **No-store on a /panel 500.** `:177`-`:184` `UseExceptionHandler` before `:185` `app.Use(PanelPathGuard.InvokeAsync)`,
  writes status 500 only. NS03 green at the head; at BASE status 500 with no Cache-Control (RED PROOFS, `:86`). What the
  pipeline does not write (Kestrel's own answers, exception after start) is named in README Limits.
- **Scopes.** `LibraryWiring.cs:157` `ExtraScopes = [GraphDefaultScopeOf(options)]`, `:173` origin + `/.default`; the
  refusal order is kept (authority first, then Graph). G01 covers all five clouds; P20 pins the composed query
  `openid profile offline_access https://graph.example.test/.default` exactly. The refresh sends the same
  `Options.Scope` (`EntraTokenRefresher.cs:44`, DERIVED; see I-1).
- **Switch-off.** Trigger only `GraphCallException { Kind: HttpStatus, StatusCode: Forbidden }` with `shown is null`
  (`PanelRoutes.cs:205`-`:216`); state is a per-`PanelSession` set under `_sync` (`PanelSessions.cs`), so no
  cross-session leak (G03 othersession; D-2's reordering follows `TokenBroker.cs:100` and is sound). An off session's
  browse answers 403 before any query read or Graph call (`:170`); G02 pins the Graph count. The launcher is the only
  other reader (`:138`). Scan/print of an off app: Q-A4, named.
- **P20:** only the name line and the three scope asserts change (2 lines added).
- **README:** every new sentence I checked is true at source or marked UNMEASURED/general knowledge; the permission
  table and both closing sentences match PERMISSIONS.md section 4 and section 5 (M6 "may revoke permissions") word
  for word in substance; no added non-table line over 117 characters (awk over `diff -U0`, 0 lines).
- Added lines with `Thread.Sleep`, `Task.Delay`, `"""` or `oxpd2`: 0 (control `SwitchOff`: 3).

## Hosted (re-read by GET)
Push run 47020082714 at `34ccd52e`, attempt 1, 4 check runs (linux, windows, rules, secret-scan) all `success`.
Job logs: linux `total: 4419` x2, `skipped: 4`, `failed: 0`, `GUARD: clean (40 files)`, `(38 files; edition oxpd1)`;
windows `total: 4419` x2, `skipped: 21`, `failed: 0`, `GUARD: clean (41 files)`, `(39 files; edition oxpd1)`; rules
`Ran 146 tests`, `UNIT-TEST FLOOR: ran 146, floor 146`, `RULES: clean (1028 files)`. Kit arithmetic: 4401 + 18 = 4419,
1027 + 1 = 1028: equal. CELL-WATCH lines 0. **CodeQL has not run at this head** (no PR yet: push run has no Analyze).
For the PR's merge run on main `e59b171b` (its push run: linux `total: 4472`, `RULES: clean (1050 files)`): expect
total 4472 + 18 = **4490**, rules 1050 + 1 = **1051**, skipped 4/21, guards 40/41 (38/39).

## Findings
### Blocker
None.
### Major
None.
### Minor
- **m-1 README Settings row now incomplete.** `src/Datasec.Suite.Server/README.md:317` says `Suite:Graph:BaseAddress`
  is judged "at the first use of the Graph client"; at the head a `Custom` cloud with no accepted base address is now
  ALSO refused at the first use of the Entra wiring (the first sign-in start or refresh) by that key
  (`Composition/LibraryWiring.cs:157`, `:173`). The code summary says so; the README table does not. Instrument: source
  read. Not a behaviour defect (the refusal names the key only); a one-clause fix for a later docs pass.
- **m-2 NS03's header value at the head is not in STATUS.** The kit's NS03 row asks for the whole Cache-Control value
  to be copied into STATUS; the green run prints it only on failure, and STATUS has it only via the mHandler503 log
  (`Cache-Control is no-store`). `tests/Datasec.Suite.Server.Tests/PanelNoStoreCellTests.cs:85`-`:87`. Records only.
### Info
- **I-1** (landed, `d9f89115`): `src/Datasec.Suite.Identity.Entra/README.md:52` and `EntraTokenRefresher.cs:8` say the
  refresh sends "the base scopes"; the code sends `Options.Scope`, base plus extras (`EntraTokenRefresher.cs:44`), so
  the refresh asks `.default` too. No Server cell pins the refresh's scope text (UNMEASURED at the composed host).
- **I-2** (landed behaviour, G1 brief's "a hosting startup"): `ASPNETCORE_HOSTINGSTARTUPASSEMBLIES` is not refused or
  named; it needs an assembly the host can load, and none ships (`hostingstartup` 0 names over the seat's four publish
  outputs; `HostingStartup` 0 in `src/`). Anyone able to place one already controls the host. Records note.
- **I-3** The exception handler logs the exception at Error in its own category (GENERAL KNOWLEDGE, kit D3); the same
  exception was logged by Kestrel before, so no new exposure. Non-panel 500s now also carry the handler's cache
  headers (Q-A3 note), stricter.
- **I-4** STATUS line 1 still reads `PROGRESS B2523A-X211: PENDING` beside a READY last line; DEVIATIONS lists D-8
  before D-7. Records only.
- **I-5** Once off, OneDrive stays off for the session even if an administrator grants later (by design, D5(a)); a new
  sign-in restores it.

## Answer to the commission
No Blocker or Major is introduced. Overlap with PR 150: none; the head merges cleanly (behind 1, disjoint paths).
mHandler503 is MATCH (superset): every extra [FAIL] fails on the 500/503 status alone. The four re-run rows match on
non-empty logs. The rebase changed no line a mutant edits (product blobs byte-identical, hash-matched to the mutant run).

GATE B2542: GO WITH FINDINGS @ 34ccd52
