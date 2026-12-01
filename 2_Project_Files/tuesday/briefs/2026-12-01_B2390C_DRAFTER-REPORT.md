STARTABLE: YES

# B2390 lane C drafter report: kit X168 (Teams module, owed item 214)

Read-only drafter (Sonnet) for Tuesday s355. Commission `tuesday/briefs/2026-12-01_B2390_OXPD-NEXT-KITS_COMMISSION.md` and `tuesday/DRAFTER_RULES.md` read whole. Clocks by `date`: first GitHub read `Tue  1 Dec 2026 18:36:53 AEDT`, last `18:41:27`; kit written about `18:47`. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2390C/` (`tree.json`, `tree.txt`, `pointers.txt`, `counts.out`, `port.out`, `disjoint_out.txt`, `checks_on_prototype.out`, `item214.txt`, `diff_*.txt`, `rig/` a local scratch clone at `21764321`, `seat-tools/`, `tools/`).

Outputs: kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2390C_SEAT-X168_oxpd2-teams-hygiene.md`; sidecar `...hygiene.md.measured` (110 lines, 0 TODO; `stamp_check.py <kit>` exits 0, run last); this report. Seat tools: `<d>/seat-tools/`.

## BLUF
1. **Item 214 is kitted as three frozen whole files (three `M` rows), no file added.** `TeamsMessages.cs` (`ContentUrlOf` gains `IsPrintableAscii(cleaned)`, a private helper: every character 0x21 to 0x7E), `README.md` (two paragraphs), `TeamsMessageTests.cs` (8 rows in `M05`, 2 in `M07`, 8 `ItemShape` cases, two summaries). Gate G2, seat Opus, branch `b2390/x168-teams-address-chars`.
2. **The product statement changes** (unlike kit X163): the C# was never compiled by anyone (no build allowed). `TreatWarningsAsErrors` is on. A compile error at the seat's Step 3 is a `STOPPED`, not a seat edit. That is the one real risk of YES.
3. **Predicted:** Teams.Tests `Total: 169` at BASE, `179` at head (+10); hosted total 3777; rules 948 (no file added); everything else BASE's.
4. Disjointness proved by program (form of plan B2388D's `disjoint.py`): `pairs 36; overlaps total: 0` over the five live seats, lanes A, B, C of this commission and the two unkitted D6, D7; six planted controls fired.

## BASE-dependent facts (the seat re-prints each at its Step 1)
- main `21764321695af27d50539d0b32dceed20dce7e28`, open PRs 0, `matching-refs/heads/b2390` 0 and `b2388` 0, tree `43866d18...` 948 blobs, `truncated` False (`gh api -X GET`, 18:36 to 18:41).
- Teams folders: 22 blobs; `git ls-tree -r <BASE> -- src/Datasec.Suite.Teams tests/Datasec.Suite.Teams.Tests` hashes to sha256 `c38dec72405c7c925306901c8a38c49c82d58c5a2a3e10ef16ef0f4c2b6761ea`. M-path blobs: `TeamsMessages.cs` `7b4e1971...`, `README.md` `062f0ae8...`, `TeamsMessageTests.cs` `ded50f6f...`.
- **STOP landings** (kit SHARED FILES AND MAIN): any change to the two Teams folders; `Directory.Build.props`, `Directory.Packages.props`, `global.json`, a Teams lock file. **Named, not STOP:** `src/Datasec.Suite.Graph/**` (cells `M09`, `M12`, `M13` go through the Graph layer), `ci.yml`, `build/**`. **Not STOP:** X162 to X165, X166, X167, records.
- CI lines at BASE: restore `:41`/`:102`, build `:43`/`:104`, test `:49`/`:107`, publish `:79`/`:110`, guard `:81`/`:112`, `FLOOR=121` `:245`, rules `:252`. Hosted numbers RELAYED from `fleet/state/s354/main_21764321/hosted3.out`.
- Load at 18:41: `8.97 11.32 8.79`; `heavy-slots` `2`; four seats hold both slots. Launch waits (not a refuse).
- dotnet `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/dotnet/dotnet --version` printed `10.0.404`.

## Frozen sentences and their source lines
- The rule: item 214 "Why deferred" at `<project>/BACKLOG.md:1606` ("refuse a cut text holding a control, white-space or format character (or any character outside printable ASCII without the space), with M05 rows for a leading space, a line feed and a tab, and the README line corrected"). Quoted whole (lines 1603 to 1609) in the kit.
- Printable-ASCII form copies `src/Datasec.Suite.Graph/GraphToken.cs:4` and `:25`, `SolutionTokenGrant.cs:24` (0x21 to 0x7E).
- README "measured against the tests' fake on macOS arm64 ... relayed" = item 214's Symptom line (the probe of the item's reader). "Whether Graph ever answers a raw non-ASCII web address is UNMEASURED" is my statement of the project's state (no tenant call); item 215 already lists "the web address's form and host" for the first tenant run.
- The commit message and all three frozen files pass `words.py` (`WORDS: clean (3 files)`, `(1 files)`, control `13 of 13`), have 0 bytes above 0x7E (escapes ` `, `‮`, `é` in the C#), no tab, 0 B-number or seat-id hits (underscore-split, both controls fired).

## Landed cells that pin anything the frozen code changes (grep ALL of tests/)
- Program over all 260 `.cs` test files at `21764321`: `TeamsMessages` is named in 0 test files outside `tests/Datasec.Suite.Teams.Tests`; `Datasec.Suite.Teams` is named in 22 tracked files (12 src, 8 tests, slnx, the Panel's Teams README prose). `webUrl`/`ContentUrl` (any case): `TeamsMessageTests.cs` 11 lines, `TeamsMessageFake.cs` 3, plus SharePoint tests (another module).
- Cells that post a message (`M01`, `M02`, `M10` to `M13`, `M07` rows) use the fake's ASCII address; Python port of the predicate over every address string the tests use: all accepted; the new `M05` shapes 8 of 8 refused (`<d>/port.out`; three controls fired).
- No test opens a Teams README or reads a doc comment (75 of 260 test files open a file; none in the Teams folder; `README` in 4 comment lines outside it, none naming Teams).
- Only edits to landed test text: two summaries and added rows and cases.

## What I ran and did NOT run
RAN: `gh api -X GET` (commits, pulls, matching-refs, tree, repo); a local scratch clone `<d>/rig`; `teams_lane.py` `--self` (`SELF: 3 of 3 equal`), `tm apply --dry-run` (`DRY-RUN tm: 0 would be added, 3 would be replaced`), `tm apply` (`APPLIED tm: 0 added, 3 replaced, 3 in the manifest`), `tm check` (`CHECK tm: PASS (3 files)`), controls (check before apply `FAIL 3`; second apply `REFUSED 4`; one byte appended `FAIL 1`, removed `PASS`; `check-range` BASE..BASE `FAIL 3`); `git diff --stat` 3 files, 64 insertions, 8 deletions; `mutants_c3.py --list` (`LIST: 6 mutants, 1 suites, 38 cells`) and `apply`/`undo` of all six rows (6 applied, 6 `undone ... equal True`, tree equal to frozen after); `words.py` (control and files); `repo_rules.py` over the rig with the files applied (`RULES: clean (948 files)`, source-documents half not run); the Python port; `disjoint.py`; `stamp_check.py`.
**NEVER RUN:** any `dotnet` build or test (no heavy slot is mine: the C# is uncompiled); `mutants_c3.py run`; `hosted3.py`, `clone.py`, `run_step.py`, `heavy.py`; `release_guard.py`, `unittest discover -s build/tests`, gitleaks, CodeQL; any gate. The kit marks every mutant's red "DERIVED, NOT RUN". STOP-severity checks run once on my prototype output: the name scan and the non-ASCII and tab checks PASS with controls FIRED (`<d>/checks_on_prototype.out`); `check` and `apply` controls above.

## Every exact command: where it was run or its source
`teams_lane.py` verbs, `mutants_c3.py --list/apply/undo`, `words.py` : run once each on the rig (above). `mutants_c3.py run`, `hosted3.py`, `clone.py`, `run_step.py`: the form the tool's header names (`sed -n 1,25p`), RAN in kit B2374B's lane (RELAYED). Five tools byte-identical to kit B2388B's listing (sha256 in the kit). **Working-directory form:** every tool takes absolute paths; the relative paths `heavy.py` and `mutants_c3.py` pass to `dotnet` and `python3 -I build/...` resolve against heavy.py's fourth argument, `<clone>`.

## Chain inputs (step: inputs, produced by)
Step 1: `<src>` tools, origin, S2's `ls-tree` hash (drafter scratch, Tuesday S8, GitHub). Step 2: BASE files, frozen files (Step 1). Step 3: restored and built clone, `teams_lane.py` (Step 1). Step 4: green frozen tree, rows file (Steps 3, 1). Step 5: green tree with mutants undone (Step 4). Step 6: staged tree, `words.py`, message (Steps 5, 1). Step 7: commit, `origin/main`, `hosted3.py` (Steps 6, 1). `heavy.py` is placed by Tuesday at S8 (sha256 `df9add82...` measured at `s351/d2356/seat-tools/heavy.py` and equal to the copy in `s354/d2388B/seat-tools/`).

## D-decisions (Tuesday's defaults, all in the kit)
D1 printable ASCII 0x21 to 0x7E. D2 check on the cut text. D3 three whole frozen files. D4 ten rows, no new method. D5 only the message address (the session address in `TeamsFiles.cs:134-139`, `MyDriveFiles.cs:315`, `SharePointFiles.cs:249` untouched). D6 README says what is measured. D7 no new public member.

## Q-questions for Tuesday (each with its default)
- **Q1 (changes frozen bytes): the character rule.** Default printable ASCII only. Alternative: refuse only control, white-space and format characters (lets a raw accented letter through); cost: re-freeze three files, drop `webaccent` and `mBeyondLatin1Taken`'s meaning. Which Graph's `webUrl` needs is UNMEASURED.
- **Q2 model and gate:** Opus, one G2 (commission says Opus).
- **Q3 scope:** message address only (default) or also `TeamsFiles.ReadSessionAddress`.
- **Q4 rows:** ten (default) or the item's three only.
- Q5 names and window (`X168`, READY at Step 0 + 210); Q6 launch when a slot is free.

## UNMEASURED
That the C# compiles and warns nothing; which of the eight new `M05` shapes the platform's parse already refuses (the kit has the seat print row-level reds under `mAsciiCheckOff` and name any that do not fail); whether .NET takes a trailing tab, CR LF, no-break space and bidi override (the item's reader says yes, RELAYED); Graph's real `webUrl` form; DEL and C1 controls (no cell: a named survivor of a mutant I did not freeze).

## Outside-the-fences disclosure
Read: `<project>/BACKLOG.md` (items 214, 215, read-only), `<project>/CLAUDE.md` lines 7 and 82, the `.tools` and `Briefs` folder names by `ls`, the s354 scratch clone (`d2388D/clone`) with read git verbs and `git clone --no-hardlinks` of it into my scratch, kits B2388B (whole) and B2388D plan, the s354 seat-tools of kit B2388B (copied with `cp -n` into my scratch), `models_latest.json` lines 17 and 23, `model-routing.md:109`, `ci.yml` via the rig, `hosted3.out` tail. `GH_CONFIG_DIR` set for `gh` only; no `3_Access_Keys/`, `4_Credentials/` contents, `Source_Documents/`, board, Jira, mail or Azure touched. Written: this report, the kit, its sidecar, my scratch folder. Two commands were refused by hooks (a `rm` I did not need, a `$VAR/..` write); nothing ran from either. No `cd` typed. No file deleted.
