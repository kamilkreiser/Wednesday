# VERDICT B2833 / seat X359 (BACKLOG 407, cell SJ09), G2 round 1 of 2, read only

No finding is security-shaped. No Blocker, no Major.

Starting facts (re-read by me, not relayed)
- Seat STATUS last line: `READY B2821A-X359: 4be293bbb32952d6a1a83eeb3cc492792535351b` (as expected).
- Head by GET: 4be293bbb32952d6a1a83eeb3cc492792535351b. Main by GET at my read: 36cfa7e3cb2cbde91e35959dae5dc8c9e288d62f (not moved; X366 not landed). Compare main...head: ahead 1, behind 0, base commit = 36cfa7e3 in full, 1 file, tests/Datasec.Suite.Sessions.Tests/SessionSubjectsTests.cs. The diff applies cleanly in my view.

## FOUND
1. Q1 tests-only: YES. `git diff --name-only 36cfa7e3 4be293bb` = the 1 test file; the same diff limited to src is empty; GET compare agrees. Doc comment edit (SJ01 to SJ08 -> SJ09) is the only non-added line. No src change, so the gate stays G2.
2. Q2 what SJ09 asserts (SessionSubjectsTests.cs, added block after SJ08):
   - restore count `new RestoreResult(2, 0, 0, 0)`: asserts both sessions came back, none expired/unreadable/deleted.
   - first handle on serial 1 -> true, Data.User(1): own device answered.
   - first handle on serial 2 -> AssertNone: refused on another device.
   - second handle on serial 2 -> true, Data.User(2): the second device's restored user answered.
   - +24 min (29 after sign-in): first handle still answers User(1); +2 min (31): AssertNone.
   - No SignedOut event; `SessionNames().Count` 2.
   No row asserts less than its name/kit/item 407 say. All of item 407's claims are present.
3. Q3 can each assertion fail (by the code's logic; I ran nothing):
   - first-handle true/User(1): reds if TokenBroker.cs:849 (`_byHandle[...] = state;`) is dropped (FindLocked :628 returns null -> TryGetSubject false :202-207). That is mRestoredNoHandle: reds SJ09 at the first Assert.True. Confirmed by logic.
   - 29 min true / 31 min none: reds if :842-:843 stop carrying the record's last activity. mRestoredActivityNow sets both clocks to now: at +29 from sign-in the restored clock reads 24 min (still true), at +31 it reads 26 min < 30, so IdlePassed (:654-656) stays false and AssertNone at 31 reds. Confirmed by logic. The 29-min true arm also reds if the restored idle came out too short (e.g. activity moved earlier); no seat mutant targets that direction.
   - other-device refusal (AssertNone first/Serial(2)): reds if the device equality at :633 is removed. NO seat mutant covers this arm. It is shared code covered by SJ02 for live sessions; in SJ09 it is a real, failable assertion, but uncovered by the mutants (Info).
   - second device's user: reds if the restored second session were registered under the wrong state/user (:840 SessionUser, :849). No mutant (Info).
   - "reads write nothing": DoesNotContain SignedOut and names == 2 red if a read ended a session or deleted a record. No mutant (Info).
4. Q4 the 29/31 bound: NOT TokenBrokerOptions.cs:15. That line is RestartWindow (10 min, restore gate, :784-785). The idle bound the cell tests is the session's own IdleTimeout passed to SignIn (TokenBroker.cs:74, :840, :655-656) = `Data.Idle` 30 min, a test-side constant at Support.cs:83. The cell's 5 min restart advance sits inside RestartWindow (10 min), as the kit says. 29 and 31 are literals (5+24, +2) hard-coded around Data.Idle; if Data.Idle changed, SJ09 would red (29 or 31 would fall on the wrong side), not pass silently. A product change that fixed the bound at 30 min regardless of the signed-in IdleTimeout would not be caught (Info; the cell uses only the default idle).
5. Q5 no landed test weakened, renamed or deleted: the diff has 27 added lines and 1 changed doc-comment line, nothing else.
6. Q6 literals: added lines checked by grep (control: pattern `Advance` hit 3 added lines); 0 hits for token/secret/key/@/32-hex/B-number/X-number/seat/Kam/Tuesday/Wednesday. Only Data.* synthetic values. Commit message: no names or numbers. Commit author metadata shows "Kam Kreiser" (git metadata, not repository text; earlier main commits show another handle). Info only.
7. Q7 hosted by GET on the head: ci run 48047564577 (push), completed success. Check runs: rules success (id 147412567751), secret-scan success (147412567719), windows success (147412567705), linux success (147412567122). Those four are the only check runs on the head (no PR, so no PR-only checks). Job logs re-read: linux total 5859 failed 0 succeeded 5855 skipped 4, GUARD clean 48 and 46 (oxpd1) files, 0 warnings 0 errors; windows total 5859 failed 0 succeeded 5838 skipped 21, GUARD clean 49 and 47 files; rules: Ran 162 tests, UNIT-TEST FLOOR 162, RULES clean 1169 files; secret-scan: no leaks found x3.
8. Minor (Info): SJ09's two clocks are only tested together. IdlePassed is wall OR monotonic (:655-656) and Advance moves both, so a bug confined to ONE of :842 (wall) or :843 (monotonic, TimestampSpan :853-858) survives SJ09 (the other clock still ends the session at 31 min). Both mutants change the two lines together. Nothing here is wrong; it is not tested by SJ09 (the TestClock offers MoveWall/AdvanceMonotonic for a later cell).
9. Info: BACKLOG item 407 still reads `[ ]` in the diff (the kit says it closes on landing; no BACKLOG edit is in the commit). The item's "control SJ08 on 4" does not match the kit's "1"; irrelevant to the cell.
10. Info: message strings in SJ09 mix `"SJ09: ..."` and `"SJ09 ..."` (AssertNone appends its own colon). Cosmetic.

## TESTED
Q1-Q7 above; the seat's DEVIATIONS D1-D7 read as claims: D1-D7 are process notes with no effect on the diff (D1 census recount, D3 plants off-clone); nothing in them contradicts the diff. Mutant expectations (SJ09 red for both) hold by code logic.

## NOT TESTED
No build, no test run, no mutant run by me (read only, by the commission). The seat's measured mutant results (2 of 2 MATCH, extra reds R01/E08 inside the census) are the seat's, not mine; I confirmed only the logic of why SJ09 reds. Census of 12 restart cells not recounted. Platform behaviour beyond the hosted legs. CodeQL (the seat marked it NOT RUN; no such check run exists on the head).

## HOW
`gh api -X GET` for main, compare, check-runs, runs by head_sha, job logs (GH_CONFIG_DIR by env var only, no credentials folder opened); read-only `git --no-optional-locks show/diff/log/grep` in the b2821a-x359 clone; Read of the kit, drafter report, STATUS, BACKLOG 3207; awk line reads of TokenBroker.cs (180-216, 645-660, 750-865, 616-634), TokenBrokerOptions.cs (8-22), Support.cs (75-95, 186-300), TestClock.cs, SessionSubjectsTests.cs.

GATE B2833-X359: GO WITH FINDINGS
