# G2 VERDICT B2551: OXPd seat X225 (Server docs: two README rows and the panel routes' summary)

Reviewer: independent read-only G2 (Opus 5.5), Tuesday s371 commission B2551. Clock 17:03:24 to 17:05:14 AEDT 2026-12-03 (`date`).
Scratch: `scratch/` beside this file (tarball of the head, three blob sets by GET, three hosted job logs). Nothing written anywhere else; no PR opened or touched; no build, no test run.

## What was read (GitHub GETs under OXPd's GH_CONFIG_DIR)
- `git/ref/heads/main` = `95448d0c18d3bf295198a7cb8a93e905366c8420`; `git/ref/heads/b2544f3/x225-server-docs-minors` = `349b55dd814668d9086db3c6a520368b3fd0d3c0` (both as the commission says).
- `compare 85c61008...349b55dd`: ahead 1, behind 0, 2 files, both `modified` (`Panel/PanelRoutes.cs` +4 -2, `README.md` +2 -2). Commit parent `85c61008` (one parent). Message: subject starts `OXPd server docs:`, body the one Co-Authored-By line; no seat id or B-number (scan 0).
- `compare 95448d0c...349b55dd`: diverged, ahead 1, behind 1, merge base `85c61008`.
- The diff read WHOLE (commit patch by GET), and the head's tree whole by tarball (1081 files).

## PR 157 overlap and the merge onto 95448d0c
- `compare 85c61008...95448d0c` lists 12 files, all under `src/Datasec.Suite.{Graph,Onboarding,OneDrive,SharePoint}/` and their `tests/`; grep for `Server/README.md|PanelRoutes.cs|LibraryWiring.cs|Panel/` over that list: 0 rows (rc 1). **No overlap.**
- sha256 by contents GET at `85c61008`, `95448d0c` and the head: `README.md` `7df5ec68...` / `7df5ec68...` / `d66063c5...`; `PanelRoutes.cs` `c18ffb0e...` / `c18ffb0e...` / `28cf1fcc...`; `LibraryWiring.cs` `9143b43f...` at all three. Both owned blobs are unchanged on main since the merge base, and the head's are the kit's PREDICTED column. **The head merges cleanly onto 95448d0c** (DERIVED: no path changed on both sides, so a three-way merge has nothing to resolve; no merge was executed, no write verb run). The squash result of the two owned files equals the head's blobs.

## The diff against the kit
- **E1/E2** (README `:316`, `:317`): the NEW texts equal the kit's frozen texts word for word. Only those two rows change (diff 2 `-` / 2 `+`).
- **E3** (`PanelRoutes.cs:22`-`:25`): the NEW text equals the kit's. `diff` of the file with every `///` line removed, BASE vs head: rc 0, **no code line moved**; 807 -> 809 lines.

## Is each new clause true at source (head, `Composition/LibraryWiring.cs`, unchanged since BASE)
- `:31` Graph options made at the Graph client's first resolve; `:44` Entra options at the Entra wiring's first resolve (`:45`-`:51`: EntraTokenClient -> EntraSignIn and EntraTokenRefresher; resolved at the sign-in start `Oxpd1/SignInRoutes.cs:146`, `ServerHost.cs:102` deferred, and the refresh through `DeferredRefresher` `:55`).
- `:157` `ExtraScopes = [GraphDefaultScopeOf(options)]` runs on every successful path of `EntraOptionsOf`; `:173`-`:174` calls `GraphOptionsOf`, which reads the cloud first (`:77` -> `CloudOf`, refusal by `GraphCloudKey` `:110`) and, for Custom, the base address (refusals by `GraphBaseAddressKey` `:85`, `:95`). With no authority set, `:140` reads the cloud earlier still (same key). The `catch (ArgumentException)` at `:160` does not re-key it: `SuiteHostException : Exception` (`Composition/SuiteHostException.cs:37`). Non-Custom clouds never read the base address (`:78`-`:80`), so "only for `Custom`" and "For any other cloud it is not read" stay true.
- "the first sign-in start or refresh" is the table's own phrase for the Entra wiring (`README.md:319`, unchanged). "which asks for the Graph resource's `.default` scope": `:157`, `:168`-`:174`. **E1 and E2 TRUE.**

## Page census (member mention, `grep -n -o -E '[A-Za-z]+Page\.[A-Za-z]+'` over `PanelRoutes.cs` at the head; 10 rows)
`:146` LauncherPage.Render; `:179` BrowsePage.PageSize (constant); `:246` BrowsePage.Render; `:280` ScanPage.Render; `:423` PrintPage.Render; `:523` SignOutPage.RenderAsk; `:568` SignOutPage.RenderDone (method group); `:700` PrintPage.IsPrintable (a test); `:773`, `:791` ErrorPage.Render. (Each = the kit's BASE line + 2.) Control: `RenderAsync|WriteAsync|text/html` over the file: every HTML write goes through `WriteAsync` (`:779`-`:808`), whose renders are only those above; the one other body (`:798` `FallbackPage`) is `text/plain`, not a Panel page; the assets (`:572`, `:575`) are the "two assets". **8 render rows over 7 pages; the summary names all 7 and nothing else** (launcher; browse, scan, print; sign-out question = RenderAsk; signed-out page = RenderDone; error page). "each at the device's profile" applies to browse, scan and print, and each of those three takes `profile` (`:246`, `:280`, `:423`); the launcher does not and is not so described. **E3 TRUE.** Other `*Page` classes in `src/Datasec.Suite.Panel` (SharePoint, Teams, Mailflow, UniversalPrint pages) are not referenced in `PanelRoutes.cs`, so not naming them is correct.

## D-1 (doc-comment crefs) closed
`<see cref="PanelPaths"/>` targets `public static class PanelPaths` at `src/Datasec.Suite.Panel/PanelPaths.cs:7`, namespace `Datasec.Suite.Panel` (`:1`), imported by `using Datasec.Suite.Panel;` at `PanelRoutes.cs:11`; it is the only type of that name in `src/` (grep 1 row); the same simple name is used in code in the same file (`:115`, `:395`, `:504`), which the hosted builds compile with 0 errors. `PanelSessions` is `internal sealed class` in `Datasec.Suite.Server.Panel` (`PanelSessions.cs:19`), the file's own namespace. Both cref texts are byte-unchanged from BASE (the edit only moves `PanelPaths`' cref to another line). **Resolution: DERIVED true; by a doc-diagnosing compiler: UNMEASURED** (no `GenerateDocumentationFile` in the repo, so no instrument here proves it; not run by me: no build allowed).

## Hosted run (re-read by GET)
Run 47045831019: push, head_sha `349b55dd...`, branch `b2544f3/x225-server-docs-minors`, attempt 1, completed success; jobs linux, windows, rules, secret-scan each success; check-runs on the head: 4, all success. Job logs (ANSI stripped): linux `total: 4639` x2, `succeeded: 4635`, `skipped: 4`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (40 files)`; windows `total: 4639` x2, `succeeded: 4618`, `skipped: 21`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (41 files)`; rules `Ran 149 tests`, `UNIT-TEST FLOOR: ran 149, floor 149`, `RULES: clean (1081 files)`. Arithmetic: 4639 = S2 4639 + 0; 1081 = 1081 + 0; 4635 + 4 = 4618 + 21 = 4639. **Equal to the kit and STATUS.** No evidence rests on the security-service stall window (this run 16:52 onward). CodeQL: no pull request yet; not read (Tuesday reads it on the PR).

## Findings
- **I-1 (Info) D-1: the summary's crefs resolve DERIVED, UNMEASURED by a compiler.** `PanelRoutes.cs:24` -> `src/Datasec.Suite.Panel/PanelPaths.cs:7` via `using` `:11`; instrument: source read + grep census. The kit's Step 4 parenthesis ("its `<c>` and `<see cref>` resolve") over-claimed what a build without `GenerateDocumentationFile` checks; a kit-wording point, not a defect of the change.
- **I-2 (Info) the edited summary leaves a short orphan line.** `PanelRoutes.cs:25` `/// Every route answers 403 to a` (32 characters) before `:26` continues the sentence: the program inserted text without re-flowing the paragraph. Cosmetic; renders identically in XML docs. Instrument: diff read.
- **I-3 (Info) "at the paths of PanelPaths" is looser for two of the named pages.** `PanelRoutes.cs:22`-`:24`: the error page and the signed-out page are answers at other routes' paths, not paths of their own in `PanelPaths`; this sentence shape dates from BASE `85c61008` (`:22`-`:23`), the new parenthesis only makes it visible. Instrument: source read.
- **I-4 (Info) the Graph keys are reached at the Entra wiring only after the earlier Entra keys pass.** `LibraryWiring.cs:128`-`:130` judge TenantId, ClientId and HostName before `:140`/`:157`; "judged at the first use ... whichever comes first" holds in the same sense the table already uses for `Suite:Entra:Authority` (`README.md:321`). Landed behaviour, sha `85c61008`. Instrument: source read.
- **I-5 (Info) CodeQL unread.** No pull request exists; the branch push runs no Analyze. Read it on the PR before landing.

No Blocker, no Major, no Minor. MIN-CHECKS for the PR: 8 (landing.txt).

GATE B2551: GO WITH FINDINGS @ 349b55d
