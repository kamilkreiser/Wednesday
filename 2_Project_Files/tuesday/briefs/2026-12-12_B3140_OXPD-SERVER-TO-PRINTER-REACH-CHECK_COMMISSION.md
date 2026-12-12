# COMMISSION B3140 (Tuesday s575, Sat 2026-12-12): does Sunday's card tap need the RUNNING server to call the printer, and can it?

READ-ONLY reader for Tuesday. Write ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3140_REPORT.md`.

## Why
Drafter B3139 (`tuesday/briefs/2026-12-12_B3139_DRAFTER-REPORT.md`, read its BLUF and Q-R3 whole) found: the server container runs on compose's bridge network (`packaging/linux/compose.json` ports `127.0.0.1:443:8443`, no host network; README:121; confirmed by Tuesday), while the device entry's SOAP host is `127.0.0.1` port 7627 (X232 STATUS:393). So the RUNNING server's own calls to the printer dial its container loopback, not the VM's 127.0.0.1:7627 relay forward. Kit B3136B's REACH check runs from a host-network one-off container, so its PASS would not prove the running server reaches the printer.

## Questions (each MEASURED from code at main ea74931e, or from seat records, or UNMEASURED)
1. In Sunday's card-tap path (printer taps -> server action route -> ... the reserve at `Oxpd1CardTriggerHandler.cs:359` and anything after it), list every call the RUNNING server makes TO the printer, with file:line and the address it dials (does it use the device entry's Host/port, i.e. 127.0.0.1:7627?).
2. Same for the other steps on Sunday's sheet `tuesday/briefs/2026-12-12_B3135_STEP-SHEET.md` (sign-in, apps): which need a server-to-printer call?
3. Has the RUNNING server ever made a successful call to the printer through the relay? Search the OXPd_2 briefs' STATUS files (`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/`, especially the 12-08 to 12-11 printer windows: X440, X454, X464) for any server-side SOAP to the M577 succeeding or failing during a window, with line numbers. A failure line, a timeout, or nothing at all are three different answers: say which.
4. Is there any route by which the bridge-network server reaches the VM host's 127.0.0.1:7627 (host.docker.internal, extra_hosts, a gateway address, the forward bound to 0.0.0.0)? Read the VM azbridge config's recorded form in the seat records and compose; say what is MEASURED.
5. Verdict, one of: CARD TAP UNAFFECTED (no server-to-printer call in its path) / CARD TAP BLOCKED (a required call cannot reach) / UNKNOWN (say the one measurement that would decide it, and whether X500 could take it read-only on Sunday).

## Rules
GitHub only `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No az, azbridge, printer, mail, board, pane, git write verb; never write under `!CODING`. Never `cut -c` a line you cite. A zero needs a positive control. Clocks from `date`.

## Report
BLUF first (at most 6 lines, the verdict in line 1), then one section per question. Last line exactly `REPORT B3140: DONE <verdict>` or `REPORT B3140: STOPPED <why>`.
