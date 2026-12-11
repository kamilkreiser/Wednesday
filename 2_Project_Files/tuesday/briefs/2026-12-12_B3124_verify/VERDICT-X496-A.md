# VERDICT X496 Reader A (commission B3124): comment-only change, Panel.Tests summaries

Subject: datasecau/OXPd_2, branch b3122a/x496-oxpd-pnl-panel-summaries at a4c4c7fa33e2669071cc370be977fd2310befaa1. Read by GET (read verbs only). Written Sat 12 Dec 2026, AEDT (clock from `date` at write time, 03:2x).

## 1. Branch and diff (re-read by GET)
- compare fc48e96c...a4c4c7fa: ahead 1, behind 0, 2 files:
  - tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs +2 -1
  - tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs +1 -1
- Check-runs on a4c4c7fa by GET: secret-scan, windows, rules, linux = completed success (4 runs, no others).
- Raw files at a4c4c7fa: `git hash-object --no-filters` PST ce8d0d08d8ac46dc185e17393707ebcc289ca71b (662 lines), SFT ab6a30416ab2f0229e0c9b88f94e38dfab6986e1 (331 lines) = the kit's FINAL blobs.
- Whole diff (GET patches):
```
PlaybookStyleTests.cs  @@ -336,7 +336,8 @@
-    /// @media block; PB12 pins the stylesheet free of @media, !important, longhands and bounds on them.
+    /// @media block; PB12 pins the stylesheet free of @media and !important, and the selectors PB11 reads free of the
+    /// longhands of the sides it reads (margin-top, margin-left, padding-left) and of the four min- and max- bounds.
ShellFrameTests.cs     @@ -223,7 +223,7 @@
-    /// their links. After the render, and after a render that throws, a page links every app again; a null argument is refused.
+    /// their links. After the render, and after a render that throws, a page links Teams again; a null argument is refused.
```
- Owned paths: the 2 files are exactly the kit's OWNED (PST, SFT). No other path. No csproj, lock or solution file.

## 2. Comment-only
Every +/- line in both patches begins, after blanks, with `///`; no non-comment token changed (read from the printed patches). The raw files carry no non-ASCII byte (grep -P over both: 0). Commit message and added lines carry no seat id, B-number or person name.

## 3. Central question: does each comment say what the code beside it does at a4c4c7fa?
PST (item 497), summary of PB11 (PlaybookStyleTests.cs 331-341), code described:
- L42 `FitSelectors = [".frame", ".lts", ".lts li", ".cnt", ".rail", ".rl-b", ".rl-so"]`
- L44 `FitLonghands = ["margin-top", "margin-left", "padding-left", "min-width", "max-width", "min-height", "max-height"]`
- L43 `Unread = @media|!\s*important`, applied by FitFindings to the whole comment-stripped sheet (L620: `Unread.Matches(Comment.Replace(css, " "))`): so "PB12 pins the stylesheet free of @media and !important" is TRUE (whole sheet).
- FitFindings L626-631: for each rule-group selector equal to a FitSelectors entry, plain or prefixed `.p-s `/`.p-c `/`.p-l `, any declaration whose name is in FitLonghands is a finding: so "the selectors PB11 reads free of [margin-top, margin-left, padding-left] and of the four min- and max- bounds" is TRUE: three side longhands + four bounds = the 7 names.
- PB11 reads (L350-372): `.frame` width/height, `.lts li` width/height/margin(side 0 top, side 3 left), `.lts` padding(side 3 left), `.cnt` top/bottom, `.rl-b` width/height/margin top/left, `.rail` top/bottom/width, `.rl-so` bottom: every FitSelectors entry is read; margin top, margin left and padding left are exactly the shorthand sides it reads. So "the sides it reads" is TRUE.
- Consistency with the preceding sentence ("Its reader does not read a longhand, a min- or max- bound ...") holds. PB12 test body L389-392 plants each of selector x longhand x 4 prefixes = fires once: matches. L394 control `.x, .lts li { margin: 1px; } .y { margin-top: 1px; }` empty (a longhand on a non-read selector `.y` passes): consistent with "the selectors PB11 reads".
- The old text "longhands and bounds" without the list/scope was the misstatement (a `margin-bottom` on a read selector passes); the new text names the list and the scope. Item 497's own close clause ("until PB11's summary names only the longhands PB12 bans") is met. Q1 (a) was used (not the gate's loose "the longhands it reads"); the choice is the kit's S4 ruling.

SFT (item 500), F11 summary (ShellFrameTests.cs 224-228), code described:
```
L240  // Control: after the render, and after a render that throws, the page links Teams.
L241  Assert.Equal(1, Count(Page(PanelProfile.Standard).Html, "href=\"/panel/teams/joined\""));
L242  Assert.Throws<InvalidOperationException>(() => PanelRail.Render(new HashSet<PanelApp> { PanelApp.Teams }, () => throw ...));
L243  Assert.Equal(1, Count(Page(PanelProfile.Standard).Html, "href=\"/panel/teams/joined\""));
L244  Assert.Throws<ArgumentNullException>(() => PanelRail.Render(null!, ...)); (+ L245 second null arg)
```
The control counts the Teams link only, after a render and after a throwing render; the null arguments throw ArgumentNullException. "a page links Teams again; a null argument is refused" is TRUE. "Universal Print ... not a link" (L225) is pre-existing and stands (the cell's first half counts 7 `class="rl-b`, 3 named links, Teams as a non-link mark; it does not itself assert Universal Print, as before). Item 500's close clause ("until the summary says what the cell checks") is met.

No comment misstates its code. No Major.

## 4. Who decided
No changed line attributes a ruling to Kam or the product owner (grep of both files for Kam / product owner / ruling: none in the changed lines; the diff lines hold none). Nothing to match against CLARIFICATIONS. Commit message attributes nothing either (the subject and bullets cite BACKLOG items 497 and 500; the trailer is the tool attribution line).

## 5. Relayed gates (from the seat's STATUS; RELAYED, NOT RE-RUN by this reader)
| Item | Kit prediction | STATUS (relayed) |
|---|---|---|
| Panel.Tests total | S0p unchanged | BASE 227 -> head 227, failed 0, build 0 Warning(s) 0 Error(s) |
| Whole run | T = 6614 (S2), failed 0 | 6614, failed 0, succeeded 6610, skipped 4 |
| Rules | 1315 | RULES: clean (1315 files); R5 hash half NOT RUN (no supplied-source folder; the rule's own note) |
| Hosted a4c4c7fa (run 48820758103) | 6614 / 1315 / skipped 4 and 21 / unit 168 / floor 168 / guard 50 and 51 | PASS: linux 6614 skipped 4 failed 0; windows 6614 (6593 + 21 skipped) failed 0; guard 50/51 clean; rules Ran 168, floor 168, clean 1315 |
| Comment-only, censuses | per kit step 3 | +2-1 / +1-1, non-comment 0 (control fired 2); old phrases 0 (BASE 1 each), new phrases 1 (BASE 0 each) |
| Mutants | none (no behaviour line) | none run (L1 stands in) |
All equal the kit's predictions. The hosted check-runs (4 success) I read by GET myself.

## 6. Findings
- Blocker: none. Major: none.
- Minor m1 (Info-grade): the PB11 summary now says what PB12 bans but PB12's own summary at PlaybookStyleTests.cs:382 ("the stylesheet holds nothing PB11's reader cannot read") still reads wider than its check (no look for a padding or border on the content box, or a selector of more classes, both named at L337-338 as unread). The seat records it as L2 / FOR TUESDAY, not a BACKLOG item; correct to leave it out of this lane (Q2 (a)).
- Info i1: PB12's longhand ban matches a selector only when it equals a FitSelectors entry plain or under `.p-s `/`.p-c `/`.p-l `; a selector of more classes passes. The new sentence says "the selectors PB11 reads", which is accurate in the sense PB11's reader reads exactly those; the same limit is already named earlier in the same summary.
- Info i2: no ANSWER file exists for kit B3122A in the briefs folder; the kit's S4 Q-rulings (all defaults (a)) were followed (Q1 SPEC words, Q2 out, Q3 own seat).
- Info i3: tick of BACKLOG items 497 and 500 is for a records seat after merge, not done here (the seat's HOLDS).

## PR BODY
Panel tests: two cell summaries say what their cells check

What changed (comment lines only; 2 files, +3 -2):
- tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs: PB11's summary said PB12 pins the stylesheet free of "longhands and bounds on them". PB12 bans only margin-top, margin-left, padding-left and the four min- and max- bounds, on the selectors PB11 reads (FitSelectors, plain or under .p-s, .p-c, .p-l). The summary now says that.
- tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs: F11's summary said a page links every app again after the render. The cell's control counts the Teams link only, and Universal Print is never a link. The summary now says Teams.

Closes: BACKLOG items 497 and 500 (by text; a records pass ticks them).

Printed facts: 1 commit on main fc48e96c; blobs PST ce8d0d08, SFT ab6a3041; every changed line starts with ///; no non-comment token changed. Relayed from the seat's run, not re-run by the reviewer: Panel.Tests 227, failed 0; whole run 6614, failed 0, skipped 4; repo rules clean (1315 files); hosted run 48820758103 PASS (linux and windows 6614, failed 0; rules, secret-scan success).

Limits:
- L1 Text only: no cell can see these lines, so no mutant was run; the proof is the blob match, the comment-only diff and the phrase counts.
- L2 PB12's own summary (line 382) still reads wider than its check (no look for a padding or border on the tile's content box or a selector of more classes). Not a BACKLOG item; not in this change.
- L3 The other fix shape for item 497, PB12 widened to every margin and padding longhand with planted controls, is a cell change; not in this change.
- NOT RUN: any device, tenant, Azure or service action. Rules R5 hash half not run in the seat's clone (no supplied-source folder).

VERDICT B3124A: GO
