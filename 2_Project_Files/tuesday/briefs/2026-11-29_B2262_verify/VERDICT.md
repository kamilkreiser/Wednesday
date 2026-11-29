GATE B2262: GO WITH FINDINGS @ 425ca09 on main fb0c1b0

Gate G1, OXPd lane L6 ROUND 2 OF 2, the scan job's cancel keeps the answered job id's text (kit B2245, seat X124;
S4: Q1 "a", Q2 "a", Q3 "a" IN WORDS, Q4 to Q8 as stamped). One Opus reader (claude-opus-5-5), in-session, read-only,
for Tuesday s342. Round 1 was gate B2243 (GO WITH FINDINGS, its F1 the source of this lane).

Head `425ca09a1477a5df23daf6841c0e2950fbfd969b` on `b2245/x124-oxpd1-cancel-case`, ONE commit, one parent `e0419ca0`
(PR 81), 2 files, both `M` (`Oxpd1Scan.cs` 689 -> 705 lines, `ScanTests.cs` 666 -> 681 lines; 46 insertions, 15
deletions), its message byte-equal to the kit's `commit-message.txt` (330 bytes); both files hash equal to the kit's
prototypes (`291acb29...`, `00c86783...`). **Main moved TWICE after the seat's base**: PR 82 (X122, `3f9d411a`, before
the gate started) and PR 83 (X123's `b2240` at `c4fa94b4`, `fb0c1b00`, merged 10:24:34Z, read by the gate at 21:46
AEDT), 15 files in all, under `src/Datasec.Suite.Mailflow/`, `src/Datasec.Suite.Teams/` and their tests: none of this
lane's paths, no build file, `.github` unchanged (`git diff --quiet` rc 0 for both steps). The gate built the squash on
each: on `3f9d411a` tree `601db3827d2ef695f78d3869d97e2129dede1ad0` (854 files), on `fb0c1b00` tree
`9cde3f0453b9825166b597991a99c26e5edd3742` (858 files), each `git merge-tree --write-tree` = the index of that main
plus the two files (`git write-tree`). Open pull requests 0; open code-scanning alerts 0; branch ref one row = `425ca09a`.

Measured 21:12 to 21:58 AEDT in scratch `fleet/state/s342/g2262/`: two clones (`clone.py draft`: push URL
`invalid://no-push`, no identity): `clone` (squash on 3f9d411a: chain, mutants, red-first, two probes) and `clone2`
(squash on fb0c1b00: chain). The kit's 9 tool files hash equal to THE TOOLS (`heavy.py` = runner v3 `df9add82...`,
equal to `fleet/state/s339/d2232/runner-v3/heavy.py`). 36 heavy jobs, one at a time, every one through the runner,
every `owner.txt` naming `B2262_gate`, 36 released folders in `g2262/_quarantine/locks/`, 0 `STALE`, `SUSPECT` or
`ORPHAN` lines, 0 lock waits; no other holder's lock touched or opened; nothing killed. Both probe files (never
committed) moved to `g2262/_quarantine/probe*/`; after them `clone`'s index tree prints `601db382` again and its
status is the two staged rows. No write to the project checkout, the seat's lane, GitHub or Jira. Nothing to any
printer, device, tenant, Azure, Microsoft host or HP; no mail.

## Totals on the main used (fb0c1b00)

- Main's push run (hosted3.py, read by the gate): `HOSTED fb0c1b00...: PASS` at `--total 3315 --rules 858
  --guard-linux 30 --guard-windows 31` (a first read at 3248 printed FAIL 4, every total line `total: 3315`); windows
  `succeeded: 3294`. Intermediate main `3f9d411a`: Tuesday's read `HOSTED 3f9d411a...: PASS` (RELAYED, its last line;
  3248 / 854 / 30 / 31 in its body).
- Squash `9cde3f04` locally: locked restore `--force` rc 0, 56 of 56 lock files equal; build `0 Warning(s)`,
  `0 Error(s)`; OXPd 1.x executable `Total: 265, Errors: 0, Failed: 0`; whole solution **`total: 3316`, `failed: 0`,
  `succeeded: 3312`, `skipped: 4`** (3315 + 1); **`RULES: clean (858 files)`**; `Ran 117 tests` OK; publish then
  release guard **`GUARD: clean (30 files)` / `(31 files)`**; `checks_l6r2.py` against fb0c1b00 **`CHECKS: 14 of 14
  PASS`** (its added lines byte-equal to the 3f9d411a run's).
- Squash `601db382` on `3f9d411a`: 265 / 0; whole 3249 / 0 / 3245 / 4; `RULES: clean (854 files)`; guards 30 / 31;
  `CHECKS: 14 of 14 PASS`; `Ran 117 tests` OK.
- Head's hosted push run re-read: `HOSTED 425ca09a...: PASS` at 3187 / 849 / 30 / 31 (control `--total 3188`: FAIL 4),
  four jobs attempt 1; `failed Datasec.` lines 0 on both legs (control `Datasec.` 224 / 258 lines); the Adapters.Oxpd1
  test dll `passed` on both legs (41 s linux, 1 m 14 s windows).
- **The red-first run, re-made by the gate:** BASE `e0419ca0`'s `Oxpd1Scan.cs` (sha256 `2943f7a8...`) under the head's
  `ScanTests.cs`: `Total: 265, Errors: 0, Failed: 2`, the reds exactly S06 `(shape: "upper")` and `(shape: "mixed")`;
  the head's file written back, sha256 `291acb29...` equal. **The pin:** 265 / 0 (four times: chain, after the probes,
  after the mutants' undo, on clone2).
- **The five mutants, re-run by the gate** (`mutants_c3.py run` over the frozen rows `12a78809...`, `--list`: `LIST: 5
  mutants, 1 suites, 13 cells`): **`MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal`**, every red set equal to the seat's:
  the three lower-form rows S06 `upper`, `mixed` (Failed 2 each); `mUndoOtherJob` S03, S06 `lower`/`upper`/`mixed`, S13
  `job-good` (5); `mPublicTextGone` S01 (1). Every mutant's executable `Total 265`, no red outside ScanTests. **The
  seat's own note 1 (that rows 2 and 3 compiled a new assembly was DERIVED, their builds 1 to 2 s): now MEASURED** by
  the gate's `dllproof.py`: the module dll under each of the three lower-form mutants and the green file hashes to 4
  distinct values (4 of 4).

## Grades: Blocker 0, Major 0, Minor 1 (new in round 2), Info 5 (4 new, 1 round-1 item carried). Nothing blocks landing.

**Round 1's F1 (R21, the UPPER-case answered id and the cancel's form): DISCHARGED.** HP's `contracts/oxpd1/hp/
http__www.hp.com_schemas_imaging_OXPd_common_2010_04_14/common.xsd` (read in the gate's clone): line 844 "devices will
handle UUIDs as case-sensitive strings", line 850 the pattern `[0-9a-fA-F]{8}\-...[0-9a-fA-F]{12}`; `scan.xsd` lines
5237 and 5317 type `scanJobId` as `common:UUID`. At the head: `ScanJobIdText` internal, private init
(`Oxpd1Scan.cs:232`); the public cancel sets the D form (`:330`); `CancelOfAnswer` (`:335`) checks the text with
`JobId` and keeps it (`:339`); `Finish` takes the answer's own value (`:509`) into `UndoOf` (`:510`, `:530`, its start
arm `:532`); `Body` writes `call.ScanJobIdText` (`:644`); the result's `Undo` summary now says "sent as the text the
device answered (its case kept)" (`:423`, round 1's overstatement corrected). Pinned by S06 (`ScanTests.cs:332` the
`mixed` row, `:368` `answered`, `:378` the dry-run undo, `:380` the body read, `:381` the ordinal assertion), seen red
by the gate without the fix (red-first above) and by the three lower-form mutants. Gate probe Q1 (MEASURED): eight
answered forms (lower; upper; mixed even and odd parity; one letter upper; written by character references; split by
a comment; in CDATA) each end `Answered`, `Applied Yes`, with a cancel whose body text equals the answered value,
ordinal, after a `with { Execute = true }` round trip too; the undo's `ScanJobId` equals the result's and the start's
UI context; an executed upper undo sends 1 request whose envelope holds the upper text and not the lower (the sent
bytes are the same `envelope` as `Request`, `Oxpd1Scan.cs` CallAsync, DERIVED).

**F1 MINOR (NEW in round 2; in landed code round 1 judged, widened on the wire by this lane): `JobId` takes job-id
texts HP's `common:UUID` pattern refuses, and the cancel now sends them back as they came.** `JobId`
(`Oxpd1Scan.cs:132`, unchanged since PR 81) is `text.Length == 36 && Guid.TryParseExact(text, "D", ...) && id !=
Guid.Empty`; its summary (`:129`) calls that "HP's common:UUID". MEASURED (probe Q3 and Q5): `5ca70000-+000-...`,
`5ca70000-0x00-...`, `...-0X00-...`, `+ca70000-...` and `...-8000-0x000000c010` are each taken: the start ends
`Answered`, `Applied Yes`, `ScanJobId` set, and its undo's cancel body holds that text (it matches HP's pattern: False);
a fullwidth digit, a space or a second `-` inside a segment, braces, padding, 32 digits and all zeros are refused.
`xmllint --schema scan.xsd` over a cancel body with the `+` text and with the `0x` text: `fails to validate` each
(control: the upper text `validates`). Before this lane the cancel wrote the normalised D form, which validates; with
it the cancel echoes the device's text. Round 1 answered "Can a start return a job id not of HP's UUID form? No" and
did not try these shapes: so this is new, not a round-1 item left open. Why .NET admits them is UNMEASURED; whether
any printer answers such a text is UNMEASURED (it would break its own committed schema). Why Minor and not higher:
nothing sends to a device in this lane or any landed caller; the cancel then carries exactly what the device gave
(arguably the one text it could match), and the job id it names is never another UUID's case-insensitive text but for
`+ca7...` (parsed as `0ca7...`, a different Guid; the cancel still sends `+ca7...`). Fix shape (one line and rows): in
`JobId`, also require every character an ASCII hex digit but the four dashes at 8, 13, 18 and 23; S06 rows for `+` and
`0x`. Owed to the next item of the OXPd 1.x module; not a precondition of the L6 device run (Tuesday's call).

**I1 INFO (round 1's I1 / gate B2242 I3, ContextTests.N08: watched in every run, green in every run).** The OXPd 1.x
executable on both squash trees (265 / 0), under the red-first code (the two S06 rows its only reds), in each of the
five mutant runs (no red outside ScanTests), with probe 1 (269 / 0) and probe 2 (266 / 0), after each (265 / 0 twice);
the whole solution on both squash trees (3249 / 0, 3316 / 0); both hosted legs of the head's push run. No
`Datasec.Suite.Server.Tests` bound met (its dll `passed`, 1 m 18 s, in both whole runs): no owed item 137 shape.

**I2 INFO (new; the case lives only on the in-memory undo).** `ScanJobIdText` is internal and `Oxpd1ScanResult`'s
public `ScanJobId` is a `Guid` (probe Q2 reflection: result props `Applied, BasicOptions, DryRun, FaultCode,
FileOptions, Outcome, Request, ScanJobId, SoapAction, Status, Undo, Url`). A host that keeps only the job id (to cancel
later, after a restart) and builds `CancelScanJob(ui, id)` sends the lower D form (probe Q2: a `Guid.Parse` of the
upper text gives the lower text). By design (D2, Q3 "a", Tuesday's); named here for the host lane.

**I3 INFO (new; the seat's R9 a and b, now MEASURED).** Probe Q3: the undo of an upper answer is NOT equal (`==`,
hash) to `CancelScanJob(ui, id)` of the same id, the lower undo IS; no landed cell compares them. `WithoutIds` of the
upper undo replaces the upper id text and the UI id in a fault code (both left: False).

**I4 INFO (new; texts outside the factory's checks).** Probe Q3: `CancelOfAnswer` refuses null (`ArgumentNullException`),
empty, not-a-UUID, all zeros, braces, padding, 32 digits, a fullwidth digit, a space in a segment and a bad UI id
(`ArgumentException`); `UndoOf` of a cancel, of a start with no text and of a default options call is null. Probe Q4:
500 or a fault with a good upper body, an attribute on the result: `MalformedAnswer` or `Fault`, no undo; 403: `No`, no
undo. Round 1's I3 (answers taken by their joined value) now also reaches the cancel's text: a comment-split, CDATA or
character-reference answer is sent back as its joined value (probe Q1), which is what an XML reader of the body sees.

**I5 INFO (round 1's I2, R13: STILL OPEN, a named limit, owed where it was).** The client's 256 cut before the replace
(`Oxpd1Client.cs:270`, `:300`, `:337`), Q1 "a"; not this lane's file. Round 1's I4 to I6: unchanged lines (I4, I5) or
the earlier seat's conduct (I6); this seat's STATUS lists DEVIATIONS "none" (one reading-script needle, no code), no
`owner.txt` opened, 0 `STALE`/`SUSPECT` lines.

## The kit's gate list (its line 186), each answered

- `<BASE>..<head>` read whole (two files, both `M`, the diff above); `checks_l6r2.py` checks 1 to 3: rows 2, BASE
  paths kept 64, changed 0; check 6: Fact 58, Theory 31, InlineData 206 -> 207.
- **The red-first run, the pin run and each mutant's reds:** re-made and re-run by the gate (Totals).
- **Can any answered start carry a cancel whose body text differs from the answered text?** No, for every shape the
  gate tried (probe Q1, 8 forms, plus Q5's 5 off-pattern ones): the text is the answer's own `Value` (`:509`), checked
  by the same `JobId` that made `job` non-null (`ReturnedJobId`, same expression), kept by `CancelOfAnswer` and written
  by `Body`; a UUID text needs no XML escape. Its one edge is F1 (texts HP refuses are echoed too).
- **Can a cancel a caller builds send anything but the D form?** No: the only public cancel factory sets
  `ScanJobIdText = scanJobId.ToString("D")` (`:330`); the property's setter is private (probe: setter private True,
  getter assembly), so no `with` from outside the record can change it; probe Q2 (from an upper `Guid.Parse`, after an
  Execute round trip, another id): the D form each. `mPublicTextGone` red S01.
- **Can the text and `ScanJobId` name different UUIDs?** No: `CancelOfAnswer` derives the `Guid` from the text by
  `JobId` (`:338`) and sets the text by `with` inside the record (`:339`); probe Q1/Q3: equal ignoring case in every
  built case (`+ca7...` included: the Guid is .NET's parse of that same text, F1).
- **Any public member, constructor or setter added?** No: the diff adds `internal` members only (0 added lines declare
  `public` code: the 46 added lines read); probe Q2 reflection: public constructors 0, public setters `[Execute]`, public
  statics `CancelScanJob, DefaultBasicOptions, DefaultFileOptions, StartScanJob`, `CancelOfAnswer` assembly-only.
- **Any landed assertion removed or loosened?** No: 15 removed lines, 3 in `ScanTests.cs`, none holding `Assert.`
  (check 14, control fired); the `answered` set grows by `mixed`; every landed `Assert` line of S06 stays.
- **Does a comment assert a device behaviour as fact?** No: the one device statement is HP's quotation with its file
  (`:230`, common.xsd); "the text the device answered" describes what this class took from the answer. `JobId`'s
  landed summary "HP's common:UUID" (`:129`) overstates what the parse admits: F1.
- **The hosted run on both legs:** PASS (Totals). **`words.py`** over the 46 added lines and the message: `WORDS: clean
  (2 files)` (`--control`: `CONTROL FIRED: 13 of 13`); B2nnn 0 and 0 (control: the commission 8). **gitleaks 8.30.1:**
  control rc 1 (a program-built `ghp_`-shaped value, never printed, moved to `g2262/_quarantine/gl-control`); the two
  head blobs, the message and the added lines under neutral names `1.txt` to `4.txt`: rc 0, `no leaks found`.
- **ContextTests.N08 in every run:** I1. **CodeQL:** the pull request's own run (landing.txt step 3).

## Adversarial (three shapes outside each property; probe source `evidence-probe-source.cs.txt`, output `evidence-probes.txt`)

- P1 (the answered text kept): odd-parity mixed, one letter upper, character references, comment-split, CDATA, an
  Execute round trip, the undo executed (Q1); `+` / `0x` / `0X` inside a segment (Q5: F1). Covered or F1.
- P2 (the public cancel's D form): from an upper parse, after an Execute round trip, another id; reflection over
  every public member (Q2). Covered; I2 names the host's path.
- P3 (one job named): null / empty / not-a-UUID / all-zero / braces / padded / 32-digit / fullwidth / space texts and a
  bad UI id into `CancelOfAnswer`; `UndoOf` of three other kinds (Q3); record equality and `WithoutIds` (I3).
- P4 (nothing else changes): refused and unknown ends with a good upper body carry no undo (Q4); every landed cell green
  in every run (I1); 13 of kit X119's 14 rows not re-run (Q4 "a", their OLD texts on unchanged lines).

## Not run

CodeQL locally (no x86_64 program on this Mac; the PR's run is the check). The mutants, the red-first run and the
probes on the `fb0c1b00` squash (run on the `3f9d411a` squash: the OXPd 1.x module, its tests, contracts and every
build file are byte-equal between the two, `git diff --quiet` rc 0; the mutant runs build and run the OXPd 1.x test
project only). Any device, tenant or Microsoft or HP host. `repo_rules.py --source-documents` (forbidden). Nothing
under `Source_Documents/` was read (the `common.xsd` read is the repository's committed copy under `contracts/`).

Files: `landing.txt` (built on fb0c1b00, MAIN MOVES from it), `pr-title.txt`, `pr-body.md`, `squash-subject.txt`
(`#PRNUM`), `squash-body.txt`, `FOR-RECORDS.md`, `evidence-runs.txt`, `evidence-mutants.txt`, `evidence-probes.txt`,
`evidence-probe-source.cs.txt`.
