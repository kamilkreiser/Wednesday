From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X373 (kit B2836C): `secret-put` value-shape rows, the 2005 cell and the verbs' summary sentence, BACKLOG 310.** One commit: one test file, one `///` summary. Gate **G1** (secret handling). Model `claude-opus-5-5` (row C3, `fleet/specs/model-routing.md:93`; `<project>/CLAUDE.md:7`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **Rule 4 is frozen; the drafter ran nothing in this project and no STOP check on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY (lines MEASURED at main 36cfa7e3 by GET; `SV` = `src/Datasec.Suite.Server`, `OT2` = `tests/Datasec.Suite.Server.Tests`, `V` = `SV/Oxpd1/Oxpd1OnboardAgentVerb.cs`, `VT` = `OT2/Oxpd1OnboardAgentVerbTests.cs`)
- **310** (`<project>/BACKLOG.md:2432`, RELAYED review F1-F3): owed "rows for the bound, the bytes and the 2005 word" and "the sentence scoped to the onboarding verb or naming the exception". Its onboarding-summary half is fixed on main (RELAYED, records pass 2026-12-05): dropped.
- The bound: `V:61` `private const int MaxValueBytes = 1024;`, checked at `:166` (length) and `:183` (bytes read). The byte rule: `V:371` `if (b is < 0x21 or > 0x7E)` (summary `:366`). The word: `V:253`-`:254` `case "2005"` -> `Version200508`.
- `VT:234`-`:241` OV08 rows: `callbackname`, `tlsname`, `nofile`, `emptyfile`, `linefeed`, `space` only, written by `Encoding.ASCII.GetBytes`. `Version200508` is on 0 lines of `VT` (control `Version200408` 1, OV01 `:59`): no cell asserts the 2005 mapping.
- The sentence: `V:20`-`:21` says no verb prints the serial; `secret-put` prints the stored name (`V:195`), and an admin secret name holds the serial by convention (RELAYED; `VT:26`).
**Who else can call this with a value they choose** (G1): only the operator, on the server's own machine; no route reaches the verb. The rows pin what the file may hold before it reaches the store; no new input, route or caller.

## THE RULES TO BUILD (CLOSED; else a STOP question)
1. **OV08 rows** (four new `InlineData`, each `"value shape"`): `over1024` (1025 bytes of `A`), `del` (`A`, 0x7F, `B`), `tab` (`A`, 0x09, `B`), `nonascii` (`A`, 0xC3, 0xBC, `B`). The cell writes a `byte[]` content raw; existing rows keep their bytes.
2. **OV10** (new Fact): a file of exactly 1024 bytes, first byte 0x21, last 0x7E, the rest `A`: exit 0, the line `secret-put: stored oxpd1/admin/lab-device-0001` and a line feed, the stored bytes equal the file's.
3. **OV11** (new Fact): OV02's run (`--addressing 2005 --execute`, a foreign agent listed, exit 14) and `Assert.Equal(Oxpd1Addressing.Version200508, Assert.Single(ports.Made).Addressing)`.
4. **The summary, FROZEN** (replace `V:20`-`:21`'s words from `Each verb prints` to `echoes an input.`, as `///` lines in the summary's width): `Each verb prints one line and never a value, a hash, a password, a pin, a path or the serial, but for one exception: <c>secret-put</c> prints the name it stored, and an admin secret name may hold a serial (the device table's names do by convention); a refusal never echoes an input.` Every changed line of `V` is `///`. Kit B2836A gives the Server README the same exception.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2836c-x373`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy exactly `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2836c/x373-secret-put-cells`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly `VT` and `V`, each `M`, and every changed line of `V` is a `///` line. Write them to `<lane>/gate/owned_x373.txt` at Step 1. The Server README (kit B2836A owns it) or any other path: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file's sha256 not as S6; `<lane>` exists; `matching-refs/heads/b2836c` by GET not 0 (control `heads/b2827` 1); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x373` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2836C_X373_STATUS.md`: `PROGRESS B2836C-X373: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step APPENDS `WORKING: Step <n> <what> <clock>` (`date`, same command).
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate}`; `cp` the five tools; `owned_x373.txt` and `commit-message-x373.txt` (subject `secret-put: rows for the bound, the bytes and the 2005 word; the verbs' summary names its one exception`, body naming BACKLOG 310) written whole, sha256 in STATUS; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -E 'Task OV1[01]_|over1024' -- OT2` prints nothing (control `Task OV09_` prints 1). Re-print every WHY line by `grep -n` at BASE. Read the READ LIST. BASE (HEAVY): locked restore, build, the Server test executable whole; its Total (0: STOP).
2. **Tests.** Rules 1-3; build; a filtered run first (print the class line and a method name; Total not 0): the new rows, OV10 and OV11 green (landed behaviour). Whole: Total = Step 1 + 6, Failed 0.
3. **The summary.** Rule 4; build `0 Warning(s)`; Total unchanged.
4. **Mutants:** `<lane>/scratch/mutants_x373.json` (`mutants_c3.py` form, lines 1-40), suite `server` (`OT2/Datasec.Suite.Server.Tests.csproj`, exe `OT2/bin/Release/net10.0/Datasec.Suite.Server.Tests`, prefix `SV/`), each OLD once in `V` at 36cfa7e3: red cells as `Oxpd1OnboardAgentVerbTests.<cell>`: **mBoundUp** `MaxValueBytes = 1024;` -> `1025;`: OV08; **mBoundDown** -> `1023;`: OV10; **mDel** (OLD the whole line `:371`) `> 0x7E)` -> `> 0x7F)`: OV08; **mTab** (same line) `< 0x21` -> `< 0x09`: OV08; **m2005** `Version200508;` -> `Version200408;` (OLD the whole line `:254`): OV11. sha256 in STATUS first; compile each NEW once (error: STOP question); ONE `run`, owner `'B2836C seat X373'`; all MATCH, undone; DIFFER with only 247 extras: re-run once; else STOP. Print the failing row name for each OV08 mutant from its `mt-` log.
5. **Chain** (every restore/build/publish `CI=true`, `-p:NuGetAudit=false`; restore `--locked-mode`): `git add` the 2 by name; OWNED PATHS with the `///` property (plant a non-comment line in `V`: FIRES; quarantine); lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` count = S2's rules count.
6. **CHECKS:** OWNED PATHS by program (plant `SV/README.md`: fires); OV07 unchanged, green; `gitleaks git --staged` clean (planted `ghp_` control finds 1); `words.py` on added lines and message (`--control` prints `CONTROL FIRED: 13 of 13`); non-ASCII bytes ADDED in the source text 0 (the rows build 0xC3 0xBC as byte values, never as literal characters; planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
7. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x373.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main; moved with an owned path changed: STOP; else fetch, rebase (conflict: abort, STOP), Steps 2 and 5, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 6> --rules <Step 5's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (drafter's run at 36cfa7e3, push run 48042218740: PASS, total 5858, rules 1169). Red: STOP, never re-run.
8. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2836C_X373_HANDOVER.md`, last line `HANDOVER B2836C-X373: next <step> | done <steps>`.
9. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (310's rows and sentence land; 310 stays open for F4/F5 and the internals grant). **LAST LINE:** `READY B2836C-X373: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (lines at 36cfa7e3)
`<project>/CLAUDE.md`; `BACKLOG.md` 2432-2440; `V` 1-70, 130-200, 240-260, 360-380; `VT` 1-140, 200-300, 340-432; `gate/mutants_c3.py` 1-40. About 50 KB with this kit (DERIVED).

## HEAVY, PARTITION, HOLDS
ONE OXPd slot via `<lane>/gate/heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock; a restore error but NU1900: STOP. RECORDED locally: 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch); any hosted red is a STOP.
**Partition** (drafter's `partition2836.py`: `PARTITION: 0 shared paths`, planted control FIRED): no path of X359, X360, X361, X366, X367-X370, N226, PR 242, or B2836A/B/D/E; shares the Server test PROJECT with X367, X368 and B2836B (heavy neighbours). Test files are temp files deleted in `finally`, as OV08's; synthetic values only.
A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER whole to a temp file, then `os.replace`. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 a folder or link row: (a) no (not in the owed words; a link needs a privilege on the Windows leg); (b) yes. Q2 OV11's run: (a) OV02's; (b) OV04's dry run. Q3 a non-ASCII-only mutant: (a) none (mDel moves the top bound); (b) the seat proposes one.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X373 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2836C_SEAT-X373_oxpd2-o3-secret-put-value-shape-cells.md'"`

READ-WHOLE-BY-TUESDAY: ____
