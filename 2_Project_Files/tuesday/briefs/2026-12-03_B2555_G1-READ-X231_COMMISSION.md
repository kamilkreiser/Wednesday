# COMMISSION B2555 (Tuesday s372, 2026-12-03): G1 read of OXPd seat X231 (vault secrets + Relay role rows), kit B2552TA Q4

Read-only reviewer (Opus 5.5). **No az command of any kind** (not even a read: the agent login folder is logged out and stays so); no write in any project; never open, print, copy or hash anything under `<project>/4_Credentials/`, `<project>/3_Access_Keys/` or `/Volumes/Datasec_DEV/TUESDAY/4_Credentials/`; never print a secret value (none should exist in the lane: that is one of your checks, done by counting, never by printing); no device, mail, board, Jira or browser; never delete; clocks from `date`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2555_verify/` (create it; STOP if it holds anything): `VERDICT.md`, LAST line exactly `GATE B2555-X231: <GO|GO WITH FINDINGS|NO GO>`.

## What to read (whole)
- The kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2552TA_SEAT-X231_oxpd2-relay-roles-and-vault-secrets.md` (stamped 19:07) and the drafter's report `2026-12-03_B2552T_DRAFTER-REPORT.md` (same folder).
- The seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-03_B2552TA_X231_STATUS.md` (last line `READY B2552TA-X231: kv oxpd-m577-admin-password MATCH | kv secret-store-key MATCH | R0 sender 1 listener 1 | 4 writes A$0 new`).
- The lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2552ta-x231/` (its `logs/`, `BOARD.md`, `UNDO.md`, the tool's records) and the tool `fleet/state/s372/d2552T/seat-tools/az2552.py` (sha256 755454e2...; check the lane's copy hashes the same).

## The ask
1. Did exactly the four kit writes happen, once each, and nothing else (no second secret version, no other role, no VM or run-command entry, no `secret show`, no delete)? Use the lane's own argv records and logs; count every az command line the tool recorded.
2. Is any secret value, or a hash of one, present anywhere in the lane or the STATUS? Check by the tool's own LEAK-CHECK records and by structural reads (key names of saved answers, `"value"` absent), never by printing a value. Is the STATUS line 'The admin password is 9 characters' a disclosure worth a finding (a length is not the value, but say whether the kit allowed it)?
3. Do the two role rows match the kit exactly: role names, principal object ids (`e961a342-ef0e-4260-834f-38f4bd9880d2` the VM, `cd0bf5e2-8faf-41d3-94ea-7e68b729c44a` the lab principal), principal type, and the exact `lab-to-site` scope (not the namespace, not lab-to-server)?
4. Identity: every write preceded by `IDENTITY: PASS` in the right mode (agent for kv-*, owner for ra-*); the boundary probe refused; the agent folder logged out at the end; the owner folder NOT logged out.
5. Are the UNDO lines correct and complete for what was made?
6. The seat's DEVIATIONS D-1 to D-6: judge each.

## Final message
The last line of VERDICT.md and each finding's one-line headline, under 200 words.
