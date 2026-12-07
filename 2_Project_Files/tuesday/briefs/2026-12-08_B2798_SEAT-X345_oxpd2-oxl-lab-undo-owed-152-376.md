From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X345 (kit B2798), lane OXL part 1: items 152 (code half) and 376, 155 (lab wording), 313 (lab row).** One commit, gate **G1** (a `src/` `.cs` line changes). Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; row C2, `fleet/specs/model-routing.md:92`). Marks: MEASURED, DERIVED, PREDICTED. **No C# here was compiled or run by the drafter.**

## PLACES
**BASE** = main `2272b752cac80e457a17ca5ad68d62d2b12530fe` (GET 06:45; open PRs 236 and 237 are not yours) or S2's. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2798-x345`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2798/kit-tools`; `<aft>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2798/after`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `O` = `src/Datasec.Suite.Lab/Commands/Oxpd1`, `LT` = `tests/Datasec.Suite.Lab.Tests/Oxpd1`. Branch `b2798/x345-oxl-lab`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## ITEMS AT BASE (MEASURED; `<project>/BACKLOG.md`, all `[ ]`)
- **152** (1162-1170) and **376** (2951-2957): `O/LabFiles.cs:456-460` skips a run folder whose list `File.Exists` cannot see, after `:446-448` listed it; no cell holds a folder with read but not search permission (U06 `LT/Oxpd1WriteTests.cs:542-590` uses mode 0 only). `O/README.md:205` and `:346-349` state the outcome as fact.
- **155** (1186-1194): the client marks a masked element that held children (`[removed:children]`, landed); the Lab reads no mark (0 hits under `src/Datasec.Suite.Lab`). HP's `networkCredentials` always holds children (`userName`, `password`, `domain`: `contracts/oxpd1/hp/..._common_2010_04_14/common.xsd`) and the product's own writer puts one in an agent record (`src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Writer.cs:948`), so a refusal on the mark refuses every register beside such an agent (DERIVED). Wording only (Q1).
- **313** (2454-2461): `O/Oxpd1Command.cs:694-697` refuses any `--button-` option on a write that is not a button write; the literal `only a button write takes a --button- option` is in 0 test files (control: `a button unregister takes --button-id only` in 1).

## THE CHANGE
1. `O/LabFiles.cs` = `<aft>/LabFiles.cs` (sha256 `850b1ad3b81513a48165c440fb55fdfc411f7eb6ba5f933b21af3e8f6f6c5ded`; `cp`, never edit; 0 lines differ is the property): a list neither a file nor a folder can reach, in a folder whose listing names it, is named unreadable; the verb prints `unreadable: r9/undo-list.tsv (the run folder cannot be entered) (not shown)` (BASE `O/LabFiles.cs:611` adds the suffix; assert Contains without it, as U06).
2. `LT/Oxpd1WriteTests.cs`: new **U09** `[Theory]` after U07, U06's shape (return on Windows; r1 register and r2 unregister clean, r9 an executed register; `SetUnixFileMode(r9, mode)`, restored to 0700 in `finally`). Rows `0400 beside two clean lists`, `0600 beside two clean lists`, `0400 alone`: exit `Oxpd1Command.UndoOwed`, that unreadable line, no `nothing is owed`, no `no undo list was read`. Control row `0500 beside two clean lists`: the owed line of r9 and no `unreadable`.
3. `LT/Oxpd1ButtonPostTests.cs`: new **L02** `[Theory]`, the six other kinds (`RegisterSignInAgent`, `UnregisterSignInAgent`, `EnableTestService`, `DisableTestService`, `ImportCaCertificate`, `RemoveCaCertificate`), args `--button-post a=1` with NO `--button-id`: `Parse` null, error that literal.
4. `O/README.md`: `:205` and `:346-349` say the folder is named unreadable (exit 11), U09 pins modes 0400 and 0600 on Linux and macOS, Windows untested; `:355-358` gains: the client marks such an element; the lab does not refuse on the mark, for the `networkCredentials` reason above. ASCII only.
Totals: Lab T0 + 10, hosted 5754 + 10 = 5764 (PREDICTED).

## OWNED PATHS
Property: files under `src/Datasec.Suite.Lab/` or `tests/Datasec.Suite.Lab.Tests/` only; at most the 4 rows of `<src>/owned_x345.txt` (all M); the one changed `src/**/*.cs` file is `O/LabFiles.cs`. Anything else (Adapters, Server, a lock file, `.github/**`): STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` or `<aft>` file differs from S6; `<lane>` exists; `matching-refs/heads/b2798` by GET not 0 (control `heads/b279` not 0); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; `heavy-slots` not 2; an OXPd2 pane S3 does not allow; an `x345` name in `<briefs>` (your own STATUS and kit copy excepted). Load, a held slot, a moved main: not a refuse.

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2798_X345_STATUS.md`: `PROGRESS B2798-X345: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step ends `WORKING:` and a `date` clock.
1. **Setup, PRIOR WORK, BASE.** Make `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -F 'cannot be entered' -- src/Datasec.Suite.Lab` and `-F U09_` over `LT` empty (controls `cannot be opened`, `U07_` not). Read the READ LIST. BASE (HEAVY): locked restore, build, the Lab test executable whole; Total T0 (0 is a STOP).
2. **Tests first.** Write U09 and L02; build; run the Lab executable: U09's three refusal rows red, its control and L02 green (PREDICTED; any other shape is a STOP question). Predictions to `<lane>/scratch/`.
3. **The change.** `cp` 1, write 4; `diff` against `<aft>` empty; build `0 Warning(s)`; Lab Total T0 + 10, Failed 0. Record the 4 AFTER sha256. Copy `gate/mutants_x345_frozen.json` to `scratch/`; `--list` exits 0; compile each mutant's NEW text once (apply, build, undo); an error is a STOP question.
4. **Mutants:** `mkdir '<lane>/keep'`; ONE call `mutants_c3.py '<lane>/scratch/mutants_x345_frozen.json' '<clone>' '<lane>/keep' run '<lane>' 'B2798 seat X345'`, all MATCH, all undone. **mNotEntered** reds U09, **mFolderTerm** U07's `a list that is a folder, alone` row, **mButtonPost** L02 (DERIVED). A DIFFER with only class-204 extras: re-run once; any other: STOP.
5. **Chain** (labels `c-*`; every restore, build, publish `CI=true`, `--locked-mode` on restore, `-p:NuGetAudit=false`): `git add` the 4 paths by name; `--cached --name-status` 4 rows `M`; **each staged blob hashes to Step 3's AFTER (4 of 4): the property** (the ordered +/- compare is ADVISORY only); lock files equal BASE; build; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes (`:79`, `:85`, `:114`, `:118`) with `release_guard.py` (`:81`, `:87`, `:116`, `:120`); `unittest` 162; `repo_rules.py .` 1165 files.
6. **CHECKS:** OWNED PATHS by program (plant `O/Oxpd1Command.cs`: fires); `gitleaks git --staged` clean (a planted `ghp_` control finds 1, quarantined); `words.py` on added lines and the message; CodeQL NOT RUN.
7. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x345.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main; if moved: compare by GET (a Lab file is a STOP), fetch, rebase (conflict: abort, STOP), Steps 3 and 5 again, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?` unless S2 names that sha's numbers. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total 5764 --rules 1165 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (2272b752's push run: total 5754, rules 1165, MEASURED). Red: STOP, never re-run.
8. **CONTEXT:** ~75%: stop safely, write `<briefs>/2026-12-08_B2798_X345_HANDOVER.md`.
9. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS. **LAST LINE:** `READY B2798-X345: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | `HANDOVER B2798-X345: next <step> | done <steps>`.

## READ LIST (67275 B at BASE by program; ~77 KB with the kit)
R1 this kit; R2 `<project>/CLAUDE.md`; R3 `BACKLOG.md` 1162-1170, 1186-1194, 2454-2461, 2951-2957; in `<clone>`: `O/LabFiles.cs` 392-547, `O/Oxpd1Command.cs` 640-700, `O/README.md` 190-215, 340-362, `LT/Oxpd1WriteTests.cs` 1-70, 500-650, `LT/Oxpd1ButtonPostTests.cs` whole; `gate/` headers, json, owned list.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot through `<lane>/gate/heavy.py` only, owner word `'B2798 seat X345'`, a new label per job; heavy.py grants the lowest free (`wave1-heavy.lock.d`, `.d.2`). Never move another lane's lock. A restore error other than NU1900 is a STOP. Local classes 247 (a Server.Tests cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`) are RECORDED; any hosted red is a STOP.
**Partition** (`s482/d2798/disjoint2798.py`): the 4 rows against PRs 236 (5 files) and 237 (3): 0 shared both ways, controls FIRED. X332 (M577, relay, test server, Azure to 11:45) allows `Datasec/OXPd2-X<n>` seats with no azbridge, printer or server deploy: X345 has none (local stubs).
A READY without `## PRIOR WORK` is returned. No message to any human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repository. STATUS and HANDOVER built whole, to a temp file, then `os.replace`d. **No history.md entry, even at wrap: STATUS only.** Who else can call this with a value they choose: the operator's own session folder only (a local command).

## Questions with defaults
Q1 155: (a) README wording, no refusal on the mark (b: refuse on it, which refuses every register beside an agent with network credentials). Q2 U09 on Windows: (a) return early as U06 does.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (hosted numbers if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (8 `<src>` and 1 `<aft>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
