GATE B2224: GO WITH FINDINGS @ 7b75c4b on main d483f57

Gate G1, one Opus reader (claude-opus-5-5), in-session, read-only, for Tuesday s339. Kit B2215 (seat X109; stamp S4:
Q1 "a" and Q2 "a" IN WORDS, Q3 to Q8 the defaults; every choice the coordinator's). ROUND 1 OF 2 of the Universal Print
registration-call lane. Head `7b75c4b657624558bed642a4c151ed45e8ad49a1` on `b2215/x109-up-registration-call`, ONE
commit, one parent `ba6734253c2d30c2a6b1b1929de6e0f1bee52f4b` (PR 71; the seat's rebased BASE), tree
`f057d59bf4cc5ea10248c5303a9f56d9b65ad7ff`, 821 files; `diff --name-status ba673425 7b75c4b6`: 10 rows (7 A: the five
`src/Datasec.Suite.AdminApi/UniversalPrint/` files and the two `tests/Datasec.Suite.AdminApi.Tests/UniversalPrint/`
files; 3 M: the AdminApi csproj and both AdminApi `packages.lock.json`), 1150 insertions, 1 deletion = the kit's 10
owned paths. The commit message equals the kit's `commit-message.txt` byte for byte (`cmp` rc 0, 299 bytes). gh api GET
(11:49:40, 12:16:54 and 13:12:19 AEDT, unchanged at each): main `d483f570ae8b0c9dd7cdad4496c054d41e835e1d` (PR 72, Teams; one parent ba673425),
compare main...head ahead 1 / behind 1 / 10 files, merge base ba673425, `matching-refs/heads/b2215` one row = the head,
open pull requests 0, open code-scanning alerts 0. Scratch `fleet/state/s339/g2224/` (clone by the kit's `clone.py
draft`: push URL `invalid://no-push`, no identity; worktree `sq` = the squash on d483f570; `probe/`, a console program
outside the clone over the head's built Release assemblies). Tool hashes: all 15 of my `gate/` copy equal the kit's THE
TOOLS; `heavy.py` 89223aca... = S8 = `fleet/state/s335/d2172/heavy.py`; the seat's rows file read by `cp`, sha256
25086217... = its STATUS. Nothing to any printer, device, tenant, registration service, Azure, Microsoft host or HP;
every request answered by a handler inside the process, hosts under example.test; no Jira; no write to the project
checkout, the seat's lane or GitHub.

## Grades: Blocker 0, Major 0, Minor 2, Info 9, plus one OPERATIONAL item for Tuesday (O1). Nothing in the code blocks landing.

## O1 (OPERATIONAL, NOT A CODE FINDING; ACT FIRST): a stale heavy slot of this gate holds slot 1

`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/wave1-heavy.lock.d/owner.txt` reads
`B2224_gate | pid 36769 | mt-gEscapeDropped: ...g2224/clone/tests/.../Datasec.Suite.AdminApi.Tests -noColor | slot 1 |
2026-11-29 12:05:13`. Pid 36769 is DEAD (`ps -p` 0 rows; no AdminApi test host running). Cause: my mistake. I stopped my
own background chain while its gate-mutant run was inside that job; the runner was killed with it, so it never moved its
slot folder away. The path guard refuses any `mv` of mine into the OXPd tree, and I did not get around it. **Until
someone moves that folder, every heavy job in the fleet has only slot 2** (gates B2223 and B2230 and every seat are
running now; jobs waited through the slot-2 rule after 12:05). Release it as the runner itself would: move the folder into
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s339/g2224/_quarantine/locks/` (the owner is this gate; no
other holder is touched). The kill also left the gate's clone in a mutated state (gEscapeDropped applied on top of my own
wrongly-ordered undo of the two D-1 rows, see METHOD NOTE). I put it back with `git checkout --` IN MY OWN SCRATCH CLONE
(`status --porcelain` 0 rows, the client file's sha256 f54b0276... = the head's blob) and re-ran the affected rows in
the `sq` worktree.

## THE KIT'S GATE LIST, each bolded question answered

1. **Can any request be sent before an argument check? NO (read + run).** `SubmitAsync` null-checks the submission and
   the tokens before `ToBody` and `SendAsync` (`PrintRegistrationClient.cs:78`, `:79`); every content rule of the
   submission runs in its constructor (`PrintRegistrationSubmission.cs:32` to `:52`), so no `PrintRegistrationSubmission`
   with a refused name, model, key or default id exists to send. `PollAsync` null-checks first (`:98`, `:99`); a
   `PendingPrintRegistration` is made only by `ReadSubmitted` (constructor `internal`), so its id always passed
   `IsServiceId`. Cells R03 and R12 green; gate probe G9: the three `ArgumentException` messages hold no argument text.
   Gate mutants: `gTrailSpaceTaken`, `gSurrogateTaken`, `gEmptyKeyTaken` (GATE3 below).
2. **Can the body or the poll address differ from A3's form? NO (read + run).** A3:143 step 3 (read by the gate): the
   POST with `client-request-id` and body `name`, `manufacturer` "HP", `model`, `device_id` (a fresh UUID),
   `device_type` "printer", `certificate_request` {`type` "pkcs10", `data`, `transport_key`}. `ToBody`
   (`PrintRegistrationSubmission.cs:90` to `:110`) writes exactly that order by `Utf8JsonWriter`; R01 asserts the order,
   values and the literal path. A3:145: `GET {registration}/api/v1.0/register?registration_id=...`; R05 asserts the
   literal. Probe D1: over 3012 ids (3000 random of 1 to 256 characters from the rule's alphabet, plus `.`, `..`,
   `...`, `~`, `-`, `_`, `a..b`, 256 `A`, the whole alphabet), every id the rule takes (3009) reached the handler with
   `Query == "?registration_id=" + id` exactly, path `/api/v1.0/register`, host the base's, one `=`, no `&`, no `#`;
   the 3 refused (`./`, `%`, `A%2FB`) are outside the rule (refused-but-in-rule 0). Probe D3: a base with a path
   (`.../tenant/x/`) puts both calls under it. One difference from A3, named in FOR-RECORDS (Info I8): the source app
   retries the POST on 500/502/503/504 and transport errors; this module retries what the Graph layer retries (429,
   503), D3 as stamped.
3. **Can an answer be taken with a member of the wrong shape? NO for every shape the kit names (run); the shapes outside
   it are below.** R06 (14 rows) and R08 (20 rows) green, each with its request count; the kit's mutants re-run by the
   gate (below) each turned their cells red. Gate probe: interval `5.0`, `5e0`, `5E0`, `1e2`, `-0`, `300.0`, `0.5e1`,
   `true`, `1e400`, `5.000000000000000001`, `2147483648`: each `MalformedAnswer` (TryGetInt32 reads only an integer
   literal; `-0` is refused by `< 1`); an id with `&`, `=`, `#`, `?`, `%26`, `+`, `/`, space, `\`, `;`, `,`, `:`, `@`,
   `é`, U+FF0F, NUL: each `MalformedAnswer`, 1 request; endpoint `wss:`, no host, bad port, tab, backslashes, `#`
   (empty fragment), `user%40host`: refused; a 65536-byte certificate taken, 65537 refused (R08); resource id DEL, tab,
   2049 refused, 2048 taken; cloud id a number or fullwidth A refused.
4. **Is any request not the one POST or the one GET? NO (read + check 8 + run).** `HttpMethod.Post` on one line (`:82`),
   `HttpMethod.Get` on one line (`:100`), `SendAsync` on exactly those two lines; no `HttpClient`, `HttpRequestMessage`,
   handler or `Authorization` in the module (`checks_up.py` check 8 PASS, control FIRED). Probe E: a 429 or 503 re-sends
   THE SAME POST (method and path asserted on every attempt). Probe F1: a submit plus a complete poll = 2 requests,
   both to `register.example.test`.
5. **Does any `ToString` or message carry a name, a model, an id, an address or a certificate byte? NO (read + run).**
   Fixed `PrintRegistrationSubmission[redacted]`; `PendingPrintRegistration[retry after <n> s]`;
   `PrintRegistrationPoll[complete|pending, retry after <n> s]`; `PrintRegistrationCompletion[certificate <n> bytes]`;
   the exception message from the kind only. R11 green (7 texts, 8 needles); `mIdInText` turns it red. The Graph layer's
   own `GraphCallException` message names the base address's host (`GraphCallException.cs:38`, its documented design;
   probe G8: no id, no path, the base host yes): Info I7.
6. **Does a fake answer assert a behaviour of the registration service as fact? NO (read).** The fake's summary: "Every
   answer of the registration service it gives is an ASSUMPTION of the test that scripts it"; the test class: "every
   answer an assumption of its cell"; README: "How the registration service really answers is UNMEASURED". Every
   constant's comment names its source (A3 section 4.2.2, or "this module's bound"; 65536 = the registration material's
   `MaxCertificateBytes` default, its README line 58). The README's "(measured on macOS arm64)" lines are the seat's
   probe, re-measured by this gate's probe (A0, C1, C2, C3).
7. **Does any line hold a client id or a sign-in? NO (read + scan).** A case-blind scan of the 1070 added lines for
   `client.?id|tenant|login.|authority|scope|sign-in|device code|password|secret`: only prose ("the admin sign-in ...
   is not in this module", "signing request", "Nothing here is secret") and the synthetic token source's summary;
   check 8 counts `devicecode`, `oauth2`, `client_secret`, `password` 0.
8. **The lock files against BASE's (check 4): PASS, measured twice.** `checks_up.py <clone> ba673425` check 4 PASS
   (control FIRED); my own `locks.py` against BASE ba673425 AND main d483f570: source lock 2 packages (Serilog 4.4.0,
   Serilog.Sinks.File 7.0.0, both with BASE's version and content hash), projects graph, logging, secrets,
   universalprint; test lock 23 packages (21 at BASE + the same two), projects those plus adminapi; not-in-base 0 (its
   control, every hash altered, lists every package). **No other project's lock file names AdminApi at d483f570**
   (`git grep -l -i datasec.suite.adminapi d483f570 -- '*packages.lock.json' '*.csproj' '*.slnx'`: the slnx, the
   AdminApi csproj, the AdminApi test csproj and the AdminApi test lock only; control `datasec.suite.onedrive` finds the
   Server lock files). The csproj is C1's frozen text (check 3 PASS).
9. **The hosted run on both legs: PASS, re-read by the gate.** `hosted3.py 7b75c4b6... --total 2854 --rules 821
   --skipped-linux 4 --skipped-windows 21 --unit 117 --floor 117 --hardened-scan --guard-linux 28 --guard-windows 29`
   rc 0 `HOSTED 7b75c4b657624558bed642a4c151ed45e8ad49a1: PASS` (linux 2854 / 2850 / 4, windows 2854 / 2833 / 21,
   guards 28 / 29, secret-scan both planted controls, rules 821 and 117); control `--total 2855` FAIL 4 rc 1; `failed
   Datasec.` lines 0 on each leg (control `Datasec.` 223 on linux). Evidence: `evidence-hosted.txt`.
10. **`words.py`, checks 11 and 12 and `gitleaks` over the added lines and the message: clean.** `words.py --control`
   `CONTROL FIRED: 13 of 13`; `words.py added.txt msg.txt` `WORDS: clean (2 files)`; check 11 (B-numbers, seat ids) 0
   and check 12 (Microsoft hosts) 0, each control FIRED; `CHECKS: 12 of 12 PASS` at BASE ba673425. gitleaks 8.30.1:
   planted control (a token built in-process from two halves, never printed) rc 1, then moved to `_quarantine/`; the 10
   head blobs, the message and `added.txt` under neutral names `1.txt` to `12.txt` rc 0 `no leaks found`.
11. **The ten mutants, re-run by the gate ON THE REBASED HEAD (the seat ran them on 43edfe24 only): `MUTANTS: 10 of 10
   MATCH, 10 of 10 undone equal`,** each with the same reds as the seat's (mManufacturer R01; mPathWrong R01 R05;
   mPendingAsDone R05 R07 R11; mServiceIdWidened R06 (2 rows); mIntervalUnbounded R06; mHttpsTaken R08 (3 rows: printhttp,
   tokenhttp and printrelative on macOS, as the kit's platform line says); mUserInfoTaken R08; mCertificateUnbounded R08;
   mControlCharTaken R03 (3 rows); mIdInText R11); clone `status --porcelain` 0 rows after. `evidence-mutants-kit.txt`.
12. **CodeQL:** not runnable on this machine (kit FACTS 6); the pull request's own run is the check (landing.txt).

## D-1 RULED: KEEP. (i) NEEDED, (ii) NARROW, (iii) the missing cell is a MINOR (F1), owed in round 2

- **(i) Needed, reproduced by the gate at the head.** Probe A0: plain System.Text.Json (`JsonDocument.Parse` then
  `GetString`) on `"\uD800"` and on a raw 0xFF byte THROWS `System.InvalidOperationException` (macOS arm64, the
  project's .NET 10.0.404 SDK). At the head, A1 to A8 (a lone high or low surrogate escape or a raw 0xFF in
  `registration_id`; a lone surrogate in each of the five read completion members) each end
  `PrintRegistrationException MalformedAnswer` with 1 or 2 requests. **With the two catches removed** (gate rows
  `gD1SubmitCatchDropped` + `gD1PollCatchDropped` applied, the client then hashing fe7e8d0d... = the kit's prototype
  exactly, so D-1 is the seat's only change to the prototype's code), rebuilt, the same probe: A1 to A8 each THROW
  `System.InvalidOperationException` out of `SubmitAsync` / `PollAsync`, a third exception type against D5/D6 "anything
  else MalformedAnswer" (`evidence-probe-nocatch.txt`). A9 (a surrogate in the UNREAD `notification_url`) and A10 (in an
  unread member's NAME) do not throw either way: `TryGetProperty` never decodes them.
- **(ii) Narrow: it cannot swallow an InvalidOperationException that is not a malformed answer (read + run).** Each
  `try` (`:125` to `:157`, `:163` to `:193`) holds only `JsonDocument.Parse` of the already-read body, `TryGetProperty`
  / `GetString` / `TryGetInt32` (each guarded by its `ValueKind` test first, so their wrong-kind
  `InvalidOperationException` is unreachable), the two regexes (no timeout set), `Convert.TryFromBase64String`,
  `Uri.TryCreate` and two constructors that only assign. No `await`, no Graph call, no token source, no cancellation
  token and no disposable but the `JsonDocument` of the `using` inside the same block (so no `ObjectDisposedException`, the
  `InvalidOperationException` subclass, can arise there). `SendAsync` is OUTSIDE both `try` blocks (`:82`, `:100`).
  Run (probe B, at the head): a disposed `HttpClient` (submit B1, poll B6) leaves as `GraphCallException Transport`; a
  handler throwing `InvalidOperationException` (B4) leaves as `GraphCallException Transport`; a token source throwing
  `InvalidOperationException` (B3) leaves as `GraphCallException Unauthorized` with 0 requests; a caller's token
  cancelled before the call (B2) or inside the handler (B5) leaves as `TaskCanceledException`. None became
  `MalformedAnswer`. The pattern is the landed one: `GraphClient.cs:369` and `:718` catch the same exception for the
  same reason, as do the landed OneDrive, SharePoint, Teams and Mailflow readers.
- **(iii) No cell reaches either catch (gate rows `gD1PollCatchDropped`: Total 54 Failed 0; `gD1SubmitCatchDropped`:
  GATE3 below).** The landed precedent puts such shapes in cells (`tests/Datasec.Suite.Graph.Tests/PagingTests.cs:164` to
  `:170`, five `*-lone-surrogate` rows; the Contracts tests' `\ud800` rows). So this is a cell owed, not an acceptable
  named limit: **F1 MINOR**, below.

## TUESDAY'S POINTS

- **(a) The three shapes outside the frame (stamp S1), as the seat named them (STATUS R20 i to iii, README Limits) and
  as probed at the head:** (i) **a member named twice is read by its LAST copy:** `{"registration_id":"a/b",
  "registration_id":"GOODTWO"}` is TAKEN and the poll then asks for `GOODTWO` (C1a); good-then-bad is refused (C1b); a
  completion with `"certificate":"@@@@"` first and a valid one last is complete (C1d); `print_svc_url` `http://...`
  first and https last is complete with the https one (C1e). No throw of another type. This matches the README line and
  the seat's R20 (i): a named limit, Info I1. (ii) **A Unicode format character is taken and sent JSON-escaped:** U+202E
  and U+200B inside, U+200B at the end, U+FEFF at the start, and also U+2028 inside, U+E000 and U+FFFF are each `IsText`
  true, sent as `‮` and so on, and round-trip (C2). U+2028, U+00A0 and U+3000 at either END are refused (they are
  white space to `char.IsWhiteSpace`). The README says "such as U+202E or U+200B": it covers these (Info I2).
  (iii) **`5.0` and `5e0` are `MalformedAnswer`** (C3, as README and STATUS say), with no other exception type.
- **(b) The poll address: CONFIRMED.** Every id the rule accepts reached the fake unchanged (3009 of 3009, probe D1) and
  no accepted id can add a query member (`&`, `=`, `#` are outside the rule: D2 refused each with 1 request).
  `Uri.EscapeDataString` is therefore a no-op on every accepted id (the rule's alphabet is RFC 3986's unreserved set):
  gate row `gEscapeDropped` (the escape removed) is expected to leave every cell green (GATE3 below) and is harmless
  defence in depth (Info I3).
- **(c) The 429/503 re-send: the SAME `client-request-id` and the SAME `device_id`, no second id is made.** `ToBody` and
  the header array are built once per `SubmitAsync` (`:80`, `:81`); the layer re-invokes the content factory
  `() => Json(body)` over the same bytes per attempt (`GraphClient.cs`, `Build` per attempt). Run (probe E, a recording
  `IGraphDelay`, no sleep): `429,200` 2 requests, 1 distinct request id, 1 distinct device id, 1 distinct body, 1 wait;
  `503,503,200` 3 requests, all 1 distinct, 2 waits; `401,200` (one refresh) 2 requests, same ids. README Limits states
  it (R15).
- **(d) The completion's two endpoints have NO host rule (Q4, R16).** Taken, measured (probe G2): `https://[::1]/`,
  `https://127.0.0.1/`, any port (8443), an IDN host, a query, upper case (normalised), and surrounding spaces (trimmed
  by `Uri`); `https://@host/` with an EMPTY user info is taken with the `@` kept in `AbsoluteUri` (Info I4). FOR-RECORDS
  says plainly: **a later slice that SENDS a device assertion (or anything) to either endpoint must add a host rule
  first.**
- **(e) The Bearer: through the Graph layer only, to the base origin only, never to the completion's endpoints. CONFIRMED.**
  The module sets no Authorization (check 8: `.Authorization` 0); `GraphClient.Build` adds the Bearer;
  `ResolveAddress` -> `OnBaseOrigin` (`GraphClient.cs:746` to `:768`) refuses any address off the base's https host and
  port. Probe F1: every request went to `register.example.test` and carried the Bearer; the completion's `print` and
  `token` hosts received no request. No code path of the module sends to `PrintServiceAddress` or `DeviceTokenAddress`
  (they are only assigned and returned).

## ADVERSARIAL BEYOND THE KIT (three shapes or more per property; each covered or named)

- P1 (nothing sent for a refused argument): name or model with a control or surrogate (R03), a null client, null
  pending, null tokens (R12), the default id (R12), an empty key only (`gEmptyKeyTaken`, GATE3). Covered. A caller token
  already cancelled still let one request reach the in-process handler (probe B2: `[requests 1]`, then
  `TaskCanceledException`): that is the landed Graph layer and HttpClient's order, not this module's, and it is not an
  argument refusal (Info I6).
- P2 (one body form): a name with `"` and `\` (escaped `"`, `\\`, round-trips), a non-ASCII name (`é`), a
  name of 256 characters (R03's `long` refuses 257); the caller mutating its key array after construction does not
  change what is sent (G10: the copy taken at construction). Covered.
- P3 (Bearer to the base origin only): base with a path (D3), every accepted id (D1), the 302 answer to a submit (G5d:
  `GraphCallException HttpStatus 302`, not followed by the layer). Covered.
- P4 (answers by the rules): base64 with white space or line feeds inside the certificate is TAKEN (G1: .NET's
  `Convert.TryFromBase64String` skips white space), url-safe `-_` and unpadded text refused, PEM armour refused (Info
  I5); a 200 poll with an empty body, a UTF-8 BOM, JSON comments, a trailing comma, or nesting deeper than the reader's
  default: each `MalformedAnswer` (G6, G6c to G6e, G7); a 202 poll with a completion body is pending (G6b, body not
  read: correct by D6). A submit answered 201 or 202 with a valid id is TAKEN, 204 empty refused (G5 to G5c): the
  submit takes any 2xx, statuses UNMEASURED (Info I9). Gate rows: `gResourceSpaceTaken`, `gFragmentTaken`,
  `gAddressLengthDoubled`, `gServiceIdLengthDropped`, `gPollOkAny` each turned their cell red (MATCH); `gCloudIdEndDollar`
  SURVIVED (F2); `gCertZeroTaken` SURVIVED (Info I5: the `written < 1` line is reached only by an all-white-space
  certificate text, DERIVED; the length pre-check refuses the empty text first).
- P5 (no user text): exception messages of three refused arguments hold none (G9); the layer's 403 message holds no id
  and no path (G8). Covered.
- P6 (layer failure unwrapped): 403/404 (R10), 302 (G5d), disposed client (B1, B6), throwing handler (B4), token source
  (B3). Covered.
- P7 (no other call): read; check 8. P8 (landed cells green): the squash's whole solution below.

## FINDINGS

- **F1 MINOR (cell owed in round 2): no cell reaches D-1's two catches.** Measured above: without them, eight answer
  shapes leave as `InvalidOperationException`; with them, `MalformedAnswer`; the suite stays green either way. Owed: one
  row of R06 (`idsurrogate`: `{"registration_id":"\uD800"}`) and one of R08 (`devicesurrogate`: the completion with
  `"cloud_device_id":"\uD800"`), each `MalformedAnswer`, so that dropping either catch turns a cell red (the form of the
  landed `PagingTests` rows).
- **F2 MINOR (cell owed in round 2): the cloud device id's end anchor is seen by no cell.** Gate row `gCloudIdEndDollar`
  (`\z` -> `$` in `CloudDeviceIdText`) leaves all 54 cells green: R08 has `devicebad` (`a/b`) and `devicelong`, but no
  id ending in a line feed, where R06 has `idnewline` for the service id. The head's rule refuses it (it is `\z`).
  Owed: an R08 row `devicenewline` (`"SYNTHETIC-CLOUD\n"`).
- **I1** a member named twice is read by its last copy (an earlier bad copy is overridden): README-named limit;
  confirmed by run (C1).
- **I2** format, line-separator, private-use and non-character code points inside a name or model are taken and sent
  JSON-escaped (README names U+202E and U+200B "such as").
- **I3** `Uri.EscapeDataString` is a no-op on every id the rule takes (3009 of 3009); harmless.
- **I4** the endpoint rule takes an empty user info (`https://@host/`, `@` kept), surrounding spaces (trimmed), IP
  literals and any port: all within R16 (no host rule), to be closed by the host rule a sending slice adds.
- **I5** the certificate's base64 may hold white space (taken by .NET's decoder); the `written < 1` test is reached only
  by an all-white-space text and no cell holds one (`gCertZeroTaken` survived). The bytes are handed back as given (R16's
  neighbour, README).
- **I6** (landed Graph layer, not this lane's) a call made with an already-cancelled token still reaches the in-process
  handler once before the cancellation surfaces (B2).
- **I7** (landed Graph layer, its documented design) `GraphCallException`'s message names the base address's host: for
  this module that is the registration service's host, a setting, not a secret.
- **I8** the retry set differs from the source app's (A3:143: 500/502/503/504 and transport errors, 3 attempts; here the
  layer's 429 and 503): which the service needs is UNMEASURED (FOR-RECORDS).
- **I9** the submit takes any 2xx with a valid id (201, 202 taken; 204 empty refused): the service's status is
  UNMEASURED (README's Limits names statuses as unmeasured).

## LANDING ON THE MOVED MAIN d483f570 (MEASURED)

- Main d483f570's own push run, read in `fleet/state/s339/maind483/hosted.out` (last line `HOSTED
  d483f570ae8b0c9dd7cdad4496c054d41e835e1d: PASS`): linux total 2855 (twice) / succeeded 2851 / skipped 4, windows 2855
  / 2834 / 21, guards 28 / 29, RULES 818; seven check runs success (three Analyze rows included).
- **The squash tree:** `git merge-tree --write-tree d483f570 7b75c4b6` = `83373ab38a636cfd42bc001b6acf49b9fbcb4a48`, and
  the overlay (d483f570's index with the head's 10 blobs; every M path at d483f570 equal to ba673425's bytes, every A path
  absent) = the same tree, 825 files: ONE tree. **Overlap with PR 72: NONE** (`diff --name-only ba673425 d483f570`: 8
  rows, all under `src/Datasec.Suite.Teams/` and `tests/Datasec.Suite.Teams.Tests/`; AdminApi count 0); no file of the
  rebase rule's guarded paths changed.
- **On that tree (worktree `sq`), through the counting runner:** locked restore (CI=true) rc 0; build `0 Warning(s)`,
  `0 Error(s)`; whole solution `total: 2908`, `failed: 0`, `succeeded: 2904`, `skipped: 4` (= PREDICTED 2855 + 53), the
  AdminApi test dll `passed`; publish linux and windows (ci.yml lines 48 and 78) rc 0, `release_guard.py` `GUARD: clean
  (28 files)` and `GUARD: clean (29 files)` (= main's: the server does not reference AdminApi); `build/tests` `Ran 117
  tests` `OK`; `repo_rules.py` (no `--source-documents`) `RULES-NOTE: R5 hash half NOT RUN (no supplied-source folder
  here)`, `RULES: clean (825 files)` (= 818 + 7). Evidence: `evidence-squash.txt`.

## GATE3 (the gate rows re-run in `sq` after O1)

Fourteen gate rows (`evidence-gate-mutant-rows.json`, sha256 53454ae9...), each one edit, the AdminApi test project
built and its executable run whole through the counting runner. Run 1 (clone; 9 rows reached before O1, on the base
named in the METHOD NOTE) and run 3 (`sq` = the squash tree 83373ab3; 6 rows):

| Row | Edit | Result |
|---|---|---|
| gResourceSpaceTaken | resource rule `c < '!'` -> `c < ' '` | R08 red: MATCH |
| gFragmentTaken | the address rule's fragment test removed | R08 red: MATCH |
| gAddressLengthDoubled | `> MaxAddressLength` -> `> MaxAddressLength * 2` | R08 red: MATCH |
| gServiceIdLengthDropped | the service id's length test removed | R06 red: MATCH |
| gPollOkAny | `!= HttpStatusCode.OK` -> `== HttpStatusCode.Ambiguous` | R07 red: MATCH |
| gIntervalDefaultSix | `DefaultIntervalSeconds = 5` -> `6` | R04, R05 red: MATCH |
| gTrailSpaceTaken | `IsText`'s trailing white-space test removed | R03 red: MATCH |
| gSurrogateTaken | `IsText`'s surrogate test removed | R03 red: MATCH |
| gEmptyKeyTaken | the empty public-key test removed | R12 red: MATCH |
| gD1SubmitCatchDropped | `ReadSubmitted`'s InvalidOperationException catch removed | 54 green: SURVIVES (F1) |
| gD1PollCatchDropped | `ReadCompletion`'s InvalidOperationException catch removed | 54 green: SURVIVES (F1) |
| gCloudIdEndDollar | cloud id regex `\z` -> `$` | 54 green: SURVIVES (F2) |
| gCertZeroTaken | `written < 1` -> `written < 0` | 54 green: SURVIVES (I5; reachable only by all-white-space text) |
| gEscapeDropped | `Uri.EscapeDataString(id)` -> `id` | 54 green: SURVIVES (expected: I3, equivalent on every accepted id) |

Every row undone equal True. After run 3: `sq` tree still 83373ab3, worktree diff 0, the AdminApi executable rebuilt
and run `Total: 54, Errors: 0, Failed: 0`; the clone `status --porcelain` 0 rows. Logs: `g2224/logs/mutants-gate.out`,
`mutants-gate3.out`, `mb-*.log`, `mt-*.log`.

## METHOD NOTE (my own errors, stated)

I applied the two D-1 rows to the same file one after the other and undid them in the SAME order. Each undo restores its
own pre-copy, so the second undo put back the first mutant's state. Both undos printed `equal True` because each
compares against its own copy. The first gate-row run then ran 9 rows on a base with the submit catch absent. Those 9
rows are still valid for what they test (none of their cells offers text that is not valid; each row's own sha256 is
printed against that base, 731d9a06...), but I re-ran `gD1SubmitCatchDropped` and the rows that run had not reached, in
`sq`. Stopping that chain then left O1. Neither error touched the project checkout, the seat's lane or GitHub.

## NOT RUN

Local CodeQL (FACTS 6). `repo_rules.py --source-documents` (never). The hosted run of the squash (that is the pull
request's own run, landing.txt). Nothing against any device, tenant or service.
