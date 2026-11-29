# FOR RECORDS: gate B2276 (G1), OXPd lane N1 round 1, Microsoft sign-in on the OXPd 1.x route (kit B2259, seat X125)

For the records pass. Round 1 of 2 of lane N1. Every number here was measured by the gate (Opus, read-only, scratch
`fleet/state/s344/g2276/`) unless marked RELAYED. Verdict: see `VERDICT.md` (first line).

## What lands

- Branch `b2259/x125-n1-signin-route` at `cb5c60e8425cabae3454847dabf881e6439cc4f5`, ONE commit, one parent `ca735b72`
  (PR 87, main at every gate read), tree `f6320caa9dd9a8f49a1388cc964a6227647e3dc0` (889 files), 21 rows (6 A, 15 M)
  under `src/Datasec.Suite.Server/`, `tests/Datasec.Suite.Server.Tests/`, `src/Datasec.Suite.Adapters.Oxpd1.Agents/`
  (one file added, one modified) and `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/AuthenticationAgentTests.cs`
  (lines added only); 2653 insertions, 95 deletions. The seat rebased its unpushed commit from `07afc5fc` onto
  `ca735b72` (PRs 86 and 87) before its push; the gate confirms the rebase changed none of the owned files' bytes the
  mutants judged (21 of 21 pre-edit hashes equal the head's files).
- The lane (plan B2258 lane N1, RELAYED): `GET /oxpd1/signin` reads HP's `OXPd.AuthenticationContextId` header of the
  prompt page's initial request (HP's authentication service specification, Step 3, RELAYED from the kit) and starts an
  Entra sign-in; `GET /oxpd1/signin/callback` redeems the code once and reads the user by one Graph `me` call; the
  1.x agent route checks the device's callback credential before it reads the body; the post-prompt answers `Succeeded`
  with the UPN, display name, e-mail and the broker's session handle as HP's opaque authentication token; the sign-out
  notification ends the broker's session; the broker's refresher is Entra's. Against fakes only.
- Checked: Server.Tests `Total: 102`, Agents.Tests `Total: 158` (RELAYED, seat's logs); whole solution `total: 3462`,
  `failed: 0` (hosted: MEASURED below); mutants `17 of 17 (first file 0828ffcd..., 2 rows did not build) + 2 of 2
  (second file 030eab10...)` = 19 of 19 MATCH (seat's runs, RELAYED; the gate re-read every row's OLD text once in the
  head's files and each mutant's red cells in its `mt-*.log`); `words.py` clean over the 2653 added lines and the
  message; gitleaks dir and git clean (control rc 1).
- Hosted push run of the head (run 46274079302): `HOSTED cb5c60e8...: PASS` at 3462 / 889 / 32 / 33, linux succeeded
  3458 skipped 4, windows 3441 / 21 (control 3463: FAIL 4). Main `ca735b72`: PASS at 3408 / 883 / 30 / 31, CodeQL
  csharp/python/actions 0 results.
- The gate's probes (scratch copies, never committed): 10 probe rows beside the 102 cells, `Total: 112, Failed: 0`
  (D14 cross-device, a callback after Failed, a stale callback, the log filter against configuration, a lone surrogate
  from Graph); A03 red on a planted `/oxpd1/stray` (`Total: 102, Failed: 1`, A03 alone).
- Decisions (RELAYED from the kit's Stamp S4 and the three answers): Q1 "a" and Q3 "a" in words; Q2 and Q4 to Q10 as
  stamped; ANSWER-1 (H12 one line, A03 the stronger form, two mNoHandle rows, mNoBound's named limit, the filter
  measured), ANSWER-2 (the second rows file), ANSWER-3 (guards 32 and 33). Every choice is the coordinator's.

## Owed to the writer lane (`src/Datasec.Suite.Adapters.Oxpd1/**`; RELAYED from the kit, the README's Limits agree)

- **The sign-out notification is OFF in the record:** the landed sign-in agent record registers
  `enableSignoutNotification` false (`Oxpd1Writer.cs:903`, RELAYED), so no device sends the sign-out this lane handles.
  Turning it on is the writer lane's.
- **No callback credential in the record:** the record carries no network credential (`Callbacks/README.md` line 6
  names the registration as a later slice, RELAYED), so no device presents the credential this lane now requires.
  Until both land, a real device's post-prompt is answered `401` (README Limits at the head say so).
- **Device binding (Q9):** whether the writer lane adds an IPQFS or a per-device server context id so the prompt page
  can see the device; until then D14 stands, wider than its sentence (gate M1).

## Owed to the registration lane (AZ-7; a tenant write, no grant read; RELAYED from the kit and plan section 5)

- The app registration's redirect URI `https://<Suite:HostName>/oxpd1/signin/callback` (the host derives it from
  `Suite:HostName` and `Oxpd1SignInRoutes.CallbackPath`, by reading `LibraryWiring.cs`).
- The `User.Read` delegated permission (the host asks it as `ExtraScopes`, by reading; whether Graph `me` needs exactly
  that scope is UNMEASURED here).
- The settings a deployment supplies: `Suite:Entra:TenantId`, `Suite:Entra:ClientId`, optional `Suite:Entra:Authority`
  (required for DoD and Custom), the client secret under `entra/client-secret` in the secret store (README at the head).

## Deviations to record

- For the deviation register (RELAYED from the kit): the prompt page is a redirect to Microsoft's sign-in page, not the
  design's QR and device-code page (02:517, Q4); the user's identity comes from Graph `me`, not the token's claims as the
  source app does (A1:136, Q3); HP's DOMAIN\username standardisation is not applied, the UPN is passed as given (Q5).
- The kit's own corrections, Tuesday's (RELAYED from the answers): H12 and A03 changed (the kit's P9 list missed them,
  ANSWER-1); MUTANTS 19 of 19 as the sum of two runs (ANSWER-2); the release guard 32 and 33, the pdb counted with the
  dll (ANSWER-3).
- The seat's own (its STATUS DEVIATIONS 1 to 14, RELAYED; the gate finds each sound, VERDICT I5): the hosting-log filter
  (load-bearing, measured: S16 red without it), the file-local deferred refresher, the `SuiteHttp` client registered as
  `HttpClient`, `ReadMark` for 503 versus 400, the hash store's hex SHA-256 names, the 1024-caller cap, `"S" + "256"`,
  raw TLS for two header lines, check 10's allow-list widened to `127.0.0.1`.
- Named limit carried (ANSWER-1 item 4): mNoBound exercises the flow's TIME bound only; its COUNT bound (64) equals
  Entra's MaxPending, so no cell tells the two refusals apart.

## Owed to round 2 of lane N1 (gate findings, VERDICT.md; at the round's choice)

- M1: README Limits to name D14's wider reach (an unauthenticated start replaces a sign-in; another checked device's
  post-prompt or sign-out cancels or drops one; the 64 bound can be filled by unauthenticated starts).
- M2: end a context only when its entry's state is the one the callback took.
- M3: the hosting-log filter yields to a provider-scoped configuration rule: the README and the comment say so, or the
  code stays out of any logged address.
- M4: a Graph answer that `GetString` refuses answers 500, not the closing page: catch it with `JsonException`.

## For N7 (the host's app routes) and L8 slice 2 (RELAYED from the kit)

- The session key is `SessionKey(<device key>, Oxpd1, <authentication context id>)`; the handle reaches an app page
  through `$AUTHUSER_OPAQUEAUTHNTOKEN$` (C1:368, 02:526). N7 owns the same `src/Datasec.Suite.Server/**`: it lands after
  this head, never beside it.

## For N5 (Entra round 2, RELAYED from the kit)

- Exposing the id token's `name` and `preferred_username` would let N1's Graph `me` call go (Q3's alternative). The
  landed reader takes an id token without a signature read straight from the token address (VERDICT I4).

Nothing here ran against a device or a tenant, and no person was signed in.
