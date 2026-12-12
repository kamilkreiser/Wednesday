# COMMISSION B3139 (Tuesday s575, Sat 2026-12-12): drafter for the Sunday PRINT RELAY (port 631), OXPd

You are a drafter for Tuesday (Datasec coordinator). You draft a kit and, if it is possible, a tool. You run nothing against Azure, the VM, the printer or any relay.

## Kam's ruling (verbatim, live board 13:08:57 Sat 2026-12-12, view=tuesday)
"Decision datasec-oxpd-sunday-print-relay-1212: a — Add the print relay Sunday morning". The card's option a detail: "A drafter adds a second relay for the printing port to PART C. The PART C seat sets it up and checks it can reach the printer before 12:45. If it is not ready by 08:30 Sunday, or the new account is not signed in by then, we fall back to b." Option b: steps 18-21 of Sunday's sheet are dropped. (Tuesday's reading, his to correct: "to PART C" means for the Sunday morning work; Tuesday has ALREADY stamped kit B3136B and its tool allows exactly one `-R lab-to-site` forwarder, so the relay is a SEPARATE kit and seat unless you show it can only work inside B3136B.)

## The problem (measured by Tuesday s575)
- The server prints by ONE IPP Print-Job to the device entry's printer address (`src/Datasec.Suite.Server/Panel/PanelPrinter.cs` at main ea74931e). That address is `ipps://127.0.0.1:631/ipp/print`, host 127.0.0.1 (X232 STATUS:393, `<B>/2026-12-03_B2552TB_X232_STATUS.md`).
- The VM reaches the printer only through the relay: VM azbridge `LocalForward 127.0.0.1:7627 -> lab-to-site` (X232 STATUS:219, :393, relayed); this Mac runs `azbridge -R lab-to-site:192.168.8.157:7627` when a seat needs it. No 631 forward appears in any seat record (Tuesday's search; the VM's azbridge config file was NOT read).
- Steps 18-21 (`tuesday/briefs/2026-12-12_B3135_STEP-SHEET.md`) run while X465 holds its window, 12:45 to 15:00 Sun, with X465's own `-L ... lab-to-server` forwarder up on this Mac.
- **Collision risk:** X465's tool `kit-tools-x465b/vm3135.py:916-918` refuses when ANY azbridge process runs. Find out which X465 entries run that check, and whether any of them run DURING W2 (after its forwarder is up). Read X465's kit `tuesday/briefs/2026-12-12_B3135A_SEAT-X465_oxpd-sunday-printer-test-window-cardtap.md` and its STATUS (`<B>/2026-12-12_B3135A_X465_STATUS.md`) whole, and the forwarder tool it copied in PART B.
- Kit B3136B (`tuesday/briefs/2026-12-12_B3136B_SEAT-X500_oxpd-sunday-part-c-card-reader-registration.md`) and `kit-tools-partc/pc3136.py` are STAMPED: never edit them. X500 runs before 12:43 Sun and closes its forwarder.

## Answer first (your report's BLUF), each MEASURED from code/config or marked UNMEASURED
1. Can a 631 relay work at all? What must exist: (a) on the VM: a LocalForward for 127.0.0.1:631 to a hybrid connection (lab-to-site again, or a new one); does azbridge allow two forwards over one hybrid connection, read its docs/config schema at source; (b) on this Mac: `-R <hc>:192.168.8.157:631` (or a port-mapped form); (c) TLS: does PrintJobSender/HttpIppTransport pin the printer's certificate for 631, and against what (the entry's pin is the 7627 SOAP leaf); a mismatch kills the print even with the relay up.
2. Does it collide with X465 (its tool's any-azbridge refusal) or with X500's gate? Give a timeline for Sunday 08:30-15:00 in which no gate refuses.
3. Is any NEW Azure resource needed (a new hybrid connection)? If so, cost; the grant 'OXPd EMULATED CLIENT ENVIRONMENT' in `0_Brain/tasks/EXPIRING-GRANTS.md` covers spin-up; state the cost line anyway.
4. Verdict: FEASIBLE by 08:30 Sun / FEASIBLE with a condition / NOT FEASIBLE (then Tuesday applies fallback b and tells Kam).

## If FEASIBLE: deliver
- Kit `tuesday/briefs/2026-12-12_B3139A_SEAT-X501_oxpd-sunday-print-relay.md` in the shape of B3136B (Stamp slots S1-S8 with four underscores, a REFUSE AT ONCE section, the steps, way back, holds, Questions each with a default), plus a `.measured` sidecar whose rows are keyed so `python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py <kit> --init` ids can be filled (run --init on your kit, then fill each id from a real read).
- A tool folder `tuesday/briefs/kit-tools-relay631/`, cut from `kit-tools-partc/` (copy, never edit the original), with a selftest against a fake az that PASSES, and mutants that go red. Record shas.
- The kit's VM write is a change to the VM's azbridge config (a backup first, a way back), and the reach check is read-only: ONE TLS handshake to 127.0.0.1:631 from the VM through the relay, leaf SHA-256 printed and compared with what the print path will pin. No print job is sent by the seat.

## Rules
Read-only everywhere except the paths you deliver under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. GitHub: `gh api -X GET` only under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No az, azbridge, printer, mail, board, pane, git write verb. Never write under `!CODING`. Never delete. Clocks from `date`. Mark every claim MEASURED, RELAYED, DERIVED or PREDICTED.

## Report
`tuesday/briefs/2026-12-12_B3139_DRAFTER-REPORT.md`: BLUF (answers 1-4), the timeline, the deliverables with shas, questions with defaults. Last line exactly `DRAFT B3139: DONE` or `DRAFT B3139: NOT FEASIBLE <why>` or `DRAFT B3139: STOPPED <why>`.
