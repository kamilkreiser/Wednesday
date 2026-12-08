From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X374 (kit B2836D): one K17 row whose leak assertion is the first to fire under a mutant of its own, BACKLOG 417 (PR 235 gate, first Info).** One commit, one test file. Gate **G2** (tests). Optional by the item's own words ("owed only if a later lane wants the leak assertion proved on its own"): run last of B2836A-D. Model `claude-opus-5-5` (the project's rule `<project>/CLAUDE.md:7`; the table's row C2, `fleet/specs/model-routing.md:92`, would give Sonnet: Q1). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **No edit is frozen; the mutant lives in the clone only and is undone; the drafter compiled and ran nothing in this project; no STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY (lines MEASURED at main 36cfa7e3 by GET; `AD` = `src/Datasec.Suite.Adapters.Oxpd1`, `CT` = `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ClientTests.cs`)
- **417** (`<project>/BACKLOG.md:3277`, RELAYED gate Info): the child-copy mutant reds `id-child`, `secret-child`, `text-and-child` only at `CT:555` (`Assert.False(masked.HasElements, ...)`); the leak assertion `CT:561` (`Assert.False(shown.Contains(childText, ...)`) is never the first to fire. The gate's named remedy: "a row with a secret child whose name the deny-list does not hold".
- K17: `CT:508`-`:516` (Theory, seven rows, the last `replacement-part` at `:515`); `held` at `:529`; the order of the checks: `:555` no child element, `:556` no attribute, `:557` one text node, `:558` the value, `:559` no element named `id`, `:561` the leak.
- The masking: `AD/Oxpd1Soap.cs:366`-`:410` `Mask`: a deny-listed element becomes ONE text node (`:389`); every other child is masked recursively at `:400` (`copy.Add(Mask(child, values, depth + 1));`, count 1). The deny-list is a stem match on the normalised name (`src/Datasec.Suite.Logging/DenyList.cs:20`-`:47`, stems in `DenyListData.cs`); `pin` holds no stem (DERIVED by reading the six stem lists).
- `mChildCopy` is on 0 lines of `CT` (it lived in kit B2791, not the tree).
**DERIVED, why the leak can fire first:** a mutant that copies the masked element's children OUT, as siblings after it, leaves `:555`-`:558` true; a child named `id` then fails `:559` first, so only a row whose child is neither deny-listed nor `id` reaches `:561` first.

## THE RULES TO BUILD (CLOSED; else a STOP question)
1. **Row `unlisted-child`** (new `InlineData` after `:515`): inner `"<networkCredentials><pin>" + childText + "</pin></networkCredentials>"`; `held` true (it holds an element child), `password` null. Expected as the `id-child` row: `Answered`, value `replacement + "[removed:children]"`, no leak. No other row, assertion or helper changes.
2. **Mutant mChildHoist** (in the clone, through `mutants_c3.py`, undone): in `AD/Oxpd1Soap.cs`, OLD the line `copy.Add(Mask(child, values, depth + 1));`, NEW that line followed by `if (DenyList.TryFindClass(child.Name.LocalName, out _)) { foreach (XElement hoisted in child.Elements()) { copy.Add(new XElement(hoisted)); } }`. Expected red: `ClientTests.K17`; and in `logs/mt-mChildHoist.log` the `unlisted-child` row's first failure is `the answer holds a child's text` (`:561`), while `id-child`'s is the `id` check (`:559`). Any other first failure for `unlisted-child`: STOP question.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2836d-x374`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy exactly `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2836d/x374-k17-leak-row`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly `CT`, `M`. Write it to `<lane>/gate/owned_x374.txt` at Step 1. `AD/Oxpd1Soap.cs` changed in the commit: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file's sha256 not as S6; `<lane>` exists; `matching-refs/heads/b2836d` by GET not 0 (control `heads/b2827` 1); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x374` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2836D_X374_STATUS.md`: `PROGRESS B2836D-X374: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step APPENDS `WORKING: Step <n> <what> <clock>` (`date`, same command).
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`; `cp` the five tools; `owned_x374.txt` and `commit-message-x374.txt` (subject `OXPd 1.x client: a K17 row whose leak check fires first under its own mutant`, body naming BACKLOG 417) written whole, sha256 in STATUS; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -F 'unlisted-child' -- tests` prints nothing (control `git grep -c -F '"secret-child"' -- tests` prints a count). Re-print every WHY line by `grep -n` at BASE. Read the READ LIST. BASE (HEAVY): locked restore, build, the Adapters.Oxpd1 test executable whole; its Total (0: STOP).
2. **The row.** Rule 1; build `0 Warning(s)`; filtered run of `ClientTests` printing the class line and `K17_a_masked_element...`, Total not 0; the new row green. Whole executable: Total = Step 1 + 1, Failed 0.
3. **Mutant:** `<lane>/scratch/mutants_x374.json` (`mutants_c3.py` form, lines 1-40), suite `adapters` (`tests/Datasec.Suite.Adapters.Oxpd1.Tests/Datasec.Suite.Adapters.Oxpd1.Tests.csproj`, exe `tests/Datasec.Suite.Adapters.Oxpd1.Tests/bin/Release/net10.0/Datasec.Suite.Adapters.Oxpd1.Tests`, prefix `AD/`), the one row of Rule 2. sha256 in STATUS first; compile the NEW text once (error: STOP question); ONE `run` into `<lane>/keep`, owner `'B2836D seat X374'`; MATCH, undone equal True; print the two first-failure lines Rule 2 names. DIFFER with only class-204 extras: re-run once; else STOP. `git status --porcelain -- AD` prints nothing after.
4. **Chain** (every restore/build/publish `CI=true`, `-p:NuGetAudit=false`; restore `--locked-mode`): `git add` the 1 by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` count = S2's rules count.
5. **CHECKS:** OWNED PATHS by program (plant `AD/Oxpd1Soap.cs`: fires; quarantine); the seven existing K17 rows unchanged by `git diff` and green; `gitleaks git --staged` clean (planted `ghp_` control finds 1); `words.py` on added lines and message (`--control` prints `CONTROL FIRED: 13 of 13`); non-ASCII bytes ADDED 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
6. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x374.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main; moved with an owned path changed: STOP; else fetch, rebase (conflict: abort, STOP), Steps 2 and 4, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 1> --rules <Step 4's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (drafter's run at 36cfa7e3, push run 48042218740: PASS, total 5858, rules 1169). Red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2836D_X374_HANDOVER.md`, last line `HANDOVER B2836D-X374: next <step> | done <steps>`.
8. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (417 closes on landing; the mutant is named with its text, never committed). **LAST LINE:** `READY B2836D-X374: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (lines at 36cfa7e3)
`<project>/CLAUDE.md`; `BACKLOG.md` 3277-3283; `CT` 1-60, 500-571; `AD/Oxpd1Soap.cs` 300-420; `src/Datasec.Suite.Logging/DenyList.cs` (70 lines) and `DenyListData.cs` (20 lines); `gate/mutants_c3.py` 1-40. About 45 KB with this kit (DERIVED).

## HEAVY, PARTITION, HOLDS
ONE OXPd slot via `<lane>/gate/heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock; a restore error but NU1900: STOP. RECORDED locally: 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch); any hosted red is a STOP.
**Partition** (drafter's `partition2836.py`: `PARTITION: 0 shared paths`, planted control FIRED): no path of X359, X360, X361, X366, X367-X370, N226, PR 242, or B2836A/B/C/E. No other live kit owns a file of the Adapters.Oxpd1 tests. No printer, Azure, deploy or relay.
A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER whole to a temp file, then `os.replace`. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 model: (a) Opus by the project's rule; (b) Sonnet by the commission. Q2 also re-run kit B2791's `mChildCopy` on the new row: (a) no (its text is not in the tree; the gate already read it); (b) yes, from B2791's kit text. Q3 the child name: (a) `pin` (no stem, not `id`); (b) another name the seat shows holds no stem.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X374 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2836D_SEAT-X374_oxpd2-o4-k17-leak-row.md'"`

READ-WHOLE-BY-TUESDAY: ____
