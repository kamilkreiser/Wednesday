From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X443 (kit B3005A): words-only fix round on X437's `a76762cd833206c7e8e7a7d1845348774310b921`** (Tuesday's ruling after G1 round 1 GO/GO, not the product owner's). ONE new commit on the same branch; Tuesday lands both (squash) after G1 round 2. **No code, test or reply change.** Drafter ran no build: a failure traced here is a STOP question.

## WHY (MEASURED by drafter B3005 23:13-23:15, `git show a76762cd:<path> | awk`; `SRD` = `src/Datasec.Suite.Server/README.md`, `S` = `src/Datasec.Suite.Server/`, `PR` = `S/Oxpd1/PhoneLinkRoutes.cs`)
- **Fix (i), verdict A Minor-1:** `SRD:364` "(the broker session's own idle time)" and `SRD:895` "(the panel's sign-ins give the broker the panel session's idle time)" hold only for panel sessions made by the panel's own sign-ins: `S/Oxpd1/PanelSignIn.cs:391` and `S/Oxpd1/PanelPhoneSignIn.cs:798` both pass `PanelSessions.IdleTimeout` (`S/Panel/PanelSessions.cs:30` `TimeSpan.FromMinutes(3)`). A panel session opened by `POST /panel/entry` (`SRD:258-265`; `S/Panel/PanelRoutes.cs:115` `new SessionHandle(token)`, `:126` `sessions.Open(handle, device!)`) rests on the agent route's broker session: `S/Oxpd1/AgentHandlers.cs:86` `FromSeconds(330)`, used at `:138` `_broker.SignIn(..., IdleTimeout, tokens)`.
- **Fix (ii), verdict A Info-1:** `PR:37` "a later callback of the same state that finds it Matching is 400"; only a callback that RACED the first (both past `FindAway` while Away) reaches `PR:155-160`.

## RULES (CLOSED; any other edit, or a count not 1: STOP)
1. Apply by ONE program, in this order, each OLD counted exactly 1 in its file, replaced, written temp + `os.replace`. OLD1-OLD3 in `SRD`, OLD4 in `PR`; each OLD and NEW is the whole text after `OLDn: ` / `NEWn: `:
```
OLD1: (the broker session's own idle time)
NEW1: (the broker session's own idle time when the panel's own sign-ins made the session; one opened by the agent's token rests on the agent's broker session of 330 seconds)
OLD2: The broker session the upload needs idles out on the same three minutes (the panel's sign-ins give the broker the panel session's idle time), so
NEW2: For a panel session made by the panel's own sign-ins, the broker session the upload needs idles out on the same three minutes (those sign-ins give the broker the panel session's idle time), so
OLD3: the host cannot store such an upload even if it kept the scan. Once an upload has begun
NEW3: the host cannot store such an upload even if it kept the scan; a panel session opened by `POST /panel/entry` with the agent's (token, device) pair rests on the agent's broker session of 330 seconds, so there the scan's three minutes alone forget it. Once an upload has begun
OLD4: a later callback of the same state
NEW4: a racing callback of the same state
```
2. Then `git hash-object`: `SRD` = `0c3728bf534b4a99149fbfdc30985b542ede7793`, `PR` = `423d13b19e2c61110a3bb37919e35d9263a067ee` (drafter's prototype from this kit's text on a76762cd's blobs; `SRD` stays 954 lines). Else: STOP question, never hand-edit.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3005a-x443`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `heavy.py`, `hosted3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2994a/x437-oxpd-phone-sign-in-server` (push only it); launch name `Datasec/OXPd2-X443`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404), `DOTNET_ROOT` its folder, first on `PATH`. Tuesday lands by SQUASH (`<project>/CLAUDE.md:82`); the seat opens no PR.
**OWNED PATHS** (`<lane>/gate/owned_x443.txt`): `diff --name-status --no-renames a76762cd HEAD` exactly `M` of `SRD` and `PR`. **Any other path: STOP.** PARTITION: a seat beside on `SRD` or `PR`: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2994a` not exactly the one branch at `a76762cd833206c7e8e7a7d1845348774310b921` (by `gh api -X GET`); main not S2's (S2 may name a move); dotnet not 10.0.404; an `x443` name in `<briefs>` but this seat's; a pane S3 refuses; blobs at a76762cd not `SRD` `2c69fa316b`, `PR` `8c10916d5c`.

## THE WORK
0. FIRST line of `<briefs>/2026-12-10_B3005A_X443_STATUS.md`: `PROGRESS B3005A-X443: PENDING` within 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in that command; temp + `os.replace`).
1. **Setup.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`; tools; owned list; `<lane>/gate/commit-message-x443.txt` (Step 1a), sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch` to the branch at `a76762cd`. Main past a76762cd's parent `087be3f3`: `rebase` onto main (conflict on any path: STOP), and Step 6 pushes with `--force-with-lease=b2994a/x437-oxpd-phone-sign-in-server:a76762cd833206c7e8e7a7d1845348774310b921`. **PRIOR WORK** (`gh api -X GET`): an open PR on `SRD` or `PR`, or a branch other than this one changing them unlanded: STOP. WHY lines re-printed by `grep -n` (mismatch: STOP question).
1a. Message file, whole, frozen (12 lines, LF, final LF; sha256 `29f5aaadbcd311f626a89f47f72004a45ab9a3ed22b8a62dfcba925ba265a697`, else STOP):
```
Phone sign-in server: the README's panel idle times hold for both panel-session paths; the callback note says racing

- The server README's panel-session line and open-scan limit name both
  broker sessions: three minutes for a panel session made by the panel's
  own sign-ins, the agent's 330 seconds for one opened by POST /panel/entry
  with the agent's token.
- PhoneLinkRoutes' summary: the 400 goes to a racing callback of the same
  state.

Words only: no code, test or reply changes.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
```
2. **Rules 1-2.** Then via `heavy.py` (`CI=true -p:NuGetAudit=false`; restore `--locked-mode`): restore; build Release, `0 Warning(s)` and `0 Error(s)`; `dotnet test --project tests/Datasec.Suite.Server.Tests/Datasec.Suite.Server.Tests.csproj` total `1268` (RELAYED: X437 STATUS, its Step 3 at a76762cd), `failed: 0`; total 0: STOP. **No whole-solution run** (Q1 a: the template's Step 4 whole run is for code rounds; hosted runs every leg). No Entra.Tests (no Entra path).
3. **Chain:** `git add` the 2 by name; OWNED PATHS by program (plant `S/Oxpd1/PhoneLink.cs`: fires; quarantine); lock files equal a76762cd; `python3 -I build/repo_rules.py .` prints `RULES: clean (1217 files)`.
4. **CHECKS (X437's Step 5):** `words.py` on the message and the added lines, `WORDS: clean (2 files)`, exit 0; `--control` `CONTROL FIRED: 13 of 13`; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both, 0 (control `_X437_` fires); non-ASCII ADDED 0; added lines 4.
5. **Commit, push, hosted.** ONE commit `-F` the message; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -2`; push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total 6256 --rules 1217 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (a76762cd's run 48540214309). Main moved: `--total` = moved main's hosted total + 7, `--rules` its count (read by `hosted3.py` on main's push run). Hosted red: STOP, never re-run.
6. ~70% context no new step; ~75% `<briefs>/2026-12-10_B3005A_X443_HANDOVER.md`, last line `HANDOVER B3005A-X443: next <step> | done <steps>`.
7. STATUS: PRIOR WORK, the two blobs, the build and test lines, 247, 204, NOT RUN; FOR RECORDS: verdict A Minor-1 and Info-1 met at `<sha40>`. **LAST LINE:** `READY B3005A-X443: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md`. By `awk` range at a76762cd: `SRD` 220-226, 250-266, 360-366, 888-898; `PR` 30-45, 145-172; `S/Oxpd1/AgentHandlers.cs` 80-87, 136-139; `S/Oxpd1/PanelSignIn.cs` 388-392; `S/Oxpd1/PanelPhoneSignIn.cs` 795-799; `S/Panel/PanelSessions.cs` 28-31; `S/Panel/PanelRoutes.cs` 114-126. 247 (Server.Tests cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a red ALONE of `ContextTests.N08`/`N14`, `ScanTests.S08`/`S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`; `Assert.Single()` empty or `TimedOut`/`Answered`): RECORDED, never a STOP; hosted red: STOP. No printer, tenant, Azure, human message; quarantine; no B-number or seat id in the repo. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 whole-solution run: (a) none, hosted is the whole check; (b) one local. Q2 rebase if main moved: (a) rebase + lease push; (b) STOP.

## Stamp
- (S1) STAMP: Tuesday s537 at 23:22 (Opus 5.5). Checklist run: kit and drafter report read whole with the Read tool; who-decided: the fix round is Tuesday's ruling after G1 round 1 (B3003A/B GO), written as such, no product-owner claim; every WHY line re-printed by Tuesday from git show a76762cd (README 364, 895-896; PhoneLinkRoutes 37 and 155-160; PanelSignIn 391; PanelPhoneSignIn 798; PanelSessions 30; PanelRoutes 115/126; AgentHandlers 86/138): all as the kit says. Rules 1-2 round-tripped by Tuesday on scratch copies of a76762cd's blobs: OLD1-OLD4 each count 1, README 0c3728bf534b4a99149fbfdc30985b542ede7793, PhoneLinkRoutes 423d13b19e2c61110a3bb37919e35d9263a067ee, README 954 lines; Step 1a message sha256 29f5aaad... and 12 lines reproduced. Main has NOT moved since drafting (frozen-text check 16: nothing landed). Q3 (report only): leave a76762cd's own body; the squash PR body says racing.
- (S2) BASE (branch sha40; main sha40; hosted Total; rules count): branch b2994a/x437-oxpd-phone-sign-in-server = a76762cd833206c7e8e7a7d1845348774310b921 (gh api -X GET matching-refs, the only b2994a ref); main = 087be3f3ba9b8251d806ed97f546a18bd657afbf (gh GET; not moved); open PRs 0; hosted Total 6256 and rules 1217 (a76762cd run 48540214309, drafter-measured from the X437 lane log, RELAYED).
- (S3) PANES AND SLOT: No OXPd seat pane live at the stamp (tmux list-panes -a: %0 Tuesday, %1519 and %1520 plain shells); X442 may launch beside later (disjoint: Graph app modules; it never writes SRD or PR); heavy slot free; load1 1.59.
- (S4) Q-ANSWERS: Q1 a (no local whole-solution run; hosted is the whole check). Q2 a (rebase onto moved main + --force-with-lease pinned to a76762cd). Q3 (report only): default, leave it.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json 2026-12-10 23:19:28) at opus level; Tuesday's standing newest-Opus rule (2026-11-21); 7d gauge 57%.
- (S6) TOOLS-SHA (`<src>` files): clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421 (Tuesday's shasum at this stamp; equal to X437's S6).
- (S7) HARD-STOP (start, push-by, READY-by, stop): start by 00:15; push by 01:30; READY by 02:00; hard stop 02:30 (HANDOVER per Step 6).

READ-WHOLE-BY-TUESDAY: DONE
