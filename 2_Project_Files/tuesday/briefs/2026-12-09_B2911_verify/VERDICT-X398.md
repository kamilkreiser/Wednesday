# VERDICT B2911 G1 gate, round 1: seat X398 (kit B2891A), head 4fdae5bdee7bf0268a0284ab42f62b626d368615

Reader: G1 gate (Opus), read only. Before writing, the verdict folder was empty (`ls -la`: total 0).
Instruments: read-only `git show/diff/log/grep` in the seat's clone (HEAD = 4fdae5bd, branch b2891a/x398-phone-link-routes, parent 23369c11 = main); `gh api -X GET` with the project's GH_CONFIG_DIR (runs, jobs, job logs with `--allow-escape-sequences`); `grep`/`cat` of the lane's `logs/`. Read whole: the commission, the kit including its Stamp, the stamp prep B2897, the STATUS, the full diff (all six files), `PhoneLink.cs` at head (identical to main; not in the diff), `EntraSignIn.cs` 55-135, PhoneRig's start in `ST/PanelPhoneSignInCellTests.cs`.

## FOUND

- **F1 (Minor, security / logic; `SV/Oxpd1/PhoneLinkRoutes.cs:136-139` with `SV/Oxpd1/PhoneLink.cs:244-246`; reasoned from the code, no cell, nothing run).** Two callbacks race on one state. `TryHold` returns the link's current state without checking the key when the link is no longer Away (`PhoneLink.cs:244-246`). The route then shows the number whenever the result is `Matching` (`PhoneLinkRoutes.cs:139`). So two callbacks with the same state that both pass `FindAway` before either reaches `TryHold` can BOTH get 200 with the number: the second needs no key or a wrong one. The window is the gap between `FindAway` (PanelSignIn.cs:344) and `TryHold`, and the caller must hold the state, so the risk is low. The route does what Rule 7 says ("Matching and `link.Number` >= 10: 200"), so the gap is in the kit's wording, not a seat deviation. Fixing it needs a change to `PhoneLink.cs`, which this lane does not own (for example, TryHold reports whether THIS call made the move to Matching). Carry it to S4 with a cell.
- **F2 (Minor, test gap; `SV/Oxpd1/PanelPhoneSignIn.cs:191-199`, `ST/PhoneLinkRouteCellTests.cs:92-94, 221-227`).** Rule 5 says `begin` is NOT called for Ended or Full. The code is right today: both return before `begin()`. No cell pins it, though. `Entra.Starts` counts device-code POSTs only, and PL02's POST rows and PL05's 17th POST check only the page. A regression that called `Begin` before the checks would be invisible to the census. It would also be serious: anyone could POST `/p/<any 22 characters>` and fill Entra's 64 pending sign-ins, which locks out every sign-in, the agent's included. Suggested cell for a later lane: 64 or more POSTs of unknown links, then the agent's or panel's start still succeeds.
- **F3 (Minor, documentation honesty about the F6 LIMIT; `SV/README.md` phone section around new line :319-320, the commit body, the class summary at `PhoneLinkRoutes.cs:9-39`).** The cross-site POST gap is stated honestly and in full in STATUS (SECURITY, LIMITS, first bullet), which is all the kit's S1 asked for ("into STATUS's SECURITY"). Repository text says nothing about it. The README says "A link holder ... can spend it first; the link page warns of it, and the printer's pick of the number stays the check" but not that a POST from another site's page skips that warning. The commit body and the code comments do not mention it either. Per the commission this is not a NO GO. The X399 lane (or this lane's round 2, if Tuesday wants it) should add the LIMIT to the README's Limits until the refusal lands.
- **F4 (Nit, STATUS wording; STATUS FOR RECORDS "Lock order").** STATUS says "PanelPhoneSignIn's lock, then a link's lock, then EntraSignIn's lock". In the code the link lock and the EntraSignIn lock are never held together. The nestings that do occur are PPS then link (Count/IsLive/TrySpend/HoldsState/End/SignInState, each released before the next) and PPS then Entra (`begin()` at PanelPhoneSignIn.cs:198, `_cancel` at :202 and :303). The callback path calls `signIn.Cancel` with no PPS lock held (PhoneLinkRoutes.cs:146). EntraSignIn calls nothing back (EntraSignIn.cs:64-130, in-memory only), and PhoneLink never references PPS. **No path takes them in reverse: the claim holds in substance.**
- **F5 (Nit, cell strength; `ST/PhoneLinkRouteCellTests.cs:83, 418-419`).** PL01's `Entra.Starts == 0` is vacuous: it counts device-code POSTs only, and the kit asks for it (correction 10). PL10's control "lines not empty" can be met by start-up lines alone. The kit specified both, and the real control is PL10's 200 and Matching at :413/:417.

No Blocker. No Major.

## TESTED (with how)

1. **Rules and OWNED PATHS.** `git diff --name-status --no-renames 23369c11 4fdae5bd` lists exactly the six owned paths (A PhoneLinkRoutes.cs, M PanelPhoneSignIn.cs, M PanelSignIn.cs, M ServerHost.cs, M SV/README.md, A ST/PhoneLinkRouteCellTests.cs). `PhoneLink.cs`, HB and `ST/PanelPhoneSignInCellTests.cs` are untouched.
   - Rule 1: PPS ctor `(TimeProvider time, Action<string>? cancel = null)`; ServerHost:106 passes `state => services.GetRequiredService<EntraSignIn>().Cancel(state)`.
   - Rule 2: one helper `EndOf` (PPS:298-305) at replace :92, page's end :131 and Sweep :316. Dispose :242 calls `entry.End()` and cancels nothing.
   - Rule 3: `MaxSpent = 16`, counted Away or Matching under the lock (:191).
   - Rules 4, 5, 6: as written. Rule 5's order is Ended before begin, Full before begin, `begin()` with exceptions out, and on a failed TrySpend `_cancel(begun.State)` then Ended.
   - Rule 7: cookie name and attributes invariant (:46-50). HTTPS 403 with no body on all three entries. no-referrer. Pages by `PanelRoutes.RenderAsync`. Statuses 200/404/503/302/200/403 (Q2 a). Callback: one Cookie line with one pair, `ContainsKey("error")`, exactly one code, key cleared Max-Age=0 on every HTTPS answer. No CompleteAsync, Graph or broker.
   - Rule 8: dispatch at PanelSignIn.cs:344 after the panel branch; GET and POST mapped at ServerHost:214-215.
   - Rule 9: each anchor counted once in its file (`grep -c -F`: B1 1, B2 1, B3 1, A1 1, A2 1, A3 1).
   - Rule 10: `grep -c -i devicecode` gives PPS 0 and ServerHost 0; control 586ff295 ServerHost gives 2.
   - Rule 11: README hunks only in the phone section (@@305) and Limits (@@811, @@828).
   - Beyond the Rules, all allowed or harmless: `IsHostRefusal` made internal (correction 8); `Sweep()` in FindLive, FindAway and Spend (D6, same as FindLink); the callback re-checks HTTPS; comment-only change to PanelSignIn's class summary (D3).
2. **Security.**
   - GET and POST `/p/{link}` (anyone): `IsLink`, then `PhoneLink.Find` compares in fixed time over at most 32 entries. Every non-live reason gives one 404 page. GET spends nothing.
   - Spending twice: Spend runs under the PPS lock, TrySpend only from Linked. A second POST is 404 (PL03). Two concurrent POSTs are serialized by the lock.
   - Replay after End: End moves the link to Refused, so it is not live and HoldsState is false.
   - Binding to another panel session: the link and its state belong to one entry, and the callback never touches PanelSessions (PL07 checks PanelSessions 0).
   - Callback state and code: matched only to an Away link, fixed time, no early exit (PPS FindAway). The key is compared in fixed time (PhoneLink.cs:249). Apart from F1, a wrong or absent key ends the link and cancels.
   - Cookie parse: a `__Host-dsphone=` binder cannot pass as the key (prefix includes `key=`).
   - Values in output: no link, key, state or code in any page view (RenderLink takes names and the authorize URI; RenderNumber takes the number and a name), exception text (only ArgumentNull parameter names), or ToString (PPS "PanelPhoneSignIn", PhoneLink "[phone link]", the test record "Spent"). Headers carry the state only in the 302's Location and the key only in its Set-Cookie (correction 4).
   - Open redirect: none. The 302 target is `start.Address.AbsoluteUri`, built by EntraSignIn from its settings, and no return URL is read from the request.
   - Logs: request lines are filtered off in ServerHost and PhoneRig runs `Logging:LogLevel:Default=Trace` (PL10). The README Limits name the provider-scoped rule that would write `/p/<link>`.
3. **Lock order:** every path checked (Start, TryLook, Sweep, FindLive, Spend including begin and the race cancel, FindAway, Dispose, and the callback's TryHold and Cancel outside PPS). See F4: nothing runs in reverse.
4. **Mutants** (`logs/mutants.out`, `logs/mb-*.log`, `logs/mt-*.log`):
   - All six builds print 0 Warning(s) and 0 Error(s). Each run reaches `Total: 1212`.
   - Each red is an `Assert.*() Failure` with Expected/Actual, never a time-out or a load error.
   - mEndedShown: PL02 get spent/expired, NotFound vs OK.
   - mSpentBound: PL05, 503 vs Found.
   - mNoCancel: PL06, Assert.False got True.
   - mSpendNoKey: PL03 Matches, PL07 Matching vs Refused, PL08 error row Declined vs Refused, PL09 phone-after-matching OK vs Forbidden, PL10 OK vs Forbidden.
   - mNotFinishedKept: PL08, all 7 rows Assert.False got True.
   - mPhoneBranchOff: PL07, PL08 (7 rows), PL09 and PL10 with 400 vs the expected 403, 200 or Matching.
   - Result: `MUTANTS: 6 of 6 MATCH, 6 of 6 undone equal`. Red sets equal the kit's expected sets, with no red outside the class.
5. **Cells:** none passes for the wrong reason that I found (PL06 and PL08 assert `Cancel` false, and PL06 and PL07 have the true controls). PL09's third row asserts the first callback's 200, RenderNumber bytes and Matching, then the 400 (correction 3). Shape matches correction 5: 4 Theories with 8/2/7/3 rows plus 6 Facts = 26. No existing cell changed: `git diff --stat -- tests` shows one new file. `PanelSignInRoutes.CallbackAsync` has one caller, the method group at ServerHost:204, and DI resolves the new singleton parameter (hosted green).
6. **Hosted** by GET: run 48230368224 (ci, push, head 4fdae5bd, attempt 1, success). Jobs linux, windows, secret-scan and rules all success, attempt 1. Linux log: `total: 5981` x2, `failed: 0`, GUARD clean 48 / 46 oxpd1. Windows log: `total: 5981` x2, `failed: 0`, GUARD clean 49 / 47 oxpd1. Rules: `Ran 162 tests`, `RULES: clean (1174 files)`. All as expected.
7. **Repository text:** non-ASCII in added lines 0 (`grep -P '[^\x00-\x7F]'` on `+` lines; commit body 0). No B-number, seat id, Tuesday/Wednesday or owner name in added lines or the commit body (`grep -i -E`). Every value is SYNTHETIC. No secret.
8. **Stale text:** `HB/README.md:39` and `:51` at head both still read "not served yet". The commit body does NOT name them (its only "not served yet" is about the printer's pick). STATUS's FOR RECORDS records them for the next HB lane.

## NOT TESTED

- No build, test or mutant re-run by me: logs and hosted job logs were read, not reproduced.
- CodeQL: runs on the PR later, per the commission.
- F1's race: reasoned from the code, not exercised.
- Kestrel's handling of HTTP/2 split cookie headers: UNMEASURED, a LIMIT in STATUS.
- The `keep/pre-*` mutant copies were not diffed against the applied text. I relied on the sha256 lines in `mutants.out` and the matching red sets.

## HOW

The diff was re-derived independently (6 files, +917 -21; matches Tuesday's compare). Every Rule and anchor was checked against the head blobs with file:line. The security questions were reasoned path by path against head PPS, PhoneLinkRoutes, PanelSignIn, PhoneLink and EntraSignIn. Mutant and hosted claims were checked against the raw logs and GET job logs, not against STATUS.

GATE B2911-X398: GO WITH FINDINGS
