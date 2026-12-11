# VERDICT X481 Reader A (commission B3100, shape of B3075 Reader A), OXPd_2 kit B3079B, branch b3079b/x481-oxpd-flow1-card-report-callback

Reader A, Opus. Read verbs only: `gh api -X GET`; `git --no-optional-locks` diff/show/log/rev-parse/grep in the lane clone; no build, no test, no fetch. Clocks printed by `date`: start Fri 11 Dec 2026 23:21:40 AEDT, GETs 23:21:54 AEDT, write 23:23:25 AEDT.

Read whole: commission B3100; commission B3075; the stamped kit (26393 B, last line `READ-WHOLE-BY-TUESDAY: DONE`); its CHECK-RECEIPT (B3083B, FAIL K6a K13) and REBASE-RECEIPT (B3087B, CORRECTIONS 8); rulings B3083; drafter report B3079; STATUS (35 lines, last line `READY B3079B-X481: 01d2df5ac58a827381660db0cc1eaf3c55f10a48`); project CLAUDE.md. Lane read: `gate/owned_x481.txt`, `logs/` (whole and mutant logs, hosted out), `scratch/` listing.

## 1. The subject by GET (printed)
- main `3192d24621bd9a7d5d2374b55628522080c082fb`.
- compare main...01d2df5a: `status=ahead ahead=1 behind=0 base=3192d24621bd9a7d5d2374b55628522080c082fb files=5`
  - `added src/Datasec.Suite.Server/Oxpd1/CardReportHost.cs +37 -0`
  - `added src/Datasec.Suite.Server/Oxpd1/CardReportRoute.cs +199 -0`
  - `modified src/Datasec.Suite.Server/ServerHost.cs +2 -0`
  - `modified tests/Datasec.Suite.Server.Tests/AgentRouteCellTests.cs +1 -1`
  - `added tests/Datasec.Suite.Server.Tests/Oxpd1CardReportRouteCellTests.cs +256 -0`
- branch head `01d2df5ac58a827381660db0cc1eaf3c55f10a48`; check-runs: `rules completed success`, `windows completed success`, `linux completed success`, `secret-scan completed success` (no CodeQL on a branch push; read on the PR). Open PRs: none.
- Equals the kit's OWNED (kit:23 M SH, A CRH, A CRR, A CKT) plus S1/S4 C2 `M AgentRouteCellTests.cs` (one line), and equals `gate/owned_x481.txt` (5 lines). No csproj, lock, slnx or props change (`git diff --stat 3192d246 01d2df5a -- *.csproj *.lock.json *.slnx *.props` empty).
- Commit: one parent 3192d246; author and committer `kamil.kreiser@datasec.com.au` (the repo's configured identity, as STATUS:20 says); subject `Server: OXPd 1.x card-report callback route, off by default` = kit:38.

## 2. Diff against the kit, S4 rulings and receipt C2/C3 (item 1)
- CRH `Oxpd1CardReportHost` (internal sealed, ns `Datasec.Suite.Server.Oxpd1`): `Off` static get-only (`new(null)`, :21); `On(credentials, handler)` nulls throw (:30-31), endpoint `new Oxpd1CheckedAccessoriesEndpoint(credentials, _ => handler)` (:32); `Endpoint` nullable (:24); `ToString` `Oxpd1CardReportHost off|on` (:36). = SPEC 1. No writable static.
- CRR `Oxpd1CardReportRoute`: `Path` `/oxpd1/accessories/card-report` (:25), `Category` `Datasec.Suite.Server.Oxpd1.CardReport` (:28), template `OXPd 1.x card report: {Operation} {Status}` (:30). Order: off -> log `off 404`, 404, return before any read (:37-43); not HTTPS -> 403 (:45-50); one Authorization line else null (:52-53); `AnswerAsync(body, ContentType, authorization, RequestAborted)` (:58); aborted -> nothing written (:60-64); body not read -> 503 (:65-71); else 400 (:72-78); status, challenge on 401 (:82-85), non-empty body with the reply's `application/soap+xml; charset=utf-8` (:87-91). = SPEC 2. `ReadMark` (:114-198) is byte-identical to ActionRoute.cs's `ReadMark` (`diff` of both tails rc 0), as its comment says.
- SH: exactly the two SPEC 3 lines, :103 `builder.Services.AddSingleton(Oxpd1CardReportHost.Off);` after :102, :210 the `MapPost` after the action route's line; both outside `#if !SUITE_EDITION_OXPD1` (:90-100 and :204-207). No other line changed.
- AgentRouteCellTests.cs:72: the array is exactly receipt C2's five paths, ordinal order. One line.
- CKT: six Facts, CK01-CK06, each `[Fact(Timeout = HostRig.CellTimeoutMilliseconds)]`; CK01 carries the S4 C3 extension (direct `HandleAsync` on `Off`, `AgentCalls.Context` marks HTTPS (AgentRig.cs:199-207), read-counting body: 404, 0 reads, body length 0, no WWW-Authenticate). CK02-CK06 as kit:16. Values `SYNTHETIC-`/`synthetic-` prefixed. CK03 also asserts the 401 body's media type `application/soap+xml` (an extra assertion of SPEC 2's "SOAP 1.2 media type", not a change of scope).
- No change none of the kit, S4 or C2/C3 names. Finding: none.

## 3. Comments, README and commit message TRUE at the head (item 2)
- CRR doc :8-20: the path, off 404 "before any other check and before any byte of the body is read" (true for every call that reaches the handler, :37-43), 403 before anything else is read (true: :45 precedes the header read :52), credential checked before any byte of the body (true: endpoint :123 `TryVerify` precedes the first `ReadAsync` :139), 503/400/aborted (true, :60-78), one log line naming the operation or "off" or "none" and the status (true; `Operation` is an enum, `Oxpd1AccessoriesOperation?`, endpoint :67, never request text).
- CRR :39 "the answer is the one a path that is not mapped gets": true for POST (404, empty body). See Info I3 for other methods.
- CRH doc :6-12: true.
- CKT doc :12-18: "the host as Program.cs builds it" matches HostRig.cs:22 and its `ServerHost.Build` (:126); "how a device frames one is UNMEASURED": true and the right word.
- Commit body: every sentence checked against the code above: true (path; Off registered; 404 before reading; On with credentials and one handler; 403 off HTTPS; credential before body, 401 with Basic challenge; 202 no body; 503 on store failure; one log line of operation and status only; cells CK01-CK06; A03 gains the path).
- Python `re` over the 495 added lines and the commit message: `X4nn` 0, `B3nnn` 0, non-ASCII 0, names (kam|kamil|kreiser|tuesday|wednesday|friday) 0, attribution words (product owner|owner|ruling|ruled|his word|C-n|clarification) 0. Controls: `_X481_` X fires, `b3079b/x481` X and B fire, `B3079B` B fires, `0x401` and `0xB3065` quiet, `_by_Kam_` names fires. No README in the diff.
- KNOWN RECORD DEFECT check (commission B3100:10): no comment, README, test name or commit line in this diff quotes or attributes a ruling to the product owner (attribution scan 0 hits, above). Nothing to set beside a `decision_queue.sh show`. Finding: none.

## 4. Gates relayed from STATUS (item 3), RELAYED, NOT RE-RUN by this reader
- Red-first (STATUS:8, :27): stubs, CK01-CK06 red, 6 of 6, A03 green. PREDICTED kit:34 "all 6 cases red": matches.
- Green (STATUS:9, :14, :17, :28): 0 warnings; Server.Tests BASE + 6 at each base (1315 -> 1321 at 87793291 and d75190c1; 1324 -> 1330 at 4d170877). Kit:35: matches.
- Mutants (STATUS:10, :14, :17, :29), run in full at 87793291, d75190c1 and 4d170877; each failed 1:
  - mOnByDefault -> CK01 (kit:35 predicted CK01). Lane log `b3-mut-mOnByDefault.log`: "failed ...CK01_..." at :63, `total: 1330 failed: 1`.
  - mNoHttps -> CK02 (predicted CK02). Log: CK02 at :89, `failed: 1`.
  - mNoChallenge -> CK03 (predicted CK03). Log: CK03 at :105, `failed: 1`.
  - mLogDevice -> CK05 (predicted CK05). Log: CK05, `failed: 1`.
  - mReadWhenOff -> CK01 (S4 ruling 1 / C3 predicted CK01). Log: CK01 at :73 (reads), `failed: 1`.
  - NOT re-run at 3192d246. The seat's tree-hash argument CHECKED with read verbs in the lane clone: `git diff --stat 8d1c3df8 01d2df5a -- src tests build contracts .github Datasec.Suite.slnx` prints nothing (rc 0); `rev-parse` of `src` 4ff4ccb0e8, `tests` 1f0aac684b, `build` c0550dee3e, `contracts` ad27e17cff, `.github` 0f2ef9689b, `Datasec.Suite.slnx` af40301a9a: equal at both heads; every file differing between 8d1c3df8 and 01d2df5a is under `apps/` (16 files, `grep -v '^apps/'` selects nothing). Root files (`Directory.Build.props`, `Directory.Packages.props`, `NuGet.config`, `global.json`) are not in that diff either. The argument HOLDS: the mutants' every compiled input is byte-identical.
- Whole run at 01d2df5a (STATUS:19): 6499 = 6493 + 6, failed 0, succeeded 6495, skipped 4. Lane `logs/b4-whole.log`: `total: 6499 failed: 0 succeeded: 6495 skipped: 4`.
- RULES clean 1281 = 1278 + 3 (STATUS:19; hosted rules job `RULES: clean (1281 files)`).
- Hosted (STATUS:20): run 48779613715, `HOSTED 01d2df5ac58a827381660db0cc1eaf3c55f10a48: PASS` (lane `logs/hosted-01d2df5a.out`: both legs `total: 6499`, failed 0, 0 Warning(s), GUARD 50/51, unit 168 floor 168, secret-scan planted controls fired, `no leaks found` x3). Check-runs by my GET: four success.
- Checks (STATUS:11): words.py clean; my own `re` scan above agrees.

## 5. The seat's "Recorded, not a STOP" items (commission B3100:9)
- (2) The 403 writes one log line (`none 403`, CRR:47): SPEC 2 (kit:12) says "ONE log line per call", so the line is what the kit asked; ActionRoute writes none on its 403 (ActionRoute.cs:43-47), so the two routes differ. The line is fixed words (`none`, an int); it carries no caller value. No cell pins it (CK02 reads no log). JUDGED: Info I1, conforms to the kit.
- (3) Off before HTTPS, so plain HTTP to the shipped host is 404: this is SPEC 2's order (kit:12, "Endpoint null: 404 ... Not HTTPS: 403") and S4 B Q2 "404 while off". JUDGED: Info I2, conforms; nothing read on either path.
- (5) CLARIFICATIONS ends at C-395 (file 4486 lines; `## C-395` at :4482); C-375 (:4354-4358) is the coordinator's reading of the 2026-12-09 card: "the planned path, where the server opens the reader on the printer and receives the card through the accessories callback, is NOT built". The 2026-12-11 card is an explicit correction of that 12-09 card. `decision_queue.sh show datasec-oxpd-card-tap-callback-correction-1211` printed: `status: ruled (Datasec/OXPd)`; bluf "Correction to card datasec-oxpd-card-tap-19-way-1209 (you chose b, 'Build the 1.9 way only') ..."; option `[a] Build it HP's way`, detail "Action service plus one card-report callback on our server, as HP's demo does. Sunday's test checks it."; `ruling: choice='a' ruled_ts=2026-12-11T19:43:50.617570+11:00`. The kit's quote (kit:4: "live board 2026-12-11 19:43 ("Build it HP's way"): an Action service plus ONE card-report callback on our server, as HP's demonstration does; his Sunday device test checks it") is option [a]'s label verbatim and a close restatement of its detail ("demo" -> "demonstration"); the time matches 19:43:50. Caveat for the record: these are the card's words that he chose by tap (choice 'a', no note printed), not text he typed. The newer card governs. JUDGED: Info I4, records owe a C-number (records files are fenced for this kit, kit:24).

## FINDINGS
- Blocker: none.
- Major: none.
- Minor: none.
- Info I1: the 403 log line (`OXPd 1.x card report: none 403`) is required by kit:12, differs from ActionRoute (no line on 403), and no cell pins it. For the wiring lane or a later cell.
- Info I2: off precedes HTTPS, so plain HTTP to the shipped host is 404; as the kit orders it.
- Info I3: the mapping is POST only, so while off a GET/PUT to the path answers 405 (routing), not 404: the path's existence is visible (receipt B3083B P2, not adopted). CRR doc :11 "every call is 404" is true of calls that reach the handler. Belongs in the PR body's limits (it is there).
- Info I4: CLARIFICATIONS owes a C-number for the 2026-12-11 19:43 card (choice a); C-375's "NOT built" reading is superseded by it.
- Info I5: S7 push-by 22:50 missed by about 25 minutes (three main moves); READY-by 23:50 met (STATUS:17, :31).
- Info I6: the seat's Step 2 mutant-text compile used the Server project build, each mutant compiled again with the tests at Step 4 (STATUS:31 item 4); no effect on any result.

## PR BODY

**Server: OXPd 1.x card-report callback route, off by default**

What changed (5 files, main 3192d246 + 1 commit 01d2df5a):
- `src/Datasec.Suite.Server/Oxpd1/CardReportHost.cs` (new): `Oxpd1CardReportHost`: `Off` (no endpoint, the shipped value) or `On(credentials, handler)`, which serves the landed `Oxpd1CheckedAccessoriesEndpoint` over a credential set and ONE accessories handler.
- `src/Datasec.Suite.Server/Oxpd1/CardReportRoute.cs` (new): `POST /oxpd1/accessories/card-report`, the callback a device posts each HidReportEvent to. Off: 404, no body, before any byte of the request body is read. On: not HTTPS 403; the one Authorization line goes to the endpoint, which checks the device's callback credential before reading the body (401 with the Basic challenge on a refusal); a taken event 202 with no body; a fault body written with the SOAP 1.2 media type; credential store failure 503, body-stream failure 400, aborted request nothing written. One log line per call (category `Datasec.Suite.Server.Oxpd1.CardReport`, `OXPd 1.x card report: {Operation} {Status}` with `off`, `none` or the operation name): never a header, id, serial, device key or body byte.
- `src/Datasec.Suite.Server/ServerHost.cs`: two lines: register `Oxpd1CardReportHost.Off`; map the route. Both outside the `#if !SUITE_EDITION_OXPD1` blocks.
- `tests/Datasec.Suite.Server.Tests/Oxpd1CardReportRouteCellTests.cs` (new): cells CK01-CK06.
- `tests/Datasec.Suite.Server.Tests/AgentRouteCellTests.cs`: cell A03's list of mapped `/oxpd1` routes gains `/oxpd1/accessories/card-report` (one line).

Cells:
- CK01 shipped host: HTTPS POST with a valid credential and event: 404, empty body, one log line `off 404`; and the route on `Off` with a read-counting body: 0 reads, empty body, no WWW-Authenticate.
- CK02 on, plain HTTP: 403, handler not reached.
- CK03 on, no credential: 401, the challenge, SOAP 1.2 fault body, handler not reached.
- CK04 on, issued credential for a synthetic device: 202, empty body, handler saw one event of that device.
- CK05 on, CK04's call: exactly one log line `HidReportEvent 202`; no log line holds the device key, serial or issued password.
- CK06 on, a credential store that throws: 503, empty body, 0 body reads, handler not reached.

Measured (relayed from the seat's STATUS and lane logs; not re-run by the gate):
- Red-first: stubs, CK01-CK06 red (6 of 6), A03 green.
- Green: 0 warnings; Server.Tests = base + 6, failed 0.
- Mutants, each failed exactly 1 as predicted, run in full at three bases (87793291, d75190c1, 4d170877): mOnByDefault -> CK01; mNoHttps -> CK02; mNoChallenge -> CK03; mLogDevice -> CK05; mReadWhenOff -> CK01. Not re-run at 3192d246: src, tests, build, contracts, .github and the solution are byte-identical (tree hashes) to the 4d170877 head; checked by the gate.
- Whole run at 01d2df5a: total 6499 = 6493 + 6, failed 0, skipped 4. RULES clean (1281 files).
- Hosted run 48779613715 on 01d2df5a: PASS (both legs 6499, failed 0, 0 warnings; guards clean; unit 168 = floor; secret-scan clean with planted controls firing).

Limits:
- While off, only POST is 404; another method on the path answers 405, so the path's existence is visible.
- Off is checked before HTTPS: plain HTTP to the shipped host is also 404.
- The 403 writes one log line (`none 403`); no cell pins it. The action route writes none on its 403.
- How a real device frames a HidReportEvent, and whether it posts it with the issued credential as HTTP Basic, is UNMEASURED: the cells use the library's reading of HP's committed accessories description.

NOT wired / NOT run:
- Nothing registers `Oxpd1CardReportHost.On`: no code, config key or environment variable turns the route on; that is the wiring lane's (with the card-trigger handler). No handler is registered.
- No device, reader, card, real HidReportEvent frame, tenant, Azure or HP action. The route is not on in any deployed host.
- Not deployed; not wired.

VERDICT B3100A: GO
