# FOR RECORDS: gate B2284 (G1), OXPd lane N1 round 2 of 2, and the one landing of rounds 1 and 2

For the records pass. Covers BOTH rounds of lane N1 (round 1: kit B2259, seat X125, gate B2276; round 2: kit B2280
r2, seat X131, gate B2284), because they land as ONE squash. Every number here was measured by gate B2284 (Opus,
read-only, scratch `fleet/state/s344/g2284/`) unless marked RELAYED. Verdict: see `VERDICT.md` (first line). Round 1's
own record is gate B2276's `FOR-RECORDS.md` (RELAYED below where it still stands).

## What lands (one squash, head-pinned to 338f49e8)

- Branch `b2280/x131-n1-round2` at `338f49e8d18a92d421480a3c52edc824fa0750db`: round 1's commit `cb5c60e8` (21 rows, 6 A
  and 15 M, parent `ca735b72`) and round 2's commit `338f49e8` (6 rows, all M, 267 insertions, 29 deletions). Head tree
  `6e4f5e93c333360b5e128fe55f950a62e3d83944` (889 files). Against main `ca735b72`: 21 files, 2891 insertions, 95
  deletions. Pull request 88 (round 1 alone) is closed unmerged by Tuesday; one new pull request carries both.
- Round 1 (RELAYED, gate B2276): `GET /oxpd1/signin` reads HP's `OXPd.AuthenticationContextId` header and starts an
  Entra sign-in; `GET /oxpd1/signin/callback` redeems the code once and reads the user by one Graph `me` call; the 1.x
  agent route checks the device's callback credential before it reads the body; the post-prompt answers `Succeeded`
  with the UPN, display name, e-mail and the broker's session handle; the sign-out notification ends the broker's
  session; the broker's refresher is Entra's.
- Round 2 (gate B2276's M1 to M4): the flow ends a context only by the callback of the sign-in its held entry started
  (`Complete`, `Cancel`, `Fail` take the state; cells S20 and S21); a Graph answer that `GetString` cannot read (a lone
  surrogate escape; also invalid UTF-8, measured by this gate) is a failed read that closes the page (S22); the README
  and one comment say where the hosting-log filter yields (S23); the README names the whole reach of an unbound context
  id and the two code-scanning reports on the start's conditions. `StartAsync` is byte for byte round 1's.
- Checked: Server.Tests `Total: 112` (102 + 10), Agents.Tests `Total: 158` (RELAYED); whole solution `total: 3472`,
  `failed: 0` on both hosted legs (run 46285566009, the gate's `hosted3.py` PASS; control 3473 FAIL 4); guards 32 and
  33; `RULES: clean (889 files)`; planted faults 22 in all: 19 of round 1 (RELAYED, gate B2276) and 3 of round 2
  (`MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal`, the seat's run, read). words clean over the 267 added lines and the
  message; gitleaks clean (control rc 1).
- The gate's probes (scratch copy, never committed; `GateProbe2284.cs` sha256 `0a722c06...`, 33 probe rows beside the
  112 cells, `Total: 145, Failed: 0`): five HTTP orders of a stale callback (all green; under mStaleEnds three red), 22
  Graph answer shapes (all the closing page; under mSurrogate500 three red), six logging rule shapes (VERDICT m1).

## The code-scanning hold (amendments 1 and 2; Tuesday's S4 Q8)

- Round 1's two `cs/user-controlled-bypass` alerts (#4 `SignInRoutes.cs:75` `context.Request.IsHttps`, #5 `:82`
  `lines.Count != 1`, high, on `refs/pull/88/head` at `cb5c60e8`) stand on unchanged lines; the new pull request's
  csharp analysis is expected to read exactly 2. They are fixed in code or ruled on, never dismissed. The landing waits
  on Kam's card `datasec-oxpd-n1-codeql-bypass-alerts-1130`.
- For the card (VERDICT m2, DERIVED from the query text in CodeQL 2.27.4's pack, not run): the query's sensitive call is
  any method whose name matches `%auth%` or `%login%`; the only one in `StartAsync` is
  `Oxpd1AgentRequest.IsAuthenticationContextId`, and `CallbackAsync`'s identical HTTPS test carries no alert. So the
  alerts are a name heuristic over the nonce-shape check; the README's "they stand until a context is bound to its
  device" is not what the query says.

## Owed to the writer lane (`src/Datasec.Suite.Adapters.Oxpd1/**`; RELAYED from gate B2276, still standing)

- The sign-out notification is OFF in the record (`enableSignoutNotification` false, `Oxpd1Writer.cs:903`, RELAYED).
- No callback credential in the record: a real device's post-prompt is `401` until it lands.
- Device binding (Q9 of kit B2259: an InitialPostQueryFormatString or a per-device server context id): until then the
  README's M1 limit stands, (a) to (d).

## Owed to lane N5 (Entra; RELAYED from kit B2280 and gate B2276)

- The callback's code out of the logged address (`form_post`, an Entra authorize change): the only change that ends
  the logging limit without relying on configuration.
- Exposing the id token's `name` and `preferred_username` (Q3's alternative of round 1); the landed reader takes an id
  token without a signature read straight from the token address (gate B2276 I4).

## Owed to the registration lane (AZ-7; RELAYED from gate B2276)

- The redirect URI `https://<Suite:HostName>/oxpd1/signin/callback`; the `User.Read` delegated permission; the settings
  `Suite:Entra:TenantId`, `Suite:Entra:ClientId`, optional `Suite:Entra:Authority`, and the secret `entra/client-secret`.

## Text owed to a later ticket (gate B2284, Minor; no re-cut)

- m1: README Limits and the `ServerHost.cs` comment name a provider-scoped rule "for the category or for `Default`";
  the gate measured that a provider-scoped rule for a PREFIX of the category (`Microsoft.AspNetCore.Hosting`,
  `Microsoft.AspNetCore`, `Microsoft`) also writes the code and the state. Say "the category, any prefix of its name,
  or `Default`".
- m2: the README's code-scanning sentence, after the card (above).

## Deviations to record

- Round 1's (RELAYED, gate B2276 FOR-RECORDS): the prompt page is a redirect to Microsoft's page, not the design's QR and
  device-code page (02:517, Q4); the user's identity from Graph `me`, not the token's claims (A1:136, Q3); HP's
  DOMAIN\username standardisation not applied (Q5); the kit corrections ANSWER-1 to -3 of B2259; the seat's 14.
- Round 2's: amendment 1 (round 2 built on the unlanded round-1 head; one new pull request for both); amendment 2 (no
  restructure of the start's conditions; the alerts named, the landing held on the card); ANSWER-1 of B2280 (BASE's
  hosted PASS taken from push run 46274079302 alone, because pull request 88's own run doubled the job names); the
  seat's D2 (one read command began with `cd /`, no file written: a breach of the no-cd rule, named by the seat) and D3
  (diff counts 267/29 against the kit's difflib 278/40; bytes equal the AFTER hashes).
- Named limits carried: L1 (no device binding), L2 (provider-scoped logging rules; other providers and wildcards
  UNMEASURED; widened by m1), L3 (other throwing shapes UNMEASURED; the gate's 22 shapes all close), L4 (the held token
  answer is the fakes'), L5 (the flow's 64 equals Entra's MaxPending), L6 (CodeQL not runnable locally; 2 expected).

## For N7 (the host's app routes)

- N7 owns the same `src/Datasec.Suite.Server/**` and lands AFTER this squash, never beside it. The flow's `Complete`,
  `Cancel` and `Fail` now take the state. The session key is `SessionKey(<device key>, Oxpd1, <context id>)` (RELAYED).

Nothing here ran against a device or a tenant, and no person was signed in.
