From Tuesday, Datasec / OXPd_2. **Your STATUS file is the channel** (no mail, no board). A question: last line `STOPPED: NEEDS TUESDAY <one question>`; for the product owner: a line `NEEDS KAM: <one sentence>`; you never message him. Your files and labels carry `X413`, `x413` or `b2951a`.

Marks MEASURED (drafter B2951, 05:32-05:40 AEDT Thu 2026-12-10), DERIVED, RELAYED, PREDICTED. The drafter ran no azbridge, curl, az or server connection.

# BRIEF B2951A | SEAT-X413: OXPd, THE FORWARDER WINDOW FOR THE PRODUCT OWNER'S PASSKEY TEST

**Outcome.** The lab path open from START to END (S4); he signs in on his phone with a passkey through the phone sign-in by link; you record the forwarder's evidence beside his words, close, and prove 443 closed. **No printer action by you**, no az, no passkey, no tenant change; 0 writes outside `<lane>` and your STATUS.

## WHY (RELAYED unless marked)
- The test server `oxpd2-mock-vm-server` runs `datasec-suite-server:da93e8ed1006` (main da93e8ed, PRs 274/276/277 in it) since 21:40 AEDT 2026-12-09: X408 READY, `<B>/2026-12-09_B2931A_X408_STATUS.md`. Main by GET at 05:32 is still da93e8ed (MEASURED).
- The phone reaches the server only through this Mac: the name is a public `A 192.168.20.220` (this Mac, wired en0), and azbridge `-L 0.0.0.0:443` forwards to the relay (X351 recipe, `<B>/2026-12-08_B2809_X351_BRIEF.md`).
- X351 (12-08) ended `wifi none | mobile none`: the path worked from this Mac (health http 200, verify 0) but **no phone step was ever run** (ANSWER-1 NO SHOW; watcher END conn 0). Phone reach is still UNMEASURED.
- **What you cannot see (MEASURED at da93e8ed, lane clone of X408):** `ServerHost.cs:78` sets `Microsoft.AspNetCore.Hosting.Diagnostics` to `LogLevel.None` (no request lines); `Oxpd1/PhoneLinkRoutes.cs:40` says no link, key, state or code reaches a log line; `ILogger` count 0 in `PhoneLinkRoutes.cs`, `PanelPhoneSignIn.cs`, `PanelSignIn.cs`. TLS ends on the server, so azbridge sees bytes, not paths. So the entry POST, `/p/` GET, POST 302 and callback 200 are **not observable** by any agent: you record connections and their clocks only; the pass is his screen (the number page), never yours to judge.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2951a-x413` (absent, MEASURED); `<B>` = `<project>/1_Project_Definition/Briefs`. STATUS `<B>/2026-12-10_B2951A_X413_STATUS.md`; Tuesday's `<B>/2026-12-10_B2951A_X413_ANSWER-1.md` (lines `S<n> <HH:MM> <his words>`; last line `DONE`, `CLOSE` or `NO SHOW`). `<AZB>` = `<project>/.tools/b2343-x145/azbridge-0.16.1-osx-arm64/azbridge`; `<ROOT>` = `<project>/.tools/ca-ceremony-20261201/public/root.crt`; `<W>` = `<project>/.tools/b2729b-x315/tools/watch_x315.py`. sha256 in S2. Launch name `Datasec/OXPd2-X413`.
**Read whole, nothing more:** this kit; `<project>/CLAUDE.md`; `<W>` lines 1-20.

## THE AZBRIDGE RECIPE (X351's, unchanged; `-L` only)
Labels `azb-1` (window), `azb-2` (spare, once, on `GONE L` only). Per label: `<lane>/home/<label>`, `<lane>/tmp/<label>/`, `<lane>/tmp/<label>/azure-config-none`, NEW under `umask 077`, mode 700; `<lane>/azb-env-<label>.sh` (mode 600), ten `export` lines exactly as X351's kit (HOME, TMPDIR, `PATH=/usr/bin:/bin`, `LANG=C`, DOTNET_BUNDLE_EXTRACT_BASE_DIR, `DOTNET_CLI_TELEMETRY_OPTOUT=1`, AZURE_CONFIG_DIR, `AZURE_TENANT_ID=ec01829b-fdcb-4503-9834-eb2ffbd99169`, `AZURE_CLIENT_ID=81d0ea73-bc01-446d-9520-452798225adc`, `AZURE_CLIENT_CERTIFICATE_PATH=<project>/3_Access_Keys/oxpd2-lab-connector-x145.pem`, a path, never opened).
**GUARD (a STOP):** `ifconfig | /usr/bin/grep -c 'inet '` prints `2`: `127.0.0.1` and `192.168.20.220`; else `STOPPED: NEEDS TUESDAY another IPv4 interface is up: <address>`.
**UP:** ONE background call, output `<lane>/logs/<label>.azb.out`: `/bin/sh -c 'umask 077; . "<lane>/azb-env-<label>.sh"; exec "<AZB>" -e sb://oxpd2-mock-relay.servicebus.windows.net/ -L 0.0.0.0:443:lab-to-server -o LogLevel:INFO'`. Pid by `/usr/bin/pgrep -fl '^/Volumes/[^ ]*/azbridge -e '` (ONE line) into `<lane>/pid-<label>.txt`. Within 60 s: `lsof -nP -iTCP:443 -sTCP:LISTEN` shows ONE line of that pid; the log holds `LocalForwardListenerStart` and no `Exception`; else DOWN and `STOPPED: NEEDS TUESDAY azbridge did not start: <line>`. Each closed connection writes a `LocalForwardBridgeConnectionFailed ... TaskCanceledException` line: count it, not a failure (RELAYED X351).
**DOWN (every exit path):** `kill -INT <pid>` (never `-9` first); `ps -p <pid>` rc 1; `lsof -nP -iTCP:443 -sTCP:LISTEN` prints nothing; the pgrep prints nothing. Then `find '<lane>/tmp/<label>' '<lane>/home/<label>' -name '*.keychain'`, each MOVED by `mv -n` (never opened) into `<lane>/_quarantine/keychains/<label>/` (mode 700); the same `find` prints 0 after. Not ended in 30 s: `STOPPED: NEEDS TUESDAY azbridge <pid> did not stop`.

## THE WORK
0. REFUSE AT ONCE first. STATUS first line `PROGRESS B2951A-X413: PENDING`; `cp -n` this kit to `<B>/2026-12-10_B2951A_X413_BRIEF.md`, `cmp`. After each step the last line is `WORKING: <date> <step>` (`date` in the same command).
1. **PRIOR WORK.** `/usr/bin/grep -c -i -F` of `X413` and of `B2951` over `<project>/5_Project_History/history.md`, `<project>/BACKLOG.md`, `<project>/1_Project_Definition/CLARIFICATIONS.md` (control `OXPd`, at least 1 each).
2. **THE TOOL.** `umask 077`; `mkdir` `<lane>` with `tools logs home tmp _quarantine/keychains`; `cp -n` `<W>` into `<lane>/tools/`, sha256 = S2; `python3 -I -B '<lane>/tools/watch_x315.py' --selftest` with `TMPDIR` in your scratchpad.
3. **WAIT FOR START.** Before S4's START: ONE background `sleep <seconds to START>; date`; nothing else runs.
4. **OPEN at START.** GUARD; the RECIPE UP as `azb-1`. Health: `/usr/bin/curl -sS --max-time 20 --cacert '<ROOT>' -o '<lane>/logs/health-1.body' -w 'http %{http_code} | verify %{ssl_verify_result} | remote %{remote_ip}:%{remote_port}\n' 'https://printsuite.mock.datasec-rd.com/health'` (PREDICTED `http 200 | verify 0 | remote 192.168.20.220:443`, body `ok`; RELAYED X351). Else DOWN, `STOPPED: NEEDS TUESDAY health failed: <line>`. Then ONE background `python3 -I -B '<lane>/tools/watch_x315.py' <pid> '<lane>/logs/azb-1.azb.out' 0 - <END as HH:MM> '<lane>/logs/watch.txt'`. Then the line `NEEDS KAM: PATH OPEN X413 until <END>: please follow the passkey step sheet.` Then NO connection of yours to the server.
5. **WATCH.** Every 3 minutes (ONE background `sleep 180; date`): ANSWER-1 and new `watch.txt` lines; `/usr/sbin/lsof -nP -a -p <pid> -iTCP -sTCP:ESTABLISHED` (peer addresses: `192.168.8.157` is the printer; any other peer, not `127.0.0.1`, is recorded as `other peer <address>`); one STATUS row. `GONE L`: `azb-2` once. **CLOSE** at the first of: ANSWER-1 last line `DONE`, `CLOSE` or `NO SHOW`; S4's END; S5's hard stop: DOWN, keychains moved, then `lsof -nP -iTCP:443 -sTCP:LISTEN` once more (prints nothing = 443 closed).
6. **THE READING.** One row per S line: his words (RELAYED), the `L conn` and `printer sockets` lines and other peers within 120 s before it (MEASURED). You never judge his screen and never call a hop passed.
7. **STATUS:** one section per step, then DEVIATIONS | NOT RUN | FOR TUESDAY. **LAST LINE EXACTLY one of:** `READY B2951A-X413: number <seen|not seen|none> | L conn <n> | other peers <n> | forwarders stopped, 443 closed` (`seen` only if an S line says the number page showed; none given = `none`) | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>`.

## HOLDS
**Yours:** `<lane>/**`; `<B>/2026-12-10_B2951A_X413_*` except the ANSWER; one azbridge. **Not yours:** az and every Azure read (none in this kit: the server writes no request lines, WHY), the server, the printer and its settings, the tenant, any passkey or account, other lanes, refs. Cost about A$0.02 an hour (RELAYED X351). Never delete (quarantine); no `cd`; absolute single-quoted paths; no sudo; never open `3_Access_Keys/` or `4_Credentials/` files; **no forwarder left running at any STOP or BLOCKED**; no commit, push, history.md entry; STATUS written whole to a temp file, then `os.replace`d; no person's name in your files. Context about 70%: DOWN, STOP.

## REFUSE AT ONCE (before `<lane>` exists; last line `STOPPED: NEEDS TUESDAY <which>`)
- `/usr/bin/grep -c -E '_''_''_''_'` over this kit is not 0, or its last line does not begin `READ-WHOLE-BY-TUESDAY: DONE`.
- A sha256 of `<W>`, `<AZB>` or `<ROOT>` is not S2's; `<lane>` or a STATUS of yours exists.
- An azbridge runs (the pgrep prints a line; control `/usr/bin/pgrep -fl zsh` rc 0), or `lsof -nP -iTCP:443 -sTCP:LISTEN` prints a line.
- `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` shows a pane S3 does not allow.
- The time is past S5's latest launch.

## Questions (each has a default; Tuesday's answers in S6)
- **Q-1 Certificate on the phone:** (a) he taps through Safari's warning; (b) the private root is installed on his phone first. Default (a): no setup; if the phone ends on "not finished" after Microsoft, (b) is the retry (B2939: whether Safari keeps the `__Host-` cookie after a tap-through is UNMEASURED).
- **Q-2 Azure reads:** (a) none; (b) one container log read after CLOSE. Default (a): the hops write no log lines (WHY).
- **Q-3 Close on his word:** (a) CLOSE as soon as ANSWER-1 ends `DONE` or `CLOSE`; (b) hold to END. Default (a).

## Stamp
- (S1) STAMP (time, by, what was read whole): STAMPED 05:36 AEDT Thu 2026-12-10 by Tuesday s522; this kit read whole with the Read tool (59 lines) and drafter report B2951 read whole (74 lines). No correction to the frozen text. The window times are the DEFAULT of Kam's open card datasec-oxpd-passkey-test-time-1210 (option a, 09:00-10:00, not yet ruled at this stamp); if he rules another hour, Tuesday writes ANSWER-1 with the single line CLOSE before START and stamps a new kit.
- (S2) TOOLS-SHA (`<W>`, `<AZB>`, `<ROOT>`; drafter's MEASURED 05:32: 8a3a1346cf15..., be57da394470..., 650c9e060a5d...): printed by shasum -a 256 at 05:36:15, all equal the drafter's: <W> watch_x315.py 8a3a1346cf15fb6291a663e2f3e11ef31fc6e590f02c8530a2dddc01f7f1964a; <AZB> azbridge be57da394470e3a0038bdadd15fe4fa5220a8bd6084797e9f1cc749b74cde6cb; <ROOT> root.crt 650c9e060a5d6d9e8d985531c598ae39bd537ae170c150bff88da13ca43b177c.
- (S3) PANES (allowed beside you): At 05:36:15 (tmux list-panes -a): %0 tuesday, %1519 and %1520 with no name. Allowed beside you: Tuesday's pane, panes with no cockpit name, and Datasec/OXPd2-X414 (a tenant sign-in-methods seat: Graph only, no forwarder, no 443, no server, no printer). Refuse any other OXPd or OXPd2 pane that runs azbridge or touches 443.
- (S4) WINDOW START and END (AEDT Thu 2026-12-10; default START 09:00, END 10:00): START 09:00 END 10:00 (AEDT Thu 2026-12-10)
- (S5) LATEST LAUNCH and HARD STOP (default latest launch = START; hard stop = END + 15 min): LATEST LAUNCH 09:00 AEDT Thu 2026-12-10; HARD STOP 10:15 AEDT Thu 2026-12-10. Before START, besides the one background sleep: if ANSWER-1 exists and its last line is CLOSE, end at once with STOPPED: NEEDS TUESDAY closed before START (no forwarder was opened).
- (S6) Q-ANSWERS (Q-1 to Q-3, who decided): Q-1 (a) he taps through, (b) only as the retry and only on his word; Q-2 (a) no Azure read; Q-3 (a) close at DONE or CLOSE. All three are Tuesday's rulings (the drafter's defaults), not Kam's.
- (S7) MODEL: claude-opus-5-5, level opus.

READ-WHOLE-BY-TUESDAY: DONE 05:36 by Tuesday s522 (kit and report B2951 whole; tool shas, panes, azbridge and 443 checks printed; who-decided: the window is the card's default, the Q-answers are Tuesday's)
