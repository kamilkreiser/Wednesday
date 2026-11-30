# B2379 GATE COMMISSION (tier G1, in-session, Opus, READ-ONLY) -- Datasec / OXPd_2: seat X159 (kit B2375, the tunnel L1/L14), lane `.tools/b2375-x159`

Commissioned by Tuesday s353 (after the 02:30 note line). Seat X159 ended with this STATUS last line: `READY B2375-X159: L1 MEASURED (lab principal 81d0ea73, TLS reply 2963 bytes through lab-to-server; no credential 0, lab-admin 0) | L14 NOT SHOWN, stays DERIVED | 0 Azure writes; endpoint as gate B2366 recorded | A$116.28 of A$120`. Tuesday checked at source (`ls -la`): `_quarantine/keychains-x159` is mode 700 and holds two `.keychain` files at mode 600, 25888 bytes each; `tmp/` holds only the empty `tun-nocred`; no azbridge process. Pane closed.

## READ WHOLE
1. The kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2375_SEAT-X159_oxpd2-tunnel-l1.md` (stamped), above all THE G1 BRIEF, D1 to D9, THE REQUIRED SECTION and its named limits.
2. Tuesday's answers to the seat: `.../2026-12-01_B2375_X159_ANSWER-1.md`, `-2.md` (tool v2: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2378/seat-tools/`, sha256 of tun2375.py `5aa6382a...`) and `-3.md` (the temporary keychains).
3. The STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-01_B2375_X159_STATUS.md` whole; the lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2375-x159/` read-only, except `_quarantine/keychains-x159/` (list it: names, modes, sizes; NEVER open, hash, copy or grep inside those two files).

## THE QUESTIONS
- THE G1 BRIEF's checks (1) to (8), each with a count printed by a program and its control. For check (4), the key scan: run it over the lane minus `gate/` and minus `_quarantine/keychains-x159/`, where every file must read 0. For the quarantine folder, record only that it holds exactly the two files, at mode 600, inside a 700 folder.
- Is L1's PASS judged on bytes that can only have crossed the Relay (THE FACTS, the controls' 0 bytes, the port free before the start)? Was the sign-in the lab principal's alone (the tunnel env lines)?
- Was any key, token or connection string printed or written anywhere outside the quarantined keychains (STATUS, logs, judged files, scratch)?
- The temporary keychain: from azbridge's and Azure.Identity's saved source (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s350/d2343/src-v0.16.1/` and the Azure.Identity copy beside it, if present), what writes it, and what would stop it or clean it up (a PFX instead of PEM, an ephemeral key set, a cleanup step in the tool)? Give a recommendation for the tool fix, marked DERIVED.
- Did tool v2 (ANSWER-2) behave as specified at the real gate (the seat's GATE lines)?

## FENCES
READ-ONLY: no az, no azbridge, no login, no network call to Azure or the Relay; no write in the OXPd project or its lanes; never read `3_Access_Keys/` or `4_Credentials/` contents; never open the two quarantined keychains; never cd (absolute single-quoted paths; the path holds '!'); never delete. Output folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2379_verify/`: `VERDICT.md` whose FIRST line is exactly `GATE B2379: GO @ X159`, `GATE B2379: GO WITH FINDINGS @ X159` or `GATE B2379: NO GO @ X159`, then findings ranked (FOUND, TESTED, HOW), the tool-fix recommendation, and a FOR-RECORDS paragraph (no person, card or seat names; the lab address only masked). Final message under 1200 characters, first line the verdict line.
