From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **STATUS is the channel and the wrap** (no mail, no board). A question: last line `STOPPED: NEEDS TUESDAY <one question>`; for the product owner: a line `NEEDS KAM: <one sentence>`; you never message him. Your files and labels carry `X353`, `x353` or `b2813`.

**MEASURED** = the drafter printed it (sidecar `.measured`; `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2813`); **DERIVED** = source at main a6245b77; **RELAYED** = a record; **PREDICTED**; **NEVER RUN** = `probe_x353.py` on the server, every printer read. A kit or tool fault: `STOPPED: NEEDS TUESDAY`. From kit B2758B (X332).

# BRIEF B2813 | SEAT-X353: OXPd, THE PHONE SIGN-IN RE-TEST AT THE M577

**Outcome.** After Tuesday's `GO <HH:MM>` the product owner runs the step sheet: the phone page (now still), the typed address, the **lab test user** of tenant ec01829b, the apps list. You hold the path open and record. **0 device writes** (one read of the button list).

**Changed since X332:** the server runs `datasec-suite-server:a6245b774fd7` (RELAYED READY B2807-X349 12:30): the waiting page holds no refresh and ONE script that loads `/panel/hub/phone/state` every 3 s (DERIVED `PhoneSignInPage.cs:113-116`, `PanelPhoneSignIn.cs:545`). Main is now 09642cbb (PR 240): not on the test server, not needed here. X332's QR link failed (AADSTS165000); his own account is not a user of ec01829b (RELAYED X348).

## PLACES
- `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2813-x353` (absent, MEASURED); `<B>` = `<project>/1_Project_Definition/Briefs`; STATUS `<B>/2026-12-08_B2813_X353_STATUS.md`. Tuesday writes `..._ANSWER-0.md` (`GO <HH:MM>` or `CANCEL`) and `..._ANSWER-2.md` (`S<n> <HH:MM> <his words>`, a `FLICKER` line, last `DONE` or `NO SHOW`).
- `<key>` = `<project>/3_Access_Keys/oxpd2-m577-panel-key.txt`, `<info>` = `<project>/.tools/b2044/logs/r03b-device-info-2004.out`, `<ROOT>` = `<project>/.tools/ca-ceremony-20261201/public/root.crt`, `<AZB>` = `<project>/.tools/b2343-x145/azbridge-0.16.1-osx-arm64/azbridge`: opened only by tools. `<HOUR>` = the GO time; `<WEND>` = `<HOUR>` + 45 min.

## TOOLS (sha256 in S7)
`m577_x332.py` and `probe_x353.py` from `<d>/seat-tools/`; `panelkey_x308.py` from `<project>/.tools/b2717b-x308/tools/`; `watch_x315.py` from `<project>/.tools/b2729b-x315/tools/`; `envsecret.py` from `<project>/.tools/b2717b-x308/gate/`. probe_x353 is probe_x332 for a6245b77: P2 wants no refresh and the one phone script; P4 the landed 563-byte script; new P6 the state with the cookie (404, empty); new N2 the state without it (200 png, 67 B). Selftests MEASURED 58/58, 36/36; mutants 7 of 8 killed. **Read whole:** this kit, `<project>/CLAUDE.md`, both seat tools' first 25 lines.

## AZBRIDGE RECIPE (X332's)
Labels `azb-1` (dry run), `azb-2` (window), `azb-3` (a path lost in the window), each once. Per label, under `umask 077`: new `<lane>/home/<label>`, `<lane>/tmp/<label>/azure-config-none`; `<lane>/azb-env-<label>.sh` (600) of ten exports: HOME and TMPDIR those folders, `PATH=/usr/bin:/bin`, `LANG=C`, DOTNET_BUNDLE_EXTRACT_BASE_DIR = TMPDIR, `DOTNET_CLI_TELEMETRY_OPTOUT=1`, AZURE_CONFIG_DIR the none folder, `AZURE_TENANT_ID=ec01829b-fdcb-4503-9834-eb2ffbd99169`, `AZURE_CLIENT_ID=81d0ea73-bc01-446d-9520-452798225adc`, `AZURE_CLIENT_CERTIFICATE_PATH=<project>/3_Access_Keys/oxpd2-lab-connector-x145.pem`. GUARD (STOP): `ifconfig` lists IPv4 127.0.0.1 and 192.168.20.220 only. ONE background call to `<lane>/logs/<label>.azb.out`: `/bin/sh -c 'umask 077; . "<lane>/azb-env-<label>.sh"; exec "<AZB>" -e sb://oxpd2-mock-relay.servicebus.windows.net/ -L 0.0.0.0:443:lab-to-server -o LogLevel:INFO'`; pid by `/usr/bin/pgrep -fl '^/Volumes/[^ ]*/azbridge -e '` (one line) to `<lane>/pid-<label>.txt`; within 60 s lsof sees that pid alone on 443 LISTEN and the log has the listener-start line, else `STOPPED: NEEDS TUESDAY azbridge did not start`. TaskCanceledException lines per connection are normal (RELAYED).
**DOWN (every exit):** `kill -INT <pid>`; `ps -p` rc 1; lsof and pgrep empty; keychain files under the label's tmp and home MOVED by `mv -n` (never opened) to `<lane>/_quarantine/keychains/<label>/`, then none left. Not ended in 30 s: STOP.

## THE WORK
0. REFUSE AT ONCE. First line `PROGRESS B2813-X353: PENDING`; `cp -n` this kit to `<B>/2026-12-08_B2813_X353_BRIEF.md`, `cmp`, sha256. Last line after each step: `WORKING: <date> <step>` (`date` in the same command).
1. **PRIOR WORK.** Case-blind counts of X353 and B2813 over history.md, BACKLOG.md, CLARIFICATIONS.md (control OXPd).
2. **TOOLS.** `<lane>` with `tools logs home tmp _quarantine/keychains`; `cp -n` the five; sha256 = S7; selftests (TMPDIR in your scratchpad).
3. **KEY.** `panelkey_x308.py sha '<key>'`: sha256 prefix `d648997455ec`, synthetic no.
4. **BUTTONS.** `m577_x332.py check '<key>' '<lane>/logs/buttons-check-1.json'`; PREDICTED (RELAYED X332) ending `BUTTONS-CHECK: PASS`. A FAIL: `STOPPED: NEEDS TUESDAY buttons check: <line>`; never repaired.
5. **DRY RUN.** `azb-1` up; curl `https://printsuite.mock.datasec-rd.com/health` with `--cacert '<ROOT>'` (PREDICTED http 200, verify 0, remote 192.168.20.220:443); `probe_x353.py '<ROOT>' '<key>' '<info>'`, PREDICTED (stand-in only) ending `PROBE-PHONE: PASS`. P1 starts ONE real device code (Q-2). A FAIL: DOWN, `STOPPED: NEEDS TUESDAY dry run failed: <line>` (a FAIL at P2, P4, P6 or N2: the server is not on a6245b77). Then DOWN.
6. **GO AND WINDOW.** Every 3 min (ONE background `sleep 180; date`) read ANSWER-0. CANCEL, or no GO by S6: `BLOCKED: no GO`. On GO: wait to `<HOUR>` − 5 min; GUARD, `azb-2` up, curl again (no probe); ONE background `watch_x315.py <pid> '<lane>/logs/azb-2.azb.out' 0 - <WEND> '<lane>/logs/watch.txt'`; then `NEEDS KAM: PATH OPEN X353 until <WEND>: please follow the phone step sheet at the M577.` No connection to server or printer from here. Every 3 min: ANSWER-2 and new watch lines, one row each; a lost path (GONE L): `azb-3` once. **CLOSE** at DONE, NO SHOW, `<WEND>` or S6's hard stop − 15 min: DOWN.
7. **READING.** One row per step reported: his words (RELAYED), watch lines in the 60 s before, the PREDICTED evidence; never judge his screen. Unmeasured by any seat: the printer running the script, the server's log.
8. **CONTEXT BAND.** ~70%: no new step; ~75%: DOWN (an open window to its close first), then `<B>/2026-12-08_B2813_X353_HANDOVER.md`.
9. **STATUS:** one section per step, then NEEDS KAM, DEVIATIONS, NOT RUN, FOR TUESDAY. **Last line:** `READY B2813-X353: steps reported <n> of 5 | flicker <yes|no|unknown> | apps list <reached|not reached> | forwarders stopped, 443 closed`, or a STOPPED, BLOCKED or `HANDOVER B2813-X353: next <step> | done <steps>` line. Tuesday's watcher ends on it (`status_watch.sh:56`, `"READY B"[0-9]*`).

## PHONE STEP SHEET (Tuesday posts it; PREDICTED evidence in brackets)
1. At the M577's home screen press **Datasec phone** (the second button), not Datasec. [an `L conn` line]
2. The printer shows "Sign in with your phone": an address, a QR code and a short code. Does the printer screen still flicker while it waits? [his words]
3. On your phone open Safari and type `microsoft.com/devicelogin`; do not scan the QR. [his words]
4. Type the printer's short code, then sign in with the **lab test user** (the test tenant's account with Business Premium), not your own. [his words]
5. Watch the printer: it should move to the apps list by itself within seconds; if not, press Continue. Tell Tuesday the time and what you saw at each step. [a later `L conn`]

## PARTITION AND HOLDS
**Yours:** `<lane>/**`; your `<B>` files except the ANSWERs; ONE button-list read; one azbridge at a time. **Not yours:** az, the server, the buttons, other lanes, git refs, the test user's secrets. Cost: Relay time, about A$0.02/h (RELAYED). No message to a human; never skip a failure; never delete; no `cd`; no sudo; nothing under `3_Access_Keys/` or `4_Credentials/` opened except by the tools; never print the key, serial, code, cookie or body; **no forwarder left at a STOP, BLOCKED, HANDOVER or the hard stop**; no commit, no push; no history.md entry, STATUS only; STATUS written whole to a temp file, then `os.replace`d; no person's name in your files.

## REFUSE AT ONCE (before `<lane>` exists)
- A four-underscore run in this kit, or its last line not starting `READ-WHOLE-BY-TUESDAY: DONE`.
- X349's STATUS last line not starting `READY B2807-X349: datasec-suite-server:a6245b774fd7`.
- A sha256 not S7's; `<lane>` or your STATUS present with no HANDOVER of yours.
- An azbridge running or 443 listening; an `OXPd2` pane in `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` neither yours nor allowed by S4; the time past S6's latest start.

## Questions with defaults
- **Q-1 (STOP-class): the test user's password and authenticator code reach the product owner by his own hand** (only in the project's credentials file; no agent reads them). Alternative: a Temporary Access Pass made by a lab-admin seat (tenant write, new ruling).
- **Q-2 (STOP-class): the dry run starts ONE real device code** (as X332). Alternative: skip Step 5.
- **Q-3: the window lasts at most 45 minutes.** Alternative: 30.

## Stamp
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; grant rows re-printed): STAMPED 18:12:09 AEDT 2026-12-08 by Tuesday s482. Read whole with the Read tool. Authority: the product owner's terminal words received just before 18:02:02 ('Please continue with OXPd.  As many agents as possible so I can test'); his 2026-11-27 printer-on word (the M577 ON from then, device runs may start without asking: pickup lines 12-23); the 2026-11-27 azbridge stand-in ruling. The window opens ONLY on Tuesday's GO with his time.
- (S2) SERVER (X349's READY pasted by program; any deploy since): READY B2807-X349: datasec-suite-server:a6245b774fd7 | health ok | state route 200 png 67 | previous image datasec-suite-server:afe5ebfa6e71 kept for rollback ; no deploy since (main moved to 09642cbb by PR 240 only; the test server is not redeployed).
- (S3) Q-ANSWERS (Q-1 to Q-3 in words): Q-1 = the test user's password and authenticator code reach the product owner by his own hand; no agent reads them (asked on the board just before this stamp, stream entry 2406; if he cannot get them, Tuesday writes CANCEL). Q-2 = the dry run starts ONE real device code, as X332. Q-3 = the window lasts at most 45 minutes (Tuesday's rulings, the drafter's defaults).
- (S4) PANES (OXPd2 panes allowed beside; none runs azbridge or touches the M577): `Datasec/OXPd2-X352` (printer display name lane; code only) and `Datasec/OXPd2-X354` (row-3 server lane, if launched; code only). Any other OXPd2 pane: REFUSE.
- (S5) MODEL (`claude-opus-5-5`; `<project>/CLAUDE.md:7`): claude-opus-5-5, level opus.
- (S6) LATEST GO AND HARD STOP (absolute, AEDT): latest GO 20:42 AEDT 2026-12-08; hard stop 21:42 AEDT 2026-12-08.
- (S7) TOOLS-SHA (the five, `<AZB>`, `<ROOT>`): m577_x332.py 0f0a6f6ac8f79da620845162597666ff53cc28c8971651cc0ebddcb5d8dcbd4b; probe_x353.py 267290bd0eb867f5a6d5220d8094d781d9fdd12d1073f87d42630434969e9c00; panelkey_x308.py 77286381a3e80a009bfb24416cc4c58a6690b99782650514b54ae0d7ea519219; watch_x315.py 8a3a1346cf15fb6291a663e2f3e11ef31fc6e590f02c8530a2dddc01f7f1964a; envsecret.py 53174619f8067d8230939585629df639d5c297e244941948969f78c3812b9de5; azbridge be57da394470e3a0038bdadd15fe4fa5220a8bd6084797e9f1cc749b74cde6cb; root.crt 650c9e060a5d6d9e8d985531c598ae39bd537ae170c150bff88da13ca43b177c

**Launch (Tuesday):** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X353 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2813_SEAT-X353_oxpd2-m577-phone-signin-retest.md'"`

READ-WHOLE-BY-TUESDAY: DONE 18:12:09 AEDT 2026-12-08 Tuesday s482
