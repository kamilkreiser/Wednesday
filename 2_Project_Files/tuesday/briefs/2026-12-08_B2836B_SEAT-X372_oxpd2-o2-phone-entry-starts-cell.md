From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X372 (kit B2836B): one cell that wrong panel keys spend none of a device's starts on the PHONE entry, BACKLOG 409 (PR 231 gate F7).** One commit, one test file, no product change. Gate **G1** (security-shaped: a sign-in bound). Model `claude-opus-5-5` (row C3, `fleet/specs/model-routing.md:93`; `<project>/CLAUDE.md:7`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **No edit is frozen; the drafter compiled and ran nothing in this project; no STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY (lines MEASURED at main 36cfa7e3 by GET; `SV` = `src/Datasec.Suite.Server`, `OT2` = `tests/Datasec.Suite.Server.Tests`)
- **409** (`<project>/BACKLOG.md:3221`, RELAYED gate F7, Info): `OT2/SignInOnOpenCellTests.cs:533` SO21 pins it for the redirect entry only (7 wrong keys, then 6 starts, the 7th `429`). The phone entry proves the key at `SV/Oxpd1/PanelPhoneSignIn.cs:456` (`ProvesDevice`) and only `Proven` reaches `StartAsync`, whose bound is `TryTake` (`:481`; `stamps.Count >= Oxpd1SignInRoutes.StartsPerCaller` at `:728`). The item's own lines 434/455 moved (#244).
- `OT2/PanelPhoneSignInCellTests.cs`: C12 (`:428`) pins the bound with right keys; C13 (`:464`, row `wrong-panelkey` `:471`) pins one wrong key = `400`, `Entra.Starts` 0, but not that wrong keys leave the device its full count. No cell named `C20_` (control `C19_` 1).
**Who else can call this with a value they choose** (G1): anyone who can reach `POST /panel/entry/phone` can send a device's serial with a panel key of their choosing. The cell pins that such a caller cannot spend the real device's starts (a sign-in denial for the printer's users); the key and the serial are the caller's input, the bound is the host's.

## THE RULES TO BUILD (CLOSED; else a STOP question)
1. **C20** (new `[Fact(Timeout = HostRig.CellTimeoutMilliseconds)]`, after C19, `C20_wrong_panel_keys_spend_none_of_the_devices_phone_starts`): `PhoneRig.StartAsync(Devices(1))`, one `rig.Browser()` client, as C12. Send `StartsPerCaller + 1` posts of `"device=" + PhoneValues.Serial(0) + "&panelkey=" + KeyOf(1)` (C13's wrong-key form): each `400`, no `Set-Cookie`; then `rig.Entra.Starts` 0. Then `StartsPerCaller` posts of `Form(0)`: each `303` (C12's `SeeOther`); then one more `Form(0)`: `429`. Last `rig.Entra.Starts` equals `StartsPerCaller`. Use the constant, never a typed 6 or 7.
2. No other cell, helper or file changes. The bound and the proof are unchanged.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2836b-x372`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy exactly `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2836b/x372-phone-starts-cell`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly `OT2/PanelPhoneSignInCellTests.cs`, `M`. Write it to `<lane>/gate/owned_x372.txt` at Step 1. A change to `SV/Oxpd1/PanelPhoneSignIn.cs` (beyond a mutant applied and undone): STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file's sha256 not as S6; `<lane>` exists; `matching-refs/heads/b2836b` by GET not 0 (control `heads/b2827` 1); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x372` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2836B_X372_STATUS.md`: `PROGRESS B2836B-X372: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step APPENDS `WORKING: Step <n> <what> <clock>` (`date`, same command).
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate}`; `cp` the five tools; `owned_x372.txt` and `commit-message-x372.txt` (subject `Phone entry: a cell that wrong panel keys spend none of a device's starts`, body naming BACKLOG 409) written whole, sha256 in STATUS; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -F 'Task C20_' -- OT2` prints nothing (control `Task C19_` prints 1); an open PR or branch holding such a cell (GET): STOP. Re-print every WHY line by `grep -n` at BASE. Read the READ LIST. BASE (HEAVY): locked restore, build, the Server test executable whole; its Total (0: STOP).
2. **The cell.** Rule 1; build `0 Warning(s)`; run C20 alone first: print the class line and the method name, and the selector's Total (0: STOP); C20 green (it pins landed behaviour). Then the executable whole: Total = Step 1 + 1, Failed 0.
3. **Mutant** (the cell must be able to fail): `<lane>/scratch/mutants_x372.json` (`mutants_c3.py` form, lines 1-40), suite `server` (`OT2/Datasec.Suite.Server.Tests.csproj`, exe `OT2/bin/Release/net10.0/Datasec.Suite.Server.Tests`, prefix `SV/`). Row **mSpendBeforeProof**: in `SV/Oxpd1/PanelPhoneSignIn.cs`, OLD the one line `switch (PanelSignInRoutes.ProvesDevice(held, PanelRoutes.One(form, "panelkey"), context.RequestServices.GetRequiredService<IPanelKeyHashStore>()))` (count 1 at 36cfa7e3), NEW the same line preceded by `_ = Starts.GetValue(phone, _ => new StartTable(context.RequestServices.GetRequiredService<TimeProvider>())).TryTake("device:" + held!.Serial);` and a line feed plus its indent; expected red `PanelPhoneSignInCellTests.C20` (SO21 is the other entry's and stays green). sha256 of the JSON in STATUS first; compile the NEW text once (error: STOP question); ONE `run`, owner `'B2836B seat X372'`; MATCH, undone equal True; DIFFER with only 247 extras: re-run once; else STOP. Print C20's first failing assertion from `logs/mt-mSpendBeforeProof.log`.
4. **Chain** (every restore/build/publish `CI=true`, `-p:NuGetAudit=false`; restore `--locked-mode`): `git add` the 1 by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` count = S2's rules count.
5. **CHECKS:** OWNED PATHS by program (plant `SV/Oxpd1/PanelPhoneSignIn.cs`: fires; quarantine); C12, C13 and SO21 unchanged by `git diff` and green; `gitleaks git --staged` clean (planted `ghp_` control finds 1); `words.py` on added lines and message (`--control` prints `CONTROL FIRED: 13 of 13`); non-ASCII bytes ADDED 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
6. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x372.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main; moved with an owned path changed: STOP; else fetch, rebase (conflict: abort, STOP), Steps 2 and 4, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 1> --rules <Step 4's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (drafter's run at 36cfa7e3, push run 48042218740: PASS, total 5858, rules 1169). Red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2836B_X372_HANDOVER.md`, last line `HANDOVER B2836B-X372: next <step> | done <steps>`.
8. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (409 closes on landing). **LAST LINE:** `READY B2836B-X372: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (lines at 36cfa7e3)
`<project>/CLAUDE.md`; `BACKLOG.md` 3221-3227; `OT2/PanelPhoneSignInCellTests.cs` 35-64, 420-488, 600-640, 715-760; `OT2/SignInOnOpenCellTests.cs` 530-550; `SV/Oxpd1/PanelPhoneSignIn.cs` 415-505, 685-738; `gate/mutants_c3.py` 1-40. About 55 KB with this kit (DERIVED).

## HEAVY, PARTITION, HOLDS
ONE OXPd slot via `<lane>/gate/heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock; a restore error but NU1900: STOP. RECORDED locally: 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch); any hosted red is a STOP.
**Partition** (drafter's `partition2836.py`: `PARTITION: 0 shared paths`, planted control FIRED): no path of X359, X360, X361, X366, X367-X370, N226, PR 242, or B2836A/C/D/E; shares the Server test PROJECT with X367, X368 and B2836C (heavy neighbours, one slot). No printer, Azure, deploy or relay.
A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER whole to a temp file, then `os.replace`. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 wrong-key count: (a) `StartsPerCaller + 1` (one past the bound, as SO21's 7); (b) `StartsPerCaller`. Q2 a malformed key row too: (a) no (SO22 covers the store read; this is the bound); (b) yes. Q3 mutant compile fails on `held!` or `Starts`: (a) STOP question; (b) the seat's nearest equivalent.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X372 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2836B_SEAT-X372_oxpd2-o2-phone-entry-starts-cell.md'"`

READ-WHOLE-BY-TUESDAY: ____
