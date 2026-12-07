From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is seat X320 (commission B2738, kit B2738B), owed item 394.** **You make `OptionLayout.Group` map all eight scan settings to Basic and update the option page cells that pin the old split.** One commit: TWO landed files modified (THREE if S4 answers Q-2 b), none added. Every edit is FROZEN (`texts_x320.py`; selftest PASS; never compiled). Anything not named `X320`/`x320`/`b2738b-x320` is NOT yours. **No history.md entry, even at wrap: STATUS only.** Gate class **G1 code-only**, round 1 of 2.

No azbridge, printer, `az`, browser, Jira, deploy or mail. Marks: **MEASURED** (sidecar `.measured`), **DERIVED**, **RELAYED**, **PREDICTED** (never run).

Drafted 2026-12-07 by a read-only drafter for Tuesday s464. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s464/d2738B`. **RAN:** `gh api -X GET` (main, check-runs, pulls, refs, main's tarball, push run 47707375234's logs); censuses over the tarball; `texts_x320.py selftest` (`<d>/selftest.log`). **NOT run:** clone, build, test, commit, push.

## PLACES
- **BASE** = main `c3f26116536ebd5d8694cb851a4b4812f2336fe1` (MEASURED by GET; 7 of 7 check-runs success; open pull requests 0), or the later main S2 names.
- `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; its `2_Project_Files` is READ ONLY. `<lane>` = `<project>/.tools/b2738b-x320`; `<clone>` = `<lane>/clone`. `<src>` = `<d>/seat-tools` (copy only). `<briefs>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`.
- Branch `b2738b/x320-scan-options-under-basic` from BASE; push only that branch. Tuesday opens and lands the pull request.
- **Never `cd`; absolute single-quoted paths.** Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`).

## THE AUTHORITY
- C-335 (`<project>/1_Project_Definition/CLARIFICATIONS.md`, RELAYED): the product owner chose b, "Put every option under Basic" (09:50:03 AEDT); the card: "Image and Pages would then hold no scan option". `<project>/BACKLOG.md` item 394 owes it. The design and defaults are Tuesday's.

## THE CODE AND THE EMPTY TAB (read at BASE by the drafter)
- `src/Datasec.Suite.Panel/Apps/Common/Options/OptionLayout.cs:59-65`: Basic = file type, resolution, sides, colour, original size; Image = orientation, image adjustment; Pages = blank pages. The only callers of `OptionLayout.Group` are `ScanOptionsPage.cs:25` and `:43` and `OptionViews.cs:169` (MEASURED: census over `src`).
- **An empty tab is HIDDEN by the landed page code:** `ScanOptionsPage.cs:41-48` links a group only when a choice is in it; `OptionViews.cs:169-172` refuses a view of a group with no choice. After the change the bar shows ONE link, Basic, marked; a view of Image or Pages is refused. Neither file changes; `ScanGroup` keeps Image and Pages.
- **Paging (DERIVED):** the full report's eight rows under Basic need 8 pages on Compact (1 row), 2 on Standard (5), 2 on Large (6). Host routes are not built (`Options/README.md:5`).

## THE FILES (MEASURED; AFTER = `texts_x320.py selftest`)
| Path | BASE sha256 | AFTER sha256 |
|---|---|---|
| `src/Datasec.Suite.Panel/Apps/Common/Options/OptionLayout.cs` (group `product`, 2 edits) | `019f39ba7ac7a3bef08db4d8578d8063b9389a047c3e4d06d89be59fd3dee6b8` | `a85c7dcb36ecf8ab08a982075c0d655f1891e1c433b0d676a2b625d195bd34c9` |
| `tests/Datasec.Suite.Panel.Common.Tests/OptionPageTests.cs` (group `cells`, 15 edits) | `e7b5dff2a1cee1351b9bb9f1e695a67ba2391393e36e7b495f5819461d9fef3e` | `bffed49f6662ea9330f16e6c73f5634f801b8be810ff3480c1badbb3f18ff443` |
| `src/Datasec.Suite.Panel/Apps/Common/Options/README.md` (group `readme`, 1 edit, ONLY if S4 says Q-2 b) | `420f7e62aa3ea9c1635c916b04512655e0a8106b8e54fd05b45f44bef6a819a4` | `a414ef23cd2f06e7d6ee6bf21b4c2b6d3bada4393410583cacf6eca88e8a2baf` |

A BASE hash that differs is `STOPPED: NEEDS TUESDAY base moved under <path>`; an AFTER hash that differs is a STOP. **OWNED PATHS as a property:** `git diff --name-status --no-renames <BASE>` lists exactly the two (or three) paths, each `M`. Every other file is a STOP, including `ScanOptionsPage.cs`, `OptionViews.cs`, any csproj, lock file, `.github/**`, `build/**`.

## THE CELLS THAT PIN THE OLD SPLIT (census over `tests`, MEASURED: one file holds every hit)
`/usr/bin/grep -rln -i -E 'ScanGroup|OptionLayout|ScanOptionsPage|ScanOptionsView|group='` over `tests` lists only `OptionPageTests.cs` (control: the same over `src` lists `OptionLayout.cs`). Each cell the seat updates, by the frozen edits:
- **O02:** three group links and the Pages page -> one link, Next on page 1, `C1Blank*` (a blank-pages-only report under Basic).
- **O03:** 3 rows of the Four report, Basic + Pages links -> 4 rows, one link.
- **O04:** 5 rows (pages 5, 1, 1) -> 8 rows (8, 2, 2).
- **`OptionPages()`** (used by O01, O02, O06, O08, O10, O11, O12, O15): its page [1] drew `ScanGroup.Pages` -> a `Blank()` report under Basic, SharePoint (one row at every profile, so O15 holds).
- **O17 (new):** every `ScanSetting` maps to Basic; the full report's Standard pages hold 5 + 3 Basic rows; Image and Pages refused.
Unchanged and green: O05, O07, O09, O13, O14, O16, and `CommonPageTests`, `SkeletonTests`. **1 more test case.**

## REFUSE AT ONCE (Step 0, before `<lane>` exists; last line `STOPPED: NEEDS TUESDAY <which>`)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_'` over your Step-0 copy prints anything but 0; or the last line does not start `READ-WHOLE-BY-TUESDAY: DONE`.
- Any tool of THE TOOLS differs from its sha256.
- The pane census (`tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'`) shows a pane named with `OXPd2` that is neither yours nor allowed by S3, or more than ONE `Datasec/OXPd2-X320`.
- `gh api -X GET repos/datasecau/OXPd_2/git/matching-refs/heads/b2738b --jq length` is not `0` (control: `heads/b27` not `0`).
- `<lane>` exists; `gh` not logged in (`GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`); `<project>/.tools/dotnet/dotnet --version` is not `10.0.404`; less than 25 GiB free; `<project>/.tools/heavy-slots` holds anything but `2`.
- Load, a held slot or a moved main is NOT a refuse.

## THE WORK
0. **Step 0.** FIRST line of `<project>/1_Project_Definition/Briefs/2026-12-07_B2738B_X320_STATUS.md` is `PROGRESS B2738B-X320: PENDING`, within 5 minutes. Then REFUSE AT ONCE. Copy this kit into `Briefs/` (`cp -n`, `cmp`). STATUS is written whole by `os.replace`; its last line after each step is `WORKING:` with a `date` clock.
1. **Setup and PRIOR WORK.** `<lane>/{logs,scratch,_quarantine}`; `cp -Rc '<src>' '<lane>/gate'`; THE TOOLS (7 of 7); `python3 -I '<lane>/gate/clone.py' '<clone>' seat`; `git -C '<clone>' switch -c b2738b/x320-scan-options-under-basic <S2>`; clean status; BASE hashes. **PRIOR WORK, each with its control:** (a) the `b2738b` refs above; (b) `git -C '<clone>' --no-optional-locks grep -c -F 'ScanGroup.Image' HEAD -- src/Datasec.Suite.Panel/Apps/Common/Options/OptionLayout.cs` prints a count (control: rc 0); if it prints nothing, `STOPPED: NEEDS TUESDAY already on main`; (c) `Briefs/` held no `x320` name before your STATUS. **BASE's run (HEAVY):** locked restore, build (`0 Warning(s)`, `0 Error(s)`), `'<clone>/tests/Datasec.Suite.Panel.Common.Tests/bin/Release/net10.0/Datasec.Suite.Panel.Common.Tests' -noColor`; record `Total:` (NOT MEASURED by the drafter).
2. **Read** `<src>/x320_texts.diff` whole and the three page files of THE CODE at `<clone>`. A source that differs from this kit is `STOPPED: NEEDS TUESDAY source differs: <what>`.
3. **RED FIRST.** `python3 -I -B '<lane>/gate/texts_x320.py' apply '<clone>' cells`, last line `GROUP cells: 15 edits in 1 files, 0 new files`; its AFTER hash; `git -C '<clone>' diff --quiet -- src` rc 0. Build; run the Panel.Common executable: BASE's total + 1; `Failed: 15` (PREDICTED): O01 (3 cases), O02, O03, O04 (3 cases), O06, O08, O10, O11, O12, O15, O17. Any other red, or a listed one green, is a STOP. Copy O17's failing line into STATUS (an `Image` where `Basic` is expected). **This step is the mutant: BASE's product is the mutant `mSplit`.**
4. **GREEN.** `apply '<clone>' product`, last line `GROUP product: 2 edits in 1 files, 0 new files`; if S4 says Q-2 b, then `apply '<clone>' readme` (`GROUP readme: 1 edits in 1 files, 0 new files`). AFTER hashes. A second `product` apply refuses rc 1 at `EDIT P01` (`OLD-count 0`), writes nothing. Build; Panel.Common executable: BASE's total + 1, `Failed: 0`.
5. **THE CHAIN**, in the command forms of X316's kit Step 6 (`<briefs>/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md`, forms only; owner word `'B2738B seat X320'`): `git add` the owned paths by name; locked restore, lock files equal to BASE; build; whole solution `dotnet test`, no failure; the four publishes and `release_guard.py` (PREDICTED 48, 46, 49, 47 files); `unittest discover -s build/tests` (162, OK); `repo_rules.py .`.
6. **CHECKS:** the OWNED PATHS property; no added `src` line declares a public or protected member; `gitleaks git --staged` clean (control: a planted synthetic token found, folder then MOVED to `_quarantine`); `words.py` over added lines and the message; CodeQL local NOT RUN (the pull request's check is the proof).
7. **Commit, MAIN MOVED, push, hosted run.** ONE commit `-F '<lane>/gate/commit-message-x320.txt'`, configured identity only. Fetch main: if moved and its diff from BASE touches an owned path, `ScanOptionsPage.cs` or `OptionViews.cs`, `STOPPED: NEEDS TUESDAY main moved under <path>`; else rebase (a conflict: abort, STOP) and re-run Step 4's run and the whole solution. Push by sha: `git -C '<clone>' push origin <sha40>:refs/heads/b2738b/x320-scan-options-under-basic` (no force); compare GET `ahead_by` 1, `behind_by` 0. `python3 -I '<lane>/gate/hosted3.py' <sha40> '<lane>/logs/hosted' --wait --total 5343 --rules 1136 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (main c3f26116 push run: total 5342 + 1, rules 1136 + 0; MEASURED). **Another main: re-derive every number from that main's push run by GET and print the arithmetic.** Last line PREDICTED `HOSTED <sha40>: PASS`. A red hosted job is `STOPPED: NEEDS TUESDAY`; never re-run.
8. **CONTEXT BAND:** at about 75% stop at a safe boundary and write `Briefs/2026-12-07_B2738B_X320_HANDOVER.md`.
9. **STATUS** has one section per step plus PRIOR WORK, DEVIATIONS, NOT RUN, FOR RECORDS. **LAST LINE on finish is EXACTLY one of:** `READY B2738B-X320: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2738B-X320: next <step> | done <steps>`.

## HEAVY
ONE OXPd heavy slot, through `<lane>/gate/heavy.py` only, exactly as X316's kit HEAVY section, owner word `'B2738B seat X320'`; one job at a time.

## THE TOOLS (`<src>`; sha256 MEASURED; a difference is a STOP)
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
5576dada484eeaea07322f2a09a3d38a8735eb2049d55a19f17b2777243b3864  commit-message-x320.txt
df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28  heavy.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
804404ce137af17365f367ab3a400ad0d257c062f2928b1c22e70ce712338e7e  texts_x320.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
93e7af98dbcc1d57e100a0f27631f74413fb6e1867231745becbef3668ae0b88  x320_texts.diff
```
`clone.py`, `heavy.py`, `hosted3.py`, `words.py`: byte copies of X316's (`.../fleet/state/s461/d2730c/seat-tools`), not run here.

## OUTSIDE THE FRAME AND STANDING LINES
Name in STATUS, no cell: the look on the M577; the lone Basic link (Q-1); eight one-row pages on Compact; host routes. Never delete (MOVE to `<lane>/_quarantine/`); no package, csproj or lock change; no B-number, seat id or person's name in repository text; never stderr to `/dev/null`; frozen texts change only through `texts_x320.py`.

## FOR RECORDS (copy into STATUS as RELAYED)
- Item 394 is done by this branch once it lands; DR-09's state is Tuesday's to say.
- Q-2 a: `Options/README.md:45-47` keeps the old split; an owed item is due.

## FOR TUESDAY
- **G1 brief (code-only, round 1 of 2):** read the branch diff whole: any setting still off Basic; the 15 Step-3 reds the only ones; any cell still pinning the split; any file outside the owned paths.

## Questions with defaults (none STOP-class)
- **Q-1 (empty tabs):** (a) hidden, as the landed page code does; one Basic link remains (default). (b) shown empty: `ScanOptionsPage.cs` and `OptionViews.cs` change; re-draft. (c) no group bar when one group: `ScanOptionsPage.cs` changes; re-draft.
- **Q-2 (README):** (a) not touched, per the commission's owned paths (default; filed FOR RECORDS). (b) apply the frozen `readme` group.
- **Q-3 (window):** READY by Step 0 + 90 minutes (default).

## Stamp
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole): STAMPED 12:00 AEDT 2026-12-07 by Tuesday s464. Read whole by s464: this kit, its drafter report, and the README group of x320_texts.diff (true of the change). THE TOOLS re-hashed in the stamp action: 7 of 7 equal.
- (S2) BASE (40 hex; its push run's total, rules, unit, floor; open pull requests; `matching-refs/heads/b2738b`): `c3f26116536ebd5d8694cb851a4b4812f2336fe1`, main read by GET by s464 just before this stamp; its push run 47707375234 as the drafter MEASURED it: total 5342, rules 1136, unit 162, floor 162. Open pull requests 0. matching-refs/heads/b2738b 0 (control heads/b27 13 or more). Seat X319 (phone sign-in, `b2737a/x319-phone-signin`) builds beside you on disjoint paths; it opens no pull request before you (Tuesday holds its landing): if main moves, it is a named MAIN MOVED.
- (S3) PANES (live panes allowed beside this one; `<lane>` absent; heavy-slots): allowed beside you: `Datasec/OXPd2-X319` (Hub, Server and Entra paths: none of yours) and any `Datasec/OXPd2-R*` records seat or `Datasec/OXPd2-X321` (printer clock, no repository path). `<lane>` absent at the stamp. heavy-slots reads 2: X319 may hold one slot; take the other through heavy.py.
- (S4) Q-ANSWERS (Q-1 to Q-3): Q-1 (a): hidden, as the landed page code does. Q-2 (b): APPLY the frozen `readme` group (Tuesday read it: it is true of the change; a README left stating the old split would be stale on landing). So THREE owned paths, each M. Q-3 default: READY by Step 0 + 90 minutes. All three are Tuesday's decisions.
- (S5) MODEL-AND-LEVEL (model id, routing row, level; port block): `claude-opus-5-5`, routing row C2 and `<project>/CLAUDE.md` line 7; BRIEF_SEAT_LEVEL=opus and CLAUDE_CONFIG_DIR inside the launch quotes; port block none.
- (S6) HARD-STOP (latest start; READY; push by; hard stop): latest start 13:00 AEDT; push by Step 0 + 75 minutes; READY by Step 0 + 90 minutes; HARD STOP 15:30 AEDT, 2026-12-07.
- (S7) TOOLS-SHA (sha256 of `<src>/texts_x320.py` and `<src>/heavy.py`): texts_x320.py 804404ce137af17365f367ab3a400ad0d257c062f2928b1c22e70ce712338e7e; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (both re-hashed by Tuesday at the stamp).

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X320 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2738B_SEAT-X320_oxpd2-item394-scan-options-under-basic.md'"`. Your commission is THIS file (read-only); Step 0 copies it unchanged.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s464, 12:00 AEDT 2026-12-07
