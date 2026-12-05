# VERDICT B2646: G2 gate of X270 (lane E of B2636: panel root texts, R03 row, Large list class; kit B2636E), round 1 of 2, PR 193, NOT LANDED

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 17:04:43 AEDT, last GET 17:10:24 AEDT (`pulls/193`, `commits/main`), written about 17:12 AEDT 2026-12-05.
Head `fc469dffbf60110854c1829a58e00d1a7245135f` on `b2636e/x270-panel-root-texts-r03-and-large-list` (PR 193 open, not draft, 1 commit, +103 -25, 7 files). One parent `4d75e7a5`.
Main is `4d75e7a580eb43745c876828afac6d5aab1adb84` at 17:04:53, 17:08:15, 17:09:30 and 17:10:24 (unchanged; ahead 1, behind 0).
`mergeable` true. `mergeable_state` read `blocked` at 17:04:53 and `unstable` at 17:08:15 while the PR's checks ran, then **`clean` at 17:09:30 and 17:10:24**.
I confirmed GH_CONFIG_DIR with `ls -d` only and read no file in it. I fetched tarballs of the head and base 4d75e7a5 by `gh api -X GET .../tarball/<sha>` into `fleet/state/s418/g2646/{head,base}` (1127 files each).
`diff -rq` base..head lists exactly the 7 paths of THE FILES, all modified. `diff -ruN` is saved as `evidence/head.diff` (260 lines). I read it whole.
Read whole: this commission; the B2641 commission and VERDICT (the form); kit B2636E (241 lines, Stamp S1 to S8 included); X270's STATUS (190 lines); the PR 193 body; the lane's `s5-mutants.log` and the three `mt-*.log`.
Read at head: `PageRuleTests.cs:186`-`:243` (the finder), `StatePage.cs:70`-`:144`, `PanelShell.cs:40`-`:80`, `ShellFrameTests.cs:225`-`:262` (`Rules`, `Selectors`), `StatePageTests.cs` constants (`:13`-`:54`), `HubFrame.cs:1`-`:60`, `HeldJobsPage.cs:60`-`:90`, the states README whole, the module README `:1`-`:35`.
Read only from kit B2636F: the lines naming `RenderListUnavailable` (`:37`, `:45`, `:66`) and its seat-tools' expected diff and edits program.
I took and touched no `wave1-heavy.lock.d*` folder. I used no git verb in any project checkout. I wrote nothing outside this folder and my scratch.

## Answers: THE G2 BRIEF (kit FOR TUESDAY)

1. **R03's new row fails ONLY when comments are kept.**
   - The finder (`PageRuleTests.cs:197`-`:239`) has three passes. The `#` pass sees the row's `#0D293C` followed by a space (no finding). The style-word pass finds none of the eight words in the row. Only the named-colour pass reads `navy`, and that pass reads `Comment.Replace(css, " ")` (`:215`).
   - So `a{color:#0D293C /* navy */}` is clean only by the removal of comments. Its control `a{color:#0D293C navy}` fires through the same pass.
   - `mCommentsKept` (`" "` -> `"$0"`): R03 red at `PageRuleTests.cs(91,0)`, the new row, with `Collection: ["style: a named colour navy"]`. `Total 170 Failed 1`, so no other cell (`mt-mCommentsKept.log`). The landed `:89` row and the stylesheet row stay clean, because their comments sit outside every block.
2. **Y12 pins all 14 states' head and closing lines and the header of each kind.**
   - It asserts `Enum.GetValues<StateKind>().Length == 14`. At each of the 3 profiles it checks three things:
     - lines 0 to 9 equal `PanelShell.Render(profile, "Drive", <the state's encoded name>, "", "", "")`'s lines 0 to 9;
     - the last four non-empty lines are equal;
     - line 10 equals the shell's header (signed in) or the constant `SignedOutHeader` (signed out).
   - It counts 30 signed-in and 12 signed-out renders.
   - `StatePage.cs:99`-`:108` and `:120`-`:123` write the same lines as `PanelShell.cs:56`-`:65` and `:72`-`:75`.
   - `mSignedOutHead` turns Y12 red at `:383` (the viewport line, a signed-out state) while Y07 and Y02 stay green (`Failed 1`).
   - **Measured by me:** a closing-line mutant `gSignedOutTail` (signed-out states write `</body >`) turns Y12 red at `:384` (the TakeLast(4) assert), plus Y03 x3 (the page rules). So the closing half is not vacuous either (`evidence/g2646_extra_mutants.out`).
3. **`lst-full` takes only the Large split away, and F06 is green.**
   - The rule `.p-l .lst.lst-full { right: 0; }` sets `right` only. It is scoped under `.p-l`, so it does nothing at Standard or Compact.
   - Its selector has one class more than the design system's `.p-l .lst` (`PanelStyle.cs:204`, the only other `lst` rule in the file). It comes after it: `PanelAssets.Stylesheet` = DesignSystem, Shell, Legacy. Specificity is GENERAL KNOWLEDGE; how the browser draws it is UNMEASURED (OUTSIDE THE FRAME (i)).
   - `PanelStyle.DesignSystem` is not in the diff, and F06 is green in my run and both hosted runs.
   - `mFullListSplit` turns F10 red ("0" vs "500px"). Two mutants of mine also turn F10 red:
     - `gFullListExtra` (a second declaration, `left: 0`) fails its `Assert.Single` at `:217`;
     - `gShellFirst` (Shell placed before DesignSystem) fails its order assert at `:215`, with F06 also red.
   - F08 now pins exactly `a.hb` and `.p-l .lst.lst-full`. That is stronger than the removed `NotEmpty` + `All == a.hb`.
4. **Each README and summary sentence the lane wrote is true at the head.**
   - **Pages list vs folders:** the folders are `Apps/{Common,Mailflow,OneDrive,SharePoint,Teams,UniversalPrint}`, `Hub`, `States`. Every one is named, and each named folder has a README.
   - `HubFrame` (`Hub/HubFrame.cs:6`-`:11`) is "the shell's frame byte for byte but for its header, which is the signed-out header of the state pages". The README line is true (`evidence/pages_list.out`).
   - **Scanner sentence vs the eight copies:** `find` gives 8 `PageScan.cs` files in two forms. `289e2dd2c6af` is in Panel, Hub, Common and UniversalPrint, and allows `div`, `h3`, `b`. `b550681f8f0e` is in Mailflow, OneDrive, SharePoint and Teams, and allows `div` only. The forms differ in the summary and that one tag line (`evidence/scanner_copies.out`).
   - **Caller sentence:**
     - `grep -rn -F 'StatePage.Render('` over `src` finds 1 hit, `Apps/UniversalPrint/HeldJobsPage.cs:72`, inside `RenderListUnavailable` (`StateKind.ServiceUnavailable`).
     - `MessageDialog` outside `States/` finds 0 (control: 2 files inside `States/`).
     - No Server file names `HeldJobsPage`, `RenderListUnavailable` or `StatePage.` (0; control `SitesPage` 3). So "No page of this folder is served by the host yet" still holds (`evidence/caller.out`).
   - The PanelStyle/PanelAssets summaries ("the shell's two rules", "one class more ... and after it") are true by the source.
5. **No old sentence survives.**
   - Over the 7 head files: `one shell rule` 0, `no caller exists yet` 0, `and so does the copy in each app` 0, `the shell rule is a.hb only` 0. `All 14 carry`, `One caller exists`, `page scanner (` and `HubFrame` are 1 each.
   - Over the whole head `src` and `tests`, the four old phrases plus `the other ten do` give 0 hits. Control: the same grep over base prints 5 hits.
   - But one OLDER sentence of the same README is stale at the head: m1.
6. **Hosted run and CodeQL:** see CHECKS.

## Answers: the commission's questions

1. **The 25th removed line is `src/Datasec.Suite.Panel/README.md`'s old `- SharePoint, Teams and Mailflow, under ...` line.** Its content starts with `- `, so its diff line is `-- SharePoint ...`.
   - A count of the form `^-[^-]` skips it. My own naive count reproduces the kit's figure exactly: 24 by `^-[^-]`, 0 by `^-$`. A hunk-aware parse gives 25 over both the head diff and the kit's expected diff (README `-10`: 2 + 3 + 3 + 2; `evidence/counts.out`).
   - **It changes no claim of the lane.** The 103 added lines, the census, the THE FILES hashes and the byte-equality are all unaffected. The line is E01's frozen OLD, and it is applied identically.
2. **The seven files at the head's tree hash to THE FILES' AFTER values: 7 of 7.**
   - Values: `57e64385`, `60d2abda`, `53a87050`, `fb7f0c06`, `fcac95c8`, `c41f2d59`, `1fb7262f`, each compared whole.
   - BASE hashes: 7 of 7. Line counts `97 53 312 37 243 487 305`: 7 of 7. Control: one changed byte differs.
   - The kit's `x270_b2636e_expected.diff` (sha256 `a4ad253b...` = THE TOOLS) applied by `patch -p1` to a copy of base gives rc 0 and no reject. It is `cmp`-equal to the head for all 7 files, and `diff -rq` over the copied `src` and `tests` trees shows 0 differences (`evidence/after_hashes.out`, `evidence/expected_applied.out`).
   - S4 (A)'s condition is met.
3. **PR 192 and PR 193 are disjoint by path, and neither squash needs a re-run for the other.**
   - PR 192 (head `439ed6bd`, base 4d75e7a5) changes `src/Datasec.Suite.Server/Panel/MailflowRoutes.cs` and `tests/Datasec.Suite.Server.Tests/PanelMailComposeCellTests.cs`. PR 193 changes 7 paths under `src/Datasec.Suite.Panel/` and `tests/Datasec.Suite.Panel.Tests/`. They share 0 paths.
   - Neither file of PR 192 (fetched at its head) names `PanelAssets`, `PanelStyle`, `Stylesheet`, `lst-full`, `StatePage`, `StateKind`, `ShellFrame`, `PageRule` or `HeldJobs` (0 each; controls `PanelHtml`/`MailCompose` 9 and 14). None of this lane's 7 files names `MailflowRoutes`, `MailCompose` or `Datasec.Suite.Server` (0 each).
   - The one Server.Tests reader of the stylesheet, `PanelCellTests.cs:611`, compares to `PanelAssets.Stylesheet` itself, not a fixed text, and is in neither PR (`evidence/pr192_cross.out`).
   - Whichever lands second gets a merge tree that differs from its tested merge only in the other PR's disjoint files. Main's push run after each landing is the confirmation, as at B2641.
4. **Lane F's kit renames and removes nothing of `RenderListUnavailable`.**
   - Kit B2636F names it 3 times. Twice it is a control count (`:37`, `:45`), and once it says where the method sits after its group (`HeldJobsPage.cs:121`, `:66`).
   - Its expected diff (`s411/d2636f/seat-tools/x271_b2636f_expected.diff`) touches it in exactly one +/- pair (`:24`/`:25`). That pair is the class summary's `<see cref="RenderListUnavailable"/>` line, and the cref is KEPT with a sentence appended.
   - No +/- line names `StatePage` (0). The edits program names the method twice: that edit's OLD and NEW (`evidence/laneF_kit.out`).
   - So the states README's `HeldJobsPage.RenderListUnavailable` stays true after lane F as drafted. Tuesday's S1 read the same.

**PR 193 body against the diff and STATUS.**
- True:
  - the pr_body_facts block, per file and per hunk (my diff gives the same `+/-` per file);
  - COMPILE PASS and MUTANTS lines (STATUS, `s5-mutants.log`);
  - the `s6-solution` and HOSTED lines (STATUS);
  - "Base 4d75e7a5 = main" (true at every read);
  - "Disjoint by path from ... (192)" (answer 3).
- The body uses the word "Seat's" (I5).

## CHECKS

- **CHECKS: 12 of 12 completed success at 17:09:30 AEDT**, every one on head `fc469dff` (`evidence/checks2.out`):
  - push run 47486243807 (linux, windows, rules, secret-scan);
  - pull_request run 47486992543, attempt 1, on the merge commit `e967e02 Merge fc469dff... into 4d75e7a5...`. Linux and windows each logged `total: 5050` twice, `failed: 0`, skipped 4/21, GUARD 48/46 and 49/47. Rules logged `Ran 161 tests`, `UNIT-TEST FLOOR: ran 161, floor 161`, `RULES: clean (1127 files)`. Secret-scan logged `no leaks found` x3, and there are 0 CELL-WATCH lines (`evidence/pr_joblogs.out`);
  - CodeQL Analyze (actions), (python), (csharp);
  - `CodeQL` (github-advanced-security): success, "No new alerts in code changed by this pull request".
- At 17:08:15 linux, windows and Analyze (csharp) of the PR runs were `in_progress`. All were done by 17:09:30.
- Code-scanning analyses for `refs/pull/193/head`: csharp, python and actions, `results_count` 0 each, commit fc469dff. Open alerts on the PR ref: 0.
- Mergeable state: **`clean`** (17:09:30, 17:10:24).

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `src/Datasec.Suite.Panel/README.md:6`-`:9` (the intro, untouched landed text in a file this lane edits) | "it serves no scan page of SharePoint or Teams, no Mailflow new-email form" is false at the head and at base 4d75e7a5 since PR 191: `ServerHost.cs:214` maps `MailflowPaths.Compose` to `ComposePageAsync`, and `TeamsRoutes.cs:199` renders `ChannelScanPage`. No kit edit or census covered it; the lane's own sentences are true. | Not a fix-round item (frozen lane, no behaviour). For records: the next text change of the module README names the served compose form and Teams channel scan. |
| I1 | Info | Kit BLUF 1 "24 removed" | The README's `-- SharePoint ...` line is skipped by a `^-[^-]` count; 25 is right (Q1). | No action. |
| I2 | Info | Y12 title | The test computes the expected title by the product's own path (`PanelHtml.Text(StateStrings.Get(StatePage.NameOf(state)))`), so Y12 pins "the same title in both pages", not the name text. The names are pinned elsewhere (`StateStrings`); not re-read. | Records only. |
| I3 | Info | R03 scope | The `#` and style-word passes still read the text with comments (FACT 1, by design): a comment holding `#fff` or `rgb` would fire. The new row is about the named-colour pass only, as 319 asks. | Records only. |
| I4 | Info | `States/README.md:51` | "A caller of any state page but the one above or of the dialog" reads ambiguously (is "or of the dialog" an exception or an item?). It is true either way, because the dialog has no caller (`:41`). | Next text change may add a comma. |
| I5 | Info | PR 193 body | Carries "Seat's results"; no B-number, seat id or `oxpd2` (0; control `_B2636_ _X270_` counts 2). The commit message is clean: subject 298 characters, ASCII, plus one `Co-Authored-By` line; author and committer on the company domain; one parent. 7 of main's last 40 subjects are 298 characters or more (max 345). | Pick the squash message (subject + `Co-Authored-By`) at landing. |
| I6 | Info | Reviewer deviation | My green run of the 8 Panel test executables was launched in the same command whose `uptime` printed load1 25.31. That spike followed my own solution build (load1 3.84 at 17:07:25); the commission says to skip a run over 20. The run took about 0.07 s per executable and all were green. My mutant runs came after load1 fell to 17.22 and 16.00, each checked in-process. | Recorded; the hosted runs (5050/0 both legs) stand without mine. |
| I7 | Info | mergeable_state | `blocked` (17:04:53) and `unstable` (17:08:15) while the PR checks ran; `clean` from 17:09:30. Transient. | No action. |

Counts: Blocker 0, Major 0, Minor 1, Info 7.

## FOUND / TESTED / HOW

- **FOUND:**
  - One commit on 4d75e7a5 changing exactly the 7 owned paths, each byte-equal to THE FILES' AFTER and to the kit's expected diff applied to base.
  - R03's new row is decided by the removal of comments alone. Y12 pins head, closing and header lines for 14 states x 3 profiles. `lst-full` changes only `right` at Large, with F06 green.
  - The page-list, scanner and caller sentences are true at the head, and every old sentence is gone.
  - Disjoint from PR 192. Lane F keeps the method.
  - 12 of 12 checks and CodeQL success, 0 alerts, mergeable `clean`.
  - One stale older sentence in the module README's intro (m1).
- **TESTED:**
  - Scratch copy of the head: restore `--locked-mode` rc 0; solution build `0 Warning(s)`/`0 Error(s)`.
  - The 8 Panel test executables: Panel 170, Hub 43, Common 61, UniversalPrint 65, Mailflow 49, OneDrive 63, SharePoint 69, Teams 45, all `Failed: 0` (see I6).
  - Three extra mutants of mine (`gSignedOutTail`, `gShellFirst`, `gFullListExtra`): each red on its expected cell, each undone equal True, and Panel.Tests 170/0 after.
  - Hash recomputation of the lane's 3 mutant before-hashes against the head: 3 of 3 equal (`evidence/mutant_hashes.out`).
  - Hashes, `patch -p1` + `cmp`, hunk-aware counts, folder/scanner/caller greps.
  - GETs: `pulls/193` (three times), `commits/main` (four times), the commit, 40 main subjects, check-runs (twice), 4 PR job logs, code-scanning analyses and alerts, `pulls/192`, its files and its two files' contents at its head.
- **NOT TESTED:**
  - The whole solution locally, including Server.Tests' `PanelCellTests` (the hosted merge run read instead: 5050/0 both legs).
  - The lane's publish, guard, unittest, rules, gitleaks and `words.py` (not re-run; STATUS and hosted read).
  - The lane's compile-pass logs beyond `s3-cb-mCommentsKept` and `mb-mCommentsKept`.
  - How the panel browser draws `lst-full` (no browser, no device).
  - PR 192's own correctness (gate B2645's).
- **HOW:**
  - `gh api -X GET` under OXPd's GH_CONFIG_DIR. `diff -rq`/`diff -ruN`, `shasum -a 256`, `patch -p1`, `cmp`, `sed -n`, `find`.
  - `/usr/bin/grep -i` with controls: old phrases at base 5; `MessageDialog` inside `States/` 2; `SitesPage` in Server 3; `PanelHtml`/`MailCompose` in PR 192 9/14; ids control 2; one-byte hash control True; planted-differs control True.
  - `python3 -I -B` over my copies.
  - The drive-local dotnet 10.0.404 only in `fleet/state/s418/g2646/run`, with `TMPDIR` and `DOTNET_CLI_HOME` there, after `LC_ALL=C uptime` (load1 3.66, 3.84, 25.31 (I6), 17.22). No lock folder was taken or touched.
  - Nothing was written in any project, there was no GitHub, Jira, mail or board write, and nothing was deleted. Evidence is in `evidence/`.

GATE B2646-X270: GO WITH FINDINGS @ fc469df
