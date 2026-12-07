# VERDICT B2787-X339: G1 security gate, round 1 of 2, lane PKD-B (seat X339, kit B2780)

Gate agent: claude-opus-5-5, written 2026-12-08 about 04:10 AEDT. Read only. One file written (this one).
Subject: HEAD `4ef4c76ce1f04d0200dfbd808a8677104a57b80b` on `b2780/x339-enrol-panel-key`, one parent `892c977a0e3e9ec02adc693a6940a19e7d6019b8`.
`SV` = `src/Datasec.Suite.Server`, `ON` = `src/Datasec.Suite.Onboarding`, `ST`/`OT` their tests. Every `file:line` is at 4ef4c76c (`git show 4ef4c76c:<path> | cat -n`).

Start check: the seat's STATUS last line is `READY B2780-X339: 4ef4c76ce1f04d0200dfbd808a8677104a57b80b`, as the commission requires. Its FIRST line still reads `PROGRESS B2780-X339: PENDING` (never rewritten). That is harmless and recorded as Info.

## SUMMARY

The code does what the kit's design and the three STOP-class rulings say:
- the key is 32 bytes from `RandomNumberGenerator` and never an input;
- only its SHA-256 reaches the store, under the panel key store's own name rule;
- the record is put before the ONE register, restored on `No`, and kept as put on `Unknown` or a throw;
- a rotation with no record takes the table hash as current, and a rotation over 64 bytes is refused with exit 12;
- the write result's `Request` never leaves the port (only `Applied` does);
- no output line, result or exception holds a key, hash or serial;
- the verb is reachable only from the process's arguments.

The F1 and F2 cells pin what VERDICT-X336 asked for. Landed cells are untouched. 9 of 9 mutants are MATCH and undone equal (re-read from the seat's logs). Hosted: 4 of 4 success, totals re-read from the job logs.

The findings are two Minor items (an unpinned precedence and a misreported post-write failure) and some Info items. There is no security defect that allows a sign-in nobody should have.

## FOUND

**F1 · Minor · a store write that fails AFTER the register is reported as `failed`, exit 8, with no owed line.**
- Where: `ON/Oxpd1PanelKeyEnrolment.cs:257-270`. The promote on `Yes` (`:260`), the restore on `No` (`:269`) and the delete on `No` (`:265`) all sit outside any catch. Their exception reaches the verb's catch-all (`SV/Oxpd1/Oxpd1EnrolPanelKeyVerb.cs:154-158`), which prints `oxpd1-enrol-panel-key: failed` and returns 8.
- The state left behind:
  - a `Yes` whose promote throws leaves `[current, new]`: the button holds the new key, both keys prove the device, and the next `--rotate` is refused with exit 12;
  - a `No` whose restore throws leaves the put record holding a hash of a key that no device holds.
- Fail-open is bounded: there is no third key, and every key that stays valid is one the device holds or held. But the operator is told `failed` when the button was in fact written, and gets no owed line.
- No cell covers this. The fakes' `Put` and `Delete` never throw (`OT/PanelKeyEnrolmentTests.cs:339-349`).
- Instrument: reading the code paths.
- Recommendation, not blocking: map a throw from the post-register record write to `StoppedUnknown` plus the owed line (or a distinct outcome), with one cell. Alternatively, record it as owed beside the exit-12 settling.

**F2 · Minor · nothing pins "record before table hash" as a rotation's current slot.**
- Where: `ON/Oxpd1PanelKeyEnrolment.cs:221`, `byte[]? current = rotate ? record ?? configuredHash : null;`. The code is correct, and it matches `ProvesDevice`, which ignores the table hash while a record exists (`SV/Oxpd1/PanelSignIn.cs:302-311`).
- No cell passes BOTH a record and a configured hash:
  - PE04, PE05 and PE06 pass no configured hash (`OT/PanelKeyEnrolmentTests.cs:112, 124, 138`);
  - PE08 and EK06 pass a configured hash with no record (`:164`, `ST/Oxpd1EnrolPanelKeyVerbTests.cs:300-305`).
- So a mutant `configuredHash ?? record` would stay green against every cell. That is DERIVED from reading the cells; it was not run (see NOT TESTED).
- Under that mutant, an `Unknown` rotation on a device that has both would put `[configured, new]` and drop the key the button actually holds. That is a lockout, which is exactly what the Q-PKD-2 two-slot rule exists to prevent.
- Instrument: reading every PE and EK row's setup.
- Recommendation: one row in PE04 or PE06 with a record AND a different configured hash, expecting `[record, new]` at the register.

**F3 · Info · an enrolment without `--rotate` on a NEW button id switches off the table's hand-placed key for the whole device.**
- `ON/Oxpd1PanelKeyEnrolment.cs:206-221`: with no `--rotate` and the chosen id not listed, `current` is null and the record becomes `[new]`.
- Once any record exists, `ProvesDevice` no longer reads `PanelKeySha256` (`SV/Oxpd1/PanelSignIn.cs:302-311`). A button that carries the hand-placed key under ANOTHER id therefore stops proving the device.
- This is the kit's design ("any old record is replaced: no button holds a key"), and the verb is for operators only. ON README K4 (`ON/README.md:116`) and SV README (`:697-699` region) do not say that the table hash stops counting.
- Note for the later M577 re-enrolment kit: use `--rotate` over the EXISTING button id. A new id locks out the current button until the new one is pressed.

**F4 · Info · the production port relies on the client having no record file, and no cell pins that.**
- `SV/Oxpd1/Oxpd1EnrolPanelKeyVerb.cs:187` builds `new Oxpd1Client(options, readSetting)` with no `recordFile`. With a record file, `Oxpd1Client.Record` (`src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs:390-402`) would log the request envelope. That envelope is scrubbed only of the listed secrets, so it would hold the key.
- The seat names this itself (STATUS FOR RECORDS, and the doc comment at `:181-184`).
- Instrument: `git grep` for `_recorder` and `recordFile` in the adapter, and reading `Record`.

**F5 · Info · two README omissions (wording only).**
- `SV/README.md:714` lists the refusals "a button id that is not a UUID" and "a title of 0 or more than 100 characters". The code also refuses the empty UUID (`Oxpd1EnrolPanelKeyVerb.cs:79`) and a whitespace-only title (`:85`).
- `SV/README.md:709` says "the key is never ... stored". That is true of the host; the device stores it, as intended.

**F6 · Info · the mutant rule is "at least these, nothing outside".**
- `.tools/b2780-x339/gate/mutants_c3.py:140`: MATCH means `expected <= reds and reds <= cells`. So mHashInLine and mSerialName each red EK01, EK03, EK05 and EK06 against one named cell, and mRecordAfterWrite reds PE04, PE06, PE08 and PE09 against PE04.
- All of these are MATCH by the tool's rule. Every red set is a superset of the expected cells and lies inside the listed cells. The STATUS's D8 discloses the extra PE06 truthfully.

**F7 · Info · STATUS first line still PENDING** (`1_Project_Definition/Briefs/2026-12-08_B2780_X339_STATUS.md:1`). The last line is READY. No effect.

## THE QUESTIONS, ANSWERED FROM THE CODE

### 1. Can any text, exception, result or log hold the key? Is `Request` dropped?

The key leaves only in the button's format string.
- **The port.** `Oxpd1PanelKeyButtonPort.RegisterAsync` (`ON/Oxpd1PanelKeyEnrolment.cs:368`) takes `.Applied` from the write result and drops the result in the same expression, so `Request` is never stored. A `git grep` for `Request` in the two new src files matches 0 code uses; the 2 hits are doc comments.
- **The enrolment.**
  - The key string and the button are locals (`:233-238`).
  - A register exception is caught, and its type and text are dropped (`:245-249`).
  - A listing exception gives null (`:312-315`).
  - The result record holds only enums and a bool (`:129`).
  - `ToString` is fixed (`:297`, `:379`).
- **The verb.**
  - Refusals print fixed words only (`SV/Oxpd1/Oxpd1EnrolPanelKeyVerb.cs:63-141`).
  - The result line is enum names only (`:161`), and the owed line is fixed (`:174`).
  - Any exception gives the fixed `failed` (`:154-158`).
  - The record class's exceptions are `PanelKeyStoreException` with fixed text, or `ArgumentException` with fixed text (`:226, :237, :248`).
- **Logging.** 0 log calls in the added src lines. The client is opened with no recorder (F4).
- **Cells.** PE11 and EK03 search the output for the key, the record in hex, base64 and base64url, the serial, any 64-hex run and any 43-character base64url run. mHashInLine reds EK03.
- **Scan here.** The added lines hold exactly two 43-character base64url runs, both `SYNTHETICenrolkey…` constants (`ST/Oxpd1EnrolPanelKeyVerbTests.cs:38, 46`). They hold 0 runs of 64 hex characters and 0 non-ASCII bytes.

### 2. Record before the register, restored on `No`. Every failure path traced

| Path | Stored state after | Where |
|---|---|---|
| refusal (serial, template, hash length) | untouched, nothing called | `:177-191` |
| listing unreadable or throws | untouched, no record read | `:194-198`, `:301-334` |
| record read throws | untouched (leaves as an exception, then verb `failed`) | `:203` |
| listed with no `--rotate` / `--rotate` and absent / `--rotate` over 64 bytes | untouched | `:206-219` |
| dry run | untouched | `:222-225` |
| Put before the register throws | untouched (key bytes zeroed in `finally`), verb `failed`, nothing sent | `:240`, `:251-254` |
| register `Yes` | `[new]`, then one read back | `:259-261`, `:276-292` |
| register `No`, there was a record | the old record byte for byte | `:269` |
| register `No`, there was none | deleted (the table hash applies again) | `:263-266` |
| register `Unknown`, a throw or a cancel | as put: `[current, new]` or `[new]` | `:245-249`, `:271-272` |
| promote, restore or delete throws | see F1 | `:260, :265, :269` |

Pins:
- PE04's fake snapshots the record at the register (`OT/…:387`), and mRecordAfterWrite reds PE04, PE06, PE08 and PE09.
- PE05 and mNoRestore pin the restore.
- PE09 pins the delete and the new-key `Unknown` case.

### 3. Can a store reader obtain a key? Is the key 32 bytes from the system CSPRNG?

- **No key reaches a store reader.** The only `Put` puts `hash` or `[.. current, .. hash]` (`:239-240`, `:260`), or the record that was read (`:269`). `SecretStorePanelKeyRecords.Put` refuses anything but 32 or 64 bytes (`SV/…Verb.cs:246-249`).
- **The key.** `RandomNumberGenerator.GetBytes(32)` (`ON/…:228`), then `Base64Url.EncodeToString` (43 characters), then `SHA256.HashData(Encoding.ASCII.GetBytes(key))` (`:233-234`). This is the same hash input as `ProvesDevice` (`SV/Oxpd1/PanelSignIn.cs:302`).
- **The name rule.** It equals `SecretStorePanelKeyStore.NameOf` character for character (`SV/…Verb.cs:263` against `SV/Oxpd1/SecretStorePanelKeyStore.cs:95`). EK01 round-trips through the real reader and `ProvesDevice`, and mSerialName reds EK01.
- PE11 shows that two runs make two keys.

### 4. The STOP-class rules

| Rule | Code | Cell | Mutant |
|---|---|---|---|
| Q-PKD-2: two slots, `Unknown` keeps both | `ON/…:239`, `:271-272` (no promote on default) | PE06 (unknown and throws rows: `[Current, fresh]`); EK05 unknown row (line + exit 16) | mPromoteOnUnknown reds PE06 |
| Q-B2: no record, so the table hash is current | `:221` | PE08 (`[Configured, fresh]` at the register); EK06 (through the verb and `ProvesDevice`) | mNoFallbackCurrent reds PE08 |
| Q-B3: rotation over a pending slot refused, exit 12 | `:216-219`; exit `SV/…Verb.cs:169-170` | PE07 (no register, record unchanged); EK05 pending row (exit 12, bytes equal) | mRotateOverPending reds PE07 |

All three are done exactly as ruled. The gap beside Q-B2 is F2.

### 5. Who can run it, and with what values?

- **Reachable only from the process's arguments.**
  - `Program.cs:7` calls `IsVerb`, then `RunAsync` in place of the host.
  - `git grep` over `src` for `Oxpd1EnrolPanelKeyVerb|Oxpd1PanelKeyEnrolment|SecretStorePanelKeyRecords|Oxpd1PanelKeyButtonPort|IPanelKeyRecords`, outside the two new files and the READMEs, finds only `Oxpd1OnboardAgentVerb.cs:19, 71, 116-117` (summary, `IsVerb`, dispatch). No route, no DI registration.
  - Onboarding internals are visible only to `Datasec.Suite.Onboarding.Tests` and `Datasec.Suite.Server` (`ON/Datasec.Suite.Onboarding.csproj:3-4`).
  - `IPanelKeyButtonPort` is public (D2), but it is only an interface with no writer behind it.
- **Values the operator chooses.**
  - **Serial:** looked up ordinally in the table (`SV/Panel/PanelDevices.cs:75-79`). The record name, the client options and the configured hash all come from that ONE `device` (`SV/…Verb.cs:148-152`), so no serial can reach another device's record.
  - **Format string:** not an input. The template must carry none (`ON/…:183-186`); the verb builds the template without one (`SV/…Verb.cs:149`); the enrolment writes `FormatPrefix + key` (`ON/…:237`).
  - **Target:** pinned to `https://<Suite:HostName>{/panel/entry | /panel/entry/phone}`, default port, no userinfo, query or fragment (`SV/…Verb.cs:90-100, 138-141`). The key can only travel to this server's entry. EK02's `otherhost`, `othertarget` and `httptarget` rows pin this.
  - **Button id:** an existing id can be overwritten only with `--rotate` (operator intent). See F3.

### 6. SO21, PD03, OV cells; landed cells and doubles; mutants

- **Landed cells and doubles.**
  - Removed lines in `tests/` total exactly 4: two class summaries, the `StartAsync` signature (it gains an optional parameter), and the store registration line (now conditional, with the default unchanged).
  - `--diff-filter=DR`: 0 files.
  - `Oxpd1OnboardAgentVerbTests.cs` (the OV cells), `SignInFakes.cs` and `HostRig.cs`: 0 diff lines.
  - SO21 and PD03 bodies: no `-` lines.
- **Mutants.** RE-READ from `.tools/b2780-x339/logs/s5-mutants.out` and the rows in `scratch/mutants_x339.json`. Each OLD and NEW text was read and does what its name says.
  - 9 of 9 MATCH and 9 of 9 undone equal.
  - Totals: Server 1028, Onboarding 137.
  - The applied-from sha256 of each mutated source equals the HEAD blob's: 75690dee… (enrolment), 5b4f152d… (verb), 93450d69… (PanelSignIn), 42f03723… (PanelPhoneSignIn). The rule is described in F6.

### 7. VERDICT-X336's F1 and F2

- **F1 → SO22** (`ST/SignInOnOpenCellTests.cs:554-583`). A device with a 32-byte record. Two rows:
  - `short42`: a key of 42 characters;
  - `plus43`: 43 characters with a `+`, sent as `%2B`.
  
  Each row expects 400 SignInAgain (exact page) and `Store.HandedOut.Count` unchanged. The control in the same cell, a well-shaped wrong key, adds exactly 1. Panel 0, Entra 0. mReadFirst (read moved above the shape check) reds SO22, and was `red NONE` on BASE (`s2-gap.out`). This is exactly what X336 F1 asked for.
- **F2 → PD04** (`ST/PanelPhoneSignInCellTests.cs:537-560`). Two rows:
  - `throws`: a real `SecretStoreException` obtained PK04's way (`:847-858`);
  - `short31`: a 31-byte record.
  
  Each expects 503 with "try again", no Set-Cookie, `Entra.Starts` 0 and `Phone.Count` 0. mPhoneStoreFailed (the 503 case deleted) reds PD04, and was `red NONE` on BASE. This is what X336 F2 asked for, plus the store-throws route row. The redirect throw row stays owed by the Q-B6 ruling.

### 8. Repository text and READMEs

- **Words.** Over the 1625 added lines and the commit message, the regex `B\d{4}|X\d{3}|tuesday|wednesday|\bseat\b|\bkam\b|kreiser` matches 0 lines. Control: the planted text "B2787 seat X339" matches 1.
- **Commit message.** The only other non-code text is the `Co-Authored-By: Claude` trailer. That is the repository's convention: 7 of main's last 20 commits carry it.
- **Author.** `kamil.kreiser@datasec.com.au` is git metadata, not repository text.
- **READMEs.** True to the code: SV `:695-737` (verb bullet, exit rows 11, 12, 13 and 16, UNMEASURED lines) and ON `:103-120, :145-146` (K1-K7, Limits). The omissions are in F5, and the unstated effect on the table hash is in F3.

### 9. Hosted proof (GET, re-read)

- **Branch and main.** `commits/4ef4c76c/check-runs`: total 4, run 47869920848, all completed and success:
  - rules 16:43:30Z;
  - secret-scan 16:44:17Z;
  - linux 16:50:36Z;
  - windows 16:53:42Z.
  
  The compare `main...4ef4c76c` reads ahead 1, behind 0, merge base 892c977a, 9 files. Main is 892c977a, there are 0 open PRs, and `heads/b2780` holds only this branch at 4ef4c76c.
- **Job logs (fetched by GET here, ANSI stripped):**
  - linux: `total: 5699` ×2, `failed: 0`, `succeeded: 5695`, `skipped: 4`, `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`;
  - windows: `total: 5699` ×2, `failed: 0`, `succeeded: 5678`, `skipped: 21`, `GUARD: clean (49 files)` and `(47 files; edition oxpd1)`;
  - rules: `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1161 files)`;
  - secret-scan: `PLANTED-CONTROL secret-scan: rc 1` (`leaks found: 1`), neutral-scan control 25 of 25 rc 1 (its `leaks found: 25`), `505 commits scanned`, `no leaks found` ×3.
- These equal the STATUS's numbers: 5699 = 5650 + 49, and 1161 = 1157 + 4.

## TESTED

- The whole diff 892c977a..4ef4c76c, read in the seat's clone. The four new files were read whole with `git show`. The five modified files were read as diffs.
- Context read at HEAD:
  - `PanelSignIn.cs:205-215, 280-320`;
  - `SecretStorePanelKeyStore.cs:40-100`;
  - `Oxpd1Writer.cs:295-375, 440-600`;
  - `Oxpd1Client.cs:388-404` and the `_recorder`/`recordFile` grep;
  - `Oxpd1OnboardAgentVerb.cs:25-135`;
  - `Program.cs` (first 20 lines);
  - `PanelDevices.cs:70-82`;
  - `EntryPath` constants and `SuiteHostOptions.HostName`.
- `git grep` for the verb's types across `src`, and for `InternalsVisibleTo`.
- Removed test lines, deleted or renamed files, and diff stats of the OV, SignInFakes and HostRig files.
- The seat's mutant log and row file, the tool's MATCH rule, and sha256 of the mutated sources at HEAD.
- Word, 43-character-run and 64-hex scans of the added lines and the message, each with its control.
- GET: check runs, four job logs, the compare, main's ref, open PRs, matching-refs.
- Read whole: the commission, the kit B2780, VERDICT-X336, the seat's STATUS and ANSWER-1.

## NOT TESTED

- No build, no test run, no mutant run (forbidden). The mutant results and local totals are the seat's logs, re-read but not re-run. F2's surviving mutant is DERIVED from reading the cells, not run.
- No production path: no real `Oxpd1Client`, no device, no M577.
- Not measured: how a printer expands `$DEVICE_SERIAL_NUM$`, whether a register over a listed id replaces the button, whether a printer's pages show the format string, and whether the M577 checks the server's certificate on its first POST.
- Whether `LocalSecretStore.Put` is atomic under a crash between the put and the register. A concurrent second run of the verb on the same device: one process per partition is assumed, per the README.
- Whether .NET `HttpClient` diagnostics could capture a request body. None is enabled in the code I read; the full composition was not read.
- CodeQL: not run here.
- The seat's local logs other than `s5-mutants.out` and the file list of `logs/` (for example s6-solution and gitleaks) were not opened. Hosted results were taken from GitHub directly.
- `ON/Datasec.Suite.Onboarding.csproj` was read only through `git grep InternalsVisibleTo`.

## HOW

- Read only.
- Git verbs `show`, `diff`, `log`, `grep` (with `--no-optional-locks`) in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2780-x339/clone`.
- `gh api -X GET` under `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config`. Job logs went to the session scratchpad, with ANSI codes stripped for grep.
- No `cd`, no build, no push, no comment. No write except this file and its folder (`mkdir -p`).

GATE B2787-X339: GO WITH FINDINGS
