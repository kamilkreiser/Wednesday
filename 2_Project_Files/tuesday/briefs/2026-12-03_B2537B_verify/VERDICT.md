# G1 REVIEW, lane B: device-code admin sign-in in the Microsoft sign-in module (read-only reviewer, Opus 5.5)

Reviewed 2026-12-03 from 13:19 AEDT. Head `2fa0ba9d0df38e536a5a47c3e76c7fa072d61333` on `b2531d/x217-entra-device-code`.

## What was re-read by GET (GH_CONFIG_DIR of OXPd_2, `gh api -X GET` only)
- `git/ref/heads/b2531d/x217-entra-device-code` = `2fa0ba9d...1333`; `git/ref/heads/main` = `d4b212aa78225eded6ff12fcd648bd47ba214a58` (= stamp S2).
- `commits/2fa0ba9d`: one parent `d4b212aa...`; author and committer `kamil.kreiser@datasec.com.au`; 9 files, all `added`
  (63+44+85+52+432+20+93+145+347 = 1281 insertions, 0 deletions). Subject starts `OXPd sign-in:`; body ends with the
  Co-Authored-By line; no seat id, B-number or person's name in the message.
- `compare d4b212aa...2fa0ba9d`: `ahead_by 1`, `behind_by 0`, status `ahead`, 9 files.
- Check runs at the head: 4, all `completed success` (windows, secret-scan, linux, rules; started 01:51:08Z = 12:51:08 AEDT).
  Workflow run 47014940023 `ci`, event push, attempt 1, success. Open pull requests: 0.
- Job logs (into this folder's `hosted/`, `--allow-escape-sequences`): linux `total: 4438` x2, `succeeded: 4434`, `skipped: 4`,
  `failed: 0`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (40 files)`, `GUARD: clean (38 files; edition oxpd1)`; windows
  `total: 4438` x2, `succeeded: 4417`, `skipped: 21`, `failed: 0`, `GUARD: clean (41 files)`, `(39 files; edition oxpd1)`;
  rules `Ran 146 tests`, `UNIT-TEST FLOOR: ran 146, floor 146`, `RULES: clean (1036 files)`; secret-scan both
  `PLANTED-CONTROL` lines rc 1, `no leaks found` on the real scans, `NEUTRAL-SCAN: ... objects of this commit not among them 0`.
- Arithmetic against the kit and S2: 4401 + 37 = 4438 (equal); 1027 + 9 = 1036 (equal); 4438 - 4 = 4434 and 4438 - 21 = 4417
  (equal); guards 40/41 and 38/39 (equal BASE's); unit/floor 146/146 (equal). STATUS `HOSTED 2fa0ba9d...: PASS` is TRUE.

## The diff `d4b212aa..2fa0ba9d`, read whole (git show in the seat's clone, read verbs only)
`git diff --name-status --no-renames` prints exactly the nine `A` rows of THE OWNED PATHS; nothing outside
`src/Datasec.Suite.Identity.Entra/DeviceCode/` and `tests/Datasec.Suite.Identity.Entra.Tests/DeviceCode/`; no csproj, lock,
slnx, props, README of the module, build or .github path. `"""` in added lines: 0.

### Frozen properties against the code (D1 to D7)
- D1 `DeviceCodeOptions.cs:23-43`: host/tenant/client judged by `new EntraOptions(...)` (exceptions pass through); resource
  https, no user info/query/fragment, path `/` else `ArgumentException(nameof(resource))`; `ScopeSuffix` `:13`; `Scope` `:42`
  = origin + `/.default`; `DeviceCodeAddress` `:40`; `TokenAddress` = EntraOptions' `:41`; bounds `:73-75` as frozen. HOLDS.
- D2 `DeviceCodeSignIn.cs`: constants `:20-29` as frozen; start form `client_id` then `scope` only `:65-67`; 200 read under
  the bound BEFORE parse (`ReadBoundedAsync :382-421`: declared length, then read cap); JSON depth 8, no duplicates `:32`;
  field rules `:169-208` as frozen; `message` not read; life = min(expires_in, MaxWait) `:211`; deadline by timestamp `:214`.
  Wait: take by `Interlocked.Exchange` (`DeviceCodePrompt.cs:48`) before anything is sent `:96-99` (two concurrent waits:
  one gets `AlreadyUsed`); `DelayAsync` BEFORE every poll `:106`; deadline test after the wait, no request `:107-110`; poll
  form exactly `grant_type`, `client_id`, `device_code` `:112-115`; word table `:124-147` exactly as frozen (only pending and
  slow_down loop; slow_down grows the interval for every later wait `:132`); grant reads only `access_token` and `expires_in`
  `:241-254`. Send `:282-379`: form content type, `Accept: application/json`, no Authorization header set, no credential;
  `WaitAsync(RequestTimeout, time, token)`; 3xx Redirected; non-200/3xx/400/401 UnexpectedStatus; start 400/401 Refused
  `:71-74`; caller cancel rethrown; other cancel TimedOut; form bytes zeroed `:311`; reply bodies zeroed `:80`, `:151`;
  prompt's device-code bytes zeroed in `finally` `:155-158`. HOLDS (Minor M1 to M3 below).
- D3 `DeviceCodePrompt.cs`: internal ctor, public `UserCode`, `VerificationUri`, `ExpiresAt`; `ToString` fixed `:45`. HOLDS.
- D4 `DeviceCodeGrant.cs`: `IGraphTokenSource`; `GetTokenAsync` throws `Expired` at or after `ExpiresAt` `:31`;
  `GetNewTokenAsync` always null `:40`; `ToString` fixed `:43`; token never read. The added `TimeProvider` ctor argument is
  the seat's D-4 (internal, needed for the expiry). HOLDS.
- D5 `DeviceCodeException.cs`: enum members in the frozen order; sealed; internal ctor; fixed message per reason; no inner
  exception. HOLDS.
- D6 `IDeviceCodeDelay.cs:14-19`: the one `Task.Delay(delay, time, cancellationToken)`. HOLDS.
- D7 `README.md`: 93 lines, 0 over 117 characters outside tables (awk); sections as frozen. Every new sentence checked at
  source: TRUE except `README.md:61` "every body buffer are cleared after use" and `:13-14` / `:53-54` on the device code
  (see M1, M2). The A3 citation (section 4.2.1, lines 114 to 116) is TRUE (`A3...md:110` is the 4.2.1 heading; `:114-116`
  are the three lines). RFC sections 3.1, 3.2, 3.4, 3.5 are cited for what those sections hold.

### The cells against the kit's table
DC01 to DC15 assert what THE NEW CELLS freezes (labels, arrangements and assertions). Deviations are the seat's own and
named: DC08 scripts 20 pending answers instead of an unbounded "every poll" (D-2); DC14's second option row is 7200 s
(= 2 hours; xUnit1025). DC05 reads `GraphToken.Value` by reflection as frozen. Counts: 10 `[Fact]` + 27 rows = 37.

### The mutants (`gate/mutants_x217.json`, the 15 `logs/mt-*.log` of the second run, read)
Each row is one span with OLD and NEW as THE MUTANTS describes; each `mt-` log is non-empty and holds its expected cell's
`[FAIL]`. Assertion that went red, by log:
mScopeWithBase DC01 scope equality; mStartNoClientId DC01 form names; mCredentialSent DC05 poll form names
(`client_secret` at index 1); mNoWait DC05 `Waits` `[]`; mDefaultIntervalOne DC04 `Waits` `[1 s, 1 s]`; mSlowDownIgnored
DC06 `Waits` `[2,2,2,2]`; mPendingRefused DC05 the grant (Refused thrown); mExpiredWordRefused DC07 reason (Refused for
Expired); mMaxWaitIgnored DC09 `ExpiresAt` (00:15 for 00:01); mGrantNeverExpires DC13 after clause (no exception);
mIntervalZeroAccepted and mHttpVerification DC02 their rows (no exception). mDeclinedLoops, mReusable, mDeadlineIgnored:
red on `Assert.ThrowsAsync<DeviceCodeException>` because the fake's script ran out (`InvalidOperationException: the script
has no answer for request 2/2/21`); see I1.
Red proof (`logs/s4-red-proof.log` per STATUS): 32 failed = DC01 1 + DC02 8 + DC03 4 + DC07 6 + DC15 4 + nine other Facts;
95 - 32 = 63 = 58 landed + DC14's 5 rows (arithmetic equal to the prediction).

### The security-service stall (11:28:23 to about 12:43)
Log mtimes (`ls -lT` of the lane's `logs/`): BASE runs, COMPILE FIRST, the red proof, the 15-row compile pass (to 11:15:44)
and the Step 5 whole solution (to 11:21:53) all ended BEFORE 11:28:23. The first mutant run (`s5-mutants.out`, 11:59:08)
produced no test log and is superseded; the second run's 15 `mb-`/`mt-` logs are 12:47:43 to 12:48:14; THE CHAIN
12:48:40 to 12:50:50; the commit 12:50:55; the hosted run 12:51 to 12:56. **No evidence the verdict rests on comes from a
stalled run.**

## Findings
**Blocker: none. Major: none.**

The ruling's test (card `datasec-oxpd-device-code-admin-registration-1203` = a, "Yes, device code for the admin registration
sign-in only"): `git grep -n -i -E 'device.?code'` over `src` and `tests` at the head, outside the two `DeviceCode/`
folders, prints only four README lines (Entra README `:39`, `:116`, Panel README `:82`, SignIn README `:104`), and
`DeviceCodeSignIn` occurs in no file outside them. No route, host, user sign-in or other code path reaches the device-code
grant at this head, so nothing other than the (future) admin registration sign-in can reach it. Not a Blocker. See M4.

- **Minor M1** `src/Datasec.Suite.Identity.Entra/DeviceCode/DeviceCodeSignIn.cs:406` (source read): the read buffer is zeroed
  on `IOException`, `HttpRequestException`, `ObjectDisposedException` but NOT on `OperationCanceledException`, which is how
  the time-out (`stop.Cancel()`, `:293`) and the caller's cancel end a read; so `README.md:61` "The form bytes and every body
  buffer are cleared after use" is not TRUE on those two paths. No cell. Fix: widen the filter or zero in a `finally`.
- **Minor M2** `DeviceCodeSignIn.cs:177` and `:215` (source read): the device code is materialised twice as a managed
  `string` (`d.GetString()`) before its byte copy is made; those strings cannot be cleared. A prompt that is never waited on
  is never cleared (`DeviceCodePrompt.cs:51` is called only from `WaitAsync`'s `finally`). `README.md:13-14` and `:53-54`
  ("never leaves the module", "cleared when the wait ends") are TRUE of the byte copy only; say so in the Limits.
- **Minor M3** `DeviceCodeSignIn.cs:369-377` (source read against D2 (b) and (c)): a 400/401 whose body read fails
  (transport error or over the bound) is answered as `Refused`, not `TransportFailed`. D2 (b) ("a body that does not read ->
  Refused") and D2 (c) ("a body read failure is TransportFailed") disagree; the seat took (b) without a DEVIATIONS line. The
  wait ends either way; no cell decides it.
- **Minor M4** `DeviceCodeOptions.cs:23-42`, `src/Datasec.Suite.Server/Datasec.Suite.Server.csproj:11` (source read,
  `git grep`): the "admin registration sign-in only" fence is convention, not code: the types are public in an assembly the
  Server references, and any https origin is accepted as the resource (a Graph origin would yield a device-code Graph
  token). `S/README.md` describes the admin registration use but does not state the ruling as a rule. Not reachable at this
  head (zero callers). The host-wiring lane's gate must check that the one call site is the admin registration route and
  that the resource is the print resource; a README sentence stating the ruling would carry it.
- **Info I1** mutants `mDeclinedLoops`, `mReusable`, `mDeadlineIgnored` (`logs/mt-*.log`): each is killed by the scripted
  fake running out (a non-`DeviceCodeException`) on the cell's `Assert.ThrowsAsync<DeviceCodeException>` line, not by its
  reason or count clause. That is the clause the kit named for mDeclinedLoops and (by guard cancel) mDeadlineIgnored; the
  `Waits`/`Requests` clauses that follow would also fail. Real mutants; recorded only.
- **Info I2** order of Step 6/7 (log mtimes): `s7-checks.out` 12:48:42 precedes `s6-build` 12:48:47 to `s6-unittest`
  12:50:50; the staged tree did not change between (STATUS `cmp`), so no effect.
- **Info I3** `DeviceCodeSignIn.cs:344` with a host handler that follows redirects: a 307/308 would replay the form (with
  `device_code`) to the new address before this code sees a status. `README.md:75` tells the host not to follow
  redirects; the host-wiring lane must compose it so.
- **Info I4** the Entra module README `:39` and `:116` still say no device code is built (Q-D2, named in the lane README
  `:93` and FOR RECORDS).
- **Info I5** CodeQL: no pull request exists, so the head has 4 check runs and no CodeQL result; the pull request's CodeQL
  is still to be read before landing.

GATE B2537B: GO WITH FINDINGS @ 2fa0ba9
