GATE B2242: GO WITH FINDINGS @ 3acb300 on main 33e3598

Gate G1, OXPd, Universal Print registration second part (kit B2236, seat X120; S4: Q1 "a" and Q2 "a" IN WORDS, Q3 to
Q10 the defaults). Round 2 of 2 of the registration-call lane for gate B2224's owed rows F1 and F2; round 1 of 2 of
the device-token messages. One Opus reader (claude-opus-5-5), in-session, read-only, for Tuesday s340.

Head `3acb300bbe4d47c7788557127dfacbdde3b25209` on `b2236/x120-up-round2`, ONE commit, one parent `33e3598a` (PR 78),
6 files (3 A, 3 M), every blob byte-equal to the kit's prototype, its message byte-equal to the kit's
`commit-message.txt` (356 bytes). Main did NOT move while the gate worked: `33e3598a21f15188a191e7b1bf88fa2ef1f697f7`
at 17:22:56 and 17:44:50 AEDT (gh api GET); compare `main...3acb300b` ahead 1, behind 0, 6 files; branch ref one row;
open pull requests 0; open code-scanning alerts 0. X121's branch `b2237/x121-l8-card-path` (9930ede3) adds 5 files under
Adapters.Oxpd1.Agents/Accessories and its tests only: disjoint. Main is the head's parent, so the squash tree is the
head's tree (`git merge-tree --write-tree` = `a0f2a7b9ec7cd267da9f1f843ace234629855354` = `3acb300b^{tree}`, 842 files).

Measured 17:22 to 17:45 AEDT in scratch `fleet/state/s340/g2242/`: `clone` (`clone.py draft`: push URL
`invalid://no-push`, no identity), detached at the head. The kit's 15 tool files hash equal to THE TOOLS; `gate/heavy.py`
is the runner v3 (`df9add82...249c28`, equal to `fleet/state/s339/d2232/runner-v3/heavy.py`). Every heavy job through
it: 36 released lock folders in `g2242/_quarantine/locks/`, 36 of 36 `owner.txt` naming `B2242_gate`, 0 `STALE`
lines; no other holder's lock touched; nothing killed; no process of mine left. The probe cell (never committed) was
moved to `g2242/_quarantine/probe/`; the clone's status is 0 rows. No write to the project checkout, the seat's lane,
GitHub or Jira. Nothing to any printer, device, tenant, registration or device-token service, Azure, Microsoft host
or HP; no mail.

## Totals on the main used (33e3598a)

- Main's push run (hosted3.py, read by me): `HOSTED 33e3598a...: PASS` at `--total 3019 --rules 839 --guard-linux 30
  --guard-windows 31`.
- Head = squash, locally: locked restore `--force` rc 0, 56 of 56 lock files equal; build `0 Warning(s)`, `0 Error(s)`;
  AdminApi executable `Total: 92, Errors: 0, Failed: 0` (54 + 38); whole solution **`total: 3057`, `failed: 0`,
  `succeeded: 3053`, `skipped: 4`** (3019 + 38; run 2, see I3); **`RULES: clean (842 files)`** (839 + 3); build/tests
  `Ran 117 tests` OK; publish then release guard **`GUARD: clean (30 files)` / `(31 files)`** (unchanged);
  `checks_x120.py` against 33e3598a `CHECKS: 12 of 12 PASS`, every control FIRED.
- Head's hosted push run re-read: `HOSTED 3acb300b...: PASS` at 3057 / 842 / 30 / 31, four jobs attempt 1 (control
  `--total 3058`: FAIL 4); `failed Datasec.` lines 0 on both legs (case-blind; control `Datasec.` 224 / 258 lines);
  the AdminApi test dll `passed` on both legs.

## Grades: Blocker 0, Major 0, Minor 1, Info 6. Nothing blocks landing.

**F1 MINOR (BuildAssertion can return an assertion TokenForm refuses).** `TokenForm` takes 1 to `MaxAssertionLength` =
262144 characters (`DeviceTokenMessages.cs:49`, `:254`); the completion reader takes a certificate of up to 65536
bytes (`PrintRegistrationClient.cs:48`). The kit's welcomed probe, MEASURED (probe A): a 65536-byte random certificate
gives an assertion of 125723 characters (taken); all `0xFF` (base64 `/`, not escaped) 117190 (taken); but a certificate
whose base64 is all `+` gives a 524315-byte header JSON (the writer writes each `+` as `+`, six characters) and an
assertion of 699730 characters, which `TokenForm` refuses with `ArgumentException`. The largest all-`+` certificate
that still fits: 24512 bytes. In every row the `x5c` element read back equals the certificate's base64, the signature
verifies and no part carries padding. So the two public steps compose to an exception outside the module's failure
kinds for a completion the module itself accepted. Real issued certificates are far smaller and no landed caller
composes the two (nothing sends), so nothing lands unsafe. Owed to the transport slice (the first caller that composes
them): align the two bounds, or name the limit in the README.

**I1 INFO (gate B2224's F1 and F2 closed).** The three owed rows are green on the landed code and each mutant turns its
row red: `mSubmitCatchNarrowed` R06, `mPollCatchNarrowed` R08, `mCloudIdEndDollar` R08 (gate-run, below).

**I2 INFO (gate B2238's F1: DISCHARGED).** The line "The Graph layer retries a 429 or a 503 within its bounds, and so
re-sends a submit with the same request id" is gone (check 10: the phrase on 0 lines). The new line (README:75-77) says
re-sending a submit after a 401, 429 or 503 is the Graph layer's own rule for a POST and the module sets none: true on
33e3598a (probe G). Its "(measured on macOS arm64)" for "the same request id and the same body" was gate B2224's probe
on the OLD layer; re-measured here on PR 78's layer: 401 then 200 = 2 sends, 1 request id, 1 body, 1 refresh.

**I3 INFO (a landed cell outside this lane went red once under load).** The gate's first whole run printed `failed: 1`:
`Datasec.Suite.Adapters.Oxpd1.Tests.ContextTests.N08_...(shape: "open")`, `Assert.Single() Failure: The collection
was empty` at `ContextTests.cs:354` (the cell gives a 1 s client timeout against a 3 s stub delay and asserts the stub
saw one request). This lane changes no Adapters.Oxpd1 file and no Oxpd1 project references AdminApi (`git grep -l -i
adminapi` over both csproj: none), so the cell's inputs are byte-equal to main's. Control: the Oxpd1 executable alone on
the head `Total: 185, Failed: 0`; the whole solution again `failed: 0` (3057); both hosted legs green. Named, not
re-run to green: FOR-RECORDS carries it to the Adapters.Oxpd1 lane (X119 is live there).

**I4 INFO (the signer is trusted, by design).** Probe D: a signer returning 256 zero bytes is taken (the module checks
only the length; the cells verify); a null signature and a 384-byte one are `SignatureRefused` after one ask; a signer
that throws `CryptographicException` leaves `BuildAssertion` as that exception after one ask (not in the XML
exception list). Not a defect: the signer is the caller's (D5).

**I5 INFO (a member named twice is read by its last copy).** MEASURED (probe E): `{"Nonce":"FIRST","Nonce":"SECOND"}`
reads `SECOND`; `access_token` twice reads the last. The kit's R25, now measured.

**I6 INFO (the mutants ran on the squash tree).** Main is the head's parent, so the gate's mutant run is on the exact
tree that lands: `MUTANTS: 13 of 13 MATCH, 13 of 13 undone equal`, every red set equal to the seat's line for line
(`mSignatureLength` also turns D11 red, a listed cell, as the seat named).

## The kit's gate list (FOR TUESDAY "THE GATE"), each answered

- `<BASE>..<head>` read whole: 6 files, 614 insertions, 9 deletions (`checks_x120.py`: rows 6, A 3, M 3; test file
  added 6, removed 0, the six FROZEN lines; the exception file's member order and constructor unchanged; the four
  build files and six landed module files byte-equal).
- **Do the three owed rows reach the two catches and the end anchor?** Yes: each mutant's red (I1). The rows sit at
  `PrintRegistrationTests.cs:166`/`:186`, `:232`/`:258`, `:233`/`:259`.
- **Can either form differ from A3's text?** No. `ChallengeForm` reads exactly `grant_type=srv_challenge&windows_api_version=2.0`
  (D01; probe F), and each call returns a new array; `TokenForm("a.b.c")` reads
  `grant_type=urn%3Aietf%3Aparams%3Aoauth%3Agrant-type%3Ajwt-bearer&request=a.b.c` (D08; probe F); the assertion goes
  in unescaped because `IsAssertionText` admits only letters, digits and `- _ .` (`=`, `+`, `%`, a space, `é`, a
  fullwidth digit each `ArgumentException`, probe F); A3:161 and :163 read as the README's table.
- **Can the header or claims differ from A3:162's members, order or values, or a part carry padding or a non-base64url
  character?** No. Members written in order by one `Utf8JsonWriter` each (`:200-205`, `:216-223`), checked by D04's
  ordered name lists; `x5c` the standard base64 (`mX5cUrlSafe` red); probe B: a nonce of all 94 printable characters
  (7 JSON `\u` escapes) reads back equal, the assertion alphabet holds and the signed data equals the first two
  parts; probe A: no `=` in any assertion up to 699730 characters.
- **Can the signer be asked before an argument check, twice, or with other bytes than the signing input?** No.
  `BuildAssertion:77-88` checks completion, nonce, signer, the nonce rule and the client id before `:91`, the one call;
  D05/D06; probe B (tab, DEL, `é`, NBSP, fullwidth, lone surrogate, NUL nonces: asked 0) and probe D (a null
  completion with a bad nonce: `ArgumentNullException`; a bad nonce with an empty client id: `ArgumentException`; asked
  0). The data handed to the signer is the ASCII of the returned first two parts (D05; probe B).
- **Can a signature of the wrong length be returned?** No: `:92` refuses null and every length but 256 (D07; probe D
  null, 0, 255, 257, 384); `mSignatureLength` red.
- **Can an answer be taken outside its rule, or leave as an exception of a third type?** No. One reader `Read<T>`
  (`:171-190`) catches `JsonException` and `InvalidOperationException`; probe E: a BOM, a trailing comma, a comment,
  an empty body, `default` memory, 65-deep arrays, 71-deep objects, two roots, an invalid UTF-8 byte, an overlong
  UTF-8 sequence, an escaped space or DEL, `é`, a null or object nonce: each `MalformedAnswer`. `expires_in` `"+5"`,
  `" 5"`, `"5 "`, an Arabic-Indic digit, `"0x10"`, `1e3`, `1E2`, `3599.0`, `2147483648`, `-0`, `"-1"`, `""`, `null`,
  `true`, `"00000"`, `"99999"`, `[5]`: each `MalformedAnswer`; `"00005"` and `"5"` read as 5 s (within the rule:
  1 to 5 digits). 65536 escaped `t` read as 65536 bytes (the bound counts characters, as the README says).
  `mSurrogateEscapes`, `mTokenUnbounded`, `mExpiryUnbounded`, `mPrintableSpace` red. The one path out of the kinds is
  the composed `TokenForm(BuildAssertion(...))` of F1.
- **Does any text carry a nonce, a token, a client id, an id or an address?** No. D11 (four texts, seven needles);
  the `ArgumentException` of an empty client id holds neither the nonce nor a digit run of the id (probe D); the
  exception message is built from the kind only (`PrintRegistrationException.cs`, unchanged constructor, check 9);
  `CloudDeviceToken.ToString` is the fixed mask.
- **Does any line send, make a network object, hold a key, a certificate or a client id value?** No. Check 8 over the
  two new source files: `httpclient`, `httprequestmessage`, `httpmethod`, `sendasync`, `authorization`,
  `client_secret`, `password`, `privatekey`, `pkcs8`, `rsa.create`, `x509certificate` 0, GUID-shaped literals 0
  (controls FIRED); read whole: the module's only crypto call is `CryptographicOperations.ZeroMemory`; the RSA key
  is the test signer's (`RSA.Create(2048)` in `DeviceTokenMessagesTests.cs:20`); the client id is a parameter; the
  cells' client id is the synthetic `00000000-0000-4000-8000-000000000001`. Every test host is under `example.test`;
  `https://localhost` is a claim's text.
- **Does a comment or the README state a service behaviour as fact?** No. Read whole: every device-token statement is
  "Not measured" (table) or UNMEASURED (three Limits bullets); the .NET statements carry "measured on macOS arm64" (the
  `InvalidOperationException` comment, RELAYED from the readers'; the `+` escape, MEASURED again by probe A/B);
  "RS256, that is RSASSA-PKCS1-v1_5 with SHA-256" is the algorithm's definition (RFC 7518, not cited in the line) and A3
  is named. Words: one Limits bullet calls "the JSON writer's escapes in the assertion" UNMEASURED together with the
  service's forms; the escape itself is measured (the line beside it says so for the submit). Not a false fact.
- **The hosted run on both legs:** PASS (above). **`words.py`** over the 614 added lines and the message: `WORDS: clean
  (2 files)` (`--control` `CONTROL FIRED: 13 of 13`). **Check 11** (B2nnn / X1nn) 0; **check 12** (Microsoft hosts) 0;
  controls FIRED. **gitleaks 8.30.1**: control rc 1 (1 leak, a program-built value, never printed, moved to
  `g2242/_quarantine/gl-control-planted`); the 6 head blobs, the message and the added lines under neutral names `1.txt`
  to `8.txt` rc 0; `gitleaks dir` over the clone rc 0.
- **The thirteen mutants re-run by the gate:** 13 of 13 MATCH, 13 of 13 undone equal (I6; `evidence-mutants.txt`).
- **Probe: `BuildAssertion` over a 65536-byte certificate:** F1 (probe A).
- **PR 78 on main: a 429 on the landed submit ends `NotResent`; no AdminApi cell scripts it; the module leaves it
  unwrapped (D7):** confirmed. Probe G on 33e3598a's layer: submit 429 then 200 and 503 then 200 each
  `GraphCallException` (exact type) `NotResent`, `attempts 1`, ONE send, 0 waits; 401 then 200 = 2 sends, 1 refresh,
  1 request id, 1 body, success; 401, 429 then 200 = `NotResent` after 2 sends. AdminApi tests: `TooManyRequests`,
  `ServiceUnavailable`, `429`, `503`, `NotResent`, `GraphResend` 0 lines (control `Forbidden` 2); the module catches
  no `GraphCallException` (`git grep catch` over the module: only `JsonException` and `InvalidOperationException`).
- **CodeQL:** the pull request's own run (landing.txt step 3); not runnable locally.

## Adversarial beyond the kit (three shapes outside each property; each covered or a named limit)

- P1 (forms): `ChallengeForm` called twice (distinct arrays, same bytes); a 262144-character assertion (taken) and
  `=`, `+`, `%41`, `é`, a fullwidth digit, a space (refused); the form literal of `a.b.c` read: covered.
- P2 (header and claims): a 65536-byte random, all-`/` and all-`+` certificate (`x5c` equal, no padding; F1 for the
  length); a nonce of all 94 printable characters (read back equal after 7 escapes); two builds over one completion
  (equal assertions: PKCS#1 v1.5 is deterministic): covered. (A 2092-character resource id was refused by the landed
  reader's 2048 bound before the module: the probe's shape, not a finding.)
- P3 (signer): a null signature, a 384-byte one, 256 zero bytes, a throwing signer (I4); argument order with two bad
  arguments at once (asked 0): covered or named.
- P4 (answers): duplicates (I5), BOM / comment / trailing comma / two roots / deep nesting / invalid UTF-8 /
  overlong UTF-8, twenty `expires_in` forms, escaped token characters: covered (above).
- P5 (no value in texts): the empty-client-id message; D11's four texts; the token's mask: covered.
- P6 (nothing sent): check 8 static; no `HttpClient` in either new file; the probe's G rows used the landed in-process
  fake only: covered.
- P7 (owed rows): each mutant's red (I1): covered.
- P8 (landed cells): AdminApi 92 / 0; whole 3057 / 0 on run 2; one landed Oxpd1 cell red once under load (I3).

## Not run

CodeQL locally (no x86_64 program on this Mac; the PR's run is the check). Any device, tenant, registration or
device-token service or Microsoft host (none in scope). `repo_rules.py --source-documents` (forbidden). A JWT library's
parse of the assertion (the kit asks none; no package). tmux pane listing (Tuesday's at the merge).

Files: `landing.txt` (with MAIN MOVES for X119 and X121), `pr-title.txt`, `pr-body.md`, `squash-subject.txt`
(`#PRNUM`), `squash-body.txt`, `FOR-RECORDS.md`, `evidence-runs.txt`, `evidence-mutants.txt`, `evidence-probes.txt`,
`evidence-probe-source.cs.txt`.
