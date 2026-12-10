# VERDICT X425-A (B2973A, whole-lane reader, claude-opus-5-5), 2026-12-10, G1 round 2

Under review: `datasecau/OXPd_2` branch `b2970a/x424-oxpd-phone-number-match-pick`, head `6c875114226918204c1744f548674af8e20c0821` (this round), parent `daaead9c3c4372a07c60998757244ad7dc7210c9` (round 1), base main `dd17b4cfde656f1f877d55996573fdb374fb3844`. Read whole: commission B2973, kit B2972A (stamped), drafter report B2972, round 1 verdicts X424-A and X424-B, seat STATUS (last line `READY B2972A-X425: 6c875114...`), `git show 6c875114` (all six files). Line refs are at 6c875114 unless said. PA = `src/Datasec.Suite.Panel/PanelAssets.cs`, PR = `src/Datasec.Suite.Panel/README.md`, PPS = `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs`, PT = `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`, MT = `tests/Datasec.Suite.Server.Tests/PanelPhoneMatchCellTests.cs`, SFT = `tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs`, PSP = `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`.

## Verified at source (MEASURED, 13:48 AEDT)
- One commit, one parent: `rev-list --parents -n1 6c875114` = `6c875114... daaead9c...`. Author and committer `kamil.kreiser@datasec.com.au` on both branch commits.
- Remote: branch head by `gh api -X GET .../branches/...` = 6c875114; main = dd17b4cf (not moved); PRs for the branch, any state: 0.
- Paths: `diff --name-status --no-renames daaead9c 6c875114` = exactly M PA, PR, PPS, PT, SFT, MT (the kit's six). Against dd17b4cf: exactly ten (those six plus PSP, Hub `README.md`, `PanelStyle.cs`, `PanelPhoneSignInCellTests.cs`). numstat PA 13 2, PR 1 1, PPS 1 1, SFT 4 4 (= kit PREDICTED), PT 96 7, MT 16 5.
- Hosted: one run for the sha, 48457305999, push event, attempt 1, conclusion success; check-runs secret-scan, linux, rules, windows all completed success. Job logs (`gh run view --log`; gh 2.103.3 has no `--allow-escape-sequences` flag, `gh run view --help` count 0, so the plain `--log` was read): linux `total: 6192` x2, `failed: 0`, `succeeded: 6188`, `skipped: 4`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (48 files)`, oxpd1 guard 46; windows `total: 6192` x2, `failed: 0`, `succeeded: 6171`, `skipped: 21`, `GUARD: clean (49 files)`, oxpd1 47; rules `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1211 files)`; secret-scan `no leaks found` x3.
- Code scanning: open alerts with ref = the branch 0; open alerts repo-wide 0; analyses on the branch ref 0 (so the branch count is vacuous, as round 1's I1).

## Product change vs the kit's FROZEN text (MEASURED by program)
- PA: a program rebuilt the expected file from HEAD's PA (`git show daaead9c:PA`) plus the kit's edits (PA:5 replaced, PA:12 replaced by the 3 frozen lines, the kit's fenced 9 literals inserted after HEAD PA:26 `"            }\n" +` and before PA:27 `return true;`) and compared it with `git show 6c875114:PA`: equal, whole file. The 9 lines sit at PA:29-37 (PA:29 `if ((' ' + this.className + ' ').indexOf(' ps-pick ') >= 0) {`), file 39 to 50 lines.
- PR:69 equals the frozen line; it is the only changed line of PR (line count equal). PPS:483 equals HEAD's with `one POST form, Cancel` to `one POST form per number, Cancel`; the only changed line of PPS (line count equal).
- F09's pins, by my own decoder of the C# literals from the file (not the seat's or drafter's program): HEAD `bytes 402 LF 13 sha256 3e93e3651d856aba8a383f358ce38d885c3ff043f698fa0ac0fa1c95313546dd` (control, = HEAD SFT:17); 6c875114 `bytes 802 LF 22 sha256 3ae92cd63ebb1ab066a4695fc6beadb9432249590fee8f46797f054b76a36b5f`, starts `(function () {\n`, ends `}\n}());`. SFT:17, SFT:187 (`802 bytes`), SFT:196 (`802`), SFT:197 (`22`) are the kit's 4 frozen lines; SFT diff is those 4 lines only. In the decoded script: `buttons[j].disabled = true;` 1, `this.getElementsByTagName('button')` 1, `'input'` 0, the PickClause value (PT:817-826 decoded, 400 bytes, 9 LF) 1. ES5 scan of the decoded script (`let`, `const`, `=>`, `class`, backtick, `...`, `async`, `of`): 0 each (control: a planted `let b` counts 1); non-printable-ASCII lines 0.
- PT:817-826 `PickClause`: its 9 literals equal the kit's frozen 9 (by program).
- Census at 6c875114 (`git grep`, `src`): `ps-pick` in markup only at PSP:370 (plus the CSS rule `PanelStyle.cs:316`, the script PA:29 and docs); a `ps-num` button written only at PSP:371; `<form` 21 times; forms carrying a `ps-` class: PSP:370 only (the Cancel form PSP:288 has no class). So the clause fires on the match's three number forms only and only the match holds `ps-num` buttons.

## Is M1 closed? (round 1 B M1)
Yes, at the page. After any number is tapped, the sent form is a `ps-pick` form, so the script disables every `ps-num` button of the page (PA:29-37) in the submit handler, and a disabled button does not submit. MEASURED by my own fake-DOM run (node v26.13.0, a harness I wrote, not the drafter's `run_script.js`) on the script decoded from 6c875114: `tap 18 then 47: sent=[18] enabled=[Cancel]`; `tap 18 then 18: sent=[18]`; `tap 93 then 47 then 18: sent=[93]`. Control on HEAD's script: `tap 18 then 47: sent=[18,47] enabled=[93,Cancel]` (round 1's M1 reproduced). Token match: a form `x ps-pick y` fires and disables a `q ps-num r` button but not `ps-nums` or `xps-num`; a `ps-picker` form does not fire (both scripts). What the model does not cover: a real browser or the M577's WebKit (NOT RUN), and a second tap landing before the submit handler runs (that is reader B's try 4).

## Do P15 and its two CONTROLS model the browser after the script? Did BrowserBody's fixes land?
- P15 (PT:662-678) matches the kit's contract word for word: premise `Count(Script, PickClause) == 1`; each of 47, 18, 93 leaves `["Cancel"]`; CONTROL `EnabledAfter(html, "18", pickClause: false)` = `["47", "93", "Cancel"]`; CONTROL `EnabledAfter(html, "Cancel")` = `["47", "18", "93"]`. `EnabledAfter` (PT:799-813) is the kit's rule: the tapped form's buttons out, ps-num buttons out when the form's class tokens hold `ps-pick`, a `disabled` attribute never enabled. Its token split (on spaces) matches the script's `' ' + className + ' '` test. It agrees with my node run of the real script on all four taps (DERIVED by comparison: P15's expected lists equal my run's `enabled` lists for taps on 47, 18, 93 and Cancel).
- The model is tied to the script by text, not by running it: the premise counts the clause text, and F09 pins the whole script's sha256, so any change to the script reds F09 (MEASURED by the seat's mutants, RELAYED: mNoClause and mTokenNum each red exactly P14 x3, P15 x3, F09). The first CONTROL flips the helper's switch, not the script; that the script without the clause leaves numbers live is shown by my HEAD node run and the seat's mNoClause. Adequate for a page with no JS engine in CI.
- BrowserBody, both copies: (i) `BrowserDisabled` `\sdisabled(?=[\s=/>]|$)` (PT:741, MT:593) and `!disabled` in the send condition; (ii) method `post` (OrdinalIgnoreCase) gives `(action, joined)`, otherwise `(action + "?" + joined, "")`; summary says both. The block from `/// <summary>One button of a page` to the end of `BrowserAttributes` is byte-equal in PT and MT: 4310 = 4310 bytes, equal True (my program; HEAD control 3460 = 3460, equal True). P14's four helper controls (PT:638-641, `Planted` at PT:647) are the kit's four exactly.

## Round 1's Minors
- A m1 (helper ignores `method`): CLOSED at PT/MT `BrowserBody` (method branch) with P14 controls PT:639-641. Still not modelled: `formaction`/`formmethod` on a button and a control's `form=` attribute (A m1 named them); no markup uses them, and P08/P11/C26 pin the exact markup. CARRIED as Info I2.
- A m2 (P14's premise does not name a clause): CLOSED at PT:621-622 (`PickClause` once, `'input'` 0). The premise still does not run the script, but F09's sha256 pin (SFT:17, SFT:198) now makes any script change red, so the gap A m2 described is shut.
- B m1 (PPS:483 stale doc): CLOSED at PPS:483.
- B m2 (helper sends a `disabled` hidden input): CLOSED at PT:741/PT:765-766 and MT:593/MT:617-618; P14 control PT:638.
- B m3 (long doc lines, style) was not folded; untouched files, stands as round 1 left it.

## Findings

### Blocker
None.

### Major
None.

### Minor
- m1 (MEASURED, NEW, ticketable, does not block the retest) PPS:483 is now 130 characters and PR:69 124, past the 120 the neighbouring lines keep (PPS:484-486 120 each; PA:13 121). The kit froze both as one-for-one replacements, so this is the kit's text, not seat drift. Style only.

### Info
- I1 (MEASURED, NEW) After a number is tapped, Cancel stays live (P15 pins `["Cancel"]`; my run `tap 47 then Cancel: sent=[47,Cancel]`). Ruled FOR RECORDS (Q3 a); reader B weighs its outcome. The mirror, Cancel then a number, sends both under HEAD and 6c875114 alike (my run `tap Cancel then 18: sent=[Cancel,18]`): unchanged by this commit, the clause fires on `ps-pick` forms only.
- I2 (DERIVED, CARRIED from A m1) `BrowserBody` still ignores `formaction`, `formmethod` and `form=`; `BrowserDisabled` would also match a quoted value containing ` disabled ` followed by a space (e.g. `value="a disabled b"`), a false positive the page never writes. Test-helper limits only.
- I3 (MEASURED, CARRIED from A I1) Code scanning has no analysis on the branch ref; 0 open alerts is vacuous until a PR runs CodeQL. Main 0 open.
- I4 (RELAYED) The seat's local counts (Hub.Tests 102 to 105, ShellFrameTests 14, PanelPhoneMatchCellTests 27, the Step 2 red set, the two mutants) were not re-run by me; the hosted totals that confirm the +3 are MEASURED above. The seat recorded two extra idle shell panes at Step 0 as not a refusal (DEVIATION 1); it does not touch the product.
- I5 (RELAYED) The aborted redeem (PPS:702 `RequestAborted`, PPS:704 catches `EntraException` only) is FOR RECORDS (Q1 a); this commit does not change PPS code (only the doc line 483). Reader B owns the reachability question.

## FOUND / TESTED / HOW
- FOUND: the product change equals the kit's frozen text in all four files; M1 closed at the page; P15 and the helper fixes as contracted, copies byte-equal; all four folded Minors closed; F09's pins match my decode; hosted green at 6192 / 0 failed / RULES 1211. One new style Minor.
- TESTED: by program, whole-file reconstruction of PA from HEAD plus the kit's edits; line diffs of PR, PPS, SFT; my own decoder of PA's literals at both shas; PickClause decoding and count; BrowserBody block byte-equality at both shas; my own fake-DOM node runs of both scripts (sequences of taps, token edge cases); `git grep` census; GitHub GETs (branch, main, PRs, check-runs, run, code-scanning alerts and analyses); hosted job logs.
- NOT TESTED: dotnet build or tests locally (relayed from STATUS; hosted measured); a real browser or the M577; the double-tap race before the handler; the back/forward cache; the abort path; the seat's mutants were not re-run.
- HOW: read-only `git --no-optional-locks -C <lane>/clone show/diff/grep/rev-list/log` (the clone's HEAD was 6c875114 and its status clean); `gh api -X GET` and `gh run view --log` under the OXPd `GH_CONFIG_DIR`; Python and node on copies in my scratchpad. Nothing written outside this file and the scratchpad.

## Landing text (draft for the PR; plain, both commits)
Title: `Panel phone sign-in: each number of the match posts its place in its own form, and a sent number disables the others`

Body:
> The panel's one script disables every button of a form when the form is sent. The number match drew its three numbers as buttons of a single POST form, and the place travelled only as the tapped button's name and value. A disabled button is left out of the form data, so every tap posted no `pick`, and the host ended the sign-in as "The number did not match" even when the right number was tapped.
>
> First change: each number is now its own POST form to `/panel/hub/phone/match`. Its hidden field `pick` holds its place (0, 1 or 2, never the number), and its button carries no name. A new rule, `.ps-pick { display: inline; margin: 0; padding: 0; }`, keeps the three forms on one line, and the sizes of the match screen are unchanged.
>
> Second change: with one form per number, the script disabled only the tapped number, so the other two stayed live. A second tap sent a second POST, and its answer ("sign in again", because a link gets one try) could replace the first POST's answer while the first one was redeeming the code. The panel script (`PanelAssets.Script`) now also disables every number button of the page (class token `ps-num`) when the form being sent is a number of the match (class token `ps-pick`). It is still ES5, and any other form behaves as before. The script is now 802 bytes.
>
> Tests:
> - P14 (3 profiles): applies the script's effect and checks that a tap on 47, 18 or 93 posts `pick=0`, `pick=1` or `pick=2`. Its control shows that the old single-form markup posts nothing with the script on and `pick=1` with it off. Its premise now names the new clause and checks that the script touches no input. The browser model in both test files leaves out a disabled control and sends a form without `method="post"` as a GET, with four controls of its own.
> - P15 (3 profiles): a tap on any number leaves only Cancel enabled. Controls: without the clause the two other numbers stay enabled, and a tap on Cancel leaves the three numbers enabled.
> - M13 (right, wrong): a tap on the match the host draws, sent as a browser sends it, signs in for the phone's number and ends as Mismatch for another number.
> - F09 pins the script's new bytes, line feeds and sha256. P08, P11 and C26 are rewritten to the new markup.
>
> CI: 6192 tests, 0 failed; repo rules clean. Not yet tried on the printer: the cause and the fix are derived from the HTML form-submission rules, and the retest on the device follows the redeploy.
>
> Known, not in this change: Cancel stays enabled after a number is tapped, so a Cancel during the redeem can still replace the match's answer. The redeem passes the request's abort token to Microsoft and does not catch a cancellation. The Universal Print row Print button carries its job id as a named submit button, which is a separate defect.

VERDICT B2973A: GO
