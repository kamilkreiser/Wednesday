# VERDICT B2847: G1 gate, round 1, seat X367 (kit B2830A), branch b2830a/x367-panel-key-followups

SECURITY-SHAPED FINDING: none. Compared with BASE, the change writes, keeps or shows no record state that BASE did not. Every ended state was reachable at BASE, where it showed as `failed`, exit 8, with no owed line. No new input, route or caller. No key byte, exception text or path is printed.

Head bd03127e23b36f4d3411be1b09036c0fd6bf8198, one parent 36cfa7e3 (merge base). main by GET = e23abb9d. Compare main...head by GET: ahead 1, behind 1, the 3 files at +38/-6, +63/-1 and +94/-0, all as Tuesday read them. 36cfa7e3...e23abb9d by GET: 11 files, all under src/Datasec.Suite.Panel and tests/Datasec.Suite.Panel.Hub.Tests, so they are disjoint from this branch. Branch ref by GET = head. Pull requests on the head: 0.
STATUS's last line is `READY B2830A-X367: bd03127e23b36f4d3411be1b09036c0fd6bf8198`, as required. There is no ANSWER file beside it.

## FOUND

- F1 Minor (operator text; existing behaviour, ruled by Q1=a). The verb's owed line (`src/Datasec.Suite.Server/Oxpd1/Oxpd1EnrolPanelKeyVerb.cs:174`) says "the button may hold the new key or the old one; both stay valid until a press with the new key settles it". It is now printed for two NotWritten ends where that is not true: the device answered No, and the new key was zeroed (`src/Datasec.Suite.Onboarding/Oxpd1PanelKeyEnrolment.cs:225`), so no press with it can ever come.
  - `norestore` (`Oxpd1PanelKeyEnrolment.cs:259-266`) leaves a 64-byte record whose pending slot no key matches. The next rotation is refused `RefusedPendingHeld` (`:217-220`) until the record is settled by hand.
  - `nodelete` (`:245-254`) leaves the new key's hash alone, and the device holds no button. This is Q3's 412 shape.
  - Neither is new: BASE left the same records behind `failed`. Now the operator is told the wrong recovery.
  - The README's K6 (`src/Datasec.Suite.Onboarding/README.md:118`) does not name these ends. STATUS defers that to 412/414.
  - Instrument: reading head lines 193-300 and verb lines 161-175 by `git show`.
  - Recommend: 412 carries the owed-line wording for NotWritten ends. This does not block this landing.
- F2 Info (cell gap). No cell reaches `UnknownEnd(NotWritten, current)` in the Delete arm (`Oxpd1PanelKeyEnrolment.cs:253`) with `current` non-null. That case is a rotation with no record and a configured hash, where the register says No and the delete throws; it should report `TwoSlots`.
  - No cell reaches the Yes-promote throw on a new key either (`:240`, current null -> `Set`).
  - Mutant reasoned, not run: passing `record` for `current` at `:253` would stay green. PE12 `nodelete` runs with rotate false, so current is null there either way.
  - Instrument: PE12 rows read (`tests/Datasec.Suite.Onboarding.Tests/PanelKeyEnrolmentTests.cs:273-301`).
  - Low risk: it is a report label only, and the record bytes are unchanged.
- F3 Info (named limit, Stamp OUTSIDE THE FRAME). The record state reported after a throw is the one put before the register, never read back. A store whose Put writes and then throws is misreported. This was ruled.
- F4 Info (not ordered literally, behaviour-preserving). The `default:` arm was refactored into the private helper `UnknownEnd` (`Oxpd1PanelKeyEnrolment.cs:270`, `:299-300`); its fields are identical to BASE's inline construction. The K6 comment (`:228-230`) and FakeRecords' summary (`PanelKeyEnrolmentTests.cs:361-362`) were reworded. Nothing else outside the kit's rules is in the diff.

## Questions answered

1. **Security.** The verb file is unchanged: `git diff --quiet 36cfa7e3 bd03127e -- src/Datasec.Suite.Server` gives rc 0. The verb gains no input, route or caller. `UnknownEnd` is private static.
   - The three new catches return before any further write.
   - No second write was added. No record is written that BASE did not write: the Put at `:212` was already there before the register.
   - A throw's type and text are swallowed, not printed. EK07 pins the exact two output lines: no key, record or serial.
   - EK08 pins that the production client has a null `_recorder`, which closes 413. Its control writes only into a temp folder that it deletes.
   - Key shape: untouched. Wrong-length records are still refused at read (K3).
   - Refusal paths (K1-K4) are untouched, so nothing is written on refusal.
2. **Kit items.** Rule 1: the three post-register writes are each in their own try/catch (`:234-241`, `:247-254`, `:259-266`). The button is as answered, the record is `current is null ? Set : TwoSlots`, there is no read back, and the summary at `:67-68` is updated.
   - Rule 2: PE12 has rows yesrotate, norestore and nodelete. It uses `PutThrowsAt` and `DeleteThrows`, and asserts the full run record, Held and calls `list, register`.
   - Rule 3: PE13, as ordered.
   - Rule 4: EK07 matches the text, exit 16 and the owed line.
   - Rule 5: EK08 includes its control.
   - Owned paths: 3 rows, each M, per Tuesday's S1 correction. See F4 for the rest.
3. **Can each new cell fail** (seat's logs `<lane>/logs/mt-*.log` read):
   - mPromoteUncaught: PE12(row "yesrotate") [FAIL] `System.InvalidOperationException : synthetic: the record cannot be written`. The throw escapes EnrolAsync. This is a real kill, not a time-out. Total 141, Failed 1.
   - mRestoreUncaught: PE12(row "norestore"), the same exception, Failed 1.
   - mDeleteUncaught: PE12(row "nodelete") `...cannot be removed`, Failed 1.
   - mTableFirst (`:193` `configuredHash ?? record`): PE13 `Assert.Equal() Failure: Collections differ` (the RecordAtRegister slot), Failed 1.
   - mClientRecords (`Oxpd1EnrolPanelKeyVerb.cs:187` given a record file): EK08 `Assert.Null() Failure ... Actual: Logger { }`. Total 1154, Failed 1. The other `fail:` lines in that log are the server suite's existing synthetic middleware noise, not reds.
   - EK07 has no mutant; the kit orders none. Its red is from Step 2 red-first at BASE code: `Expected: 16 Actual: 8` (STATUS; log not re-read).
   - The mutants JSON sha256 52ceb2e9... equals STATUS.
4. **Existing tests.** The test diffs hold only additions, apart from one doc-comment line (FakeRecords' summary).
   - FakeRecords' new switches default to 0/false. `_puts == PutThrowsAt` cannot be true at 0 after an increment, so every existing PE cell's path is unchanged.
   - The Server test file has 0 deletions; EK01-EK06 are byte-unchanged in the diff. No skip was added. EK07 and EK08 use the siblings' `Fact(Timeout = HostRig.CellTimeoutMilliseconds)`.
5. **Hosted, by my GET.** Check runs at bd03127e: 4, all completed/success (linux, windows, rules, secret-scan). Run 48063376852: push, attempt 1, success.
   - Job logs were read by GET (`actions/jobs/<id>/logs`):
     - linux: total 5864, failed 0, succeeded 5860, skipped 4; GUARD clean (48 files) and (46 files; edition oxpd1).
     - windows: total 5864, failed 0, succeeded 5843, skipped 21; GUARD clean (49) and (47; oxpd1).
     - rules: `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1169 files)`.
     - secret-scan: `no leaks found` x3, `538 commits scanned`.
   - All of these equal STATUS. 5864 = 5858 + 6.
   - The combined commit status API is `pending` with 0 statuses, meaning no legacy statuses are posted; that is not a red.
   - These numbers are for the head over 36cfa7e3. A squash over e23abb9d has no hosted run yet, so it is Tuesday's to read.
6. **Repository text.** The added diff lines have 0 non-ASCII bytes, and so does the commit message.
   - Searching the added lines for B-numbers, seat ids, coordinator or owner names, `@`, `ghp_`, password, token and private IPs: the only hits are the type names `MemorySecretStore`, `SecretValue` and `SecretEntry`. These are code identifiers, not secrets.
   - The commit message has none.
   - Test data is SYNTHETIC: `synthetic: ...` exception texts and a `synthetic-enrol-record-` temp prefix.
7. **PRIOR WORK.** True. `git grep -c -E 'Task (PE1[23]|EK0[78])_' 36cfa7e3 -- tests` gives nothing (rc 1); the control `Task PE11_` gives `PanelKeyEnrolmentTests.cs:1`.

## TESTED
- The diff, read whole: `git diff 36cfa7e3 bd03127e` in the seat's clone.
- Head product lines 1-120 and 150-300, and verb lines 25-60, 120-200.
- PE01-PE08 and the rig (`git show`).
- The compares main...head and 36cfa7e3...e23abb9d, and the branch and main refs and the pulls list, all by GET.
- The 4 check runs and all 4 job logs by GET (escape sequences allowed; read only).
- The seat's `mutants.out`, `mt-*.log`, `mutants_x367.json` and its sha, and `hosted3.out`.
- PRIOR WORK grep at 36cfa7e3.
- Non-ASCII and word scans over the added lines and the message.

## NOT TESTED
- No build or test run (forbidden).
- The F2 mutant was reasoned, not run.
- The seat's gitleaks, words.py, local solution totals, publishes and Step 2 red-first logs: STATUS claims only, not re-read. Hosted secret-scan and rules stand in.
- CodeQL: not among the check runs (Tuesday's, at the PR).
- A squash over e23abb9d: no hosted run exists.
- Device behaviour: out of scope.
- The STATUS's masked commit address was not inspected.

## HOW
- Read-only git verbs (`rev-parse`, `log`, `diff`, `show`, `grep`) against the seat's clone at `.tools/b2830a-x367/clone`, with no cd, fetch or checkout.
- `gh api -X GET` with the OXPd_2 GH_CONFIG_DIR. Job logs went to the session scratchpad only.
- No file under 4_Credentials or 3_Access_Keys was opened. No message, comment or push.
- The only write is this file.

GATE B2847-X367: GO WITH FINDINGS
