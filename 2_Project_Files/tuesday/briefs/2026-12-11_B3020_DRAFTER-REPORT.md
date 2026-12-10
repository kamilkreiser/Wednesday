STARTABLE: YES after the stamp (kit B3020A, seat X450). The kit is the X445 fix round on 2221894a: two README sentences (A m1, A m2), one premise cell PB12 plus a PB11 doc sentence (B m1, m2), and a message that says the rail is hidden at Compact (A i1). There is no product code. Main 3eba0c4c (PR 294) is disjoint from the three owned paths, so the seat rebases and lease-pushes.

# B3020 DRAFTER REPORT: OXPd_2 X450, the X445 fix round (attempt 3, for Tuesday s541)

Drafter B3020 (claude-opus-5-5). `date` reads: 05:36:28 (start), 05:36:52, 05:49:28, 05:49:49 AEDT. The kit did not exist at start. The quarantined partials of attempts 1 and 2 were not opened as sources; everything below is fresh from the templates and from the source at 2221894a. Marks: MEASURED / RELAYED / DERIVED / PREDICTED.

Files written (only these three):
- kit `2026-12-11_B3020A_SEAT-X450_oxpd-x445-panel-fix-round.md`: 10225 B, ASCII only, Stamp S1-S7 `____`, last line `READ-WHOLE-BY-TUESDAY: ____`.
- its `.measured`: 9 of 9 claims measured. `stamp_check.py` gives rc 0 in launch mode, and rc 0 in stamp mode with `STAMP_CHECK_REPO` = a clean scratch checkout at 2221894a.
- this report.
Scratch: `/private/tmp/claude-501/s/381380364079/scratchpad/b3020/` (`clone/` at 2221894a, `rt/` the round-trip checkout, `texts/` the frozen texts and the stylesheet model, `tools/build_rt.py`, `mut.py`, `pb12model.py`).

## Re-measured base (gh api -X GET, OXPd_2 GH_CONFIG_DIR by path), printed at 05:36:52 and 05:49:49
- Branch `b3011a/x445-oxpd-panel-follow-ups` = **2221894a73c5c094c7e3e02daedf55a828d3f1ce** (`matching-refs/heads/b3011a` = 1; control `heads/b2836` = 4).
- main = **3eba0c4c7dbc17771b6566f575e94d888d457dd9**. Compare 6ca09c66...3eba0c4c: ahead 1, behind 0, one commit (PR 294). Its 4 files are all `modified`: `.github/workflows/ci.yml`, `README.md`, `build/release_guard.py`, `build/tests/test_release_guard.py`. Branch vs main: ahead 1, behind 1.
- Contents-API blob shas of the 3 owned paths at 3eba0c4c equal those at 6ca09c66 (HR 7209cf4706, SPR d6d731d485, PBT ae6dc1a313). So the rebase is clean on the owned paths, and X445's other 5 paths are not touched by PR 294 either (DERIVED).
- Open PRs 0. `<project>/.tools/b3020a-x450` absent. Briefs `x450` names 0 (control x445 2).
- Hosted numbers for main 3eba0c4c are **RELAYED from Tuesday** (hosted3.py, push run 48567814073): total 6261 both legs, rules 1217, unit 166 floor 166, skipped 4 / 21, guards 48 / 49. I did not re-read that run. The kit's Step 6 uses `--total 6271` = 6261 + X445's 9 (measured by X445) + PB12's 1 (PREDICTED: one Fact). It also uses `--rules 1217 --unit 166 --floor 166 --guard-linux 48 --guard-windows 49`.
- `<src>` sha256 first-16: clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421 (equal to X445's S6).

## Code lines cited, re-read at 2221894a (git show in my scratch clone)
  - `PhoneLinkRoutes.cs:49`: `internal const string Path = PhoneLinkPage.PathPrefix + "{link}";`
  - `PhoneLinkRoutes.cs:140`: `internal static async Task CallbackAsync(HttpContext context, PhoneLink link, string? device, string state)`
  - `PhoneLinkRoutes.cs:167`: `await PanelRoutes.RenderAsync(context, StatusCodes.Status200OK, () => PhoneLinkPage.RenderNumber(new PhoneNumberView(number, name)));`
  - `PhoneLinkRoutes.cs:172`: `await PanelRoutes.RenderAsync(context, StatusCodes.Status403Forbidden, PhoneLinkPage.RenderNotFinished);`
  - `PanelSignIn.cs:344`: `if (IsStateText(state) && phone.FindAway(state, out string? device) is PhoneLink link)`
  - `PanelSignIn.cs:346`: `await PhoneLinkRoutes.CallbackAsync(context, link, device, state);`
  - `ServerHost.cs:205`: `app.MapGet(Oxpd1SignInRoutes.CallbackPath, PanelSignInRoutes.CallbackAsync);`
  - `ServerHost.cs:217`: `app.MapGet(PhoneLinkRoutes.Path, (HttpContext context, PanelPhoneSignIn phone) => PhoneLinkRoutes.GetAsync(context, phone));`
  - `ServerHost.cs:218`: `app.MapPost(PhoneLinkRoutes.Path, (HttpContext context, PanelPhoneSignIn phone) => PhoneLinkRoutes.PostAsync(context, phone));`
  - `SignInRoutes.cs:38`: `internal const string CallbackPath = "/oxpd1/signin/callback";`
  - `PanelShell.cs:64`: `b.Append("<div class=\"rail\"><a class=\"rl-b\" href=\"").Append(PanelPaths.Apps).Append("\"><span class=\"rl-i rl-bars\"></span><span class=\"rl-t\">")`
  - `PanelShell.cs:78`: `b.Append("<a class=\"rl-b").Append(on).Append("\" href=\"").Append(target).Append("\">").Append(inner).Append("</a>");`
  - `PanelShell.cs:82`: `b.Append("<a class=\"rl-b rl-so\" href=\"").Append(PanelPaths.SignOut).Append("\"><span class=\"rl-i rl-door\"></span><span class=\"rl-t\">")`
  - `PanelShell.cs:102`: `string signOutLink = "<a class=\"hb\" href=\"" + PanelPaths.SignOut + "\">" + signOut + "</a>";`
  - `PanelShell.cs:112`: `b.Append("<link rel=\"stylesheet\" href=\"").Append(PanelPaths.Stylesheet).Append("\">\n");`
  - `PanelShell.cs:116`: `b.Append("<div class=\"hdr\"><div class=\"hdr-l\"><a class=\"hb\" href=\"").Append(PanelPaths.Apps).Append("\">").Append(apps)`
  - `PanelShell.cs:124`: `b.Append("<script src=\"").Append(PanelPaths.Script).Append("\"></script>\n");`
  - `LauncherPage.cs:151`: `internal static string? Target(PanelApp app) => app switch`
  - `LauncherPage.cs:153`: `PanelApp.OneDrive => PanelPaths.OneDriveBrowse,`
  - `LauncherPage.cs:154`: `PanelApp.SharePoint => SharePointPaths.Sites,`
  - `LauncherPage.cs:155`: `PanelApp.Teams => TeamsPaths.Joined,`
  - `LauncherPage.cs:156`: `PanelApp.Mailflow => MailflowPaths.Inbox,`
  - `LauncherPage.cs:157`: `_ => null,`
  - `SitesPage.cs:66`: `return PanelShell.Render(profile, app, title, new ShellPlaces(CommonLayout.HeaderLinks(CommonApp.SharePoint), string.Empty, string.Empty), content, left, string.Empty);`

Two corrections to the commission's citations, both in the kit:
- `PanelShell.cs:78` is the rail's link to each app's first page. Its target is `LauncherPage.Target` (OneDrive `PanelPaths.OneDriveBrowse`, SharePoint `SharePointPaths.Sites`, Teams `TeamsPaths.Joined`, Mailflow `MailflowPaths.Inbox`), so it is **not** all `PanelPaths` as the commission's item 2 reads. NEW2 says this. See Q1.
- The stylesheet is at `PanelShell.cs:112`; the script is at `:124`, not `:112`.

## The four fixes as frozen
- **A m1 (NEW1, HR:53-54 -> 4 lines).** The phone side keeps "serves it at `PhoneLinkPage.PathPrefix` and the link, GET and POST". It gains: "but for the number to tap on the printer, which is not served there: `PhoneLinkRoutes.CallbackAsync` serves it on the sign-in's callback, `Oxpd1SignInRoutes.CallbackPath`, where a sign-in that did not finish is drawn too". The last clause is true by `:172`. The page list on HR:57 is unchanged.
- **A m2 (NEW2, SPR:44-47 -> 6 lines, width <= 117).** The exception is split by owner:
  - the shell's: launcher and sign-out (`PanelPaths.Apps`, `PanelPaths.SignOut`), each other app's first page from the rail (`LauncherPage.Target`), stylesheet and script (`PanelPaths.Stylesheet`, `PanelPaths.Script`);
  - the site list's information and guide links, "the only `CommonPaths` (also under `/panel/sharepoint/`)". This answers verdict A's note that `CommonPaths.SharePointInfo/Guide` sit under `/panel/sharepoint/`.
  - The query and field names sentence is kept verbatim, reflowed.
- **B m1 + m2 (FIELDS, CELL, HELPER, NEW3 in PBT; the reader is not rewritten).**
  - PB11's code relies on these names: `width`, `height`, `margin` side 0 and 3, `padding` side 3, `top`, `bottom`, `display`. It reads them over 7 selectors (`.frame`, `.lts`, `.lts li`, `.cnt`, `.rail`, `.rl-b`, `.rl-so`), each plain or under `.p-s`/`.p-c`/`.p-l` (`PBT:337-371`, `Fit` 577-597, `Find` 552-570).
  - So the banned longhands and bounds are exactly: `margin-top`, `margin-left` (the margin sides read), `padding-left` (the padding side read), and `min-width`, `max-width`, `min-height`, `max-height` (the bounds of width and height). `top`/`bottom`/`display` have no longhand.
  - `FitFindings` returns three kinds of finding: every `@media`, every `!important` (case-insensitive, `!\s*important`, comments taken out), and every banned name on a read selector.
  - PB12 (one `[Fact]`) asserts these:
    - no finding on `PanelAssets.Stylesheet`;
    - each planted shape fires: `@MEDIA` and `! Important` appended to the stylesheet; 7 selectors x 7 names x 4 prefixes = 196 single findings;
    - a scope control is empty: `margin` shorthand on `.lts li`, and `margin-top` on an unread selector.
  - NEW3 adds a doc sentence to PB11 naming B's limits: longhand, min/max bound, padding or border on the tile's content box, `!important`, more-class selectors, `@media`. It says PB12 pins the first, second, fourth and sixth on the read selectors. The padding/border and more-class limits are named, not pinned (out of the closed list).
  - Python model of `PS` at 2221894a (`texts/stylesheet.css`, the five parts joined as `PanelAssets.cs:49`): 407 rules, `@media` 0, `!important` 0, none of the 7 names on a read selector. The Legacy `min-height: 40px` is on `.v1 a, .v1 button`, which PB11 does not read. The planted rows give 196 of 196 single; the control gives empty. This is a model of the C#, not a run: PREDICTED for the cell.
- **A i1 (MESSAGE).** "At Compact PB11 asserts that the rail is hidden (display: none)." The word "fits" is not used for the rail.

## Mutants: census (ledger s539 rule)
Three one-line `PS` mutants, each line count 1 in PanelStyle.cs (MEASURED), one per banned shape class. The 196 planted rows inside PB12 cover each of the 7 names on each selector:
- mMedia (`.p-l .rl-so` wrapped in `@media screen { ... }`), mImportant (`.p-l .rl-b` `height: 48px !important`), mLonghand (`.p-c .lts li` + `margin-top: 60px`, a real Compact overflow 172 > 124 that PB11 misses).
- Model, by mutant: the parsed rule list is unchanged by mMedia (the regex skips the `@media` wrapper) and changes one rule's declarations under the other two. PB11 stays green under all three: Standard, Compact and Large all modelled green. PB12 finds exactly `@media`, `!important`, `.p-c .lts li margin-top`.
- Census over the WHOLE `tests/` tree, by `git grep`:
  - 18 files read `PanelAssets.Stylesheet` or a `PanelStyle` part.
  - Only Panel.Tests cells parse `Playbook` declarations: PB01 `GeometryFindings`, PB02 `ContrastFindings`, PB06 (`Last(.rl-b height)`, plain selector), PB11, and R03 `StyleFindings`. ShellFrameTests F06/F08/F10 pin the DesignSystem, Shell and Legacy parts and `lst` only.
  - PB01 skips the mutated selectors: `lts`, `rl-b` and `rl-so` are not design-system classes (model: DS classes include `p-c` and `p-l`, not those three).
  - PB02/R03: no hex, style word or named colour is added. "important", "media" and "screen" are not in R03's lists.
  - Class-token cells (StatePage 362, ShellPlaces 191, the *V2Tests, HubPage, PhoneLinkPage) see the same class set (model: equal).
  - Server cells compare the served sheet to `PanelAssets.Stylesheet` itself, so they stay equal.
  - No sha or length pin of the whole sheet or of `Playbook` exists (grep 0).
  - **Expected red per mutant: PB12 only, 1 row (Failed 1 of 201 in Panel.Tests).** I have no PREDICTED-MINIMUM hedge for Panel.Tests. The other test projects are not run under mutants (as X445).
- Red-first shape: as X448, the cell is green at once (a premise), and the mutants show the red.

## Blobs by round trip
`build_rt.py` builds the kit from the frozen text files. It then parses the kit's OWN fences (TEXTS labels, MESSAGE), asserts them byte-equal to the files, and applies Rules 1-3 to a fresh checkout of 2221894a. The old spans are checked by sha256 first-16: HR 53-54 `c38b1e480f0c37e5`, SPR 44-47 `d029eb6a26758bf6`, PBT 330-332 `ab36873dbe889481`. The anchors at PBT 40/371/597 were asserted. Run on every rebuild (6 times, the last after the final trim), the result is:
- HR `6cbde9a0879ff3551fe299a60ee7c537342ff410`, SPR `2f41a2c1f265c2495e089547955b95284f922043`, PBT `2b59ac020e8fbf25c79fc9111f532d5a54b28113`.
- Diff +40 -5 (HR 3/1, SPR 5/3, PBT 32/1).
- `python3 -I build/repo_rules.py` on the round-trip tree and on clean 2221894a: `RULES: clean (1217 files)` both.

## Words checks on the frozen subject, message and every added line (commission rule)
- MESSAGE: 9 lines, 494 B, sha256 `0a743bc8c9cc4308dd3b79e42806a4a9d0305995456cbb4ec3330d33bea833ee`. Subject 86 characters. It carries the Co-Authored-By trailer (X448 shape).
- `python3 -I words.py MESSAGE.txt added.txt` (added.txt = the 40 added lines of the round-trip diff: NEW1-3, FIELDS, CELL, HELPER) gives every class 0, bytes outside ASCII 0, `WORDS: clean (2 files)`, rc 0.
- `words.py --control` gives `CONTROL FIRED: 13 of 13`, rc 0.
- Seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])`: 0 in each of MESSAGE, added.txt, NEW1, NEW2, NEW3, FIELDS, CELL, HELPER. Control `x _X450_ y` gives 1.
- Non-ASCII: 0 in the message, the added lines and the kit.

## Read lists (`wc -c`)
- **Seat:** kit 10225 + `<project>/CLAUDE.md` 12166 + awk ranges at 2221894a (HR 50-60 1235, SPR 42-48 600, PBT 1-45 2651, 325-372 2900, 551-620 3006, PS 456-493 3353 = 13745) = **36136 B**, under 60 KB. stamp_check's whole-file upper bound in stamp mode is 120004 B (cap 153600).
- **Mine:** commission 5646 + X448 kit 12756 + .measured 2369 + B3016 report 9091 + X445 kit 13192 + ANSWER-1 960 + B3011 report 8196 + X445 STATUS 7438 + verdicts 14619 + 8276 = 82543 B. On top of that I read source ranges.

## Partition beside (in the kit)
- **X451**, the X446 fix round (Lane A), running now: it owns `src/Datasec.Suite.Adapters.Oxpd1.Agents/**` and its tests. 0 shared paths with HR, SPR, PBT.
- **PR 294** landed as main 3eba0c4c: `build/**`, `ci.yml`, root `README.md`. 0 shared.
- **Lane S X449**, if launched: Server only. The kit's mutants touch `PS` (Panel) temporarily; no Server path.
- **Records R454**: BACKLOG and CLARIFICATIONS. B m3 (485 render UNMEASURED) and A i2-i4 go there, not into code.

## Kit size
The commission asks for 5 to 10 KB. A first build was 15 KB, so I trimmed the prose and the frozen texts to 10225 B (under 10 KiB). The frozen code and texts are about 4 KB of it. What the trim cost:
- the kit's WHY is a line-reference line (the evidence is here);
- the X445 kit's "lock files equal BASE" check is dropped from Step 4. Nothing restores or changes lock files in this round, and OWNED would catch any lock-file diff;
- the "no seat id in the repo" hold is carried by Step 5's regex.

## Questions for Tuesday (each with a default)
- **Q1** (NOT in the kit's Questions section; it is answered by NEW2 as frozen). The commission's item 2 says that the shell's links to the apps are `PanelPaths`. At `PanelShell.cs:78` they are `LauncherPage.Target`, which gives three other apps' own path classes. Default **(a)**: NEW2 as frozen, which names `LauncherPage.Target`. (b) Use the commission's wording, which would be false for Teams and Mailflow.
- **Q2** (kit Q1) Main moves again before the push. Default **(a)**: rebase (conflict: STOP), Steps 1, 2 and 4 again, that main's hosted numbers, the same lease.
- **Q3** The banned list is the 7 physical names that PB11's code relies on. Logical equivalents (`margin-block-start`, `margin-inline-start`, `padding-inline-start`, `inset`) are not banned and not named. Default **(a)**: as frozen, the commission's "exactly the ones PB11 relies on". (b) Add the four (about +60 B in FIELDS).
- **Q4** Three file mutants, one per shape class, plus 196 planted rows in the cell, instead of one file mutant per banned name (9). Default **(a)**: as frozen. (b) Nine mutants, about 6 more Panel.Tests runs.
- **Q5** The gate after READY is G1 round 2 with ONE reader, as for X448. Default (a).

## UNMEASURED / PREDICTED / RELAYED
- No build (commission rule). PB12 and FitFindings have not compiled; a compile error is a STOP at Step 2. API shapes used are in the repo already: `string[].Contains(x, StringComparer.OrdinalIgnoreCase)` at PageRuleTests.cs:230, `new[] {...}.Select(` in 3 test files, and `MatchCollection.Select`. `TreatWarningsAsErrors` is true (Directory.Build.props:6), so an analyzer warning would also stop Step 2.
- These are PREDICTED: Panel.Tests 200 -> 201; whole run 6271; each mutant's red; PB12 green at head (from the python model).
- Main's hosted numbers are RELAYED from Tuesday. The rebased tree's owned blobs are DERIVED from contents-API equality.

## Outside the fences
- None crossed. Git write verbs ran only in my scratchpad clones (`clone`, `checkout`). On the project's X445 lane clone I used it only as a clone source.
- GitHub: `gh api -X GET` only, under OXPd_2's GH_CONFIG_DIR passed by path. I opened no `4_Credentials` or `3_Access_Keys` file. No dotnet and no build. `repo_rules.py` ran on scratch trees only.
- Hooks refused 4 commands before they ran, so nothing executed: two `git -C $VAR checkout` lines read as outside (re-issued with literal scratch paths), one `$T/..` redirect, and one zsh word-split `set -- $spec` (re-issued under bash). The first refusal also skipped writing `build_rt.py`; I wrote it with the Write tool.
- The kit file did not exist at start (05:36) nor at the two checks before I wrote it (about 05:43, and in the same command that wrote it at 05:49).

## Progress
- 05:36:36: started; commission read whole.
- 05:36:48: templates read whole (X448 kit, .measured, B3016 report; X445 kit, ANSWER-1, B3011 report, STATUS; verdicts A and B).
- 05:37:29: measured by gh GET: branch 2221894a (matching-refs b3011a = 1), main 3eba0c4c (6ca09c66 + 1, PR 294: ci.yml, README.md, build/release_guard.py, build/tests/test_release_guard.py); 3 owned blobs equal at 6ca09c66 and 3eba0c4c; open PRs 0. Scratch clone at 2221894a.
- 05:39:19: sources re-read at 2221894a (PhoneLinkRoutes, PanelSignIn, ServerHost, PanelShell, LauncherPage, PanelPaths, CommonPaths, PB11 + helpers, PanelStyle modelled in python: 407 rules, @media 0, !important 0).
- 05:41:02: census greps of tests/ done for stylesheet readers (18 files) and the mutated texts; python model of mutants next.
- 05:43:23: frozen texts drafted (NEW1 Hub, NEW2 SharePoint, NEW3 PB11 doc, FIELDS, CELL PB12, HELPER FitFindings, MESSAGE); python model: PB12 green at head, 196 planted rows single, mutants red PB12 only. Writing kit.
- 05:45:35: mutant census done (PB12 only, 1 row each; see below). First kit build was 15 KB: trimming texts and prose to the 10 KB cap.
- 05:49:16: kit written (10225 B, ASCII), round trip blobs HR 6cbde9a0, SPR 2f41a2c1, PBT 2b59ac02; words clean, control 13 of 13.
- 05:49:54: stamp_check --init wrote 9 claims; sidecar filled 9 of 9; rc 0 in launch mode and rc 0 in stamp mode (STAMP_CHECK_REPO = clean scratch checkout at 2221894a). Writing the full report.

DRAFTER B3020: DONE
