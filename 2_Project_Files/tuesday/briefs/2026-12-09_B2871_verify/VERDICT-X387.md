# VERDICT B2871 X387 (G2 docs, round 1 of 2) head 2cffc5af6a19b47c61d7aa04d32249353a8cee4a

STATUS last line is `READY B2867B-X387: 2cffc5af6a19b47c61d7aa04d32249353a8cee4a` (as required).

## FOUND
- F1 (Minor, src/Datasec.Suite.Onboarding/README.md:118 vs Oxpd1PanelKeyEnrolment.cs:249-296,328 and PanelSignIn.cs:307): the new NotWritten sentence is literally TRUE on both ends ("the new key's hash in the record is one no key can match": the key was zeroed at :254 and the device refused it). But on a rotation the record is TwoSlots (current then new), ProvesDevice compares the key against EVERY slot, so the CURRENT slot's key still proves the device there. The line is silent on that and a reader can infer nothing proves the device. Not false; Q3(a) of the kit chose silence. Suggest adding a clause (or a later change) that on a rotation the current slot's key still proves it.
- F2 (Minor, README.md:118 last sentence, pre-existing wording newly extended to the Yes-write throw per Q2a): "the device may hold either key, so both prove it" is overstated in two cases. (a) after a Yes whose record write throws (PK:269) the device holds the new key, not either; (b) with no rotation the record holds the new hash only (RecordState Set, PK:328), so the old key does not prove it. True only for a rotation (TwoSlots) after Unknown or a register throw. The verb's own text (EV:176) says the same, so it is consistent, not new; flagged for the record.
- No Blocker, no Major.

## Answers to the six questions
1. Clauses checked at the head: No arm :273; Delete throw :282 and Put-back throw :294 both `UnknownEnd(NotWritten, current)`; UnknownEnd :328 gives StoppedUnknown, Set or TwoSlots; register :249 throw = Unknown; zeroing :254; Yes-write throw :269 `UnknownEnd(Written, current)`; EV:174-176 prints the NotWritten owed text. Every clause true; see F1 and F2 for omissions and overstatement.
2. Diff is line 118 only: 1 file, +1 -1 by compare GET and by `git diff -U0` (4 lines counted with headers = 2 headers + 1 + 1); 170 lines, 0 bytes above 127, 0 CR, 170 LF. K5 (117) and K7 (119) not in the diff. New phrases are the verb's own words or the code's names (NotWritten, StoppedUnknown, StoppedRefused). OK.
3. No test, rule, build or csproj reads the Onboarding README (git grep over tests, build, src csproj/props/targets, .github: only test_repo_rules.py:65,232 which build their own files, and C# comments that cite it). OK.
4. Hosted by GET: push run 48149356787 success; check runs linux 147771955159, windows 147771956160, rules 147771955641, secret-scan 147771955633 all success. From job logs: linux and windows `total: 5936` (twice each), GUARD clean 48 and 49 files; rules `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1172 files)`. Compare: ahead 1, behind 0, merge base 73d3dd68, one file +1 -1. No open PR. Matches expected.
5. No email, address, IP, key or hash value, B-number, seat id (X3xx) or name in README line 118. Commit message has no B-number, seat id or name; its trailer is the Claude co-author line only (author is the configured Datasec identity).
6. PRIOR WORK section in STATUS present and consistent with what I could check (no open PR; no branch of this line). Not re-run: the 7 historic RM-touching branches' merge states.

## TESTED
Re-read compare, diff, commit message, README bytes, code at PK:225-340, EV:160-185, PanelSignIn.cs:270-317, check runs, job logs, open PRs, readers of the README.

## NOT TESTED
Build/tests (none run; read only); CodeQL; STATUS claims about gitleaks, words.py and plants (not reproduced); the 7 historic branches.

## HOW
Read-only: git read verbs in the seat clone, `gh api -X GET` with the OXPd_2 gh config, `--allow-escape-sequences` for job logs.

GATE B2871-X387: GO WITH FINDINGS
