# VERDICT B2678: G2 gate of OXPd_2 pull request 203 (seat X287, kit B2676B, lane OXA), round 1 of 2

Reviewer: read-only Opus gate, Tuesday s436. Gate read 04:08:53 to 04:12 AEDT 2026-12-06.
Head `10b20ba6eb29c52107ce197e1eb0003803122465` (branch `b2676b/x287-app-pages-333-331-297-287`, one commit, parent `dea675b3`).
Round count before this gate: NO GO 0 of 2.

Writes: this folder and the scratch folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s436/g2678/` only. In the clone I used `git --no-optional-locks` read verbs only (diff, show, grep, cat-file, rev-parse, log). GitHub: `gh api -X GET` only, under OXPd's GH_CONFIG_DIR. I built nothing, ran no test and opened no credential.

## What I read whole
- The diff `dea675b3..10b20ba6` (245 lines). It is 9 files, +54 -25.
- All nine changed files at the head.
- The STATUS (157 lines).
- The kit (241 lines).
- `mt-mNoFullWidth.log`, `mt-mAllSitesBack.log`, `s4-rpa-od-exe.log`, `s4-rpa-sp-exe.log` and `s8-hosted3.out`.
- The compile-pass, RP-A and mutant build logs: `s3-cb-*`, `mb-*`, `s4-rpa-build-*`, `s5-mutants.out`, and the tails of `s3-build` and `s4-rpa-rebuild`.
- Code ranges, read only: `ServerHost.cs:195-221`; `SharePointRoutes.cs:20-45`, `:380-438` and `:440-535`; `ScanRoutes.cs:20-34` and `:195-235`; `TeamsRoutes.cs:150-215`; `MailflowRoutes.cs:155-200` (plus its `:252-253` send by grep); `PanelRoutes.cs:154-161` and `:214-220`; `PanelStyle.cs:170-210` and `:290-305`.

## The diff agrees three ways (E1_diff_agreement.txt)
- The local diff equals `gh api -X GET .../compare/dea675b3...10b20ba6`: status ahead, ahead 1, behind 0, 9 files, +54 -25. The +/- lines of each file are equal, in order.
- It also equals the kit's frozen `x287_expected.diff` (sha256 `3de5b785...`, as in THE TOOLS), line for line.
- Control: a planted extra line is detected (True).

## Main moved during the gate (E2_main_moved_pr202.txt)
At 04:08:53 main was `dea675b3`. At 04:11:01 it was `4cf4b2e7f0354fc2c6250ceca0df2896dc28ab5f`: pull request 202 (lane PK), merged 2026-12-05T17:09:27Z. That is ahead 1, behind 0, and it changes 4 files: `Panel/Hub/HubPaths.cs`, `Panel/Hub/README.md`, `Panel/README.md` and `Panel.Hub.Tests/HubPageTests.cs`.

- **None of them is one of this change's 9 files.** None is one of the kit's 23 STOP paths. `PN/PanelStyle.cs`, the file OV14 reads, is not touched (overlap `[]`; control: a planted PanelStyle.cs overlaps, True).
- Pull request 203 is now ahead 1, behind 1 (diverged). GET still reports `mergeable=true`.
- The pull_request CI run 47546040047 was created at 17:08:09Z, before 202 merged at 17:09:27Z. **Inferred from the times, not measured:** that run tests a merge with `dea675b3`, not with `4cf4b2e7`. No hosted run has yet built this head together with 202.

## Findings

### F1 (Minor): SP11 guards only against the exact revert of `AllSites`, not against unshown texts in general (Q3)
- **FOUND:** SP11 asserts `Assert.Equal(14, keys.Length)` (`SharePointPageTests.cs:248`). So an unshown SharePoint text can return without SP11 turning red, in two ways:
  - (a) A new key that no page shows is added, and the count is raised to 15 in the same change. That is exactly the edit a legitimate, shown new key also needs, so the cell cannot tell the two apart.
  - (b) A page stops showing an existing key. The count does not change.

  So R1 ("no SharePoint text exists that no page shows") is a stronger property than its cell pins. The cell catches only the frozen mutant `mAllSitesBack` (key added, count left at 14).
- **TESTED:** At the head, each of the 14 remaining keys is referenced outside `SharePointStrings.cs`. Counts per key: Search 3, NoSites 1, NoLibraries 1, AllLibraries 1, ScanTitle 1, ScanDetails 1, DateHint 1, SitesTitle 2, KindSite 1, KindLibrary 1, KindOther 1, Open 4, SearchScope 1, LibrariesTitle 1. Negative control: `AllSites` 0. So R1 holds today.
- **NOT TESTED:**
  - Whether every reference is reachable at render time.
  - Any run of shapes (a) or (b). They follow from reading the assertion; no build was made.
- **HOW:** `git grep -n -F 'SharePointText.<key>' 10b20ba6 -- 'src/*.cs' | grep -v SharePointStrings.cs | wc -l` for each key.
  - `AllSites` census at the head: 4 lines, none the panel's: `Server/README.md:333` and `SharePointBrowser.cs:29`, `:63`, `:76`.
  - Positive control at BASE: 6 lines.
- **Why it is only Minor:** the count is the kit's frozen design (THE MUTANTS / R1). The PR body claims only "cell SP11 now counts 14 text keys", which is true. A structural cell (each key's text appears in at least one rendered page) would close the gap. That belongs to a later round.

### F2 (Minor): E04's number rule is looser than the code it describes
- **FOUND:** `SharePoint/README.md:61-62` says "a number or a currency as up to 15 digits with an optional leading minus and fraction". The code is `SharePointRoutes.cs:529`, `^-?[0-9]{1,15}(\.[0-9]{1,15})?\z`: 1 to 15 integer digits, then optionally a point and 1 to 15 fraction digits (up to 30 digits in all).
  - The sentence can be read as 15 digits in total.
  - It does not say that the fraction is also bounded to 15 digits.

  Every other clause of E04 matches the code:
  - text by `ColumnValue.Text`, `:478`;
  - date by `yyyy-MM-dd`, `:508`;
  - a check box only as `yes`, `:463`;
  - an empty text, number, currency or date writes nothing, `:471`, `:489`, `:503`;
  - an absent check box writes nothing (it is not among the posted fields, `:386`);
  - any other value is 400 General, `:414-417`;
  - the checks happen before `StartScanAsync`, `:437`;
  - one `SetColumnValuesAsync` per stored file, after its upload, `ScanRoutes.cs:205-209`.
- **TESTED:** By reading the regex and the README line. NOT TESTED: no value was posted to a running host.
- **HOW:** Read `SharePointRoutes.cs:440-535` and `:380-438` whole with the Read tool and sed.
- **Why it is only Minor:** the sentence is frozen by the kit (E04). It is imprecise rather than false: it does not claim a value is refused that the code accepts, or the reverse.

### F3 (Info): OV14 is non-vacuous; one branch is shown by reading, not by a run (Q2)
- **FOUND:**
  - RP-A (BASE's BrowsePage) and `mNoFullWidth` both turn all three OV14 rows red at `OneDriveV2Tests.cs(313)`. That line is the probe `Assert.Equal(1, Count(html, "<div class=\"lst lst-full pad\">"))`, Expected 1, Actual 0. The control asserts at `:320-:321` are not reached.
  - OV02 is red at `:52`, the whole-page equality.
  - Both failures come in the first loop pass (the full page). The empty-page pass was never shown red by a run. By reading, both pages take their opening `<div>` from the one line `BrowsePage.cs:170`, so a list without the class fails at both.
  - The control reads `.p-l .lst` right `500px` from `PanelStyle.DesignSystem` (`PanelStyle.cs:204`) and `.p-l .lst.lst-full` right `0` from `PanelStyle.Shell` (`:300`). These are the two values that make the class matter at Large. They agree with the code.
  - The control is the same at every profile. It does not itself pin cascade order or specificity: the Shell summary at `:292-297` states them, and the kit says the landed F10 pins them (RELAYED; I did not read `ShellFrameTests.cs`).
- **TESTED:** The logs, and the code read at the head.
- **NOT TESTED:** A mutant that drops the class on the empty page only.
- **HOW:** Read `logs/mt-mNoFullWidth.log` and `logs/s4-rpa-od-exe.log` whole. Each shows `Total: 66, Failed: 4`, all at `(313,0)` for OV14 and `(52,0)` for OV02.

### F4 (Info): both mutants and the red proof fail where the kit says (Q4)
- **FOUND:**
  - `s5-mutants.out` reads `MUTANTS: 2 of 2 MATCH, 2 of 2 undone equal`.
  - `mNoFullWidth`: OV14 at Compact, Standard and Large, each at `:313` (probe), and OV02 at `:52`. Total 66, Failed 4.
  - `mAllSitesBack`: SP11 at `SharePointPageTests.cs(248)`, Expected 14, Actual 15 (the probe). Total 69, Failed 1.
  - RP-A with BASE's product code fails the same cells at the same lines (`s4-rpa-od-exe.log` Failed 4, `s4-rpa-sp-exe.log` Failed 1). Nothing else is red.
  - The compile-pass builds (`s3-cb-*`, `mb-*`, `s4-rpa-build-*`) each show `0 Warning(s)`, `0 Error(s)`.
- **One slip in the STATUS:** lines 57 and 64 say the OV14 control is at ":319-:320". At the head the control asserts are at `:320-:321`; `:319` only parses the rules. This is STATUS wording only.
- **HOW:** Read each log whole.

### F5 (Info): one OneDrive README sentence could be read as Large only
- **FOUND:** `OneDrive/README.md:49` says "At the Large profile the folder list writes the shell's class `lst-full`". The list writes the class at every profile (`BrowsePage.cs:170`, pinned by OV14). Only the CSS rule acts at Large. The browse page's summary at `:149-150` says it correctly.
- **HOW:** Read both files whole.

### F6 (Info): the cross-lane module README is unchanged by 202 on the one sentence this change makes stale
- **FOUND:** At the new main `4cf4b2e7`, `src/Datasec.Suite.Panel/README.md:90` still says "no page writes it yet" (`lst-full`). That sentence is false once 203 lands. It is already queued for the records (kit Q-A6).
- Pull request 202 did correct the module README's host sentence (`:6-9`) and its Not built line (`:95-96`), which the X287 STATUS had flagged for the records. That records item is now closed by 202.
- The module README's OneDrive switch-off half (owed 297) is still not named there.
- **HOW:** `gh api -X GET .../contents/src/Datasec.Suite.Panel/README.md?ref=4cf4b2e7`, then `grep -n -i 'no page writes it yet'`: 1 line, `:90`. Also read PR 202's patch for that file by GET (`pulls/202/files`).

### F7 (Info): check-runs and the hosted run (Q5)
Read by GET at Sun 6 Dec 2026 04:11:01 AEDT (E5_checkruns.txt). `commits/10b20ba6/check-runs` total 12:

| Check | Status | Conclusion |
|---|---|---|
| push run 47544993584: linux | completed | success |
| push run 47544993584: windows | completed | success |
| push run 47544993584: rules | completed | success |
| push run 47544993584: secret-scan | completed | success |
| pull_request run 47546040047: rules | completed | success |
| pull_request run 47546040047: secret-scan | completed | success |
| pull_request run 47546040047: linux | in_progress | none |
| pull_request run 47546040047: windows | in_progress | none |
| Analyze (actions) | completed | success |
| Analyze (python) | completed | success |
| Analyze (csharp) | in_progress | none |
| CodeQL | completed | **neutral** |

- **CodeQL was still running when I read it.** Its `neutral` (completed 17:08:41Z) came while `Analyze (csharp)` was still in progress. I did not wait.
- Run 47544993584, read by GET: event push, head 10b20ba6, attempt 1, completed success.
- `s8-hosted3.out` shows the same run in more detail:
  - linux and windows each print `total: 5154` twice, with `failed: 0`; skipped 4 on linux and 21 on windows.
  - Guards: `GUARD: clean (48 files)` on linux and `(49 files)` on windows.
  - rules: `Ran 162`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1129 files)`.
  - secret-scan: its planted controls fire, then `no leaks found` 3 times.
  - Last line: `HOSTED 10b20ba6...: PASS`.

  This equals the kit's prediction: 5151 + 3, rules 1129 + 0.

## Q1: each changed sentence against its source
The source is the head, which is BASE for these files: none of them changed in `dea675b3..10b20ba6` or in 202.

| Edit | Source | Agrees? |
|---|---|---|
| E03 (SharePoint README `:6-7`) | `ServerHost.cs:208-209` | yes |
| E05 (SharePoint Not built `:74`) | the S6 route is gone from the list | yes |
| E04 | see F2 | yes, apart from F2's looseness |
| E06 (Teams README `:6-7`) | `ServerHost.cs:212-213`, `TeamsRoutes.cs:165` and the POST at `:209` | yes |
| E07 (Teams README `:35-36`) | `ScanRoutes.cs:215-229`: GetFilesFolderAsync, UploadAsync, then PostFileAsync per file | yes |
| E08 (Teams Not built `:56`) | | yes |
| E09 (Mailflow README `:6`) | `ServerHost.cs:216-217`, `MailflowRoutes.cs:161`, `:185`, `:252-253` (`MailComposer.SendAsync`) | yes |
| E10 (Mailflow Not built `:62`) | | yes |
| E11 (Jobs README `:158-159`) | `.Sweep(` and `.Sweep` in `src/*.cs`: 0 (control: 19 lines of `.Sweep(` under `tests/`); `Sweep(` hits in src are JobSpool's own definition `:236` and unrelated private or other-type Sweeps; agrees with `:177-180` | yes |
| E12, E14 (switch-off) | `PanelRoutes.cs:159-160`, `:218` | yes |
| E13 | `BrowsePage.cs:170` | yes |
| E15 (`.p-l .rn` right 420px) | `PanelStyle.cs:174` | yes |

**Is anything left stale against `ServerHost.cs:195-221`?** No sentence of the five READMEs says a served route is not served.
- The R3 phrases (`no route of the host`, `host route (S6)`, `host routes (T5)`, `routes of the new-email form`, ``host's `Sweep` ``) count 0 at the head and 7 at BASE (control).
- A grep of the five READMEs for serve, route, yet, host and Not built found no remaining claim against `:195-221`. The OneDrive table's "served" column matches `:200-204`.

## Pull request 202 (Q in the commission)
PR 202 touches no path or line this change relies on. Its 4 files are disjoint from the 9 and from the 23 STOP paths, and it does not touch `PN/PanelStyle.cs`. It has landed (see "Main moved"); no rebase conflict is possible by path.

## Counts
Blocker 0 | Major 0 | Minor 2 (F1, F2) | Info 5 (F3, F4, F5, F6, F7)

## NOT RUN
- No build, test, mutant or tree copy. All runtime claims come from the seat's logs, read whole.
- CodeQL: not waited for.
- `ShellFrameTests.cs` (the F10 cascade pin): not read.

GATE B2678-X287: GO WITH FINDINGS
