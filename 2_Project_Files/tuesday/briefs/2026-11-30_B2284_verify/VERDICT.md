GATE B2284: GO WITH FINDINGS @ 338f49e on main ca735b7

Gate G1, OXPd lane N1 ROUND 2 OF 2, Microsoft sign-in on the OXPd 1.x route: gate B2276's M1 to M4 (kit B2280 r2,
seat X131; S4: Q1 the state, Q2 "a" and Q3 "a" IN WORDS, Q8 by amendment 2; ANSWER-1 applied to BASE's hosted read
only). One Opus reader (claude-opus-5-5), in session, read-only, for Tuesday s344. Read whole: the commission, gate
B2276's commission and VERDICT.md (its folder's landing.txt, FOR-RECORDS.md and the four short texts as the form), the
kit r2 (223 lines, three pages), its ANSWER-1, the seat's STATUS (417 lines, DEVIATIONS first), and the six files of
`cb5c60e8..338f49e8`. Clock: first `date` 03:51:47, last read of the origin 04:09:55 AEDT 2026-11-30.

Head `338f49e8d18a92d421480a3c52edc824fa0750db` on `b2280/x131-n1-round2` (matching-refs/heads/b2280: ONE row;
control `heads/b22` 20 rows), ONE commit on top of round 1 `cb5c60e8` (one parent each; round 1's parent `ca735b72`
= main at every gate read), tree `6e4f5e93c333360b5e128fe55f950a62e3d83944` (gh api GET and the gate clone agree; 889
files). compare cb5c60e8...338f49e8: ahead 1, behind 0, 6 files, all `modified`, 267 additions and 29 deletions (gh
api and `git diff --stat` agree). compare main...338f49e8: ahead 2, behind 0, 21 files (6 A, 15 M; 2891 insertions,
95 deletions). Message = the seat's `commit-message.txt` byte for byte (319 bytes, compared in-process). Open pull
requests: 88 only (round 1, open, not merged). Open code-scanning alerts repository-wide 0; on `refs/pull/88/head`
two, #4 and #5. The head's only workflow run is its push run 46285566009 (success); no CodeQL check (no pull request).

Measured 03:51 to 04:10 in scratch `fleet/state/s344/g2284/`: a `git clone --no-hardlinks` of the seat's clone,
detached at the head; the seat's nine tools copied by `shutil.copy2` (9 of 9 sha256 equal to THE TOOLS and Stamp S8);
a second scratch clone (`probe/clone`) holding the gate's probe file and a two-member seam in its `FakeGraph`, built and
run through the runner v3 copy in the gate's own lane folder (9 heavy jobs, one at a time, slot 1 each time, lock waits
0; no slot held at the end: `ls .tools/wave1*` matched nothing). No write to the project checkout, the seat's lane,
GitHub or Jira; no az; no Microsoft or device host; no read of `4_Credentials/` contents; HTTP only `gh api -X GET`.
Nothing deleted (the gitleaks control moved to `g2284/_quarantine/`). No mail, no card, no PR verb.

## Re-measured by the gate (instrument named; outputs in evidence-runs.txt)

- **THE CHANGE:** the six BEFORE hashes (`git show cb5c60e8:<path> | shasum -a 256`) and the six AFTER hashes
  (`shasum -a 256` of the gate clone at the head) equal the kit's table, 12 of 12. `git diff --quiet ca735b72 338f49e8`
  rc 0 over `.github`, `build`, the slnx, both props, `global.json`, `NuGet.config` (control `src/Datasec.Suite.Server`
  rc 1).
- **StartAsync is byte for byte round 1's** (a program cutting each method with its summary from both blobs):
  `StartAsync` R1 lines 66-112, HEAD lines 66-112, sha256 `0e1c9ba2f1bd533d...` both, EQUAL; control `CallbackAsync`
  DIFFERENT (R1 114-167, head 114-168); the first 119 lines of `SignInRoutes.cs` equal. `git diff -U0` first hunk
  `@@ -120 +120,2 @@`. So alerts #4 (`SignInRoutes.cs:75`, columns 14-37, `context.Request.IsHttps`) and #5 (`:82`,
  columns 13-29, `lines.Count != 1`) sit on unchanged lines (alert instances read by `gh api`).
- **Red first** (the seat's logs, read): `t-redfirst.log` `Total: 111, Errors: 0, Failed: 5`, the five `[FAIL]` rows
  S21 and S22 x4; `Not found: "person0001@example.test"` at line 94; `Actual:   InternalServerError` 4 lines. S23 named
  on 0 lines of that log (control: the log names cells only when they fail, B2276 I3; 5 FAIL rows = Failed 5).
  `s20-build.log`: `0 Warning(s)`, `4 Error(s)`, 8 `error CS` lines, all 8 `CS1501` (Complete 4, Cancel 2, Fail 2, at
  `SignInCellTests.cs` (629|630|631|636,14), each twice).
- **Mutants** (the seat's run, read; and two of them re-applied by the gate in its probe copy): each row's OLD occurs
  exactly once in the head's file, its NEW 0 times; each `applied: ... sha256 <pre>` equals the AFTER hash.
  `mutants-run.out`: `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal`; `mt-mStaleEnds.log` Failed 2 (S20, S21),
  `mt-mSurrogate500.log` Failed 4 (S22 x4), `mt-mNoHostingFilter.log` Failed 3 (S16, S23 `none`, S23 `category`). The
  gate's own application of mStaleEnds and mSurrogate500 gave the same mutant hashes (`0e749fd94a1bda8b`,
  `92411737a631b071`) and its undo the AFTER hashes again.
- **Hosted, both legs** (`hosted3.py`, the gate's run, GET only): `HOSTED 338f49e8...: PASS` at `--total 3472 --rules 889
  --skipped-linux 4 --skipped-windows 21 --unit 117 --floor 117 --hardened-scan --guard-linux 32 --guard-windows 33`
  (run 46285566009, four jobs attempt 1, `check runs beside the four: 0`); linux `succeeded: 3468`, windows
  `succeeded: 3451`; `Datasec.Suite.Server.Tests.dll ... passed` on each leg; `failed Datasec.` 0 and `NU1004` 0 per
  leg (beside `total: ` 3 per leg). Control `--total 3473`: `FAIL 4`, rc 1.
- **Words and secrets:** `words.py` over the 267 added lines and the message: `WORDS: clean (2 files)` (`--control`
  13 of 13); `B2nnn` 0 and `X1nn` 0 over both (planted controls 1 each); host names in the added lines: `example.test`
  only (control `login.microsoftonline.com` found). gitleaks 8.30.1: control rc 1 (`leaks found: 1`, a token made by a
  program, never printed); `gitleaks git --log-opts cb5c60e8..338f49e8` rc 0 (`no leaks found`, ~15807 bytes).

## The gate list (the kit's FOR TUESDAY "THE GATE"), each by reading the head and by the probes named

- **Can any callback still end a context its sign-in no longer holds?** No, by reading and by four HTTP orders.
  `Ending(contextId, state)` adds `string.Equals(entry.State, state, Ordinal)`; all five route sites pass the taken
  state (`SignInRoutes.cs:151, :156, :180, :194, :198`); `TryTakeState` can only take a state `_states` still holds,
  and every path that replaces or drops an untaken entry removes its state first (`Drop` -> `CancelStarted`), so a
  stale state's callback either finds nothing (400) or is already in flight, and its ending then matches no entry.
  Probes (gate `GateProbe2284.cs`, results.txt): **Q1** stale answer released before the second callback arrives;
  **Q2** a stale FAILURE (the first redemption refused, `Fail` with state 1) while the second is held; **Q2b** the second
  sign-in completes first, then the stale answer; **Q3** the device's post-prompt takes the started context mid-flight
  (`Failed`), the panel starts again, then the stale answer; **Q4** an `error` callback of the taken state 1 after the
  replacement (400). Each: both closing pages 200 and the post-prompt `Succeeded` with the good user. **Control (the
  probes can fail):** under mStaleEnds Q2 (`Failed no-user`), Q3 (`Succeeded stale-user`) and Q4 (`Failed no-user`) go
  red with S20 and S21; Q1 and Q2b stay green, as by reading round 1's `Taken` and `Outcome is null` already guarded
  those orders.
- **Can any Graph answer still make the callback answer anything but the closing page?** None of 22 shapes (probe Q5):
  invalid UTF-8 in `userPrincipalName` and in `displayName`, a BOM, an empty body, nesting 9 deep, a duplicate member,
  `\u0000`, a 5000-character UPN, a number, an array, HTML, an object `displayName`, `1e400`, trailing bytes, status 401,
  403, 500 and 204, a body over the 4 MiB bound, a transport throw, a lone surrogate, and the good user: every callback
  `200` with the exact closing page and 0 lines naming an unhandled exception. Control: under mSurrogate500 the
  surrogate row and BOTH invalid-UTF-8 rows answer `500` (`unhandled-exception lines 1` for the surrogate row): the
  `InvalidOperationException` catch also covers invalid UTF-8 (I1). Remaining exits by reading: only a cancellation of
  the request's own token (the browser gone), and a non-`EntraException` from the token redemption (lane N5's, I5).
- **The README's M3 line against S23 and B2276's probes:** it holds where S23 measured (`none`, `category`: no code or
  state; `provider`, `providerdefault`: both written, on hosting-category lines only) and it says the other providers
  are UNMEASURED. **It claims less than the gate measured:** a provider-scoped rule for a PREFIX of the category also
  writes them (m1).
- **The README's M1 line against B2276's probes P1 to P1d:** (a) = P1 (the session under the other device's key),
  (b) = P1b and P1c, (c) = P1d (the earlier callback 400, the post-prompt for the later user), (d) the 64-context
  exhaustion is B2276's DERIVED arithmetic (6 a minute for 10 minutes), stated, not measured; "each of (a) to (c) needs
  the context id" is right and (d) is correctly left out of it. Neither more nor less than measured.
- **The two code-scanning reports in the README's M1 line:** named exactly as the start's conditions they are (the
  file, "its HTTPS test and its one-header-line test" = alert #4 columns 14-37 `context.Request.IsHttps` and alert #5
  columns 13-29 `lines.Count != 1`; rule `cs/user-controlled-bypass`). **But the line adds two claims the query does not
  support** (m2): that they are "the same unbound start as (c)" and that "they stand until a context is bound to its
  device".
- **A fake asserting a Microsoft behaviour as fact:** none. `HeldAnswers` says "A slow Microsoft answer is the cell's
  ASSUMPTION, never measured"; the landed fakes keep their ASSUMPTION lines; the routes' new comment states a .NET
  behaviour (`GetString` throws `InvalidOperationException` for a lone surrogate) measured by S22 and mSurrogate500. The
  `ServerHost.cs` comment states the provider rule's win generally while S23 measured one provider (m1 covers it; the
  README carries the UNMEASURED qualifier).
- **The six AFTER hashes, the red-first lines, the mutant run, the hosted run on both legs:** above, each equal to the
  kit and to STATUS.

## Findings

**Blocker:** none. **Major:** none.

**Minor**
- **m1 (M3's text names fewer rule shapes than re-enable the lines).** FOUND: `ServerHost.cs:41-43` ("A rule scoped to
  one logging provider that covers the category (by its name or by Default)") and README Limits ("for the category or
  for `Default`"). TESTED: probe Q6 with the cells' capturing provider: `Logging:<provider>:LogLevel:` +
  `Microsoft.AspNetCore.Hosting.Diagnostics` (control, = S23 `provider`), `Microsoft.AspNetCore.Hosting`,
  `Microsoft.AspNetCore` and `Microsoft`, each `=Information`: hosting-category lines 6, the code on 2 lines and the
  state on 2 in all four; `Logging:LogLevel:Microsoft.AspNetCore` and `Logging:LogLevel:Default` (no provider): 2, 0, 0.
  NOT TESTED: the console, event-log and Windows-service providers, and a wildcard rule (the README's UNMEASURED and L2
  stand). HOW: `GateProbe2284.cs` Q6 through the landed `extra` seam; positive control the exact-category row. Impact: a
  deployment reading the README could write `Logging:<provider>:LogLevel:Microsoft=Information` thinking it is not one
  of the named shapes; no settings file ships, so nothing leaks unless a deployment writes such a rule. Fix (text, a
  later ticket, not a re-cut): "for the category, any prefix of its name, or `Default`"; L2 unchanged.
- **m2 (the code-scanning sentence reads more into alerts #4 and #5 than the query says).** FOUND: README Limits:
  "... as conditions a request controls: the same unbound start as (c); they stand until a context is bound to its
  device." DERIVED from the query text in the local pack (CodeQL 2.27.4, `csharp-all/7.4.2`,
  `SensitiveActions.qll` `AuthMethod`: any method whose lower-case name matches `%login%` or `%auth%` and does not start
  `get`/`set`; `ConditionalBypassQuery.qll`: a request-controlled condition that `directlyControls` such a call): the
  only such call in `StartAsync` is `Oxpd1AgentRequest.IsAuthenticationContextId` (identifiers matching auth/login in
  lines 73-112: 1; in `CallbackAsync` 123-168: 0, and `CallbackAsync`'s identical `IsHttps` test at `:125` carries no
  alert: the control). So the "sensitive action" the tool names is, by its text, the nonce-shape check by its method
  name, not the start of the sign-in; binding a context to its device would leave that call guarded by those two
  conditions, so nothing in the query says the alerts clear then. NOT TESTED: CodeQL itself (not runnable here, FACTS
  5); the alerts' own path view (not exposed for this query by `gh api`). Impact: the text is in the repository and is
  the premise of Kam's card `datasec-oxpd-n1-codeql-bypass-alerts-1130`; the card should read the alerts as a name
  heuristic over `IsAuthenticationContextId` guarded by the HTTPS and one-line tests, not as a measure of device
  binding. Fix: the card's, then a README text (e.g. "...as conditions a request controls before a method named for
  authentication; this host reads them as the unbound start of (c)"). Not a code defect; the code is round 1's.

**Info**
- I1: M4's catch covers more than the README says: invalid UTF-8 in a member also throws `InvalidOperationException`
  from `GetString` (Q5 `badutf8`, `badutf8name`: closing page and `Failed` at the head; `500` under mSurrogate500).
  The README's "(a lone surrogate escape)" is narrower than the behaviour, never wider.
- I2: against the fake: a duplicate `userPrincipalName` reads the LAST value (`dupupn`: `Succeeded`, the good user,
  which was second); a BOM-prefixed answer is a failed read; `1e400` and an object `displayName` complete (the name left
  out). How Microsoft Graph frames `me` stays UNMEASURED.
- I3: S23's two "yields" rows have no mutant that reddens them (mNoHostingFilter reddens `none` and `category` only):
  they are a measurement of the framework's rule selection, red only if that selection moves; by design (D5), named.
- I4: the stale-ending orders the round newly closes over HTTP are those where the second state is TAKEN before the
  stale ending (S21, Q2, Q3, Q4); Q1 and Q2b were already safe at round 1 (green under mStaleEnds).
- I5: not probed: a token redemption that throws other than `EntraException` (the Entra client is lane N5's) and the
  browser's own cancellation; either would end the request without the closing page.
- I6: the seat's DEVIATIONS D1 (ANSWER-1, BASE's PASS from push run 46274079302 alone), D2 (one read command began with
  `cd /`, named by the seat, no file written) and D3 (diff counts 267/29 against the kit's difflib 278/40; the bytes are
  the AFTER hashes) are read and sound. D2 is a breach of the "no cd" rule for the records.
- I7: the release guard's standing `GUARD-WARN: development CA deny-list holds 0 fingerprints (owed)` on both legs
  (RELAYED from STATUS), not this round's.

## Not run by the gate

The whole-solution test locally, the publishes and the release guard (the hosted run is read), the mutants' own
heavy jobs (the seat's logs are read; two mutants re-applied in the gate's probe copy), CodeQL (the new pull request's
run; landing.txt step 3). Any device, panel browser, tenant or Microsoft host: how a real device, Entra and Graph
answer stays UNMEASURED.
