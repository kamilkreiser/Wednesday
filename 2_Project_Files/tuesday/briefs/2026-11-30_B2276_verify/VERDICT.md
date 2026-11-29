GATE B2276: GO WITH FINDINGS @ cb5c60e on main ca735b7

Gate G1, OXPd lane N1 round 1 of 2, Microsoft sign-in on the OXPd 1.x route (kit B2259, seat X125; S4: Q1 "a" and
Q3 "a" IN WORDS, Q2 and Q4 to Q10 as stamped; ANSWER-1, -2 and -3 applied). One Opus reader (claude-opus-5-5),
in-session, read-only, for Tuesday s344. Read whole: the commission, the B2273 form (commission and folder), the kit
(282 lines, four pages), its three answers in order, the seat's STATUS (444 lines, DEVIATIONS first), and the 21 files
of `ca735b72..cb5c60e8`. Clock: first `date` 01:51:52, last read of main and the branch 02:07:42 AEDT 2026-11-30.

Head `cb5c60e8425cabae3454847dabf881e6439cc4f5` on `b2259/x125-n1-signin-route` (matching-refs/heads/b2259: ONE row;
control `heads/b22` 19 rows), ONE commit, one parent `ca735b72` (PR 87, = main at every gate read), tree
`f6320caa9dd9a8f49a1388cc964a6227647e3dc0` (gh api GET and the gate clone agree; 889 files); 21 rows, 6 A and 15 M;
2653 insertions, 95 deletions; message = the seat's `scratch/commit-message.txt` byte for byte (357 bytes, `cmp` rc 0).
compare main...head: ahead 1, behind 0, 21 files. Open pull requests 0 (the newest, 87, merged). Open code-scanning
alerts 0. The head's only workflow run is its push run 46274079302 (success).

Measured 01:51 to 02:07 in scratch `fleet/state/s344/g2276/`: a `git clone --no-hardlinks` of the seat's clone,
detached at the head; the seat's tools copied by `shutil.copy2` (8 files, each sha256 equal to THE TOOLS, S8 and the
two rows files of STATUS); two more scratch clones for the probes (`probe/clone`, `probe/stray`), built and run through
the runner v3 copy in the gate's own lane folder (6 heavy jobs, one at a time, slot 1 each time, no slot held at the
end: `ls .tools/wave1*` matched nothing). No write to the project checkout, the seat's lane, GitHub or Jira; no az; no
Microsoft or device host; no read of `4_Credentials/` contents; HTTP only `gh api -X GET`. Nothing deleted (the
gitleaks control moved to `g2276/_quarantine/`). No mail, no card, no PR.

## Re-measured by the gate (instrument named; outputs in evidence-runs.txt)

- **Diff** (`git diff --name-status ca735b72 cb5c60e8`): the 20 paths of THE OWNED PATHS plus
  `tests/Datasec.Suite.Server.Tests/HostCellTests.cs` (H12, ANSWER-1 item 1). `git diff --quiet` rc 0 over `.github`,
  `build`, the slnx, both props, `global.json`, `NuGet.config`, `.gitignore`, `contracts`, `deploy`, `packaging`,
  Identity.Entra, Sessions, Graph, Adapters.Oxpd1 and Panel (control: `src/Datasec.Suite.Server` rc 1). Project and lock
  files changed: the Server csproj (ONE `ProjectReference` line) and the two lock files of THE OWNED PATHS; parsed
  against `ca735b72`, each gains exactly the `datasec.suite.identity.entra` Project entry (and, for the test lock, the
  one `Datasec.Suite.Identity.Entra` line of the Server's entry), nothing removed or changed. `Callbacks/` folders: no row.
- **Landed cells (P9 plus ANSWER-1):** by reading the diff, every changed landed line is A01 to A10's credential
  argument, A05, A07 and W10 rewritten, A03 (ANSWER-1 item 2, the exact three-pattern set then the agent route by its
  exact pattern), H12 (one line), and `AgentRig.cs`'s credential issue and checked endpoint; `AuthenticationAgentTests.cs`
  adds lines only (G10 to G12). `NotWiredAgentHandler` and `NotWiredTokenRefresher`: 0 files at the head, 3 and 2 at
  `ca735b72` (`git grep -c`).
- **Words and secrets:** `words.py --control` 13 of 13; `words.py` over the 2653 added lines and the commit message
  `WORDS: clean (2 files)`; `B2nnn`, `X1nn` and lane-name shapes 0 in both (control fired 1, 1, 4). URL hosts in the added
  lines: `www.hp.com` 4 and `www.w3.org` 1 (schema namespaces), `127.0.0.1:0` 2 (the rig), the rest under `example.test`
  (control `login.microsoftonline.com` found). `AllowAutoRedirect = true`, `DefaultRequestHeaders.Authorization`,
  `Console.Write`, `InternalsVisibleTo`, `Thread.Sleep`, `Task.Delay`: 0 each in the added lines (control
  `AllowAutoRedirect = false` 1). gitleaks 8.30.1: control rc 1 (2 found), `gitleaks dir` of the gate clone
  `--ignore-gitleaks-allow` rc 0, `gitleaks git --log-opts ca735b72..cb5c60e8` rc 0.
- **Hosted** (`hosted3.py`, gate run, GET only): `HOSTED cb5c60e8...: PASS` at `--total 3462 --rules 889
  --guard-linux 32 --guard-windows 33` (run 46274079302, four jobs attempt 1, no other check run; linux succeeded 3458
  skipped 4, windows 3441 / 21; RULES 889; secret-scan's proof lines all present); control `--total 3463`: `FAIL 4`, rc 1.
  Main `ca735b72`: PASS at 3408 / 883 / 30 / 31, its check runs Analyze (actions, csharp, python), linux, rules,
  secret-scan, windows all success; code-scanning analyses at `ca735b72` csharp, actions, python results_count 0.
- **The moved guard counts (ANSWER-3):** the hosted logs print `GUARD: clean (32 files)` and `GUARD: clean (33 files)`
  against main's 30 and 31; the seat's file lists (STATUS:287 and :325, RELAYED) add exactly
  `Datasec.Suite.Identity.Entra.dll` and `.pdb` per leg, none missing. Consistent with BASE pairing each Datasec dll
  with its pdb (RELAYED).
- **Red first:** the seat's `redfirst-build.log` holds 8 `error CS` lines (CS0246 `Oxpd1SignInFlow` x2; CS0117
  `EntraTenantIdKey`, `EntraClientIdKey`, `EntraAuthorityKey` x2 each): a compile error over the Server test project,
  red for S01 to S19 by the kit's rule. See I3.
- **Mutants** (the seat's two runs, read; not re-run): every row's OLD occurs exactly once in the head's file (21 rows
  over two files; `mEmailUnchecked`'s NEW is a prefix of its OLD, so it also occurs once: harmless). Each
  `applied: ... sha256 <pre>` equals the sha256 of that file at the HEAD (21 of 21): the runs, made before the rebase,
  judged the head's bytes. First file (`0828ffcd...`): `MUTANTS: 17 of 19 MATCH` (mNoHandle and mNoHandleAgents
  `BUILD-FAILED`, CS8518, the seat's row text). Second file (`030eab10...`, ANSWER-2): `MUTANTS: 2 of 2 MATCH, 2 of 2
  undone equal`. Every `mt-*.log`'s `Total:`/`Failed:` and red cells equal the run's verdict line (the two mNoHandle
  logs are the second run's: the first run's lines for them stand only in `mutants-run.out`). Each mutant breaks the
  behaviour its kit line names; extra reds are inherent (mNoCallerCheck reddens every A-cell that needs a real handler,
  mUnknownSucceeds S09, mNoBound S08, mNoHandle S16, mNoHandleAgents G12).

## The gate list (the kit's FOR TUESDAY "THE GATE"), each by reading the head and by the cells or probes named

- **A sign-in without one valid header:** none. `StartAsync` answers 403 over plain HTTP first, then requires
  `Headers[ContextHeader].Count == 1` and HP's nonce rule (the landed `IsNonce`) before anything is started; no read of
  the query, the address or a body (S02 seven shapes, S19; mutants mNoNonceCheck, mQueryContext). BUT the route checks
  no device credential: any HTTPS client that knows a context id can start (and replace) its sign-in: M1.
- **A code redeemed twice or for a state this host did not start:** none. The callback takes the state from the flow
  FIRST (`_states.Remove`), and `EntraSignIn.CompleteAsync` removes its own entry before it redeems (S05, S06; mutant
  mStateKept; probe P2: a callback after its post-prompt answered Failed is 400 with 0 token requests).
- **`Succeeded` for an unfinished, cancelled, failed, expired or spent context, twice, or to an unchecked caller:** none
  for an unchecked caller (S10, S12; the route only calls `Oxpd1CheckedAgentEndpoint`) and none twice (`Take` removes
  under the one lock; S09). Unfinished, cancelled, failed, expired: Failed or Canceled (S07, S08, S17). BUT the outcome is
  bound to the context id, not to the state the callback took: a stale callback's completion lands on a newer sign-in
  of the same context (probe P3): M2.
- **A body byte read before the caller's check:** none. The checked endpoint calls `TryVerify` before it hands the
  body on (Callbacks, landed); the route wraps the body in `ReadMark` only to choose 503 or 400 (S12 `throwingbody`:
  0 reads; its control 1 read).
- **A token, code, state, nonce, handle, context id, name or e-mail in a log, a page or an exception text:** none at
  the host's configuration (S16 at Trace; probe P4 `none` and `category`: 0 lines holding the code or the state; every
  `ToString` is a fixed mask; every exception text fixed). BUT a provider-scoped logging rule re-enables the hosting
  lines that hold the callback's query (probe P4 `provider`: the code on 2 lines, the state on 2): M3.
- **The `Location` steered by the request:** no. It is `start.Address.AbsoluteUri` from `EntraSignIn.Begin` alone
  (S19 with `?next=` and a foreign Host; mutant mOpenRedirect).
- **The token client following a redirect or carrying a default header:** no. One `SuiteHttp` handler,
  `AllowAutoRedirect = false`, `UseCookies = false`, registered as THE `HttpClient` that the Entra token client and the
  Graph client take; no default header (W10; Entra's own client refuses a 3xx as `Redirected`, by reading).
- **The bounds:** the flow 64 contexts x 10 minutes (S15, S08 `expired`), 6 starts per caller per 60 s (S14), at most
  1024 callers tracked, the 4 s handler bound with no HTTP call in the post-prompt (S08 timing; the handler reads only
  the flow and the broker). The count bound is masked by Entra's equal `MaxPending` (ANSWER-1 item 4, a named limit;
  mNoBound breaks the time bound only).
- **A fake asserting a Microsoft or device behaviour as fact:** none found. Every fake and every cell summary says
  "an ASSUMPTION of the cell", the README marks every Entra, Graph and device behaviour UNMEASURED, and HP's facts carry
  their source. Two code comments state .NET behaviour as fact: the hosting filter comment (M3) and the README's "a
  `POST` is answered `405` by the framework" (measured by S02 `post`: not a finding).

## The welcome probes (gate's `GateProbe.cs`, scratch copy only; `p-t-server` `Total: 112, Errors: 0, Failed: 0`: the 102 landed and new cells plus 10 probe rows)

- **D14, a context id valid for one device posted by another (P1):** device B (a second credential issued by the host's
  own `Oxpd1CallbackCredentials`) posts device A's COMPLETED context: `200 Succeeded`, the user's UPN in the body, the
  session held under B's key and not A's; A's own post-prompt then `Failed`. That is exactly the README's limit ("a
  post-prompt from ANY device whose credential checks, naming a completed context id, is answered for it"). **The
  limit is stated; the code reaches wider than the sentence** (M1): P1b, device B's post-prompt of A's STARTED context
  answers `Failed` and cancels A's sign-in (A's callback then 400, 0 token requests, A's post-prompt `Failed`); P1c,
  device B's sign-out notification naming A's completed context drops it (A's post-prompt then `Failed`); P1d, a second
  start of the same id from a client with NO credential replaces the first (the first state's callback 400) and the
  device's post-prompt answers `Succeeded` with the SECOND sign-in's user.
- **A callback after its post-prompt answered Failed (P2):** post-prompt of a started context `Failed`; the callback
  then `400`; token requests 0, Graph requests 0; a second post-prompt `Failed`; no session; flow count 0. As STATUS
  OUTSIDE THE FRAME (iii) says.

## ANSWER-1's changes

- **H12:** the one line, `"Datasec.Suite.Identity.Entra"` between Graph and Jobs; nothing else in the cell changed.
- **A03:** as ANSWER-1 words it (the sorted ordinal SET of `/oxpd1` patterns equals the three; then `Assert.Single`
  by the exact agent pattern; POST only, GET 405 and deeper 404 kept; the `/oxpd2/...` control kept). **Planted by the
  gate:** `app.MapGet("/oxpd1/stray", () => "stray")` in a second scratch copy (`probe/stray`, one line, `git diff` shown
  in evidence): `st-build` 0 Warning(s) 0 Error(s); `st-t-server` rc 1, `Total: 102, Failed: 1`, the one red A03
  (`Collections differ`, Actual holds `/oxpd1/stray` at position 3). Control: the same cells at the head, `Failed: 0`.
- **mNoHandle two rows / second rows file:** above (Mutants).
- **The hosting-log filter control run:** the seat's `fc-t-server.log` (read): `Total: 102, Errors: 0, Failed: 1`, the
  one red `SignInCellTests.S16`. The filter is load-bearing; the README Limits line it earned is present ("Request
  logging of the framework's hosting category ... is set to `Warning` so a callback's query never reaches a log:
  measured, cell S16 is red with that one line removed"). Its "never" is wider than measured: M3.

## Findings

**Blocker:** none. **Major:** none.

**Minor**
- **M1 (D14 is stated, but the prompt page's reach is wider than the README's sentence).** FOUND: `StartAsync` checks
  no device credential and `Oxpd1SignInFlow.Start` replaces a held context; `PostPromptAsync` and `SignedOutAsync` act
  on any context id for any checked device. TESTED: probes P1 (the stated limit, holds exactly), P1b, P1c, P1d (each
  wider). NOT TESTED: the 64-context bound filled by unauthenticated starts from two addresses (DERIVED: 6 a minute per
  address for 10 minutes is 60 per address), and how a device's nonce could leak (only from the device's own TLS
  traffic to this host, D14). HOW: `GateProbe.cs` P1 to P1d through the landed `SignInRig` (results.txt lines P1 to
  P1d); positive control P1's `Succeeded` and the session under B; negative control each row's A-side `Failed`. No real
  device reaches this yet (a device's agent calls are 401 until the writer lane). Fix in round 2 or the writer lane:
  name the wider reach in README Limits (replace by an unauthenticated start, cancel or drop by another checked device,
  exhaustion of the 64 bound), and bind a context to its device when Q9's IPQFS lands.
- **M2 (an outcome is bound to its context, not to the state its callback took).** FOUND: `Complete`, `Cancel` and
  `Fail` take only the context id; `Ending` finds whichever entry of that id is taken and open. TESTED: probe P3 at the
  flow (start s1, take s1, start s2 for the same id, take s2, redeem s1 and `Complete`, then redeem s2 and `Complete`):
  `Take` gives `Completed` with the FIRST (stale) sign-in's user; the second grant is disposed. NOT TESTED over HTTP (it
  needs a slow token answer the fakes cannot script). HOW: `GateProbe.cs` P3; control: the second `Complete` alone would
  complete (S04). Impact: the post-prompt may answer an earlier sign-in's identity after the user started again. Fix:
  pass the taken state to `Complete`/`Cancel`/`Fail` and end the entry only when its `State` matches (a THE CODE
  signature change, so a kit text in round 2).
- **M3 (the hosting-log filter yields to a provider-scoped configuration rule).** FOUND: `ServerHost.cs` adds
  `AddFilter("Microsoft.AspNetCore.Hosting.Diagnostics", LogLevel.Warning)` with the comment "whatever the configuration
  names for the category", and the README says the query "never reaches a log". TESTED: probe P4 with three
  configurations: none (hosting lines 2, code 0, state 0), `Logging:LogLevel:<category>=Information` (2, 0, 0),
  `Logging:Datasec.Suite.Server.Tests.LogCapture:LogLevel:<category>=Information` (hosting lines 6, the code on 2 lines,
  the state on 2). NOT TESTED: the console, event-log and Windows-service providers' own names (the same rule form
  applies, by the framework's provider-rule selection: general knowledge, UNMEASURED). HOW: `GateProbe.cs` P4 via a
  one-parameter `extra` arguments seam added to the scratch copy's `SignInRig` (test file of the copy only). The host
  ships no settings file, so nothing leaks unless a deployment writes that rule. Fix: say so in the README Limits and
  the comment (a provider-scoped rule for the category re-enables the lines), or keep the code out of any logged URL.
- **M4 (a Graph `me` answer with a lone surrogate escape answers 500, not the closing page).** FOUND: `ReadUserAsync`
  catches `JsonException` only; `JsonElement.GetString()` throws `InvalidOperationException` for `"\ud800..."`. TESTED:
  probe P5: callback `500`, not the closing page; the post-prompt `Failed`, no session, the grant disposed (the
  `finally`); the one Error line is Kestrel's "An unhandled exception was thrown by the application.
  System.InvalidOperationException: Cannot read incomplete ..." with 0 lines holding the code, state, context or token.
  NOT TESTED: other shapes that throw outside `JsonException`. HOW: `GateProbe.cs` P5, FakeGraph body
  `{"userPrincipalName":"\ud800x@example.test"}`; control S17 `notjson` (closing page). D4 says every failed user read
  answers the fixed closing page. Fix: catch `InvalidOperationException` with `JsonException` in the parse block.

**Info**
- I1: per caller = the connection's remote IP address (Q6); behind a NAT or a proxy every device shares one caller (6
  starts a minute in all). No forwarded-for header is read (by reading; not tested).
- I2: S13 answers a missing Entra setting `500` (the framework's unhandled-exception status) with no `Location`; the
  kit says "a refusal" and the cell asserts 500 (measured by the cell).
- I3: red first rests on the compile error alone (allowed by the kit). STATUS's "SignInCellTests on 0 lines" of the
  executable's log has no control: the log names cells only when they fail (the gate's count: `SignInCellTests` 0,
  `AgentRouteCellTests` 0 in the same log).
- I4: the fake id token carries no signature and the landed Entra reader takes it (S04 green): the reader checks claims,
  not a signature, for a token read straight from the token address (by reading the fake; Entra is lane N5's).
- I5: the seat's DEVIATIONS 1 to 14 read and sound: the `file`-local `DeferredRefresher` (keeps W07, no member added);
  the `SuiteHttp` client registered as `HttpClient` (one landed line of `LibraryWiring.cs` changed, inside the owned
  path); `ReadMark` for 503 versus 400; the hash store's hex SHA-256 names; the 1024-caller cap; `"S" + "256"`;
  `RawHttp` for two header lines; check 10's allow-list widened to `127.0.0.1` (the rig's loopback; the gate's own scan
  agrees); ANSWER-1 to -3 named.
- I6: ci.yml at `ca735b72` also triggers on `workflow_dispatch` (line 9) besides push and pull_request.

## Not run by the gate

The whole-solution test, the publishes and the release guard (the hosted run is read), the mutants' heavy jobs (the
seat's logs are read), CodeQL (the pull request's own run; landing.txt step 3). Any device, panel browser, tenant or
Microsoft host: how a real M577 sends the prompt page's first request, follows the 302 and runs the closing page's
script, and how Entra and Graph answer, stay UNMEASURED.
