From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X450 (kit B3020A): fix round on X445's `2221894a73c5c094c7e3e02daedf55a828d3f1ce`** (Tuesday's ruling after G1 GO/GO, not the product owner's). ONE new commit; no product code.

## WHY (MEASURED by drafter B3020 at 2221894a)
`HR` = `src/Datasec.Suite.Panel/Hub/README.md`, `SPR` = `src/Datasec.Suite.Panel/Apps/SharePoint/README.md`, `PBT` = `tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs`; READ ONLY `PS` = `src/Datasec.Suite.Panel/PanelStyle.cs`.
A m1 `PhoneLinkRoutes.cs:167` via `PanelSignIn.cs:346`; A m2 `PanelShell.cs:64,78,82,102,112,116,124`, `SitesPage.cs:66`; B m1, m2 `PBT:577-597`; A i1 `PBT:354-357`.

## RULES (CLOSED; any other edit: STOP)
By program, temp + `os.replace`; a block is the text under its label in TEXTS.
1. `HR` lines 53-54 (sha256 `c38b1e480f0c37e5`) become NEW1.
2. `SPR` lines 44-47 (sha256 `d029eb6a26758bf6`) become NEW2.
3. `PBT`, bottom up: HELPER after line 597, CELL after line 371 (each `    }`); lines 330-332 (sha256 `ab36873dbe889481`) become NEW3; FIELDS after line 40 (`    ];`).
4. **Blobs** (drafter's round trip): HR `6cbde9a0879ff3551fe299a60ee7c537342ff410`, SPR `2f41a2c1f265c2495e089547955b95284f922043`, PBT `2b59ac020e8fbf25c79fc9111f532d5a54b28113`. Else print the diff, STOP q; never hand-edit.
```
TEXTS
NEW1
- The phone sign-in by link, phone side (`PhoneLinkPage`; the host serves it at `PhoneLinkPage.PathPrefix` and the link,
  GET and POST, but for the number to tap on the printer, which is not served there: `PhoneLinkRoutes.CallbackAsync`
  serves it on the sign-in's callback, `Oxpd1SignInRoutes.CallbackPath`, where a sign-in that did not finish is drawn
  too), each in the plain frame with NO script: the link page (`RenderLink`: the printer's name and location
NEW2
- Paths: every address of this folder's pages is a path under `/panel/sharepoint/` (`SharePointPaths`), but for the
  shell's: the launcher and the sign-out (`PanelPaths.Apps`, `PanelPaths.SignOut`), each other app's first page from
  the rail (`LauncherPage.Target`), the stylesheet and the script (`PanelPaths.Stylesheet`, `PanelPaths.Script`); and
  the site list's links to the app's information and guide pages, the only `CommonPaths` (also under
  `/panel/sharepoint/`). Query names `q`, `site`, `library`, `folder`, `page`; form field names `site`, `library`,
  `folder`, `key` and `col-` followed by a column's field handle.
NEW3
    /// box. Where the rail is drawn (not at Compact), its items but Sign out, a top margin and height each, fit above
    /// Sign out, and an item's left margin and width fit the rail's width. Its reader does not read a longhand, a min-
    /// or max- bound, a padding or border on the tile's content box, an !important, a selector of more classes or an
    /// @media block; PB12 pins the stylesheet free of @media, !important, longhands and bounds on them.
    /// </summary>
FIELDS

    private static readonly string[] FitSelectors = [".frame", ".lts", ".lts li", ".cnt", ".rail", ".rl-b", ".rl-so"];

    private static readonly string[] FitLonghands = ["margin-top", "margin-left", "padding-left", "min-width", "max-width", "min-height", "max-height"];

    private static readonly Regex Unread = new(@"@media|!\s*important", RegexOptions.IgnoreCase | RegexOptions.CultureInvariant);
CELL

    /// <summary>PB12: the stylesheet holds nothing PB11's reader cannot read (<see cref="FitFindings"/>); each shape planted fires.</summary>
    [Fact]
    public void PB12_the_stylesheet_holds_no_shape_the_fit_reader_cannot_read()
    {
        Assert.Empty(FitFindings(PanelAssets.Stylesheet));
        Assert.NotEmpty(FitFindings(PanelAssets.Stylesheet + "\n@MEDIA print { .x { color: #000000; } }"));
        Assert.NotEmpty(FitFindings(PanelAssets.Stylesheet + "\n.x { color: #000000 ! Important; }"));
        foreach (string rule in FitSelectors.SelectMany(s => FitLonghands.SelectMany(n => new[] { "", ".p-s ", ".p-c ", ".p-l " }.Select(p => p + s + " { " + n + ": 1px; }"))))
        {
            Assert.Single(FitFindings(rule));
        }

        Assert.Empty(FitFindings(".x, .lts li { margin: 1px; } .y { margin-top: 1px; }"));
    }
HELPER

    /// <summary>What PB11's reader cannot read: @media, !important, and a longhand or bound on a selector it reads.</summary>
    private static List<string> FitFindings(string css)
    {
        List<string> findings = Unread.Matches(Comment.Replace(css, " ")).Select(m => m.Value).ToList();
        foreach ((string group, List<(string Name, string Value)> declarations) in Rules(css))
        {
            foreach (string selector in group.Split(',').Select(s => s.Trim()).Where(s => FitSelectors.Any(f => s == f || s == ".p-s " + f || s == ".p-c " + f || s == ".p-l " + f)))
            {
                findings.AddRange(declarations.Where(d => FitLonghands.Contains(d.Name, StringComparer.OrdinalIgnoreCase)).Select(d => selector + " " + d.Name));
            }
        }

        return findings;
    }
```

## MUTANTS (after Rule 4; ONE `PS` line each; Panel.Tests; then `git checkout` PS, `git diff --quiet`)
- **mMedia** `".p-l .rl-so { left: 12px; margin: 0; }\n" +` -> `"@media screen { .p-l .rl-so { left: 12px; margin: 0; } }\n" +`
- **mImportant** `".p-l .rl-b { width: 48px; height: 48px; margin: 8px 0 0 12px; }\n" +`: `height: 48px !important;`
- **mLonghand** `".p-c .lts li { width: 88px; height: 112px; margin: 6px 0 0 6px; }\n" +`: ` margin-top: 60px;` before ` }`
Census (ledger s539; 18 `tests/` readers): each reds **PB12 only**, Failed 1 of 201. Other red: STOP.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3020a-x450`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy S6's four tools); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3011a/x445-oxpd-panel-follow-ups` (push only it); launch `Datasec/OXPd2-X450`; never `cd`; dotnet `<project>/.tools/dotnet/dotnet` (10.0.404).
**OWNED** (`diff --name-status --no-renames`): `HEAD~1 HEAD` exactly `M` of HR, SPR, PBT; `<main> HEAD` X445's 8 `M`; `rev-list --count <main>..HEAD` = 2. Else STOP.
**PARTITION** (breach = STOP): X451 (Lane A, `src/Datasec.Suite.Adapters.Oxpd1.Agents/**` + tests); PR 294 landed (`build/**`, `ci.yml`, root `README.md`); X449 if launched (Server); records R454.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3011a` not the one branch at 2221894a; main not S2's; an `x450` name in `<briefs>` but this seat's; a pane S3 refuses; blobs at 2221894a not HR `2d76ae20cd`, SPR `a109da79e5`, PBT `217046d8e6`.

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3020A_X450_STATUS.md`: `PROGRESS B3020A-X450: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>`.
1. **Setup.** `<lane>/{logs,scratch,_quarantine,dotnet-home,gate}`; tools; `<lane>/gate/commit-message-x450.txt` = MESSAGE; `python3 -I <lane>/clone.py '<clone>' seat`; `switch` to the branch; **rebase** onto S2's main (conflict: STOP); blobs again. **PRIOR WORK** (`gh api -X GET`) on an owned path: STOP. dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, `--locked-mode`); Panel.Tests Total 200, Failed 0.
2. **Rules 1-4**: 0 warnings; Total 201, Failed 0.
3. **MUTANTS**, in order.
4. **Chain:** `git add` the 3; OWNED by program (a planted `PS` byte fires; quarantine, restore); ONE whole run (`heavy.py`): total 6271, `failed: 0`; `python3 -I build/repo_rules.py .` prints `RULES: clean (1217 files)`.
5. **CHECKS:** `words.py` on MESSAGE and added lines, exit 0; `--control` 13 of 13; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` 0 (control `_X450_` fires); non-ASCII added 0.
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -3`; OWNED again; push `--force-with-lease=b3011a/x445-oxpd-panel-follow-ups:2221894a73c5c094c7e3e02daedf55a828d3f1ce`; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total 6271 --rules 1217 --skipped-linux 4 --skipped-windows 21 --unit 166 --floor 166 --hardened-scan --guard-linux 48 --guard-windows 49`. Main moved: Q1. Hosted red: STOP.
7. ~75% context: `<briefs>/2026-12-11_B3020A_X450_HANDOVER.md`, last `HANDOVER B3020A-X450: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, rebase, mutants, blobs, NOT RUN (device, browser); FOR RECORDS at `<sha40>`: A m1, m2, B m1, m2 met, A i1 in MESSAGE. **LAST LINE:** `READY B3020A-X450: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## MESSAGE (frozen, 9 lines, LF, final LF; sha256 `0a743bc8c9cc4308dd3b79e42806a4a9d0305995456cbb4ec3330d33bea833ee`, else STOP)
```
Panel: README path sentences made exact; PB12 pins the stylesheet shapes PB11 can read

The Hub README says the phone's number page is on the sign-in's callback,
not at the link's path; the SharePoint README names each exception to
its paths. PB12 pins that the stylesheet holds no @media, no !important
and no longhand or bound of what PB11 reads on a selector it reads. At
Compact PB11 asserts that the rail is hidden (display: none).

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
```

## READ LIST, HOLDS
Whole: `<project>/CLAUDE.md`. By `awk` at 2221894a: `HR` 50-60, `SPR` 42-48, `PBT` 1-45, 325-372, 551-620, `PS` 456-493. No device, Azure or human message; quarantine, never delete.

## AFTER READY
G1 round 2, ONE reader (Tuesday's call).

## Questions with defaults
Q1 main moves before push: (a) rebase (conflict: STOP), Steps 1, 2, 4 again, its hosted numbers, same lease; (b) STOP.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (branch sha40; main sha40; hosted Total T; guard counts; rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
