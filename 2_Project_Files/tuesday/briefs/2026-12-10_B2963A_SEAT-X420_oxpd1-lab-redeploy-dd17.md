From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Labels carry `X420`/`b2963a`. Marks: **MEASURED** (drafter B2963, 2026-12-10 09:38-09:46 AEDT), **DERIVED**, **RELAYED**, **PREDICTED**. A FAIL traced to this kit or tool is a STOP, never yours to amend.

# BRIEF B2963A | SEAT-X420: OXPd LAB TEST SERVER TO MAIN dd17b4cf (printer number match on main), SETTINGS AND STORE KEPT

**Outcome.** `oxpd2-mock-vm-server` runs main `<BASE>` (S2) by three Azure writes through the tool, the previous image kept, for the phone + printer retest. **No repository write, no setting changed, no printer call, no forwarder, 443 never opened.** Level opus.

## WHY (MEASURED unless marked)
- NOW (RELAYED, `<B>/2026-12-09_B2931A_X408_STATUS.md` last line): `READY B2931A-X408: datasec-suite-server:da93e8ed1006`; blob `suite-images-da93e8ed1006.tar` sha256 `8ee1df12f69c...`, 278237696 B; about A$116.34 of A$120 spent. No later STATUS names a server tag (11 files; control X408's). The lab is read live at Step 5.
- RELAYED: the product owner's test (09:24-09:32 today) passed on the phone; the printer showed 'Sign-in did not work'. At da93e8ed `ServerHost.cs` maps no phone match or cancel post; at dd17b4cf it maps both (`ServerHost.cs:215-216`).
- `compare/da93e8ed...dd17b4cf` ahead 4, behind 0, 25 files: PRs 282, **283 (e6342f79, the printer's number match: S4)**, 284, 285. Build inputs changed 0 (control `^src/` 5); `boot.sh` equal at both; setting reads added 0; `EntryAsync`, `StateAsync` identical. DERIVED: X408's recipe and page reads hold.
- **INT-1 (Tuesday's hold: no lab redeploy until S4 lands) is MET:** PR 283 is an ancestor of main (`compare/e6342f79...dd17b4cf` ahead 2). REFUSE checks it on BASE; no lift by name. PREDICTED: the printer can now finish the sign-in (the retest proves it).

## GRANT
Two rows of `/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` by opening words: R16 `OXPd EMULATED CLIENT ENVIRONMENT: spin up any resource needed for OXPd development and testing` and R25 `TUESDAY: OXPd agents may create services and VMs in Azure resource group`. At drafting each counts 1 by `/usr/bin/grep -c -F`, no SPENT/DEAD on its line. **Step 4 onward runs only if that still holds at launch; else `STOPPED: NEEDS TUESDAY grant row`.** Writes: blob `images/suite-images-<sha12>.tar` in `oxpd2mocksrvbkp` (about A$0.01 a month); one run-command (three `boot.env` keys, backup `x420`); one restart. **Refused always:** production, another tenant or group, anything HP sees, roles, a new resource, a delete, 443/azbridge; an authorization error is reported, never worked round.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2963a-x420`; `<B>` = `<project>/1_Project_Definition/Briefs`; STATUS `<B>/2026-12-10_B2963A_X420_STATUS.md`. `<sha12>` = BASE's first 12. **T** = `python3 -I -B '<lane>/gate/vm2963.py'` with `TMPDIR='<lane>/tmp'` except the selftest. Launch name `Datasec/OXPd2-X420`. Never `cd`; stderr never to /dev/null. GitHub: `gh api -X GET`, `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`. **OWNED:** `<lane>/**`, `<B>/2026-12-10_B2963A_X420_*`, the three writes.

## THE TOOL (owed to Tuesday's stamp prep)
`vm2963.py` is cut from X408's `vm2931.py` (sha256 `21572093...`) by counted replacements as B2932's `mk2931.py`: X408->X420, b2931a-x408->b2963a-x420, 2931->2963; before values = X408's after; NEVER_BESIDE adds X408; EXISTING 116.34. `dep2339.py`, `clone.py`, `heavy.py`: unchanged, from `<project>/.tools/b2807-x349/gate/`.

## REFUSE AT ONCE (Step 0, before `<lane>`; last line `STOPPED: NEEDS TUESDAY <which>`)
- `/usr/bin/grep -c -E '_''_''_''_'` over this kit is not 0, or its last line does not begin `READ-WHOLE-BY-TUESDAY: DONE`.
- `compare/e6342f79...<BASE>` or `compare/dd17b4cf...<BASE>` status is not `ahead` or `identical`, or `ServerHost.cs` at BASE (GET raw) does not count 1 for `app.MapPost(HubPaths.PhoneMatch`.
- A tool off S6, or `"base"` in `stamp2963.json` not S2's.
- X408's STATUS last line does not begin `READY B2931A-X408: datasec-suite-server:da93e8ed1006`.
- Your lane or STATUS exists with no HANDOVER of yours.
- Any line from `/usr/bin/pgrep -fl 'Caskroom/azure-cli'`, `/usr/bin/pgrep -fl azbridge`, `lsof -nP -iTCP:443 -sTCP:LISTEN` (control `pgrep -fl zsh` rc 0).
- `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` shows `Datasec/OXPd2-X414` (same az folder) or a pane S4 does not allow; or the clock is past S7's latest start.

## THE WORK
0. REFUSE AT ONCE. STATUS first line `PROGRESS B2963A-X420: PENDING` within 5 minutes; `cp -n` this kit to `<B>/2026-12-10_B2963A_X420_BRIEF.md`, `cmp`, sha256. After each step a last line `WORKING: <date> <step>` (`date` in the same command).
1. **PRIOR WORK.** `/usr/bin/grep -c -i -F` of `X420`, `b2963a`, `<sha12>` over `<project>/5_Project_History/history.md`, `<project>/BACKLOG.md`, `<project>/1_Project_Definition/CLARIFICATIONS.md`: 0 each at drafting (control `test server` 8 / 4 / 20). A record that the server runs `<sha12>` is a STOP. Name PRs 282-285 in STATUS.
2. **TOOLS.** `umask 077`; `mkdir` `<lane>` with `gate logs out tmp dotnet-home _quarantine/locks`; write `<lane>/beside.txt` from S4; `cp -n` the five S6 files to `<lane>/gate/`, one per call; sha256 = S6. `TMPDIR='<tmp>' T --selftest` (`<tmp>` a new scratch folder) and `T list`: last lines = S6's.
3. **IMAGE.** `python3 -I '<lane>/gate/clone.py' '<lane>/clone' draft`; `merge-base --is-ancestor <BASE> origin/main` rc 0; `switch --detach <BASE>`; `status --porcelain` empty. `CI=true python3 -I '<lane>/gate/heavy.py' '<lane>' 'B2963A seat X420' x-publish '<lane>/clone' -- dotnet publish src/Datasec.Suite.Server -c Release -r linux-x64 --self-contained false -o out/linux -p:NuGetAudit=false` rc 0; `python3 -I '<lane>/clone/build/release_guard.py' '<lane>/clone/out/linux'` last line begins `GUARD: clean`. Umask 022: `docker build --platform linux/amd64 -f '<lane>/clone/packaging/linux/Dockerfile' -t 'datasec-suite-server:<sha12>' '<lane>/clone'`; `docker save --platform linux/amd64 -o '<lane>/out/suite-images-<sha12>.tar' datasec-suite-server:<sha12> datasec-suite-postgres:16-ce8115080264` (sha256, bytes); `git -C '<lane>/clone' show HEAD:packaging/linux/boot.sh > '<lane>/out/boot.sh'`; `<mac>` = `ipconfig getifaddr en0`; `T prep '<lane>' <BASE> <mac>` begins `PREP: OK`; `T plan <BASE> <mac>`.
4. **CLOCK + LOGIN.** Not before S7's write-start. GRANT check. `T ids '<lane>'`, `T gate '<lane>'` (`GATE: OPEN`), `T login '<lane>'`.
5. **BEFORE.** `T run agent '<lane>' <label> <entry>`, in order: `acct-1 account-show` (`IDENTITY: PASS`), `outside outside` (`BOUNDARY: REFUSED AS REQUIRED`), `vm-iv-1 vm-iv`, `blob-1 blob-list`, `hyco-1 hyco-show`, `jf-1 jf`, `jz-1 jz`, `js-1 js`, `jp-1 jp`; then `T pagecheck '<lane>' jp-1` (`PAGES-BEFORE: PASS`), `T precheck '<lane>' jf-1 blob-1 js-1` (`PRECHECK: PASS`). `Suite:HostName` is proven by the before page `/oxpd1/signin` 302 (`LibraryWiring.cs:136` throws without it), not by the precheck. A FAIL: Step 8, STOP.
6. **WRITES (each once, each in a call of its own).** `up-img`; `blob-2 blob-list`, `T blobcheck` (`BLOB: PASS`); `upd`, `T updcheck` (`UPD: PASS`); `restart`; `j1-1 j1`, `T bootcheck`: `BOOT: NOT YET` is no FAIL: `j1-<n>` 180 s apart (ONE background `sleep 180; date`), at most 8.
7. **AFTER.** `j5-1 j5`, `jh-1 jh`, `jz-2 jz`, `T svccheck` (`SERVICES: PASS`); `hyco-2 hyco-show`, `T listencheck` (`LISTENER: PASS`); `jf-2 jf`, `T keepcheck` (`KEEP: PASS`); `js-2 js`, `T storecheck '<lane>' js-1 js-2` (`STORE: PASS`); `jp-2 jp`, `T pagecheck` (`PAGES: PASS`); `T result` begins `RESULT: server datasec-suite-server:<sha12>`.
8. **CLOSE + WAY BACK.** `logout`, `acct-after` (`LOGGED-OUT: PASS`), `pgrep -fl 'Caskroom/azure-cli'` empty; `<lane>/UNDO.md` and `<lane>/BOARD.md` into STATUS. Way back to da93e8ed1006 (`back`, `restart-back`, 240 s, `backcheck`), once, only on `BOOT: FAILED`, no `BOOT: DONE` after 8 reads, or `SERVICES: FAIL` twice; then `STOPPED: NEEDS TUESDAY way back run, <BACK line>`. Other FAILs: no write; STOP.
9. **LAST LINE, exactly one of:** `READY B2963A-X420: datasec-suite-server:<sha12> | health ok | state route 200 png 67 | previous image datasec-suite-server:da93e8ed1006 kept for rollback` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2963A-X420: next <step> | done <steps>` (at about 75% context, logged out, `<B>/2026-12-10_B2963A_X420_HANDOVER.md`).

## HOLDS
No message, board, mail or Jira; no repeat write; never delete; no `cd`; no az outside T; never open `3_Access_Keys/` or `4_Credentials/`; no commit, push or ref write; no history.md entry, even at wrap: STATUS only; STATUS via a temp file and `os.replace`; no person's name; no printer call.

## Questions with defaults
- **Q-1 edition:** (a, default) the default edition (`Dockerfile:6` `COPY out/linux/ ./`); (b) the oxpd1 edition: a code lane.
- **Q-2 write clock:** (a, default) only after X414 is terminal and its pane closed, never during a retest; (b) any time.
- **Q-3 new routes:** (a, default) page reads unchanged, the retest proves the match post; (b) a tool change.
- **Q-4 printer:** (a, default) no printer call; the retest card follows READY.

## Stamp
- (S1) STAMP + GRANT (`STAMPED <time> AEDT <date> by <seat>`; R16/R25 counts and reading): ____
- (S2) BASE (sha40 of main by GET): ____
- (S3) Q-ANSWERS (who ruled) and INT-1 met: ____
- (S4) PANES allowed beside; beside.txt's lines: ____
- (S5) RETEST HAND-OFF (M577 holder, when): ____
- (S6) TOOLS-SHA (five files; selftest, list, dry-run lines): ____
- (S7) MODEL, LATEST START, WRITE-START, HARD STOP: ____

**Launch (Tuesday):** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X420 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2963A_SEAT-X420_oxpd1-lab-redeploy-dd17.md'"`

READ-WHOLE-BY-TUESDAY: ____
