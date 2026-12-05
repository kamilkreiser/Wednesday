STARTABLE: NO

# DRAFTER REPORT B2697A (kit for seat X297, the OXPd printer-path session), for Tuesday s443

Drafter: read-only, Opus. First `date` 07:58:14 AEDT, last 08:06:56 AEDT, Sun 2026-12-06.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2697A_SEAT-X297_oxpd2-printer-path-session.md` (103 lines, 33562 bytes, sha256 `e5b63fcd...3466`; `stamp_check.py`: 92 claims, 92 measured, rc 0; sidecar `.measured` beside it).
Seat tool built in scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s443/d2697a/seat-tools/probe_x297.py` (151 lines, sha256 `69d4ea891d4d4c44ac3e032a12a04379e1ff3255b7ffa4b6632bf33a6a043984`).

## BLUF
1. **STARTABLE NO, for one reason: the Azure reads need a tool that does not exist.** `vm2659.py` (X237's) is pinned to X237's lane (`:88`) and pane (`:89`) and allows one login per lane, and it has no log-read entry. So kit Q1 default **a** is a tool drafter re-cut, `pp2697.py`: read entries only, two logins (dry, then session), a new `jlog` entry. The kit's THE READ TOOL section is the spec. **Q1 b makes the kit startable at the stamp**: no az; the path is proved functionally from this Mac (a 200 `ok` through `lab-to-server` needs the VM's listener and server up); the server logs are read later by a read kit.
2. **The server logs will probably not show the sign-in flow.** This is DERIVED from source at `1dd593c6`. Request lines are turned off (`ServerHost.cs:78`, `Hosting.Diagnostics` at `None`). The sign-in start writes a line only when a setting is refused, as a Warning (`SignInRoutes.cs:54`, `:186`). The agent frame recorder is off unless `Oxpd1:AgentFrameRecorder=on` (`AgentFrameRecorder.cs:26`, `:29`). Main's `compose.json` holds no such key. So a sign-in that works leaves no server line. The kit therefore times the printer's traffic on this Mac, from the azbridge log's `LocalForwardBridgeConnectionStart` UTC clocks and `lsof` ESTABLISHED sockets whose remote is `192.168.8.157`. The server log read can show only warnings, errors or a crash in the window. See Q6.
3. **Which hybrid connection is settled.** `lab-to-server` carries printer-to-server traffic. This Mac sends on it with `-L`; it is the connection kit X227 proved. `lab-to-site` runs the other way, from the VM to the M577's port 7627, and is not used here. `hyco-2` is the LABEL of X237's second `hyco-show` read, not a connection name. `hyco-show` reads `lab-to-server` (`dep2339.py:90`, `:127`).
4. **The bind is `0.0.0.0:443` with the interface guard**, which is kit X227's ANSWER-2, reused by X228 and X233. A normal user gets errno 13 on 443 for a named address on this Mac. No sudo is needed. This Mac has exactly 2 IPv4 addresses (MEASURED 07:58:14).
5. **Estimated time from launch to "path proved" (Step 6 PROBE: PASS):** about 30 to 35 minutes under Q1 a, once the tool exists (Steps 0 to 2 about 10 minutes, the Mac census about 3, the Azure census about 10 to 12 for five run-commands and a hyco read, up and probe about 3). Under Q1 b it is about 15 minutes. The tool drafter's build time comes first and is UNMEASURED.

## Facts re-measured (instrument; clock)
- `ipconfig getifaddr en0` gives `192.168.20.220`. `ifconfig | grep -c 'inet '` gives 2 (`127.0.0.1`, `192.168.20.220`). `dscacheutil` and `dig +short` both give `192.168.20.220`. Clock 07:58:14.
- `lsof -nP -iTCP:443 -sTCP:LISTEN` rc 1. `pgrep -fl azbridge` rc 1. `pgrep -fl 'Caskroom/azure-cli'` rc 1. Control: `pgrep launchd` rc 0. Clock 07:58:14.
- `launchctl list`: `azbridge` 0 lines, control `com.apple` 524. Its two `oxpd|relay` lines are Apple's `com.apple.AOSPushRelay` and `com.apple.sidecar-relay`. This agrees with Tuesday's 07:54 reading.
- `<AZB>` sha256 `be57da39...cde6cb`, equal to X227's pin. Certificate path `test -e` rc 0 (never opened). `<ROOT>` file `650c9e06...`, DER `490b695d...`, with the subject as the kit states.
- Lane `.tools/b2697a-x297` is absent (08:02:47). Of the 21 STATUS files dated 2026-12-06, none names a VM write (control: X237's STATUS 3).
- Live panes (tmux, 07:58): `%0 tuesday`, `Datasec/OXPd2-X295`, `Datasec/OXPd2-X296`, and 6 unnamed. X295 and X296 are code seats whose kits say "never start azbridge, never touch the M577 ... never run `az`".
- Port 443 word-boundary scan of the non-`.pre-` SEAT kits of 2026-12-05 and 2026-12-06 found 9 hits: R405, X254, X256, X272, X275, R418, X277, X292, R426. The mentions are printer-side 443 or records text, and none of these panes is live. 443 on this Mac is free.
- `probe_x297.py --selftest` gives `SELFTEST: 11 of 11 PASS` (rc 0). Its mutant that keeps the Location's query gives `8 of 11`, rc 1.

## What I ran / did not
RAN (read-only):
- `date`, `ifconfig`, `ipconfig`, `dscacheutil`, `dig`, `lsof`, `pgrep`, `launchctl list`, `tmux list-panes`.
- `shasum` and `openssl x509` on the public root.
- `test -e` on the certificate path.
- `git --no-optional-locks rev-parse`, `grep` and `show` in X237's lane clone (`<project>/.tools/b2570b-x237/clone`, HEAD `1dd593c6`).
- Reads of kits, STATUS and ANSWER files, X227's two azbridge logs (counts only), and `vm2659.py` / `dep2339.py` (sed, awk, grep).
- `probe_x297.py --selftest` and one mutant, in scratch.
- `stamp_check.py --init` and the check.

DID NOT RUN:
- az, login, azbridge, any listener, curl or HTTP to `printsuite.mock.datasec-rd.com` or the printer.
- `probe_x297.py` against the server (NEVER RUN).
- Any read of `.env`, `4_Credentials` or `3_Access_Keys` contents, or of the quarantined keychain folders (no listing).
- `decision_queue.sh` in any form.

## D-decisions (taken by the kit; each is a default)
- D1: One seat with two phases. The dry run comes first (Steps 3 to 6). Then S7 decides: `NOW` keeps the dry forwarder up for the window; `ON ANSWER-1` closes the path, logs out and waits for ANSWER-1 with the hour. This meets item 6 (Tuesday names the hour with the path already proved).
- D2: Two forwarder runs (`azb-d`, `azb-s`), each with a NEW HOME and TMPDIR, so each leaves at most one keychain. Both are quarantined under `<lane>/_quarantine/keychains/<label>/`.
- D3: In the window the seat makes NO connection of its own, so every counted connection belongs to another host. The probe uses 1 of the 6 sign-in starts allowed per caller per 60 s (`SignInRoutes.cs:42`, `:45`), and no probe runs in the 60 s before the window opens.
- D4: The probe is a frozen Python file, not curl, because curl's `%{redirect_url}` would print the authorize query. The probe keeps the certificate check on through Python's default context. `/health` stays on curl, as the commission asks and as X227 did.
- D5: Kam's times come only through ANSWER-2, which Tuesday writes. The seat writes one `NEEDS KAM` line and never messages him.

## Q-questions for Tuesday (default first)
- **Q1 (STOP-CLASS), Azure reads.** Default **a**: commission a tool drafter for `pp2697.py` per the kit's spec and stamp S8. **b**: no az; the kit is startable at the stamp, and logs and services are read in a later kit.
- **Q2 (STOP-CLASS), bind.** Default **a**: `0.0.0.0:443` with the guard. **b**: STOP.
- **Q3 (STOP-CLASS), hour.** Default **a**: dry run first, then the session on ANSWER-1. **b**: `NOW`, one continuous run. The product owner said at 07:51:49 he is ready now or later (RELAYED); under Q1 b, **b** is the fastest route.
- Q4: Window of at most 45 minutes, plus one 15-minute extension by ANSWER-2.
- Q5: Keychains quarantined, never deleted. Disposing of them is the product owner's call.
- Q6: Frame recorder off, accepted. **b** is a later VM kit that turns it on (a compose edit and a restart).
- Q7: No gate. Tuesday reads STATUS and the logs.

## UNMEASURED
- Whether the M577 resolves the name to this Mac today (it did on 2026-12-04, RELAYED X227).
- The printer's DNS server.
- Whether the server sees the printer and this Mac as one caller.
- Whether the VM's compose holds the recorder key.
- The VM's outbound path to Microsoft, which a successful callback needs.
- What the Microsoft page does on the M577's browser.
- The log driver and retention for `docker logs`.
- Whether azbridge 0.16.1 names the remote address in its log. It does not: X227's log lines show only `localEndpoint = 0.0.0.0:443`, hence the `lsof` instrument.
- Every line of `pp2697.py`.

## Chain inputs
See the kit's CHAIN INPUTS table. Every input is present at drafting except `pp2697.py` (Q1 a) and ANSWER-1 and ANSWER-2, which Tuesday writes.

## Disclosures (outside the plain two-file frame)
- Beyond the kit and this report I wrote:
  - the kit's `.measured` sidecar (DRAFTER_RULES requires it);
  - in scratch `.../fleet/state/s443/d2697a/`: `seat-tools/probe_x297.py`, `probe-selftest.out`, `mutants/m1_query_kept.py`, `mutants/m2_nocheck.py` and `sc1.out`.
- The m2 mutant (the certificate-check guard disabled) is NOT caught by the selftest, because the guard sits on the network path only. The kit says the probe is NEVER RUN against the server.
- The commission's record numbers (C-2204, C-2214, C-2104, C-2112, C-2320) are not in OXPd's `CLARIFICATIONS.md`, which goes up to C-318 (`grep -c -F` 0 each, control `C-2` 207). The kit cites those facts as RELAYED from the commission without the numbers.
- I read X237's lane clone and X227's lane logs inside the project folder, by read verbs only, and wrote nothing there.
- The kit names the product owner only in the standard `NEEDS KAM` channel lines. It contains no card id.
