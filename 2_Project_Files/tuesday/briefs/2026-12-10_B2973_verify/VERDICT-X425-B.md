# VERDICT X425 B: adversarial reader B2973B (claude-opus-5-5), 2026-12-10

Under review: `datasecau/OXPd_2` branch `b2970a/x424-oxpd-phone-number-match-pick`, commit `6c875114226918204c1744f548674af8e20c0821` (X425) on `daaead9c` (X424). All file:line refs are at 6c875114. I read them with `git --no-optional-locks -C <lane>/clone show 6c875114:<path>` (read verbs only). Short names: `PA` = `src/Datasec.Suite.Panel/PanelAssets.cs`, `PSP` = `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`, `PPS` = `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs`, `PT` = `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`, `MT` = `tests/Datasec.Suite.Server.Tests/PanelPhoneMatchCellTests.cs`, `HF` = `src/Datasec.Suite.Panel/Hub/HubFrame.cs`.

Read whole: the commission, both round-1 verdicts, the kit (stamped), the seat STATUS (last line `READY B2972A-X425: 6c875114...`) and `git show 6c875114` (all 6 files).

## Source checks (MEASURED)
- **Parent.** `rev-list --parents -n1 6c875114` printed `6c875114… daaead9c…` (one parent).
- **Paths of this commit.** `diff --name-status --no-renames daaead9c 6c875114` printed exactly M of PA, `src/Datasec.Suite.Panel/README.md`, PPS, PT, `tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs` and MT. These are the kit's six.
- **Paths of the branch.** Against main `dd17b4cf` the branch shows exactly 10 paths: those 6 plus PSP, `Hub/README.md`, `PanelStyle.cs` and `PanelPhoneSignInCellTests.cs`.
- **Remote state by `gh api -X GET`:**
  - The branch head is 6c875114; main is still dd17b4cf.
  - There are 0 PRs for the head, in any state.
  - Check-runs on 6c875114: secret-scan, linux, rules and windows, all completed with success.
- **Hosted run.** Run 48457305999 is a push run, attempt 1, on headSha 6c875114 and on this branch, with conclusion success.
  - I read the job logs with `gh run view --log`. This gh build rejects `--allow-escape-sequences` ("unknown flag"), so I read the log without it.
  - linux printed `total: 6192` twice and `failed: 0`.
  - windows printed `total: 6192` twice and `failed: 0`.
  - rules printed `UNIT-TEST FLOOR: ran 162, floor 162` and `RULES: clean (1211 files)`.
- **Code scanning.**
  - Open alerts on `refs/heads/b2970a/x424-oxpd-phone-number-match-pick`: 0.
  - Open alerts repo-wide: 0.
  - Analyses on the branch ref: 0. So "0 on the branch" is vacuous until a PR runs CodeQL. This is the same as round 1's A I1 (CARRIED, Info).
- **Script pins (F09), with my own decoder.** I wrote my own Python decoder of the C# literals, not the seat's.
  - At 6c875114 the script decodes to `bytes 802 LF 22 sha256 3ae92cd63ebb1ab066a4695fc6beadb9432249590fee8f46797f054b76a36b5f`.
  - Control at daaead9c: `bytes 402 LF 13 sha256 3e93e3651d856aba8a383f358ce38d885c3ff043f698fa0ac0fa1c95313546dd`.
- **The two test-helper copies.** The `BrowserBody` blocks in PT and MT are 4310 bytes each and equal, checked by program.

## The six required tries
I ran each try against the decoded script, executed under node v26.13.0 (`vm.runInNewContext`) with a fake DOM. The fake DOM builds the match page as `PSP:285`, `PSP:288` and `PSP:370-371` write it: three `ps-pick` POST forms, each holding a hidden `pick` and a `ps-num` button, and a Cancel form holding a `btn ps-sec` button.

How the fake tap works: a tap on a disabled button is not a click. A live button runs `form.onsubmit`, and the body is then built from the hidden inputs that are still enabled. I ran the same harness on daaead9c's script as the control.

These are model runs (MEASURED in the model). Real-browser behaviour is DERIVED, and the M577 was not run.

1. **A second tap on ANOTHER number after a first tap.**
   - 6c875114: tap 18 sends `POST /panel/hub/phone/match [pick=1]`. A tap on 93 is no click, because 93 is disabled. One request is sent, and only Cancel is still enabled.
   - The printer shows POST 1's answer only: 303 to `/panel/apps` with the session (`PPS:822-825`) for the right number, or the Mismatch end for a wrong one.
   - Control at daaead9c: the same taps send 2 POSTs (`pick=1`, then `pick=2`). That is round 1's M1.
   - **M1 is closed** for taps made after the script has run.
2. **A repeat tap on the SAME number.**
   - 6c875114: one POST is sent; the second tap is no click. The printer shows POST 1's answer.
   - This is the same at daaead9c, where the own-form loop at `PA:24-28` already did it. Nothing changed and nothing regressed.
3. **Cancel after a number.** The details are under Minor m1 below.
   - What is sent: `POST …/match [pick=1]`, then `POST /panel/hub/phone/cancel []`.
   - What the printer shows: Cancel's 303 to `/panel/hub/sign-in` (`PPS:722-726`), the hub sign-in prompt.
   - Is the outcome worse than round 1 knew? Yes, in one way.
4. **A double tap fast enough to fire before onsubmit runs.**
   - Taps are separate input tasks. The `onsubmit` handler (`PA:23-39`) runs synchronously inside the first click's dispatch, so the second tap's task starts only after every number is already disabled. In the model, taps 47, 93, 47 send exactly one POST.
   - Two submits cannot race the handler (DERIVED from the single-threaded event loop; the model is sequential by construction).
   - **The real gap is a tap before the script has run at all.** This is Minor m2: in the model, taps 18 and 93 with no script loaded send 2 POSTs.
   - If the clause threw, the submission would still go: an exception in a handler does not cancel the submit, and the own-form loop has already run (DERIVED).
5. **The back/forward cache restoring a page with buttons disabled.**
   - In the model, the state after a tap leaves only Cancel enabled. A tap on 47 is no click; a tap on Cancel sends `POST /panel/hub/phone/cancel` and lands on the prompt.
   - **The user is not stuck.** Cancel stays live, and a fresh visit to the phone page renders fresh, enabled buttons (or a 403 SignInAgain once the binder is cleared).
   - This is the same state BASE's single form left: all three numbers disabled and Cancel live (DERIVED from the BASE markup in round 1's P14 OneForm literal).
   - Every `/panel` answer is `no-store` (`src/Datasec.Suite.Server/Panel/PanelPathGuard.cs:69-71`). WebKit has historically kept HTTPS `no-store` pages out of its page cache, so a restore is unlikely anyway (DERIVED, not measured on the M577).
   - A restored page is stale in any case: the entry was dropped at the first pick, so any number would get `NoEntry` 403.
6. **A page other than the match that now loses a button.** None. I grepped case-insensitively for `ps-num|ps-pick` at 6c875114, outside `tests/` (MEASURED):
   - Hits are only `PSP:285` (`ps-nums` div), `PSP:370-371`, the CSS at `PanelStyle.cs:315-331`, `PA:13`, `PA:29` and `PA:33`, and `src/Datasec.Suite.Panel/README.md:69`.
   - Every `<form` line in `src/*.cs` was listed: 21 lines in 16 files. Only `PSP:370` carries `ps-pick`. The only other classed form is `PhoneLinkPage.cs:123` (`ph-act`). `OptionLayout.cs:159`'s variable button class is called only with `btn btn-p`, `btn` or `btn sw-on` (read at lines 152 and 169).
   - So the clause's trigger, a sent `ps-pick` form, exists on the match page only, and no other page can lose a button.

**Token matching (MEASURED in the model).**
- Forms that must NOT fire, and did not:
  - `ps-picker`, `ps-nums`, `xps-pick`, `ps-pick-x` and `PS-PICK`.
- Forms that fire, as they should: `x ps-pick` and `  ps-pick  `.
- Buttons NOT disabled: `ps-nums`, `ps-numx` and `is-ps-num`.
- Buttons disabled: `x ps-num is-pressed` and `btn ps-num` (this second one only when the form is a `ps-pick`).
- A tab as the separator (`ps-pick\tx`, `x\tps-num`) does NOT match. That is Info i2.

**ES5 (MEASURED).**
- A scan of the decoded script for `let`, `const`, `=>`, `class`, backtick, `...`, `async`, `await` and `of` found 0 hits. The script parses as a script.
- The clause uses only `var`, `for`, `if`, `indexOf`, `getElementsByTagName`, `className` and `disabled`. A `var` inside an `if` block is legal ES5 (function scope).
- The control at daaead9c also finds 0 hits. R02's ES5 scan was green in the hosted run (in the job total).

**The aborted redeem (`PPS:702` awaits with `context.RequestAborted`; `PPS:704` catches `EntraException` only): the commit REDUCES its reachability but does not remove it (DERIVED; the in-page triggers are MEASURED in the model).**
- At daaead9c, after a number, three in-page taps could replace POST 1's navigation during the redeem: the two other numbers and Cancel.
- At 6c875114 only Cancel can, plus the pre-script window (m2) and anything outside the page, such as the device's Home key or an app timeout (not measured).
- So the Q1 (a) FOR RECORDS item still stands, and Cancel is now its main in-page trigger. That ties Q1 to Q3.

## Findings

### Blocker
None.

### Major
None. Round 1's M1 is **closed** for every tap made after the script has run (try 1). The leftover window before the script runs is m2. It is pre-existing and does not block.

### Minor
- **m1. Cancel after a number: the outcome is worse than the record says (DERIVED; code MEASURED). CARRIED: it is present at BASE and at daaead9c alike, and this commit does not make it worse. It does not block the retest; ticket it.**
  - Code: `PSP:288` gives Cancel its own form. The clause (`PA:29-37`) disables only `ps-num` buttons, so Cancel stays live after a number (this is P15's `["Cancel"]`).
  - What the kit and STATUS record (FOR RECORDS (i)): Cancel's "303 can replace the match's answer".
  - What actually follows a Cancel tapped while POST 1 redeems:
    - `CancelAsync` calls `phone.Cancel(binder)` (`PPS:722`). The entry is already gone, because TryPick dropped it at `PPS:681`, so the call undoes nothing.
    - Either the browser aborts POST 1, and the redeem hits the Q1 path: an uncaught `OperationCanceledException`, the code spent and no session.
    - Or POST 1 completes: `OpenAsync` signs the user into the broker and opens a panel session (`PPS:797` and `PPS:813`), and sends `Set-Cookie` with the panel session (`PPS:825`).
  - The worse case: the person tapped Cancel and sees the sign-in prompt, yet a signed-in session exists.
    - The session is idle-bounded at 3 minutes (`src/Datasec.Suite.Server/Panel/PanelSessions.cs:30`).
    - If POST 1's headers were processed before the navigation was cancelled, the printer's browser holds the session cookie behind a screen that says "not signed in".
    - Mitigations: hub pages hold no link to the apps (`HF:7-9`), and the entry sets its own session cookie (`PanelRoutes.cs:136`). Exposure is therefore limited to someone who goes to `/panel/apps` within the idle window. That was not measured.
  - Odds: before X425 a stray tap was more likely to land on a neighbour number 40 px away. Now the only live target is the footer's Cancel, so an accidental trigger is less likely, and a deliberate Cancel is the user's intent.
  - Fix options for a ticket: kit Q3 (b), where the clause disables Cancel too; or make `CancelAsync` aware of a redeem in flight; together with Q1 (b), the `UniversalPrintRoutes.cs:97`-style `when (context.RequestAborted.IsCancellationRequested)` catch.
- **m2. A tap before the panel script has run is unguarded (DERIVED; code MEASURED). NEW to this gate's record, though it is pre-existing and not introduced by X425. It does not block; ticket it.**
  - `HF:43` loads the script as an external `<script src="/panel/assets/panel.js">` after all content. Every `/panel` answer is `no-store` (`PanelPathGuard.cs:69-71`), so the script is fetched again on each page load.
  - Until it has run, no form has `onsubmit`. The model shows two taps then send two POSTs (try 4), which is the M1 sequence.
  - The window is one same-host GET after the numbers are painted. That is short, but nonzero.
  - This is a property of every panel page, and BASE had it too.
  - Possible fixes: an inline script (CSP permitting), or rendering the numbers disabled and enabling them from the script. The second is a design change, not this round's.
- **m3. Long doc lines (MEASURED, CARRIED from round-1 B m3).** `PPS:483` now runs past the file's wrap width (`… one POST form per number, Cancel) and sets no cookie; Declined, Expired and Mismatch`), and `PA:14` is a short orphan line ("…It is written as ordinary string literals, one per"). This is style only.

### Info
- **i1 (MEASURED, NEW).** The test model's `BrowserDisabled` (`PT:741`, `MT:593`), `\sdisabled(?=[\s=/>]|$)`, also matches inside a quoted value: `class="a disabled b"` returns True. The control: `class="btn disabled"` returns False.
  - For `BrowserBody` the error is on the safe side: the model drops a field, so a test goes red.
  - For `EnabledAfter` (`PT:799-811`) it is on the unsafe side: a live button whose class holds a `disabled` token would be counted as disabled, so P15 could pass falsely.
  - No markup today has such a token, so this is theoretical.
- **i2 (MEASURED).** The clause splits class tokens on spaces only (`PA:29`, `PA:33`), and so does the test model (`PT:810`, `Split(' ')`). The two agree, but neither matches a tab or newline separator as HTML does. The only emitter (`PSP:370-371`) writes single-token literals, so there is no effect today.
- **i3 (MEASURED, CARRIED from round-1 A m2, partly closed).** The P14 premise now pins the clause's exact text (`PT:621`, `Count(Script, PickClause) == 1`) and `'input'` == 0. Even so, no CI cell executes the JS: P15 models the clause in C#. The seat's SCRIPT RUN and my node runs are scratch checks only.
- **i4 (MEASURED) Round-1 Minors, as this reader sees them.**
  - B m1 is closed (`PPS:483`).
  - B m2 is closed (`PT:741`/`MT:593`, and the `!disabled` check in `BrowserBody`).
  - A m1 is closed (the method branch at the end of `BrowserBody`; the four Planted controls in P14).
  - A m2 is closed for the premise (see i3).
  - B m3 is carried (see m3).
- **i5 (DERIVED).** Cancel first, then a fast tap on a number, sends both POSTs, because Cancel's form is not a `ps-pick`. This was MEASURED in the model and is the same at daaead9c. It is user-driven, and the end is a 403 or a sign-in. It is not a regression.

## FOUND / TESTED / HOW
- **FOUND:** 0 Blocker and 0 Major.
  - Round 1's M1 is closed after the script has run.
  - m1 (CARRIED, Cancel during the redeem can leave a signed-in session behind the prompt; worse than the record says).
  - m2 (NEW to the record, pre-existing: the window before the script runs is unguarded).
  - m3 (CARRIED, style).
  - Info i1 to i5.
- **TESTED:**
  - The six required tries, the token cases and ES5, each on 6c875114's decoded script with daaead9c's as the control.
  - F09's pins, by my own decoder.
  - The commit's and the branch's path sets, the parent, the remote heads, the PR count, the check-runs, the hosted job logs (6192 / 0 / RULES 1211), and the code-scanning alerts and analyses.
  - The census of `ps-num`/`ps-pick` and every `<form` line.
  - `BrowserBody` byte equality.
  - The Cancel and redeem server paths (`PPS:660-728`, `PPS:788-826`).
- **NOT TESTED:**
  - A real browser and the M577's WebKit: click on a disabled button, back-cache policy, navigation cancel and Set-Cookie timing. All are DERIVED.
  - Whether the device aborts POST 1 at the network layer.
  - Any local build or test run (I relied on the hosted logs).
  - The seat's mutants (RELAYED from STATUS).
  - CodeQL.
- **HOW:**
  - Read-only git (`--no-optional-locks`) in the seat's clone.
  - `gh api -X GET` and `gh run view --log` with the project's `GH_CONFIG_DIR`.
  - Scratch in `/private/tmp/claude-501/s/719174067338/scratchpad/b2973b/`: `dec.py` (sha256 dadf2f4f…8e99) and `harness.js` (sha256 8e54651c…41a0). Its output is in `out_new.txt` there.
  - Nothing was written under `!CODING`.

VERDICT B2973B: GO
