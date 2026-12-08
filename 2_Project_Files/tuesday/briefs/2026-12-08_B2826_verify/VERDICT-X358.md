# VERDICT B2826-X358: G1 gate (code-only tier), round 1 of 2

Reader: claude-opus-5-5, G1 gate reader, 2026-12-08 about 20:32-20:40 AEDT. Subject: datasecau/OXPd_2 branch `b2820/x358-qr-page-timeout`, head `5d68856f6563d9d5bf8bfd4f391ed6044c38cbdb`, one commit on f0daf636.

STATUS last line check: the last line is `READY B2820-X358: 5d68856f6563d9d5bf8bfd4f391ed6044c38cbdb`, as required (MEASURED, `tail`).

Head and PR 243: they share NO path and NO symbol. By GET, f0daf636...082de15a is ahead 1, with 2 files: `src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs` (a new file) and `tests/Datasec.Suite.Server.Tests/PhoneLinkCellTests.cs`. A grep of the PR 243 diff for `PanelPhoneSignIn|PhoneSignInPage|WaitLife|ReturnLine|MaxPolls|PollInterval|Sweep|HubPaths.(Prompt|Phone)|PhoneSignInView|ExpiresAt` found only `ExpiresAt`, and that is PhoneLink's own property (diff :104, :111, :453). The head's two product files do not name `PhoneLink` (grep, 0). main...head = diverged, ahead 1, behind 1, the 6 owned files (GET). These match Tuesday's GET.

## FOUND

**M-1 (Major): the script's last poll can come before the host's end, and then the ended QR page never learns of the end.**
- Where: `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs:69` (`MaxPolls = (int)(WaitLife / PollInterval)` = 100), `:84-87` (count, then `if (polls > 100) return;`), `:100` (the first `poll()` runs at once). Server end: `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs:95-96` (`waitEnd = now + WaitLife`, taken at the start). Pinned by `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs:165` (`PollInterval * MaxPolls == WaitLife`).
- Instrument: DERIVED from the code by reading.
- The 100 polls run at load+0 s, +3 s, ... +297 s, plus each round's request time ΣL. Poll 101 only returns and loads nothing. The host ends the wait at start+300 s. Call the page's load offset after the start Δ. The last state load reaches the host after the end only if Δ + ΣL ≥ 3 s, which is about 30 ms a round over 99 rounds.
- On a fast panel-to-host link the last state load is answered 404, and after that the script does nothing. The page then keeps showing the address, the code and the QR image of an ended sign-in. There is no return to the start after 10 s, and the inactivity timer is no longer reset. The only end left is the printer's own inactivity time-out (UNMEASURED; it goes to the device home, not `HubPaths.Prompt`). If the panel has no such time-out, the page stays up indefinitely.
- This is the path Q1 asks about ("a page left open forever"). No cell covers it, and the kit's Q3 rationale ("the host's end still ends a re-drawn page at its next state load") assumes the script outlives the host's end.
- Root cause: the kit's own rule 1 (MaxPolls = WaitLife / PollInterval), so the seat built it as written. This is not a seat error, but the ruled behaviour (a 5-minute end, then back to start after 10 s) does not hold on every path.
- Fix for Tuesday to rule on: give the script a margin past the host's end, for example `MaxPolls = WaitLife / PollInterval + 2`, with T01 changed to `PollInterval * (MaxPolls - 1) > WaitLife`. Another option is a final `window.location.href = HubPaths.Phone` at the cap. That is one page load, and the host's end bounds any re-drawn page. Add a cell that pins it.

**m-1 (Minor): the STATUS keeps no per-step WORKING clock for Steps 1 to 7, and Step 8 has no record.**
- Where: `<briefs>/2026-12-08_B2820_X358_STATUS.md` holds exactly one `WORKING:` line (Step 9, 20:30:28). The kit (Step 0) says "Each step ends `WORKING:` and a `date` clock".
- Instrument: MEASURED. I read the file whole. `<lane>/scratch/pub_status.py` writes the body plus ONE last line and replaces the file each time, so earlier step clocks are overwritten by design. `status_src.md` has 0 `WORKING` lines (grep -c).
- Recorded with clocks or log names: Step 0 (19:32-19:33); Step 4 (20:00:09-20:10:55); Step 5 (20:11:19-20:16:27); Step 7 (20:17:16, 20:17:22, 20:29:46, 20:29:50).
- Recorded without any clock: Steps 1, 2, 3 and 6.
- Step 8 (CONTEXT): no line, not even "no checkpoint hit".
- The Step 2 red build IS recorded: s2-hubbuild rc 1, only CS0117 on the 4 new names; s2-srvbuild rc 0; s2-srvred Failed 10.
- The lane's log mtimes agree with the order the STATUS claims (MEASURED `ls -la <lane>/logs`): base-restore 19:35, base-build 19:37, base-server 19:43, s2-hubbuild 19:47, s2-srvred 19:52, s3-build 19:53, s3-server 19:56, pc-* 19:58-19:59, mt-* 20:00-20:10, chain 20:16, hosted 20:29.
- Tuesday's 19:38 observation fits: Step 1's BASE run did not end until 19:43. Intermediate publishes cannot be proven or disproven from the final file. This is a records lapse, not a code risk.

**m-2 (Minor): an unasked edit outside the kit's edit regions.**
- Where: `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs:189`. `private static string FrameScriptTag => "<script ...` became `=>"<script ...`: one space removed, which is a formatting regression.
- Instrument: MEASURED (diff).
- It is not in DEVIATIONS. It is not in rules 1 to 6 or the partition's regions, and held PR 242 touches this same file, so it adds a needless conflict surface.
- Fix: restore the space.

**i-1 (Info): the Server README now says less.**
- Where: `src/Datasec.Suite.Server/README.md:297`. "with no refresh before the code's end (one refresh line at or after it, and no script)" became "with no refresh; the wait ends ...".
- `PhoneSignInPage.RenderWaiting` (:133-135) still draws a 5 s refresh at or after the view's end. That branch is now near-unreachable from the host, because every read runs Sweep first (`PanelPhoneSignIn.cs:142`), but the README no longer names it.
- The two README script lines (Hub :30, Server :305) say "at most 100 times ... five minutes". The real span is 297 s plus latency (see M-1).

**i-2 (Info): reversed arguments.** `PhoneSignInPageTests.cs:199` has `Assert.Equal(HubPaths.Prompt, "/panel/hub/sign-in")`, with expected and actual the wrong way round. It is harmless, because both are constants.

**i-3 (Info): two behaviours that stay within the rule.**
- A grant answered before the view's end stays Done until the page takes it, bounded by `Lifetime` (`PanelPhoneSignIn.cs:35`). A page that reads later than 5:00 still signs in, but that grant was earned inside the window.
- When the host ends the wait, `End()` cancels its polling (`:304`). The device code stays valid at Microsoft until its own `expires_in`, so a user can still approve on the phone and see success there while the printer shows "expired". This is UX only; no grant is taken.

**i-4 (Info): an independent five-minute value.** PR 243 adds its own `PhoneLink.LinkLife` of 5 minutes (pr243 diff :76). It is not tied to `PhoneSignInPage.WaitLife`, and a later wiring of the two flows should pick one value.

**i-5 (Info): DEVIATIONS checked.**
- D-1 is sound and makes C19 stronger. Without `SourcesAsync(rig, 0)`, the first read's Sweep (`:301-305`) could expire the entry before the finish, and mLateGrantHonoured could survive.
- D-2, D-3 and D-5 to D-9 are as stated.
- D-4 (an extra red-first run) is harmless.

## Answers to the commission's questions

**Q1 (end at 5 min, no flicker, return after 10 s).**
- No flicker: `RenderWaiting` is unchanged (`PhoneSignInPage.cs:119-138`). There is no refresh before the view's end, and the script only loads a probe image (`:91-98`), with no page reload until the state answers.
- Polling is bounded: at most 100 image loads, after which the inactivity reset stops, because the count and the cap come before the reset (`:84-91`).
- Ended pages: all three (Declined, Expired, Refused) get `ReturnLine` once before `</head>` (`:153`, `:187`, const `:113`). It points to `/panel/hub/sign-in` (HubPaths.cs:12) after 10 s, which is a GET start page and does not start a new sign-in, so there is no loop.
- Nothing ends early: the host ends at min(code end, start+5:00), inclusive at 5:00 (`PanelPhoneSignIn.cs:96`, `:238`, `:301`).
- Never-ending path: YES, see M-1.

**Q2 (server enforcement).** Yes, on the injected clock.
- `_time` is the `TimeProvider` from DI (ServerHost.cs:107), the same one the device-code sign-in gets.
- The view's end is fixed at the start (`:95-96`).
- Sweep runs on every read (Count :71, Resumes :128, TryLook :142, QrAddress :168, EnsureRoom :205, Start :99). It marks Waiting entries Expired at or after the end and cancels the wait (`:301-305`).
- The wait's finish stores no grant at or after the end, and the grant is disposed at `:251` (`:238-244`).
- No route or parameter moves the end. A second entry POST (Resumes) reuses the same entry and its fixed end. A new start is a new code, under the existing per-device start limit.
- A client cannot keep a code alive past 5 minutes.

**Q3 (CSP and encoding): clean.**
- No CSP change; `Returning` passes `page.ContentSecurityPolicy` through (`:187`).
- No inline script or style was added. The script is still the external `/panel/hub/phone.js`, served from `ScriptBytes` (`PanelPhoneSignIn.cs:413`, `:590`).
- `ReturnLine` is a compile-time constant with a same-origin relative URL and no request value. A meta refresh is not a CSP-governed fetch.
- The integers in the script use InvariantCulture (`:85`, `:96`).
- Static-field order is correct: Script (:76) follows WaitLife, PollInterval and MaxPolls (:63-69).
- The test-side PageScan.All runs on ended pages with the one ReturnLine removed (P04, T03), because `http-equiv` is not on its attribute list. That is by the kit, and T03 pins the line's exact text instead.

**Q4 (cells fail, mutants red the named sets).** Yes, by the code's logic, for all 9:
- mCapLiteral reds T01 (:163-165) and P02 (the "100" literal).
- mResetFirst reds T02 (order) and P02.
- mEndedStays reds P03, P04 and T03 (the ReturnLine count).
- mReturnElsewhere reds T03 (exact text, :198).
- mRefreshBeforeEnd reds P01 and P03, as the kit names. The seat also measured P03.
- mNoWaitLife reds C17 (the 15-minute code still waits at 5:00) and C19 (the late grant is stored as Done).
- mEndExclusive reds C17 and C18 (at exactly 5:00 and 2:00 it still waits).
- mWaitLifeOnly reds C18 (the 120 s code still waits at 2:00, the fake's delay is held).
- mLateGrantHonoured reds C19 (Done is stored, so the page signs in instead of Expired).
- The changed cells (C06, SettledAsync, PhoneEntra.ExpiresIn default 900) keep their meaning.
- C17 to C19 are bounded: a 30 s loop and `CellTimeoutMilliseconds`.
- There is NO cell for the script-span-versus-host-end relation (M-1).

**Q5 (STATUS lapse).** See m-1. Every step has a section. Per-step WORKING clocks are missing for Steps 1-7, Step 8 is absent, and the Step 2 red build is recorded.

**Q6 (scope, secrets, names).**
- Paths: exactly the 6 owned paths, each M (`git diff --name-status --no-renames f0daf636 5d68856f`, MEASURED). No X356 path.
- Inside the owned files, one unasked edit (m-2).
- Secret-shaped literals: none. The diff's added lines were grepped -i for `B2nnn|X3nn|seat|kam|kreiser|tuesday|wednesday|ghp_|xox|AKIA|secret|password|-----BEGIN`: 0 hits. The positive control on a planted line hit 1.
- `StatePngSha` (PanelPhoneSignInCellTests) is the sha256 of a public 1x1 PNG, and `PanelKey` is a pre-existing synthetic value.
- Non-printable bytes in the added lines: 0 (`grep -P`).
- The commit message has no B-number, seat id or name (grep -i, 0 hits). Its author is kamil.kreiser@datasec.com.au, the repo's configured identity. That is a commit identity, not repository text.

**Q7 (hosted proof by GET).**
- Check-runs on 5d68856f: linux, rules, secret-scan and windows, each `completed success` (run 48027871330).
- From the job logs by GET:
  - linux: `total: 5829` x2, `succeeded: 5825`, `skipped: 4`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`.
  - windows: `total: 5829` x2, `succeeded: 5808`, `skipped: 21`, `failed: 0`, `GUARD: clean (49 files)` and `(47 files; edition oxpd1)`.
  - rules: `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1167 files)`.
  - secret-scan: `no leaks found` x3, plus the planted controls (`leaks found: 1`, `leaks found: 25`).
- All of this equals the seat's record. These numbers are on f0daf636's base, not on 082de15a. No PR exists (pulls by head: 0).

## TESTED
- The STATUS last line, read whole.
- The kit, read whole.
- The diff f0daf636..5d68856f, read whole, all 6 files.
- `PanelPhoneSignIn.cs` 1-400 and `PhoneSignInPage.cs` 95-202 at head.
- PageScan.cs 1-80.
- The owned-path list against owned_x358.txt.
- PR 243's path and symbol overlap (compare diff by GET).
- The branch, main, compare, check-runs and job logs by GET.
- The name, secret and non-ASCII greps, with a positive control.
- The lane's log mtimes and `pub_status.py`.

## NOT TESTED
- No build, test run or mutant run (forbidden; mutant reds DERIVED only).
- Whether the M577 follows `content="10;url=..."` and offers `resetUIInactivityTimer` (UNMEASURED).
- The panel's own inactivity time-out length.
- Real Microsoft `expires_in`.
- Real per-poll latency on a printer, which decides M-1's window.
- CodeQL.
- Whether interim STATUS publishes happened between 19:33 and 20:30.
- `HB/README.md` 54-62 (held PR 242 region, the seat's Open item 1).
- The squash over 082de15a was not built.

## HOW
- Read with the Read tool: the commission and the kit.
- Read with `cat`: the STATUS.
- `git -C '<lane>/clone'` read-only verbs only: log, diff, show and grep at 5d68856f and f0daf636, with no fetch, checkout or commit.
- `gh api` GETs only, with GH_CONFIG_DIR set as an env var: branches, commits/main, compare (main...head and f0daf636...082de15a, the latter also as a diff), check-runs, actions/jobs/<id>/logs and pulls?head.
- Fetched logs and the PR 243 diff went to the session scratchpad.
- Nothing under 4_Credentials or 3_Access_Keys was opened.
- The only file written is this one.

GATE B2826-X358: NO GO
