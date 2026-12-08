From Tuesday, Datasec / OXPd_2. **Your STATUS file is the channel** (no mail, no board). A question: last line `STOPPED: NEEDS TUESDAY <one question>`; for the product owner: a line `NEEDS KAM: <one sentence>`; you never message him. Your files and labels carry `X351`, `x351` or `b2809`.

Marks MEASURED (drafter, 14:09-14:11), DERIVED, RELAYED, PREDICTED. The drafter ran no azbridge, curl or server connection. Commission B2809, from kit B2758B (X332).

# BRIEF B2809 | SEAT-X351: OXPd, CAN THE PRODUCT OWNER'S PHONE REACH THE TEST SERVER?

**Outcome.** The lab path open at most 30 minutes; his phone's Safari opens the health address (a) on the lab Wi-Fi, (b) on mobile data; you record his words and the forwarder's evidence, then close. **No printer**, no device code, no probe; 0 writes.

## PLACES
- `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2809-x351` (absent, MEASURED); `<B>` = `<project>/1_Project_Definition/Briefs`. STATUS `<B>/2026-12-08_B2809_X351_STATUS.md`; Tuesday's `..._ANSWER-1.md` (lines `S<n> <HH:MM> <his words> [<wifi|mobile> <class>]`, class by Tuesday; last line `DONE` or `NO SHOW`).
- `<AZB>` = `<project>/.tools/b2343-x145/azbridge-0.16.1-osx-arm64/azbridge`; `<ROOT>` = `<project>/.tools/ca-ceremony-20261201/public/root.crt`; the one tool `watch_x315.py` from `<project>/.tools/b2729b-x315/tools/`. sha256 in S2.
- **Where the name points (MEASURED 14:09):** `printsuite.mock.datasec-rd.com` is a PUBLIC record, `A 192.168.20.220`, TTL 300, authoritative at `ns1.crazydomains.com`, the same from 1.1.1.1, 8.8.8.8 and the Mac's resolver 192.168.20.1; not in `/etc/hosts`. 192.168.20.220 is this Mac (wired en0, firewall off). The printer at 192.168.8.157 reached it in X332's window (RELAYED).
- **Read whole, nothing more:** this kit; `<project>/CLAUDE.md`; `watch_x315.py` lines 1-20.

## PREDICTED (with the reason)
- **(a) lab Wi-Fi: `warn`.** The name resolves; 443 is reached if the Wi-Fi subnet routes to 192.168.20.0/24 as the printer's does; the certificate chains to `<ROOT>`, a Datasec private root no phone holds, so Safari warns "This Connection Is Not Private" (DERIVED); `ok` only after tapping through. A guest Wi-Fi cut off from 192.168.20.0/24: `fail`.
- **(b) mobile data: `fail`.** The name resolves to a private address no carrier routes; no page, no warning.
- Plainly: lab network only, with a warning; never mobile data.

## THE AZBRIDGE RECIPE (X332's, unchanged; `-L` only)
Labels `azb-1` (window), `azb-2` (a path lost in it); each once. For `<label>`: `<lane>/home/<label>`, `<lane>/tmp/<label>/`, `<lane>/tmp/<label>/azure-config-none` made NEW under `umask 077`, mode 700; `<lane>/azb-env-<label>.sh` (mode 600) of ten `export` lines: `HOME=<lane>/home/<label>`, `TMPDIR=<lane>/tmp/<label>/`, `PATH=/usr/bin:/bin`, `LANG=C`, `DOTNET_BUNDLE_EXTRACT_BASE_DIR=<TMPDIR>`, `DOTNET_CLI_TELEMETRY_OPTOUT=1`, `AZURE_CONFIG_DIR=<TMPDIR>/azure-config-none`, `AZURE_TENANT_ID=ec01829b-fdcb-4503-9834-eb2ffbd99169`, `AZURE_CLIENT_ID=81d0ea73-bc01-446d-9520-452798225adc`, `AZURE_CLIENT_CERTIFICATE_PATH=<project>/3_Access_Keys/oxpd2-lab-connector-x145.pem` (a path; never opened by you). **GUARD just before (a STOP):** `ifconfig | /usr/bin/grep -c 'inet '` prints `2`, exactly `127.0.0.1` and `192.168.20.220` (MEASURED 14:09); else `STOPPED: NEEDS TUESDAY another IPv4 interface is up: <address>`. ONE background call, output `<lane>/logs/<label>.azb.out`: `/bin/sh -c 'umask 077; . "<lane>/azb-env-<label>.sh"; exec "<AZB>" -e sb://oxpd2-mock-relay.servicebus.windows.net/ -L 0.0.0.0:443:lab-to-server -o LogLevel:INFO'`. The pid: `/usr/bin/pgrep -fl '^/Volumes/[^ ]*/azbridge -e '` (ONE line) into `<lane>/pid-<label>.txt`. Within 60 s: `lsof -nP -iTCP:443 -sTCP:LISTEN` shows ONE line owned by that pid; the log holds `LocalForwardListenerStart` and no `Exception` line; else `STOPPED: NEEDS TUESDAY azbridge did not start: <line>`. Each local connection ends with a `LocalForwardBridgeConnectionFailed ... TaskCanceledException` line (RELAYED X332): count, not failures.
**DOWN (every exit path):** `kill -INT <pid>` (never `-9` first), `ps -p <pid>` rc 1, `lsof -nP -iTCP:443 -sTCP:LISTEN` prints nothing, the pgrep prints nothing; then `find '<lane>/tmp/<label>' '<lane>/home/<label>' -name '*.keychain'` (count, names into STATUS), each MOVED with `mv -n` (never opened) into `<lane>/_quarantine/keychains/<label>/` (mode 700); the same `find` prints 0 after. A pid that does not end within 30 s: `STOPPED: NEEDS TUESDAY azbridge <pid> did not stop`.

## THE WORK
0. REFUSE AT ONCE first. STATUS first line `PROGRESS B2809-X351: PENDING`; `cp -n` this kit to `<B>/2026-12-08_B2809_X351_BRIEF.md`, `cmp`. After each step the last line is `WORKING: <date> <step>` (`date` in the same command).
1. **PRIOR WORK.** `/usr/bin/grep -c -i -F` of `X351` and of `B2809` over the project's history.md, BACKLOG.md and CLARIFICATIONS.md (control `OXPd`: at least 1 each).
2. **THE TOOL.** `umask 077`; `mkdir` `<lane>` with `tools logs home tmp _quarantine/keychains`; `cp -n` `watch_x315.py` into `<lane>/tools/`, sha256 = S2; its selftest, `TMPDIR` in your scratchpad.
3. **OPEN.** The RECIPE up as `azb-1`. Health: `/usr/bin/curl -sS --max-time 20 --cacert '<ROOT>' -o '<lane>/logs/health-1.body' -w 'http %{http_code} | verify %{ssl_verify_result} | remote %{remote_ip}:%{remote_port}\n' 'https://printsuite.mock.datasec-rd.com/health'` (PREDICTED `http 200 | verify 0 | remote 192.168.20.220:443`, RELAYED X332; body `ok`). Else DOWN, `STOPPED: NEEDS TUESDAY health failed: <line>`. Then ONE background `python3 -I -B '<lane>/tools/watch_x315.py' <pid> '<lane>/logs/azb-1.azb.out' 0 - <WEND as HH:MM> '<lane>/logs/watch.txt'`, `<WEND>` = `date` plus 30 min. Then `NEEDS KAM: PATH OPEN X351 until <WEND>: please follow the phone step sheet.` Then NO connection of yours to the server.
4. **WATCH.** Every 3 minutes (ONE background `sleep 180; date`): ANSWER-1 and new `watch.txt` lines, one STATUS row. A phone reaching 443 raises `L conn` (the handshake precedes Safari's warning). `GONE L`: `azb-2` once. **CLOSE** at `DONE`, `NO SHOW`, `<WEND>` or S4's hard stop: DOWN, keychains moved.
5. **THE READING.** One row per S line: his words (RELAYED), Tuesday's class, `L conn` lines within 120 s before it. You never judge his screen.
6. **STATUS:** one section per step, then DEVIATIONS | NOT RUN | FOR TUESDAY. **LAST LINE EXACTLY one of:** `READY B2809-X351: wifi <ok|warn|fail|none> | mobile <ok|warn|fail|none> | forwarders stopped, 443 closed` (classes copied from Tuesday's brackets; none given = `none`) | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>`; all three end Tuesday's waiter (`status_watch.sh` line 56: `"READY B"[0-9]*`, `STOPPED:*`, `BLOCKED:*`; MEASURED).

## THE PHONE STEP SHEET (Tuesday posts it; one step per block)
1. On your phone, join the lab Wi-Fi (the network the printer is on) and turn mobile data OFF.
2. Open Safari and type exactly: `https://printsuite.mock.datasec-rd.com/health`
3. Tell Tuesday: did the page open, or could Safari not find or open it? Did "This Connection Is Not Private" appear? If so, tap Show Details, then "visit this website": does the page show `ok`?
4. Turn Wi-Fi OFF and mobile data ON; open the same address again; tell Tuesday the same three things.
5. Say "done".

Classes (Tuesday's): `ok` = `ok`, no warning; `warn` = a certificate warning; `fail` = not found or no page.

## HOLDS
**Yours:** `<lane>/**`; `<B>/2026-12-08_B2809_X351_*` except the ANSWER; one azbridge. **Not yours:** az, the server, the printer, other lanes, refs. Cost about A$0.02 an hour (RELAYED X315). Never delete (quarantine); no `cd`; absolute single-quoted paths; no sudo; never open `3_Access_Keys/` or `4_Credentials/` files; **no forwarder left running at any STOP or BLOCKED**; no commit, no push; no history.md entry, STATUS only; STATUS written whole to a temp file, then `os.replace`d; no person's name in your files. Context about 70%: DOWN, STOP.

## REFUSE AT ONCE (before `<lane>` exists; last line `STOPPED: NEEDS TUESDAY <which>`)
- `/usr/bin/grep -c -E '_''_''_''_'` over this kit is not 0, or its last line does not begin `READ-WHOLE-BY-TUESDAY: DONE`.
- A sha256 of `watch_x315.py`, `<AZB>` or `<ROOT>` is not S2's; `<lane>` or a STATUS of yours exists.
- An azbridge runs (the pgrep prints a line; control `/usr/bin/pgrep -fl zsh` rc 0), or `lsof -nP -iTCP:443 -sTCP:LISTEN` prints a line.
- `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` shows a pane holding `OXPd2` other than yours.
- The time is past S4's latest start.

## Stamp
- (S1) STAMP: STAMPED 14:14:32 AEDT 2026-12-08 by Tuesday s482. Read whole with the Read tool. Authority: Kam's 14:06:28 note on card datasec-oxpd-qr-carries-signin-1208 ('I can test anything you need now'; the card ruled a by Tuesday on it) and the 2026-11-27 azbridge stand-in ruling (the relay recipe is X332's, unchanged). Weekly gauge 97% (usage feed): this launch is inside Kam's 14:02 ruling 'Use the rest on OXPd only'.
- (S2) TOOLS-SHA (the tool, `<AZB>`, `<ROOT>`): watch_x315.py 8a3a1346cf15fb6291a663e2f3e11ef31fc6e590f02c8530a2dddc01f7f1964a; azbridge be57da394470e3a0038bdadd15fe4fa5220a8bd6084797e9f1cc749b74cde6cb; root.crt 650c9e060a5d6d9e8d985531c598ae39bd537ae170c150bff88da13ca43b177c
- (S3) PANES: none live at the stamp (tuesday only). Any OXPd2 pane other than yours: REFUSE.
- (S4) LATEST START AND HARD STOP (AEDT 2026-12-08): latest start 14:44; hard stop 15:29.
- (S5) MODEL: claude-opus-5-5, level opus.

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X351 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2809_SEAT-X351_oxpd2-phone-reach-window.md'"`

READ-WHOLE-BY-TUESDAY: DONE 14:14:32 AEDT 2026-12-08 Tuesday s482
