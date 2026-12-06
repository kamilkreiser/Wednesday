From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail, nothing on the board: Tuesday posts). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Anything the product owner must do is a line `NEEDS KAM: <one sentence>`; Tuesday talks to him; you never message him.** Other seats share this machine: a STATUS, lane or `owner.txt` naming another B-number or seat is not yours; read it as a claim only. Every file, folder and label of yours carries `X315`, `x315` or `b2729b`.

Marks: **MEASURED** = the drafter printed it (sidecar `.measured`; scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s460/d2729b`); **DERIVED** = source text or arithmetic; **RELAYED** = read in a record; **UNMEASURED** = nobody has; **PREDICTED** = expected of your run; **NEVER RUN** = the four tools against the server or the printer (only their selftests and mutants ran). A FAIL you can trace to this kit's wording or a tool is `STOPPED: NEEDS TUESDAY`, never yours to amend. Drafted 2026-12-07 by a read-only drafter (Opus) for Tuesday s460 (commission B2729, lane B). The drafter made no call to the server or the printer and started no forwarder.

# BRIEF B2729B | SEAT-X315: OXPd, THE PRINTER PATH FOR THE PRODUCT OWNER'S RETEST HOUR AT THE M577

**Outcome.** At the hour in S7 the M577 can reach the test server. Before it, you have read the button on the printer and dry-run the step sheet by its own steps. After the window the path is closed. **No device write, no az, no deploy, no repository write, no new secret or resource.** The button is already on the printer (seat X308, 2026-12-06): you check it. If the check fails you stop and ask; you never register it again.

**Why this form.** On 2026-12-06 the product owner walked to the printer on a sheet whose step led to a button that could not work, because the dry run had called a different route. So the probe below walks the sheet: the button's own POST, the link that answer gives, and the way back.

## PLACES
- `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2729b-x315` (absent at drafting, MEASURED); `<B>` = `<project>/1_Project_Definition/Briefs`. STATUS `<B>/2026-12-07_B2729B_X315_STATUS.md`. Tuesday's answers: `<B>/2026-12-07_B2729B_X315_ANSWER-1.md` (a changed hour, or `START NOW`) and `..._ANSWER-2.md` (his words and times; `DONE`).
- `<key>` = `<project>/3_Access_Keys/oxpd2-m577-panel-key.txt`, sha256 of its content begins `d648997455ec` (RELAYED X308). `<info>` = `<project>/.tools/b2044/logs/r03b-device-info-2004.out` (present, MEASURED). Both are opened only by the tools.
- `<AZB>` = `<project>/.tools/b2343-x145/azbridge-0.16.1-osx-arm64/azbridge`, sha256 `be57da394470e3a0038bdadd15fe4fa5220a8bd6084797e9f1cc749b74cde6cb`; `<ROOT>` = `<project>/.tools/ca-ceremony-20261201/public/root.crt`, sha256 `650c9e060a5d6d9e8d985531c598ae39bd537ae170c150bff88da13ca43b177c`; the lab certificate `<project>/3_Access_Keys/oxpd2-lab-connector-x145.pem`, by `test -e` only (present, MEASURED).
- The name `printsuite.mock.datasec-rd.com` resolves to this Mac, 192.168.20.220; this Mac has two IPv4 addresses, 127.0.0.1 and 192.168.20.220; nothing listens on 443 (MEASURED 07:47:43).
- The button: id `864b6ab7-1af2-4d02-9a90-3b940086c7d1`, title Datasec, target `https://printsuite.mock.datasec-rd.com/panel/entry` (RELAYED X308).
- **RECIPE** = lines 23 to 27 of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2697A_SEAT-X297_oxpd2-printer-path-session.md`, with your `<lane>`. It ran in seats X297 and X308.

## FOUR CHANGES TO THE RECIPE
1. **Labels:** `azb-1` (the first proof), `azb-2` (the session, when the first was closed), `azb-r` (the second forwarder), `azb-3` (only for a path lost in the window, Step 7). Each label is used once.
2. **The pid:** use `/usr/bin/pgrep -fl '^/Volumes/[^ ]*/azbridge -e '` instead of the RECIPE's pattern, which also matched the shell that starts the program (X308 D1). One line per running forwarder (MEASURED on a stand-in process).
3. **`azb-r`** is the RECIPE with `-R lab-to-site:192.168.8.157:7627` in place of `-L 0.0.0.0:443:lab-to-server` (the form seat X233 ran, RELAYED). It opens no local port. It is up when, within 60 s, its log has a `RemoteForwardBridgeOnline` line naming `lab-to-site`. It lets the server reach the printer, which the sign-out call needs. Tuesday s455 allowed it for this hour under the product owner's printer and test environment grants. It never runs outside the window.
4. **DOWN with two forwarders:** stop each by its own pid, `azb-r` first. The "prints nothing" checks of `pgrep` and of port 443 come after the last one has ended.

## THE TOOLS (`<d>/seat-tools/`)
| File | sha256 | Selftest last line (MEASURED) |
|---|---|---|
| `m577_x315.py` | `0193104880737f265a7bbcf22f12a905ddacfd6497427537e6052871d76f79c2` | `SELFTEST: 15 of 15 PASS` |
| `probe_x315.py` | `8b1ef1a4791a3935697024b4716ac47653a32611e9da5bae0ec91064a5506153` | `SELFTEST: 15 of 15 PASS` |
| `watch_x315.py` | `8a3a1346cf15fb6291a663e2f3e11ef31fc6e590f02c8530a2dddc01f7f1964a` | begins `SELFTEST: PASS` |
| `envsecret.py`, from `<project>/.tools/b2717b-x308/gate/` | `53174619f8067d8230939585629df639d5c297e244941948969f78c3812b9de5` | `--shape`: `envsecret: SHAPE OK (no value printed)` (RELAYED X308) |

20 mutants of the drafter's four tools were killed, 0 survived (MEASURED; the fourth, `texts_x315.py`, is Tuesday's at the stamp). **Read whole, and nothing more:** this kit, `<project>/CLAUDE.md`, the RECIPE's five lines, the four tools, `expect.json`, and S2's READY line.
- **`m577_x315.py`** only reads. `button` sends one GetTopLevelButtonRecords and compares the id, title, target and whole post string, key included, without printing it. `timeout` reads the printer's idle time from its admin page, and signs in there once only if the page asks for it. Both check the printer's certificate against the pin before sending anything. The admin password is read by name inside `envsecret.py`: `OXPD_M577_ADMIN_PASSWORD`.
- **`probe_x315.py`** is the dry run (THE DRY RUN below).
- **`watch_x315.py`** reads the two forwarder logs and `lsof` every 5 seconds. On 2026-12-06 the printer's connections lived 107 s and 3-minute reads missed them (RELAYED X297).

## THE DRY RUN (what `probe_x315.py` does for each step of the sheet)
| Sheet | Probe | Must be |
|---|---|---|
| Before step 2 | S1, S2 | the name is this Mac; the certificate verifies against `<ROOT>` |
| Step 2, the press | S3: POST `/panel/entry` with an empty token, the printer's serial and the key | `302` to the tenant's Microsoft address, one `__Host-dssignin` cookie |
| Step 3, Microsoft's page | S4: GET of the link S3 returned, unchanged | `200`, no AADSTS code |
| Step 3, the way back | R1: GET of the return address S3 named, with S3's cookie, as after Cancel | `403` and the page that says how to sign in |
| Step 2, "How to sign in" | E1: GET `/panel/entry` | `200`, that title and its texts, no link, no form |
| Step 2, "Something went wrong" | N1: the press without the key (the control) | `400`, the four lines, no link, no form, no cookie |

The texts come from `expect.json`, taken from the landed code at S2, and the same file filled the sheet.

**THE GAPS (copy into STATUS unchanged).** What the printer sends, or does, that the probe does not:
1. **The token with nobody signed in.** The probe sends it empty, HP's written rule. The M577's own value is UNMEASURED. Any other value gets `403` and the page that says how to sign in.
2. **The serial.** The probe sends the one the printer's own information answer holds. That the button's macro gives the same text is UNMEASURED.
3. **`OXPd.UIContextId`.** The probe sends a made-up value of 32 characters on a press and none on a GET. The printer sends its own; on which requests is UNMEASURED. The sign-out call needs it.
4. **Browser headers.** The probe sends no User-Agent, Accept, Accept-Language or Accept-Encoding. The M577's are UNMEASURED.
5. **The browser itself.** Following the `302`, drawing Microsoft's page, keeping the cookie on the way back, and loading the style sheet and script.
6. **An account.** The sign-in, a return with a code, the apps list, OneDrive (step 4) and all of Part B. No seat uses an account.

## THE TIME-OUT READS (sheet Part B; design B2721E)
- **A, the printer's setting:** `m577_x315.py timeout` in Step 3. It was 60 seconds on 2026-11-24, range 10 to 300 (MEASURED in the saved page).
- **B, his timings of sheet steps 6 and 7:** within 5 s of A means the printer's own timer ended the screen.
- **C, the sign-out call (sheet step 10):** a new `R ended` line in the watch file near his time means the call reached the printer. The log has a line only when such a connection ENDS (MEASURED in X233's log).
- **C's result on the M577 is UNMEASURED.** Until seat X316 the server sent this call in WS-Addressing 2005/08, the version the M577 answered with an empty HTTP 400 on another call; it answered 2004/08 with 200 (RELAYED, the project's history.md line 448). The server in S2 carries X316's change, so the call now goes out in 2004/08 (RELAYED, kit B2730C). Whether the M577 accepts the sign-out call itself is what this step finds out. If it does not, the home screen returns only by the idle timer. Record it; fix nothing.

| `R ended` near his time | Home screen at once | Reading |
|---|---|---|
| yes | yes | the sign-out call works |
| yes | no | it reached the printer, which refused it or did nothing |
| no | no | the call never arrived: no `OXPd.UIContextId`, or no path |

## THE WORK
0. **Step 0.** REFUSE AT ONCE first. STATUS's FIRST line is `PROGRESS B2729B-X315: PENDING`, within 5 minutes. `cp -n` this kit to `<B>/2026-12-07_B2729B_X315_BRIEF.md`, `cmp`, sha256. After each step the LAST line is a `WORKING:` line whose clock comes from `date` in the same command.
1. **PRIOR WORK.** `/usr/bin/grep -c -i -F` of `B2729` and `X315` over `<project>/5_Project_History/history.md`, `<project>/BACKLOG.md` and `<project>/1_Project_Definition/CLARIFICATIONS.md` (0 each at drafting, MEASURED; control `OXPd` at least 1 each). Read every hit. A record that the product owner's sign-in at the M577 already worked is a STOP.
2. **THE TOOLS.** `umask 077`; `mkdir` `<lane>` with `tools logs home tmp _quarantine/keychains`. `cp -n` the four files of the table and S8's `expect.json` into `<lane>/tools/`; compare every sha256. Run the three selftests with `TMPDIR='<lane>/tmp'`, and `envsecret.py --shape`.
3. **THE PRINTER, two reads.** `python3 -I -B '<lane>/tools/m577_x315.py' button '<key>' 864b6ab7-1af2-4d02-9a90-3b940086c7d1`, last line `BUTTON: PASS`. Anything else: `STOPPED: NEEDS TUESDAY button check failed: <its line>`; no second read, no write. Then `python3 -I -B '<lane>/tools/m577_x315.py' timeout`, PREDICTED `TIMEOUT: 60 seconds | signed in no`. Another number or a FAIL is recorded and is not a STOP. Never run it twice: failed sign-ins can lock the account.
4. **FIRST PROOF.** The RECIPE up with `azb-1`. Then
   `/usr/bin/curl -sS --max-time 20 --cacert '<ROOT>' -o '<lane>/logs/health-1.body' -w 'http %{http_code} | verify %{ssl_verify_result} | remote %{remote_ip}:%{remote_port}\n' 'https://printsuite.mock.datasec-rd.com/health'`
   (PREDICTED `http 200 | verify 0 | remote 192.168.20.220:443`, body `ok`), then
   `python3 -I -B '<lane>/tools/probe_x315.py' '<ROOT>' '<key>' '<info>' '<lane>/tools/expect.json'`, last line `PROBE3: PASS`. All its lines go into STATUS. A FAIL: DOWN, then `STOPPED: NEEDS TUESDAY dry run failed: <the FAIL line and the line before it>`.
5. **THE HOUR** (`<H>` = S7, or ANSWER-1's hour if that file exists).
   - **More than 20 minutes to `<H>`:** DOWN; write `WORKING: <date> HOLD X315: dry run passed, path closed, waiting for the hour`. Re-read ANSWER-1 every 5 minutes (ONE background `sleep 300; date` per wait). At `<H>` minus 12 minutes, or at `START NOW`: the RECIPE up with `azb-2`, then Step 4's curl and probe again (`health-2.body`).
   - **20 minutes or less:** keep `azb-1` up as the session's forwarder; no second probe.
6. **OPEN.** `azb-r` up (change 3). If it does not come up: its DOWN, the line `FOR TUESDAY NOW: the sign-out path is down; sheet steps 8 to 10 prove nothing`, and go on. Start ONE background call `python3 -I -B '<lane>/tools/watch_x315.py' <pid L> '<log L>' <pid R or 0> '<log R or ->' <window end HH:MM> '<lane>/logs/watch.txt'`. Its first line is the base count, so every later connection is the printer's. Write `NEEDS KAM: PATH OPEN X315 until <window end>: please follow the step sheet at the M577.` This is about 10 minutes before `<H>`. **The window runs from here, so an early press counts.** On 2026-12-06 he began 6 minutes early (RELAYED). From here you make NO connection to the server or the printer.
7. **WATCH.** Every 3 minutes (ONE background `sleep 180; date` per wait): re-read ANSWER-2 and the new lines of `watch.txt`, and add one row to STATUS. A `GONE L` line: write `FOR TUESDAY NOW: the printer path is down`, bring it up ONCE more with label `azb-3`, no probe, and start the watch again into `watch-2.txt`. A second loss: CLOSE.
8. **CLOSE** at `DONE` in ANSWER-2, at the window's end, or at S6 minus 15 minutes, whichever is first. DOWN for every forwarder (change 4), keychains moved and counted, the last line of `watch.txt` into STATUS (if the watch still runs, it ends by itself within 5 seconds of the last forwarder). The button stays.
9. **THE READING.** One row per sheet step he reported: his time and words (RELAYED from ANSWER-2), the connections within 60 s before it, and what that supports. Then reads A, B and C. A step he did not report is `NOT REPORTED`. You never judge his screen.
10. **CONTEXT BAND.** At about 70% start no new step. At about 75%: if the window is open, stay to its close; otherwise DOWN. Then write `<B>/2026-12-07_B2729B_X315_HANDOVER.md` (done / in hand / next / forwarders and pids / keychains).
11. **STATUS sections:** Step 0 | Q AS STAMPED | PRIOR WORK | THE TOOLS | BUTTON | TIME-OUT SETTING | FIRST PROOF | THE GAPS | HOUR | SECOND PROOF | OPEN | WATCH | CLOSE AND KEYCHAINS | THE READING | RESOURCES AND COST | BOARD LINES | NEEDS KAM | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY. **LAST LINE on finish is EXACTLY one of:** `READY B2729B-X315: button PASS | time-out <n> s | dry PROBE3 PASS x<1 or 2> | window <start>-<end> | conn <n> | sign-out calls ended <n> | forwarders stopped, 443 closed | keychains <n> moved | 0 device writes` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2729B-X315: next <step> | done <steps>`.

## HOW SHORT THE NOTICE CAN BE
**Launch at least 25 minutes before the hour.** X308 went from its first clock to a passed dry run in 5 min 38 s (15:11:43 to 15:17:21, lab build and two printer writes included). Its second opening took about 1 minute (first read 17:09:50, dry run passed 17:10:42). So: about 5 minutes for the launch and reading (ESTIMATE), 6 for Steps 0 to 4, 10 of open path before the hour, 4 spare. With 45 minutes or more, a failed dry run can still be looked at before he is told to walk.

## CHAIN INPUTS
Step 2: the tools (present, MEASURED), `expect.json` (Tuesday, at the stamp). 3: the tools (2), `<key>`, the printer on the LAN. 4: `<AZB>`, `<ROOT>`, the lab certificate, `<info>` (present), the server at S2 (seat X314). 5: the proof (4), ANSWER-1 if any. 6: the forwarder (4 or 5). 7 to 9: `watch.txt` (6), ANSWER-2 (Tuesday). No step needs a file a later step makes.

## PARTITION AND COST
**Yours:** `<lane>/**`; `<B>/2026-12-07_B2729B_X315_*` except the ANSWERs; two reads of the M577; the forwarders named above on this Mac. **Not yours:** every Azure call, the server, seat X314's lane, X308's lane (you copy one file from it), every repository ref, every printer setting. No other seat may run azbridge or touch the M577 while you run. Cost: the second forwarder is a Relay listener at about A$0.02 an hour (RELAYED X233); nothing new is created.

## STANDING LINES AND HOLDS
PRIOR-WORK CHECK (a READY without `## PRIOR WORK` is returned). No message to any human, no board, no mail, no Jira. Never skip a failure. **Never delete:** move to `<lane>/_quarantine/`. No `cd`; absolute single-quoted paths; one plain command per call; counts by `/usr/bin/grep -i` with a positive control; every clock by `date` in the command that writes it. No sudo; no change to this Mac's firewall, routes, DNS or keychains. Never open, print, copy or list a file under `<project>/3_Access_Keys/`, `<project>/4_Credentials/` or Tuesday's `4_Credentials/` except through the tools. Never print the key, the serial, a token, code, cookie, query or body. **No forwarder is left running at a STOP, a BLOCKED, a HANDOVER or the hard stop.** This is the test environment only: not production, no customer, nothing HP-facing. No commit, no push. **No history.md entry, even at wrap: STATUS only.** STATUS and a HANDOVER are built and encoded whole, written to a temp file beside the target, then `os.replace`d. No person's name in any file of yours.

## REFUSE AT ONCE (before `<lane>` exists; last line `STOPPED: NEEDS TUESDAY <which>`)
Refuse when ANY of these is true. On a correctly stamped kit and a ready server none is.
- `/usr/bin/grep -c -E '_''_''_''_'` over this kit prints a number other than 0, or its last line does not begin `READ-WHOLE-BY-TUESDAY: DONE`.
- **Seat X314 is not READY:** the last non-empty line of the STATUS file S2 names does not begin `READY B2730A-X314:`, or that line does not hold the first 12 characters of S2's sha.
- The sha256 of a tool, of `expect.json`, of `<AZB>` or of `<ROOT>` is not the one in THE TOOLS, S8 or PLACES.
- `"source"` in `expect.json` is not S2's sha.
- `<lane>` or a STATUS of yours exists and no HANDOVER of yours names it.
- An azbridge is running (change 2's `pgrep` prints a line; control `/usr/bin/pgrep -fl zsh` rc 0), or anything LISTENS on 443.
- `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` shows a pane whose name holds `OXPd2` that is neither yours nor allowed by S4.
- The time is past S6's latest start.

## Questions with defaults
- **Q-1 (STOP-class: S3 must answer it): the second forwarder opens with the window** and closes with it (default). The design opened it only before the sign-out step, on a "go" he would have waited for at the printer. Until that step the server makes no call to the printer on the sheet's path (DERIVED: its other caller is a scan, which the sheet does not start). Alternative: the design's way, with a 3-minute wait for him.
- **Q-2: sheet steps 8 to 10 stay, although the sign-out call has never been measured on the M577** (default). They cost about 3 minutes and one more sign-in, and the sheet tells him so. Alternative: end the sheet at step 7 and do not open `azb-r`.
- **Q-3: the printer's own Sign In ("Datasec X233 agent") is left off this sheet** (default). Its last press, on 2026-12-04, showed a blank page (RELAYED C-262), and no probe can send the printer's first call to that agent, so it would repeat the fault named at the top. Alternative: offer it last, marked as not checked.
- **Q-4: the window is at most 45 minutes from the hour** (default, as in X308).

## Stamp
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole; grant rows re-printed): STAMPED 09:50 AEDT 2026-12-07 by Tuesday s464. Read whole by s464: this kit, its drafter report, the step sheet template, the RECIPE's five lines. Grants: EXPIRING-GRANTS line 10 (OXPd EMULATED CLIENT ENVIRONMENT, the product owner on the live board 2026-12-03 15:59:23: "you have the authority to spin up any resource necessary for OXPd development and testing in an emulated client environment"), line 17 (the mock environment, azbridge as the stand-in connector, up to A$120 a month) and line 19 (the M577 is ours for the project, 2026-11-27 17:54:13). This kit creates no new resource.
- (S2) SERVER (the sha40 the server runs; X314's STATUS path, by default `<B>/2026-12-07_B2730A_X314_STATUS.md`; its READY line quoted): `c3f26116536ebd5d8694cb851a4b4812f2336fe1` (main after pull requests 219, 220 and 221). X314's STATUS: `<B>/2026-12-07_B2730A_X314_STATUS.md`. Its READY line, pasted by program: `READY B2730A-X314: server datasec-suite-server:c3f26116536e | settings kept | health ok | listener 1 | store 3 kept | start page new | sign-in-again page new | signin 302 to login.microsoftonline.com | 3 writes A$0.01 new`
- (S3) Q-ANSWERS (Q-1 in words; Q-2 to Q-4): Q-1: YES, the second forwarder `azb-r` opens with the window and closes with it. Q-2: default, sheet steps 8 to 10 stay. Q-3: default, the printer's own Sign In is left off this sheet. Q-4: default, the window is at most 45 minutes from the hour.
- (S4) PANES (live OXPd2 panes allowed beside; no azbridge; 443 free): none allowed beside you. Tuesday opens no other OXPd2 pane, and no other azbridge, while you run.
- (S5) MODEL (`claude-opus-5-5`, `models_latest.json` line 17; `<project>/CLAUDE.md` model rule; level opus): `claude-opus-5-5`, models_latest.json line 17; `<project>/CLAUDE.md` line 7; level opus.
- (S6) LATEST START (the hour minus 25 minutes) AND HARD STOP (absolute, at least 15 minutes after the window's end): latest start 09:55 AEDT; HARD STOP 11:20 AEDT, both 2026-12-07.
- (S7) DATE, HOUR AND WINDOW END (AEDT, HH:MM; the product owner's words naming the hour, quoted): Monday 2026-12-07; THE HOUR 10:20 AEDT; WINDOW END 11:05 AEDT. The product owner on the live board at 09:49:28: "I am ready to retest", and at 09:49 he chose the retest card's option a (today, at an hour named). 10:20 is Tuesday's choice, the earliest the 25-minute minimum allows; he has been told 10:20 on the board.
- (S8) `expect.json` (its path and sha256); THE TOOLS, `<AZB>` and `<ROOT>` re-hashed 6 of 6: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s460/d2729b/expect.json`, sha256 `b649bb0699c76adccffa0698f95659d4822ca26ac7667a7041cbddd73960ec50`, `"source"` = S2's sha. Re-hashed by Tuesday s464 on 2026-12-07: the four tools, `<AZB>` and `<ROOT>`, 6 of 6 equal. The three selftests and `envsecret.py --shape` were also run by Tuesday s464, rc 0 each, with TMPDIR in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s460/d2729b/tmp-s464` (Tuesday's tree, NOT your `<lane>/tmp`, which is inside the project). Only `watch_x315.py` makes a temporary folder. If a selftest fails in `<lane>/tmp` and passes with TMPDIR outside the project, write both results in STATUS and go on.

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X315 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2729B_SEAT-X315_oxpd2-m577-retest-hour-path.md'"`

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s464, 09:50 AEDT 2026-12-07
