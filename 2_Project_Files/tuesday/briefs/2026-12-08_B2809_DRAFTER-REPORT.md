STARTABLE: YES (after the Stamp: S1 to S5 and READ-WHOLE are the only blanks; `stamp_check.py` rc 0, 22 of 22 claims measured)

# B2809 drafter report (Tuesday s482, 2026-12-08, drafting 14:08 to 14:15 AEDT)

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2809_SEAT-X351_oxpd2-phone-reach-window.md`, **8815 bytes** (wc -c), 61 lines; sidecar `.measured` beside it (22 lines). The underscore count is 6, all in the Stamp block (S1 to S5 plus READ-WHOLE).
- Seat X351, pane `Datasec/OXPd2-X351`. **Free (MEASURED 14:09:44):** `tmux list-panes -a` shows 3 panes (`%0 tuesday` and two unnamed), none holding OXPd2. `X351` is named in none of today's or yesterday's kits except this commission. No `B2809_X351` file in OXPd Briefs. The lane `.tools/b2809-x351` does not exist. No azbridge runs (pgrep rc 1, control zsh rc 0). Nothing listens on 443 (lsof rc 1).
- **PREDICTED reachability:** lab Wi-Fi `warn`; mobile data `fail`. In plain words: with today's set-up a phone can reach the test server only on the lab network, and Safari shows a certificate warning there. It cannot reach it on mobile data.

## Where the name resolves (MEASURED 14:09 to 14:10, by `dig`, `scutil`, `ifconfig`, `route`, `socketfilterfw`)
- `printsuite.mock.datasec-rd.com` is a **public** record: `A 192.168.20.220`, TTL 300. `ns1.crazydomains.com` answers it with the authority flag. The zone's SOA is `datasec-rd.com` at the same nameserver, and `mock.datasec-rd.com` has no NS delegation. So this record lives in the registrar's zone, not in the Azure public zone `mock.datasec-rd.com` named in BACKLOG.md:1275 (RELAYED).
- 1.1.1.1, 8.8.8.8 and this Mac's resolver 192.168.20.1 all return the same answer. `/etc/hosts` has no entry for it (grep rc 1, 9 lines in the file). `/etc/resolver` does not exist.
- 192.168.20.220 is this Mac. It uses wired `en0`, with default gateway 192.168.20.1. `ifconfig` shows two IPv4 addresses, 127.0.0.1 and 192.168.20.220. The macOS firewall is disabled (state 0).
- The printer at 192.168.8.157 reached it through the router in X332's window (RELAYED X332 STATUS, watch.txt `printer sockets 3`).

## Why I predict that
- **Wi-Fi:** the name resolves. Port 443 is reachable only if the Wi-Fi subnet is routed to 192.168.20.0/24, as the printer's subnet is (the phone's subnet is UNMEASURED). The server certificate chains to `ca-ceremony-20261201/public/root.crt`, a Datasec private root that no phone holds. So Safari warns "This Connection Is Not Private" (DERIVED). `ok` appears only after he taps through the warning. A guest Wi-Fi that is cut off from 192.168.20.0/24 would give `fail`.
- **Mobile:** the name resolves to an RFC 1918 address, and no carrier routes that. Safari cannot open the page: no warning, no `ok`.
- **What this means for B2804 Route Q:** a phone away from the lab network needs a public address and a publicly trusted certificate. Neither exists today.

## Phone steps (copy-ready, one per block)

On your phone, join the lab Wi-Fi (the network the printer is on) and turn mobile data OFF.

Open Safari and type exactly: https://printsuite.mock.datasec-rd.com/health

Tell Tuesday: did the page open, or could Safari not find or open it? Did "This Connection Is Not Private" appear? If so, tap Show Details, then "visit this website": does the page show ok?

Turn Wi-Fi OFF and mobile data ON; open the same address again; tell Tuesday the same three things.

Say "done".

Tuesday writes each report into `<B>/2026-12-08_B2809_X351_ANSWER-1.md` as `S<n> <HH:MM> <his words> [wifi|mobile <class>]`, then `DONE` or `NO SHOW`. The classes are `ok`, `warn` (a certificate warning) and `fail` (not found, or no page). The seat copies Tuesday's class into its READY line.

## Dropped from X332's kit
The printer as a whole was dropped:
- the M577 buttons (`m577_x332.py check`), the panel key (`panelkey_x308.py`) and `envsecret.py`
- the device-code probe `probe_x332.py` (no device code is started)
- the dry-run step, the M577 step sheet, the board message and the hour card
- X331's READY gate, the 45-minute window (now 30 minutes, from PATH OPEN) and azb-3 (azb-2 is now the spare)

**Kept unchanged:** the azbridge recipe (env file, GUARD, background call, pid, 60 s check, DOWN, keychain quarantine), the curl health check, `watch_x315.py` with `0 -` as the R side, the 3-minute reads and the REFUSE-AT-ONCE checks. One new note: a phone that reaches 443 raises `L conn`.

**Last line:** `READY B2809-X351: wifi <ok|warn|fail|none> | mobile <ok|warn|fail|none> | forwarders stopped, 443 closed`. Tuesday's waiter ends on it: `status_watch.sh` line 56, printed with `awk NR==56`, includes `"READY B"[0-9]*`, `STOPPED:*` and `BLOCKED:*`. The hand-back line is `NEEDS KAM: PATH OPEN X351 until <WEND>: please follow the phone step sheet.`, using X332's literal with the printer words removed. Wait key: `NEEDS KAM: PATH OPEN X351`.

## Tool hashes (shasum -a 256, 14:10:29; all three equal X332's S8)
- watch_x315.py `8a3a1346cf15fb6291a663e2f3e11ef31fc6e590f02c8530a2dddc01f7f1964a`
- azbridge `be57da394470e3a0038bdadd15fe4fa5220a8bd6084797e9f1cc749b74cde6cb`
- root.crt `650c9e060a5d6d9e8d985531c598ae39bd537ae170c150bff88da13ca43b177c`

## Launch line
I moved it out of the kit to keep the kit under 9 KB. It is X332's form with `BRIEF_SEAT_LEVEL=opus`, per `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" and `models_latest.json` line 17 `claude-opus-5-5`.

`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X351 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2809_SEAT-X351_oxpd2-phone-reach-window.md'"`

## Questions (each has a default)
- **Q-1:** should the sheet ask him to tap through the certificate warning to see `ok`? Default: **yes**. It is the lab test server, and seeing `ok` separates a certificate problem from a routing problem. The alternative is to stop at the warning (class `warn` either way).
- **Q-2:** the latest start and hard stop for S4. Default: latest start 15:00, hard stop 16:00 AEDT.

## Never run
azbridge, curl or any HTTP request to the test server or relay; `watch_x315.py` (its selftest is RELAYED from X332); az; the printer; a device code. I did not compile or test anything.

## Outside the fences (disclosure)
- I sent DNS queries (`dig`) to 1.1.1.1, 8.8.8.8, 192.168.20.1 and ns1.crazydomains.com for the one name, plus control names. These were DNS only, with no HTTP to any host.
- I made read-only local reads: `scutil --dns`, `/etc/hosts`, `networksetup -listallhardwareports`, `socketfilterfw --getglobalstate`, and the X332 lane logs. Of the bodies I read only `health-*.body` (2 bytes, `ok`).
- I wrote four helper scripts and `launch_line.txt` in my scratch folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2809/`, plus `init1.measured`, the first sidecar, set aside after the kit was trimmed.
- I wrote nothing in the OXPd project.
