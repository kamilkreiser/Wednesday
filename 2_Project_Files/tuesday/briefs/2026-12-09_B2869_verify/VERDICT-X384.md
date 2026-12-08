# VERDICT B2869 on X384 (kit B2860A), G1 gate round 1 of 2, head fad13a02ef02791c9440c54195463fac943212f1

Gate: claude-opus-5-5, read only. `CT` = `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs` at fad13a02 (1355 lines); `SV` = `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs` at fad13a02.

## FOUND

- **F1 (Minor, coverage hole; not in the kit's named limits): CT:459-483 (C13), SV:450-467.** Every row that reaches the start-spending code with a value it chooses is in the `default:` of the `ProvesDevice` switch (SV:456-464), and all four mutants sit there too. Posts that fail BEFORE the switch (SV:452-454: a `token` present, an unknown device, a device that does not fit the device-key rule) are covered only by C13 `token` and `unknown-device`. Each of those posts ONCE and checks only `Entra.Starts == 0`, `Phone.Count == 0` and the flow count (CT:475-482). A table spend does not move any of those counts. Product change that leaves every row green: move the start-table take ahead of the token check, or take `"device:" + serial` for any held device in the SV:467 fall-through. A `token=synthetic&` + `Form(0)` post (a correct key plus a token; anyone who knows the key, or replays a panel's form, can send it) would then spend device 0's starts. No C13/C20/C21/C22 row would fail. The kit's own limits (kit line 38: "keyed on anything but shape, start and cookie") do not name the token field or the unheld device. Instrument: read SV:429-505 and CT:459-483, 649-754; mutant JSON rows `scratch/mutants_x384.json` (all four NEW blocks are `default:` arms). Product is correct today (SV:452 rejects before any take). Remedy for a later lane: a C13-style row, or C22 context, that posts `token=...&Form(0)` and `Form(1)` `2 * StartsPerCaller + 1` times, then spends `Form(0)` to 429. A matching mutant would spend inside the `if` at SV:452 for a held device whose token is set.
- **F2 (Info, STATUS overclaim): STATUS "Step 3" last bullet.** It says "every row is killed by a spend the others miss (... malformed/wrong by keyed ...)". As measured, mSpendKeyed reds `malformed-`, `short-` and `wrong-panelkey` together. No mutant separates `malformed-panelkey` from `wrong-panelkey`, so neither has a kill the other misses. F-C as the B2858 gate wrote it (a kill apart from no-, empty-, duplicate-) IS met. The kit's Step 3 sentence "each row must be killable by a spend the others miss" is met only by construction (a 43-char non-base64 spend would red malformed alone): PREDICTED, not MEASURED.
- **F3 (Info): D1 / PRIOR WORK.** Branch `b2820/x358-qr-page-timeout` tip 5d68856f exists on origin with no PR (GET `pulls?head=`: []). Compare main...it: ahead 1, behind 23, touches CT and SV. Compare 5d68856f...a918358 (PR 244 head `b2827/x365-qr-timeout-fix`): diverged, ahead 3 / behind 1. So its commit was NOT carried as-is. Its content (five-minute end, C17-C19) is on main in CT (C17 at CT:584, C18:604, C19:621). The claim "taken into the fix round, landed as PR 244" is RELAYED; this gate confirms only that it is consistent. Not live work on CT: not a STOP. The stale branch is a cleanup item for Tuesday.
- **F4 (Info): one-behind and totals.** Main 9514b96a linux job 147743026552: `total: 5932` x2, `failed: 0`, `skipped: 4` (= 5929 + 3 from PR 264). The landed total should read 5936 (= main's 5932 + 4). Main's windows job was `in_progress` at this gate, so it was not read.

No Blocker, no Major.

## TESTED (MEASURED by this gate)

1. **Diff by GET.** Compare main...fad13a02: merge base 2f709cf7, ahead 1, behind 1, ONE file CT +47 -1. Branch ref = fad13a02, main = 9514b96a, open PRs 0. Compare 2f709cf7...9514b96a: ahead 1, behind 0, only `tests/Datasec.Suite.Teams.Tests/TeamsMessageTests.cs`. The Server test csproj names no Teams path (git grep rc 1); `TeamsMessageTests` appears only in its own file. **The one-behind state changes no outcome of this lane:** 0 shared paths, 0 shared fakes, a separate test project.
2. **Q1 callers.** Every caller of `POST /panel/entry/phone` that a C21/C22 row reaches the take with a wrong key: missing, empty, doubled, short 42, malformed 43, wrong 43. These are posted before a start (C21, C22 other-binder), after a start with no cookie (after-start), with the live binder (after-start-binder), and with a foreign binder (other-binder). Each row then spends `StartsPerCaller - before` real starts and expects 303, then 429 (CT:741-753): a spent table fails at SeeOther. Gap: F1 (token / unheld device). Limits that stay: more than `2 * StartsPerCaller + 1` wrong posts, and a cookie with 2 lines (`BinderOf` SV:646 returns null; no row sends it).
3. **Q2 kit conformance.** CT:23 changes `C01 to C21` -> `C01 to C22` and nothing else on the line. C21 gains `[InlineData("short-panelkey")]` after malformed and the arm `new string('A', 42)` before `_ =>`. The C22 block is after C21's `}`: rows after-start, after-start-binder, other-binder; `wrong` holds the six texts in the kit's order; `before` is 1/1/0 (derived from `binder is null`, which is equal); the cookie lines are as Rule 2. No `src/` change (compare: 1 file). Typed 5/6/7/13 on added lines: 0. Names on changed lines: `C20_` 0, `C13_` 0, `C12_` 0, `PD0<n>_` 0; control `C22_` 1.
4. **ANSWER-1 judged.** Rule 3 keeps `PD01 to PD04` on the changed CT:23 line, so the stamped "no line names `PD0`" could not pass on a correct diff. The withdrawal and its replacement reading ("no cell `PD0<n>_`") keep the clause's intent (no PD cell touched): measured 0. Sound.
5. **Q3 mutants.** I read `logs/mutants-run.out`, `mt-*.log` and `mb-*.log` (each `0 Error(s)`). Each mt Total is 1184. Every FAIL's assertion is `Expected: SeeOther / Actual: TooManyRequests`; time-outs 0.
   - mSpendWrongLength: C21 short; C22 after-start, after-start-binder, other-binder.
   - mSpendKeyed: C20; C21 malformed, short, wrong; C22 all three.
   - mSpendAfterStart: C22 after-start, after-start-binder.
   - mSpendWithBinder: C22 after-start-binder, other-binder.

   4 of 4 MATCH, undone equal True. The JSON sha256 is 18682ff6...d924f, equal to STATUS. The census runs (base 1180, s2 1184, s4 `total: 5933 failed: 0`) read Failed 0.
6. **Q4.** The existing C21 rows' texts and asserts are unchanged; no `Skip`; no other cell's line is touched (the diff hunks are only CT:23, 678, 690, 712-755).
7. **Q5 hosted by GET.** Run 48140117973: push, head fad13a02, attempt 1, success. 4 check runs (linux, windows, rules, secret-scan) all success. Job logs via `gh api --allow-escape-sequences .../actions/jobs/<id>/logs`:
   - linux: `total: 5933` x2, `succeeded: 5929`, `skipped: 4`, `failed: 0`, GUARD 48/46.
   - windows: `total: 5933` x2, `succeeded: 5912`, `skipped: 21`, `failed: 0`, GUARD 49/47.
   - rules: `RULES: clean (1172 files)`.
8. **Q6.** Added and removed lines and the commit message, by pattern (B-number, X-seat id, seat, kam, kreiser, tuesday, wednesday, `@`, `ghp_`, password, URL, IPv4; control fired): 0 hits on the diff. The message's only hit is the standard `Co-Authored-By ... noreply@anthropic.com` trailer. Non-ASCII bytes added 0 (planted `\xc3\xbc` counts 2 bytes), message 0. The author/committer is the configured company address (commit metadata, as the kit requires).
9. **Q7.** F3.

## NOT TESTED

No build, test or mutant run by this gate. I did not open the local logs' stack line numbers (Release output prints none), so the failing line of each mutant is taken from STATUS (CT:665/704/748), not MEASURED. I did not read the secret-scan job log. Main's windows total was not read (in progress). CodeQL on the branch: not run (kit).

## HOW

Read-only git in the seat's clone (`log`, `diff`, `show`, `grep`); `gh api -X GET` with the project's GH_CONFIG_DIR; python3 -I over the diff text copied into the session scratchpad. No fetch, checkout, commit, push, comment or message.

GATE B2869-X384: GO WITH FINDINGS
