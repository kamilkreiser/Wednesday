From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap** (no mail, no board). A question: last line `STOPPED: NEEDS TUESDAY <one question>`; for the product owner: a line `NEEDS KAM: <one sentence>`; you never message him. Your files and labels carry `X364`, `x364` or `b2825`.

**MEASURED** = the drafter printed it (`.measured`; `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2813`); **DERIVED** = source at main f0daf636; **RELAYED**; **PREDICTED**; **NEVER RUN** by the drafter = every server and printer read. A kit or tool fault: `STOPPED: NEEDS TUESDAY`. From kit B2813.

# BRIEF B2825A | SEAT-X364: OXPd, M577 PHONE SIGN-IN RE-TEST AS THE NEW LAB TEST USER

**Outcome.** After Tuesday's `GO <HH:MM>` the product owner runs the step sheet as the NEW lab test user (**password + Authenticator**, no passkey). You hold the path open and record (at a refusal: the phone's exact words and code). **0 device writes.**

**Changed since X353:** his passkey sign-in, not as the lab test user, was refused (RELAYED X353, X355). The NEW lab test user (RELAYED Tuesday s485: made 20:05, Business Premium, Authenticator set up 20:10:38; the old one disabled) is `oxpd.test2@kamildatasecrd.onmicrosoft.com`. Main is f0daf636 (PR 241; PR 243 open): 0 of the 9 files changed since a6245b77 are phone, hub or identity files (MEASURED). The server runs `datasec-suite-server:a6245b774fd7` (RELAYED X349); the dry run checks it.

## PLACES
- `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2825-x364` (absent); `<B>` = `<project>/1_Project_Definition/Briefs`; STATUS `<B>/2026-12-08_B2825_X364_STATUS.md`. Tuesday writes `..._ANSWER-0.md` (`GO <HH:MM>` or `CANCEL`) and `..._ANSWER-2.md` (`S<n> <HH:MM> <his words>`, `FLICKER`, `REFUSAL <HH:MM> <the phone's words> | code <code or none>`, last `DONE` or `NO SHOW`).
- `<key>` = `<project>/3_Access_Keys/oxpd2-m577-panel-key.txt`, `<info>` = `<project>/.tools/b2044/logs/r03b-device-info-2004.out`, `<ROOT>` = `<project>/.tools/ca-ceremony-20261201/public/root.crt`, `<AZB>` = `<project>/.tools/b2343-x145/azbridge-0.16.1-osx-arm64/azbridge`: opened only by tools. `<HOUR>` = the GO time; `<WEND>` = `<HOUR>` + 45 min.

## TOOLS (sha256 in S7)
`m577_x332.py` and `probe_x353.py` from `<d>/seat-tools/`; `panelkey_x308.py` from `<project>/.tools/b2717b-x308/tools/`; `watch_x315.py` from `<project>/.tools/b2729b-x315/tools/`; `envsecret.py` from `<project>/.tools/b2717b-x308/gate/`. **Read whole:** this kit, `<project>/CLAUDE.md`, X353's STATUS; both seat tools' first 25 lines.

## AZBRIDGE RECIPE (X353's)
Labels `azb-1` (dry run), `azb-2` (window), `azb-3` (path lost), each once. Per label, under `umask 077`: new `<lane>/home/<label>`, `<lane>/tmp/<label>/azure-config-none`; `<lane>/azb-env-<label>.sh` (600) of ten exports: HOME and TMPDIR those folders, `PATH=/usr/bin:/bin`, `LANG=C`, DOTNET_BUNDLE_EXTRACT_BASE_DIR = TMPDIR, `DOTNET_CLI_TELEMETRY_OPTOUT=1`, AZURE_CONFIG_DIR the none folder, `AZURE_TENANT_ID=ec01829b-fdcb-4503-9834-eb2ffbd99169`, `AZURE_CLIENT_ID=81d0ea73-bc01-446d-9520-452798225adc`, `AZURE_CLIENT_CERTIFICATE_PATH=<project>/3_Access_Keys/oxpd2-lab-connector-x145.pem`. GUARD (STOP): `ifconfig` lists IPv4 127.0.0.1 and 192.168.20.220 only. ONE background call to `<lane>/logs/<label>.azb.out`: `/bin/sh -c 'umask 077; . "<lane>/azb-env-<label>.sh"; exec "<AZB>" -e sb://oxpd2-mock-relay.servicebus.windows.net/ -L 0.0.0.0:443:lab-to-server -o LogLevel:INFO'`; pid by `/usr/bin/pgrep -fl '^/Volumes/[^ ]*/azbridge -e '` (one line) to `<lane>/pid-<label>.txt`; in 60 s lsof sees that pid alone on 443 LISTEN and the log the listener-start line, else `STOPPED: NEEDS TUESDAY azbridge did not start`. One TaskCanceledException per connection is normal.
**DOWN (every exit):** `kill -INT <pid>`; `ps -p` rc 1; lsof and pgrep empty; the label's keychain files MOVED by `mv -n` (never opened) to `<lane>/_quarantine/keychains/<label>/`, then none left. Not ended in 30 s: STOP.

## THE WORK
0. REFUSE AT ONCE. First line `PROGRESS B2825-X364: PENDING`; `cp -n` this kit to `<B>/2026-12-08_B2825_X364_BRIEF.md`, `cmp`, sha256. Last line after each step: `WORKING: <date> <step>` (`date` in the same command).
1. **PRIOR WORK.** Case-blind counts of X364, B2825 in history.md, BACKLOG.md, CLARIFICATIONS.md (control OXPd).
2. **TOOLS.** `<lane>` with `tools logs home tmp _quarantine/keychains`; `cp -n` the five; sha256 = S7; selftests (TMPDIR in your scratchpad).
3. **KEY.** `panelkey_x308.py sha '<key>'`: sha256 prefix `d648997455ec`, synthetic no.
4. **BUTTONS.** `m577_x332.py check '<key>' '<lane>/logs/buttons-check-1.json'`; PREDICTED (RELAYED X353) ending `BUTTONS-CHECK: PASS`. A FAIL: `STOPPED: NEEDS TUESDAY buttons check: <line>`, never repaired.
5. **DRY RUN.** `azb-1` up; curl `https://printsuite.mock.datasec-rd.com/health` with `--cacert '<ROOT>'` (PREDICTED http 200, verify 0, remote 192.168.20.220:443); `probe_x353.py '<ROOT>' '<key>' '<info>'`, PREDICTED (RELAYED X353) ending `PROBE-PHONE: PASS`. P1 starts ONE real device code (Q-2). FAIL: DOWN, `STOPPED: NEEDS TUESDAY dry run failed: <line>` (a FAIL at P2, P4, P6 or N2: the server is not a6245b77). Then DOWN.
6. **GO AND WINDOW.** Every 3 min (ONE background `sleep 180; date`) read ANSWER-0. CANCEL or no GO by S6: `BLOCKED: no GO`. On GO: wait to `<HOUR>` − 5 min; GUARD, `azb-2` up, curl again (no probe); ONE background `watch_x315.py <pid> '<lane>/logs/azb-2.azb.out' 0 - <WEND> '<lane>/logs/watch.txt'`; then `NEEDS KAM: PATH OPEN X364 until <WEND>: please follow the phone step sheet at the M577.` No connection to server or printer from here. Every 3 min: ANSWER-2 and new watch lines, one row each; GONE L: `azb-3` once. **CLOSE** at DONE, NO SHOW, `<WEND>` or S6's hard stop − 15 min: DOWN.
7. **READING.** One row per step reported: his words (RELAYED), watch lines in the 60 s before, the PREDICTED evidence; never judge his screen. **At a REFUSAL line:** a section REFUSAL: his phone's words and code whole from ANSWER-2 (RELAYED), the printer's words if given, and the server-side lines this seat holds: every `azb-2` log line within 120 s of his time, verbatim. Server container log: `NOT RUN (Q-4)` (the phone code has 0 log calls, DERIVED).
8. **CONTEXT BAND.** ~70%: no new step; ~75%: DOWN (window closed first), then `<B>/2026-12-08_B2825_X364_HANDOVER.md`.
9. **STATUS:** a section per step, REFUSAL if any, NEEDS KAM, DEVIATIONS, NOT RUN, FOR TUESDAY. **Last line:** `READY B2825-X364: steps reported <n> of 5 | flicker <yes|no|unknown> | apps list <reached|not reached> | refusal <none|code|words only> | forwarders stopped, 443 closed`, or a STOPPED, BLOCKED or `HANDOVER B2825-X364: next <step> | done <steps>` line.

## PHONE STEP SHEET (Tuesday posts it; PREDICTED evidence in brackets)
1. At the M577's home screen press **Datasec phone** (the second button), not Datasec. [an `L conn` line]
2. The printer shows "Sign in with your phone": an address, a QR code, a short code, Continue. Does it flicker while it waits? [his words]
3. On your phone open Safari, type the address the printer shows; do not scan the QR. [his words]
4. Type the printer's code. Sign in as `oxpd.test2@kamildatasecrd.onmicrosoft.com` with its password (from the Tuesday credentials file, read by you), then the Authenticator code or approval. No passkey, not your own account. If the phone shows an error, type its exact words and code to Tuesday. [his words]
5. Watch the printer: it should move to the apps list by itself within seconds; if not, press Continue. If it shows "Sign-in did not work", "Sign-in was cancelled" or "The code has expired", say so. Tell Tuesday the time and what you saw at each step. [a later `L conn`]

## PARTITION AND HOLDS
**Yours:** `<lane>/**`; your `<B>` files but the ANSWERs; ONE button-list read; one azbridge at a time. **Not yours:** az, the server, buttons, other lanes, git refs, the test user's secrets. No message to a human; never skip a failure, delete, `cd` or sudo; nothing under `3_Access_Keys/` or `4_Credentials/` opened but by the tools; never print the key, serial, code, cookie or body; **no forwarder left at a STOP, BLOCKED, HANDOVER or the hard stop**; no commit, push or history.md entry; STATUS written whole to a temp file, then `os.replace`d; no person's name, and no account address but the lab test user's, in your files.

## REFUSE AT ONCE (before `<lane>` exists)
- A four-underscore run in this kit, or its last line not starting `READ-WHOLE-BY-TUESDAY: DONE`.
- X349's STATUS last line not starting `READY B2807-X349: datasec-suite-server:a6245b774fd7`; a deploy since (S2).
- A sha256 not S7's; `<lane>` or your STATUS present without your HANDOVER.
- azbridge running or 443 listening; an `OXPd2` pane in `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` neither yours nor allowed by S4; the time past S6's latest GO.

## Questions with defaults
- **Q-1 (STOP-class): the password and Authenticator code reach the product owner by his own hand** (`OXPD_TEST2_PASSWORD`, Tuesday credentials file; no agent reads it).
- **Q-2 (STOP-class): the dry run starts ONE real device code** (as X353). Alternative: skip Step 5.
- **Q-3: the window is at most 45 minutes.** Alternative: 30.
- **Q-4: the server container's log is not read here** (no az). Alternative: a read seat (no tool built).

## Stamp
- (S1) STAMP: Tuesday s485, 20:22. Read whole by the Read tool. CORRECTION to line 9 and line 3 (a landing falsified them): PR 243 LANDED at 20:16 (squash, head-pinned b1370dbf); main is now 082de15adaea164801b04425f006cf392159ede9, one parent f0daf636. PR 243 added only src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs and its cell tests (GitHub compare read by Tuesday: 2 files, no route, no phone page, no hub file), so every DERIVED page line of this kit at f0daf636 holds at 082de15a. The server is NOT redeployed from it (S2).
- (S2) SERVER (X349's READY; any deploy since): X349's STATUS last line read by Tuesday: 'READY B2807-X349: datasec-suite-server:a6245b774fd7 | health ok | ...'. No deploy seat has run since: the only OXPd2 panes since X349 are code seats (X356 closed, X358 code-only); the lane's Step 5 dry run is the instrument that proves the server image (a FAIL at P2, P4, P6 or N2 = a STOP).
- (S3) Q-ANSWERS (Q-1 to Q-4 in words): Q-1 = a: the product owner reads the password himself from the Tuesday credentials file (he set Authenticator up at 20:10:38); no agent reads it. Q-2 = a: the dry run starts ONE real device code, as X353. Q-3 = a: window at most 45 minutes. Q-4 = a: the server container's log is NOT read by this seat; seat X363 reads the sign-in logs under the owner's stored sign-in (card signin-refusal-next-step = c, Both) - Tuesday's rulings.
- (S4) PANES (OXPd2 panes allowed beside): Allowed beside: Datasec/OXPd2-X358 (%1893, a code seat, no azbridge, no 443), Datasec/OXPd2-X363 (az reads under the owner's login, no azbridge, no 443) and Datasec/OXPd2-X362 (code seat) if launched. Any other OXPd2 pane = REFUSE.
- (S5) MODEL: claude-opus-5-5 (routing row: device run with a human, Opus).
- (S6) LATEST GO AND HARD STOP (absolute, AEDT): Product owner chose 21.15 tonight (card datasec-oxpd-m577-retest-oxpd-test2-time-1208 = a, 20:13:08). Tuesday writes ANSWER-0 'GO 21:15'. Latest GO 21:25 AEDT 2026-12-08; hard stop 22:15 AEDT 2026-12-08.
- (S7) TOOLS-SHA (the five, `<AZB>`, `<ROOT>`): re-hashed by Tuesday at the stamp (shasum -a 256, all seven equal): m577_x332.py 0f0a6f6ac8f79da620845162597666ff53cc28c8971651cc0ebddcb5d8dcbd4b; probe_x353.py 267290bd0eb867f5a6d5220d8094d781d9fdd12d1073f87d42630434969e9c00; panelkey_x308.py 77286381a3e80a009bfb24416cc4c58a6690b99782650514b54ae0d7ea519219; watch_x315.py 8a3a1346cf15fb6291a663e2f3e11ef31fc6e590f02c8530a2dddc01f7f1964a; envsecret.py 53174619f8067d8230939585629df639d5c297e244941948969f78c3812b9de5; azbridge be57da394470e3a0038bdadd15fe4fa5220a8bd6084797e9f1cc749b74cde6cb; root.crt 650c9e060a5d6d9e8d985531c598ae39bd537ae170c150bff88da13ca43b177c

**Launch (Tuesday):** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X364 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2825A_SEAT-X364_oxpd2-m577-retest-oxpd-test2.md'"`

READ-WHOLE-BY-TUESDAY: DONE (Tuesday s485, by the Read tool, all 68 lines)
