# GATE B2480: G2 review of OXPd seat X192 (panel shell v2, lane L1, OXPD2-69), round 1 of 2

Reviewer: read-only, Opus 5.5 (row G2). Reviewed 2026-12-02, about 17:15 to 17:45 AEDT.
Repo `datasecau/OXPd_2`. BASE `main` = `4d19333ac10e218f140677ea294006b5324d4d5e`. Head: branch `b2474/x192-panel-shell-v2` = `61e8098f95191e62d4c83339dbf9e5b876617028`.

## What I did (all static, all GETs)
- `gh api -X GET` (OXPd's `GH_CONFIG_DIR`): compare BASE...head; the branch ref and the `main` ref; the open pull requests; the 9 changed files at head and at BASE; the other Panel module files at head (36 `.cs`); the tree of the head (991 blobs); `ci.yml` at head; the head's check runs and workflow runs; the four job logs (`--allow-escape-sequences`; sizes linux 74822, windows 70851, rules 40680, secret-scan 44500 bytes, checked before grep; ANSI stripped before counting); pull request 130's body.
- Programs I wrote and ran (python3 -I, scratchpad only): `recon.py` parses `PanelStyle.cs` at head, requires every line of each of the three constants to be exactly one ordinary literal followed by `+` or `;`, decodes the C# escapes, rebuilds each value and compares it with an extract I built myself from the authority `ds.css`; `sizes.py` lists every rule that sets a size on a target class; small greps for element rules, landed classes and raw literals.
- Read, as claims: the kit, ANSWER-1, the seat's STATUS (READY line present), and the seat's lane logs `mutants_run.out`, `mutants_run_a.out`, `mt-*.log`, `mb-*.log`, and `gate/mutants_x192.json`.
- NOT run: no build, no test, no mutant, no clone with a key, no hosted re-run, no browser or device, no Jira, no write outside this folder.

## Scope and shape
- FOUND: compare reads `ahead_by 2`, `behind_by 0`. Two commits, `0b9605b6` (parent `4d19333a`) and `61e8098f` (parent `0b9605b6`). Both author addresses are the repository identity. Neither message holds a seat id or a B-number. Exactly 9 files: A `PanelProfile.cs` (17), A `PanelShell.cs` (60), A `PanelStyle.cs` (305), M `PanelAssets.cs` (+7 -9), M `PanelFrame.cs` (+1 -1), M `README.md` (+18 -3), A `ShellFrameTests.cs` (266), M `PageScan.cs` (+3 -2), M `PageRuleTests.cs` (+35 -6). These are the kit's nine paths: 4 A, 5 M, no `Apps/`, no app test project, no csproj, lock file or workflow. `ci.yml` at head is byte-equal to BASE (cmp). `main` is still `4d19333a`; no pull request is open. TESTED by GET plus diff of each file against BASE. HOW: compare API, file contents API.

## Commission question (a): line ends can no longer enter `PanelStyle.DesignSystem`, and the value is byte-equal to the authority
- FOUND: `PanelStyle.cs` at head is 24517 bytes, 0 CR, 0 bytes above 0x7E, and 0 occurrences of `"""` (no raw literal; no `@"`, no `$"`). Each of `DesignSystem`, `Shell` and `Legacy` is written as ordinary string literals, exactly one per source line, each ending `" +` or `";`; my parser found 0 lines in any of the three constants that are not one such literal. An ordinary C# literal cannot hold a raw line end, so a CRLF checkout cannot change any value. The only escape in the file is `\n`: the extract holds 0 `"`, 0 `\`, 0 tabs and 0 CR.
- FOUND: authority `ds.css` sha256 `ace1afaa3951087675957ded5425cb725b9d2048299bc2db2a8645e581295efb` (shasum, = THE AUTHORITY), 20069 bytes, 291 lines. My own extract (lines 7-9 + LF + lines 23-291 + final LF) is 273 lines, 18847 bytes, sha256 `3d6459a425e65d884f65c73536173e0c0f490534f11461a6d471a7f33493738b`. The value rebuilt from the generated literals, `DesignSystem + "\n"`, is 273 lines, 18847 bytes, the same sha256, and `equal True` byte for byte. `Shell` equals D3 (b) and `Legacy` equals D3 (c)'s five lines joined by LF (both True).
- TESTED: by program, from the file at head as GitHub serves it (LF). NOT tested: the compiled assembly on Windows. The hosted windows leg is that test, and it is green (question c).

## Commission question (b): the four style mutants re-ran after the fix and MATCH
- FOUND (lane logs, a claim I checked against the head bytes): `mutants_run_a.out` applies each of `mStyleByteDrift`, `mPrimaryShort`, `mStrayColour` and `mLegacyUnscoped` to `PanelStyle.cs` sha256 `73f73f4a142ad59a6654e37954c8e579154f21313251130c8a4ff8a83cf74891`. That is exactly the sha256 of the head's `PanelStyle.cs` as I fetched it. Results: F06+F07 (Failed 3), F06+F07 (Failed 2), R03 (Failed 1), F08 (Failed 1), each `MATCH | undone equal True`; last line `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`. The `mt-*.log` files show the expected `[FAIL]` lines (for example `Expected: 44 Actual: 42`, `Expected: 52 Actual: 50`, `a colour outside the nine at 18884`, F08 `Strings differ` at pos 174), each `Total: 75`.
- FOUND: the six other rows ran in `mutants_run.out` against `PanelShell.cs` `014b1c84...` and `PanelFrame.cs` `1b640b2d...`. Both equal the head's files (sha256 of my fetched copies), so those six runs stand for the head unchanged. All 10 json rows are single, real behaviour edits (OLD/NEW read). In the head file each style OLD text occurs once, and once in the rebuilt stylesheet.
- TESTED: I read the logs and hashed the head files. NOT tested: I re-ran no mutant.

## Commission question (c): hosted windows and linux legs green on the new cells
- FOUND: run `ci` 46825176400, event push, attempt 1, head `61e8098f`: check runs linux, windows, rules and secret-scan, all `completed success`. Both test legs check out `61e8098f95191e62d4c83339dbf9e5b876617028`. linux: `total: 4096` (x2), `failed: 0`, `succeeded: 4092`, `skipped: 4`, `0 Warning(s)`, `0 Error(s)`, `TEST-STEP: dotnet test rc 0, bound 480 s`, `GUARD: clean (40 files)`, `GUARD: clean (38 files; edition oxpd1)`. windows: `total: 4096` (x2), `failed: 0`, `succeeded: 4075`, `skipped: 21`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (41 files)`, `GUARD: clean (39 files; edition oxpd1)`. On both legs the `Datasec.Suite.Panel.Tests.dll ... passed` line is present (2 each); `[FAIL]` 0, CELL-WATCH 0, `failed: [1-9]` 0, `##[error]` 0 (control: `total: 4096` counts 2 per leg). rules: `Ran 133 tests`, `OK`, `UNIT-TEST FLOOR: ran 133, floor 133`, `RULES: clean (991 files)` (the head tree holds 991 blobs). secret-scan: `PLANTED-CONTROL secret-scan: rc 1`, `found under a neutral name 25 of 25`, `294 commits scanned`, `no leaks found`, `NEUTRAL-SCAN-REACH: ... not among the stored objects 0`. Arithmetic: 4084 (BASE `4d19333a` per the seat's GET of its push run) + 12 = 4096.
- Limit (TESTED, partial): the hosted log prints no per-cell line for passing tests, so F01 to F08 and R03 are shown green by the Panel assembly passing on each leg plus the +12 total, not by name. The first commit's windows red was exactly F06 and F08 on CRLF, and the same assembly now passes on windows. I take that as the direct evidence that the fix holds where it failed.

## The G2 brief (kit FOR TUESDAY)
- Design-system text byte-equal: YES (question a).
- Can a v2 page lose a part, reorder parts, or carry two profile classes? Not by the shell's own code. `Render` writes the fixed D2 text and `BodyClass` throws on an undefined value before anything is written. F03 pins the whole Standard page with one `Assert.Equal`. F01 pins one class per profile with the other two absent. `mPartOrder`, `mNoContextTitle`, `mProfileSwap` and `mNoProfileGuard` are each red. Content and footers are written as given (by design, D2), so a caller can still inject markup. That is outside the cells and noted by the seat.
- Any target under 44 px at any profile? Every rule in the stylesheet that sets a size on `hb`, `btn` or `btn-p` (sizes.py): `.hb` 44, `.p-l .hb` 48, `.btn` 44, `.p-l .btn` 48, `.btn-p` 52, `.p-c .btn-p` 48, `.p-l .btn-p` 56; `.p-c .hb` and `.p-c .btn` set padding only. No grouped or compound selector sets a height on these classes, so F07's exact-selector reader misses nothing in today's text. `.chk` 44 / 48 and `.row` 54 to 62 are also at least 44. Only the landed rule `.v1 a, .v1 button { min-height: 40px }` sits under 44, and it is the landed rule unchanged (Info F6).
- Colour outside the nine? None: 212 `#`, every one followed by six hex digits, every one of the nine. 0 hits for `rgb`, `hsl`, `url(`, `@import`, `gradient`, `transparent`, `opacity`, `shadow` over the full served stylesheet I rebuilt.
- Every landed page renders as at BASE except `class="v1"`? The MARKUP does: `PanelFrame.cs` differs by the one D4 line, and every landed cell is green on both legs. The LOOK does not fully: see Minor F1.
- Does any landed cell change? Only R03, as D6 orders (renamed, finder replaced, four plants). `PageScan.cs` gains `"div"` in `AllowedTags` and a two-line comment. `AllowedAttributes` is untouched. No other test file of any project changed.
- Is `div` the only widening of the tag rule? Yes (diff of `PageScan.cs`: line 17 plus the comment).
- Are the mutants real? Yes (question b, and the json rows read).
- CodeQL: not yet run on this head (no pull request yet). See Info F5.

## Findings

### F1 Minor: the design system's element rules change the landed pages' look; P3's "looks as at BASE" and the FOR RECORDS line "so no landed page changes" are not true for looks
- FOUND: the stylesheet now carries the element rules `body { background-color: #FFFFFF; color: #0D293C; ...; line-height: 1.3; }`, `h1, h2, h3, p, dl, dd, ul { margin: 0; padding: 0; }` and `a { color: #0075AD; }` (ds.css lines 8, 9, 221). The `.v1` rules out-rank `body`, `h1` and `ul` for margin, padding, font and size. Nothing in `Legacy` sets colour, line height or the `p` margin. The landed panel pages use `<p>` 58 times and `<a` 44 times (grep over the 36 Panel `.cs` files at head). So landed pages take navy text, `#0075AD` links, line height 1.3 and paragraphs with no margin. No landed class (`apps`, `entries`, `v1`) collides with a design-system class (0 rules for `.apps` or `.entries`).
- This comes from the kit's own frozen D3 text, not from a seat error. The seat surfaced it (STATUS FOR TUESDAY 1) and put a truthful Limits line in the README.
- TESTED: by reading the stylesheet text and the cascade by specificity. NOT tested: rendering. No browser and no device: how the panel draws it is UNMEASURED.
- HOW to close: Tuesday accepts it knowingly for the interval until lanes L4 to L7 restyle the landed pages, and corrects the FOR RECORDS sentence ("no landed page changes" becomes "no landed page's markup or text changes; colours, line height and paragraph spacing follow the design system"), or orders round-2 `Legacy` lines (for example `.v1 p { margin: ... }` and colours). Not a landing blocker: nothing is deployed, and the README states the limit.

### F2 Info: R03's finder is exactly D6, and D6 has two gaps
- FOUND: a named colour (`red`, `navy`) is not found. An eight-digit `#RRGGBBAA` whose first six digits are one of the nine passes, so alpha is unseen. Today's text holds neither (212 six-digit colours, 0 `#` not followed by six hex digits). TESTED by reading the finder code; I did not run it. HOW: a later lane may add a named-colour list and a "seventh hex digit" rule.

### F3 Info: F07 reads only exact selectors, and `.btn-q` is outside its target list
- FOUND: F07 does not see grouped or compound selectors (the seat names this). Today none exists for the four classes (sizes.py). `.btn-q` sets `line-height: 42px` and no height of its own. It is not one of F07's targets (kit-frozen list). TESTED by listing rules. HOW: no action this round.

### F4 Info: the landed `PanelAssets.Script` is still a raw literal, so a Windows checkout carries CRLF into it
- FOUND: `PanelAssets.cs` keeps `public const string Script = """` (lines 11 to 26, landed, unchanged by this lane, CHECK (4) byte-equal). The repository has `.gitattributes` only under `contracts/oxpd1`, `contracts/oxpd2` and `Adapters.Oxpd2/Generated`. No cell pins Script's bytes, so a Windows host serves it with CRs (JavaScript tolerates this). Not this lane's file. HOW: a records item for a later lane (an `eol=lf` attribute, or the same plain-literal form).

### F5 Info: CodeQL has not run on this head yet
- FOUND: the head's check runs are the four `ci` jobs only. The commit status reads `pending`, total 0. Pull request 130's head shows `CodeQL` and `Analyze (csharp|python|actions)` as pull-request checks. HOW: before the merge command, the pull request's own checks (ci on `pull_request` and CodeQL) must read success on head `61e8098f`.

### F6 Info: the landed `.v1 a, .v1 button { min-height: 40px }` is under the 44 px rule
- FOUND: this is the landed rule scoped, unchanged in value, as D3 (c) orders. OXPD2-69's "no target under 44 x 44" is met for the shell's targets. The landed targets reach 44 only when lanes L4 to L7 move them into the frame. TESTED by reading the rule.

## Not found (checked, clean)
- No raw literal in any new file. No `Thread.Sleep`, `Task.Delay`, `Console.Write` or `ILogger` in the new code (read whole). No csproj, lock file, workflow, `Apps/` or app test project touched. `PanelShell` has no caller outside `ShellFrameTests.cs` (among the 36 fetched Panel `.cs` files only `PanelShell.cs`, the test file and `PanelProfile.cs`'s XML doc `cref` name it; grep -l). The `RenderedPage` CSP is `PanelFrame.ContentSecurityPolicy`, pinned by F03 against `ShellPageTests.Csp`. The README changes match D7, and the extra Limits line is truthful.
- Deviations 1 to 13 in STATUS: each read; none moves a FROZEN name, a cell assertion or a mutant row (F08's arguments were swapped for analyzer xUnit2000, which leaves the assertion the same).

## Verdict
No Blocker, no Major. One Minor (F1, which traces to the kit's own frozen D3, to be accepted knowingly or answered in round 2) and five Info. The head may land by squash, pinned to `61e8098f95191e62d4c83339dbf9e5b876617028`, once the pull request's own checks read green (F5). Landing order: this lands first; X193 opens its pull request after.

GATE B2480: GO WITH FINDINGS @ 61e8098
