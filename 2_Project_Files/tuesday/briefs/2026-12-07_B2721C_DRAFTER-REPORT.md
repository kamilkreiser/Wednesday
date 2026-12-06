STARTABLE: YES - lane C (seat X311, owed 386 + 388, one branch, two commits): both items open at 89f9a3b5, both prototyped end to end (the trailing-double-quote mutant survives at BASE, 3 of 3 MATCH at head, CHECKS 10 of 10 in both modes, stamp_check rc 0); no heavy slot, two files.
READ LIST: 147967 bytes (kit 62427 + CLAUDE.md 12166 + CLARIFICATIONS C-328..C-330 12067 + BACKLOG 386/388 3101 + verdict B2709 8253 + B2713 lines 717 + tests-file ranges 8030 + edition ranges 6609 + repo_rules ranges 3011 + README 5793 + SharePointRoutes range 3671 + ScanRoutes ranges 2487 + five tools 19635; each by `wc -c`), under the 220 KB limit.

# B2721C drafter report (commission B2721, lane C, OXR6 + SPRD; read-only Agent-tool drafter, Sonnet)

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2721C_SEAT-X311_oxpd2-k25-double-quote-row-and-sharepoint-limits.md`, 62427 bytes, 0 lines with a byte outside printable ASCII, 9 unfilled slots (S1 to S8 and READ-WHOLE), last line `READ-WHOLE-BY-TUESDAY: ____`. Sidecar `.measured` beside it: 104 claims, 104 lines (81 by a command run in the same action; 23 marked UNMEASURED because the literal is a placeholder, a tool word or a path the seat must not read, each saying why). `stamp_check.py <kit>` rc 0; `--selftest` printed `selftest: OK`. **The kit is over the 60 KB target (B2706A, one item, was 55 KB): two items, two commits, two modes of the check program.** Tuesday may cut FACT 6 or the FOR RECORDS block first.
- **Seat id and names:** X311. `ls briefs | grep -i -c X311` 0, control X308 3. `.tools` names matching `x311|b2721c` 0, control `x30` 7; the one name matching `b2721` is `b2721d-x312` (lane D's folder, already made: not touched, named in the kit). Branch list (220 names) `x311|b2721` 0, control `x301` 1; `matching-refs/heads/b2721` 0, control `b2706a` 1. Pane census (`tmux list-panes -a -F`): 0 panes named OXPd2, control `tuesday` 1.
- **Form:** kit B2706A (X301) read whole, its report whole, X301's STATUS whole; commission B2687 whole; commission B2706 whole.
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s455/d2721c/`.

## Differences from the commission's facts and the sweep, first
1. **Main:** `89f9a3b5...` by `gh api -X GET commits/main` at 05:42 (committer `2026-12-06T03:40:10Z`), open pull requests 0. Equal to the commission. Tarball 1392 entries, key-path filter 0, 1135 files unpacked; list `diff`-equal to the sweep's `tree.txt`. BACKLOG sha256 prefix `813db185` equal to the pin (items 386 and 388 read by `awk`); CLARIFICATIONS prefix `7550d470` equal.
2. **The sweep's B1 row holds:** docstring `:22`-`:26`, rows `:586`-`:588` at BASE (the sweep says `:586`-`:588` for the three quote rows; its `windows':` row is `:588`, as measured by `grep -n`). The row the item asks for (`windows":`) is absent: `followed by a double quote` on 0 lines at BASE.
3. **The sweep's B2 row holds, with one correction:** README Limits `:56`-`:71` (the sweep says `:56`-`:65`; the Limits section runs to `:71`, its value-forms bullet is `:60`-`:65`). The summary's lines `SharePointRoutes.cs:458`-`:462` read as CARRIED. The README is read by no test: 0 files in `tests/**/*.cs` with a `.md"` literal (control `.cs"` 6 files), 0 of 26 csproj files with a markdown include, 0 files in `tests`, `build` and `.github` naming `Apps/SharePoint` (control `Datasec.Suite.Server` 2). Rule 8 of the drafter rules read: the rules job reads the tests file and `ci.yml`; `secret-scan` reads the whole tree and so judges the new text.
4. **Main's push run numbers are NOT the B2706A kit's** (5196 / 1132): `hosted3.py` over run `47604428501` printed `FAIL 4` with 5196 and `PASS` with `--total 5301 --rules 1135` (skipped 4 / 21, guards 48 / 49, edition guards 46 / 47 by a program over the saved logs, unit 162, floor 162). The kit carries 5301 and 1135.
5. **Main's `.tools` already holds `b2721d-x312`** (lane D). The kit's "absent at drafting" sentence says so.
6. **A difference between DRAFTER_RULES and the commission, named (DRAFTER_RULES wins where they differ):** DRAFTER_RULES' model line says "Sonnet first on this seat unless the table says Opus", and row C2 of `model-routing.md:92` has Sonnet as its first column; the commission's FORM (kit B2706A) and the project's own `CLAUDE.md:7` ("every agent on this project runs on the newest Opus") say Opus. The kit carries Opus with the CLAUDE.md line as its source and states the Sonnet alternative as the Q-C6 alternative, cost named. This is the one point for Tuesday's choice. A second, smaller difference: DRAFTER_RULES says to write only two files; the same file's MEASURED LITERALS part requires the `.measured` sidecar, so three files were written (kit, sidecar, report), plus scratch.

## BLUF
- **D1 (commit 1, owed 386):** one K25 row, label `a later job's key followed by a double quote`, key `windows":`, count 1, after the single-quote-key row. It is written on two lines because one line would be 123 characters (the file's 120-character habit; the landed row's own line is 111). R6's spelling check accepts the key (`check_spellings(['jobs:', '  windows":'])` -> `[]`, control `'  "windows":'` -> `[2]`), `JOB_KEY.match` -> None, and the job reader refuses it at `test_oxpd1_edition.py:169`-`:170` (probe: `OTHER`).
- **D2 (commit 1):** the docstring's exception reads "but K25's two quoted-key rows and its tab row" (the review's own F2 words), the tab row is described as accepted by R6's spelling check but refused by its byte rule and by the job reader's copy of that rule, and the last sentence names both rows of a key followed by a quote (the singular sentence would read stale).
- **D3 (commit 2, owed 388):** one new bullet in the README's Limits naming the four cases of the code's own summary; the value-forms bullet is untouched (numstat `6 0`).
- **Sizes (numstat between scratch tree ids):** commit 1 `7 4`, commit 2 `6 0`. Census 162 = FLOOR; no cell added.
- **Mutants (the seat runs `run_mut_b2581c.py` over `mutants_b2721c.json`):**
  - `mK25TrailingDoubleQuote` (the gate's s3): survives at BASE (`red -`, `MUTANTS: 0 of 1 MATCH`); at head it reds K25 at the new row alone, `AssertionError: 0 != 1`.
  - `mK25DoubleRowQuoted` (the new row's key quoted): reds K25 by the landed pin, `True != False`.
  - `mK25QuotedJobKey` (the landed both-quote mutant): still reds K25, now at BOTH quote rows (2 `FAIL:` lines).
  - Result `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal`; `mutants_c3.py --list` printed `LIST: 3 mutants, 1 suites, 1 cells`.
  - The leading-quote-only mutant (`mS4LeadingEitherQuote`, drafter's own run, `<d>/runs/r2/s4.out`) still survives at head (`red -`): equivalent, as the gate's I3 says; no row is added for it.
- **Reach:** BASE `rows 23 TEXT 1 R6 2 OTHER 5 PLAIN 15`; head `rows 24 TEXT 1 R6 2 OTHER 6 PLAIN 15`.
- **Predicted shas:** tests file `dc22a206...`, README `15132eb3...` (the same from `build` in one call, from `row` then `doc`, and each part applied twice is refused: `AssertionError (..., 2, 0)`, `(..., 1, 0)`, and for the README `(..., 3, 0)`).
- **Model and gate:** Opus per the project's line (see difference 6), ONE G2 gate (`model-routing.md:109`), round 1 of 2 on the class; no slot and no .NET.

## Facts re-measured (instrument; control)
- **Whole suite:** BASE `Ran 162 tests`, `OK`; row alone `OK`; docstring `OK`; README `OK`; green2 `OK` (all in `<d>/runs/r2/`). `repo_rules.py` in the scratch git: BASE and prototype `RULES: clean (1135 files)` (1135 = the unpacked tree). Scratch git tree of the tarball `836eb87c` equals `git/commits/89f9a3b5 .tree.sha`.
- **Partition** (`<d>/drafter-tools/disjoint_c.py` over the sweep's `disjoint2720.py` unchanged; `<d>/part/c_out.txt`): sweep lines `pairs 88 overlapping 0`, `empty sets 0`, `named files missing 0`, `item files owned by their lane only 20 of 20`; lane C (12 + 1 = 13 paths, the 2 changed inside them) `C PAIRS 12 overlapping 0 []`; common paths with lane A's 18 and lane B's 89: 0; five controls each `True`.
- **The frame of the docstring's first sentence** (`probe_rows_x311.py`; item 11 of the checklist): rows reaching `plain_jobs`: K08 5, K14 12, K24 8, K25 23 (24 at head); R6's spelling check refuses 0, 0, 0 and 2; the tab row is `BYTE TEXT`. Outside the frame, named in the kit as a limit: rows whose text is not a workflow, the cells K26 to K29, and the fact that only K25 asserts the spelling per row (K08, K14 and K24 do not).
- **README clauses against code** (all by `grep -n` over BASE): summary `SharePointRoutes.cs:458`-`:462`; `double.Parse` `:507`; digit rule `:537` (`{1,15}` twice); `TryParseExact "yyyy-MM-dd"` `:516` with no lower bound (`1900` on one line only, inside the summary); a column carries `Name`, `DisplayName`, `Kind` only (`LibraryColumn.cs:33`, `:36`, `:39`; `minimum|maximum|decimal` 0); upload `ScanRoutes.cs:205` then `SetColumnValuesAsync` `:209`; any exception 502 at `:122`. Found beyond the summary and left out by default (Q-C5): `EachFileAsync` (`:242`) stops at the first failure, so later files of the same scan are not stored.

## Stamp checklist pairs and values (items 11, 13, 14, 15, 16)
- **Item 13, pairs checked (REQUIRED shape bans and frozen tool rules against D-lines and the landed FORM file):**
  1. "no landed row's label, text or count changed" vs D1: NEW keeps both landed rows byte-equal; CHECK 6 asserts the removed lines are exactly the four docstring lines. PASS. vs D2: only docstring lines change. PASS.
  2. "no cell added / FLOOR exact" vs D1: a row, not a cell; indented census 162 at head. PASS.
  3. "no retry, sleep, platform condition" and CHECK 7 vs D1, D2, D3: 0. PASS.
  4. "no text that names who decided; no customer-facing word" (`words.py` classes) vs D2, D3 and both messages: `WORDS: clean (3 files)`. **Widening kept:** `words.py` is blind to `X3nn` and `B2xxx`; CHECK 8 covers them (control `_B2721_ _X311_ _s455_ _b2721c_` fires 4).
  5. CHECK 9 (no 40/64-hex, ASCII, 120 characters) vs D1: the first draft of the row was 123 characters, **fixed** by writing it on two lines and shortening mutant 2's OLD text to the key text alone (`'\n  windows":\n'`); now longest added 112.
  6. "no line of `test_oxpd1_edition.py`" vs mutants 1 and 3 (they edit it): **exemption written** (mutant only, restored in `finally`, never committed; CHECK 4 and Step 5 assert its sha256).
  7. The landed two-sided K25 pin vs D1: R6 accepts the row, it is not in `pinned_by_r6`, pin green; control mutant 2 reds it. PASS.
  8. Landed docstring claims vs D2: measured by the probes (K25 `R6 2`, `TEXT 1`); frame in FACT 6. PASS with the stated limit.
  9. MATCH semantics of `run_mut_b2581c.py` (exact set of red METHOD names) vs the 3 mutants: each reds K25 only. PASS.
  10. `mutants_c3.py --list` rules vs the json: `LIST: 3 mutants, 1 suites, 1 cells`. PASS.
  11. The apply program's "each OLD once" vs a second application: refuses for each part (3 refusals printed). PASS.
  12. X301's check program (frozen to one commit and one removed-line set) vs this lane: rewritten for two modes (mode 1: four removed lines and 12 literal counts; mode 2: no removed line and the README's counts), each with a BASE-side control. Both modes `CHECKS: 10 of 10 PASS, 10 of 10 controls FIRED`.
  13. "no landed README line changed" vs D3: numstat `6 0`; mode 2 CHECK 10 counts the old bullet once and the bullets in the file +1. PASS.
  14. One path per commit vs the `build` part (two edits, one file): checks 1 and 4 in both modes. PASS.
  15. `hosted3.py` defaults (`--total 192 --rules 46`) and X301's numbers (5196 / 1132) vs S2: explicit values 5301 / 1135 in the kit (difference 4). **Fixed.**
  That is 15 pairs; 4 needed action: 5 (fixed), 6 (exemption), 12 (rewritten), 15 (fixed).
- **Item 14 (each REFUSE read against a correctly stamped copy):** the stamp-slot bullet is worded "refuse when the count prints ANYTHING BUT 0" (a correct copy prints 0, control `STAMPED` at least 1); the pane bullet refuses on a pane that is not the seat's own or on more than one X311 pane (a correct start has one), and says lane A's and lane B's panes are not a refuse; the main bullet fires only on a commit touching the STOP list, so a landed lane A, B or D does not fire it. None fires on a correct state.
- **Item 15 (other lanes' paths by program):** of the other lanes' 301 tree paths, 0 lie in `build/`, `.github/` or the README (control: a planted `build/x.py` is counted); 3 are Server `.cs` files read by K03 (`Oxpd1/SignInRoutes.cs`, `Panel/PanelRoutes.cs`, `Panel/UniversalPrintRoutes.cs`) and are written as a REBASE case, not a STOP. Security surface: none (a test row and README text; no input taken, nobody can choose a value).
- **Item 16 (frozen texts against the moved main):** state words (`not landed`, `in build`, `in flight`, `owed`, `waiting`, `not wired`) grepped over the kit: the only hits are the BACKLOG items' own "owed" and "followed" matches; the pull requests named (211, 213, 216) are merged by the sweep's own GET. The README bullet names no lane or pull request. The kit makes `SharePointRoutes.cs`, `ScanRoutes.cs`, `src/Datasec.Suite.SharePoint/` and the README's folder a STOP-on-change before the first push (the bullet says what those files do).

## D-decisions
D1 to D3 above. **D4:** two commits, one per item, because the squash folds them and each ticket's change is then separable in review; the READY line names the second commit's sha.

## Q-questions for Tuesday (each with a default; none is STOP-class)
- Q-C1 scope: 386 + 388, two commits, one pull request. Alternative: two pull requests.
- Q-C2 the row: label `... followed by a double quote`, landed labels frozen. Alternative: relabel the landed row (a landed label changes).
- Q-C3 the docstring: first sentence plus last sentence. Alternative: first sentence only (the last reads stale).
- Q-C4 the README form: a new bullet, the old one untouched. Alternative: fold into the old bullet (a landed text moves).
- Q-C5 the README's cases: the four the summary names. Alternative: add that later files of a scan are not stored.
- **Q-C6 (the one to read):** Opus (project line) vs Sonnet (drafter rules' Sonnet-first and row C2).
- Q-C7 names and window.
That is 7 Qs, 0 STOP-class.

## WAIT LINES (the fixed literals Tuesday's waiter is keyed on; the seat has no mid-run wait)
- First line of STATUS: `PROGRESS B2721C-X311: PENDING`
- Last line on finish, exactly one of: `READY B2721C-X311: <H2 sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2721C-X311: next <step> | done <steps>`
- While working: `WORKING: <step> <clock from date>`.

## Chain inputs
As the kit's table: each step's inputs are made by an earlier step or exist at BASE; step 7 takes the first commit's sha from step 6.

## UNMEASURED
- The hosted run of the head (`hosted3.py` ran over main only). CodeQL on the pull request.
- Whether any SharePoint date or number bound exists on a real library column (the bullet says UNMEASURED, as the code's summary does).
- Whether lane A or lane B lands a Server `.cs` file with `oxpd2` text outside the switch before the seat pushes (K03 reads it; a rebase case).
- A `JOB_KEY` mutant of its character class or indent (not run).
- `git merge-base --is-ancestor` rc semantics (no commit exists in the scratch git); 23 sidecar lines are marked UNMEASURED for placeholders, tool words and forbidden paths.

## Outside the fences, disclosed
- **Writes:** the kit, its sidecar, this report; scratch only under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s455/d2721c/` (tarball, `base`, `run1`, `run2`, `basemut*`, `git1` (git init, add, write-tree: no commit, no identity), the tools, logs, `hosted/` job logs, `tmp/`). Earlier skeleton sidecars and run copies are kept under `tmp/`, nothing deleted.
- **GitHub:** `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR` (main, open pulls, branches, matching-refs, the git commit and tarball of BASE, runs and job logs via `hosted3.py`). **Read only:** BACKLOG (items 386, 388), CLARIFICATIONS (C-325 to C-330), CLAUDE.md line 7 and 82, `.tools` names, `Briefs/` names, X301's STATUS and kit, the verdicts B2709 and B2713, the sweep's scratch tools.
- **Not done:** no `decision_queue.sh`; no cd (a hook refused one early call; re-issued without it); no /tmp (the harness's task output file under `/private/tmp` is the harness's); no az, Jira, mail, board; no test outside my scratch copy; no key folder or `Source_Documents/` read; no `rm`.

LAST READ: Mon  7 Dec 2026 06:00:46 AEDT
