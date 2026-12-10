From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Labels carry `X426`/`b2974a`. Marks: **MEASURED** (drafter B2974, 2026-12-10, reads from 14:13:47 AEDT), **DERIVED**, **RELAYED**, **PREDICTED**. A FAIL traced to this kit or tool is a STOP, never yours to amend.

# BRIEF B2974A | SEAT-X426: OXPd LAB TEST SERVER TO MAIN 46522dcb (number match: one form per number), SETTINGS AND STORE KEPT

**Outcome.** `oxpd2-mock-vm-server` runs main `<BASE>` (S2) by three Azure writes through the tool, the previous image kept, for the phone + printer retest. **No repository write, no setting changed, no printer call, no forwarder, 443 never opened.** Level opus.

## WHY
- NOW (RELAYED, `<B>/2026-12-10_B2963A_X420_STATUS.md` last line): `READY B2963A-X420: datasec-suite-server:dd17b4cfde65`; blob `suite-images-dd17b4cfde65.tar` sha256 `052ab3d267f6...`, 278239744 B; environment about A$116.35 of A$120.
- MEASURED: `datasec-suite-server:[0-9a-f]{12}` over the 12-10 files of `<B>` hits only X420's STATUS and BRIEF, X413's BRIEF (da93e8ed1006) and X421's BRIEF (dd17b4cfde65): no deploy after X420. The lab is read live at Step 5.
- RELAYED (X421 STATUS, FOR TUESDAY 2): both printer tries (11:54, 11:56) ended "The number did not match. Nothing was signed in." DERIVED (B2969 C1): the frame script disabled the tapped button before the form was read, so no `pick` was posted.
- MEASURED: main is `46522dcb` (PR 286, one parent dd17b4cf, merged 03:03:43Z, 7 check runs success). `compare/dd17b4cf...46522dcb` ahead 1, behind 0, 10 files, 6 under `src/`. Build inputs changed 0; `boot.sh` equal at both; `ServerHost.cs` byte-equal; setting reads added 0; the Server change is one comment line. `ps-pick` counts 1 in `PhoneSignInPage.cs`, 2 in `PanelAssets.cs` at 46522dcb, 0 and 0 at dd17b4cf.
- DERIVED: X420's recipe and page reads hold. No page read opens the match page (it needs a phone link): only the retest proves the pick.

## GRANT
Two rows of `/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` by opening words: R16 `OXPd EMULATED CLIENT ENVIRONMENT: spin up any resource needed for OXPd development and testing` and R25 `TUESDAY: OXPd agents may create services and VMs in Azure resource group`. MEASURED at drafting: each counts 1 by `/usr/bin/grep -c -F` (lines 16, 25), no SPENT/DEAD on its line. **Step 4 onward runs only if that still holds at launch; else `STOPPED: NEEDS TUESDAY grant row`.** Writes: blob `images/suite-images-<sha12>.tar` in `oxpd2mocksrvbkp` (about A$0.01 a month); one run-command (three `boot.env` keys, backup `x426`); one restart. **Refused always:** production, another tenant or group, anything HP sees, roles, a new resource, a delete, 443/azbridge; an authorization error is reported, never worked round.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2974a-x426`; `<B>` = `<project>/1_Project_Definition/Briefs`; STATUS `<B>/2026-12-10_B2974A_X426_STATUS.md`. `<sha12>` = BASE's first 12. **T** = `python3 -I -B '<lane>/gate/vm2974.py'` with `TMPDIR='<lane>/tmp'` except the selftest. Launch name `Datasec/OXPd2-X426`. Never `cd`; stderr never to /dev/null. GitHub: `gh api -X GET`, `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`. **OWNED:** `<lane>/**`, `<B>/2026-12-10_B2974A_X426_*`, the three writes.

## THE TOOL (owed to Tuesday's stamp prep; NOT CUT at drafting)
`vm2974.py` + `stamp2974.json` in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/kit-tools-x426/`, cut from X420's `vm2963.py` (sha256 `f8f34f9f...`) by a `mk2974.py` as B2964's `mk2963.py`: X420->X426, b2963a-x420->b2974a-x426, 2963->2974, the seat before X408->X420; before values = X420's after (dd17b4cfde65, sha `052ab3d2...`, 278239744, EXISTING 116.35); NEVER_BESIDE adds X420; re-pin by `pins2807.py --write`; no judgement changed. PREDICTED: selftest 353 (X420's 352 plus one X420 gate control). `dep2339.py`, `clone.py`, `heavy.py`: unchanged, from `<project>/.tools/b2807-x349/gate/`.

## HEAVY SLOT
Step 3's publish is the one heavy job (X420: 8 s). MEASURED: `<project>/.tools/heavy-slots` holds 2; slot 1 held by seat X419 (a publish) at 14:14:30 (load1 6.58), no slot held at 14:17:47 (X419 still live). `heavy.py` never moves a live holder and waits at most 30 minutes; Q-5 says whether it may take slot 2 beside X419. `docker build`/`save` are not heavy jobs (as X420).

## REFUSE AT ONCE (Step 0, before `<lane>`; last line `STOPPED: NEEDS TUESDAY <which>`)
- `/usr/bin/grep -c -E '_''_''_''_'` over this kit is not 0, or its last line does not begin `READ-WHOLE-BY-TUESDAY: DONE`.
- `compare/46522dcb...<BASE>` status is not `ahead` or `identical`, or `PhoneSignInPage.cs` at BASE (GET raw) counts 0 for `ps-pick`.
- A tool off S6, or `"base"` in `stamp2974.json` not S2's.
- X420's STATUS last line does not begin `READY B2963A-X420: datasec-suite-server:dd17b4cfde65`.
- Your lane or STATUS exists with no HANDOVER of yours.
- Any line from `/usr/bin/pgrep -fl 'Caskroom/azure-cli'`, `/usr/bin/pgrep -fl azbridge`, `lsof -nP -iTCP:443 -sTCP:LISTEN` (control `pgrep -fl zsh` rc 0): a retest forwarder is running.
- `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` shows a pane S4 does not allow; or the clock is past S7's latest start.

## THE WORK
0. REFUSE AT ONCE. STATUS first line `PROGRESS B2974A-X426: PENDING` within 5 minutes; `cp -n` this kit to `<B>/2026-12-10_B2974A_X426_BRIEF.md`, `cmp`, sha256. After each step a last line `WORKING: <date> <step>` (`date` in the same command).
1. **PRIOR WORK.** `/usr/bin/grep -c -i -F` of `X426`, `b2974a`, `<sha12>` over `<project>/5_Project_History/history.md`, `<project>/BACKLOG.md`, `<project>/1_Project_Definition/CLARIFICATIONS.md`: 0 each at drafting (control `test server` 8 / 4 / 20). A record that the server runs `<sha12>` is a STOP. Name PR 286 in STATUS.
2. **TOOLS.** `umask 077`; `mkdir` `<lane>` with `gate logs out tmp dotnet-home _quarantine/locks`; write `<lane>/beside.txt` from S4; `cp -n` the five S6 files to `<lane>/gate/`, one per call; sha256 = S6. `TMPDIR='<tmp>' T --selftest` (`<tmp>` a new scratch folder) and `T list`: last lines = S6's.
3. **IMAGE.** `python3 -I '<lane>/gate/clone.py' '<lane>/clone' draft`; `merge-base --is-ancestor <BASE> origin/main` rc 0; `switch --detach <BASE>`; `status --porcelain` empty; `/usr/bin/grep -c -F ps-pick` over the clone's `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs` and `src/Datasec.Suite.Panel/PanelAssets.cs`: 1 and 2. By Q-5: `CI=true python3 -I '<lane>/gate/heavy.py' '<lane>' 'B2974A seat X426' x-publish '<lane>/clone' -- dotnet publish src/Datasec.Suite.Server -c Release -r linux-x64 --self-contained false -o out/linux -p:NuGetAudit=false` rc 0; `python3 -I '<lane>/clone/build/release_guard.py' '<lane>/clone/out/linux'` last line begins `GUARD: clean` (a `GUARD-WARN: development CA deny-list holds 0 fingerprints (owed)` line before it is recorded, no FAIL). Umask 022: `docker build --platform linux/amd64 -f '<lane>/clone/packaging/linux/Dockerfile' -t 'datasec-suite-server:<sha12>' '<lane>/clone'`; `docker save --platform linux/amd64 -o '<lane>/out/suite-images-<sha12>.tar' datasec-suite-server:<sha12> datasec-suite-postgres:16-ce8115080264` (sha256, bytes); `git -C '<lane>/clone' show HEAD:packaging/linux/boot.sh > '<lane>/out/boot.sh'`; `<mac>` = `ipconfig getifaddr en0`; `T prep '<lane>' <BASE> <mac>` last line begins `PREP: OK`; `T plan <BASE> <mac>` last line = S6's.
4. **CLOCK + LOGIN.** Not before S7's write-start. GRANT check. `T ids '<lane>'`, `T gate '<lane>'` (`GATE: OPEN`), `T login '<lane>'`.
5. **BEFORE.** `T run agent '<lane>' <label> <entry>`, in order: `acct-1 account-show` (`IDENTITY: PASS`), `outside outside` (`BOUNDARY: REFUSED AS REQUIRED`), `vm-iv-1 vm-iv`, `blob-1 blob-list`, `hyco-1 hyco-show`, `jf-1 jf`, `jz-1 jz`, `js-1 js`, `jp-1 jp`; then `T pagecheck '<lane>' jp-1` (`PAGES-BEFORE: PASS`), `T precheck '<lane>' jf-1 blob-1 js-1` (`PRECHECK: PASS`). PAGES-BEFORE does not judge `/oxpd1/signin`: the seat checks the printed lines `PAGE /oxpd1/signin http 302` and `PAGE /oxpd1/signin Location scheme https | host login.microsoftonline.com` itself (anything else: STOP before any write). A FAIL: Step 8, STOP.
6. **WRITES (each once, each in a call of its own).** `T run agent '<lane>' up-img up-img`; `blob-2 blob-list`, `T blobcheck '<lane>' blob-2` (`BLOB: PASS`); `T run agent '<lane>' upd upd`, `T updcheck '<lane>' upd` (`UPD: PASS`); `T run agent '<lane>' restart restart`; `j1-1 j1`, `T bootcheck '<lane>' j1-1`: `BOOT: NOT YET` is no FAIL: `j1-<n>` 180 s apart (ONE background `sleep 180; date`), at most 8.
7. **AFTER.** `j5-1 j5`, `jh-1 jh`, `jz-2 jz`, `T svccheck '<lane>' j5-1 jh-1 jz-2` (`SERVICES: PASS`); `hyco-2 hyco-show`, `T listencheck '<lane>' hyco-2` (`LISTENER: PASS`); `jf-2 jf`, `T keepcheck '<lane>' jf-2` (`KEEP: PASS`); `js-2 js`, `T storecheck '<lane>' js-1 js-2` (`STORE: PASS`); `jp-2 jp`, `T pagecheck '<lane>' jp-2` (`PAGES: PASS`); `T result '<lane>'` begins `RESULT: server datasec-suite-server:<sha12>`.
8. **CLOSE + WAY BACK.** `logout`, `acct-after` (`LOGGED-OUT: PASS`), `pgrep -fl 'Caskroom/azure-cli'` empty; `<lane>/UNDO.md` and `<lane>/BOARD.md` into STATUS. Way back to dd17b4cfde65, once, only on `BOOT: FAILED`, no `BOOT: DONE` after 8 reads, or `SERVICES: FAIL` twice: `T run agent '<lane>' back back`, `... restart-back restart-back`, 240 s, `jf-b jf`, `j5-b j5`, `jh-b jh`, `T backcheck '<lane>' jf-b j5-b jh-b`; then `STOPPED: NEEDS TUESDAY way back run, <BACK line>`. Other FAILs: no write; STOP. The tool prints older step numbers (PLAN 5/6): cosmetic.
9. **LAST LINE, exactly one of:** `READY B2974A-X426: datasec-suite-server:<sha12> | health ok | state route 200 png 67 | previous image datasec-suite-server:dd17b4cfde65 kept for rollback` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2974A-X426: next <step> | done <steps>` (at about 75% context, logged out, `<B>/2026-12-10_B2974A_X426_HANDOVER.md`).

## HOLDS
No message, board, mail or Jira; no repeat write; never delete; no `cd`; no az outside T; never open `3_Access_Keys/` or `4_Credentials/`; no commit, push or ref write; no history.md entry, even at wrap: STATUS only; STATUS via a temp file and `os.replace`; no person's name; no printer call; no forwarder.

## Questions with defaults
- **Q-1 edition:** (a, default) the default edition (`Dockerfile:6` `COPY out/linux/ ./`); (b) the oxpd1 edition: a code lane.
- **Q-2 write clock:** (a, default) never while a retest or forwarder runs (Step 0 and Step 4 probes empty); (b) any time.
- **Q-3 new routes:** (a, default) page reads unchanged, the retest proves the pick; (b) a tool change.
- **Q-4 printer:** (a, default) no printer call; the retest follows READY through a forwarder seat Tuesday raises.
- **Q-5 heavy slot:** (a, default) `heavy.py`'s own rule: slot 2 beside X419 after two load1 reads 120 s apart under 24, else it waits; rc not 0: STOP; (b) before the publish `find '<project>/.tools' -maxdepth 1 -name 'wave1-heavy.lock.d*'` prints nothing (control: `-name heavy-slots` prints 1 line), else ONE background `sleep 300; date` and look again, to S7's latest start, then `BLOCKED: heavy slot`.

## Stamp
- (S1) STAMP + GRANT: ____
- (S2) BASE: ____
- (S3) Q-ANSWERS: ____
- (S4) PANES: ____
- (S5) RETEST HAND-OFF: ____
- (S6) TOOLS-SHA: ____
- (S7) MODEL, LATEST START, WRITE-START, HARD STOP: ____

**Launch (Tuesday):** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X426 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2974A_SEAT-X426_oxpd1-lab-redeploy-4652.md'"`

READ-WHOLE-BY-TUESDAY: ____
