# VERDICT B2859 round 1, seat X381, head f515da77d25457e87d1ff80497a3462eabf60098 (G2, tests)

STATUS last line is `READY B2855B-X381: f515da77d25457e87d1ff80497a3462eabf60098` (read).

## FOUND
1. MINOR, `tests/Datasec.Suite.Teams.Tests/TeamsMessageTests.cs` M16 rows `delhost`, `c1host` (AddressAt): the two host rows do not pin the product's printable-ASCII rule. Instrument: STATUS Step 3 mHostUnchecked (seat's mutant log hu-test) ran the host unchecked in `TeamsMessages.cs:223` and both host rows stayed green; only M05 `weblead` went red. The host refusal is made by `Uri.TryCreate` (`TeamsMessages.cs:224-226`) first. So a product change that stops IsPrintableAscii reading the host (or stops checking before the first '/') passes every new cell. Disclosed by the seat (FOR RECORDS) and by the kit's own wording ("measure only"); BACKLOG 264 point (2) is met for the end and the path, only "in the host" is covered as a refusal, not as this rule. Not a Blocker/Major: outcome (address refused) is pinned; a platform whose parser takes DEL/U+0085 in a host would turn the rows red, not hide it. Hosted linux and windows are green, so the parse refuses on both.
2. INFO, M16 end rows: only DEL and U+0085 are pinned at the end; other C1 controls at the end (e.g. U+009F) are covered only through M17 (path) and the whole-string loop. A product change special-casing the last character for C1 other than 0x85 would stay green. Contrived; no action required.
3. INFO, drift: main is now `6a2322bf` (one commit after 0439e2ad, `tests/Datasec.Suite.Lab.Tests/Print/PrintTests.cs` only, "#257"); compare is ahead 1, behind 1 (the commission said behind 0 at 03:21). One open PR now, #258 `b2854d/x379-phone-entry-wrong-key-shapes` (other lane, not read for paths). Teams test file untouched on main, so the squash-land is a clean rebase by reading; hosted totals are for the 0439e2ad base (5918), a landing run will read one more or different.

## Answers
(1) PINS 264 (2)? Mostly yes. End: `delend`, `c1end` refused (page 0, item 0, 1 request, exact message by `AssertAddressRule` at TT:~403-420); tilde end taken (posted contentUrl equal). All 32 C1 controls inside the path via M17 with count 32 asserted last. Host: see FOUND 1. Rule read: `TeamsMessages.cs:220-226` cut at ActionDefault, `IsPrintableAscii` at :223, char test `c < '!' || c > '~'` at :241.
(2) Does only what the kit says: compare GET and my own read: 1 file `tests/Datasec.Suite.Teams.Tests/TeamsMessageTests.cs`, +44 -0, M16 Theory (5 rows), M17 Fact, helper `AddressAt` after `AddressWith`, each with a summary; no product file, no lock file, no existing line changed. Commit message names BACKLOG 264 point (2), matches.
(3) CAN FAIL: yes. From logs `mt-mC1Gap.log`: Total 191 Failed 1, the one fail `M17_every_c1_control_inside_the_web_address_sends_no_message`, `Assert.Equal() Failure: Expected (MalformedFileItem,0,0,1) Actual (null,-1,-1,2)` at AssertAddressRule (a value mismatch, not time-out). From `mt-mEndUnchecked.log`: Failed 6 = M16 `delend` and `c1end` (same assertion) + M05 `webnbsp`, `weblf`, `webtab`, `webtrail` (allowed); M16 host and tilde rows green. Mutant `mHostUnchecked`: see FOUND 1.
(4) No existing cell changed: diff has 0 removed lines, hunks sit between M15 and AddressWith and after AddressWith; nothing skipped or reordered; M05/M14/M15 and helpers intact.
(5) HOSTED by GET: run 48100625649 (push, ci, attempt 1) on this head, completed success; jobs linux 147598657924, windows 147598658013, secret-scan 147598658078, rules 147598657436 each completed success, no other run for the sha. Job logs (fetched by `gh api ... /jobs/<id>/logs` with `--allow-escape-sequences`): linux total 5918, failed 0, succeeded 5914, skipped 4, 0 Warning(s) 0 Error(s), GUARD clean 48 and 46 (oxpd1); windows total 5918, failed 0, succeeded 5897, skipped 21, 0 warnings/errors, GUARD clean 49 and 47 (oxpd1); rules job Ran 162, UNIT-TEST FLOOR 162/162, RULES clean 1172 files; secret-scan job green (scan lines present). D12 JUDGED: by GET of the windows job's steps now, 13 steps, 0 with conclusion other than success/skipped (count by jq), job completed success; log size 75161 bytes same as the seat recorded. The first FAIL was stale step records (STATUS says 12 steps then); the later PASS is a read-only re-read, no re-run (run_attempt 1). Accepted.
(6) Secrets and names: non-ASCII bytes in the whole diff 0 (program, planted `\xc3\xbc` control counted 2); C1 characters written as `\u` escapes only; no B-number, seat id, "seat", "tuesday", `ghp_`, "password" in the diff (regex, 0 hits); commit message likewise clean; addresses are `files.example.test`. No real addresses.
(7) PRIOR WORK true: STATUS says M16_/M17_/AddressAt absent at BASE; diff confirms they are new and not duplicated; the three earlier Teams-test branches are merged PRs by STATUS (not re-GOT by me); the one open PR now (#258) is a Phone sign-in lane, not Teams tests by its branch name.

## TESTED
- Re-read of compare, diff, kit, STATUS, ANSWER-1, BACKLOG 264, product rule lines, mutant logs, hosted job logs and steps by GET, diff bytes by program.
## NOT TESTED
- No build or test run by me (commission forbids); the green cells and mutant outcomes are taken from the seat's logs plus the hosted run, not rerun.
- Linux/Windows mutant behaviour of the host rows (only macOS measured; hosted legs ran the green tree).
- PR 258's changed paths (not read).
## HOW
`gh api -X GET` (compare, runs, jobs, job logs), read-only git on the seat's clone, Python for byte and regex counts.

GATE B2859-X381: GO WITH FINDINGS
