# COMMISSION B2569 (Tuesday s375, 2026-12-04): G1 read of OXPd seat X233 (credentialed onboarding of the M577: store import, one sign-in agent, K2), kit B2558 Q7

Read-only reviewer (Sonnet: tier-2 read by the routing table, no security design or data destruction in scope). **No az command of any kind**; no write in any project; never open, print, copy or hash anything under any `4_Credentials/` or `3_Access_Keys/` folder; never open `.tools/b2044/logs/r03b-device-info-2004.out` or any file that may echo the M577's serial, and never print the serial, a password or a hash value; no device, printer, relay, mail, board, Jira or browser; never delete; clocks from `date`. The Bash tool runs zsh: never cd, no rm, `/usr/bin/grep -i` with a positive control before any absence.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2569_verify/` (create it; STOP if it holds anything): `VERDICT.md`, LAST line exactly `GATE B2569-X233: <GO|GO WITH FINDINGS|NO GO>`.

## Read whole
- Kit (stamped 13:14 by Tuesday s375) `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2558_SEAT-X233_oxpd2-m577-credentialed-onboarding.md` (its Stamp S1 changes the AZ1 recipe to a 0.0.0.0:443 bind with a two-address guard).
- Tuesday's answer file `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-03_B2558_X233_ANSWER-1.md` (relays of the product owner's board words and Tuesday's readings of his photos).
- STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-03_B2558_X233_STATUS.md` (240 lines; READY line ends '5 run-command writes, 1 device write, A$0 new').
- The lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2558-x233/` (ledger, logs, judged files, BOARD.md, UNDO.md, gate tool copy; NOT the keychains in `_quarantine/`).

## The ask
1. Exactly five run-command writes, once each and in order (sput, od1, ox, od2, srv-start), one device write (RegisterSignInAgent); no other write, no VM or boot restart, no agent removed. The tool copy's sha256 equals the kit's S8 (8a8ad297...).
2. The proofs as the kit's judges define them: STATE PASS (and F-5 recorded), PUT PASS, DRY WouldWrite (no agent listed before), EXEC Onboarded/Kept with one callback-hash NAME and SERIAL-HASH-MATCH yes, AFTER PresentBefore, START 401, SITE UP then DOWN; the server never left stopped; R2 and AZ1 each stopped with keychains moved (not deleted); logged out.
3. Secrets and serial: no value, no hex of a hash, no serial in STATUS or any lane file you read (count structurally; never print one).
4. K2: is the seat's reading of the connections (13:32:48 = X228 button; 13:39:20-13:40:20 = agent chosen) supported by the AZ1 log lines, and does STATUS keep Tuesday's photo readings marked as readings, not the product owner's words? Any claim beyond what was measured (e.g. which server route answered) must be UNMEASURED.
5. UNDO and BOARD lines: complete, correct, in order; anything the next kit must know (the agent is listed but not the device's default sign-in method).
Findings: Blocker / Major / Minor / Info, each with path:line and the evidence. FOUND / TESTED (and not tested) / HOW at the end.
