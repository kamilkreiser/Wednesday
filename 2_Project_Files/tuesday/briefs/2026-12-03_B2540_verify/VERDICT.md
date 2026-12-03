# VERDICT B2540: G1 review of seat X216 (Universal Print pick page, pull dialog, release result; rendering only)

Reviewer: independent, READ-ONLY (Opus 5.5), 2026-12-03, reads 13:27 to 13:30 AEDT (`date`).
Commission: `2026-12-03_B2540_G1-GATE-X216_COMMISSION.md`, with the form, fences and "For both lanes" rules of
`2026-12-03_B2537_G1-GATES-X215-X217_COMMISSION.md` (read whole). Acceptance: kit
`2026-12-03_B2531C_SEAT-X216_oxpd2-up-pick-page.md` (read whole), ANSWER-1, ANSWER-2, ANSWER-3 (read whole),
`2026-12-03_NOTICE_gh-reads-again.md`. Seat's claims (read only): STATUS `2026-12-03_B2531C_X216_STATUS.md`
(224 lines, last line `READY B2531C-X216: 46d49f7f...`) and lane `.tools/b2531c-x216/`.

Instruments: `gh api -X GET` under OXPd's `GH_CONFIG_DIR`; `git -C '<clone>' --no-optional-locks` (`show`, `diff`,
`rev-parse`, `log`) over the seat's clone (its HEAD = the pushed head); `sed`, `grep`, `shasum`, `ls -lT`, `python3 -I`
(json read only) over the lane. Nothing built, run, compiled or tested by me; no pull request opened or touched.

## Head, base, main

- Head: `refs/heads/b2531c/x216-up-pick-page` = `46d49f7fcc4dea31ce5a8edfa137df279412bcea` (GET `git/ref`, 13:27:41);
  one commit, one parent `d4b212aa78225eded6ff12fcd648bd47ba214a58` (`git log --format='%H %P'`).
- Base: main re-read by GET at 13:27:41 = `d4b212aa78225eded6ff12fcd648bd47ba214a58` (unchanged). `compare
  d4b212aa...46d49f7f`: ahead 1, behind 0, status ahead, 10 files.
- **Neither PR 150 (X215) nor PR 151 (X217) has landed** (both `open`, GET `pulls?state=all`). Path overlap with either:
  NONE (PR 150's 23 files are all under `src/Datasec.Suite.UniversalPrint/Release/` and
  `tests/Datasec.Suite.UniversalPrint.Tests/Release/`; PR 151's 9 files under `.../Identity.Entra/DeviceCode/` and
  `.../Identity.Entra.Tests/DeviceCode/`; this head's 10 under `src/Datasec.Suite.Panel/Apps/UniversalPrint/` and
  `tests/Datasec.Suite.Panel.UniversalPrint.Tests/`). Either may land first; no rebase needed for paths.

## The diff, read whole (10 files, all `A`, 1331 insertions; `diff --name-status --no-renames`)

`A/` = `src/Datasec.Suite.Panel/Apps/UniversalPrint/`, `T/` = `tests/Datasec.Suite.Panel.UniversalPrint.Tests/`.
`A/UniversalPrintPaths.cs` (21 lines), `A/UniversalPrintStrings.cs` (131), `A/UniversalPrintViews.cs` (101),
`A/UniversalPrintLayout.cs` (37), `A/HeldJobsPage.cs` (95), `A/PullPromptPage.cs` (27), `A/ReleaseResultPage.cs` (25),
`A/README.md` (67), `T/PageScan.cs`, `T/UniversalPrintPageTests.cs` (505). No modified, deleted or renamed path; no
csproj, lock file, slnx, props, `build/**` or `.github/**` path. THE OWNED PATHS property holds.

## Frozen properties against the code (each by reading the head)

- D1: three paths byte-equal to the kit; each meets `StateRules.PanelLink` (`States/StateAction.cs` at base, the
  `^/panel(?:/[a-z-]+...)` regex). Summary names the fields and "routes ... not built yet". HOLDS.
- D2: 27 keys in the kit's order, texts byte-equal (`UniversalPrintStrings.cs:96-122`), default arm
  `ArgumentOutOfRangeException` (`:123`); `Count` and `When` as frozen (`:127`, `:130`). HOLDS.
- D3: `HeldJobView` null-name and pages<1 refusals (`UniversalPrintViews.cs:12-16`), `ToString() => "job"` (`:37`);
  `PullPromptView` `count < 1` (`:62`); `ReleaseResultView` per-argument refusals then `sent + failed == 0` (`:79-92`).
  Note: `sent + failed` cannot overflow to 0 for two non-negative ints unless both are 0 (max 2^32-2 wraps negative,
  never 0): DERIVED. HOLDS.
- D4: 1/4/6 (`UniversalPrintLayout.cs:18-24`); `Row` markup byte-equal to the frozen string (`:35`). I re-derived the
  arithmetic from `PanelStyle.cs` at base: `.cnt` top/bottom 112/108, 92/56, 128/116 in 600/272/800 frames = 380/124/556;
  `.pad` top 10/2/12; `.row` 58/54/62 + 2 + margin 10/8/12 = 70/64/76; `.btn-p` 52/48/56: 342/114/524 fit, one more row
  412/178/600 does not. HOLDS (layout of a native `input` in `.ck` and the inline-block button's line box UNMEASURED).
- D5 (a): order exactly as frozen: view null, `RowsPerPage` (profile first), key `Handle`, cursor `Handle`, every job
  null-check and `Handle`, then `TooManyEntries` (`HeldJobsPage.cs:23-36`); empty-list card with no form (`:41`); form
  open, rows, Print selected IMMEDIATELY before `</form>\n`, `</div>\n` (`:45-54`); Refresh header control (`:57`);
  More footer link with the handle-checked cursor (`:58`); shell call with `ShellPlaces(refresh, "", "")` (`:59-61`).
  Row name `Text(Shorten(Name))`, time `Text(When)`, pages `Text(...)`, row handle `Handle(...)` again (`:89-93`). HOLDS.
- D5 (b): `StatePage.Render(profile, ServiceUnavailable, app, StateDetail(5 texts), secondary Apps, primary Try again
  -> Held)` (`:72-83`); `StatePage.Render` encodes app and the five texts itself (`StateRules.Text`, base
  `States/StatePage.cs:79-94`) and checks both hrefs. HOLDS.
- D6: content, footer and six-argument shell call byte-equal to the frozen strings (`PullPromptPage.cs:16-25`); profile
  read (`BodyClass`) before the key. HOLDS.
- D7: tags from `StateRules.Tag`, counts encoded, no form, footer right as frozen (`ReleaseResultPage.cs:15-23`). HOLDS.
- D8: six headings in order; every line 120 or fewer (the seat's check (5): max 120; my read agrees). HOLDS.
- D9: `T/PageScan.cs` blob `f3be0ff9...` = base `tests/Datasec.Suite.Panel.Tests/PageScan.cs` blob `f3be0ff9...`
  (`git rev-parse`); base file sha256 `af120ffc...786ab` (`shasum -a 256`) = the kit's. **Byte-equal.** HOLDS.

## THE G1 BRIEF (the kit's question list), answered

1. **Can any job name, count or time reach a page without `PanelHtml.Text`?** No. Name `Text(Shorten(..))`
   (`HeldJobsPage.cs:89`), time `:90`, pages `:91`, meta is a join of two encoded parts plus the literal `", "` (`:92`);
   pull counts `PullPromptPage.cs:21` (`Text(waiting)`, `Text(release)`); result counts `ReleaseResultPage.cs:19`. The
   only un-encoded words written are `StateRules.Tag`'s constant class/word pairs (landed) and string constants.
   Every user/job/count text on the page goes through the panel's HTML encoder: CONFIRMED (commission "Add" item 3).
2. **Can any handle, cursor or key reach a page or form without the handle rule?** No. Key `:25`, cursor `:26`, every
   job handle `:30` and again in `Row` `:93`; pull key `PullPromptPage.cs:18`. All before any text is built.
3. **Is every control that releases a job inside the one POST form with the key; does any GET link release?** Yes,
   inside: per-row `pick` checkbox and `job` submit and the Print selected submit sit between `<form method="post"
   action="/panel/universalprint/release">` + hidden `key` and `</form>` (`HeldJobsPage.cs:45-53`); the pull release
   submit is inside `<form method="post" action="/panel/universalprint/pull">` + `key` (`PullPromptPage.cs:21`). GET
   links written: `/panel/universalprint/held` (Refresh, Try again), `/held?page=<handle>` (More), `/panel/apps`
   (Not now, Stay signed in, Apps), `/panel/sign-out` (the landed sign-out QUESTION page; its POST is landed). None
   names a release path. Commission "Add" item 4: CONFIRMED. (Whether a GET of `/held` stays side-effect free is the
   host's, U6.)
4. **Is the pull dialog's Not now a release in any form?** No: a plain `<a>` to `/panel/apps` in the footer, outside the
   form (`PullPromptPage.cs:22`); no countdown, no script.
5. **Does the error state claim anything a list-read failure does not make true?** "could not be read", "Reading your
   print jobs.", "Try again, or go back", "No print job was released." are true of a failed read. "Your print jobs stay
   held in Universal Print." rests on the plan's section 1 E (DERIVED, not established by a read failure; hold period
   UNMEASURED per Q-C4): finding m2 (Minor). Use is restricted to read failures by summary only (`HeldJobsPage.cs:64-69`).
6. **Are the rows-per-page numbers what the stylesheet gives?** Yes (re-derived above).
7. **Does a new public property trip the secrets census?** No: public properties `Handle`, `Name`, `Pages`,
   `Submitted` (`UniversalPrintViews.cs:25-34`); all others `internal`. Panel.Tests (R07 reads exported types) green
   at 167 = base 167 (STATUS GREEN, `s5-panel-exe`); U21 pins 8 exported types.
8. **Is `PageScan.cs` byte-equal to the module's copy?** Yes (D9 above, by blob id and sha256).
9. **Are the mutants real?** Yes. `gate/mutants_x216.json` (sha256 `fc07a0f2...`, = STATUS) rows 1-13 match the kit's
   table name for name and edit for edit (OLD/NEW read by `python3 -I`); each is one contiguous span. `s5-mutants.out`
   last line `MUTANTS: 13 of 13 MATCH, 13 of 13 undone equal`. Each expected red is decided by its own clause (I read
   the cells): mRowsStandard5 -> U02 `RowsPerPage` equality (`:55`); mKeyUnchecked -> U04 key row BadHandle (`:86`,
   `:90`; log `mt-mKeyUnchecked.log` shows `No exception was thrown` at `:90`, plus U08 `:154`, same rule, both in the
   suite); mNameRaw -> U05 exact row (`:104`); mNoShorten -> U09 77-unit clause (`:176`); mFormGet -> U07 `:127`;
   mPagesPlural -> U06 row 1 (`:116`); mNextDropped -> U10 More (`:186`); mSelectedOutsideForm -> U07 ends-with
   (`:140-141`); mErrorPrimary -> U11 `ftr-r` (`:217`); mPullZeroAllowed -> U14 row 0; mPullSingular -> U12 row 1
   (`:228`); mResultFailTag -> U15 row (1,2) (`:268`); mResultZeroAllowed -> U16 row (0,0) (`:278`). No mutant's only
   red is decided by another clause. The mutant builds are ~0.8 s each (`mb-*.log`, `mc-*.log`, 465 bytes: two
   `->` lines, `0 Warning(s)`, `0 Error(s)`); that the mutated code was really compiled is proved by the reds themselves.

## Commission "Add" items

- **Red proof honours ANSWER-1:** `logs/s4-redproof.log` (2092 bytes, ended 11:27:08) holds exactly two error lines:
  `UniversalPrintPageTests.cs(5,32): error CS0234: ... 'UniversalPrint' does not exist in the namespace
  'Datasec.Suite.Panel.Apps'` and `(423,20): error CS0246: ... 'HeldJobView'`. Line 5 of the test file at head is
  `using Datasec.Suite.Panel.Apps.UniversalPrint;` (the frozen using). CS0234 only for that namespace on that line;
  CS0246 names a type of THE DECISIONS; no other code. HONOURED.
- **Check (6)'s new program honours ANSWER-3 exactly:** `scratch/checks2.py:93-104`: `EXEMPT` is a closed list of the two
  lines, keyed by (path, line, FULL line), the strings equal to ANSWER-3's; the check counts every ban token on every
  other added line. Its four controls (`Task.Delay`, `var x = """`, line 2 at another path, line 2 with one character
  changed `class=` -> `clasz=`) all `FIRED` (`logs/s7-checks2.log`), and `exempt lines matched 2 of 2`. The old
  `checks.py` is kept. My own grep of the added lines for the ban list prints exactly those two lines (diff lines 591,
  907), control `+var x = """` counts 1. HONOURED. (Matching also on line number is narrower than ANSWER-3 asks; it
  cannot widen.)
- **Encoder on every job/user/count text:** CONFIRMED (Brief 1). **Every release control inside the one keyed POST
  form:** CONFIRMED (Brief 3).

## Stall (11:28:23 to about 12:43) and evidence

- Before the stall: `s1-*` (to 11:15:17), `s4-build1` (11:18:38), `s4-redproof` (11:27:08, a complete build: rc 1, both
  error lines, `Time Elapsed 00:00:01.26`). None touched by the stall.
- The first compile pass (started 11:30, row 1 BLOCKED on slots, no build ran) is quarantined
  (`_quarantine/answer2/`); the re-run is 12:47:39 to 13:00:01. Everything after it (green, mutants, chain, checks,
  push, hosted) is 13:02 or later (`ls -lT`).
- **No evidence rests on a stalled run.**

## Hosted run (re-read)

Run `47018463589` (GET `actions/runs`): head `46d49f7f...`, event push, attempt 1, completed success, branch
`b2531c/x216-up-pick-page`. Check runs at the head (GET): linux, windows, secret-scan, rules, each `completed success`;
no other. From the seat's saved job logs (escape codes stripped, `grep -i`): linux `total: 4437` x2, `skipped: 4`,
`failed: 0`, `GUARD: clean (40 files)`, `(38 files; edition oxpd1)`; windows `total: 4437` x2, `skipped: 21`,
`failed: 0`, `GUARD: clean (41 files)`, `(39 files; edition oxpd1)`; rules `Ran 146 tests`, `UNIT-TEST FLOOR: ran 146,
floor 146`, `RULES: clean (1037 files)`; secret-scan `no leaks found` x3, the two `leaks found` lines are its planted
controls (`PLANTED-CONTROL secret-scan: rc 1`). Kit arithmetic: 4401 + 36 = 4437, 1027 + 10 = 1037; skipped, guards,
unit, floor unchanged. EQUAL.
Lane executable `Total: 37` (= 1 + 36); 14 `[Fact]` + 8 `[Theory]` x 22 rows = 36 (cells read at head). EQUAL.
**CodeQL: NOT RUN at this head** (no pull request exists; the branch push produced four check runs only). It is the
pull request's check.

## Findings

No Blocker. No Major.

- **m1 (Minor)** `src/Datasec.Suite.Panel/Apps/UniversalPrint/HeldJobsPage.cs:45-53` with `UniversalPrintLayout.cs:35`
  (instrument: reading the frozen markup; HTML form-submission semantics, GENERAL KNOWLEDGE). A row's own Print button
  (`name="job"`) submits the SAME form as the tick boxes, so a press of one row's Print also sends every ticked `pick`.
  The views, Paths summary and README do not say which wins; the host (U6) must define it (e.g. `job` present = release
  that one only) and a cell must pin it there. Not a defect of this rendering-only change; carried to U6.
- **m2 (Minor)** `src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintStrings.cs:121` (`JobsStayHeld`, shown by
  `HeldJobsPage.RenderListUnavailable`, `HeldJobsPage.cs:81`). "Your print jobs stay held in Universal Print." is not
  made true by a failed read (a held job may have expired; the hold period is UNMEASURED, Q-C4). Frozen text, Tuesday's
  choice; flag for the product wording at U6 or a later round.
- **i1 (Info)** `UniversalPrintPaths.cs:3-4` says "Every address a Universal Print page links to or posts to" is under
  `/panel/universalprint/`; the pages also link `/panel/apps` and `/panel/sign-out` (`PullPromptPage.cs:22`,
  `ReleaseResultPage.cs:20`). Same wording as landed `Apps/Teams/TeamsPaths.cs:4` (base `d4b212aa`); read as "every
  address of this app".
- **i2 (Info)** `HeldJobsPage.Render` does not refuse two jobs with the same handle; the handle table is U6's.
- **i3 (Info)** Commit subject ends `...; cells` (182 characters, reads truncated). The squash title is Tuesday's
  (landing.txt below).
- **i4 (Info)** CodeQL not run at this head (no pull request). Run on the pull request before landing.
- **i5 (Info)** The layout arithmetic and `.cb` on a native checkbox are UNMEASURED on the device (README `## Limits`
  says so).
- **i6 (Info)** STATUS `## DEVIATIONS` (lines 197-204) does not name `2026-12-03_NOTICE_gh-reads-again.md`; the
  seat never ended `BLOCKED: gh token unreadable`, and COMMIT AND PUSH (line 188) records that `gh auth status` read
  the token again at 13:16, so the notice's condition never arose. Records only.
- Seat's DEVIATIONS checked: ANSWER-1/2/3 recorded; three extra assertions (U13 classes, U16 NotNull,
  worst-case values) add strength, weaken none; frozen labels and assertions otherwise unchanged (read).

GATE B2540: GO WITH FINDINGS @ 46d49f7
