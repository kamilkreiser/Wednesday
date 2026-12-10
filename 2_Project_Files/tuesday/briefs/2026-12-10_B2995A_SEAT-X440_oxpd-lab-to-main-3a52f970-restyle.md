From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Marks: **MEASURED** (drafter B2995, reads from 20:33:29 AEDT 2026-12-10), **RELAYED**, **PREDICTED**. A FAIL traced to this kit or tool is a STOP, never yours to amend.

# BRIEF B2995A | SEAT-X440: OXPd LAB TEST SERVER TO MAIN 3a52f970 (the panel restyle), SETTINGS AND STORE KEPT

**Outcome.** `oxpd2-mock-vm-server` runs main BASE (S2) by three Azure writes through the tool, the previous image kept, for the product owner's printer test tomorrow morning. **No repository write, no setting changed, no printer call, no forwarder, 443 never opened.** One seat builds and deploys, as X426.

## WHY
- NOW (RELAYED, X426 STATUS): `READY B2974A-X426: datasec-suite-server:46522dcb2802`; blob sha256 `8a39c3b4d6d8...`, 278240256 B.
- MEASURED: `datasec-suite-server:[0-9a-f]{12}` over the 12-10 files of `<B>`: da93e8ed1006, dd17b4cfde65, 46522dcb2802 only; no deploy after X426 (X427, X429 were retests, no Azure write).
- MEASURED: main `3a52f970` (PR 289, one parent 748838db, merged 09:31:41Z). `compare/46522dcb...3a52f970` ahead 3, behind 0, 49 files (19 `src/`, 30 `tests/`). Build inputs changed 0; `boot.sh` on its pin `dcaece3c...`; Dockerfile:6 unchanged. **ServerHost.cs differs:** +2 lines map `GET /panel/assets/forma-regular.ttf` and `forma-bold.ttf`. **One setting read added:** `Suite:Panel:FontDirectory`; unset (the lab's case: settings kept) the pages keep the printer's own font and both font routes answer 404.
- MEASURED at 3a52f970: the stamp's start and again texts 1 each. PREDICTED: the page reads hold; none opens a launcher page: only the printer test sees the look.

## GRANT AND SPEND
`/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` rows R16 `OXPd EMULATED CLIENT ENVIRONMENT: spin up any resource needed for OXPd development and testing`, R25 `TUESDAY: OXPd agents may create services and VMs in Azure resource group`, R18 `spend up to A$120 a month`: MEASURED each 1 by `/usr/bin/grep -c -F` (lines 16, 25, 18), no SPENT/DEAD on its line. **Step 4 onward only if that still holds; else `STOPPED: NEEDS TUESDAY grant row`.**
**SPEND (instrument: the lab seats' BOARD running estimate, as X420 and X426 read it; no billing read):** X426 STATUS counts 4 for `A$116.36`. Step 0: `/usr/bin/grep -o -E 'environment about A\$[0-9]+\.[0-9]{2}'` over the `<B>` files `find -newer` X426's STATUS: any other figure is a STOP. This run adds about A$0.01 a month: 116.37 of 120; the tool refuses past its ceiling (exit 6). **If the figure cannot be read, or the run would pass A$120: STOP before any write, `STOPPED: NEEDS TUESDAY spend` (a card for the product owner, not a seat decision).**
Writes: blob `images/suite-images-<sha12>.tar` in `oxpd2mocksrvbkp`; one run-command (three `boot.env` image keys, backup `x440`); one restart. **Refused always:** as X426's GRANT, and any other `boot.env` key; an authorization error is reported, never worked round.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2995a-x440`; `<B>` = `<project>/1_Project_Definition/Briefs`; STATUS `<B>/2026-12-10_B2995A_X440_STATUS.md`; `<sha12>` = BASE's first 12; **T** = `python3 -I -B '<lane>/gate/vm2995.py'` (`TMPDIR='<lane>/tmp'` except the selftest). Never `cd`. GitHub: `gh api -X GET` under `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`. **OWNED:** `<lane>/**`, `<B>/2026-12-10_B2995A_X440_*`, the three writes.

## READ WHOLE
This kit; `X426` = `<B>/2026-12-10_B2974A_X426_BRIEF.md` (X426's stamped kit; "as X426 Step N" means its step with X440, BASE and vm2995 in place) and `<B>/2026-12-10_B2974A_X426_STATUS.md` (its run).

## THE TOOL (owed to Tuesday's stamp prep; NOT CUT at drafting)
`vm2995.py` + `stamp2995.json` in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/kit-tools-x440/`, cut from `vm2974.py` one seat on (X426->X440; before values = X426's after: 46522dcb2802, `8a39c3b4...`, 278240256 B, EXISTING 116.36; NEVER_BESIDE adds X426; no judgement changed). PREDICTED selftest 354. `dep2339.py`, `clone.py`, `heavy.py` from `<project>/.tools/b2807-x349/gate/`.

## REFUSE AT ONCE (Step 0, before `<lane>`; last line `STOPPED: NEEDS TUESDAY <which>`)
- `/usr/bin/grep -c -E '_''_''_''_'` over this kit is not 0, or its last line does not begin `READ-WHOLE-BY-TUESDAY: DONE`.
- main by GET is not S2's sha, or `check-runs` at BASE are not 7 completed `success` (at 20:36: 4 of 7).
- A tool off S6, or `"base"` in `stamp2995.json` not S2's.
- X426's STATUS last line does not begin `READY B2974A-X426: datasec-suite-server:46522dcb2802`.
- The SPEND read above fails, or a grant row fails.
- Your lane or STATUS exists with no HANDOVER of yours.
- Any line from `/usr/bin/pgrep -fl 'Caskroom/azure-cli'`, `/usr/bin/pgrep -fl azbridge`, `lsof -nP -iTCP:443 -sTCP:LISTEN` (control `pgrep -fl zsh` rc 0).
- A live OXPd2 pane S4 does not allow; or the clock is past S7's latest start.

## THE WORK
0. REFUSE AT ONCE. STATUS first line `PROGRESS B2995A-X440: PENDING` within 5 minutes; `cp -n` this kit to `<B>/2026-12-10_B2995A_X440_BRIEF.md`, `cmp`, sha256. After each step a last line `WORKING: <date> <step>` (`date` in the same command).
1. **PRIOR WORK.** As X426 Step 1 with `X440`, `b2995a`, `<sha12>`: 0 each at drafting (control `test server` 8 / 4 / 20). A record that the server runs `<sha12>` is a STOP. Name PR 289 and the font setting (left unset) in STATUS.
2. **TOOLS.** As X426 Step 2: `umask 077`; the lane and its folders; `<lane>/beside.txt` from S4; `cp -n` the five S6 files, one per call, sha256 = S6; selftest and `T list` last lines = S6's.
3. **IMAGE.** As X426 Step 3 with `<BASE>`: `clone.py` into `<lane>/clone`; `merge-base --is-ancestor <BASE> origin/main` rc 0; `switch --detach <BASE>`; `status --porcelain` empty. `CI=true python3 -I '<lane>/gate/heavy.py' '<lane>' 'B2995A seat X440' x-publish '<lane>/clone' -- dotnet publish src/Datasec.Suite.Server -c Release -r linux-x64 --self-contained false -o out/linux -p:NuGetAudit=false` rc 0 (heavy.py's own slot rule, at most 30 minutes; rc not 0: STOP); `release_guard.py '<lane>/clone/out/linux'` last line begins `GUARD: clean` (the `GUARD-WARN ... (owed)` line recorded). Umask 022: `docker build` and `docker save` exactly as X426 (tag `datasec-suite-server:<sha12>`, with `datasec-suite-postgres:16-ce8115080264`, to `<lane>/out/suite-images-<sha12>.tar`; sha256, bytes); `boot.sh` from HEAD; `<mac>` = `ipconfig getifaddr en0`; `T prep` begins `PREP: OK`; `T plan <BASE> <mac>` last line = S6's.
4. **CLOCK + LOGIN.** Not before S7's write-start. GRANT and SPEND again. `T ids`, `T gate` (`GATE: OPEN`), `T login`.
5. **BEFORE.** Exactly X426's Step 5 labels and judges (`IDENTITY: PASS`, `BOUNDARY: REFUSED AS REQUIRED`, `PAGES-BEFORE: PASS` plus your own `/oxpd1/signin` 302 check, then `T precheck '<lane>' jf-1 blob-1 js-1` must print `PRECHECK: PASS`: the VM holds X426's values). A FAIL: Step 8, STOP.
6. **WRITES (each once, each in its own call),** as X426 Step 6: `up-img` (`BLOB: PASS`), `upd` (`UPD: PASS`), `restart`; boot reads 180 s apart (ONE background `sleep 180; date`), at most 8; `BOOT: NOT YET` is no FAIL.
7. **AFTER.** X426's Step 7 judges (`SERVICES`, `LISTENER`, `KEEP`, `STORE`, `PAGES`: each PASS); `T result '<lane>'` begins `RESULT: server datasec-suite-server:<sha12>`. Copy jp-2's PAGE lines into STATUS.
8. **CLOSE + WAY BACK.** As X426 Step 8 (`LOGGED-OUT: PASS`; UNDO and BOARD into STATUS). Way back to 46522dcb2802, once, only on a failed boot (`BOOT: FAILED`, or 8 reads without `BOOT: DONE`) or two `SERVICES: FAIL`, by `back`, `restart-back`, 240 s, `jf-b`, `j5-b`, `jh-b`, `T backcheck`; then `STOPPED: NEEDS TUESDAY way back run, <BACK line>`. Other FAILs: no write; STOP.
9. **LAST LINE, exactly one of:** `READY B2995A-X440: datasec-suite-server:<sha12> | health ok | pages entry 200, apps 403, signin 302, state 200 png 67 | previous image datasec-suite-server:46522dcb2802 kept for rollback` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2995A-X440: next <step> | done <steps>` (at about 75% context, logged out, `<B>/2026-12-10_B2995A_X440_HANDOVER.md`; at about 70% start no new step).

## PARTITION (both sides; a foreseeable breach = STOP)
Beside, none running az, azbridge or 443: X436 (Oxpd1.Agents Action, Security), X437 (Server Oxpd1 phone sign-in), X438 (Graph app modules), X435 (build python, `ci.yml`, root README), X439 (docs, registers), R451 (CLARIFICATIONS, BACKLOG). **This seat writes no repository file** (its clone is under `<lane>`); none of them writes `<lane>` or the lab; the publish shares `heavy.py`'s slots.

## HOLDS
No message, board, mail or Jira; no repeat write; never delete (quarantine); no `cd`; no az outside T; never open `3_Access_Keys/` or `4_Credentials/`; no commit, push or ref write; no history.md entry, even at wrap: STATUS only; STATUS via temp file + `os.replace`; no person's name; no printer call; no forwarder; the font setting stays unset.

## Questions with defaults
- **Q-1 to Q-5** as X426's S3 (default edition; never beside a retest or forwarder; page reads unchanged; no printer call; heavy.py's own rule).
- **Q-6 font:** (a, default) `Suite:Panel:FontDirectory` unset: the restyle in the printer's own font; (b) HP Forma on the lab: font files on the VM plus a new key, a setting change: a card for the product owner.

## Stamp
- (S1) STAMP + GRANT + SPEND: ____
- (S2) BASE: ____
- (S3) Q-ANSWERS: ____
- (S4) PANES: ____
- (S5) TEST HAND-OFF: ____
- (S6) TOOLS-SHA: ____
- (S7) MODEL, LATEST START, WRITE-START, HARD STOP: ____

**Launch (Tuesday):** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X440 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2995A_SEAT-X440_oxpd-lab-to-main-3a52f970-restyle.md'"`

READ-WHOLE-BY-TUESDAY: ____
