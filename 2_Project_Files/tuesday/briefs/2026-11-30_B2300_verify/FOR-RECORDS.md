# FOR RECORDS: gate B2300 (G2), the OXPd test bounds commit, and the one landing of N1 rounds 1, 2 and the bounds

For the records pass. Covers ALL THREE commits that land as ONE squash: round 1 (kit B2259, seat X125, gate B2276),
round 2 (kit B2280 r2, seat X131, gate B2284) and the bounds (kit B2286, seat X134, gate B2300). Every number here was
measured by gate B2300 (Opus, read-only, scratch `fleet/state/s345/d2300/`) unless marked RELAYED. Verdict: see
`VERDICT.md` (first line). Rounds 1 and 2's own record is gate B2284's `FOR-RECORDS.md` (RELAYED below where it still
stands); this file replaces its "code-scanning hold" section.

## What lands (one squash, head-pinned to 4b82a6bb)

- Branch `b2286/x134-test-bounds` at `4b82a6bbc841b4a46780d614165fca6b6762b6a5`, history `ca735b72` (main) ->
  `cb5c60e8` (round 1, 21 rows) -> `338f49e8` (round 2, 6 rows) -> `4b82a6bb` (bounds, 6 rows all M, 233 insertions,
  9 deletions). Head tree `ed61a374e50c4e7a81af93f2bd468f2092fe0004` (889 files). Against main `ca735b72`: 24 files
  (6 A, 18 M), 3122 insertions, 102 deletions. Pull request 89 (rounds 1 and 2) is closed unmerged by Tuesday; one new
  pull request carries all three.
- Rounds 1 and 2 (RELAYED, gates B2276 and B2284): the Microsoft sign-in of the OXPd 1.x route (`GET /oxpd1/signin`
  302 to Entra's page; `GET /oxpd1/signin/callback` redeems once, reads Graph `me`, answers a closing page); the agent
  route checks the device's callback credential first; the post-prompt answers `Succeeded` with the session handle; a
  callback ends only the sign-in its state started; an unreadable Graph answer is a failed read; the README names the
  unbound context id and the provider-scoped logging limit.
- The bounds (this gate): `RawBound.RunAsync` (`tests/Datasec.Suite.Server.Tests/HostRig.cs:253`, `:257`) ends every
  call of `RawHttp.SendAsync` and `HostRig.RawPostAsync` at 30 s as a `TimeoutException` naming the helper and the
  cell; the seam `HostRig.RawPostToAsync`; a planted `SilentServer`; cells S24 and H19; `timeout-minutes` linux 15,
  windows 25, secret-scan 5, rules 5 (`ci.yml:27, :58, :87, :204`); the three fingerprints of
  `build/tests/test_pipeline_controls.py` (lines 26, 27, 29) set to the new text, the file's own rule (lines 8 to 11)
  met: the gate read the two reviewed jobs and each differs from BASE by exactly its one `timeout-minutes` line.
- Checked: Server.Tests `Total: 114` (the seat's local runs, read); whole solution `total: 3474`, `failed: 0` on both
  hosted legs (push run 46307685256, the gate's `hosted3.py` PASS; control 3475 FAIL 4); guards 32 and 33; `RULES:
  clean (889 files)`; `Ran 117 tests`. Red first: at the base plus the cells the Server executable ran until its 180 s
  wall (`rc 124`, 0 `Total:` lines, 14 `[Long Running Test]` lines naming S24 and H19 only; the seat's log, read).
  Planted faults 25 in all: 22 of rounds 1 and 2 (RELAYED) and 3 of the bounds (`MUTANTS: 3 of 3 MATCH, 3 of 3 undone
  equal`; mLateAwaited reds S24 and H19 with `OperationCanceledException` where a `TimeoutException` is expected).
  gitleaks clean over `338f49e8..4b82a6bb`; added lines hold no B-number, seat id, name, Microsoft host, skip, sleep or
  test-framework time-out.
- The gate's probes (scratch copy, never committed; `GateProbe2300.cs` sha256 `9c2b3beb...`): seven planted shapes
  per helper (headers that never end, a status line trickled a byte a second, answers at 20 s and 28 s, at 35 s, a
  close after the request, an immediate answer) and a full listen backlog: each as predicted (the bound at 30.00 s;
  28 s answered, 35 s timed out; own exceptions unchanged), but the full backlog, which macOS refuses at once
  (`SocketException`, 0.00 s). Under a starved thread pool (144 blocked threads on 18 cores) a fast call took 0.9 to
  1.8 s and the bound fired at 30.41 s.

## Code scanning (state changed since gate B2284)

- Alerts #4 (`SignInRoutes.cs:75`, `context.Request.IsHttps`) and #5 (`:82`, `lines.Count != 1`),
  `cs/user-controlled-bypass`, were DISMISSED "won't fix" at 2026-11-29T19:57:12Z and 19:57:16Z on Kam's card
  `datasec-oxpd-n1-codeql-bypass-alerts-1130`, ruled **b** at 06:55 on 2026-11-30 (RELAYED from Tuesday's commission
  B2300 and kit B2286 Stamp S2; the dismissal itself read by gh api GET). Gate B2284's m2 (the query's sensitive call is
  `Oxpd1AgentRequest.IsAuthenticationContextId` by name; nothing in the query says device binding clears them) stands
  as the record of what the alerts are.
- A dismissal leaves the results in the analysis: pull request 89's csharp analysis at 338f49e8 reads results_count 2
  with 0 open alerts. The new pull request and main after the merge are expected the same (VERDICT m1).

## Owed (RELAYED from gates B2276 and B2284, still standing)

- Writer lane (`src/Datasec.Suite.Adapters.Oxpd1/**`): the sign-out notification is off in the record; no callback
  credential in the record (a real device's post-prompt is `401`); device binding (until then the README's (a) to (d)).
- Lane N5 (Entra): the callback's code out of the logged address (`form_post`); the id token's name claims.
- Registration (AZ-7): the redirect URI `https://<Suite:HostName>/oxpd1/signin/callback`, `User.Read`, the three
  settings and the secret `entra/client-secret`.
- Text (later ticket, no re-cut): B2284 m1 (the logging rule shapes, any prefix of the category); B2284 m2 and this
  gate's I2: the README's code-scanning sentence ("they stand until a context is bound to its device") no longer
  matches the alerts' dismissed state.

## Kam's feedback v1.1 (07:32 today), P0 H3 / AT-03 (a FINDING for B2297, not a gate fail)

- What lands is a top-level redirect, not an iframe: the device opens its browser on the record's prompt page
  (`Oxpd1Writer.cs:897-899`, `userPromptTarget`), the host answers `302` with `Location` = Entra's sign-in page
  (`SignInRoutes.cs:109-111`; README `:108-110`), and Microsoft's own page then runs in that browser; no iframe, frame
  or embedded markup exists in `src/` (git grep 0 hits). Whether HP's panel hosts that browser top-level, and whether
  Entra's page (MFA, number match, Conditional Access) renders and completes there, is UNMEASURED (`SignInRoutes.cs:19-20`,
  README `:101-102`). It is still an interactive Entra prompt ON THE PANEL, which H3 asks to weigh against a supported
  top-level flow confirmed with HP or a phone-side transaction bound to the device session.

## Deviations to record (bounds commit)

- ANSWER-1 of B2286 (BASE's hosted PASS from push run 46285566009 alone; pull request 89's re-run doubled the job
  names). ANSWER-2 of B2286 (check 11 allows the one doc-comment line stating that no retry is added, byte for byte).
- The seat's checks script ran once with a case-blind host pattern (`TestContext.Current.Test` read as a `.test` host),
  fixed and re-run with its control fired; the first output kept in the lane's `_quarantine/`.
- Check 5's id list (B2 is not a removed id against BASE; the kit's counts hold). `HeldAnswers.Bound` is private.
- Named limits L1 to L6 of STATUS: a hang outside the helpers is bounded only by the job limit; R3 and R4 by reading
  (R3 now probed by this gate; R4 not plantable on macOS loopback); the second branch of `RunAsync` has no cell; how
  GitHub ends a job at its limit is UNMEASURED; S24 and H19 on Linux and Windows green by the hosted totals (their own
  times not in the logs; the Server.Tests assembly took 39.3 s and 50.1 s against BASE's 20.7 s and 32.5 s).

## For N7

- N7 lands AFTER this squash on `src/Datasec.Suite.Server/**` and `tests/Datasec.Suite.Server.Tests/**`. The flow's
  `Complete`, `Cancel` and `Fail` take the state; `HostRig.RawPostAsync` keeps its signature; new raw cells use the
  bounded helpers. A change to `.github/workflows/ci.yml` re-sets the fingerprints in the same commit after a reader.

Nothing here ran against a device or a tenant, and no person was signed in.
