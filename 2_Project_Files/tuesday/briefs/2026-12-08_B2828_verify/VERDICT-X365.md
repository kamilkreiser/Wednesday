# VERDICT B2828-X365: G1 gate (code-only tier), round 2 of 2

Reader: claude-opus-5-5, G1 gate reader, 2026-12-08 about 21:29-21:32 AEDT. Subject: datasecau/OXPd_2 branch `b2827/x365-qr-timeout-fix`, head `a918358931b9ccda531fed9fd69124629028a930`, on main `082de15adaea164801b04425f006cf392159ede9`.

STATUS last line check: `READY B2827-X365: a918358931b9ccda531fed9fd69124629028a930`, as required (MEASURED, `tail -1`).

Re-measured shape (MEASURED):
- Branch by GET = a918358; main by GET = 082de15a; compare main...head = ahead 2, behind 0, the 6 owned files, each `modified`. Pulls by head: 0.
- `git log 082de15a..a918358`: c54aa8ae (one parent 082de15a, X358 re-based), then a918358 (one parent c54aa8ae). Both authored and committed by the repo's configured identity.
- `git diff --quiet 5d68856f c54aa8a -- <the 6 paths>` rc 0: the re-base changed none of X358's content. 5d68856f..c54aa8a differs only in PR 243's two files (main's own).
- The fix commit c54aa8a..a918358 touches 4 files (PhoneSignInPage.cs, Hub README, Server README, PhoneSignInPageTests.cs), 48 added and 16 removed. `PanelPhoneSignIn.cs` and the Server cells keep X358's content, as the kit says.

## Round 1 findings, one by one

- **M-1 (Major) CLOSED.**
  - `HB/PhoneSignInPage.cs:70` declares `PollMargin` = 15 s after `PollInterval` (:67). `:76` is `MaxPolls = (int)Math.Ceiling((WaitLife + PollMargin) / PollInterval)` = ceil(315/3) = 105, with no literal.
  - `:93-96`: the cap block is `if (polls > 105) { window.location.href = '/panel/hub/sign-in'; return; }`, before the reset (:97-99).
  - Pinned by T01 (`HT/PhoneSignInPageTests.cs:165-168`), T04 (:225-243) and P02 (:113-115).
  - See the attack below: no path found that leaves an ended code on screen.
- **m-1 (Minor) CLOSED.**
  - The STATUS holds 20 `WORKING: Step` lines, each with a clock, from Step 0 at 20:49:46 to Step 9 at 21:27:55. Steps 0 to 9 are all present, including Step 8 (twice: the 21:15:33 STOP and 21:27:55).
  - Instrument: grep -c, MEASURED. The seat's D-8 says pub.py refuses a publish that drops a line; I did not read pub.py.
- **m-2 (Minor) CLOSED.**
  - `:198` now reads `FrameScriptTag => "<script ...`, byte-equal to BASE `:166`.
  - `git diff -U0 082de15a a918358 -- HB/PhoneSignInPage.cs | grep -c FrameScriptTag` = 0 (MEASURED).
  - The kit's literal check counted a context line. ANSWER-1 ruled that it counts changed lines only, and D-9 records it. That reading is correct.
- **i-1 (Info) CLOSED.**
  - `HB/README.md:30` and `SV/README.md:305` state 105 polls, five minutes and fifteen seconds, then the start page.
  - `SV/README.md:297` restores "no refresh before the code's end (one refresh line at or after it, and no script)".
  - Only these three lines changed in the READMEs (diff).

## FOUND

**i-1 (Info): doc comments changed beyond the four rulings (the seat's D-1, declared).**
- Where: `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs:59-63` (`WaitLife` summary), `:69` (new `PollMargin` summary), `:72-75` (`MaxPolls`) and `:78-86` (`Script`).
- Instrument: MEASURED (diff).
- The ruling list is closed, so this is recorded. The edits keep the docs true to the code: the old `MaxPolls` summary said "(100)" and would now be false. None of them is in the class summary or `RenderEnded`'s switch.
- PR 242's hunks on this file (by GET, PR 242 head 29b3bcbf) sit at its base's 1-3, 40-56, 126+ and 165+. X358 already edits 58+, so the conflict surface does not grow in kind. No fix needed.

**i-2 (Info): the cap path leaves the binder cookie set.**
- Where: `:94`, against `PanelPhoneSignIn.cs:538` (only an ended page clears `__Host-dsphone`).
- Instrument: DERIVED.
- `GET /panel/hub/sign-in` reads no cookie (`PanelRoutes.cs:834-838`, `ServerHost.cs:209`). The entry is Expired by Sweep at that point, it is dropped at `Lifetime`, and a new start replaces the device's entry and sets a new binder.
- No sign-in is started or resumed, so this is harmless. It is recorded only because the cap path and the ended-page path differ.

**i-3 (Info): a probe that never settles still leaves the page up (pre-existing, unchanged).**
- Where: `:100-107`.
- Instrument: DERIVED.
- A state request that neither loads nor errors fires neither handler, so no further poll and no cap run. Whether the M577's image load ever times out is UNMEASURED. X358 had this too, the kit did not ask for it, and round 1 did not raise it.

**i-4 (Info): an equivalent mutant at these values.**
- Instrument: DERIVED.
- `Math.Ceiling` → truncation gives 105 too, because 315/3 is exact. T01's second relation (:168) still catches a +1 cap. Nothing to fix.

## The attack (MaxPolls = ceil((WaitLife + PollMargin) / PollInterval))

Model: poll k (1-based) runs at load + 3(k-1) s + ΣL, where ΣL is the request time of the earlier rounds and is never negative. Poll 105 is the last state load. Poll 106 is the cap, and it runs only from poll 105's `onerror` (`:104-106`).

The host's end:
- `waitEnd = now + WaitLife` is taken at `PanelPhoneSignIn.cs:95`, after Microsoft's start returned (:91). The view's end is min(code end, waitEnd) (:96).
- Every read runs Sweep. The state read is `QrAddress` (:168), so a Waiting entry at or after the view's end becomes Expired (:301-303).
- The state then answers 200 with the PNG (`StateAsync` :571-580), the probe loads, and the page goes to `HubPaths.Phone`. That draws the Expired end with `ReturnLine`, back to the start after 10 s.

The page is drawn only after the entry POST's 303, so load ≥ start. Poll 105 therefore reaches the host at ≥ start + 312 s, at least 12 s after any end. The paths:
- **Fast link (ΣL ≈ 0).** Poll 105 at ≥ start+312 > start+300. The host answers the image, so the page goes to the end and then the start. Round 1's window (Δ + ΣL < 3 s) is gone, because the last load is no longer before the end.
- **Slow link or a late page (large Δ or ΣL).** This only moves polls later, never earlier. Polls 101-105 all come after the end.
- **Page reloaded mid-wait.** The count restarts at the later load, so it is safe by the same bound. A reload at or after the end draws the Expired end page (Sweep, `PageAsync` :531-539), not a waiting page.
- **Host's end reached between polls.** The next poll (≤ 3 s + L later) sees the image. The script cannot run out of polls before then, because ≥ 12 s of polls remain after start+300.
- **Transport failure on the last poll(s).** `onerror` → cap → `window.location.href = '/panel/hub/sign-in'`. That is the start page, so the page does not stay up. This is the backstop the round-1 fix option asked for.
- **Only remaining non-return:** a probe that never settles (i-3, pre-existing), or a host that cannot be reached for the start load (the browser's own error page, outside the code).

Inactivity timer at the cap: the cap block (`:93-96`) returns before the reset (`:97-99`), so the start load does not reset it. T02 (stop > cap, reset > stop) and T04 (start load and stop before the call) pin this. The start page's frame script does not call it: `git grep resetUIInactivityTimer` in src finds only `PhoneSignInPage.cs:97-98`.

Race with Done: none found.
- JS is single-threaded, and the cap runs only from an `onerror`.
- A Done is stored only before the view's end (`WaitAsync` :235-244, `late` → Expired with the grant cleared). The poll that follows it is at most 3 s + L later, so it sees the image and goes to `HubPaths.Phone` before any cap can run.
- `onload` schedules no further poll, so the cap cannot fire after a successful probe.
- The only way to the cap while Done is held: every poll from the store through poll 105 fails in transport, for ≥ 12 s. The user then lands on the start page, and the grant is dropped at `Lifetime`. No double sign-in and no sign-in past the end.

## Answers to round 1's questions at the new head

**Q1 (end at 5 min, no flicker, return after 10 s).**
- Flicker: none. `RenderWaiting` is unchanged (`:128-147`), with no refresh before the view's end, and the script loads only a probe image.
- Polling is bounded at 105 loads. Past the cap the script makes one start load and stops (`:93-96`).
- Ended pages: all three still get `ReturnLine` once (`:122`, `:162`, `:196`).
- Nothing ends early: the host is unchanged (min(code end, start+5:00), inclusive).
- Never-ending path: none in the code beyond i-3 (pre-existing). M-1 is closed.

**Q2 (server enforcement).** Unchanged from round 1. `PanelPhoneSignIn.cs` is byte-equal to X358's (`git diff --quiet 5d68856f c54aa8a`, and the fix commit does not touch it). The injected TimeProvider, the fixed view end (:95-96), Sweep on every read (:301-305) and no grant at or after the end (:238-244) all stand. A client cannot keep a code alive past 5 minutes.

**Q3 (CSP and encoding): clean.**
- The new line is inside the external script (`/panel/hub/phone.js`, served from `ScriptBytes`), not inline.
- Its URL is the compile-time constant `HubPaths.Prompt`, same-origin and relative, with no request value.
- No CSP change. The integers still use InvariantCulture (`:93`, `:105`).
- Static order is correct: `PollMargin` (:70) comes before `MaxPolls` (:76), which comes before `Script` (:87). A wrong order would make `MaxPolls` 100 and red T01.
- ES5: `PageScan.Es5` is in P02 (:106), and it passed hosted.

**Q4 (cells fail; mutants red the named sets).** Yes, by the code's logic:
- **mCapLiteral re-pinned** (`(int)(WaitLife / PollInterval)` = 100) reds T01 (`:166` `Assert.Equal(105, ...)`, and :167 300 ≥ 315 is false) and P02 (`polls > 105` text). T04 stays green, because it reads the cap from `MaxPolls`, and that is right.
- **mCapStays** (start load removed) reds T04 (`Count(load)` 0 ≠ 1, and the exact cap-block count 0) and P02 (the pinned line). This is exactly the defect "page stays past its last poll".
- T04 also reds these variants: a start load put after `return;` (the exact block count), a cap that goes to `HubPaths.Phone` (`Count(load)` 0), and the load moved after the reset (`call > start`).
- mResetFirst also reds T04 (the seat's D-2, predicted before the run). That is right, because T04 pins the start load before the reset call.
- The other 7 rows are byte-equal to X358's and red their sets (the round 1 analysis holds, because the server and those cells are unchanged).
- The seat's measured run: `MUTANTS: 10 of 10 MATCH, 10 of 10 undone equal` (RELAYED, STATUS Step 4; not re-run here).

**Q5 (STATUS).** Closed (m-1 above). There are 20 clocked WORKING lines, every step is present, and the Step 2 red build is recorded (CS0117 on `PollMargin` only).

**Q6 (scope, secrets, names).**
- Paths: exactly the 6 owned paths, each M (compare by GET; `git diff --name-status`).
- Within the owned files, the only change beyond the rulings is D-1 (i-1).
- The added lines of `082de15a..a918358` were grepped -i for `B2nnn|X3nn|seat|kam|kreiser|tuesday|wednesday|ghp_|xox|AKIA|secret|password|-----BEGIN`: 0. The positive control on a planted line: 1.
- Non-printable-ASCII bytes in the added lines: 0 (LC_ALL=C grep).
- The fix commit message for `B2nnn|X3nn|seat|kam|tuesday`: 0.

**Q7 (hosted proof by GET, head a918358).**
- Check-runs: linux, windows, rules and secret-scan, each `completed success` (run 48037957503).
- From the job logs (GET with `--allow-escape-sequences`):
  - linux: `total: 5858` x2, `succeeded: 5854`, `skipped: 4`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`.
  - windows: `total: 5858` x2, `succeeded: 5837`, `skipped: 21`, `failed: 0`, `GUARD: clean (49 files)` and `(47 files; edition oxpd1)`.
  - rules: `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1169 files)`.
  - secret-scan: `no leaks found` x3, plus the controls `leaks found: 1` and `leaks found: 25`.
- All of this equals the seat's record and the kit's 5851 + 7.

## TESTED
- The commission, round 1's verdict and commission, the kit, X365's STATUS and ANSWER-1, all read whole.
- `git diff 082de15a a918358` (and the fix commit c54aa8a..a918358) read whole.
- At head: `PhoneSignInPage.cs` 55-211, `HubPaths.cs` 1-30, `PhoneSignInPageTests.cs` 95-243, `PanelPhoneSignIn.cs` 25-110, 210-250, 380-400 and 505-590, `PanelRoutes.cs` 828-870, `ServerHost.cs` 200-215, and `HB/README.md` 66-72.
- Re-base equality (`git diff --quiet 5d68856f c54aa8a -- 6 paths`).
- The FrameScriptTag `-U0` count.
- `grep -c WORKING: Step` and the STATUS tail.
- The README line numbers.
- The name, secret and non-ASCII greps, with a positive control.
- Branch, main, compare, check-runs, the four job logs and pulls by GET.
- PR 242's hunk headers on PhoneSignInPage.cs by GET.

## NOT TESTED
- No build, test run or mutant run (forbidden; mutant reds DERIVED, the seat's run RELAYED).
- `pub.py` was not read.
- Whether the M577 runs `window.location.href` from a timer, follows the 10 s meta refresh, or times out a hung image load (UNMEASURED).
- Real per-poll latency on the panel.
- Microsoft's real `expires_in`.
- CodeQL.
- The squash onto main was not built (main has not moved; ahead 2, behind 0).

## HOW
- Read with the Read tool: the commission.
- Read with `cat`: round 1's verdict and commission, the kit, and the STATUS and ANSWER-1.
- `git -C '<lane>/clone'` read-only verbs only (rev-parse, log, diff, show, grep), with no fetch, checkout or commit.
- `gh api` GETs only, with `GH_CONFIG_DIR` set as an env var.
- Job logs went to the session scratchpad.
- Nothing under 4_Credentials or 3_Access_Keys was opened.
- The only file written in the repo or briefs is this one.

GATE B2828-X365: GO WITH FINDINGS
