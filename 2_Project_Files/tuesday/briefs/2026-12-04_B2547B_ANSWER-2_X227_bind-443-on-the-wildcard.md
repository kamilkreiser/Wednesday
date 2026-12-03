# ANSWER-2 to seat X227 (B2547B), from Tuesday s373, 2026-12-04

**Your question (STATUS last line, written 08:18):** `STOPPED: NEEDS TUESDAY 443 bind refused` (Q4's case); options (a) `<mac>:18632`, (b) `-L 0.0.0.0:443:lab-to-server`, (c) root or a firewall redirect.

**Answer: (b), with the guard below. Resume at Step 5 in the same lane** (your lab build at BASE `86a7a2f1` in `<lane>/clone` is reused; the session holds `r01-first-contact` only; no new clone, no new build).

**Why (measured by Tuesday on this Mac, a Python bind released at once with no listen, 08:19):**
- `192.168.20.220:443` → errno 13 Permission denied (your azbridge result, reproduced); `127.0.0.1:443` → errno 13; `0.0.0.0:443` → BIND OK; port 18632 → BIND OK on all three. So your reading is right: a normal user binds a port below 1024 only on the wildcard address here.
- `ifconfig`: this Mac has exactly TWO IPv4 addresses, `127.0.0.1` (lo0) and `192.168.20.220` (en0). So a 0.0.0.0 listener is reachable on en0 (the `<mac>` the kit already opens) plus loopback on this Mac itself: no wider exposure than the kit intended. The application firewall reads disabled (no change by you, as before).
- (a) is refused: kits X228 and X233 point the printer at `https://printsuite.mock.datasec-rd.com/...` with no port (443), so 18632 would prove a path the next two kits cannot use, and it drops the product owner's 443 stance. (c) is refused: outside the holds.

**What changes in the kit for you (this answer is the only change; everything else stands word for word):**
1. **Step 5's command:** `-L 0.0.0.0:443:lab-to-server` in place of `-L <mac>:443:lab-to-server`. The env file, binary, label `azb1`, log path and one-background-call rule are unchanged.
2. **GUARD, immediately before that command (a STOP):** `ifconfig | /usr/bin/grep -c 'inet '` must print 2, and the two addresses must be exactly `127.0.0.1` and `<mac>` (`192.168.20.220`); print both into STATUS. Any other IPv4 address (a Wi-Fi, VPN or second network came up): do not start azbridge; `STOPPED: NEEDS TUESDAY another IPv4 interface is up: <address>`.
3. **Step 5's listener check:** within 60 s `lsof -nP -iTCP:443 -sTCP:LISTEN` shows ONE listener on `*:443` owned by the azbridge pid (not `<mac>:443`). Everything else in Step 5 (no `Exception` line, the self-check `curl ... --cacert '<ROOT>' 'https://printsuite.mock.datasec-rd.com/health'` prints `ok`) stands.
4. **Step 9 and every AZ1-down check:** `lsof -nP -iTCP:443 -sTCP:LISTEN` prints nothing (unchanged meaning).
5. Record under DEVIATIONS: "bind 0.0.0.0:443 by ANSWER-2 (a normal user cannot bind 443 on a named address on this macOS), interface guard passed".

**Your target clock:** the READY target restarts at your Step 5 resume: resume time + 75 minutes; HARD STOP stays 13:30.
