# VERDICT B2862 on X377 (kit B2854B), G1 round 1 of 2, Wed 2026-12-09

Head f1702d4a9628b29b2e2fc8a89353209b36dba7bb, branch b2854b/x377-owed-line-not-written. Read only: GitHub GET and read-only git verbs (show, diff, grep, log, rev-parse) in the seat's clone. Nothing built, run, fetched, pushed or commented.
STATUS last line is `READY B2854B-X377: f1702d4a9628b29b2e2fc8a89353209b36dba7bb`: as required.

`VB` = src/Datasec.Suite.Server/Oxpd1/Oxpd1EnrolPanelKeyVerb.cs, `VT` = tests/Datasec.Suite.Server.Tests/Oxpd1EnrolPanelKeyVerbTests.cs, `ON` = src/Datasec.Suite.Onboarding/Oxpd1PanelKeyEnrolment.cs (all at f1702d4a).

## FOUND
- F1 (Minor; VT:526-527; instrument: read of the diff and the class at f1702d4a). ThrowingStore's summary still says "every other call passes through", which is false when DeleteThrows is set (VT:549). The kit's Rule 4 froze it. The seat already noted it under FOR RECORDS. It is repository text that is now untrue, in a test file. It does not affect behaviour.
- F2 (Note; VB:175, ON:240-241/:288-294; instrument: reading the code path). On the `norestore` end (rotation, TwoSlots), the new line is true, but it does not say that the OLD key's slot is still held and still proves the device. It also does not say that a later rotation is refused while the record is 64 bytes (ON:217, RefusedPendingHeld). "Until the record is put right" covers both without stating them. It is not a wrong reassurance. A record-lane wording question only.
- F3 (Note; ON:257-259, :280-282, :292-294; instrument: reading the code path). "The record still holds its hash" depends on K6's existing premise: a record write that throws changed nothing. A real store that writes or deletes and then throws would make it untrue. The `key record Set/TwoSlots` part of VB:161 already makes the same claim, so the change adds no new exposure.
- F4 (Note; VT:395-433). Unlike EK07 (VT:340, `store.Puts == 2`), EK09 does not count the store's calls. Its setup still pins the path. `nodelete`: the inner store is empty, so `record is null` holds and only ON:282 can give StoppedUnknown+NotWritten. `norestore`: a held record with `--rotate` gives `current = record` and reaches ON:294. If the throw did not happen, the end would be StoppedRefused (ON:285/:297) and the text assertion at VT:416 would fail. No action needed.
- No Blocker, no Major.

## ANSWERS (file:line)
1. Security. The new text (VB:175) prints no key, no hash, no serial and no input. It is a fixed literal, printable ASCII, with no 64-hex run and no 43-char base64url run (seat MEASURED; I re-read it). It is chosen only when `run.Button == NotWritten` inside `case StoppedUnknown` (VB:173-176). In ON, StoppedUnknown comes only from UnknownEnd (ON:328-329), and UnknownEnd is given NotWritten only at ON:282 (the first-enrolment delete threw after No) and ON:294 (the put-back threw after No). The other UnknownEnd calls pass Written (ON:269) and MayBeWritten (ON:299). On both NotWritten ends, the device answered No, the key bytes were zeroed (ON:252-255), and the record holds the hash put at ON:240-241 (the new hash alone, or current then new). So the statements "refused", "not kept", "the record still holds its hash, which no key can match" and "until put right" are true. A NotWritten end whose record WAS written back (ON:285 Deleted, ON:297 Restored) is StoppedRefused and prints no owed line (VB:161-180; VT:280 pins `refused` with no second line). No path gives a wrong reassurance. Who can choose the value: no one. `run.Button` is set by ON from the device's answer, and the verb has no route (VB:12-19). A third NotWritten case also reaches ON:294: no rotate, a held record, and an absent button, which gives `Set` with the new hash alone. The text is true there too: it claims nothing about the old record.
2. Scope. The diff touches only VB (+3 -1) and VT (+50 -1). The compare GET main...head gives ahead 1, behind 1, merge base 574930c7, and those TWO files. VB:174-176 is the kit's Rule 1 byte for byte, with the S4 WORDS exact. The ON-unchanged case keeps the old literal. The exit code (WriteUnknown, VB:177), VB:161 and every other VB line are unchanged. No record behaviour changes: ON is not in the diff.
3. Tests and mutant. EK09 has rows `norestore` and `nodelete` (VT:392-433). They pin exit 16, the exact two-line text (VT:415-419, with TwoSlots and Set apart), the single register, and the stored bytes. Mutant mOwedOneLine (NotWritten->Absent): logs/mt-mOwedOneLine.log lines 5-21 show two FAILs, one per row. Each is `Assert.Equal() Failure: Strings differ` at VT(416), the text assertion: expected "...the device refused the new ke...", actual "...the button may hold the new k...". The run was Total 1175, Failed 2, with no time-out and no load error. mb build: 0 Warning(s), 0 Error(s). Undone equal True (mutants.out). Red-first (STATUS Step 2) failed at the same assertion. JSON sha256 42a88586... matches STATUS. The mutant ran on the pre-rebase tree. The VB/VT blobs eb6957e3/a30ef3c0 at f1702d4a equal those in the diff index line, so the kill stands. Each row can fail on its own end. EK05 `unknown` (VT:278-279) and EK07 (VT:337-338) still pin the old text, and they stayed green under the mutant.
4. Existing cells. EK01-EK08 are byte-unchanged (the only hunks are the EK09 insertion, the DeleteThrows property and the Delete line). DeleteThrows defaults to false, so Delete passes through for every existing user. In VT, only EK07 (VT:330) and EK09 use ThrowingStore. Server suite: 1173 at BASE becomes 1175 (+2, logs base-server/green-server), and 1180 at 574930c7 after PR 258's 5 rows (r3-server.log). The class has 30 cells, Failed 0. No skips.
5. Hosted (GET). The push run 48110617668 (event push, attempt 1, head f1702d4a) is success. Its 4 check runs are linux, windows, rules and secret-scan, all success. Job logs (fetched by `gh api --allow-escape-sequences`):
   - linux: total 5925, failed 0, skipped 4, 0 Warning(s), GUARD clean 48 and 46 (oxpd1).
   - windows: total 5925, failed 0, skipped 21, GUARD clean 49 and 47.
   - rules: Ran 162, floor 162, RULES clean (1172 files).
   - secret-scan: the plant control found 1, the neutral-scan control found 25 of 25, and the git and dir scans found no leaks.
   Main 574930c7's push run 48108269276 shows linux 5923 and windows 5923 (MEASURED by me). 5923 + 2 = 5925 = STATUS. Main's check runs also include 3 CodeQL `Analyze` runs, which the branch push does not run: CodeQL has not run on this head.
6. Repo text. The diff and the commit message have 0 non-ASCII lines (a planted \xc3\xbc counted 1). A grep for B-numbers, X-seat ids, seat, Tuesday/Wednesday/Friday, Kam/Kreiser/Kamil, `@`, ghp_, 40+ hex and 43-char tokens found nothing beyond the commit's Co-Authored-By trailer and the EK09 method name, which is a false 43-char hit. The control `B2854B seat X377` fired 1. The test text is synthetic (constants at VT:24-47). No secret and no real address. The author and committer are the configured identity (kamil.kreiser@datasec.com.au), as the kit requires.
7. PRIOR WORK. It is true. `git grep -P '\bEK09_'` at 574930c7 prints nothing (rc 1), and the control `\bEK08_` prints VT:352. The open PRs GET returns 0 open PRs now, so none touches VB. PR 233 (the earlier VB branch) is closed, merged 2026-12-07T17:22:37Z. The last main commit on VB is 5b4da814 (that PR). Main has since moved to 2371a493 (PR 260, only tests/Datasec.Suite.Onboarding.Tests/PanelKeyEnrolmentTests.cs). That is disjoint from the owned paths.

## TESTED
- The diff, read whole.
- VB, read whole.
- ON 150-340, read.
- VT 1-60, 240-560, read.
- The kit, STATUS and ANSWER-1, read whole.
- The compare, runs, check-runs and job logs, by GET, for the head and for main 574930c7.
- Mutant and red/green logs.
- Non-ASCII and identity greps, with controls.
- PRIOR WORK greps and PR GETs.

## NOT TESTED
- No build or test run by me (the commission forbids it). Local figures are the seat's logs.
- CodeQL on this head (it runs on main/PR only).
- A real secret store's behaviour on a throwing Put/Delete (F3).
- The branch rebased onto 2371a493 (it is behind main by 1, a disjoint file).

## HOW
- The text's truth: each NotWritten UnknownEnd return in ON traced back through K5/K6.
- Scope and existing cells: the hunks.
- Kills: the mutant log's assertion line, mapped to VT:416.
- Hosted totals: from the raw job logs, not from the run conclusion.

GATE B2862-X377: GO WITH FINDINGS
