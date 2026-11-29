GATE B2243: GO WITH FINDINGS @ 7891ee5 on main b893a4c

Gate G1, OXPd lane L6 r2, the OXPd 1.x scan job calls (kit B2235, seat X119; S4: Q1 "a", Q2 "a", Q3 "a" IN WORDS,
Q4 to Q14 as stamped). Round 1 of 2 of lane L6. One Opus reader (claude-opus-5-5), in-session, read-only, for Tuesday
s340.

Head `7891ee59b7a458a1a317b9289f5950ad10ccab57` on `b2235/x119-oxpd1-scan-calls`, ONE commit, one parent `33e3598a`
(PR 78), 2 files, both `A` (`Oxpd1Scan.cs` 689 lines, `ScanTests.cs` 666 lines, 1355 insertions, 0 deletions), its
message byte-equal to the kit's `commit-message.txt` (324 bytes). **Main moved TWICE while the gate worked**: PR 79
(X120, `fe33149e`, landed 17:54:58 AEDT) and PR 80 (X121, `b893a4cc`, landed 18:02:37 AEDT), both read by gh api GET;
11 files in all, under `src/Datasec.Suite.AdminApi/UniversalPrint/`, `src/Datasec.Suite.Adapters.Oxpd1.Agents/
Accessories/` and their tests: none of this lane's paths, no build file, `.github` unchanged (`git diff --quiet` rc 0),
no file of `b893a4cc` naming any of the five public scan types (0 files each; control `Oxpd1ContextCaller` 2). The gate
rebuilt the squash on each: on `b893a4cc` the squash tree is `11d2d5cb588bcd5b9b73b672c58d12a0924fdae6` (849 files,
`git merge-tree --write-tree` = the index of `b893a4cc` plus the two files). Open pull requests 0; open code-scanning
alerts 0; branch ref one row = `7891ee59`.

Measured 17:51 to 18:55 AEDT in scratch `fleet/state/s340/g2243/`: three clones (`clone.py draft`: push URL
`invalid://no-push`, no identity): `clone` (the head), `clone2` (the squash on `fe33149e`, the mutants), `clone3` (the
squash on `b893a4cc`). The kit's 8 tool files hash equal to THE TOOLS (`heavy.py` = runner v3 `df9add82...`, equal to
`fleet/state/s339/d2232/runner-v3/heavy.py`); the rows file is the seat's (`1e495936...`). Every heavy job through the
runner, released lock folders in `g2243/_quarantine/locks/`, every `owner.txt` naming `B2243_gate`, 0 `STALE`,
`SUSPECT` or `ORPHAN` lines; no other holder's lock touched; nothing killed. The probe cell (never committed) was moved
to `g2243/_quarantine/probe/`; `clone`'s status is 0 rows. No write to the project checkout, the seat's lane, GitHub
or Jira. Nothing to any printer, device, tenant, Azure, Microsoft host or HP; no mail.

## Totals on the main used (b893a4cc)

- Main's push run (hosted3.py, read by me): `HOSTED b893a4cc...: PASS` at `--total 3107 --rules 847 --guard-linux 30
  --guard-windows 31` (a first read at 3057 printed FAIL 4 with every total line `total: 3107`). The intermediate main
  `fe33149e`: PASS at 3057 / 842 / 30 / 31.
- Squash `11d2d5cb` locally: locked restore `--force` rc 0, 56 of 56 lock files equal; build `0 Warning(s)`,
  `0 Error(s)`; OXPd 1.x executable `Total: 264, Errors: 0, Failed: 0` (185 + 79); whole solution **`total: 3186`,
  `failed: 0`, `succeeded: 3182`, `skipped: 4`** (3107 + 79); **`RULES: clean (849 files)`** (847 + 2); `Ran 117 tests`
  OK; publish then release guard **`GUARD: clean (30 files)` / `(31 files)`** (unchanged).
- Squash `c16e460b` on `fe33149e`: 264 / 0; whole 3136 / 0 / 3132 / 4; `RULES: clean (844 files)`; guards 30 / 31.
- Head `7891ee59` itself: 264 / 0; whole 3098 / 0 / 3094 / 4; `RULES: clean (841 files)`; guards 30 / 31.
- Head's hosted push run re-read: `HOSTED 7891ee59...: PASS` at 3098 / 841 / 30 / 31, four jobs attempt 1 (control
  `--total 3099`: FAIL 4); `failed Datasec.` lines 0 on both legs (control `Datasec.` 224 / 258 lines); the
  Adapters.Oxpd1 test dll `passed` on both legs.
- `checks_l6.py` against `33e3598a`: `CHECKS: 12 of 12 PASS`, every control FIRED.
- The fourteen mutants re-run by the gate on the `fe33149e` squash (18:06 to 18:52, `mutants_c3.py` over the seat's
  rows file `1e495936...`, the green file `2943f7a8...` before and after): **`MUTANTS: 14 of 14 MATCH, 14 of 14 undone
  equal`**, every red set equal to the seat's line for line (`diff` of the 14 result lines: none). Two reds beyond the
  frozen cells, both inside the suite, as the seat named: `mOptionOrder` also S05, `mValueChars` also S13. Every
  mutant's executable `Total 264`, no red outside `ScanTests` (so N08 green 14 more times).

## Grades: Blocker 0, Major 0, Minor 1, Info 6. Nothing blocks landing.

**F1 MINOR (the seat's R21: a defect of THIS lane, not a correct named limit).** HP's committed `common.xsd` UUID type
admits upper and mixed case (`<xs:pattern value="[0-9a-fA-F]{8}\-...[0-9a-fA-F]{12}"/>`, line 850) and states "For
comparison purposes, devices will handle UUIDs as case-sensitive strings, meaning aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa
!= AAAAAAAA-AAAA-AAAA-AAAA-AAAAAAAAAAAA" (line 844). `JobId` (`Oxpd1Scan.cs:132`) parses the answer into a `Guid`,
`UndoOf` (`:516`) builds the cancel from that `Guid`, and `Body` (`:628`) writes it with `ToString("D")`, lower case.
MEASURED (probe P3a, the undo's dry-run `Request`): a start answered `lower` carries a cancel whose body holds the
answered text; answered `upper` or `mixed` ends `Answered`, `Applied Yes`, `ScanJobId` set, with a cancel whose body
does NOT hold the answered text (it holds the lower D form). So for two of the three forms HP's own pattern admits,
the undo this lane promises (P4, D3, and `Oxpd1ScanResult.Undo`'s summary "carries the cancel of the job id it
returned") names, by HP's own documented comparison rule, a different id. The fault is statically determinable from
the committed contract, so it is not an UNMEASURED device behaviour; only whether an M577 ever answers in upper case is
UNMEASURED. S06 `upper` asserts only `Guid` equality and so stays green over the loss. Why Minor, not Major: nothing
sends to a device in this lane or any landed caller; a cancel that does not match would end as an answer the host can
see (UNMEASURED which); round 2 of L6 exists before the device run. The fix (the one the commission names): keep the
answered text for the cancel (an internal job-id text on the cancel call, set by `UndoOf` from the answer's value and
written by `Body`; `ScanJobId` can stay a `Guid`), plus S06 rows `upper` and `mixed` asserting the cancel body's text.
Refusing a non-lower answer instead would drop the undo of a running job: worse. **Owed to L6 round 2, before any
device run.**

**I1 INFO (ContextTests.N08, gate B2242 I3: watched in every run, green in every run).** The OXPd 1.x executable on
the head (264 / 0, 59 s), on the `fe33149e` squash (264 / 0), on the `b893a4cc` squash (264 / 0), with the probe file
(271 / 0); the whole solution on the head (3098 / 0, load1 up to 27), on the `fe33149e` squash (3136 / 0) and on the
`b893a4cc` squash (3186 / 0); every mutant run's executable (no red outside `ScanTests`, below); both hosted legs of
the head's push run. No N08 red anywhere. This lane adds four cases of the same timing form (S08 `start`, `basic`: a
1 s client bound against a 3 s stub delay; S11 `start-after`, `basic-after`: a 1 s cancel against a 4 s delay; each
then `Assert.Single(stub.Seen)`, the assertion N08 failed under load): none red here; named for the records.

**I2 INFO (R13, now MEASURED).** A device fault code that puts the destination secret after 239 characters leaves 17
of its 43 leading characters in `FaultCode` and in the result's `ToString` (the client's cut at 256 runs before
`WithoutIds`); a UI context id after 240 characters, 7 of 32. Gate B2230 F1, owed to `Oxpd1Client.cs:337`, unchanged.
The kit names it; the summary of `FaultCode` (`Oxpd1Scan.cs:376-380`) says so.

**I3 INFO (answer shapes taken by their joined value; the landed empty reader).** Probe P3b/P3c: a start result whose
UUID is split by a comment or a processing instruction, or held in CDATA, is `Answered` with the id; an option value
in CDATA or split by a comment, an option with a prefixed scan namespace, a comment between options, and a value
outside HP's enumerations (`Zzz`) are taken (D7: names, order and `IsOptionValue` only, by design). An attribute on the
start result, a trailing line feed and an `xsi:nil` option are `MalformedAnswer`. P4d: a cancel's empty response
holding text is `Answered` (the landed `ReadEmptyAnswer` tests child elements only, `Oxpd1Soap.cs:231`; not this
lane's file).

**I4 INFO (argument shapes HP admits).** Probe P5: an internationalised destination host is kept as Unicode in
`AbsoluteUri` (27 characters); `%40` in the path is taken (no literal `@`); an empty query `?` is refused; `HTTPS://`
upper case is taken as `https`; `a/../scan` is normalised; a file name base `..`, one with a trailing space and one
with a no-break space are taken (HP's `LimitedFileOrDirName` pattern `[^:\\/*?"<>|\t\n\r]+` admits them); secrets of
32 and 128 characters taken. How a device treats any of these is UNMEASURED.

**I5 INFO (cancellation between the pre-send check and the send; the setting reader).** Probe P8a: a token canceled
while the setting is read throws `Oxpd1ScanCanceledException` with 0 requests at the stub and 1 setting read: the
exception says "may have left", so it is not a false statement, but a host cannot tell this case from a sent one by
type (the kit's D11). P2b: a setting reader that throws leaves `CallAsync` as its own exception after 1 read, 0
requests (the landed sender's form). P8b: a token canceled after the answer changes nothing.

**I6 INFO (the seat's disclosed DEVIATIONS).** The seat opened another holder's slot `owner.txt` once with `cat`
during REFUSE (read only, nothing moved or broken, disclosed, not repeated), and used `sed -i` on its own STATUS
draft outside the repository. Neither touches the commit; the runner logs show no `STALE` line. Its other deviations
(the `Kind` private init, the factories checking into locals, sourced comments, S09's length assertion) follow THE CODE.

## The kit's gate list (FOR TUESDAY "THE GATE"), each answered

- `<BASE>..<head>` read whole: 2 files, both `A`, 1355 insertions, 0 deletions (`checks_l6.py` checks 1 to 3: rows 2;
  BASE paths kept 64, changed 0; check 6: Fact 58, Theory 31, InlineData 206 = BASE + 4 / + 9 / + 75).
- **Can any of the four be sent without `Execute`?** No. The one send (`Oxpd1Scan.cs:466`) is after `if
  (!call.Execute) return ...` (`:457`); every factory and `UndoOf` make `Execute` false; `Execute` is the only public
  setter of the record and it has no public constructor (probe P6 reflection: setters `[Execute]`, constructors 0).
  S02; probe P1a (a dry run with a canceled token returns the dry result, 0 reads, 0 requests), P1b (`with { Execute
  = false }` after true: dry), P1c (an undo sent as it comes: dry). `mDryRunSends` red.
- **Does any request carry a credential but the admin one, or reach the context or echo sender?** No. Check 7:
  `SendAdminReadAsync(` 1 line, `SendGuestAsync(`, `SendContextGuestAsync(`, `SendWriteAsync(`, `GuestPassword`,
  `HttpClient`, `.Authorization`, `InternalsVisibleTo` 0. Probe P2c: four executed calls, 4 requests, every
  Authorization header equal (in-process, never printed) to Basic `admin:` + the setting; every path the scan service;
  every method POST. P2a: an empty setting ends `NoCredential`, 0 requests. `mGuestSender` red S03.
- **Can the secret reach a public member, `ToString`, `Request`, `FaultCode` or an exception message?** Not but R13.
  `DestinationSecret` internal (check 10; probe: getter not public; no public property value of a result, an undo, a
  dry or an executed start holds it). `Request` replaces it ordinally (`:456`; the secret's base64url alphabet needs no
  XML escape). `WithoutIds` replaces it ignoring case first (`:528`; probe: the secret lower-cased is replaced). Argument
  messages are fixed texts (probe: `secret-plus`, `ui-dash`, `server-control` messages hold no value). The canceled
  exception's message is fixed (S11). R13: I2. R11 (the client's record holds it): named, kit Q6.
- **Can a default answer return an option outside HP's names and order or `IsOptionValue`?** No (S04, S05; check on
  the unmasked document in `Read` and again on the masked answer in `ReturnedOptions`). Values outside HP's
  enumerations are taken by design (I3). `mOptionOrder`, `mValueChars`, `mPasswordKept` red.
- **Can a start return a job id not of HP's UUID form?** No: `JobId` takes exactly 36 characters in the D form, not
  all zeros (S06 braces, padded, not-uuid, empty-guid, child; probe: a trailing line feed refused). It takes the upper
  and mixed forms HP's pattern admits; the cancel then loses their case: F1. `mJobIdAnyText` red.
- **Can a refused call carry an undo?** No: `undo = applied == No ? null : UndoOf(...)` (`:494`); S07 (403, 401, wrong
  pin, no setting); probe P4a (502 with a good body: `HttpStatus`, no undo), P4b (500 with a good body:
  `MalformedAnswer`, no undo), P4c (a faulted cancel: no undo). `mForbiddenApplied` red.
- **Can an answer the mask changed throw or be taken?** No: S13 (five rows, `Finish` direct); the outcome line `:485`.
  `mMaskedAnswered` red.
- **Can a cancellation before the send send or read the setting?** No: `ThrowIfCancellationRequested` (`:462`) after
  the dry-run test, before the send; S11 `start-before` (exact `OperationCanceledException`, 0 requests, 0 reads).
  `mPreCancelSends`, `mCancelPlain` red. Between the check and the send: I5.
- **Does the class parse anything itself?** No: check 11 (none of the nine reader words in `Oxpd1Scan.cs`; `-i` grep
  of `XmlReader|DtdProcessing|XmlResolver|XDocument.(Parse|Load)|XElement.(Parse|Load)|MaxCharactersFromEntities` 0
  lines, control `XDocument` 2 lines); `Oxpd1Soap.cs` keeps `ReaderSettings()` (`:101`), `DtdProcessing.Prohibit`
  (`:103`), `settings = ReaderSettings()` (`:116`), `MaxCharactersFromEntities` only in a doc comment (`:96`). The TEST
  file's `XmlSchemaSet` with `XmlUrlResolver` and `XDocument.Load` read committed schema files whose every
  `schemaLocation` is relative (0 `schemaLocation="http` in `contracts/oxpd1`): nothing leaves the machine.
- **Does a comment assert a device behaviour as fact?** No. Read whole: every device statement is a quotation of HP's
  committed description with its file named (`scan.wsdl`, `scan.xsd`, `common.xsd`) or carries UNMEASURED (the
  binding, the network credentials, admin acceptance, the parse's trimming). One overstatement of THIS class's own
  behaviour, not a device's: `Oxpd1ScanResult.Undo`'s "carries the cancel of the job id it returned" (F1).
- **The fourteen mutants re-run by the gate:** the Totals' mutant line; every line in `evidence-mutants.txt`.
- **The hosted run on both legs:** PASS (above). **`words.py`** over the 1355 added lines and the message: `WORDS:
  clean (2 files)` (`--control` `CONTROL FIRED: 13 of 13`). **`checks_l6.py` checks 11 and 12** PASS (the reader; the
  end shapes and the cancellation form, 9 of 9 lines once each). **The B2nnn / X1nn shapes** 0 and 0 in the added lines
  and the message (control: the kit 37 B-numbers, the STATUS 7 X-ids). **Microsoft hosts** 0 lines in the added text;
  the only hosts are `lab-host.example` and `127.0.0.1`, and `www.hp.com` / `www.w3.org` as XML namespace names.
  **gitleaks 8.30.1:** control rc 1 (1 leak, a program-built value, never printed, moved to
  `g2243/_quarantine/gl-control`); the 2 head blobs, the message and the added lines under neutral names `1.txt` to
  `4.txt` rc 0; `gitleaks dir` over the clone rc 0.
- **CodeQL:** the pull request's own run (landing.txt step 3); not runnable locally.

## Gate B2230's hand-off (the kit's table), each met at the head (`grep -n`)

1. Senders: `Oxpd1Scan.cs:466` `_client.SendAdminReadAsync(` the one send; the three others and `GuestPassword` on 0
   lines; `ScanTests.cs:235` every user word `admin`, `:236` no request carries the guest header. MET.
2. The guest constant and the mask: `Oxpd1Client.cs:38` `GuestPassword = "oxpd-guest"`; the mask list `:181`
   `[password, basic!]` from the sender's password (admin here); `ScanTests.cs:531` S10's held list holds the admin and
   the guest Basic forms. MET.
3. End shapes: `Finish` `:480`, `ReturnedOptions` `:502`, `ReturnedJobId` `:508`, `UndoOf` `:514`, `WithoutIds` `:523`;
   S13 `ScanTests.cs:625`. MET.
4. Cancellation: `:462` `ThrowIfCancellationRequested`, `:468` the `when (cancellationToken.IsCancellationRequested)`
   catch, `:470` `throw new Oxpd1ScanCanceledException`; S11 `ScanTests.cs:550`. MET.
5. Fault-code rule: `:495` `WithoutIds(result.FaultCode, call)`, `:528` and `:535` `OrdinalIgnoreCase`, `:535`
   `IdPlaceholder`; the client's cut `Oxpd1Client.cs:337` before it (R13, I2); S12 `ScanTests.cs:586`. MET.
6. The reader: `Oxpd1Soap.cs:101`, `:103`, `:116`; no reader word in `Oxpd1Scan.cs` (check 11). MET.
7. The totals: main's own push-run totals after the landing: `b893a4cc` 3107 / 847 measured (I used them: 3186 / 849
   expected on the merge ref). MET.

## Adversarial beyond the kit (three shapes outside each property; each covered or a named limit; probe source
`evidence-probe-source.cs.txt`, output `evidence-probes.txt`)

- P1 (dry run): a canceled token on a dry run; `with { Execute = false }` after true; an undo sent as it comes: dry,
  0 reads, 0 requests. Covered.
- P2 (one admin request): an empty setting (`NoCredential`, 0 sent); a throwing setting reader (its own exception, 0
  sent, I5); every header and path of four calls (admin and the setting's password; the scan path; POST). Covered.
- P3 (answers): upper and mixed case job ids (F1); comment, PI, CDATA inside the id and the options (I3); attribute,
  trailing line feed, `xsi:nil` (refused). Covered or named.
- P4 (undo): 502 and 500 with a good start body; a faulted cancel; a cancel's empty response with text (I3). Covered.
- P5 (arguments): IDN host, `%40`, empty query, upper-case scheme, IPv6 literal, `..` segments, `..` / trailing space /
  NBSP file names, 32 and 128 secrets, a one-character server id (I4). Covered or named.
- P6 (texts): the secret and a UI id beyond the 256 cut (I2); the secret lower-cased (replaced); argument messages
  (no value); reflection over public members (no secret); two calls differing only in the secret are not `Equal`.
  Covered or named.
- P7 (landed cells): every landed cell green in every run, N08 included (I1).
- P8 (cancellation): canceled during the setting read (I5); after the answer (no effect); before (S11). Covered.

## Not run

CodeQL locally (no x86_64 program on this Mac; the PR's run is the check). The mutants on the `b893a4cc` squash (run
on the `fe33149e` squash: the OXPd 1.x module, its tests, `contracts/oxpd1` and every build file are byte-equal between
the two, `git diff --quiet` rc 0, and the mutant runs build and run the OXPd 1.x test project only). Any device,
tenant or Microsoft or HP host (none in scope). `repo_rules.py --source-documents` (forbidden). tmux pane listing
(Tuesday's at the merge).

Files: `landing.txt` (with MAIN MOVES from `b893a4cc`), `pr-title.txt`, `pr-body.md`, `squash-subject.txt`
(`#PRNUM`), `squash-body.txt`, `FOR-RECORDS.md`, `evidence-runs.txt`, `evidence-mutants.txt`, `evidence-probes.txt`,
`evidence-probe-source.cs.txt`.
