# VERDICT X481 Reader B (B3100B): adversarial security gate, OXPd_2 branch b3079b/x481-oxpd-flow1-card-report-callback @ 01d2df5a

Reader B, in-session Agent, model claude-opus-5-5. Started `date` Fri 11 Dec 2026 23:21:42 AEDT. I used read verbs only: the Read tool, `git --no-optional-locks` with diff, show, log, grep and rev-parse in the lane clone, and `gh api -X GET` under the project GH_CONFIG_DIR. I ran no build and no test. I opened no file under 4_Credentials/ or 3_Access_Keys/. This file is the only thing I wrote.

Read whole: commission B3100; commission B3075; the stamped kit B3079B (77 lines); its CHECK-RECEIPT (B3083B) and REBASE-RECEIPT (B3087B); rulings B3083; drafter report B3079; STATUS X481 (35 lines, last line `READY B3079B-X481: 01d2df5ac58a827381660db0cc1eaf3c55f10a48`); OXPd_2 CLAUDE.md (89 lines). I read the whole diff (3192d246..01d2df5a), plus at 01d2df5a: `Oxpd1CheckedAccessoriesEndpoint.cs` (1-433), `Oxpd1CallbackCredentials.cs` (1-215), `ActionRoute.cs` 1-125, the map/use lines of `ServerHost.cs`, `Oxpd1AuthenticationAgentEndpoint.Parse` (424-449), and the lane's gate/, scratch/mut.py and logs/.

## 1. Subject by GET (`date` Fri 11 Dec 2026 23:22:38 AEDT)
- main = 3192d24621bd9a7d5d2374b55628522080c082fb.
- compare main...01d2df5a: status=ahead, ahead=1, behind=0, merge base 3192d24621bd9a7d5d2374b55628522080c082fb (= main), files=5:
  - added `src/Datasec.Suite.Server/Oxpd1/CardReportHost.cs`
  - added `src/Datasec.Suite.Server/Oxpd1/CardReportRoute.cs`
  - modified `src/Datasec.Suite.Server/ServerHost.cs`
  - modified `tests/Datasec.Suite.Server.Tests/AgentRouteCellTests.cs`
  - added `tests/Datasec.Suite.Server.Tests/Oxpd1CardReportRouteCellTests.cs`
- These five paths equal `gate/owned_x481.txt` and the kit's OWNED list plus S4 C2.
- check-runs on 01d2df5a: rules, windows, linux and secret-scan, each `completed success`. There is no CodeQL check: CodeQL is read on the PR.
- matching-refs heads/b3079b: one ref at 01d2df5a. Open PRs: 0.
- Commit author and committer are the repo identity `Kam Kreiser <...@datasec.com.au>` for both, with no override.

## 2. The seat's "not re-run at 3192d246" tree argument: CHECKED, holds
- `git diff --stat 8d1c3df8 01d2df5a -- src tests build contracts .github Datasec.Suite.slnx` printed nothing (rc 0).
- `rev-parse` tree ids are identical at both heads:
  - src 4ff4ccb0e8
  - tests 1f0aac684b
  - build c0550dee3e
  - contracts ad27e17cff
  - .github 0f2ef9689b
  - slnx af40301a9a
- I went wider than the commission asked: `git diff --name-only 8d1c3df8 01d2df5a | grep -v '^apps/'` printed nothing. No root file differs either (props, global.json, nuget config). Every changed path is under apps/ (16 files, 822 insertions, the #313 native app).
- So the mutant inputs are byte-identical, and the decision not to re-run the mutants is sound.

## 3. Gates (RELAYED from STATUS and the lane logs; NOT re-run)
- Red-first: CK01-CK06, 6 of 6 red; A03 green. This matches the kit's prediction.
- Mutants: each failed 1, as PREDICTED. They ran in full at 87793291, d75190c1 and 4d170877. At 4d170877 the logs are `logs/b3-mut-*.log`, each showing total 1330 and failed 1:

  | Mutant | Cell that went red | Printed |
  |---|---|---|
  | mOnByDefault | CK01 | Expected NotFound, Actual Accepted |
  | mNoHttps | CK02 | Expected Forbidden, Actual Accepted |
  | mNoChallenge | CK03 | failed 1 |
  | mLogDevice | CK05 | Expected "...HidReportEvent 202 ", Actual "...HidReportEvent SYNTHETIC-card-report-dev..." |
  | mReadWhenOff | CK01 | Expected 0, Actual 5 |

- I read the mutant texts in `scratch/mut.py`. Each one is the defect it names; mReadWhenOff is `await context.Request.Body.CopyToAsync(Stream.Null)` placed before the off log line.
- Whole run: 6499 = 6493 + 6, failed 0 (`logs/b4-whole.log`: total 6499, failed 0).
- RULES: clean, 1281 files.
- Hosted: `logs/hosted-01d2df5a.out` ends `HOSTED 01d2df5ac58a827381660db0cc1eaf3c55f10a48: PASS` (run 48779613715).

## 4. Reader B jobs

### B1. Who can call it with values they choose
On a host with the route ON, the inputs are as follows.

The device identity comes only from a verified credential:
- `Oxpd1CheckedAccessoriesEndpoint.cs:123` `if (!credentials.TryVerify(authorization, out string device))`.
- The event's DeviceKey is set from that `device` (`:204` `ReadHidReport(device, element)`, `:260` `new Oxpd1HidReportEvent(device, ...)`; `:205/:294` for OwnedAccessory).
- No body field names a device. A caller authenticated as device A cannot produce an event attributed to device B.

Taken from the request and bound to nothing in this lane:
- `serialNumber` (`:250`)
- `serverContextId` (`:251`)
- `ordinal`, `timestamp`, `vendorId`/`productId`
- the report bytes (`:254`)
- for OwnedAccessoryEvent: `eventCode` and `accessoryContextId` (`:277`, `:283`)
- the SOAP `MessageID` (`:175`). It is echoed into fault envelopes through XmlWriter, so it is escaped, and only after auth.

Whether a session is owned by the posting device is therefore entirely the handler's job, through (DeviceKey, serverContextId). In this lane the handler is a test-local recorder. **Info I1 (for kit A / the wiring lane):** the handler must reject a serverContextId that was not issued to that DeviceKey. It must also treat an OwnedAccessoryEvent (ContextRevoked/Created) on this route as device-scoped. The route serves both operations, not only HidReportEvent.

**Info I2 (for the wiring lane):** the cells turn the route on over the host's *shared* `Oxpd1CallbackCredentials` singleton (`ServerHost.cs:102`, the same set the authentication and action routes verify). That is what the kit specified (CK02 "a factory over the host's own Oxpd1CallbackCredentials"), so it is not a finding here. But if the wiring copies the cells, any device holding an agent-route credential could post card reports. Kit A Q7(a) ruled a per-start credential in the handler's private in-memory store, and kit Q1(a) says `On(handler.CallbackCredentials, handler)`. The wiring lane must use that set, not the host singleton.

### B2. Off by default
- `ServerHost.cs:103` `builder.Services.AddSingleton(Oxpd1CardReportHost.Off);` and `:210` `app.MapPost(Oxpd1CardReportRoute.Path, (HttpContext context, Oxpd1CardReportHost host) => ...)`. Both are outside the `#if !SUITE_EDITION_OXPD1` blocks (`:90-100`, `:204-207`), so the route is mapped and OFF in both editions.
- `CardReportRoute.cs:36-43`: with `Endpoint is null` the route logs `off 404`, sets 404 and returns. It touches no header and no body.
- The only way to switch it on is code: a DI registration of `Oxpd1CardReportHost.On(...)`, where the later registration wins.
  - `On` is `internal`.
  - `InternalsVisibleTo` in Datasec.Suite.Server.csproj:25 names only `Datasec.Suite.Server.Tests`.
  - `git grep Oxpd1CardReportHost` outside tests finds only `CardReportHost.cs` and `ServerHost.cs:103` (`Off`).
- There is no config key, no environment variable, no option class and no feature flag.
- Deployed config in the repo (`deploy/azure/main.bicep`, the azbridge ymls, `packaging/linux/{Dockerfile,compose.json,cloud-init.yaml}`) names neither the path nor the type. Nothing deployed switches it on.
- Cells: CK01 at host level (404, empty body, one `off 404` line), plus the direct `HandleAsync(Off)` check (0 reads, body length 0, no WWW-Authenticate). The mutants mOnByDefault and mReadWhenOff each turn CK01 red (relayed).
- **Info I3:** while off, a non-POST method on the path answers 405, so the path's existence is visible. This is checker P2, which was not adopted.

### B3. Challenge and HTTPS
- The "challenge" is the fixed `WWW-Authenticate: Basic realm="oxpd1-agent"` header sent on 401 (`CardReportRoute.cs:82-85`, `Oxpd1CheckedAgentEndpoint.cs:13,16`). It is not challenge-response.
- The check itself (`Oxpd1CallbackCredentials.cs:94-103, 136-197`):
  - The scheme must be "Basic" (any case) with exactly one space, and the value must be at most 256 chars.
  - The base64 must be strict; the decoded text must be printable ASCII; the device key must be 1-64 `[A-Za-z0-9-]`; the password must be 43 base64url chars.
  - It compares SHA-256 hashes with `CryptographicOperations.FixedTimeEquals`, so the comparison is constant-time.
- Missing, malformed or unknown values are compared against a per-instance random `stranger` and give the same false (401 with a fixed fault text). Two or more Authorization lines count as none (`CardReportRoute.cs:51-52`).
- Replay: the credential is a static bearer value per device until `Forget`, and this lane does no freshness check on ordinal or timestamp. A captured request replays. HTTPS is the only mitigation, which matches the action and authentication routes. **Info I4:** this belongs on the post-Christmas security review list. Not a finding, because the kit requires no freshness check.
- The store lookup runs only for well-formed values, which is a documented timing difference (`:27-28`).
- Refusal order: off (404) comes before not-HTTPS (403). Seat item (3) records that plain HTTP to the shipped host answers 404. **Judged acceptable, Info:** this is SPEC 2's order and S4 B Q2's "404 while off". Off reads nothing, so no check is skipped that could matter.
- Leaks: the 404 and 403 responses have empty bodies. The 401, 400 and 500 bodies are fixed English fault texts (`Endpoint.cs:95, 409-415`). 503 and 400 from the route's catch blocks have no body, and exception text is never written (`:59-77`).
- The 403 log line (seat item (2)): `Log(context, "none", 403)` writes `OXPd 1.x card report: none 403`.
  - `Log` (`:94-108`) passes only a literal operation string ("off", "none", or `Oxpd1AccessoriesOperation` enum `ToString()`) and an int status, through a structured template.
  - No caller-chosen value can reach any log line of this route: no log injection, and no card, badge, serial or device id.
  - SPEC 2 says "ONE log line per call", so the 403 line conforms. The action route writing none is a difference, not a defect.
  - **Info I5:** no cell pins the 403 line. Its content is a literal, so the risk is nil.
  - **Info I6:** while off, every anonymous POST writes one Information line. That is a log-volume consideration on an internet-reachable host.

### B4. Fail closed and bounds
- Body: the content type is checked before any read (`Endpoint.cs:129-133`), and the read is capped at 65536 + 1 bytes into a fresh buffer (`:135-151`). A larger body is a 400 fault, and the rest is never drained by the endpoint.
- Parse: `DtdProcessing.Prohibit`, `XmlResolver = null`, `MaxCharactersFromEntities = 0`, a document cap and a depth cap (`Oxpd1AuthenticationAgent.cs:424-446`). There is no XXE.
- Report data is 1-65535 bytes, the serial is at most 256 characters, and the timestamp at most 64.
- Exceptions:
  - a store failure gives 503 before any read (CK06);
  - a body stream failure gives 400;
  - an abort writes nothing;
  - a handler throw becomes a 500 Receiver fault with fixed text (`:211-225`).
- The route holds no lock and no wait of its own. This lane starts no sign-in and opens no session; the handler is out of scope.
- **Info I7 (limit for the wiring lane):** unlike the action route (`options.HandlerBound`), this route puts no time bound on `handler.HidReportAsync` beyond RequestAborted. The kit requires none.

### Text and attribution (commission B3100 item 10)
- `git diff 3192d246 01d2df5a | grep -i -E 'owner|kam|rul(ed|ing)|decid|product|customer|approved'` gives one hit, `productId` in the test XML. The diff and the commit message attribute no ruling to Kam or the product owner, so the s559 record defect is not present in product text.
- **Info I8:** `CardReportRoute.cs:19` says "One log line per call", but an aborted request writes none (`:59-63`). The same wording is in the landed `ActionRoute.cs:18`. This is Reader A's accuracy domain.

### Seat item (5) and the ruling
`decision_queue.sh show datasec-oxpd-card-tap-callback-correction-1211` printed:
- `options ... [a] Build it HP's way`
- `detail: Action service plus one card-report callback on our server, as HP's demo does. Sunday's test checks it.`
- `ruling: choice='a' ruled_ts=2026-12-11T19:43:50.617570+11:00`

The kit's WHY quotes `("Build it HP's way")` at 19:43, which matches. The text outside the quotes paraphrases the option's detail closely. The option label was written by the coordinator; his act is the tap `a`, which is the record's own form.

`CLARIFICATIONS.md` (project tree) ends at C-395 and has 0 hits for "HP's way". C-375 is the coordinator's reading of the 12-09 card ("the planned path, where the server opens the reader on the printer and receives the card through the accessories callback, is NOT built"). His later ruled card (12-11 19:43, option a) governs over it. **Info I9:** the records pass owes a C-number superseding C-375's reading. This is not this lane's file, since records are fenced.

For context, I also printed `decision_queue.sh show datasec-oxpd-action-security-proof-not-switch-1209`: `[a] Prove both, switch the sign-in after Fri 18`, ruled 2026-12-09T16:24:41. This is consistent with the S4 correction: the card governs switching the sign-in, not whether routes exist.

### Tests (B3075 Reader B item 3)
- Every cell uses visibly synthetic values (`SYNTHETIC-card-report-*`).
- CK05 asserts on booleans only and never prints the password.
- **Info I10:** no run mutant turns CK04 (handler reached once for the verified device) or CK06 (503 on a store throw) red. Both are red at red-first because the stub throws. The kit names no mutant for either. One candidate for a later lane: dropping the `when (!body.WasRead)` filter, which should turn CK06 from 503 to 400.

## Findings by severity
- Blocker: 0
- Major: 0
- Minor: 0
- Info: 10 (I1 to I10 above). The ones that matter most for the next lane:
  - I1: bind serverContextId to DeviceKey in the handler.
  - I2: turn the route on over the handler's private credentials, not the host singleton.
  - I4: replay of a static Basic credential.
  - I7: no handler time bound.

Ended `date` Fri 11 Dec 2026 (see the session clock; no clock typed).

VERDICT B3100B: GO
