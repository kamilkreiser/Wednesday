# VERDICT B2588: G2 gate of X243 (OXPd panel common pages follow-up: B2585 F1, F2, F5, F6), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 18:46:11 AEDT, end 18:49:32 AEDT 2026-12-04 (last `date` before writing).
Head `5fd08c66d09f7201a22ab8d074ebb11b5c852ae7` on `b2586a/x243-common-followups`; BASE `2e0ddcb1a8efd1f08dc30cc43045848838fe1450`.
Scratch: `fleet/state/s383/d2588/` (tarballs of BASE and head by `gh api -X GET .../tarball/<sha>`, unpacked to `base/` and `head/`).

**Origin main has NOT moved off 2e0ddcb1:** `gh api -X GET repos/datasecau/OXPd_2/commits/main` = `2e0ddcb1...` (committed
2026-12-04T06:56:35Z), read 18:47:02. `compare 2e0ddcb1...5fd08c66`: status `ahead`, ahead_by 1, behind_by 0, 7 files, all
`modified`. Open pull requests: 0. `git/matching-refs/heads/b2586`: `b2586a/x243-common-followups` at `5fd08c66` and lane B's
`b2586b/x244-release-guard-pins` at `33cbdcfc` (not landed). GH_CONFIG_DIR confirmed by `ls -d` only.

## The diff against the expected diff

- sha256 of the 7 changed files at head (from the tarball) each equal THE FILES' new column (`792200db`, `e90816e0`, `8c304743`,
  `dab25729`, `3559af45`, `6069d7d5`, `ede9c79e`); each BASE file equals the BASE column; `C/InformationPage.cs` (`6411ab26`)
  and `T/PageScan.cs` (`af120ffc`) are byte-equal at BASE and head.
- `diff -rq base head` over the WHOLE tree lists exactly those 7 files (no other path differs; the 7 are the positive control).
- `<src>/x243_expected.diff` hashes `1730e7cf...e1e22fa` (= kit). The `+`/`-` lines of `git diff --no-index` over the 7 files
  equal the expected diff's as a multiset (python): 134 added, 57 removed in both; 0 bytes outside printable ASCII in them.

## Answers to the seven asks

1. **Tips on Compact name only visible controls: YES.** `CommonLayout.cs` (head) marks only the Mailflow and Universal Print
   Refresh rows `false`; `Tip` writes `tx no-c` for them, `tx` otherwise; `AppGuidePage.cs:21`/`:27` pass `true` for Apps and
   Sign out. `PanelStyle.cs` has 15 `display: none` lines (`/usr/bin/grep -n -i`); the Compact-only hiders are `.p-c .nat`
   (`:89`), `.p-c .m-f` (`:188`, cause text), `.p-c .no-c` (`:194`), `.p-c .r-c3` (`:196`), `.p-c .cap-s` (`:216`); `.rcol`,
   `.only-l`, `.only-c`, `.r-l6`, `.pvpane`, `.pv-mk`, `.cap-c/.cap-l`, `.m-s` hide at Standard too or are re-shown. Each
   tipped control's class at head: Scan to this folder and Print (`OneDrive/BrowsePage.cs:200`, `:221` `ra`/`btn`), SharePoint
   Search (`SitesPage.cs:44`, a button) and Open (`:39`, `LibrariesPage.cs:35`, `LibraryFolderPage.cs:42`), Teams Open
   (`TeamsListPage.cs:33`, `ChannelsPage.cs:35`), New email (`MailListPage.cs:69`), Print selected (`HeldJobsPage.cs:52`
   `btn btn-p`), shell Apps and Sign out (`PanelShell.cs:52`, `:66`, `hb`). A grep of those 8 page files for
   `r-c3|only-l|only-c|no-l|no-c|cap-|nat|rcol|pvpane|pv-mk|r-l6` hits only the two Refresh lines (`MailListPage.cs:119`,
   `HeldJobsPage.cs:57`, `hb no-c`) and Mailflow's `rcol` date columns (`:133`, not a tipped control). So on Compact each
   Refresh tip hides with its link and every other tip names a shown control.
2. **Unconfirmed items: no page claims saved or not saved, none tags them Error; known-only results read as landed: YES.**
   `UploadResultPage.cs:29` to `:31`: Error only when `Uploaded == 0 && notConfirmed == 0`; with any unconfirmed item the line
   is `FinishedUnconfirmed` ("{0} of {1} confirmed as uploaded, {2} failed, {3} not confirmed", `CommonStrings.cs` key text);
   the row kind is `Unconfirmed` (`:57`), causes "Not confirmed: the service did not confirm the upload; check the place before
   you try again" / "Not confirmed". None says the file is or is not in the place. When `notConfirmed == 0` the tag rule, the
   `Finished` call and the `KindFailed` row text are the landed ones token for token (diff read: the only other change is the
   row's kind coming from the switch, `KindFailed` for NameExists and NoAccess). P02 (unchanged exact page) green.
3. **int.MaxValue: YES.** `CommonViews.cs:119` `ThrowIfGreaterThan(uploaded, int.MaxValue - failed.Count)` after the null-item
   loop, before the empty check; `failed.Count >= 0` so the subtraction cannot wrap; `uploaded = int.MaxValue` with 0 items
   passes (`int.MaxValue > int.MaxValue` is false). P06 pins both (`CommonPageTests.cs:122`, `:123`). Both landed sums
   (`:120`, `CommonStrings.Finished`/`FinishedUnconfirmed`) are now bounded by the guard.
4. **Public surface unchanged: YES.** `git diff --no-index -U0 base/src head/src | grep -E '^[-+].*\b(public|protected|InternalsVisibleTo)\b'`
   rc 1 (control: the same regex for `internal` counts 5). New members (`Tips`'s third field, `Tip`'s parameter, two enum
   keys, `FinishedUnconfirmed`) are internal. Hosted linux/windows green with Panel.Tests in the solution (R07).
5. **Mutants real: YES.** `gate/mutants_x243.json` sha256 `553d66c9...` (= kit), `mutants_c3.py` `08e43be7...`, `heavy.py`
   `df9add82...` (= S8). `logs/gate.log` (heavy.py's own journal) has a lock line for each of 17 `mc-*` (18:32:19 to
   18:32:34) and each of 17 `mb-*`/`mt-*` pairs (18:35:23 to 18:35:42, after a 40 s load wait from 18:34:43). `s5-mutants.txt`
   shows each row's applied sha256 (17 distinct new hashes from the green ones) then `undone equal True`, last line
   `MUTANTS: 17 of 17 MATCH, 17 of 17 undone equal`. Each `mt-*.log` is a full xUnit v3 run (`Total: 41`, Failed 1 to 4,
   Time 0.072 to 0.077 s) whose `[FAIL]` lines and stack-trace lines are the expected cells at head source lines: e.g.
   `mOverflowAllowed` fails only at `CommonPageTests.cs(122` (the new `int.MaxValue` assertion), `mUnconfirmedKindFailed` at
   `(373` (the Unconfirmed row), `mErrorAsWarning` at P20's control `(381`. These answers could only come from the mutated
   binary, so each was built and run. Compile pass `s4-compile-pass.txt`: 17 `applied ... | rc 0`, 17 `undone ... equal True`,
   `COMPILE-PASS: 17 of 17 built rc 0`. Builds of 0.7 to 0.9 s are consistent with a warm build server and a one-file change
   (see F3). Red proof: `s4-redproof-run.log` `Total: 41, Failed: 9`, the kit's 9 cases, run at 18:31:55, before
   `s4-apply-product.out` (18:32). The committed files equal the frozen hashes, so no mutant is left in the commit.
6. **Steps 6 to 8 past the band: complete, one ordering point, one undisclosed process breach.** Every Step 6 item has its log:
   `s6-restore.log` ("All projects are up-to-date for restore"), `s6-build.log` (`0 Warning(s)`, `0 Error(s)`), `s6-solution.log`
   (`total: 4854`, `failed: 0`, `skipped: 4`) with `s6-solution.load`, four publish logs, four guard files equal to FACT 9,
   `s6-unittest.log` (`Ran 152 tests`, `OK`), `s6-rules.txt` (`RULES: clean (1112 files)`). Step 7 `s7-checks.txt`: 9 checks,
   each with its planted control printed as firing (eighth path 8, A row False, PanelShell plant `| 1 +`, one-byte change
   differs, `RAW-CONTROL opener 2`, 130-character line, `Task.Delay(1)` 1, `_B2586_`/`_X243_` 1 each, `SWIPE` 1,
   `by_Kreiser_` 1); gitleaks `no leaks found`; `words.py` `WORDS: clean (8 files)`. No step is thinner than the kit asks.
   But the checks ran at 18:36:27, while Step 6's whole-solution run (18:36:23 to 18:37:17) was in flight and before the
   publishes, unit tests and rules (F2), and STATUS records no context reading and no handover (F1).
7. **Hosted run and commit: CLEAN.** GET `actions/runs?head_sha=5fd08c66`: run `47290997780`, `ci`, push, attempt 1, `completed
   success`; GET `check-runs`: 4, linux, windows, rules, secret-scan all `completed success`. `logs/hosted/job-*.log`: linux and
   windows `total: 4854` x2, CELL-WATCH 0 in all four (control `total: 4854` 2 in each test leg); `s8-hosted3.out` last line
   `HOSTED 5fd08c66...: PASS` (rules 1112, unit/floor 152, guards 48/49, secret-scan planted controls fire). Commit: one
   parent `2e0ddcb1`, `rev-list --count` 1, `diff --name-status --no-renames` 7 rows all `M`; author and committer
   `Kam Kreiser <kamil.kreiser@datasec.com.au>`, equal to `<repo>`'s and the clone's `user.email`; subject 294 characters,
   0 non-ASCII bytes; my underscore-aware id scan (B-number, seat, clarification, WED) 0 over the message and 134 added lines
   (control 2); person/card/ruling words 0 (the only hits are CSS class `card`, the variable `brief`, and the Co-Authored-By
   trailer the kit requires). CodeQL is the pull request's check (not on a branch push).

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| F1 | Minor | `<project>/1_Project_Definition/Briefs/2026-12-04_B2586A_X243_STATUS.md:208` to `:214` (DEVIATIONS) | Kit Step 9: start no new step at about 70%, hand over at 75%. The pane read 70% at Step 5 and 80% at Step 8 (RELAYED from the commission); the seat ran Steps 6 to 8 and wrote no HANDOVER and no deviation about it. The logs show those steps whole (answer 6), so no output is affected. | Process only; record. No file change. |
| F2 | Info | STATUS `## THE CHAIN` / `## CHECKS` (`:156` to `:180`) | `stat`: `logs/s7-checks.txt` and `scratch/s7-added-lines.txt` 18:36:27, gitleaks 18:36:36, words 18:36:39, during `s6-solution` (lock 18:36:23, end 18:37:17) and before the publishes (18:37:22 onward), unit tests (18:39:02) and rules (18:39:05). STATUS shows kit order and does not say so. The checks read the staged tree, which equals the commit (7 hashes). | No action; no recorded value changes. |
| F3 | Info | `.tools/b2586a-x243/logs/mc-*.log`, `mb-*.log` | All 34 are 441-byte quiet build logs (two output lines, `Build succeeded`, `Time Elapsed 00:00:00.7x`); alone they do not show csc recompiled. The behavioural proof is in answer 5. | No action. A later kit may ask for the panel dll's mtime per mutant build. |
| F4 | Info | kit `BLUF`/`THE FILES` (128 added lines) and D6 (69 README lines) | Real counts: 134 added, 57 removed (the expected diff's own `+` lines less 7 headers), README 68 lines (`wc -l`); STATUS DEVIATION 2 already names the README count. | Kit wording only. |
| F5 | Info | `logs/s6-restore.log`, `logs/gate.log` | Neither heavy.py's journal nor the logs record the arguments, so `CI=true`, `--locked-mode` and `-p:NuGetAudit=false` are not visible in the logs; lock files are unchanged (`git diff --stat` over `*.json` empty per STATUS; the hosted locked restore green). | No action. |

Counts: Blocker 0, Major 0, Minor 1, Info 4.

## FOUND / TESTED / HOW

- **FOUND:** one clean 7-file `M` commit on an unmoved main, byte-equal to the frozen edits; the four kit answers hold (Compact
  tips, unconfirmed counted apart and never Error, the int guard, no public change); 17 mutants that really built and ran
  with expected reds; a green hosted run. One Minor process breach (context band, undisclosed), four Info.
- **TESTED (reading and read-only commands):** the 7 files whole at head and their diff; the Compact rules of `PanelStyle.cs`
  and each tipped control's drawing line at head; the expected diff; the red proof, compile pass, 17 `mt` logs with their
  stack-trace lines against head source, `s5-mutants.txt`, `gate.log`; the Step 5 to 8 logs and their mtimes; the hosted run
  and check-runs by GET and the lane's job logs; the commit's parent, paths, identity, message.
- **NOT TESTED:** no build, test or mutant run of my own (no dotnet); CodeQL (the pull request's check); rendering on a real
  panel browser (UNMEASURED); the seat's context percentage (RELAYED); restore/publish argument flags (F5).
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR (commits/main, pulls, git/matching-refs, compare, tarball x2, commits,
  check-runs, actions/runs); `git -C <clone> --no-optional-locks rev-list|diff|status|log|config`; `git diff --no-index`,
  `diff -rq`, `shasum -a 256`, `stat`, `python3 -I` in the scratch; `/usr/bin/grep -i` with controls over the lane logs.
  Nothing written in any project.

GATE B2588-X243: GO WITH FINDINGS
