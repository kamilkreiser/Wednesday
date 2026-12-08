# VERDICT B2864 G1 gate, round 1: seat X382, kit B2855C, head c681adf59c170f40876f59b871a032e4925425b4

STATUS last line is `READY B2855C-X382: c681adf59c170f40876f59b871a032e4925425b4` (as required).

## FOUND
No Blocker, no Major, no Minor.
- I1 (Info; kit Stamp S1 vs `logs/mt-mLaterEndDropped.log:5,11,17`; instrument: read of the seat's mutant log). The Stamp's PREDICTED "mLaterEndDropped reds `basic-overlap` only" is wrong: MEASURED reds are `overlap`, `self-overlap` and `basic-overlap`, each at `ScrubOrderTests.cs:79`. So `basic-overlap` is not the only row that kills that mutant; what it adds is the Basic-form shape. The kit allowed this, and the seat's own prediction file (STATUS Step 2) was right.
- I2 (Info; `ScrubOrderTests.cs:74,79-81`; instrument: reading plus a python model). In `basic-overlap`, the network value starts with the Basic form's last 4 characters (`MDI=`). Under mLaterEndDropped the output would be `<v>[P]-net-0003</v>`: the value's tail leaks, but `Count(shown, agent)` (:81) is still 0 because the value's head is gone. Only the exact-text assertion at :79 catches it, and it does (log line 17). The exact text is the load-bearing check. Keep it as is: never relax it to count-only.
- I3 (Info; ref name). The branch `b2855c/x382-scrub-touching-basic-rows` contains a B-number and a seat id. It is a ref, not repository text, and the squash-land drops it. No such token is in the diff or the commit message (grep, 0 hits).
- I4 (Info; commission line 6). `gh run view --job ... --log --allow-escape-sequences` fails with "unknown flag" in this gh. The flag works on `gh api -X GET --allow-escape-sequences repos/.../actions/jobs/<id>/logs`, and that is the call used here.

## Answers
(1) Security: yes. Both rows go through the product's own `Oxpd1Soap.Scrub` (:78) with the client's order `Secrets(admin, agent)` (:29-30: the value, its Basic form, the network value). Each row asserts the exact ordinal text (:79) and a count of 0 for each value (:80-81). `touching` expects `x[P][P]z` (:73) and `basic-overlap` expects `<v>[P]</v>` (:74). Neither expected text can pass with a fragment of a value, the Basic form, or the network value's `-net-0003` tail still visible, because the comparison is exact. Python check: Basic is 32 characters ending `MDI=`; the network value sits at offset 31 and occurs once, so the overlap is 4 characters. In `touching` the two runs are [1,18) and [18,40): they touch and do not overlap. The product's join is strict (`Oxpd1Soap.cs` `runs[i].Start < end`), so it emits two placeholders, as the row expects.
(2) Scope: yes. Compare by GET: ahead 1, behind 0, merge base de5f5c8f, one file `ScrubOrderTests.cs`, +5 -0. The 5 lines are Rule 1's field (:19), the two InlineData (:60-61) and the two arms (:73-74), word for word as the kit. No other row, assertion, helper, summary or file changed. `src/` and `ClientTests.cs` are unchanged.
(3) Can fail: yes, both rows, each by an assertion. In `mt-mTouchJoined.log:5` the only [FAIL] is `touching`, at :79 "the scrubbed text is the expected text" (Total 402, Failed 1). In `mt-mLaterEndDropped.log:17`, `basic-overlap` fails at :79 (also `overlap` and `self-overlap`; Total 402, Failed 3). No time-out and no load error.
(4) Existing cells: none changed, skipped or cut off. The diff only adds lines. O01's seven earlier rows, O02 and O03 are byte-identical. A theory row added after `none` changes no other row. Filtered run: 17 total, 0 failed. Whole executable: 402 = 400 + 2.
(5) Hosted: GET finds push run 48123577028 (ci, push, success, attempt 1) on this head. The linux job checks out c681adf5. Four check runs, all success: linux, windows, secret-scan, rules. From the job logs: linux total 5929 (x2), failed 0, succeeded 5925, skipped 4, GUARD clean 48/46. Windows total 5929 (x2), failed 0, succeeded 5908, skipped 21, GUARD clean 49/47. Rules: Ran 162, floor 162, RULES clean (1172 files). 5929 = 5927 + 2 and matches STATUS. main is still de5f5c8f.
(6) Secrets and text: the values (`inner-secret-0002`, `agent-only-secret-0003`, base64 of `admin:` plus that value, `-net-0003`) are plainly synthetic and none looks real. The diff holds no real address, B-number, seat id or name. The commit message's only address is the Co-Authored-By noreply. Non-ASCII bytes in the diff: 0. Gitleaks reach: the hosted secret-scan scanned 568 commits ("no leaks found" x3); its planted controls fired (1, and 25 of 25); "objects of this commit not among them 0"; NEUTRAL-SCAN-REACH "not among the stored objects 0".
(7) PRIOR WORK: true. At de5f5c8f, `git grep` for `"touching"`/`BasicOfInner` under tests prints nothing (rc 1). The control prints 2 lines of SO (:56, :67). Open PRs by GET: 0. PR 104 merged 2026-11-30 as c4dff40f and PR 225 merged 2026-12-07 as bd13ab8 (both as STATUS says).

## TESTED
Diff and compare (GET and local git, read-only). Test file read whole at head. `Oxpd1Soap.cs` Scrub read at head. Python model of the base64 and the overlap offsets. Both mutant logs and the filtered log read. Workflow run, check runs and all four job logs pulled by GET. Open PRs and PRs 104/225 by GET. PRIOR WORK greps at BASE. Non-ASCII and token greps on the diff and the message.

## NOT TESTED
No build or test run by this gate (commission forbids it); the green results above come from the seat's logs plus the hosted logs. Local gitleaks, the census logs (Lab, Onboarding, Server) and the chain logs: not re-read. CodeQL: not run and not read. The mutants were not re-applied.

## HOW
Read-only git verbs in the seat's clone. `gh api -X GET` with the OXPd_2 GH_CONFIG_DIR. Job logs saved to this session's scratchpad. No writes except this file.

GATE B2864-X382: GO WITH FINDINGS
