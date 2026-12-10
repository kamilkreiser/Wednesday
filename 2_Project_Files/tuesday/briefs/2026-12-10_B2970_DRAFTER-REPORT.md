STARTABLE: YES after the stamp. `stamp_check.py` gives rc 0 with 29 of 29 claims measured, in both LAUNCH and STAMP mode; STAMP mode ran against the drafter's `git archive` tree of dd17b4cf, where the read list passes on RANGES.

# B2970 DRAFTER REPORT: kit B2970A, seat X424, OXPd phone number-match pick fix

Drafter B2970 (in-session Opus agent of Tuesday s527), Thu 2026-12-10. By `date`: 12:03:39 first read, 12:04:07 job logs, 12:07:17 pane list, 12:12:18 last GET.
Writes: the kit `2026-12-10_B2970A_SEAT-X424_oxpd-phone-number-match-pick.md` (13533 B), its `.measured` (29 lines) and this report. Nothing else was written.
Scratch: `/private/tmp/claude-501/s/098770321119/scratchpad/b2970/`. It holds the tree (`git archive dd17b4cf`), the hosted job logs and the `proto/` serialiser prototype.
Read whole: the commission, diagnosis B2969, DRAFTER_RULES.md, kit B2960B (X419), kit B2955A (X415), drafter report B2960, `PanelAssets.cs`, `PanelPhoneMatchCellTests.cs`, `UniversalPrintLayout.cs`.
Read ranged: the rest.
Marks used: MEASURED, RELAYED, DERIVED, PREDICTED.

## BLUF
- **Fix.** Each number becomes its own `<form class="ps-pick">` with `<input type="hidden" name="pick" value="N">` and a button with no name, inside a `<div class="ps-nums">`. One CSS rule, `.ps-pick { display: inline; margin: 0; padding: 0; }`, keeps the approved look on one line.
- **Frozen.** The code lines: 1 line replaced and 2 replaced by 3 in `PhoneSignInPage.cs`, and 1 line added to `PanelStyle.cs`. The doc lines are given by contract, one for one.
- **Shared script.** `PanelAssets.cs` is NOT touched.
- **New cells.** P14 (Hub page, 3 profiles) and M13 (server, right and wrong) each build the body the way a browser does after the script has disabled the buttons. RED at BASE are exactly those 5. P08, P11 (x3) and C26 are rewritten to the new markup with the same counts.
- **Prediction.** Hosted 6184 + 5 = **6189**, RULES 1211 + 0 = **1211** (no new file).
- **Universal Print row button.** MEASURED: it carries `job` only in the submitter's name and value, under the same script. Recommendation: **a separate defect FOR RECORDS, not folded in** (Q3, see below).

## Facts re-measured (instrument; control)
- **Main by GET.** `dd17b4cfde656f1f877d55996573fdb374fb3844` (PR 285) at 12:03:42 and again at 12:12:18. Open PRs 0.
  - Push ci run 48418956406 at dd17b4cf, job logs by `gh api -X GET --allow-escape-sequences`. Linux: `total: 6184`, failed 0, skipped 4. Windows: `total: 6184`, failed 0, skipped 21. Rules job: `RULES: clean (1211 files)`, `Ran 162 tests`.
  - So the RELAYED 6184 / 1211 is now MEASURED.
  - The tree used is `git archive` of dd17b4cf from the X420 clone (read verbs only). It is the same sha as main.
- **The defect chain.** Every pointer was printed by `awk NR==n` / `grep -n` (sidecar). The chain is `PA:21/22/25` → `PSP:285`, `:370` → `PanelPhoneSignIn.cs:681` → `PanelRoutes.cs:809-810` → `PhoneLink.cs:317`, `:296`. M02 "none" is at `MT:90` / `:104`.
  - The match page keeps `panel.js`: `HubFrame.cs:43`, and `RenderMatch` replaces no `FrameScriptTag` (0; control `RenderLinkWaiting` 1).
- **Census of submit buttons carrying data.** Regex `<button[^>]*name=` over `src` finds exactly 2: `PSP:370` and `UniversalPrintLayout.cs:35`. The control (a planted line) fires 1. Of the 8 `<button` lines holding `name=`, the other 6 carry it on `<input>` only.
- **Prototype (Python, `proto/serialise.py`).** It models the HTML entry list with the script's effect: every `<button>` of the submitted form is disabled.
  - BASE markup gives an empty body for every number (with the script off: `pick=0/1/2`).
  - The kit's frozen lines, evaluated from the kit text, render the expected markup and give `pick=0`, `pick=1`, `pick=2`.
  - A choice grows from 70 B to 166 B. The page budget is 65536 B.
- **Universal Print (prototype on the row shape at BASE, DERIVED).** A row's Print with nothing ticked sends `key=K1` only, so `ReadRelease` returns null and the answer is 400 General. With H1 and H3 ticked, pressing H2's Print sends `key=K1&pick=H1&pick=H3`, so the job branch at `HeldJobsPage.cs:99` is not taken and **H1 and H3 are released, not H2**. The page loads `panel.js` (`PanelShell.cs:73`). Server `README.md:63`: "no job source is wired yet".
- **Partition.** By set intersection, X424 shares 0 files with X419 (`Oxpd1SoapBodyNormaliser.cs`, `AGT/Security/SoapBodyNormaliserNamespaceTests.cs`) and with X417 (Action `README.md`, endpoint, operations, `ActionEndpointTests.cs`, `ActionPayloadWriteTests.cs`). It shares 0 projects too: X424 is Panel, Panel.Hub.Tests and Server.Tests; theirs are Agents and Agents.Tests. The control (self-intersection) is 6.
  - A name scan of every 12-09 and 12-10 SEAT kit for the owned basenames hits only X415 (its subject is main's PR 283), R447 (records) and the 12-09 kits X399 and X402 (landing state not re-read by me). Neither queued build kit, X417 or X419, names them.
- **Panes** at 12:07:17 (`tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'`): `%0 tuesday`, `%1519` (no name), `%1520` (no name). No named OXPd seat pane. The two unnamed panes are not identified (one may be the X421 forwarder window that the commission says is closing).
- **Names and tools.**
  - `matching-refs/heads/b2970` gives 0 (control `heads/b2958a` gives 1).
  - `x424` names: 0 in `<briefs>` (control `x395` 2) and 0 in `.tools` (control `x420` 1). `b2970` in `.tools`: 0 (control `b2963a` 1).
  - dotnet `.tools/dotnet/dotnet --version` prints 10.0.404.
  - `<src>` sha256: clone.py 6dc83945…, heavy.py df9add82…, hosted3.py 969fe376…, words.py 1863886b…. These equal X415's S6.
- **Model.** OXPd `CLAUDE.md` line 7 (C-56) sets newest Opus. `models_latest.json` gives opus = `claude-opus-5-5`.

## Chain inputs (each from an earlier step or BASE)
| Step | Inputs | From |
|---|---|---|
| 1 | BASE sha, tools, X395K Step 1 | S2, S6, BASE |
| 2 | Step 1 class Totals; P14/M13 contract; `PA` at BASE | Step 1, kit, BASE |
| 3 | frozen lines; Step 2 red set; rewrites contract | kit, Step 2 |
| 4 | Step 1 whole-solution Total; S2 RULES | Step 1, S2 |
| 5-6 | Step 4 tree; S2 hosted numbers | Step 4, S2 |
No step needs the output of a later step.

## D-decisions (mine)
- **D1. Freeze code, not cells.** I froze the four code lines, which I could evaluate as text, and wrote the cells as a contract with FIXED names and predicted red sets. This follows the commission ("freeze only if you can measure").
- **D2. No new file.** The `BrowserBody` helper is private in `PT`, with a copy in `MT`. M13 needs `MT`'s private rig helpers (`MatchingAsync`, `PickAsync`), so RULES stays +0.
- **D3. A wrapping div is needed.** The form becomes a `div` wrapper because a form inside a form is invalid. The `.ps-pick` rule is needed because forms are block by default: without it the three numbers would stack. mNoRule proves P11 catches its loss.
- **D4. Step 3 is split.** The step runs the product change first, then the rewrites, so that each red set is exact: Step 2 reds exactly the 5 new cases; the product change then reds exactly P08, P11 x3 and C26.
- **D5. Size.** The kit is 13.5 KB, over X419's 10.4 KB. The extra is the frozen lines, the browser contract and the FOR RECORDS items. No launch line is included; Tuesday writes it with `BRIEF_SEAT_LEVEL=opus` inside the quotes.

## Q-questions for Tuesday (each with a default)
- **Q-A (kit Q2): the second-tap behaviour changes.** At BASE, one tap greyed all three numbers. Now the tapped form's button is the only one disabled, so a quick second tap on ANOTHER number sends a second POST. On the server, one try still holds (DERIVED from M03 and X415 rule 3: the entry is dropped at the first pick, so the second POST gets 403 SignInAgain). The user may then see "sign in again" even after a right first tap.
  - Default (a): leave `PA` untouched and record it.
  - Option (b): own `PanelAssets.cs` for a change scoped to `ps-pick`, plus one more cell.
- **Q-B (kit Q3): Universal Print.** Default (a): a separate defect FOR RECORDS, with its own seat. Reasons:
  1. The row's Print sits INSIDE the one release form (`HeldJobsPage.cs:60-67`). Nested forms are invalid, so this kit's per-form pattern does not carry over: it needs its own design, either per-row forms outside the tick form or a script-side change.
  2. No job source is wired, so no real job can be released wrongly today.
  3. Folding it in widens a G1 sign-in seat that blocks the product owner's retest.
  - The silent wrong-job release (ticks win over the row) deserves a BACKLOG item before any job source is wired.
- **Q-C (kit Q4).** M02 "none" is left untouched (default a). **Q-D (kit Q5).** The no-pick hardening is not in this seat (default a). **Q-E (kit Q6).** Gate G1 with an adversarial reader (default a).
- **Q-F (before stamping, not in the kit): is C1 confirmed first?** C1 is DERIVED. Step (a) of diagnosis section 5 costs no lab: open the match HTML plus `panel.js` in a desktop browser and look at the POST body. It would confirm C1 before the heavy slot is spent. If the forwarder (C3) is the real cause, this fix lands and the retest still fails.
  - Default: stamp and run anyway. The fix is correct on HTML-spec grounds and cheap, and a local browser check can run in parallel.

## UNMEASURED
- Not compiled or run in .NET: the frozen C#, the cells and every Total. Step 3 compiles them, and a compile error is a STOP question.
- The M577 engine's handling of an inline `<form>` around an inline-block button (CSS 2.1 says one line: DERIVED).
- Whether the M577 actually omits a disabled submitter (C1).
- Which processes the unnamed panes `%1519` and `%1520` are.
- Whether the X421 forwarder alters bodies (C3).

## Outside the fences
None crossed.
- `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`: commits/main, commits list, pulls, matching-refs, branches count, actions runs/jobs/job logs.
- Git in the X420 clone: `remote -v`, `rev-parse`, `cat-file -t` and `archive` (read verbs, `--no-optional-locks`), extracted to scratch.
- No `.env` or key folder opened, no build or test run, no branch or push, no Azure, no printer, no message.
- Two commands were refused by hooks before they ran (a `cd`, and an unquoted `======`) and were re-issued without them.

DRAFTER B2970: DONE
