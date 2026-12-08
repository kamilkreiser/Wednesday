# VERDICT B2842 on X369 (kit B2830C), measured 2026-12-08 23:39 to 23:44

Head c685b64e58c18e433b9d78b0e1165d2fe51cd4b4. Main read at 23:39:10 = 36cfa7e3cb2cbde91e35959dae5dc8c9e288d62f (unmoved). Compare by GET: ahead 1, behind 0, three files modified, +58 -7 (README +1 -1, PrintStub.cs +42 -5, PrintTests.cs +15 -1), as commissioned. STATUS last line is `READY B2830C-X369: c685b64e...`. Security-shaped finding: none.

## FOUND
1. Q1 clean: the only path under src/ is Lab/Commands/Oxpd1/README.md, one sentence. No product code changed; no hand-off to G1.
2. Q2 R07 (PrintTests.cs:131): `Assert.Single(stub.Seen)` is now `Assert.Single(await stub.SeenAfterAsync(1, 30 s, guard.Token))`. It counts on the stub's own record, bounded at 30 s, and the stub signals a semaphore on each record. The bound returns the snapshot and never throws, so a missing request still reds as "not single".
3. Q2 R12 (PrintTests.cs:188-200): the stub records 12 s after reading, past the command's 10 s bound (`--timeout-seconds 10`, Args line 22). It asserts exit Failed, the "failed: ResponseTimedOut" text, and exactly one record after the wait. The name matches the assertion.
4. Q2 can-fail, by logic only: reverting R07 to `stub.Seen` reds it only under delay. R12 reds if the product sends no request, sends two, or stops ending with ResponseTimedOut. mNoWait (the count read without waiting) would red R12, because the record lands about 2 s after the command returns, so `Seen` is empty at return.
5. Minor, PrintTests.cs:197: R12 only WRITES the count at return (WriteLine) and does not assert it is below 1. The "late record" premise rests on the 12 s versus 10 s constants, not on an assertion. Nothing reds if the command ever outlasts 12 s, and R12 would then stay green without testing its shape.
6. Q3 clean: `plantedRecordDelay = default` is the last, optional parameter, and `> TimeSpan.Zero` guards the delay, so default behaviour is unchanged. `PrintStub` is referenced in only two test files across the tree (PrintStub.cs and PrintTests.cs). PrintTests callers at lines 31, 47, 71, 86, 99, 123, 145 and 179 pass two arguments and are unaffected. Line 194 is the only caller that sets the delay.
7. Q4: `Task.Delay(plantedRecordDelay)` is a fixed 12 s with no token, so the stub's handler runs on after the client is gone. That is intended ("not cut short" is in the doc comment) and bounded by the 12 s value. The wait is bounded at 30 s under the 120 s Guard (ProbeTests.cs:13). `Stopwatch` is used for the bound and there are no sleeps. R12 adds about 12 s of wall time, and R07 stays 10 s. Real network is loopback only. The residual flake risk is small: the 30 s bound covers a 12 s record on a loaded runner. Minor: StopAsync on dispose may wait on the in-flight delayed handler (up to 12 s) and it is not measured here.
8. Q5 Minor: the README sentence names a mode changed by hand, a umask without the owner's search bit, and a folder another program puts in the session folder. These are plausible causes of an unreadable run folder, but I did not read the Lab lines it describes, and I did not read gate B2802 F1. The sentence is one unwrapped long line, unlike the wrapped lines around it (a style point only).
9. Q6 clean: the added lines hold no non-ASCII byte (grep -P over the commit's added lines: no match), and no B-number, seat id, name or secret. Rules job: "RULES: clean (1169 files)".
10. Q7: check runs on this head: windows success, linux success, secret-scan success, rules success. The combined status endpoint reads "pending" because no status contexts exist (check runs only). Job logs: linux total 5859, failed 0, succeeded 5855; windows total 5859, failed 0, succeeded 5838. The rest are skipped, consistent with the STATUS total of 5859 and rules 1169.

## TESTED
Diff read whole by GET; main and compare re-read; callers across the tree by GET; the Guard and Args constants; check runs and job-log totals; the BACKLOG 267 text (the fix it asks for is "wait on the stub's own signal", which this is).

## NOT TESTED
No build or test run. The seat's mutants were judged by the code's logic, not run. The Lab product lines behind the README sentence were not read. Gate B2802 F1's text was not read. The clone at `.tools/b2830c-x369/` was not a git repository (git said so), so every read went through GitHub GET.

## HOW
`gh api -X GET` with GH_CONFIG_DIR set as commissioned; raw contents at ref c685b64e; grep with /usr/bin/grep.

GATE B2842-X369: GO WITH FINDINGS
