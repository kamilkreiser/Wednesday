GATE B2233: GO WITH FINDINGS @ fe70bae on main 3e53a9d

Gate G1, ROUND 1 OF 2, OXPd lane L3b slice 1, the host route of the OXPd 1.x authentication agent (kit B2225, seat
X113; S4: Q1 "a" and Q2 "a" IN WORDS, Q3 to Q10 the defaults; every choice the coordinator's). One Opus reader
(claude-opus-5-5), in-session, read-only, for Tuesday s340 (re-commission of the gate whose agent died with s339; its
partial texts in `_partial_s339_dead_agent/` were read as unverified data only; no number below is taken from them).

Head `fe70baec5d9f83aafb083041b8c911091f1ac9be` on `b2225/x113-l3b-agent-route`, ONE commit, one parent `171e1be4`
(PR 74), 10 files (4 A, 6 M), its message equal to the kit's `commit-message.txt`. Read by `gh api -X GET` under the
OXPd `GH_CONFIG_DIR` at 15:03:31 and 15:40:47 AEDT: main `3e53a9da150e254cf6e326c6f082f2737ddbfc64` (PR 76, one parent
`1707f14f` = PR 75), compare `main...fe70baec` ahead 1, BEHIND 2, merge base 171e1be4; the branch ref one row = the
head; open pull requests 0; open code-scanning alerts 0. Main's push run: `HOSTED 3e53a9da...: PASS` (Tuesday's
reader `fleet/state/s339/main_pr76/hosted.out`, read by me: total 2973, rules 832, guards 28/29); its 7 check runs
success. **Main moved twice since the commission; everything below was measured on the squash of the head onto
3e53a9da.**

Measured 15:03 to 15:41 AEDT in scratch `fleet/state/s340/g2233/`: `clone` (the kit's `clone.py draft`: push URL
`invalid://no-push`, no identity), worktree `sq` = 3e53a9da with the head's 10 blobs staged (write-tree
`8a6597ef78d7b0a35492cc509d3237bf09db7bc6` = `git merge-tree --write-tree 3e53a9da fe70baec`, clean, 836 files),
worktree `base` = 3e53a9da, worktree `probe` = the squash plus two untracked probe files, never committed. The seat
tools' 8 hashes equal the kit's THE TOOLS (heavy.py = the counting runner `89223aca...`). Every heavy job through it;
my 40 released lock folders are in `g2233/_quarantine/locks/` (40 of 40 `owner.txt` name `B2233_gate`); no other
holder's lock touched; no process of mine left; nothing killed. `sq` status after the mutants byte-equal to before
(10 staged rows), write-tree unchanged. Nothing to any printer, device, tenant, Azure, Microsoft host or HP; every
request of every run went to a host on 127.0.0.1. No mail. No write to the project checkout, the seat's lane, GitHub
or Jira.

## Grades (round 1 of 2): Blocker 0, Major 0, Minor 2, Info 6. Nothing blocks landing; no fix round.

**F1 MINOR (a README line made untrue by the move of main).** `src/Datasec.Suite.Server/README.md:156-157` (Limits):
"The OXPd 1.x route checks no caller: no credential of the device is read (the network credentials of the agent
record are not built)". True on the head's parent 171e1be4; on 3e53a9da PR 76 built them
(`src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/Oxpd1CallbackCredentials.cs`, `Oxpd1CheckedAgentEndpoint.cs`;
its README: "The registration field this credential fills is HP's `networkCredentials`"). What stays true: the route
checks no caller and reads no credential. Not a code defect and the opening paragraph ("Not wired yet: ... the
device's credential on the OXPd 1.x route") is right. Owed to the L3b slice that wires the checked endpoint (it
rewrites this line anyway); FOR-RECORDS carries it.

**F2 MINOR (host-wide, framework path; not this lane's code): the HTTPS check can be passed by a forwarded header when
the deployment turns the framework's forwarded headers on.** MEASURED (probe G01, host on 127.0.0.1 with a plain
listener): as built, a plain-HTTP POST is `403` with `X-Forwarded-Proto` absent, `https`, `HTTPS`, `https, http`,
`http, https` and with `Forwarded: proto=https` (6 of 6, handler reached 0 times). With the one configuration key
`FORWARDEDHEADERS_ENABLED=true` (given as an argument; the deployment environment sets the same key as
`ASPNETCORE_FORWARDEDHEADERS_ENABLED`, DERIVED from the framework's configuration prefix, not run), the same plain-HTTP
POST with `X-Forwarded-Proto: https`, `HTTPS` or `http, https` is `200` and reaches the handler (3 calls);
`https, http` and `Forwarded:` stay 403. No file of the repository sets that key (`git grep -i` of `FORWARDEDHEADERS`,
`ForwardedHeaders`, `X-Forwarded` at 3e53a9da: 0 lines), and no cell pins it. It changes `IsHttps` for the landed OXPd
2 routes the same way (DERIVED: same check, `CallbackEndpoint.cs:15`, `NotificationEndpoint.cs:20`). This is the
seat's R24 (i) Open item, now measured; it does not make the code of this lane wrong, and with R22 the route is
lab-only anyway. Owed before any build leaves the lab: a host rule that refuses the key or a cell that pins `IsHttps`
to the connection.

**I1 INFO (the commission's named limit R22, the CONDITION).** The route maps the BARE `Oxpd1AuthenticationAgentEndpoint`
(`ServerHost.cs:54`), which checks no caller, while main now holds `Oxpd1CheckedAgentEndpoint`. Not a finding (the
kit's R22); FOR-RECORDS says plainly: no build of this host may leave the lab until a later L3b slice wires the checked
endpoint onto this route. PROBE G08: an `Authorization`, `Cookie`/`Origin` or `X-HTTP-Method-Override` header changes
no byte of the answer; no CORS header is sent.

**I2 INFO (a stalled body is ended by the framework at about 5.5 s, not by the host).** MEASURED (probe G09, raw TLS):
a SOAP body that sent 64 bytes then stopped was answered `HTTP/1.1 400` after 5517 ms (chunked) and 5707 ms
(`Content-Length: 4000`), the handler never called, the log naming the data-rate rule (1 line) and holding no byte of
the envelope; a `text/plain` body that never ended was `400` after 4 ms, unread. So the README's "only the
framework's request limits apply" is true, and the end comes after the 5 s response time-out the writer registers
(whether a device keeps it: UNMEASURED). (An earlier HttpClient form of this probe, G02, saw nothing in 12 s: the
client does not surface an early answer while it still sends; the raw probe supersedes it.)

**I3 INFO (routing variants, the kit's R3 and R4 now measured).** Probe G04: HEAD, PUT, OPTIONS, DELETE, PATCH, GET
each `405`, handler 0; a POST to `/oxpd1/agents/authentication/`, `/OXPD1/AGENTS/AUTHENTICATION`, `?x=1`, `%61`,
`./` and `x/../` each reaches the same endpoint (200, +1 each); `//` and a trailing `%2F` are 404. HTTP/2 answers as
HTTP/1.1 does. No other code runs on any of them.

**I4 INFO (the seat's own hosted PASS is on 171e1be4's tree).** `HOSTED fe70baec...: PASS` (re-read by me: 2934 /
829 / 30 / 31, four jobs attempt 1) proves the head on its parent, not the merge ref on 3e53a9da. My local squash runs
are the proof on 3e53a9da until the PR's own run (landing.txt step 3: 2991 / 836 / 30 / 31).

**I5 INFO (no hang).** The Server test executable took 21.6 s alone and 1 m 21.7 s inside the whole-solution run under
load (load1 up to 18.7 on this machine); every run ended green; the runner's bound was never reached.

**I6 INFO (cells cover the pre-prompt bound only).** The bound also wraps the post-prompt and the sign-out
(`AgentHandlers.cs:37-47`, the seat's R24 iv); no cell or mutant times them out. By reading the three calls share one
`BoundedAsync`, so the A06 rows stand for them; named, no cell asked.

## The kit's gate list (FOR TUESDAY "THE GATE"), each answered on the squash tree

- `<BASE>..<head>` read whole: the four new files and the six diffs (as staged on 3e53a9da).
- **Plain HTTP, another method or path:** no. `AgentRoute.cs:22` returns 403 before the endpoint is called (line 31);
  A02 green; G01 as built 6 of 6 shapes 403 (F2 for the configured case); G04 every other method 405; `MapPost` is the
  only new map line (`ServerHost.cs:82`; check 8 `MapPost( 3 (want 3)`, `MapMethods( 0`, `.Map( 0`).
- **Any byte of a reply differs from the endpoint's:** no. Probe G05, eight shapes (answer, handler throws, not SOAP,
  not an envelope, post-prompt, sign-out, over 65536 bytes, `mustUnderstand`): status equal, content type equal and
  body bytes equal to the endpoint's own `AnswerAsync` over the same bytes, 8 of 8; the only other response headers are
  the framework's `Date`, `Server`, `Transfer-Encoding`.
- **Handler past the bound with its token not cancelled, or a bound above 5 s:** no. A06 green; G06: the default bound
  with a handler that never ends answered `500` in 4031 ms with its token cancelled; a handler's own
  `TimeoutException` is a Receiver fault with its token cancelled (DEVIATION 2 true); an answer 200 ms after a 300 ms
  bound is a Receiver fault; three configuration keys naming 10 s leave `HandlerBound` at 4 s (read from no
  configuration); G10: a client that closes the connection while the handler runs cancels its token at once (20 ms),
  under the 4 s bound. `HandlerBound` is set only in code (`AgentHandlers.cs:13`), A07 pins 4 s within 1 to 5 s.
  (Named: a handler that ignores its token keeps running; README Limits.)
- **Any prompt call answered with a sign-in code:** no. Probe G07 (the host's own handler): pre-prompt and post-prompt
  are 500 Receiver or, for a request outside HP's schema, 400 Sender; no body holds `Succeeded` or `Continued`; only a
  sign-out is 200. G03: ten pre-prompts at once, ten 500s. A05 green.
- **Any exception leaving the route, or its text in a reply or a log line:** no, within the named limits. Two catches
  (`AgentRoute.cs:33`, `:38`), no exception variable, no logger (check 8: 0 of each); A08 (4 rows), A09 (2), A10
  green; G06 and G09 markers in no body and no log line. Named: a failed write of the reply is not caught (R15; the
  OXPd 2 `CallbackEndpoint.cs:37` does not catch it either: DEVIATION 4 true).
- **The route reading any header or value of the request itself:** only `IsHttps`, `Body`, `ContentType` and
  `RequestAborted`, each handed on (`AgentRoute.cs:22`, `:31`, `:33`); G08 shows other headers change nothing.
- **A credential, a client id or a sign-in in any line:** none. gitleaks control rc 1 (moved to
  `g2233/_quarantine/gl-control`), the `sq` tree rc 0 `no leaks found`, the ten staged blobs and the head's message
  under neutral names rc 0; check 12 Microsoft hosts 0; no client id, tenant id, token or authority literal in the
  added lines (read).
- **The three frozen files (check 3), the lock files against BASE's (check 4):** `checks_l3b.py <sq> 3e53a9da`:
  `CHECKS: 12 of 12 PASS`, every control FIRED (3: [True, True, True]; 4: BASE lock files 56, known packages 68, one
  project entry added to each lock file). Locked restore with `CI=true` rc 0 on the squash.
- **The publish difference:** my publish of 3e53a9da (28 / 29 files) against the squash (30 / 31): added exactly
  `Datasec.Suite.Adapters.Oxpd1.Agents.dll` and `.pdb` on each leg, none removed; `GUARD: clean (30 files)` and
  `(31 files)`.
- **The hosted run on both legs:** the head's push run PASS on both legs (I4); main's push run PASS; the merge ref's
  run is the PR's (landing step 3).
- **`words.py`, checks 11 and 12, gitleaks:** `words.py --control` 13 of 13; over `added.txt` (682 lines) and the
  commit message `WORDS: clean (2 files)`; over `squash-subject.txt`, `squash-body.txt`, `pr-title.txt` 0 hits
  (`pr-body.md`: `coordinator` once and the attribution line's emoji, as the earlier PR bodies); checks 11 and 12
  PASS; `squash_scan.py` over the squash texts `SQUASH-SCAN: clean`. CodeQL: the PR's own run (landing step 3).
- **The twelve mutants re-run on the squash tree** (the seat's rows file, sha256 `f5d6815d...` equal to its STATUS;
  `--list` `LIST: 12 mutants, 1 suites, 10 cells`): `MUTANTS: 12 of 12 MATCH, 12 of 12 undone equal`; each red set
  equals the seat's and the kit's frozen set (mPathWrong A01-A06 A10; mHttpTaken A02; mBodyEscapes A08; mAbortedAnswered
  A09; mStatusFixed A04 A05 A06 A10; mReplyTypeLost A01 A04; mBoundWide A07; mBoundSkipped A06; mInnerNotCancelled
  A06; mPromptAnswered A05; mSignOutNotDone A05; mRouteGet A03); no landed H or W cell red under any. After: build 0
  warnings, Server `Total: 61, Failed: 0`. Evidence: `evidence-mutants.txt`.

## Whole-solution measures on the squash (main 3e53a9da)

`total: 2991`, `failed: 0`, `succeeded: 2987`, `skipped: 4` (= 2973 + 18, Tuesday's prediction 2991 HELD);
`RULES: clean (836 files)` (832 + 4, HELD); guards 30 / 31 (HELD); Server executable `Total: 61`; build/tests `Ran 117
tests` OK. Evidence: `evidence-runs.txt`.

## The owed lines (kit THE AUTHORITY)

- B2207 / B2221 one POST route to `AnswerAsync` with body stream and content type: DISCHARGED (`ServerHost.cs:82`,
  `AgentRoute.cs:31`; A01, A03; G05).
- B2207 / B2221 the 1 to 5 s bound: DISCHARGED (`AgentHandlers.cs:13`, `:54`, `:60`; A06, A07; G06).
- B2207 / B2221 a repeated sign-out done: DISCHARGED (`AgentHandlers.cs:79`; A05; G07 two sign-outs 200).
- B2207 a cancellation `AnswerAsync` lets through while not aborted: DISCHARGED earlier by the endpoint (B2221); the
  route's `:38` also answers it 400 (A08 `canceled`).
- B2221 R7 (a body-stream exception of any type, a cancellation among them, passes to the host; never log it):
  DISCHARGED (`AgentRoute.cs:33`, `:38`; A08, A09, A10; G09 the framework's own body failures end in 400 with nothing
  of the body logged).

## Tuesday's own points

- (a) The three S1 shapes, at the head: (i) `X-Forwarded-Proto: https` over plain HTTP is 403 as built (G01), and
  passes only with the framework's forwarded headers configured on (F2); (ii) `Expect: 100-continue`: a SOAP call gets
  `100 Continue` once the endpoint reads and is answered normally (G02, 200 in 18 ms); a `text/plain` one is `400`
  with no `100` sent (G09); an unended body is ended by Kestrel at about 5.5 s with 400 (I2), so NOT within the 4 s
  bound; (iii) two calls for one context id at once both run inside the handler together (max concurrent 2), both
  200, equal bodies (G03): nothing keyed by context is shared; the endpoint and the bound hold only readonly fields.
- (b) The route's position: `ServerHost.Build` adds no middleware at all (no `Use...` call: no authentication, CORS,
  static files or forwarded headers), so nothing answers before the route; the HTTPS check (`:22`) runs before any read
  of the body (the endpoint is the only reader, called at `:31`); the endpoint parameter binds from the services (it is
  registered at `ServerHost.cs:54`), so the framework reads no body for it (A01/A02: the handler sees one call, and
  none over HTTP).
- (c) Not wired: by run, no prompt call returns 200 (G07, G03, A05): 500 Receiver or 400 Sender only.
- (d) DEVIATIONS 1-4, each read against the code: 1 (`AgentRoute.cs:35`, "The request was aborted (its abort token is
  cancelled): nothing is written") TRUE: the filter reads that token and the block returns; 2 (`AgentHandlers.cs:58-59`)
  TRUE, and MEASURED by G06 `owntimeout`; 3 (README, the read has no time bound of the host's own; 65537 / 65536) TRUE
  by `Oxpd1AuthenticationAgent.cs` (buffer `MaxRequestBytes + 1`, refuse `> MaxRequestBytes`) and G05 `toolarge`, G09;
  4 (README, the failed write not caught, UNMEASURED) TRUE (`AgentRoute.cs:47` uncaught, as `CallbackEndpoint.cs:37`).

## Adversarial beyond the kit (three shapes per property; each covered or named)

P1 route: methods (G04, 405), path variants (G04, I3), forwarded proto (G01, F2). P2 hand-over: byte equality on 8
shapes (G05), irrelevant headers (G08), HTTP/2 (G04). P3 bound: own TimeoutException (G06), late answer (G06),
client gone mid-handler (G10). P4 no sign-in: shapes without language or server id (G07), ten at once (G03),
configuration cannot change the handler (A07 by reading: no config read). P5 no exception leaves: stalled chunked and
over-long Content-Length bodies (G09), aborted mid-handler (G10: nothing logged), handler OCE while not aborted (G06
`ownoce`: 500 Receiver). P6 no text: markers in no body or log in G06, G09, G10. P7 wiring: the squash on a moved
main builds and stays green; publish exactly +2; lock files locked-restore clean.

## Files here

`landing.txt` (main 3e53a9da), `pr-title.txt`, `pr-body.md`, `squash-subject.txt` (with `#PRNUM`), `squash-body.txt`,
`FOR-RECORDS.md`; evidence: `evidence-runs.txt`, `evidence-mutants.txt`, `evidence-probes.txt`,
`evidence-probe-source.cs.txt`, `evidence-hosted-head.txt`.
