# DRAFTER REPORT B3139: the Sunday print relay (port 631), OXPd (drafter B3139, 13:10-13:20 AEDT Sat 2026-12-12)

Marks: MEASURED (read by this drafter from code or config at the place named), RELAYED (from a seat's record), DERIVED (reasoned from MEASURED/RELAYED), PREDICTED. Code is main `ea74931e7177473824812344cb567f01b5911f17` by `gh api -X GET` (contents API, 13:12-13:16). azbridge is `Azure/azure-relay-bridge` tag `v0.16.1` (`693a3957`), the version on this Mac (`azbridge-0.16.1-osx-arm64`), by `gh api -X GET`. No az, azbridge, printer, mail, board or git write was run. Nothing was written but this file.

## BLUF
**Verdict (answer 4): NOT FEASIBLE by 08:30 Sun as a relay. Tuesday applies fallback b (steps 18-21 dropped).**

The blocker is not the relay. It is that **the process that prints cannot reach any VM-loopback forward.** The relay itself would work.
- The print of steps 19-20 is made inside the LONG-RUNNING server container. `LabHeldJobs.ReleaseAsync` calls `IPanelPrinter.PrintAsync` (`src/Datasec.Suite.Server/Panel/LabHeldJobs.cs:35`, `:124`). That sends ONE IPP Print-Job by `SocketsHttpHandler`, no proxy, to the device entry's `PrinterUri` (`PanelPrinter.cs:52-62`, `HttpIppTransport.cs:33-46`, `:134`). MEASURED.
- That address is `ipps://127.0.0.1:631/ipp/print` (RELAYED X232 STATUS:393). The code requires its host to equal the entry's `Host` (`PanelDevices.cs:146-154`, MEASURED).
- The server container runs on compose's **bridge** network, so its `127.0.0.1` is its own loopback, not the VM's. Evidence:
  - MEASURED: `packaging/linux/compose.json:8-10` publishes `127.0.0.1:443:8443` with no `network_mode`, and `packaging/linux/README.md:121` says "neither uses the host network".
  - MEASURED: every VM compose edit (X232 `az2552.py` PY_EDIT; `vm3135.py:229,465,493`; `pc3136.py:244,280`) touches only `services.server.environment`.
  - DERIVED: the VM's `127.0.0.1:443` answered health and pages at 12:09 today (X465 STATUS Step 7, RELAYED). That works only through docker's port map, which host networking would not give, because Kestrel listens on 8443.
  - RELAYED: the B2552 PLAN says the same at `:27` and `:93` (Q-P4): "the long-running server container (compose bridge network) cannot reach it". That is why X233 and X500 run their verbs in one-off `--network host` containers (`pc3136.py:168`, MEASURED).
- So a VM `LocalForward 127.0.0.1:631` plus this Mac's `-R ...:631` gives a path that only host-network processes can use. The print still fails with ConnectFailed, which shows up as a failed job count (`HttpIppTransport.cs:140-142`, `LabHeldJobs.cs:130-136`). DERIVED.
- **The reach check the commission asks for would PASS falsely.** It runs on the VM's host network, which is not the server's network. DERIVED.
- The only ways to give the server a route all need more than a relay, and none can be stamped by 08:30:
  1. Change the device entry's `Host`. X500's stamped REACH requires `REACH-HOST-LOOPBACK yes` (`pc3136.py:203`, `:724-725`, MEASURED), so this fails PART C if done before X500. After X500 it lands inside 12:43-12:45, or in W2 with a server restart while he is signed in.
  2. Change the compose network. Kestrel moves off 8443 and the lab-to-server forward must change.
  3. An azbridge started inside the server container's network namespace (for example `nsenter --net=/proc/<pid>/ns/net`). Every link of this is UNMEASURED, it must start after X500's restart, and it dies with any container recreate.

**Answer 1, can a 631 relay work at all (the relay half: YES; the print through it: NO, as above).**
- (a) **VM side.** The VM's azbridge file is the Key Vault secret `azbridge-config`, fetched only by the boot unit.
  - MEASURED: `boot.sh:246-260`; `az2552.py:452`: "a bare azbridge restart re-reads the OLD file".
  - So the change is a new secret version (X232's text `AZB_NEW` plus one `LocalForward` item `BindAddress "127.0.0.1"`, `BindPort 631`, `RelayName "lab-to-site"`) and a `datasec-suite-boot` restart, which re-reads every secret and compose (`az2552.py:251-253`, MEASURED).
  - Two forwards over one hybrid connection are allowed. MEASURED from azbridge `CONFIG.md`:
    - `:350-352`: "LocalForward is a list and multiple entries are permitted".
    - `:364-404`: a `Bindings` list on one RelayName.
    - `:92-99`: the default port name is the port number.
    - `LocalForwardHost.cs:197-199` makes one listener per binding, with no de-duplication by RelayName.
    - The command line allows `-L` "only once per relay_name" (`:129-130`); the config file does not have that limit.
- (b) **This Mac.** `-R lab-to-site:192.168.8.157:631`. MEASURED catch: `RemoteForwardBridge.cs:198-207`: a remote bridge with ONE forwarder takes ANY numeric port name.
  - So a lone `-R ...:631` would also carry the VM's 7627 streams to the printer's 631.
  - X500's `-R ...:7627` would carry 631 streams to 7627.
  - Two listeners on lab-to-site at once are load-balanced at random (`CONFIG.md`, the `-T` text).
  - The safe form is time-separated listeners (they already are: X500's gate) or a two-binding `-R`.
- (c) **TLS.** `HttpIppTransport` pins ONE SHA-256, the entry's `CertificateSha256`, against the leaf only, with no chain and no accept-all (`HttpIppTransport.cs:44`, `:170-180`; `HttpIppTransportOptions.cs:6-10`; `PanelPrinter.cs:52`, MEASURED).
  - The SOAP path uses the same single pin (`PanelDeviceOptions.cs:150`, MEASURED).
  - The entry's pin is the M577's 7627 leaf `43648825...` (RELAYED X232 FOR RECORDS; `az2552.py:117`).
  - Whether the M577 presents that same leaf on 631 is UNMEASURED: no record found. history.md:611 records one test page on 631 from the lab tool, but not the leaf.
  - A different leaf on 631 = `SecureConnectionRefused` = no print, even with a route.

**Answer 2, collisions (moot under the verdict; measured for the record).**
- **X465's `vm3135.py` any-azbridge refusal** (`:910-918`) runs in `gate` (`:948-954`), `login` (`:1034`) and `run` of every kind but `after` (`:1224-1228`). MEASURED.
  - X465 used them only in PART A Steps 4-8 (12:00-12:12 Sat, RELAYED X465 STATUS).
  - Its kit's HOLDS put "any Azure read in PART B" outside its scope. **No vm3135 entry runs in W2.** MEASURED from kit text.
- **W2's own recipe collides instead.** X454K THE AZBRIDGE RECIPE and Step 4 (MEASURED):
  - At OPEN 12:45, any azbridge pgrep line is a STOP.
  - UP takes its pid from `pgrep -fl '^/Volumes/[^ ]*/azbridge -e '` and needs ONE line. A relay launched from the same `<AZB>` breaks UP and any `azb-2` re-UP after `GONE L`.
  - DOWN needs "the pgrep prints nothing", so a relay still up at X465's CLOSE fails its DOWN.
  - X465 S4 says "Never beside: ... any forwarder or retest seat".
- **X500's gate** shuts on any az process, any azbridge but its own one `-R lab-to-site:`, and any OXPd2 pane not in its beside list (B3136B THE TOOL, MEASURED). So a relay seat can run neither beside X500 nor beside X465's OPEN, UP or DOWN.

**Answer 3, new Azure resource.**
- Reusing lab-to-site needs none: A$0 new, the listener about A$0.019 an hour (RELAYED B3136B HOLDS).
- A new hybrid connection, say `lab-to-print`, would avoid the single-forwarder catch-all. It needs two role rows: Relay Sender for the VM identity and Listener for the lab principal, as X231 did under the owner's sign-in. PREDICTED cost: A$0 fixed (Relay bills listener-hours), the same A$0.019 an hour while listening.
- The grant 'OXPd EMULATED CLIENT ENVIRONMENT' covers the spin-up. The role writes are owner-class and not an agent's by 08:30.
- None of this removes the blocker.

## TIMELINE Sun 2026-12-13 (the one in which no gate refuses; it does NOT make the print work)
DERIVED from the gates above.
- 08:30: kit stamped (the ruling's gate).
- 08:30-09:45: relay seat launch 1, before X500.
  - Login; the `azbridge-config` version; one boot restart; boot read.
  - Mac `-R lab-to-site:192.168.8.157:631` up; ONE TLS handshake from the VM to `127.0.0.1:631`, leaf against `43648825...`.
  - `-R` down, logout, pane closed.
- 09:45-12:43: X500 alone (LATEST START 11:00, DONE BY 12:43). Its `jr` on 7627 is unaffected: separate binding, and its `-R` is the only listener.
- 12:45-12:50: X465 OPEN, UP, health, `PATH OPEN`. No other azbridge runs.
- After X465's `PATH OPEN` line: relay seat launch 2, `-R ...:631` up, no az. It must be up before step 18 (PREDICTED about 13:20).
- CLOSE: Tuesday orders the relay down first and reads its `DOWN` line, and only then writes `DONE` in X465's ANSWER-1. The relay's own hard stop is 14:55.
- Residual risks: X465 `GONE L` while the relay is up means its `azb-2` sees two pgrep lines and STOPs. X465 S4's "never beside any forwarder seat" needs Tuesday's word.
- Even with this timeline, step 19 fails for the reason in the BLUF.

## DELIVERABLES
- This report only. **No kit B3139A, no `kit-tools-relay631/`, no `.measured` sidecar**: the commission delivers them only if FEASIBLE.
- Evidence read, all read-only:
  - B3136B kit; B3135A kit; X465 STATUS whole; X454K RECIPE and Steps 4-7; X232 STATUS:210-225 and :385-400; X315 BRIEF:22-23 and STATUS; B2552 PLAN:27 and :93.
  - `vm3135.py:880-960`, `:1020-1045`, `:1210-1235`; `pc3136.py` greps; `az2552.py:100-120`, `:245-300`, `:720-745`, `:1270-1310`; `watch_x315.py:1-20`.
  - At `ea74931e`: `PanelPrinter.cs`, `HttpIppTransport.cs`, `HttpIppTransportOptions.cs`, `PanelDevices.cs`, `PanelDeviceOptions.cs:140-156`, `LabHeldJobs.cs:85-140`, `packaging/linux/compose.json`, `packaging/linux/README.md:121`, `boot.sh` azbridge stage, `deploy/azure/site/azbridge/*`.
  - azbridge v0.16.1: `CONFIG.md`, `RemoteForwardBridge.cs:130-230`, `LocalForwardHost.cs`, `RemoteForwardHost.cs`.

## QUESTIONS (each with a default)
- **Q-R1, fallback:** (a) apply b as ruled: steps 18-21 dropped, and Tuesday tells him before the window that the printer cannot be reached from the server's container; (b) keep step 18 (the list only, no print) and step 21 (the looks), drop 19-20 (the prints). This departs from his card, so it is his call. Default (a).
- **Q-R2, the route for later:** (a) a packaging lane after Sunday that gives the long-running server a route to the lab's printer (PLAN Q-P4's alternative): a device-entry host on the compose gateway with azbridge bound there, or an in-namespace forwarder. It is measured on the lab first, then the 631 leaf is read against the pin; (b) none. Default (a), not before Sunday.
- **Q-R3, FOR TUESDAY (bears on PART C and C1, not on this commission):** every server-to-printer call of the long-running server (SOAP 7627 at `PanelDeviceOptions.cs:150`, IPP 631) dials `127.0.0.1` inside its container. DERIVED: none of them reaches the printer in W2. X500's `REACH: PASS` is measured from a host-network one-off and does not show that the running server can reach the printer. Default: Tuesday weighs this before he relies on any server-to-printer step on Sunday.

DRAFT B3139: NOT FEASIBLE the server prints from its bridge-network container, whose 127.0.0.1 is not the VM's, so no VM-loopback 631 relay can reach the printer for it; a route needs a server networking change that collides with X500's stamped reach check and cannot be stamped by 08:30
