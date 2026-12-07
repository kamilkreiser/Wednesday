From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X337 (kit B2772B), lane UPSD-A of design note B2768B: the session broker answers which user a live OXPd 1.x session belongs to, by its handle and device only (the subject read the auto release store of owed 392 needs; 392 stays open).** One commit. Gate **G1** (security tier: it reads a user's identity), round 1 of 2. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; routing row C3, `fleet/specs/model-routing.md:93`). No printer, `az`, Jira, deploy, mail or records file. The library only: no server file, no route, no store. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED. Drafted read-only for Tuesday s472 (B2772).

## PLACES
**BASE** = main `3db58c9373fb271efa0d5e91b60f7a2de907354d` (MEASURED; 0 open pull requests) or S2's. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`2_Project_Files` READ ONLY); `<lane>` = `<project>/.tools/b2772b-x337`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s472/d2772/kitB-tools` (copy only); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `<tb>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `SS` = `src/Datasec.Suite.Sessions`, `TS` = `tests/Datasec.Suite.Sessions.Tests`. Branch `b2772b/x337-session-subject-read`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE AUTHORITY (RELAYED; read at source)
`<tb>/2026-12-07_B2768B_UPSD-AUTO-RELEASE-STORE-DESIGN.md` section 2.2 and section 3 (row UPSD-A); `<project>/BACKLOG.md` item **392** (header at 3077): "a wired store must key a value by the session's own user only, never by a request value". UPSD-B (the store and its wiring) and UPSD-C (the link) are NOT this lane's.

## THE CODE AT BASE (MEASURED)
- `SS/TokenBroker.cs:14` `public sealed class TokenBroker : ITokenBroker, IDisposable`. The handle lookup `FindLocked(SessionHandle handle, string deviceSerial)` is at `:594`; its device match at `:608`. The session user is `state.SessionUser` (read at `:398`); the subject check of every hand-out is at `:620`; the idle check of the token path at `:291`; the serial rule at `:125`; activity at `:642`.
- `SS/ITokenBroker.cs:18` is the handle-and-device token read this lane mirrors. No source file names `ISessionSubjects` or `TryGetSubject` (0 files; control `ITokenBroker`, 17 files).
- Test kit: `TS/Support.cs:251` `Kit.SignIn(n, platform)` (an OXPd 1.x sign-in gives a handle, cell `B02` at `TS/SessionCellTests.cs:47`); `Data.User(n)` at `:89`; `kit.Grant(n, subjectOf: m)` (`:248`) makes a grant of user m for serial n's sign-in; `Data.Idle` is 30 minutes (`:83`). The text cells `L01` (`TS/TextCellTests.cs:37`) and `L04` stay green unchanged.
- The Sessions tests hold 58 indented `[Fact]`/`[Theory]` lines (column-1 count 0). Label `SJ01` on is free (0 files; control `U01`).

## THE DESIGN (Tuesday's defaults; S4 may change them)
1. **NEW `SS/ISessionSubjects.cs`** (Q-B1): `public interface ISessionSubjects` with ONE member, `bool TryGetSubject(SessionHandle handle, string deviceSerial, [NotNullWhen(true)] out string? subject)`. A NEW interface, not a member of `ITokenBroker`, so no double of the broker changes.
2. **`TokenBroker` implements it**, under its lock, through the landed `FindLocked(handle, deviceSerial)` (handle AND device must match). True only when: the session is found; its idle deadline has not passed; and the held grant's subject equals the session user. Then `subject` = the session user.
3. **False in every other case, all of one shape** (design note: "the same shape as SessionNotFound"): an unknown or malformed handle, another device, an ended or replaced session, idle passed, a subject mismatch.
4. **The read changes nothing** (Q-B2): no activity, no end of an expired session (Sweep and the token path still end it), no event, no store write.
5. **Arguments** (Q-B3): an invalid serial throws `TokenBrokerException` InvalidArgument, as every handle member does (`:125`); after disposal `ObjectDisposedException`, as every member does.
6. **Texts:** the subject never reaches an exception, event, `ToString` or log; L01's rule holds.
7. **README** (`SS/README.md`): one paragraph in "What it does": the read, its two keys, its false cases, that it changes nothing, and that the server's auto release store is its first caller (not wired yet).

## OWNED PATHS (a property, then exactly these)
The 4 rows of `<src>/owned_x337.txt` (2 A, 2 M). Never: `TS/Support.cs` or `TS/Fakes.cs` (helpers go inside the new test file); `ITokenBroker.cs`; any `src/Datasec.Suite.Server/**` file (UPSD-B's, after this lands); a deleted cell; a lock file; `.github/**`; `build/**`. Any other shape is a STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
- A slot is unfilled, or the last line is not `READ-WHOLE-BY-TUESDAY: DONE`.
- A `<src>` file differs from S6.
- `<lane>` exists.
- `matching-refs/heads/b2772b` by `gh api -X GET` has a length other than `0` (control `heads/b27`).
- `gh` is not logged in under `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`.
- `<project>/.tools/dotnet/dotnet --version` is not `10.0.404`, or `<project>/.tools/heavy-slots` is not `2`.
- An `OXPd2` pane is live that S3 does not allow.

## THE WORK
0. The FIRST line of `<briefs>/2026-12-07_B2772B_X337_STATUS.md` is `PROGRESS B2772B-X337: PENDING`, written within 5 minutes. Then REFUSE AT ONCE. Then `cp -n` this kit into `<briefs>` and `cmp` it. Each step ends with a `WORKING:` line whose clock comes from `date` in the same command.
1. **Setup and PRIOR WORK.** Make `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. `cp -Rc '<src>' '<lane>/gate'`, sha256 each file. `python3 -I '<lane>/gate/clone.py' '<clone>' seat`; `switch -c` the branch at S2. PRIOR WORK: the `b2772b` refs; `git -C '<clone>' --no-optional-locks grep -c -F 'TryGetSubject' HEAD -- src tests` prints nothing, rc 1 (control: `'FindLocked'` prints rows); `<briefs>` holds no `x337` name. BASE run (HEAVY): locked restore, build, the Sessions test executable, `Total:`.
2. **Read** THE AUTHORITY and every owned file, plus `TS/SubjectCellTests.cs` and `TS/SessionCellTests.cs` (the cell forms). Write `<lane>/scratch/predictions_x337.txt`: the totals, and rules 1148 + 2 = 1150 at 3db58c93 (re-derive on another BASE).
3. **Cells first** (new `TS/SessionSubjectsTests.cs`, labels `SJ01` on). They name the new interface, so on BASE the file does not compile: record the first compiler error line as the red, then build THE DESIGN.
   - `SJ01`: an OXPd 1.x session's handle and serial give its user; an OXPd 2 session has no handle.
   - `SJ02`: the right handle with another device's serial is false.
   - `SJ03`: two users on one device in turn: the first handle is false after the second sign-in, the second gives the second user (two users keep two values).
   - `SJ04`: one user on two devices: both handles give that one user.
   - `SJ05`: idle passed: false, and the session is not ended by the read (no event; the token path then ends it).
   - `SJ06`: a read is not activity: read at idle minus 1 minute (true), then at idle plus 1 minute (false).
   - `SJ07`: an invalid serial throws InvalidArgument; a malformed handle is false; after disposal ObjectDisposedException.
   A `Total:` of 0 is a STOP.
4. **Green.** Build THE DESIGN to `0 Warning(s)`; every SJ cell green; L01 to L04 and every landed cell green and unchanged.
5. **Mutants** (`<lane>/gate/mutants_c3.py`; rows in `<lane>/scratch/mutants_x337.json` after Step 4; each edits only the new member's text; compile each NEW text once; a compile error is a STOP question, never your own fix):
   - `mNoDevice` (the read looks up by handle alone): SJ02.
   - `mNoIdle` (the idle check dropped): SJ05.
   - `mTouch` (the read records activity): SJ06.
   The last line is `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal`. The subject-mismatch false case has no mutant: whether a cell can build that state is UNMEASURED; say in STATUS how it was judged.
6. **Chain** in the forms of X316's kit Step 6 (`<tb>/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md:129`), owner word `'B2772B seat X337'`: `git add` by name; locked restore (lock files equal BASE), build; the whole solution `failed: 0`; publishes, then `release_guard.py`; `unittest` 162; `repo_rules.py .` 1150 (or BASE's + 2).
7. **CHECKS:** OWNED PATHS by program, with a control; `gitleaks git --staged` clean (planted-token control); `words.py` on the added lines and the message. CodeQL local: NOT RUN.
8. **Commit, MAIN MOVED, push, hosted.** ONE commit with `-F '<lane>/gate/commit-message-x337.txt'`, under the repo's configured identity only (never `git -c user.*`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. Fetch main: a landing on an owned path is a STOP; any other landing follows S3. Push by sha, no force; the compare reads ahead 1 behind 0. `python3 -I '<lane>/gate/hosted3.py' <sha40> '<lane>/logs/hosted' --wait --total <5552 + new cases> --rules 1150 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. BASE run 47803146391 read total 5552 and rules 1148 (MEASURED from its saved logs); on another main, re-derive every number by GET. A red run is a STOP; never re-run it.
9. **CONTEXT BAND:** start no new step at about 70%. At about 75%, stop at a safe point and write `<briefs>/2026-12-07_B2772B_X337_HANDOVER.md`.
10. STATUS has a section per step, plus PRIOR WORK, 247, 204, DEVIATIONS, NOT RUN and FOR TUESDAY. **The LAST LINE is exactly one of:** `READY B2772B-X337: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2772B-X337: next <step> | done <steps>`.

## HEAVY
ONE OXPd heavy slot, only through `<lane>/gate/heavy.py`, as X316's kit line 145. Every restore carries `CI=true`, `--locked-mode` and `-p:NuGetAudit=false`; a restore error other than NU1900 is a STOP. Local reds of class 247 (a Server.Tests cell at its 120 s bound with a CELL-WATCH `step start` line) and of class 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04`) are RECORDED, not a STOP. Every hosted red is a STOP. **Two slots:** `heavy.py` waits up to 30 minutes and then fails, so Tuesday launches this seat only when a slot is free (S3).

## PARTITION (by program: `s472/d2772/disjoint2772.py` over main's tree at 3db58c93)
- X337 against X333 (kit B2767A), X334 (kit B2767B), X335 (kit B2767C), X336 (kit B2772A) and X332 (no repository write): 0 shared files each.
- Control: planting UPSD-B's `src/Datasec.Suite.Server/ServerHost.cs` into X337 raises its overlap with X333 to 1 and with X336 to 1. That is why UPSD-B is not in this kit.
- Q-B1's alternative (b) adds a user to `PanelSession` and edits the two sign-in files that X336 owns: under (b) this lane waits for X336.

## STANDING LINES AND HOLDS
No message to any human. Never skip a failure. Never delete (MOVE to quarantine). Every count carries a control. No B-number, seat id or name goes in repository text. Write STATUS via a temp file and `os.replace`. **No history.md entry, even at wrap: STATUS only.** A READY without PRIOR WORK is returned. **Who else can call this with a value they choose:** in this lane, no route calls it. Its future caller (UPSD-B) must pass the panel session's own `Handle` and `Device`, never a request value; the read returns a user only when BOTH match one live session. If a step needs a request value: STOP.

## FOR RECORDS / FOR TUESDAY
- 392 stays open: it closes when UPSD-B and UPSD-C have landed (design note section 3).
- Owed, not this kit: UPSD-B (store, wiring, failure class, cells; it shares `ServerHost.cs` and `SV/README.md` with X333 and X336, so it runs after both); UPSD-C (the settings link, independent). The Azure Table option (Q-UPSD-1 c) is NOT proposed; if Tuesday ever wants it, it is a card with its cost, posted on the live board first.
- G1 questions: can a handle of one device read the user of another; does a read extend or end a session; does the subject reach any text; is any landed cell or double changed.

## Questions with defaults
- **Q-B1 (STOP-class):** the subject comes from the broker by a new interface. (b) a user field on `PanelSession`, set at open (edits X336's files; still needs the broker for the token entry).
- Q-B2: the read changes nothing. (b) it ends an expired session, as the token path does.
- Q-B3: an invalid serial throws, as the other handle members do. (b) false.
- Q-B4: push when green, if nothing else blocks.

## Stamp
- (S1) STAMP: Tuesday s474 at 00:28 (Tue 2026-12-08), kit read whole by the Read tool. CORRECTIONS (wording, not new behaviour): (C1) Step 0's branch check is `gh api -X GET 'repos/datasecau/OXPd_2/git/matching-refs/heads/b2772b'` (the `git/` segment was missing; without it both the check and its control answer 404). Control: `git/matching-refs/heads/b27`. (C2) Main moved past 3db58c93 by PRs 227, 228 and 229 (ahead 3, behind 0, 29 files). NONE of the 4 owned paths moved (control: PanelRoutes.cs is in the moved list, 1). No Sessions file moved, so every TokenBroker.cs, ITokenBroker.cs and TS line number in THE CODE stands at S2 unchanged. (C3) The fixed numbers in Steps 2, 6 and 8 (5552, 1148, 1150, run 47803146391) are of 3db58c93 and are SUPERSEDED. Re-derive BASE's total and rules by GET from S2's push run; rules = that + 2. (C4) Who-decided grep: 0 hits (control 'tuesday' 10). The commit message holds no B-number, seat id or seat name (0 hits). (C5) Outside the tested frame, named: a default(SessionHandle), and a handle of a session ended by Sweep. Both must answer false in the one shape. An empty, whitespace or null serial throws InvalidArgument, per the :125 rule. If THE DESIGN's FindLocked does not give that, STOP and ask; do not invent a rule.
- (S2) BASE: main 7ff83baca69a93b032b0b1769daa669a76bf9b21 (PR 229), one parent, read by gh api GET at the stamp; push checks 7 of 7 success (main_checks_wait MAIN GREEN, its line 00:26:51), ci push run 47828944636. 0 open pull requests is NOT re-measured by Tuesday: the seat reads it in Step 0.
- (S3) PANES AND SLOT (OXPd panes allowed beside you, and which heavy slot is yours): Beside you: seat X336 (Datasec/OXPd2-X336, kit B2772A, pane %1809, launched 00:27:32, heavy slot 1; 0 shared files with you by program). Yours is heavy slot 2. Also allowed: drafter or records seats with no build, and seat X332 (kit B2758B, the M577 phone sign-in hour Tue 08 Dec about 09:30 to 11:30, NO repository write). Any other OXPd2 pane: STOP.
- (S4) Q-ANSWERS: Tuesday's rulings (s474, inside commissioned work; Kam has not ruled on these): Q-B1 = a (a new interface on the broker; (b) would edit X336's two sign-in files while X336 is live). Q-B2 = a. Q-B3 = a. Q-B4 = a.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (newest Opus in models_latest.json, read at the stamp), routing row C3, gauge 7d 77% at the stamp; WED_USAGE_STOP=100.
- (S6) TOOLS-SHA: sha256 of <src> at the stamp (first 16 hex; compare by prefix; 7 files): clone.py 6dc8394528ea9f94, commit-message-x337.txt 675b0553c43421b8, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, mutants_c3.py 08e43be70cb1e3e8, owned_x337.txt 0804e7fddb6d22cb, words.py 1863886bb7e2a421.
- (S7) HARD-STOP (latest start, push-by, READY-by, hard stop): latest start 02:30, push-by 06:30, READY-by 07:30, hard stop 08:30 (Tue 08 Dec). Past the hard stop: HANDOVER, never a half step.

**Launch (Tuesday), after the Stamp and when a heavy slot is free:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X337 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2772B_SEAT-X337_oxpd2-upsd-a-session-subject-read.md'"`. Your commission is THIS file (read-only).

READ-WHOLE-BY-TUESDAY: DONE
