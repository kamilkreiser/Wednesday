STARTABLE: YES — lane E (OXK, seat X270) kit drafted at OXPd main 06cfc211 (unchanged since the commission); 7 files, 17 frozen edits, 2 new cells, 3 mutants; queued for the next free heavy slot behind X266/X267

# B2636E drafter report (commission B2636, lane E = OXK, seat X270)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2636E_SEAT-X270_oxpd2-panel-root-texts-r03-and-large-list.md` (66133 bytes, 9 unfilled slot lines: S1 to S8 and READ-WHOLE). Sidecar beside it: `.measured`, 127 claims, 127 measured; `stamp_check.py <kit>` rc 0 (output `fleet/state/s411/d2636e/stampcheck.out`). Seat reading total about 150 KB (kit 66, CLAUDE.md 12, edits program 17, expected diff 16, the two READMEs 11, source pages about 25, kit X216 sections about 15).

## DIFFERENCES FROM THE SWEEP (B2630's OXK row), read at source
1. **280 has nothing left for this lane.** The sweep's "280 R03 parts (CARRIED)" and "the shell parts of 280": R03 already refuses a named colour and a colour of more than six digits (`PageRuleTests.cs:84`-`:88` at 06cfc211) and the script is plain literals with a line-feed cell (`PanelAssets.cs:15`-`:29`, F09): pull request 175 did both (BACKLOG item 280's own 2026-12-05 evidence line says so). 280's remaining part (the landed pages' restyle) is the app pages', not OXK's. No edit for 280.
2. **290's "other ten" is half right.** The ten signed-in states are the ones with the shell's header; ALL 14 carry the shell's head and closing lines (DERIVED from `States/StatePage.cs:97`-`:123` against `PanelShell.cs:56`-`:75`). The fix splits the sentence and adds cell Y12 (the landed Y07 reads the Loading state only).
3. **New finding not in the sweep or BACKLOG:** `States/README.md:38`-`:39` "no caller exists yet" and `:49` "A caller of any state page" are false: `Apps/UniversalPrint/HeldJobsPage.cs:72` (`RenderListUnavailable`) calls `StatePage.Render`. `grep -c RenderListUnavailable` over BACKLOG = 0 (control `states README` 4). Folded into this lane as D3 / Q-D3. That method's file belongs to lane F (X271); I did not read lane F's kit.
4. **332 (module half) is the same lines as 297's page-list part.** BACKLOG item 332 (open) names the module README's Pages list (no Hub, Common or Universal Print folder). The sweep's OXK row does not list 332; folded in (D4 / Q-D4). The Hub README half of 332 stays with OXH.
5. **297's scanner sentence is wider than "UP missing":** eight `PageScan.cs` copies in two forms (Panel, Hub, Common, Universal Print: allows `div`, `h3`, `b`; Mailflow, OneDrive, SharePoint, Teams: `div` only). The README names only the Panel copy and the four app copies.
6. **287's shell half needs F08 changed:** `PanelStyle.DesignSystem` is pinned to the design system's bytes by F06, so the class goes in `PanelStyle.Shell`; F08 asserts every Shell selector is `a.hb`, so F08 changes (two lines out, three in).
7. **Base:** the sweep measured at bc60ff07; main is now 06cfc211 (pull request 188, `build/**` and `.github/**` only); no OXK path moved. main still 06cfc211 at 13:51:14, open PRs 0.
8. **A heavy lock is held now:** `.tools/wave1-heavy.lock.d` exists at 13:43:45 (X266/X267). Not a refuse.

## BLUF
- 319: R03 gains the row `a{color:#0D293C /* navy */}` -> no finding, plus control `a{color:#0D293C navy}` -> finding. Mutant `mCommentsKept`.
- 290: the states README sentence is split; new Fact Y12 covers all 14 states at 3 profiles. Mutant `mSignedOutHead`.
- 297 + 332 (module halves): the Pages list names Universal Print, Common and Hub; the scanner sentence names both forms and all 8 copies.
- 287 (shell half): `.p-l .lst.lst-full { right: 0; }` goes in `PanelStyle.Shell`. F08 is updated and new Fact F10 added. No page writes the class (that is lane OXA's job). Mutant `mFullListSplit`.
- D3: the states README's caller sentences are corrected.
- Counts: Panel.Tests Total = BASE's + 2. Hosted 4985 -> 4987 (PREDICTED). Rules 1125, unit and floor 161.
- Gate: G2. Builder: Opus C2. Round 1 of 2.
- **`LauncherPage.cs` is not touched, and neither is `ShellPageTests.cs`.** A later tiles lane (OXHR-T) would not conflict on either file. The only file it could share with this lane is `Panel/README.md`, and only if it rewrites line 14. This lane leaves line 14 unchanged; its first hunk changes line 19, after 4 unchanged context lines (DERIVED from the expected diff).
- 299 not touched. No font change (the product owner's 2026-12-05 ruling, option a).

## FACTS RE-MEASURED (instrument; control)
- main `06cfc211b38c8382502b0045efb6e6af872fcd1d` (`gh api -X GET commits/main`, 13:34:53 and 13:51:14). 7 check-runs success (13:43:10). Push run 47457399500 attempt 1, job logs colour-stripped: linux and windows `total: 4985`, skipped 4 / 21, `failed: 0`, GUARD 48/49 (46/47 oxpd1); rules `Ran 161 tests`, `UNIT-TEST FLOOR: ran 161, floor 161`, `RULES: clean (1125 files)`.
- Tarball of 06cfc211: 1125 files. Its sorted list equals sweep B2630's `tree.txt` (`cmp`). 0 key paths.
- Group: `proto`/`apply` printed `GROUP all: 17 edits in 7 files, 0 new files`. A second apply refused rc 1 at E01 (the control).
- Expected diff: 260 lines, 103 added, 24 removed (grep -c).
- AFTER sha256s are in the kit's THE FILES table.
- Labels: 58 -> 60. `[Fact` 43 -> 45, `[Theory` 15 -> 15, `[InlineData(` 125 -> 125, column-1 0.
- `mutants_c3.py --list` printed `LIST: 3 mutants, 2 suites, 120 cells`, rc 0. Each mutant's OLD occurs once at AFTER and its NEW 0 times.
- `port_r03.py` (my Python port of the C# finder, not the C# itself):
  - with comments removed, the new row and the landed stylesheet both give `[]`;
  - with comments kept (the mutant), the new row gives `['named navy']` and the stylesheet `[]`. So R03 fails only on the new row;
  - the F10 rules read as predicted, and F08's selectors read `['a.hb', '.p-l .lst.lst-full']`.
- Checks on the added lines:
  - words.py `WORDS: clean (1 files)`; its control prints `CONTROL FIRED: 13 of 13`;
  - B-number and seat ids 0 (control 3); `oxpd2` 0 (control 1); non-ASCII, tabs and carriage returns 0; banned APIs 0;
  - rawcheck `RAW-OPENERS TOTAL 0` (control: opener 2, verbatim close 0);
  - gitleaks `no leaks found`; its planted control printed `leaks found: 2`.
- Census over the 7 files:
  - gone at AFTER (0 each): `one shell rule` (3 at BASE), `no caller exists yet` (1), `and so does the copy in each app` (1), `the shell rule is a.hb only` (1);
  - new at AFTER (1 each, 0 at BASE): `All 14 carry`, `One caller exists`, `page scanner (`, `HubFrame`.
- Disjointness (`disjoint2636e.py`, output `d2636e/disjoint.txt`):
  - `pairs 15 overlapping 0` over OXK 34, OXP 17, OXV 5, X267 4, X266 11 (2 of them new files) and the records files;
  - the 7 changed files are all inside OXK; `LauncherPage.cs` is owned by OXK but not changed;
  - 5 controls all `True`.
- Seat id X270: 0 file names in `tuesday/briefs`. Before this kit, its text appeared only in commission B2636 (control `x267` in 6 `.md` files). `matching-refs/heads/b2636e` 0 and `heads/b2636` 0 (control `heads/b26` 14). Briefs folder: `x270|b2636` 0 (control `x26` 23). `.tools`: 0 (control `x26` 9). `heavy-slots` holds `2\n`.
- Toolchain: dotnet `10.0.404` (drive-local), gitleaks `8.30.1`. Model `claude-opus-5-5` (models_latest.json:17). Routing rows: C2 at `:92`, G2 at `:109`.
- Rulings, read with `decision_queue.sh show`, both `ruled`:
  - `datasec-oxpd-panel-font-1205` choice a, ruled 07:29:36;
  - `datasec-oxpd-299-default-options-set-1205` choice a, ruled 11:51:51;
  - `datasec-oxpd-212-mailflow-e34-deviation-1205` was not read: not this lane's.

## D-DECISIONS (Tuesday's defaults, in the kit)
- **D1:** the 287 class goes in Shell (not in the pinned DesignSystem part), and changes only `right`.
- **D2:** the 290 sentence is split, and Y12 is added.
- **D3:** the caller sentences are corrected.
- **D4:** 332's module half is folded in.
- **D5:** 319 gets one row and its control.
- **D6:** no markup changes; the stylesheet grows by 33 bytes.
- **D7:** the launcher is not touched.

## Q-QUESTIONS FOR TUESDAY (each with its default)
- **Q-D1 (STOP-CLASS):** 287's form. Default: the shell class `lst-full`, which no page writes yet, plus F10.
- **Q-D2 (STOP-CLASS):** 290. Default: split the sentence and add Y12 for all 14 states.
- **Q-D3 (STOP-CLASS):** the caller sentences found at source. Default: correct both in this round.
- **Q-D4:** 332's module half. Default: fold it in.
- **Q-D5:** mutants. Default: three rows.
- **Q-D6:** 280. Default: no change (already on main through pull request 175).
- **Q-D7:** gate. Default: ONE G2 gate.
- **Q-D8:** model. Default: Opus C2, round 1 of 2.
- **Q-D9:** names, window and order. Default: X270, branch `b2636e/x270-panel-root-texts-r03-and-large-list`. READY at Step 0 + 150, push by Step 0 + 135. Queued for the next free heavy slot behind X266/X267.

## CHAIN INPUTS (DRAFTER_RULES measured-literals 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | kit, Stamp S1-S8 | Tuesday |
| 1 | `<src>`, heavy.py, origin, S2 numbers | drafter scratch; Tuesday S8; GitHub; stamp |
| 2 | files at BASE, edits program, expected diff | Step 1 clone; `<src>` |
| 3 | restored+built BASE, edits program, mutants json, empty keep-compile | Steps 1, 2 |
| 4 | tree after group, compiled, rows undone | Step 3 |
| 5 | green tree, empty keep | Step 4 |
| 6 | tree after mutants, expected diff | Steps 5, 1 |
| 7 | staged tree, words.py, message file | Steps 6, 1 |
| 8 | commit, origin/main, hosted3.py, S2 numbers | Steps 7, 1, stamp |

## UNMEASURED
- **No C# was compiled.** This covers the 3 changed test files, PanelStyle.cs, and the 3 mutant texts. `TreatWarningsAsErrors` is on, so xunit analyzer warnings would also fail the build. The kit's Step 3 compile pass is the first compile, and an error there is a STOP question to Tuesday.
- **No tests were run.** The local Panel.Tests total at BASE is unknown (the hosted logs print no per-project count). Every test number in the kit is PREDICTED.
- The `$0` substitution in `mCommentsKept`, and CSS specificity, are GENERAL KNOWLEDGE, not measured.
- How the panel browser draws `lst-full` is unknown: no browser or device was used.
- Whether lane F (X271) renames or removes `HeldJobsPage.RenderListUnavailable` is unknown. The kit's rebase rule STOPs if the call is gone.
- `repo_rules.py` was not run on the AFTER tree: it needs a git work tree. The seat runs it at Step 6.
- Each lane's run time is DERIVED: about 75 minutes of heavy work.

## OUTSIDE-THE-FENCES DISCLOSURE
- **Writes:** only the kit, its `.measured`, this report, and scratch under `fleet/state/s411/d2636e/`. Superseded scratch copies were moved into that folder's `_quarantine_1/`, not deleted.
- **Not done:** no `/tmp` and no `cd`. No build, test, az, docker or ssh. No GitHub or Jira write. No `decision_queue.sh list`.
- **GitHub reads:** `gh api -X GET` only, under OXPd's GH_CONFIG_DIR. This included 3 job logs, which needed `--allow-escape-sequences` to save; I stripped the colour codes before saving.
- **Project reads (read only):** BACKLOG.md, CLAUDE.md, `.tools/` (listing, `heavy-slots`), the Briefs listing, and `dotnet --version`.
- **Other kits:** I read kit B2631A (X266), only its owned paths, and kit B2631B (X267) whole, as the form. I did not open any kit, report or scratch of lanes D or F.
- **Ledger:** I read only the headlines of the 2026-12-04 and 2026-12-05 rows in `_ledger_laptop_datasec.md`. The kit already guards against the rows that touch kits (the B-number fill-in, and the `"""` false positive).
- The project-only gitleaks control file was copied with `cp -n` from X267's scratch and never printed.

LAST READ: Sat  5 Dec 2026 13:51:14 AEDT
