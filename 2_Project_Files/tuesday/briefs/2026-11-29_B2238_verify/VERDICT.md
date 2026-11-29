GATE B2238: GO WITH FINDINGS @ 332135b on main 71c27cd

Gate G1, ROUND 1 OF 2, OXPd, the Graph layer's re-send rule (kit B2231, seat X117; S4: Q1 "a" and Q2 "a" IN WORDS,
Q2 also the product owner's by the card S4 names, Q3 to Q9 the defaults). One Opus reader (claude-opus-5-5),
in-session, read-only, for Tuesday s340.

Head `332135b818b3c84815363ce1a9c3687ff929aeea` on `b2231/x117-graph-no-resend`, ONE commit, one parent `3e53a9da`
(PR 76), 8 files (3 A, 5 M), every blob byte-equal to the kit's prototype, its message byte-equal to the kit's
`commit-message.txt` (266 bytes). **Main moved while the gate worked:** PR 77 (gate B2233's lane, Server paths only)
landed as `71c27cdf550cb19f054f1ac90fcad370a55d31bc` (one parent 3e53a9da). compare `main...332135b8`: ahead 1, behind
1, 8 files; branch ref one row = the head; open pull requests 0; open code-scanning alerts 0 (gh api GET at 16:03:12
and 16:28:30 AEDT). No path overlap; Graph, Logging, props, global.json, NuGet.config, slnx and `.github` unchanged
3e53a9da..71c27cdf (`git diff --quiet` rc 0). **Everything below was measured on the head AND on its squash onto
71c27cdf** (`git merge-tree --write-tree` = worktree write-tree `482372995d8a0f37ccba3bc00a1fefeea1729de5`, 839 files).

Measured 15:55 to 16:30 AEDT in scratch `fleet/state/s340/g2238/`: `clone` (`clone.py draft`: push URL
`invalid://no-push`, no identity; one `fetch` of main with the checkout's ssh command set in one process, never
printed), detached at the head; worktree `sq` = 71c27cdf with the head's 8 blobs staged. The kit's 16 tool files hash
equal to THE TOOLS; `gate/heavy.py` is the runner v3 (`df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`,
equal to `fleet/state/s339/d2232/runner-v3/heavy.py`). Every heavy job through it: 32 released lock folders in
`g2238/_quarantine/locks/`, 32 of 32 `owner.txt` naming `B2238_gate`, 0 `stale` moves; no other holder's lock touched;
nothing killed; no process of mine left. The probe file (never committed) is moved to `g2238/_quarantine/probe/`;
the clone's status is 0 rows. No write to the project checkout, the seat's lane, GitHub or Jira. Nothing to any
printer, device, tenant, Azure, Microsoft host or HP; every cell and probe ran against the landed in-process fake. No
mail.

## Totals on the main used (71c27cdf)

- Main's push run (hosted3.py, read by me): `HOSTED 71c27cdf...: PASS` at total 2991 both legs, succeeded 2987 / 2970,
  skipped 4 / 21, `RULES: clean (836 files)`, `GUARD: clean (30 files)` / `(31 files)`; seven check runs success.
  (Tuesday's PREDICTED post-77 figures 2991 / 836 / 30 / 31 hold.)
- Squash, locally: locked restore rc 0 (no file changed); build `0 Warning(s)`, `0 Error(s)`; Graph executable `Total:
  231, Errors: 0, Failed: 0`; whole solution **`total: 3019`, `failed: 0`, `succeeded: 3015`, `skipped: 4`** (2991 + 28);
  **`RULES: clean (839 files)`** (836 + 3); build/tests `Ran 117 tests` OK; publish then release guard **`GUARD: clean
  (30 files)` / `(31 files)`** (unchanged); `checks_gr.py` against 71c27cdf `CHECKS: 12 of 12 PASS`. PR 77's route
  cells and this lane's cells are green together. Tuesday's prediction (3019, 839, 30 / 31) MEASURED true.
- Head on 3e53a9da, locally: Graph 231 / 0 failed; whole `total: 3001`, `failed: 0`, `succeeded: 2997`, `skipped: 4`.
  Its hosted push run re-read: `HOSTED 332135b8...: PASS` at 3001 / 835 / 28 / 29, four jobs attempt 1 (control
  `--total 3002`: FAIL 4); `failed Datasec.` lines 0 on both legs (case-blind; control `Datasec.` 257 / 223 lines); the
  Graph test dll `passed` on both legs.

## Grades (round 1 of 2): Blocker 0, Major 0, Minor 2, Info 5. Nothing blocks landing; no fix round.

**F1 MINOR (a README line of another module made untrue by this landing).**
`src/Datasec.Suite.AdminApi/UniversalPrint/README.md:50-51` (Limits): "The Graph layer retries a 429 or a 503 within
its bounds, and so re-sends a submit with the same request id; whether the service makes a second cloud printer for a
re-sent submit is UNMEASURED." After this lane the submit (`PrintRegistrationClient.cs:82`, POST, default `ByMethod`)
ends `NotResent` on a 429 or 503 (probe G01: one send). What stays true: after a 401 the submit is refreshed and sent
once more (D2), with the same `client-request-id` and body. Outside this lane's owned paths (the kit forbids touching
it, rightly); owed to the AdminApi lane's next change; FOR-RECORDS carries it. Not a code defect. (No other app README
claims the old re-send: `git grep -i` of retry / re-send / sent again / 429 / 503 / throttl over `src/*/README.md` read
whole: SharePoint, OneDrive and Teams say only that the layer's "401, throttle ... rules apply", still true.)

**F2 MINOR (the README's limits do not name a PUT whose service effect is not idempotent).** `ByMethod` sends a PUT or
DELETE again on 429/503 because RFC 9110 section 9.2.2 names them idempotent (MEASURED: G01, PUT and DELETE 2 sends).
The README names the DELETE-404 case but not a PUT whose service-side effect is not idempotent (for example a content
PUT with a rename-on-conflict behaviour: a Graph option RELAYED from general knowledge, UNMEASURED), nor tells such a
caller to give `Never`. No landed caller sends a PUT or DELETE through `SendAsync` (16 `new GraphRequest(` callers at
71c27cdf: 10 GET, 4 POST, 2 PATCH; no `new HttpMethod(` in `src/`), so nothing lands unsafe. Owed: one README Limits
line in the next change of this layer, or in the first lane that adds a PUT caller.

**I1 INFO (the 401 re-send of a POST is by design: Q3's default, S4).** A POST or PATCH under `ByMethod` answered 401
is refreshed and sent once more (probe G03 `first 401`: 2 sends, 201). The kit names this (D2, R22: whether Graph acts
and answers 401 is UNMEASURED); not a finding.

**I2 INFO (.NET's `HttpMethod` equality is case-blind; the rule does not use it).** MEASURED (probe G04, .NET
10.0.404): `new HttpMethod("get") == HttpMethod.Get` is True and `.Equals` of every name with its upper-case form is
True, while `.Method` keeps the text as written; `MayResendAfterThrottle` compares `.Method` ordinally, so `get`, `Get`,
`gET`, `head`, `put`, `delete` are NOT sent again (1 send each: the safe side) and only the four upper-case names are.
`HttpMethod` is not sealed but `.Method` is not virtual (read). Names with a trailing or leading space, a tab, a
zero-width space, a Cyrillic `Е` or fullwidth letters are refused by `HttpMethod`'s constructor (`FormatException`)
before the layer; `G-E-T`, `GETX`, `GE`, `MERGE`, `QUERY`, `TRACE`, `CONNECT`, `OPTIONS` end `NotResent`. The internal
`HttpMethod.Normalize` the gate looked for does not exist on this runtime (reflection found none; `Parse` is public), so
what case reaches the wire for a lower-case name through a real handler is UNMEASURED; it cannot widen the rule.

**I3 INFO (a factory over one held stream: the kit's O3 guessed a short body; measured otherwise).** Probe G05, POST
under `Allowed`, 503 then 201, factory returning `new StreamContent(held)` over one stream: first send 4 bytes; the
second attempt ended the call `Transport`, `Attempts` 2, with the fake recording ONE send (by reading: the first
message's disposal disposed the stream). So no spent body went out, but such a caller reads a false `Transport`; the
README's "`Never` is for a request whose content factory cannot build the same bytes twice" covers it.

**I4 INFO (the mutants ran on the head, not the squash).** `MUTANTS: 10 of 10 MATCH, 10 of 10 undone equal` re-run by
the gate on the head (3e53a9da parent), every red set equal to its frozen expected set and to the seat's run line for
line. The mutants build and run only the Graph test project, whose inputs (Graph, Graph.Tests, Logging, the props) are
byte-equal on 71c27cdf (`git diff --quiet` rc 0), so the result stands there (DERIVED).

**I5 INFO (the seat's hosted PASS is on 3e53a9da's tree).** It proves the head on its parent, not the merge ref on
71c27cdf; my local squash runs are the proof until the PR's own run (landing.txt EXPECTED: 3019 / 839 / 30 / 31).

## The kit's gate list (FOR TUESDAY "THE GATE"), each answered

- `<BASE>..<head>` read whole: 8 files, 314 insertions, 14 deletions (`checks_gr.py`: rows 8, A 3, M 5; removed lines in
  GraphClient.cs exactly the 8 FROZEN; ThrottleTests.cs exactly D5's 2).
- **Can a request be sent twice when its rule forbids it?** No. The only path that sends again after a 429/503 is
  `continue` at the end of the `is 429 or 503` block, reached only past `if (!MayResendAfterThrottle(method, resend))
  throw ... NotResent` (`GraphClient.cs:506-508`); `MayResendAfterThrottle` (`:83-85`) is true only for `Allowed`, or
  `ByMethod` with `.Method` ordinally GET/HEAD/PUT/DELETE. Under `Never` the 401 path throws before any refresh (`:493`).
  MEASURED: probe G01 (429-then-201 and 503-then-201, six methods x three rules): POST and PATCH under `ByMethod` 1 send,
  every method under `Never` 1 send, all 24 forbidden rows `NotResent`; S01, S02, S06 green; eight concurrent POSTs on
  one client, 503 always: 8 sends, 8 `NotResent` (no shared state). The time-out / transport path is unchanged and
  never re-sends (G03: a transport failure on a GET under `Allowed` then 201: 1 send, `Transport`).
- **Is anything BASE sent again now not sent again beyond the rule?** No. GET, HEAD, PUT, DELETE under `ByMethod` 2
  sends with one wait (G01, S01); the walk passes `ByMethod` with `HttpMethod.Get` (`:668`; S07; G06: a walk page 401
  then 429 then 200 = 1 page, 3 sends, 1 refresh, 1 wait); the piece upload does not go through `CallLoopAsync` (it calls
  `SendAttemptAsync` directly, `:221`, `:229`, unchanged; the landed UploadTests green). The `MaxThrottleRetries` and
  wait bounds still apply after the new gate (G05: `Allowed` POST 429 always: 4 sends `Throttled`; with
  `MaxThrottleRetries = 0`: 1 send `Throttled`, not `NotResent`; GET 429 always: 4 sends `Throttled`, as BASE).
- **Can the 401 path loop or refresh twice?** No. `refreshed` is set before the one refresh and any later 401 throws
  (`:493-499`). MEASURED (G02, nine scripts): refreshes at most 1 in every row: 401,401 (POST ByMethod, GET Allowed) 2
  sends `Unauthorized`; 401,503,401 and 503,401,401 (GET) 3 sends `Unauthorized`; 401 x6 (PUT Allowed) 2 sends; 401 then
  201 under `Never` 1 send, 0 refreshes; 401 then 429 (PATCH ByMethod) 2 sends `NotResent`; S03, S04 green.
- **Can `NotResent` be raised for anything but a 429 or 503?** No. One throw site (`:508`), inside `if (answer.Status
  is 429 or 503)`; `git grep NotResent` outside the layer 0 lines. MEASURED (G03): a POST under `ByMethod` and under
  `Never` whose first answer is 400, 401, 403, 404, 405, 408, 409, 410, 412, 413, 425, 428, 431, 500, 501, 502, 504,
  507, 509, 529, 599, 302, 304 or 100: never `NotResent` (`HttpStatus`, or `Unauthorized` / one 401 re-send as above);
  a transport failure: `Transport`. An unreadable `Retry-After` or a past HTTP-date on a POST 429/503: `NotResent`
  (G05).
- **Did a landed cell's assertion change beyond D5's two lines?** No. The only test file modified is `ThrottleTests.cs`,
  diff = the method line and `}, resend: GraphResend.Allowed);`; every assertion kept (read). `checks_gr.py` checks 3
  and 6 PASS (34 landed files byte-equal, the project and lock files among them). Whole solution green on both trees;
  the random-conversation cell (D6) green.
- **Does a comment or the README state a Graph behaviour as fact?** No. Read whole: every Graph statement carries
  UNMEASURED (README 4 lines: the first paragraph, the 401 reason, the 429/503 reason, Limits) or is the layer's own
  rule; RFC 9110 sections cited for HTTP; `ResendTests`' summary says every fake answer is the test's ASSUMPTION. The
  README's "the methods ... Graph callers use" is a statement about this repository's callers (true: no OPTIONS/TRACE
  caller). F2 is a missing limit, not a false fact.
- **Can the method compare be fooled by case or by `HttpMethod` equality?** No (I2): ordinal on `.Method`, constant
  pattern; `HttpMethod.Equals`/`==` (case-blind, MEASURED) are not used; the fooled direction would be "not sent", the
  safe one.
- **The hosted run on both legs:** PASS (above). **`words.py`** over the added lines (314) and the message: `WORDS:
  clean (2 files)` (`--control` `CONTROL FIRED: 13 of 13`). **Check 11** (B2nnn / X1nn) added lines 0, message 0
  (control: the kit file 36). **Check 12** (Microsoft hosts) added lines 0, message 0 (checks_gr control FIRED).
  **gitleaks 8.30.1**: control rc 1 (leaks found: 1, a program-built token, never printed, moved to
  `g2238/_quarantine/leak-control`); the 8 head blobs, the added lines and the message under neutral names `1.txt` to
  `10.txt` rc 0; `gitleaks dir` over the clone rc 0.
- **The ten mutants re-run by the gate:** 10 of 10 MATCH, 10 of 10 undone equal (I4; `evidence-mutants.txt`).
- **The probe the kit asks for (a 429-then-201 POST under each rule, counting sends):** `ByMethod` 1 send `NotResent
  status 429 attempts 1`; `Allowed` 2 sends, 201, 1 wait; `Never` 1 send `NotResent`. The same for 503. (G01.)
- **CodeQL:** the pull request's own run (landing.txt step 3); not runnable locally.

## Every app module's FOR RECORDS line, re-printed at 71c27cdf

`git grep -n 'new GraphRequest('` outside the layer: 16 lines, identical file:line to 3e53a9da (cmp equal). GETs
unchanged: `MailReader.cs:113`, `:146`; `SharePointBrowser.cs:115`, `:146`, `:202`; `TeamsBrowser.cs:94`;
`MyDriveBrowser.cs:106`; `MyDriveFiles.cs:171`; `CsaStore.cs:229`; `PrintRegistrationClient.cs:100`. Walks unchanged:
`SharePointBrowser.cs:90`, `:250`; `TeamsBrowser.cs:140`. Now `NotResent` on 429/503: POSTs `SharePointFiles.cs:110`,
`MyDriveFiles.cs:133`, `TeamsFiles.cs:109` (`createUploadSession`), **`PrintRegistrationClient.cs:82`** (the landed
registration submit, `headers` as the fourth positional argument, compiles; F1); PATCHes `SharePointFiles.cs:195`,
`CsaStore.cs:137` (wrapped `CsaStoreException(GraphFailed)`). Piece uploads unchanged: `SharePointFiles.cs:114`,
`TeamsFiles.cs:113`, `MyDriveFiles.cs:137`. Identity.Entra and Server (`LibraryWiring.cs:26`): nothing. No switch on
`GraphFailure` outside the layer. Each line in FOR-RECORDS.md.

## Adversarial beyond the kit (three shapes outside each property; each covered or a named limit)

- P1 (no second send when forbidden): eight concurrent POSTs on one client (8 sends, 8 `NotResent`: covered); the same
  `GraphRequest` object sent in two calls (1 send each: covered); a POST 503 with a past HTTP-date or an unreadable wait
  (1 send `NotResent`: covered).
- P2 (allowed requests unchanged): a walk page 401 then 429 (covered, G06); `Allowed` POST 429 always (4 sends,
  `Throttled`, the landed bound: covered); `MaxThrottleRetries = 0` (`Throttled` after 1: covered).
- P3 (401): 503 then 401 then 401 on a GET (one refresh, 3 sends: covered); 401 x6 under `Allowed` (2 sends: covered);
  401 then 429 on a PATCH (`NotResent` after 2: covered).
- P4 (factory once): a factory over one held stream under `Allowed` (I3: `Transport`, named limit in the README);
  a factory that throws (README limit, by reading: `message.Content = content?.Invoke();` unchanged); POST 503 builds
  once (S06: covered).
- P5 (callers and landed cells): no `new HttpMethod(` in `src/` (covered by read); the new Server route of PR 77 green
  beside the rule (covered: squash whole 3019); no landed test outside the Graph folder scripts 429/503 on a POST or
  PATCH (whole solution green on both trees: covered).
- P6 (no value in texts): the `NotResent` message carries kind, status, attempts, wait and host only (S05 exact text);
  no header value or body byte in the added lines (gitleaks and checks 5, 11, 12); named limit: none.
- P7 (rule value): `(GraphResend)3` and `(-1)` refused (S08); a value passed by name after `headers` (S03/S06
  compile); `default(GraphResend)` is `ByMethod` (value 0, read): covered.
- Method name (the commission's own point): see I2, 28 names measured.

## Not run

CodeQL locally (no x86_64 program on this Mac; the PR's run is the check). The mutants on the squash tree (I4, DERIVED
equal). Any device, tenant or Microsoft host (none in scope). `repo_rules.py --source-documents` (forbidden). tmux pane
listing (Tuesday's at the merge, LANDING ORDER).

Files: `landing.txt` (with MAIN MOVES AGAIN), `pr-title.txt`, `pr-body.md`, `squash-subject.txt` (`#PRNUM`),
`squash-body.txt`, `FOR-RECORDS.md`, `evidence-runs.txt`, `evidence-mutants.txt`, `evidence-probes.txt`,
`evidence-probe-source.cs.txt`.
