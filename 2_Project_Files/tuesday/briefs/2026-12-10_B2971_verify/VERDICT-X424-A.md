# VERDICT X424-A (B2971A, whole-lane reader, claude-opus-5-5), 2026-12-10

Under review: `datasecau/OXPd_2` branch `b2970a/x424-oxpd-phone-number-match-pick`, commit `daaead9c3c4372a07c60998757244ad7dc7210c9`. Read whole: commission B2971, kit B2970A (stamped), seat STATUS, `git show daaead9c` (all six files). Paths below are at daaead9c unless said. PSP = `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`, PST = `src/Datasec.Suite.Panel/PanelStyle.cs`, HR = `src/Datasec.Suite.Panel/Hub/README.md`, PA = `src/Datasec.Suite.Panel/PanelAssets.cs`, PT = `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`, MT = `tests/Datasec.Suite.Server.Tests/PanelPhoneMatchCellTests.cs`, CT = `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs`.

## Verified at source (MEASURED)
- One commit, one parent: `git log` in the lane clone: daaead9c parent dd17b4cf only; dd17b4cf = main by `gh api .../commits/main` (still not moved). Remote ref `heads/b2970a/x424-oxpd-phone-number-match-pick` = daaead9c. PRs for the head (any state): 0.
- Owned paths: `git diff --name-status --no-renames dd17b4cf daaead9c` = exactly M PSP, M HR, M PST, M PT, M MT, M CT (the kit's six). PA not touched. numstat PSP 8 7, HR 2 2, PST 1 0 (= kit PREDICTED); PT 102 12, MT 103 1, CT 5 4.
- Hosted run 48450368175: push event, head daaead9c, attempt 1, conclusion success; jobs secret-scan, linux, windows, rules all success attempt 1. Job logs (`gh run view --log`; this gh build has no `--allow-escape-sequences` flag, the plain `--log` gave the lines): linux `total: 6189` x2, `failed: 0`, `succeeded: 6185`, 0 Warning(s) 0 Error(s); windows `total: 6189` x2, `failed: 0`, `succeeded: 6168`; rules `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1211 files)`; secret-scan `no leaks found` x3.
- Code scanning: open alerts with ref = the branch: 0; open alerts repo-wide: 0. See Info I1 (the branch has no analysis).

## Product change vs the kit's frozen lines (MEASURED, diff read whole)
- PSP:285 is the frozen line exactly (`<div class="ps-nums">` + three `Pick` + `</div>`).
- PSP:370-372 are the frozen three lines exactly: each `Pick` is `<form class="ps-pick" method="post" action="/panel/hub/phone/match"><input type="hidden" name="pick" value="<place>"><button class="ps-num" type="submit"><number></button></form>`; place 0/1/2 from the call sites, the number only as button text; the button has no name and no value.
- PST:316 is the frozen rule `.ps-pick { display: inline; margin: 0; padding: 0; }`, inserted right after `.ps-nums` (BASE PST:315). No other rule changed; P11's sizes are untouched.
- PA untouched (not in the diff). Its script (PA:16-29) sets `onsubmit` on every form at load, disables only `this.getElementsByTagName('button')`, returns true; hidden inputs are never disabled, so the place survives. The Cancel form and the old single form carried no hidden field; the binder rides in a cookie (M13 posts with `held.Cookie`, MT:413), so no field was lost in the split (DERIVED from the old and new markup in the diff).
- Docs: PSP:124 ("one POST form per number"), PSP:273-274, PSP:368, HR:43-44 say what the code does: each number its own POST form, hidden `pick` = place 0, 1 or 2 never its number, button nameless, because the frame's script disables a form's buttons before the browser reads the form. This is accurate: the submit event (the `onsubmit` handler) runs before the browser builds the form data set, and disabled controls (the submitter included) are left out (DERIVED, HTML form submission rules; not measured on the M577). Line counts one for one.

## Findings

### Blocker
None.

### Major
None.

### Minor
- m1 (DERIVED) PT:706 / MT:600 `BrowserBody` models only the action, hidden inputs and button disabling. It does not read the form's `method`, a button's `formaction`/`formmethod`, a `disabled` attribute on a hidden input, or a control's `form=` attribute. So P14 and M13 alone would still pass on a page whose number forms were `method="get"` or whose hidden input carried `disabled`, either of which would fail on the device. The set does not let that through: P08 (PT:400-414), P11 (PT:486ff) and C26's `PickButton` (CT:77, CT:836) pin the exact markup, `method="post"` and the bare hidden input included, so any such drift reds them. Worth one line if the helper is reused elsewhere; no change asked here.
- m2 (DERIVED) PT:614-620: the P14 premise checks that PA holds two strings. It does not run the script. A later PA change that also disabled `input`s (which would drop `pick` again) keeps both strings and the premise passes; P14 would then still model only buttons. PA is out of scope (Q2 a), so this is for records: a future PA change needs its own cell.

### Info
- I1 (MEASURED) Code scanning has no analysis on the branch ref: `code-scanning/analyses?ref=refs/heads/b2970a/...` is empty, and the latest analysis is on main dd17b4cf. So "0 open alerts on the branch" is vacuous until a PR triggers CodeQL. Main has 0 open alerts. The diff adds no new sink: the place and the number are ints formatted with InvariantCulture (PSP:370-372).
- I2 (MEASURED) M13 (MT:394-433) asserts that the drawn form's action equals `HubPaths.PhoneMatch`, then posts the extracted body through `PickAsync` (MT:413), which always targets PhoneMatch. That is equivalent here because the action is asserted first.
- I3 (MEASURED) The test strength holds. P08 keeps its exact-string count (now four forms, three `name="pick"`) and adds `DoesNotMatch` on a named `ps-num` button. P11 keeps the full markup string and every size assertion, and adds `.ps-pick` display `inline`. C26 makes `PickButton` the whole form shape, so it is stricter than the old button-only regex, and adds the counts of the `ps-nums` div (1) and the `ps-pick` forms (3). No assertion was dropped without a stronger one in its place. The P14 CONTROL (PT:630-631) shows that the model reproduces the defect (empty body) and that turning the script off restores `pick=1`. The seat's mutants (mRevert, mOneForm, mNoRule) are RELAYED from STATUS, not re-run by me.
- I4 (RELAYED) Not run: a real browser and the M577. The ES5 WebKit layout of three inline forms holding inline-block buttons is DERIVED to equal BASE's (no whitespace between the forms, margin and padding zeroed, `nowrap` on the parent). The product owner's retest after redeploy is the measurement.
- I5 (MEASURED) The deviations D1 (an optional `disabling` parameter on `BrowserBody`), D3 (the MT summary now reads "M01 to M13") and D8 (long doc lines at PSP:274, PSP:368 and HR:44) are harmless. The long lines are a style point only.

## Landing text (draft; plain, no seat ids or B-numbers)
Title: `Panel phone sign-in: each number of the match posts its place in a hidden field of its own form`

Body:
> The panel's one script disables every button of a form when the form is sent. The number match drew its three numbers as buttons of a single POST form, and the place travelled only as the tapped button's name and value. A disabled button is left out of the form data, so every tap posted no `pick`, and the host ended the sign-in as "The number did not match" even when the right number was tapped.
>
> Each number is now its own POST form to `/panel/hub/phone/match`. Its hidden field `pick` holds its place (0, 1 or 2, never the number), and its button carries no name. A new rule, `.ps-pick { display: inline; margin: 0; padding: 0; }`, keeps the three forms on one line, and the sizes of the match screen are unchanged. The panel script (`PanelAssets`) is unchanged.
>
> Tests:
> - P14 (3 profiles): applies the script's effect (the sent form's buttons disabled, only hidden fields posted) and checks that a tap on 47, 18 or 93 posts `pick=0`, `pick=1` or `pick=2`. Its control shows that the old single-form markup posts nothing with the script on and `pick=1` with it off.
> - M13 (right, wrong): a tap on the match the host draws, sent as a browser sends it, signs in for the phone's number and ends as Mismatch for another number.
> - P08, P11 and C26 are rewritten to the new markup. M02's case with no `pick` field still ends as Mismatch.
>
> CI: 6189 tests, 0 failed; repo rules clean. Not yet tried on the printer: the cause is derived from the HTML form-submission rules, and the retest on the device follows the redeploy.
>
> Known, not in this change: the Universal Print row Print button carries its job id the same way (named submit button) and is a separate defect. After one tap, a tap on a different number sends a second POST, which the host refuses because a link gets one try.

VERDICT B2971A: GO
