From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Marks: **MEASURED** (drafter B2997, reads from 20:53:33 AEDT 2026-12-10), **RELAYED**, **PREDICTED**. A FAIL traced to this kit or tool is a STOP, never yours to amend.

# BRIEF B2997A | SEAT-X441: OXPd LAB TEST SERVER, HP FORMA ON (OR OFF) FOR THE PRINTER SESSION, IMAGE AND STORE KEPT

**Outcome.** On `oxpd2-mock-vm-server`, already on main 3a52f970 by X440, the panel screens switch to HP Forma (MODE ON) or back to the printer's own font (MODE OFF, S8), through the tool. **No image, boot-env, repository, store or printer write; no forwarder; 443 never opened.**

## WHY (each MEASURED at 3a52f970 unless marked)
- `Suite:Panel:FontDirectory` (`SuiteHostOptions.cs:20`) unset: stylesheet alone, both font routes 404 (`PanelRoutes.cs:629`, `:658`). Set: the stylesheet gains `PanelFont.Forma` (3 mentions of `HP Forma DJR Office`); `GET /panel/assets/forma-regular.ttf` and `forma-bold.ttf` read `HPFormaDJROffice-Regular.ttf` and `HPFormaDJROffice-Bold.ttf` from that folder (`PanelRoutes.cs:632`, `:635`), 200 `font/ttf`, no-store.
- **A boot-env key cannot carry it:** `boot.sh:91` fails the boot on any key outside its 14 (`fail env "unknown key $key"`). The server's settings come from `/etc/datasec-suite/compose.json` `services.server.environment` on the VM (17 members, RELAYED X426 KEEP), a lab file earlier kits changed by one member each (`cmp`, as X307). So: **one compose member, two font files on the data disk, one restart.** No product code changes.
- The container mounts `/var/lib/datasec-suite/server` read-write at the same path (`compose.json`), and `boot.sh:186` gives that tree to the app user at every boot: the folder is `/var/lib/datasec-suite/server/fonts`.
- Set but a file missing: the stylesheet still names HP Forma and the page falls to plain sans-serif, not the printer's font. READY therefore proves both routes 200.

## GRANT AND SPEND
EXPIRING-GRANTS rows R16, R25, R18 (`spend up to A$120 a month`) MEASURED at lines 16, 25, 18, no SPENT/DEAD. SPEND as X440's kit, with X440's BOARD figure as the base. This run adds two blobs of about 0.24 MB (about A$0.00). **Unreadable figure, or past A$120: `STOPPED: NEEDS TUESDAY spend`.**
Writes (ON): `up-font` (two new blobs `images/fonts-x441/HPFormaDJROffice-{Regular,Bold}.ttf`, no overwrite), `fnt` (one run-command: the VM fetches both by its own identity as `boot.sh` fetches the image, checks each sha256 against S6, places them; refuses if the folder exists), `cmp` (backup `compose.json` to `/var/lib/datasec-suite/backups/x441/`, add exactly `Suite__Panel__FontDirectory=/var/lib/datasec-suite/server/fonts`; refuses unless 17 members and the key absent), `restart`. Writes (OFF): `back` (compose.json from the x441 backup; refuses unless the live file is the backup plus that one member), `restart-back`. **Refused always:** `up-img`, `upd`, any boot.env write, any other member, a delete, a second of any write.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2997a-x441`; `<B>` = `<project>/1_Project_Definition/Briefs`; STATUS `<B>/2026-12-10_B2997A_X441_STATUS.md` (OFF appends to it); **T** = `python3 -I -B '<lane>/gate/vm2997.py'`. Never `cd`. **OWNED:** `<lane>/**`, `<B>/2026-12-10_B2997A_X441_*`, the writes above.

## READ WHOLE
This kit, plus `X440` = `<B>/2026-12-10_B2995A_X440_BRIEF.md` and `<B>/2026-12-10_B2995A_X440_STATUS.md`. "As X440 Step N" means that step with X441 and vm2997.

## THE TOOL (owed to Tuesday's stamp prep; NOT CUT at drafting)
`vm2997.py`, `stamp2997.json` and the two font files, in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/kit-tools-x441/`. Cut from X440's `vm2995.py` after X440's READY. Before values are X440's after values. Entries: the writes above, `up-img` and `upd` REFUSED. The `cmp` template is `vm2717.py`'s, re-pointed. The `back` template is made for compose.json and allowed only in MODE OFF. Judges: `fontcheck` (css count, both routes: status, type, bytes, sha256), plus KEEP with "compose = backup + 1 member; boot.env byte-equal". The fonts' sha256 are pinned.

## REFUSE AT ONCE (Step 0, before `<lane>`; last line `STOPPED: NEEDS TUESDAY <which>`)
- `/usr/bin/grep -c -E '_''_''_''_'` over this kit is not 0, or its last line does not begin `READ-WHOLE-BY-TUESDAY: DONE`.
- X440's STATUS last line does not begin `READY B2995A-X440: datasec-suite-server:3a52f970d0bb`.
- MODE ON: `<lane>` or a `READY B2997A-X441 ON` line exists. MODE OFF: STATUS has no `READY B2997A-X441 ON` line, or already holds an OFF READY.
- A tool or font off S6; the grant or SPEND read fails; S8 is not exactly `ON` or `OFF`.
- Any line from `/usr/bin/pgrep -fl 'Caskroom/azure-cli'`, `/usr/bin/pgrep -fl azbridge`, `lsof -nP -iTCP:443 -sTCP:LISTEN` (control `pgrep -fl zsh` rc 0).
- A live OXPd2 pane S4 does not allow. The clock is outside S7's window.

## THE WORK
0. REFUSE AT ONCE. STATUS first line `PROGRESS B2997A-X441: PENDING` within 5 minutes (OFF: an appended `## OFF` section). `cp -n` this kit to `<B>/2026-12-10_B2997A_X441_BRIEF.md` (OFF: `..._BRIEF-OFF.md`), `cmp`, sha256. After each step, a last line `WORKING: <date> <step>` (`date` in the same command).
1. **PRIOR WORK.** `grep -c -i -F` `X441`, `b2997a`, `FontDirectory` over history.md, BACKLOG.md, CLARIFICATIONS.md: each 0 at drafting (control `test server` 8/4/20). A record that the lab already serves HP Forma is a STOP in MODE ON.
2. **TOOLS.** `umask 077`; the lane; `beside.txt` from S4; `cp -n` the S6 files one per call, sha256 = S6; selftest and `T list` last lines = S6's.
3. **LOGIN + BEFORE.** As X440 Steps 4-5: `T ids`, `T gate` (`GATE: OPEN`), `T login`, `IDENTITY: PASS`, `BOUNDARY: REFUSED AS REQUIRED`, `PAGES-BEFORE: PASS`, `T precheck` `PRECHECK: PASS`. Then `T fontcheck '<lane>' jp-1`. MODE ON wants `FONT: OFF` (css 0 mentions, both routes 404): the control that must fire. MODE OFF wants `FONT: ON`.
4. **WRITES**, each once, in its own call, behind its judge. ON: `up-font` then `fontblobcheck`; `fnt` then `fntcheck`; `cmp` then `cmpcheck`; `restart`. OFF: `back` then `backcmpcheck`; `restart-back`. Boot reads: 180 s apart, ONE background `sleep 180; date`, at most 8. `BOOT: NOT YET` is not a FAIL.
5. **AFTER.** As X440 Step 7: `SERVICES` (image still `datasec-suite-server:3a52f970d0bb`), `LISTENER`, `KEEP`, `STORE`, `PAGES`, each PASS. Then `T fontcheck '<lane>' jp-2`: ON wants `FONT: ON` (css 200 with 3 mentions; regular and bold 200 `font/ttf`, bytes and sha256 = S6); OFF wants `FONT: OFF`. Copy the PAGE and FONT lines into STATUS.
6. **CLOSE + WAY BACK.** `LOGGED-OUT: PASS`; UNDO and BOARD go into STATUS. In MODE ON, after `cmp`, on a failed boot or two `SERVICES: FAIL`: run `back` and `restart-back` once, then `STOPPED: NEEDS TUESDAY way back run, <BACK line>`. A `FONT` FAIL after a good boot is no way back: STOP, and Tuesday rules. The font files and blobs stay; they are inert while the member is absent.
7. **LAST LINE, exactly one of:** `READY B2997A-X441 ON: HP Forma served | css 3 | forma-regular 200 font/ttf | forma-bold 200 font/ttf | image datasec-suite-server:3a52f970d0bb unchanged | compose backup x441 kept for the way back` | `READY B2997A-X441 OFF: printer font restored | css 0 | both font routes 404 | image unchanged` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2997A-X441: next <step> | done <steps>` (at about 70% context start no new step; at about 75%, logged out, write `<B>/2026-12-10_B2997A_X441_HANDOVER.md`).

## PARTITION (both sides; a foreseeable breach = STOP)
Beside: the S4 seats. None of them runs az, azbridge or 443, writes `<lane>` or writes the lab. This seat writes no repository file. **The printer session's forwarder seat runs only between X441 runs, never during one** (the restart drops the server).

## HOLDS
No message, board, mail or Jira. No repeat write. Never delete (quarantine). No `cd`. No az outside T. Never open `3_Access_Keys/` or `4_Credentials/`. No commit, push or ref write. No history.md entry, even at wrap: STATUS only. Write STATUS via a temp file and `os.replace`. No person's name. No printer call. The font files are never copied anywhere but `<lane>` and the two blobs.

## Questions with defaults
- **Q-1 when:** (a, default) ON at Tuesday's word during the session, after the product owner has seen the screens in the printer's font; OFF at his word. (b) ON tonight after X440's READY.
- **Q-2 delivery:** (a, default) blobs fetched by the VM's identity (`boot.sh`'s proven read). (b) Inline in the run-command (size limit UNMEASURED).
- **Q-3 restart:** (a, default) `vm restart` (X426: about 6 minutes to `BOOT: DONE`). (b) `compose up -d` by run-command, which has never run.

## Stamp
- (S1) STAMP + GRANT + SPEND: ____
- (S2) X440 READY LINE AS READ: ____
- (S3) Q-ANSWERS: ____
- (S4) PANES: ____
- (S5) TEST HAND-OFF: ____
- (S6) TOOLS-SHA + FONT-SHA: ____
- (S7) MODEL, WINDOW, HARD STOP: ____
- (S8) MODE (ON or OFF): ____

**Launch (Tuesday):** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X441 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2997A_SEAT-X441_oxpd-lab-forma-toggle.md'"`

READ-WHOLE-BY-TUESDAY: ____
