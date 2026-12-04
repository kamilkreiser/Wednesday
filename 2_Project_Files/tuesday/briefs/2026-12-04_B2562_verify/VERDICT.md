# VERDICT B2562: G1 gate of OXPd X235 (sign-in hub pages H1, H2, H4), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks from `date`: first 10:43:25 AEDT, last 10:46:26 AEDT, Fri 2026-12-04.
Form: commission B2537 (one head). Nothing was written outside this folder. My only write verb outside it was a local
`git clone --no-local` of the lane clone into this session's scratchpad (`/private/tmp/claude-501/s/952791475228/scratchpad/x235`),
checked out at the head there.

## The head and main (re-read by GET under OXPd's GH_CONFIG_DIR)
- `heads/b2561b/x235-signin-hub-pages` = `231f084f2ac5d57f8119059767759bca351091fd`, read at 10:44 and again at 10:46.
- `heads/main` = `86a7a2f13df587f4852a81c0a2300ab05f8b4a54` at 10:44 and 10:46. Main has not moved and X234 has not landed.
  Open pull requests: 0.
- `compare main...231f084f`: status `ahead`, ahead_by 1, behind_by 0, 10 files, every file status `added`. Merge is clean
  (the head is a fast-forward of main).
- The head's parent is `86a7a2f1` (`git log`). It is one commit, by the clone's identity.
- `git diff --name-status --no-renames 86a7a2f1 231f084f` (scratch clone) prints exactly the kit's 10 OWNED paths, all
  `A`: Hub/{ConfirmingPage,HubFrame,HubPaths,HubStrings,HubViews,LinkBadgePage,SignInPromptPage}.cs and Hub/README.md,
  plus T/HubPageTests.cs and T/PageScan.cs.

## Hosted run (re-read by me, not taken from the seat)
- Check-runs at the head: linux, windows, rules and secret-scan, each `completed success`. Run 47228738758 (`ci`, push)
  is on attempt 1.
- I fetched the four job logs myself (`--allow-escape-sequences`). Once colour is stripped, each is byte-equal to the
  seat's `logs/hosted/job-*.log` (cmp rc 0 for all four).
- linux: `total: 4734` x2, `succeeded: 4730`, `skipped: 4`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`,
  `GUARD: clean (42 files)`, `GUARD: clean (40 files; edition oxpd1)`. The Hub test dll passed.
- windows: `total: 4734` x2, `succeeded: 4713`, `skipped: 21`, `failed: 0`, `GUARD: clean (43 files)`,
  `GUARD: clean (41 files; edition oxpd1)`.
- rules: `Ran 149 tests`, `UNIT-TEST FLOOR: ran 149, floor 149`, `RULES: clean (1093 files)`.
- secret-scan: `no leaks found` x3. The planted controls fired (`leaks found: 1`, `leaks found: 25`;
  `PLANTED-CONTROL neutral-scan ... 25 of 25, rc 1`). NEUTRAL-SCAN shows 0 objects not among the stored objects.
- The arithmetic matches the kit: 4692 + 42 = 4734 and 1083 + 10 = 1093. CELL-WATCH: 0 lines.
- CodeQL (Analyze) has NOT run: no pull request exists yet. It is listed under Not tested.

## The handover
- Every sha256 the HANDOVER names for the ten lane files equals the sha256 of the same file at the pushed head (I ran
  `shasum` over the scratch checkout: 10 of 10 equal). The mutants json `aba233aa...` and the six tools also equal the
  HANDOVER and THE TOOLS (S8 `df9add82...`). The successor resumed on the first seat's tree unchanged and rebuilt no file.
- Runs the successor did not see: Step 1's BASE runs, red proof (a), the 13-row compile pass, s5-build, s5-hubtests,
  s5-paneltests and s5-solution (09:52 to 09:56; the successor took over at 09:58:48). The logs of all of them are in
  the lane, and I re-read the ones that carry numbers: red proof 36 CS0103 + 8 CS0246 and no other error code;
  s5-solution total 4734 / failed 0 / skipped 4, load line present; Panel.Tests Total 167 at BASE and at green.
- The successor re-proved everything that matters for the head itself: the mutant run (10:01 to 10:22), s5-build2,
  s5-hubtests2 (Total 43, Failed 0), all of Step 6 (s6-solution total 4734 failed 0, which covers Panel.Tests and R07),
  Step 7, Step 8, and the hosted PASS. Nothing in STATUS that gates the head rests only on an unseen run. Red proof (a)
  and the compile pass are first-seat evidence by nature, and their logs are present.

## ANSWER-1 and ANSWER-3, as applied
- Check (9), .cs part: I ran my own `grep -i -E 'qr|passkey|device.code'` over `Hub/*.cs` at the head. rc 1, no line.
  Control: the README counts 2.
- Check (9), README part: exactly two README lines hold one of the words. Line 39, under `## Rules`, reads "- No QR code,
  no device code and no passkey is drawn on any page." and states an absence. Line 51, under `## Not built`, reads "...
  the QR reserve; ...". No other line holds a word. The seat's log prints the same two lines with their headings, and
  its planted `## Pages` line was caught (`control bad lines [9]`).
- Check (6): exactly two added lines hold `"""`: `T/HubPageTests.cs:23` and `T/PageScan.cs:33`.
  - `T/PageScan.cs` is cmp-equal to `tests/Datasec.Suite.Panel.Tests/PageScan.cs` (sha256 `af120ffc...ab`).
  - `HubPageTests.cs:23` is byte-equal, after its leading white space, to `UniversalPrintPageTests.cs:21` (python
    compare: True).
  - Both planted controls (`Task.Delay`, `var s = """x""";`) fired in `s7-checks-a3.txt`.

## Signed out (markup read whole)
- HubFrame.cs:38 writes the header as exactly the landed `SignedOutHeader` (StatePage.cs:141-143) plus a line feed. The
  rest of the frame, HubFrame.cs:28-46, equals PanelShell.cs:55-76 with `ShellPlaces.None` (no back link and no
  context-right place). It also carries the same CSP.
- The only `<a>` elements the three pages write:
  - H1: the Microsoft button `/panel/hub/microsoft` (SignInPromptPage.cs:18).
  - H2 and H4: Cancel `/panel/hub/cancel` (HubFrame.cs:58).
  - No page writes a link to the apps, a sign-out link, `<form`, `<input` or `<button`.
- The one script the frame loads (`/panel/assets/panel.js`) only disables a form's buttons on submit
  (PanelAssets.cs:5-16). It does not navigate.
- H1 cannot draw a method its view does not name. Every card is behind its own flag: SignInPromptPage.cs:24, :29 and :34
  on Standard and Large, and :41 and :47 on Compact. The headings depend only on the flags. A view with no method throws
  (HubViews.cs:35-38).
- No QR, device code or passkey control exists in any page. The 30 texts (HubStrings.cs) hold none of those words, so H2
  and H4 are clean as well as the H1 pages H07 scans.

## The mutants
- All 13 json rows equal the kit's rows. Each OLD text occurs exactly once at the head (I counted them over the scratch
  checkout).
- `s5-mutants.txt` ends `MUTANTS: 13 of 13 MATCH, 13 of 13 undone equal`. Each expected cell is red on its own clause.
  For example, `mt-mWaitingAsWorking.log` fails H08 at HubPageTests.cs:176 (the signing-tag line).
- Mutants with wider red sets are explained by the code. `mPromptEmptyAllowed` turns H01, H05, H06, H15 and H17 red
  because it refuses Microsoft-only views. `mCancelToApps` also turns H01 red. Every red is inside the suite.
- No mutant is equivalent, and none is decided only by another clause.

## Findings
- **F1 Minor: the Hub README misnames H3.** `src/Datasec.Suite.Panel/Hub/README.md:50` (`grep -n`; read against
  `Panel_Screens_v2/screens.tsv` rows 4 and 62 and `01_Panel_Screens_v2.md` row H3):
  - The README calls H3 "(Microsoft's own page)". The approved design names H3 "Microsoft sign-in (number match)": a
    printer page that hands off to Microsoft's own full page, plus four outcome pages.
  - "H7 (the error codes)" is loose against "Sign-in error (AI01-AI09)".
  - This is not true at source as written and is a wording fix for round 2 or a follow-up. It is not a behaviour
    change.
- **F2 Minor: STATUS contradicts its own READY.** `.../Briefs/2026-12-04_B2561B_X235_STATUS.md` (read whole):
  - Line 1 still reads `PROGRESS B2561B-X235: PENDING`.
  - `## FOR TUESDAY` (:248-249) still says "Step 7 stopped at check (6) ... nothing committed, nothing pushed" and
    proposes the raw-literal rule that ANSWER-3 refused.
  - The last line is `READY ... 231f084f...`, and the sections above it record the commit, the push and the hosted
    PASS.
  - This is a records defect only. Nothing in the repository depends on it.
- **F3 Info: two of H07's checks are thinner than the kit's words.** `T/HubPageTests.cs:156-158`:
  - The planted control asserts `Contains` on the planted string and does not run the page loop, so it proves the
    words are findable but not that the loop's assertion is live.
  - H07 scans only the H1 pages, as the kit asks. H2 and H4 are covered by reading the constant texts (above), not by a
    cell.
- **F4 Info: one helper is copied but never called.** `T/HubPageTests.cs:416` `Classes` is never called. The kit asked
  for the helper to be copied. The build printed 0 warnings, so it is harmless.
- **F5 Info: red proof (a) names only 2 of the new names.** `logs/s4-redproof.log`: the compiler stopped at the
  attribute arguments, so it reports only `SignInMethod` and `ConfirmStage` (36 CS0103 + 8 CS0246). The 13 mutants are
  the behavioural red proofs.
- **F6 Info, landed code at `86a7a2f1`: the module README is now stale.** `src/Datasec.Suite.Panel/README.md:84` still
  lists "The sign-in prompt page" under Not built (shared file, kit FOR RECORDS).

## Not tested
- The pull request's CodeQL (Analyze csharp/python, actions): it has not run because no pull request exists yet. Tuesday
  must read it on the PR before landing.
- I did not do a local re-run of the Hub test project in a scratch clone. The hosted linux and windows runs and the
  seat's Step 5 and Step 6 logs were read instead.
- No device, browser or panel fit (FACT 6 is UNMEASURED).

## Landing
- One parent, squash, `--match-head-commit 231f084f2ac5d57f8119059767759bca351091fd`, OXPd `--min-checks 8`. The
  title and body are in `landing.txt`.
- No finding is a Blocker or Major that the change introduces. F1 and F2 are Minor (README wording and the seat's
  records), and F3 to F6 are Info.

GATE B2562-X235: GO WITH FINDINGS @ 231f084
