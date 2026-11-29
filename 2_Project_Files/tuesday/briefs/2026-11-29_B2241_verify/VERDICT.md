GATE B2241: GO WITH FINDINGS @ 9930ede on main 33e3598

Gate G1, ROUND 1 OF 2, OXPd lane L8 slice 1, the card path's checked accessories callback (kit B2237, seat X121; S4:
Q1 "a" and Q2 "a" IN WORDS, Q3 to Q10 the defaults). One Opus reader (claude-opus-5-5), in-session, read-only, for
Tuesday s340.

Head `9930ede35240988987135e505a1f013854974ac9` on `b2237/x121-l8-card-path`, ONE commit, one parent `33e3598a` (main,
PR 78's squash), 5 files, all `A`, 1283 insertions, 0 deletions, all under `src/Datasec.Suite.Adapters.Oxpd1.Agents/
Accessories/` and `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/`. Four blobs byte-equal to the kit's
prototype; the README differs from it only by the seat's D-1 (one sentence of the first paragraph re-worded and
re-wrapped: "section 5.5.2 and its row F2"; read, correct). Message byte-equal to the kit's `commit-message.txt` (293
bytes). gh api GET at 17:18:50 and 17:47:28 AEDT: main `33e3598a21f15188a191e7b1bf88fa2ef1f697f7` both times (one
parent 71c27cdf, tree 48237299); compare `main...9930ede3` ahead 1, behind 0, the 5 files `added`; branch ref one row =
the head; open pull requests 0 (at 17:50:50 one: PR 79, X120's, disjoint, main unmoved); open code-scanning alerts 0. **Main did not move while the gate worked; the head IS its
own squash on main**: `git merge-tree --write-tree 33e3598a 9930ede3` = `34b4689ca257c093969b66f4d7ab39944ab66ee8` =
`9930ede3^{tree}` (844 files). X119 has pushed nothing yet; X120's branch (`b2236/x120-up-round2` at 3acb300b, ahead 1
behind 0) touches only `src/Datasec.Suite.AdminApi/UniversalPrint/**` and its tests: disjoint.

Measured 17:18 to 17:48 AEDT in scratch `fleet/state/s340/g2241/`: `clone` (`clone.py draft`: push URL
`invalid://no-push`, no identity), detached at the head. The kit's 14 tool files hash equal to THE TOOLS; `gate/heavy.py`
is the runner v3 (`df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`, equal to
`fleet/state/s339/d2232/runner-v3/heavy.py`). Every heavy job through it: 32 slots taken, 32 released lock folders in
`g2241/_quarantine/locks/`, 32 of 32 `owner.txt` naming `B2241_gate`, 0 STALE and 0 SUSPECT lines; no other holder's
lock touched; nothing killed; no process of mine left. The probe file (never committed) is moved to
`g2241/_quarantine/probe/`; the clone's status is 0 rows. No write to the project checkout, the seat's lane, GitHub or
Jira. Nothing to any printer, reader, device, tenant, Azure, Microsoft host or HP; every cell and probe ran against
the landed in-memory fakes. No mail.

## Totals on the main used (33e3598a)

- Main's push run (hosted3.py, read by me): `HOSTED 33e3598a...: PASS` at total 3019 both legs, skipped 4 / 21,
  `RULES: clean (839 files)`, `GUARD: clean (30 files)` / `(31 files)`.
- Head (= squash), locally: locked restore (CI=true) rc 0, porcelain 0 rows after it; build `0 Warning(s)`, `0
  Error(s)`; agent test executable `Total: 145, Errors: 0, Failed: 0` (95 + 50); whole solution **`total: 3069`,
  `failed: 0`, `succeeded: 3065`, `skipped: 4`** (3019 + 50); **`RULES: clean (844 files)`** (839 + 5, with
  `RULES-NOTE: R5 hash half NOT RUN`, no `--source-documents`); build/tests `Ran 117 tests` OK; publish (ci.yml:48, :78)
  then release guard **`GUARD: clean (30 files)` / `(31 files)`** (unchanged: no assembly added); `checks_c8.py` against
  33e3598a `CHECKS: 12 of 12 PASS`, every control FIRED.
- Head's hosted push run re-read: `HOSTED 9930ede3...: PASS` at 3069 / 844 / 30 / 31, four jobs attempt 1, every step
  success (control `--total 3070`: FAIL 4); `failed Datasec.` lines 0 on both legs (control `Datasec.` 224 / 258),
  `NU1004` 0; the agent test dll `passed` on both legs. Because the head's parent IS main, this run built the exact tree
  that lands (I5).

## Grades (round 1 of 2): Blocker 0, Major 0, Minor 1, Info 6. Nothing blocks landing; no fix round.

**F1 MINOR (the reading is looser than HP's schema in two forms, and the texts say otherwise).** P3 as D5 words it
("a little stricter, never looser") holds for every simple value but two forms, both MEASURED by the gate's probe
against the endpoint and against .NET's validator over the committed `accessories.xsd`: (a) an attribute on any element
of the event is read past (`Leaf` reads `e.Value` only): `<x:vendorId a="1">2049</x:vendorId>`, an `xsi:type`, an
`xsi:nil="true"` on an empty `serialNumber`, an attribute on `HidReportEvent` are all taken (202, one event), while the
validator refuses each ("The 'a' attribute is not declared", "If the 'nillable' attribute is false ... xsi:nil must not
be present"); (b) the timestamp is checked for 1 to 64 carried characters only: `not-a-time` is taken, the validator
refuses it as `xs:dateTime`. No attribute value and no timestamp reaches a handler (the event keeps neither), so no
out-of-schema VALUE reaches a handler; the seat named both (R18a, R18b) and (b) is D5's own choice. What is untrue is
the text: the endpoint's summary says "every value checked against HP's committed accessories.xsd", the README's first
table row says "every value checked against HP's schema", and the README Limits and both event summaries say the
timestamp "is checked for its form" (only its length and characters are); the README's Limits name only the stricter
direction. Owed: one README Limits line naming both looser forms (or a later round reads attributes as refused and the
timestamp as `xs:dateTime`), in the next change of this folder (L8 slice 2). Not a code defect.

**I1 INFO (the handler factory is asked for every passed caller before the content type or a byte is checked).** By
the frozen order of D1 (`:121` then `:126`): a passed caller with `text/plain` gets 400 with the factory asked once and 0
body reads; a cancelled request token: the factory asked, then `TaskCanceledException` from the read (MEASURED). A
host's factory must therefore be cheap and side-effect free; README says nothing of it. Not a finding against the kit.

**I2 INFO (the envelope checks are the landed agent's, so their looseness is shared).** MEASURED, each 202 with one
event: `Body` before `Header`, an extra `Envelope` child, two `Header` elements, `mustUnderstand="0"` on an unknown
block, an `Action` in an unknown namespace, two `wsa:Action` blocks with the right one FIRST (the first wins; wrong
first: 400). Each is `Oxpd1AuthenticationAgent.cs:279-361` line for line (read); none moves a value into the event.
Owed, if ever, to the lane that hardens the shared envelope check, for both endpoints at once.

**I3 INFO (a handler can change its own event).** MEASURED: `Reports` is a `List<>` behind `IReadOnlyList<>`, and a
report's `Data` gives its array to `MemoryMarshal.TryGetArray`. Each request builds its own objects and hands them to
one handler once, so nothing is shared across requests or devices. A later slice that keeps events (the assembler)
should copy what it keeps.

**I4 INFO (`mReceiverAsSender` turns C10 red as well as C09).** C10's uncancelled half asserts `Receiver`; C10 is a
listed cell, so MATCH by the tool's rule (the seat named it).

**I5 INFO (the seat's hosted PASS is the landing tree's).** Main has not moved since the push and the head's parent is
main, so the push run of 9930ede3 built tree 34b4689c, the tree the squash will write; the PR's own run (with CodeQL)
is still the landing proof.

**I6 INFO (only a bare `OperationCanceledException` passes).** MEASURED: an `AggregateException` wrapping an OCE,
thrown while the request's token is cancelled, ends 500 Receiver; an OCE of ANOTHER token while the request's is
cancelled passes (O5, as the kit says). The frozen filter `:220` reads `ex is not OperationCanceledException`, so this
is its letter.

## The kit's gate list (FOR TUESDAY "THE GATE"), each answered

- `<BASE>..<head>` read whole: 5 files, all `A` (checks 1 and 2 PASS; check 3: the 15 landed files of the two agent
  host folders, the 2 project and 2 lock files among them, byte-equal). The red-first build, the pin run and the seat's
  mutant reds read in STATUS; the mutants re-run by the gate (below).
- **Does any path read a byte of the body or ask a handler before `TryVerify` passed?** No. `AnswerAsync`
  (`Oxpd1CheckedAccessoriesEndpoint.cs:118-126`): the null check of `body`, then `TryVerify` (`:121`, frozen), whose
  false returns `Refused()` (`:123`) before `handlerForDevice` (`:126`) and before the first `ReadAsync` (`:137`).
  MEASURED: C02's seven rows (0 body reads, factory 0); a refused caller with a cancelled token: 401, 0 reads (probe
  O5); a store that throws: `InvalidOperationException`, 0 reads, factory 0 (G01i); A's key upper-cased with A's
  password: 401, factory 0 (G01h, ordinal store); after a re-issue the old value 401, the new 202 (G01g).
- **Can an event reach a handler with another device key, or twice?** No. Both readers take `device` from `TryVerify`'s
  `out` (`:202`, `:203`, `:258`, `:292`); no body value is ever passed as a key. **The kit's probe, MEASURED (G01a):
  A's credential with a body whose serial number AND server context id are B's key (B also issued): 202, the event's
  `DeviceKey` is A's, the serial kept as a value, the factory asked once with A's key, B's handler 0 events.** Also: the
  owned event with B's key as serial (G01b, A's); wsa `From` and an unknown header naming B (G01c, A's); B's own
  credential with A's key in the body (G01d, B's); 32 concurrent calls of A and B interleaved on one endpoint, each
  naming the other in its body: 16 to each, every key its own, ordinals by parity (G01e). Each request asks the factory
  once and calls the handler at most once (one `await` in the `try`, `:211-218`); the same envelope sent twice is two
  requests, two events (G01f: no dedupe here, the ordinal is a later slice's).
- **Does any public member of the folder answer a call without the credential?** No. Check 9: the 38 added public lines
  exactly THE CODE's list; the only public constructor of the endpoint takes `Oxpd1CallbackCredentials` (`:102`,
  ArgumentNullException on null); the readers `ReadHidReport` / `ReadOwnedAccessory` and the catalogue are `internal`,
  and the agent host's only `InternalsVisibleTo` is its own test project (csproj:3, read; `git grep InternalsVisibleTo`
  over `src`); the reply and event constructors are `internal`; no `new Oxpd1AuthenticationAgentEndpoint(` or `new
  Oxpd1CheckedAgentEndpoint(` in the folder (check 4).
- **Can a value outside HP's schema reach a handler?** No simple value can; two forms are read past (F1). MEASURED
  (probe O1 to O3, 34 shapes): refused `+1`, ` 1`, U+0661, U+FF11, 65536, `AQ` (unpadded), `-_8=`, padding error, data
  of white space only, timestamp empty or of 65 characters, a serial with U+1F600 or U+FFFE, an element of another
  namespace between fields, a second `serverContextId`, a `HidReport` of three children; taken within the schema: 0,
  `007` (7), forty zeros then 1 (1), 65535, 4294967295, an empty serial, a serial and a server context id of 256, three
  spaces as a server context id (schema-valid: `common:ServerContextId` is `xs:string` minLength 1), `&#x9;` and U+0085
  inside a serial, base64 with a line feed or spaces inside or around it (the validator also takes it), a comment, a
  CDATA section or a character reference inside a number (the infoset's text). C05 (16 rows), C06 (5) green.
- **Does any text hold a value?** No. C11 green (every `ToString`, the three replies, the endpoint and the fault body
  against the eight synthetic values, case-blind); each `ToString` read: type, event code, report type, status,
  operation, fault code only; the fault body holds a fixed English text and, as the landed agent's, the request's
  MessageID as `RelatesTo` (not a value of P5's list). checks 5, 11 (B2nnn / X1nn 0) and 12 (Microsoft host or Graph
  name 0) PASS; gitleaks clean.
- **Can the catch filter swallow the request's cancellation?** No. `:220` (frozen) catches an OCE only while the
  request's token is NOT cancelled. MEASURED: C10 green; O5 (faulted task 500; OCE of another token while the request's
  is cancelled passes; I6).
- **Does a comment or the README state a device's or HP's behaviour as fact?** No. Every HP quote in the two source
  files and the README found once or more in the committed `contracts/oxpd1/hp/` files (24 quotes, `grep -F`); device
  framing, credential timing and status handling are UNMEASURED in the endpoint summary, the README Limits and the cell
  summaries; RFC 9110 section 15.3.3 is cited for 202; FakeCardReader's report layout cites the project's analysis C2
  line 97 ("usage code in byte 3", read). The README's card sign-in sentence is framed as the design's. F1 is an
  overstatement of this module's own reading, not a device or HP fact.
- **The hosted run on both legs:** PASS (above). **`words.py`** over the added lines (1283) and the message: `WORDS:
  clean (2 files)` (`--control` `CONTROL FIRED: 13 of 13`). **Check 11** added lines 0 (checks_c8 control FIRED),
  message 0 (control fired 1 / 1). **Check 12** added lines 0, message 0. **gitleaks 8.30.1**: control rc 1 (leaks found:
  1, program-built, never printed, moved to `g2241/_quarantine/leak-control`); the 5 head blobs, the added lines and the
  message as `1.txt` to `7.txt` rc 0; `gitleaks git` over 33e3598a..9930ede3 rc 0; `gitleaks dir` over the clone rc 0.
- **The eleven mutants re-run by the gate, on the head (on 33e3598a, the main that lands it; the seat's ran on
  3e53a9da):** `MUTANTS: 11 of 11 MATCH, 11 of 11 undone equal`, every red set equal to the seat's line for line
  (`evidence-mutants.txt`); after the run porcelain 0 rows, rebuild clean, agents `Total: 145, Failed: 0`.
- **CodeQL:** the pull request's own run (landing.txt step 3); not runnable locally.

## FOR RECORDS items 1 to 5 (the owed slices): each NAMED, none BUILT

Read in the kit, STATUS and the head: (1) the card decode through `CardReadAssembler.Accept`: no `ProjectReference`
(the agent host csproj is 5 lines, unchanged, check 3), no `Cards` name in the added lines (`grep -c 'Datasec.Suite.Cards'`
0), README "the decoding of a card ... (the landed cards library)" as a later slice; (2) the reserve call and the
pre-prompt answer through `Oxpd1CheckedAgentEndpoint`: nothing in the folder calls a device or constructs an agent
endpoint (check 4), README Limits line 53-54; (3) the L3b host route for this endpoint and the swap of the bare agent
route: no `src/Datasec.Suite.Server` file in the diff; README "the host's wiring of this endpoint"; (4) L7's
`RegisterOwnedAccessory` / `HidOpen` / `HidStartReading`: README names the two `callback` fields only, nothing
registers (README last line); (5) the device run: README Limits first line, UNMEASURED. All five NAMED in STATUS FOR
RECORDS (RELAYED) and in `FOR-RECORDS.md`.

## Adversarial beyond the kit (three shapes outside each property; each covered or a named limit)

- P1 (no read or handler before the check): a refused caller with a cancelled token (401, 0 reads: covered); a store
  that throws (propagates, 0 reads, factory 0: covered); a key in another letter case with the right password (401:
  covered, the landed README's limit).
- P2 (the credential's device, once): body serial and server context id naming another issued device (covered, G01a);
  32 concurrent interleaved calls of two devices (covered, G01e); a header block naming the other device (covered,
  G01c). The same envelope twice is two events (named limit: no replay or ordinal check here, R17).
- P3 (schema): attributes and the timestamp form (F1, named limit); numbers in comment, CDATA or character-reference
  form (taken as the infoset's text: covered, schema agrees); U+0085 and `&#x9;` in a serial (taken, schema agrees);
  base64 with inner white space (taken, schema agrees).
- P4 (202 / fixed faults): a UTF-8 BOM and a UTF-16 LE body with its BOM (202: covered); a body of exactly 65536 bytes
  (202) and 65537 (400: covered); a header nested 70 deep (400, the landed depth bound: covered); envelope order and
  duplicates (I2, named).
- P5 (no value in texts): the MessageID echoed as `RelatesTo` (the landed form; not a P5 value); the handler's
  exception text (C09, not in the body: covered); the refusal (no addressing, fixed text: covered).
- P6 (cancellation): an AggregateException(OCE) (500: I6); a token cancelled before the call (TaskCanceledException
  from the read after the factory: I1); a faulted task (500: covered).
- P7 (no landed file): check 3 (15 landed files byte-equal), the whole solution green at 3069, the hosted legs green.

## Not run

CodeQL locally (no x86_64 program on this Mac; the PR's run is the check). Any device, reader, tenant or Microsoft
host (none in scope). `repo_rules.py --source-documents` (forbidden). tmux pane listing (Tuesday's at the merge).

Files: `landing.txt` (with MAIN MOVES for X119 and X120), `pr-title.txt`, `pr-body.md`, `squash-subject.txt`
(`#PRNUM`), `squash-body.txt`, `FOR-RECORDS.md`, `evidence-runs.txt`, `evidence-mutants.txt`, `evidence-probes.txt`,
`evidence-probe-source.cs.txt`.
