STARTABLE: YES  (kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2388B_SEAT-X163_oxpd2-onedrive-cut-cells-agents-wording.md`, sidecar `.measured` beside it: `stamp_check.py` exits 0, 111 claims, 111 measured; 9 `____` slots left for Tuesday's stamp)

Drafter: Sonnet, read-only, commission B2388 lane B. Clocks: first read about 18:06, last `date` 18:13:12 AEDT, 1 Dec 2026. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2388B/` (`<d>`).

## BLUF
- One kit, seat X163: 1 new test file (ON01 to ON04, 4 Facts) in `tests/Datasec.Suite.Panel.OneDrive.Tests/` plus 2 frozen text edits in `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/` (one XML comment, one README paragraph). No code statement changes.
- **A premise of gate B2380 is half wrong (MEASURED):** `BrowsePage.cs:100` (entry label) already has the landed cell `O08_a_long_entry_name_is_shortened` (`OneDrivePageTests.cs:137`, an `Other` entry). The other three sites (`BrowsePage.cs:77`, `PrintPage.cs:32`, `ScanPage.cs:19`) have none. The mutant row for `:100` expects ON02 and O08 both red.
- **F2's two texts are cite-able, not retractions:** HP's security model overview (`### HTTP Authentication`, line 187; line 189 "optional network credentials to be used by the device in the HTTP basic authentication header when it accesses the endpoint"; line 191 "the device may make the first connection attempt with or without the network credentials") says it. The kit's new text says "HP's security model overview says the device sends ... UNMEASURED on any device". Device behaviour stays UNMEASURED.
- **NOT RUN: no compile, no test, no mutant build** (commission: no heavy build). The cells' markup was checked against a Python port of the four pages' own lines (8 of 8 literals found; control fired), not by the C# compiler. The kit makes a compile error a `STOPPED: NEEDS TUESDAY` that the seat reports verbatim and never fixes by editing a frozen file.

## BASE-dependent facts (all MEASURED by me unless marked)
- `main` = `21764321695af27d50539d0b32dceed20dce7e28` (`gh api -X GET commits/main`; compare main...it `identical 0 0`; parent `7c4dede5...` and compare `ahead 1 0`); open PRs 0; 948 blobs in the recursive tree; `matching-refs/heads/b2388` 0 rows (control `heads/b2` 67 rows).
- Hosted of `21764321` (Tuesday's `hosted3.out`, read): total 3767 on both legs, succeeded 3763/3746, skipped 4/21, GUARD 34/35 files, rules 948, unit 121 floor 121, `HOSTED ...: PASS`. Predicted head (DERIVED): total 3771, rules 949, rest equal.
- Sites: `BrowsePage.cs:77`, `:100`; `PrintPage.cs:32`; `ScanPage.cs:19` (4 `PanelHtml.Shorten(` hits in `Apps/OneDrive`, `OneDriveViews.cs` 0). Shell: `PanelHtml.cs:13,:19,:74`; `PanelFrame.cs:52,:56`.
- OneDrive test folder blobs at BASE: 5 rows (`<d>/owned_blobs.txt`); none is a MANIFEST path. `M` rows' BASE blobs: `42a5518f...` (Oxpd1CallbackCredentials.cs), `0345645f...` (README.md); the extracted tarball's blob ids equal the tree's.
- Census (indented): OneDrivePageTests Fact 10, Theory 4, InlineData 20; Skeleton Fact 1; frozen file Fact 4; col-1 0. OneDrive suite `Total: 31` at BASE, `35` at head (DERIVED, PREDICTED).
- dotnet `10.0.404` at `<project>/.tools/dotnet/dotnet`; `heavy-slots` `2\n`; load 3.33 3.61 2.81.
- Model: `models_latest.json` line 17 `claude-opus-5-5`, line 23 `claude-sonnet-5-5`; `<project>/CLAUDE.md:7` says every agent runs the newest Opus, so the kit's seat is Opus (Q1; the commission's "(Sonnet)" read as my model).

## Every frozen sentence and its source line
- Doc edits (kit "THE CODE", `diff -u` of the BASE blob against the frozen file): "HP's security model overview says the device sends ... in the HTTP basic authentication header" = overview line 189 (RELAYED from `Source_Documents/.../OXPd1-NET-Java/Docs/oxpd-security-model-overview.md`; I read that one file, lines 183-205, MEASURED). "whether at once or only after a challenge is UNMEASURED" = overview line 191 (may try without credentials first) plus the README Limits bullet (BASE `:35`, frozen `:36`). "common.xsd" quote basis = `common.xsd:693`; "Basic" occurs 0 times in `common.xsd` (`grep -c -i`). "analysis C1, section 4.2" = `C1_oxpd1-platform-specs-sdk.md:100` and the BASE texts' own citation.
- Cells: every expected markup line from `BrowsePage.cs:40-126`, `PrintPage.cs:31-32`, `ScanPage.cs:17-22`, `PanelFrame.cs:52,56`, `PanelStrings.cs` ("Folder", "File", "File to print:", "The scan will be saved in:"); the four entry-kind lines also equal the green landed O01 lines.
- Frozen commit message: subject 206 characters; `words.py` clean over it and the 3 files.

## What I ran (and where)
- `onedrive_lane.py --self` -> `SELF: 3 of 3 equal`. On a scratch git repo `<d>/rig` (the three BASE blobs, one commit): dry-run `DRY-RUN od: 1 would be added, 2 would be replaced`; apply `APPLIED od: 1 added, 2 replaced, 3 in the manifest`; `CHECK od: PASS (3 files)`; `git diff --stat` 8 insertions, 7 deletions. Controls fired: check before apply `FAIL 3`; second apply `REFUSED 4`; appended byte `FAIL 1`; `check-range BASE BASE` `FAIL 3`.
- `mutants_c3.py rows_onedrive.json --list` -> `LIST: 4 mutants, 1 suites, 19 cells`; `apply` + `undo` x4 on a copy of the four page files: all `equal True`, four files equal BASE after; a repeated apply refused (keep folder exists).
- `words.py --control` -> `CONTROL FIRED: 13 of 13`; `words.py` over the 3 frozen files and the message -> `WORDS: clean (4 files)`.
- `stamp_check.py <kit>` rc 0, 111 of 111.
- The five copied tools equal kit B2374B's listed sha256 (`shasum -a 256`).

## NEVER RUN / NOT RUN
`dotnet` anything; `mutants_c3.py run`; `hosted3.py`, `clone.py`, `run_step.py`; `heavy.py` (Tuesday places it, S8); gitleaks; CodeQL; `unittest`/`repo_rules.py`. `Total: 31/35`, `MUTANTS: 4 of 4`, the hosted numbers and each mutant's red are PREDICTED or DERIVED and marked so in the kit. A step consuming a real external input (the real clone, a real build) ran only on stand-ins (the rig, the extracted tarball).

## Landed cells that pin what the frozen text/code changes (ALL of `tests/`, 260 `.cs` files)
- Cut: `Shorten` is named only in `Panel.Tests/PanelHtmlTests.cs` (shell). OneDrive suite: `O08` only (red under the `:100` mutant; green under the other three). No other landed cell is expected red.
- Text: no test names the two doc paths. 72 of 260 test files open a file or folder; 9 lines read a repo `src` path (8 csproj reads, 1 Lab `Commands/Oxpd1` folder); `README` in tests: 4 comment lines. Caveat (UNMEASURED): a reader that builds its path in a helper would escape my regex; the kit has the seat re-run it.
- `presents as HTTP Basic`: tests 0 files; src 2 files (the two frozen) -> 0 after, 1 and 1 before.

## Chain inputs (each from an earlier step or present at BASE)
In the kit's CHAIN INPUTS table; every step's input is the kit, the origin at BASE, `<src>` (placed by Tuesday: `heavy.py` at S8), or an earlier step's output.

## Working-directory form
Every tool takes absolute paths. The only relative paths are those `heavy.py`/`mutants_c3.py` pass to `dotnet` and `python3 -I build/...`; they resolve against heavy.py's 4th argument, which is `<clone>` for every job (kit THE TOOLS).

## Seat id check
`X163`: word-bounded scan of all `tuesday/briefs/*.md` found only the B2388 commission (control `X162` hits 3 files); no `.tools/*x163*` or `*b2388*` (`ls` no match); `tmux list-panes -a` titles holding `x163`: 0; no project Briefs file. Port block: none (pure render calls).

## D-decisions and Questions (each with its default, in the kit)
D1 new file/class; D2 one cell per page; D3 exact markup + 78-letter absence; D4 ON04 uses a folder, not the root; D5 wording says what HP's text says and nothing more; D6 text edits frozen as whole files with BASE-blob guard. Q1 seat model (default Opus), Q2 new file, Q3 one G2 gate, Q4 also fix `IssuedOxpd1CallbackCredential.cs:16,:19` (default no), Q5 keep ON02 though O08 exists, Q6 names/window (READY +180, push +150).

## For Tuesday before stamping
S2 must re-print BASE, the 5 OneDrive blob ids and the 2 `M` blob ids. Compare lane D's kits (X164/X165) with the three owned paths (UNMEASURED by me). Confirm Q1 (model). The sidecar's "tmux" and "loop count" lines are my drafting-time reads.

## Outside-the-fences disclosure
- One accidental `gh api -X GET repos/:owner/:repo` resolved against the cwd repo (a public GET of `kamilkreiser/Wednesday`, nothing written); then I used `repos/datasecau/OXPd_2` only. `gh api` search/code calls hit the rate limit (no effect); one stray `readers.txt` made by the failed loop was quarantined to `<d>/_quarantine_2026-12-01/`.
- A `gh repo clone` attempt failed on ssh access (no clone made); I used the tarball API into `<d>/all` (an empty folder, `--strip-components`, `--include` tests/src/build only).
- Write verbs (`git init`, `config`, `add`, `commit`) only inside `<d>/rig` (scratch, not an OXPd repo).
- Read, read-only: one Source_Documents file (`oxpd-security-model-overview.md`, not a key folder) and `1_Project_Definition/Analysis/C1_...md` grep; `.tools/b2374-x158/logs/mutants-run.out` last two lines; the briefs folder listings; `tmux list-panes`.
- Wrote only: the kit, its `.measured`, this report, and files under `<d>`.
