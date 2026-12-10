From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X459 (kit B3037A, lane AC, HEAVY): tap state, 5-minute idle, timing line.** One commit, gate **G1**. Drafter built nothing: a failure traced to this text is a STOP q.

## WHY (MEASURED by drafter B3037 at bb19c12c, `gh api -X GET` tarball; BASE lines)
`PSS` = `src/Datasec.Suite.Server/Panel/PanelSessions.cs`, `SHO` = `src/Datasec.Suite.Server/ServerHost.cs`, `RTM` = `src/Datasec.Suite.Server/RequestTiming.cs` (new), `SRM` = `src/Datasec.Suite.Server/README.md`, `PA` = `src/Datasec.Suite.Panel/PanelAssets.cs`, `PS` = `src/Datasec.Suite.Panel/PanelStyle.cs`, `SFT` = `tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs`, `STC` = `tests/Datasec.Suite.Server.Tests/PanelScreenTimeoutCellTests.cs`, `RTC` = `tests/Datasec.Suite.Server.Tests/RequestTimingCellTests.cs` (new). READ ONLY: `PR` = `src/Datasec.Suite.Server/Panel/PanelRoutes.cs`, `PF` = `tests/Datasec.Suite.Server.Tests/PanelFakes.cs`, `PCT` = `tests/Datasec.Suite.Server.Tests/PanelCellTests.cs`, `PBT` = `tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs`.
- **Idle:** `PSS:30`, slide `PSS:99`, drop `PSS:133`; the broker follows (`PanelPhoneSignIn.cs:798`, `PanelSignIn.cs:391`); sign-out `PR:611-612`, `PR:767`. Only `STC` T01-T04 pin 3 min (census).
- **Tap:** `:focus` only (`PS:448`, `PS:487`); the script (`PA:18-41`) acts on submit only; `.is-pressed` is a design-system class (`PS:103`): new names.
- **Timing:** `SHO:78` holds the hosting log category at None on purpose (`SHO:67-77`, `SRM:865-880`); it stays. The host gets its own line, route TEMPLATE only (shape `ActionRoute.cs:104-117`); lab console output UNMEASURED.

## RULES (CLOSED; else a STOP q)
The coordinator's design call, inside the product owner's rule of 2026-12-11 (at least 3 minutes; a click extends; sign-out overrides).
1. `PSS:30` `FromMinutes(3)` to `FromMinutes(5)`; `PSS:29` "three minutes" to "five minutes".
2. `PA`: after `PA:40` the lines S1-S11 as C# literals (`        "` + text + `\n" +`); in `PA:5` "and only disables buttons once a form is sent;" to "and disables a sent form's buttons and marks a tap;"; after `PA:14` the line D1.
3. `PS`: C1 after the line holding `.lts a:focus`; C2 after the line holding `.rl-b:focus`.
4. RTM new, frozen below. `SHO`: H1, H2 and a blank line before `SHO:185`; nothing else.
5. `SRM`: the 8 `three minutes`/`three-minute` (lines 282, 364, 377, 892-896) to five; `gets none from this host.` to `gets the host's own timing line only (below).`; `but these two:` to `but these three:`; `route, above). The framework does:` to `route, above), and RequestTiming's: R1` (wrap at 120).
6. `STC`: three to five in lines 8-10 and T01-T04's names; T01 rows `"4:59"`/`"5:00"`, `Advance(ended ? 300 : 299)`; T02 179 to 299; T03 170, 170, 179 to 290, 290, 299; T04 `FromSeconds(300)`. `SFT` F09 (`SFT:17`, `:188`, `:197`, `:198`): the new script's sha256, bytes, line feeds by program (drafter's python, BASE + Rule 2: 1193 B, 33 LF, `f77fa50e08287b51...`; re-compute after a rebase).
```
S1     document.onclick = function (e) {
S2         var t = e ? e.target : window.event.srcElement;
S3         while (t && t.nodeName && t.nodeName.toUpperCase() !== 'A') {
S4             t = t.parentNode;
S5         }
S6         if (t && t.nodeName && t.getAttribute('href')) {
S7             t.className += ' is-tapped';
S8             document.body.className += ' is-busy';
S9         }
S10         return true;
S11     };
D1     /// A tapped link gets the class <c>is-tapped</c> and the body <c>is-busy</c>, so the press shows at once.
C1         ".lts a:active, .lts a.is-tapped { border-color: #0075AD; outline: 3px solid #0075AD; outline-offset: 2px; /* nontext bg:#F1F5F9 */ }\n" +
C2         ".rl-b:active .lt-i, .rl-b:active .rl-i, .rl-b.is-tapped .lt-i, .rl-b.is-tapped .rl-i { background-color: #E5F3FA; }\n" +
H1         // One timing line per request, the route's template only (cells RT01, RT02, P17); first, so a 500 is timed too.
H2         app.Use(RequestTiming.InvokeAsync);
R1 one line per request: method, route template, status, ms; never the path, query, headers, cookies or body (RT01, RT02). The framework does:
M1 Panel: five-minute idle, a tapped link marked at once, a timing line
M2 The panel session idles out after five minutes, not three; the script
M3 marks a tapped link and the page busy and the stylesheet draws it; the
M4 host writes one line per request (method, route template, status, ms).
M5 Cells T05, T06, RT01, RT02. Backlog 383, in part.
```
A labelled line is the text after the label and ONE space; C1 contrast 4.62 (PB02's formula).
**RTM, frozen** (namespace `Datasec.Suite.Server`; implicit usings):
```
/// <summary>One Information line per answer: method, route template (<see cref="NoRoute"/> if none), status, ms; never the
/// path, query, headers, cookies or body. A logger that throws changes nothing.</summary>
internal static class RequestTiming
{
    internal const string Category = "Datasec.Suite.Server.RequestTiming";

    internal const string NoRoute = "(none)";

    private const string Template = "request {Method} {Route} {Status} {Milliseconds} ms";

    internal static async Task InvokeAsync(HttpContext context, RequestDelegate next)
    {
        ArgumentNullException.ThrowIfNull(context);
        ArgumentNullException.ThrowIfNull(next);
        TimeProvider time = context.RequestServices?.GetService(typeof(TimeProvider)) as TimeProvider ?? TimeProvider.System;
        long start = time.GetTimestamp();
        try
        {
            await next(context);
        }
        finally
        {
            try
            {
                string route = context.GetEndpoint() is RouteEndpoint endpoint && endpoint.RoutePattern.RawText is string text ? text : NoRoute;
                (context.RequestServices?.GetService(typeof(ILoggerFactory)) as ILoggerFactory)?.CreateLogger(Category).LogInformation(
                    Template, MethodOf(context.Request.Method), route, context.Response.StatusCode, (long)time.GetElapsedTime(start).TotalMilliseconds);
            }
            catch (Exception)
            {
                // The logger's own failure changes nothing.
            }
        }
    }

    private static string MethodOf(string method) =>
        HttpMethods.IsGet(method) ? "GET" : HttpMethods.IsPost(method) ? "POST" : HttpMethods.IsHead(method) ? "HEAD" : "OTHER";
}
```

## CELLS AND PREDICTION (`[Fact(Timeout = HostRig.CellTimeoutMilliseconds)]`, `PanelRig` of `PF`)
**T05** (`STC`) `T05_sign_out_ends_the_session_at_once_inside_the_five_minutes`: open; 1 s; POST sign-out with the key (as P18), 200; `rig.Sessions.Count` 0 at once; GET Apps 403 SignInAgain.
**T06** (`STC`) `T06_the_served_script_marks_a_tapped_link_and_the_stylesheet_draws_the_press`: served script: S1, `' is-tapped'`, `' is-busy'` once each, no timer, no `location`; served stylesheet: C1's and C2's selectors once each.
**RT01** (`RTC`, `STC`'s namespace) `RT01_each_request_writes_one_line_with_its_method_route_status_and_milliseconds`: open; GET Apps 200; poll (10 ms, at most 5 s) for a line matching `^Datasec\.Suite\.Server\.RequestTiming Information request GET /panel/apps 200 [0-9]+ ms `, then exactly one.
**RT02** `RT02_the_line_holds_the_route_template_never_a_path_query_cookie_or_link`: open; GET browse `?folder=SYNTHETICquery0001`, `/SYNTHETICunmapped0001`, `PhoneLinkPage.PathPrefix + "SYNTHETIClink0001"`; poll for routes `/panel/onedrive/browse`, `(none)`, `/p/{link}`; no captured line holds a planted value or the cookie; P17's control.
Red-first (cells + RTM; Rules 1-3, 5, 6 and H2 not yet): **red = T01("4:59"), T02, T03, T04, T06, RT01, RT02, F09 only** (PREDICTED; T05 is proved by mNoDrop).
Mutants (run, undone, `git diff --quiet`):
- **mThree** `PSS:30` back: reds T01("4:59"), T02, T03, T04. **mNoSlide** `PSS:99` deleted: red T03 (in `STC`). **mNoDrop** `PR:767` deleted: red T05 (in `STC`).
- **mNoTap** script back to BASE's: reds T06, F09. **mNoPress** C1 deleted: red T06.
- **mPath** route = `context.Request.Path.Value ?? NoRoute`: PREDICTED-MINIMUM RT02, P17. **mQuery** route plus `context.Request.QueryString.Value`: red RT02. **mOff** H2 deleted: reds RT01, RT02.
Other reds: STOP q. Server.Tests **+4**, Panel.Tests **+0**, whole **T+4** (PREDICTED).

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3037a-x459`; `<clone>` = `<lane>/clone`; `<src>` = S6's folder; `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3037a/x459-oxpd-app-card-busy-idle-timing` (push only it); launch `Datasec/OXPd2-X459`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404), `DOTNET_ROOT` its folder.
**OWNED PATHS** (`<lane>/gate/owned_x459.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of `PSS`, `SHO`, `SRM`, `PA`, `PS`, `SFT`, `STC`; `A` of `RTM`, `RTC`. **Any other: STOP.**
**PARTITION** (breach = STOP). **Shared with PH (X455): `PA`, `PS`, `SRM`, `SFT`; start on S2's BASE (PH landed or held).** STOP list: **PH** `src/Datasec.Suite.Server/Oxpd1/{PanelPhoneSignIn,PhoneLink,PhoneLinkRoutes}.cs`, `src/Datasec.Suite.Panel/{README.md,Hub/**}`, `tests/Datasec.Suite.Panel.Hub.Tests/**`, `PBT`, `tests/Datasec.Suite.Server.Tests/{PanelPhone*,PhoneLink*}.cs`; **PA** `src/Datasec.Suite.Panel/{Apps/**,States/StateAction.cs}`, `tests/Datasec.Suite.Panel.{Teams,SharePoint,Mailflow,OneDrive}.Tests/**`; **A2** `src/Datasec.Suite.Adapters.Oxpd1.Agents/**`, its tests, `src/Datasec.Suite.Adapters.Oxpd1/README.md`; **F** `build/{release_guard,repo_rules,squash_scan}.py`, `build/tests/**`, `.github/workflows/ci.yml`; **R** `BACKLOG.md`, `CLARIFICATIONS.md`, `SETUP_RUNBOOK.md`. Lane S (not drafted) later claims `PSS`, `STC`.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3037a` not 0 (control `heads/b3030a` 1); dotnet not 10.0.404; an `x459` name in `<briefs>` but this seat's; a pane S3 refuses; `RTM` or `RTC` at BASE; a BASE blob (10 hex) of the 7 `M` paths not S2's.

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3037A_X459_STATUS.md`: `PROGRESS B3037A-X459: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (clock by `date` in that command).
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list, `<lane>/gate/commit-message-x459.txt` (M1, blank line, M2-M5, no labels), sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or branch on an owned path: STOP. Re-print WHY's pointers (mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`). Totals of Panel.Tests and Server.Tests (0: STOP). Filters by class: print one test name of each BASE class first; a filtered Total 0: STOP.
2. **Compile check:** all applied, then each mutant (undone after); an error: STOP q.
3. **Tests first** (red as predicted), then the Rules: 0 warnings, Failed 0, Totals +0, +4; the eight mutants; `PBT`, `PageRuleTests` green (else STOP q).
4. **Chain:** `git add` the 9; OWNED PATHS by program (plant `PR`: fires; quarantine); lock files equal BASE; ONE whole run (`heavy.py`): `failed: 0` (RECORDED, not a STOP: class 247, a Server.Tests cell at its 120 s bound with a CELL-WATCH `step start` line; class 204, a red ALONE of `ContextTests.N08`/`N14`, `ScanTests.S08`/`S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or `TimedOut`/`Answered`); `python3 -I build/repo_rules.py .` clean at S2's count.
5. **CHECKS:** `words.py` on message and added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X459_` fires); non-ASCII added 0; `SRM` `three minutes|three-minute` 0 (control `330 seconds` unchanged).
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+4> --hardened-scan` plus `--rules --skipped-linux --skipped-windows --unit --floor --guard-linux --guard-windows`, each S2's value. **Main moved**: rebase (a PH conflict on a shared path: re-apply the Rules by text, re-compute F09; any other: STOP), Steps 1, 3, 4 again; `--total` moved main's + 4. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% safe stop, `<briefs>/2026-12-11_B3037A_X459_HANDOVER.md`, last line `HANDOVER B3037A-X459: next <n> | done <ns>`.
8. STATUS: PRIOR WORK, red-first, mutant reds, NOT RUN (device, browser, lab log); LIMIT: the printer's own Inactivity Timeout (a device setting). **LAST LINE:** `READY B3037A-X459: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md`. `awk` ranges at BASE (53095 B with CLAUDE.md): `PSS` 1-140, `SHO` 60-80, 183-200, `PA` 1-50, `PS` 100-105, 440-500, `SFT` 1-20, 185-202, `STC` 1-114, `SRM` 278-286, 360-380, 862-898, 919-927, `PR` 585-615, 760-770, `PF` 420-440, 535-590, `PCT` 553-590. HEAVY: `heavy.py` queues, never a STOP. No device, tenant, Azure, HP or human message; no Jira write; quarantine, never delete; no seat id in repo text. No history.md entry, even at wrap: STATUS only.

## Questions with defaults
Q1 an unpredicted red: (a) STOP q; (b) go on. Q2 a cell unwritable, or Q3 an analyzer warning on RTM: (a) STOP q naming it; (b) drop or suppress.

## Stamp
- (S1) STAMP: Tuesday s545 at 10:38. Kit read whole with the Read tool (130 lines, 14091 B); drafter report B3037 read in its BLUF, overlap, D-decisions, Q and UNMEASURED sections. Main = BASE = bb19c12c (GET by Tuesday this action): no landing since the drafting base. The drafter COMPILED AND RAN NOTHING: every red, total and mutant in this kit is PREDICTED, never run on a real output, so a failure traceable to the kit's own wording (a frozen text that does not compile, a predicted red that does not come, a mutant that reds more) is a STOPPED: NEEDS TUESDAY question, not the seat's to amend (stamp checklist 12). Who-decided: line 10's 'the product owner's rule of 2026-12-11' is Kam's own words in the Tuesday terminal just after 10:09, verbatim: 'the users should not be logged out for at least 3min of no innactivity.  any click extends that.  sign out overides it.'; the 5 minutes, the tap mark and the timing line are TUESDAY's design call inside that rule (board bf-04466576dcc6), not Kam's. Outside the frame (checklist 11) for 'never the path, query, headers, cookies or body': (1) a route TEMPLATE names its parameters ({secret}, {link}) and never their values: logged as is, which is the point; (2) an exception's message is never logged (RTM logs only the five fields); (3) an unmapped or handler-cleared endpoint logs '(none)' (D4, UNMEASURED); a method outside GET/POST/HEAD logs OTHER. Tap state LIMIT the seat records as NOT RUN: on Back navigation the printer browser may restore the page with is-tapped/is-busy still set (no pageshow handler, ES5 browser); is-busy has no style rule, so it is harmless markup; WebKit 534's :active and outline-offset are UNMEASURED (report). Security question (checklist 15): the new code takes no new input a caller chooses beyond the method and the route the framework matched.
- (S2) BASE (main sha40; hosted Total T; guards; skipped; unit/floor; rules; PH landed or held; 7 blobs): main bb19c12c819a55b1ef045375f0ac84c43f59e1eb (GET by Tuesday at 10:38; 0 open PRs when read for the X458 stamp; X458's branch b3035d is pushed, not merged: if X458 lands first, main moves and Step 6's moved-main clause applies, its paths are disjoint). Hosted at bb19c12c (tree d088394b = X453's hosted-PASS tree 4fa8e8fb, both read by Tuesday): T 6285; guards linux 48 windows 49; skipped linux 4 windows 21; unit 166 floor 166 (168/168 if X458 landed: read moved main's); rules 1217. So --total 6289 at bb19c12c. PH: HELD (kit B3035A not stamped, not launched): X459 goes FIRST by Tuesday's ruling of the report's Q1 (b); PH rebases after it. 7 BASE blobs (git/trees by Tuesday): PSS 117c15520f, SHO 55dbedf9ba, SRM b42d2a4ec5, PA 42776b6529, PS 52bfb2737f, SFT 5cc9b1c15f, STC 987bf6cd0f. RTM and RTC absent at BASE (tree read). Lane dir absent; matching-refs heads/b3037a 0 (control heads/b3030a 1); x459 names in Briefs 0; dotnet 10.0.404 (printed).
- (S3) PANES AND SLOT: At the stamp: %0 (Tuesday) and %2236 (X458, lane F: build/release_guard.py, build/tests/test_release_guard.py, .github/workflows/ci.yml; no heavy slot, its hosted run in flight) are the seat panes; %1519/%1520 are harness sleepers, not seats. X458 is NOT a STOP. THE HEAVY SLOT IS THIS SEAT'S. Other seats may launch beside this one during its run (light only): X460 (Universal Print pages: src/Datasec.Suite.Panel/Apps/UniversalPrint/**, tests/Datasec.Suite.Panel.UniversalPrint.Tests/**), X462 (src/Datasec.Suite.UniversalPrint/**, src/Datasec.Suite.Jobs.Transport/**), X457 (A2), R457 (records): none is a STOP. PH (X455) and the UP lab-source seat X461 do NOT launch until this seat lands.
- (S4) Q-ANSWERS: Report Q1 (b) X459 first, PH rebases (Tuesday's: Kam's printer test needs the tap feedback and the idle rule before Sunday); Q2 (a) go at 5 minutes, record the walk-away growth for the records lane; the printer's own 180 s timeout (RELAYED) goes to Kam as a separate card, no device change by this seat; Q3 (a) Information kept; Q4 (a) size accepted. Kit Q1 (a) STOP q; Q2 (a) STOP q naming it; Q3 (a) STOP q naming the warning. All Tuesday's.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json level opus) -- build seat, product code + cells, routing table Opus row -- P1 OXPd -- 7d gauge 65% at 10:38.
- (S6) TOOLS-SHA (`<src>` path and files): <src> = /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a (READ-ONLY). clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea (shasum -a 256 by Tuesday this session, equal to B3030A's S6). Copy them into <lane> at Step 1 and run the copies.
- (S7) HARD-STOP (start, push-by, READY-by, stop): start at launch; push by launch + 120 min; READY by launch + 150 min; hard stop launch + 180 min (write HANDOVER and stop).

READ-WHOLE-BY-TUESDAY: DONE
