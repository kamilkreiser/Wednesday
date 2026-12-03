# COMMISSION B2557 (Tuesday s372, 2026-12-03): G1 read of OXPd seat X226 (the mock server VM brought to main 86a7a2f1), kit B2547A Q5

Read-only reviewer (Opus 5.5). **No az command of any kind** (the agent folder is logged out and stays so); no write in any project; never open, print, copy or hash anything under any `4_Credentials/` or `3_Access_Keys/` folder; no device, printer, mail, board, Jira or browser; never delete; clocks from `date`. You MAY run `/usr/bin/dig +short printsuite.mock.datasec-rd.com A` (public DNS, read-only) and `gh api -X GET` under OXPd's `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2557_verify/` (create it; STOP if it holds anything): `VERDICT.md`, LAST line exactly `GATE B2557-X226: <GO|GO WITH FINDINGS|NO GO>`.

## Read whole
- The kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2547A_SEAT-X226_oxpd2-vm-server-to-main.md` (stamped 19:52, ADDENDUM-1 included).
- STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-03_B2547A_X226_STATUS.md` (READY: `server datasec-suite-server:86a7a2f13df5 | boot.sh dcaece3cbaf7 | boot ok done | health ok | listener 1 | dns printsuite -> 192.168.20.220 RESOLVES | A$0.01 new`).
- The lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2547a-x226/` (the tool's ledger, argv records, `logs/`, `UNDO.md`, `BOARD.md`) and the tool `fleet/state/s371/d2548T/seat-tools/vm2547.py` (sha256 ba5c697a...; check the lane's copy is the same).

## The ask
1. Exactly the four writes (up-img, upd, restart, dns-a), once each, and nothing else (no deploy, re-create, delete, role, secret write, second restart): count every az line the tool recorded.
2. The image: was it built from main 86a7a2f1 (the clone's HEAD, the full edition per ci.yml:79, release_guard rc 0) and is the uploaded blob's sha256 the one the boot env now names? Does the running server image tag match?
3. The boot: do the `j1` lines show every stage the kit predicted (secrets, image loaded, azbridge with PR 96's restart, containers, `boot: ok done`)? Do `jh` (health ok), `jz` (azbridge started after its config) and `hyco-show` (listener 1) prove what the READY line claims?
4. The backups and UNDO: are both backups in place and is each UNDO line correct and complete?
5. DNS: does `dig` now return `192.168.20.220` for `printsuite.mock.datasec-rd.com` (one public read)?
6. The seat's DEVIATIONS (DV-1 to DV-3) and its FOR TUESDAY note that azbridge had been restarted at 17:26:22 AEDT today under the same boot id, with no record of who did it: is anything in the lanes run today (X231 touched only the vault and roles) a candidate? Name it or say 'cause unmeasured'.
7. Is the VM fit for kit X232 (R1 new azbridge-config version, V-b boot env + device entry, one boot-unit restart) and the device runs (X227 D2, X228 D3)?

## Final message
The last line of VERDICT.md and each finding's one-line headline, under 200 words.
