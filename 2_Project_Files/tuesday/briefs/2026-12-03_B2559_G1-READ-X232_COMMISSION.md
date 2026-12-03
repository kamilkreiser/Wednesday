# COMMISSION B2559 (Tuesday s372, 2026-12-03): G1 read of OXPd seat X232 (relay route, VM secret store, M577 device entry, two KV read rows), kit B2552TB Q5

Read-only reviewer (Opus 5.5). **No az command of any kind**; no write in any project; never open, print, copy or hash anything under any `4_Credentials/` or `3_Access_Keys/` folder; **never open `upd2.out` or any file that may echo the M577's serial, and never print the serial**; no device, printer, relay, mail, board, Jira or browser; never delete; clocks from `date`. The Bash tool runs zsh: never cd, plain bash heredocs for anything beyond one command, no zsh-only expansions, no rm, `/usr/bin/grep -i` with a positive control before any absence.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2559_verify/` (create it; STOP if it holds anything): `VERDICT.md`, LAST line exactly `GATE B2559-X232: <GO|GO WITH FINDINGS|NO GO>`.

## Read whole
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2552TB_SEAT-X232_oxpd2-vm-lab-to-site-and-secret-store.md` (stamped 20:17), its `..._ADDENDUM-1_ja-discriminating.md` and `..._ADDENDUM-2_kv-read-roles-and-second-restart.md` (both signed by Tuesday), and Tuesday's two ANSWER files `2026-12-03_B2552TB_ANSWER-1_*` and `..._ANSWER-2_*` (same folder).
- STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-03_B2552TB_X232_STATUS.md` (all three runs; READY line: `azbridge-config MATCH | upd2 PASS | boot DONE secrets 5 | 7627 bound | agent route 401 | lab-to-site listener 1 then 0 | leaf = M577 pin | kv read rows 2 | restarts 2 | 6 writes A$0 new`).
- The lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2552tb-x232/` (ledger, argv records, judged/*.json, BOARD.md, UNDO.md, the gate's tool copy and the quarantined older copies).

## The ask
1. Exactly six Azure writes, once each (kv-azb2, upd2, boot-restart, ra-kv-storekey, ra-kv-admin, boot-restart-2), across the three runs; no other write, role, delete or VM restart. Which tool build ran each write (sha by the gate copies and quarantine)?
2. The two KV rows: exact role, principal object id e961a342-ef0e-4260-834f-38f4bd9880d2, principal type, and the exact secret scopes (never the vault); owner mode used for those two only.
3. The proofs: the 503-before / 401-after pair (ADDENDUM-1's discriminating value), BOOT DONE with 5 secrets staged, 7627 bound, the R3 leaf DER sha256 equal to the M577 pin `436488252755208c399c5b3fedc9db026804bc889e664dfb32c5d98138911fac` with a control that saw no certificate, R2 up then down with its keychains moved (not deleted).
4. Secrets and serial: no value, hash of a value, or the serial in STATUS or any file you read (count structurally; never print one).
5. The VM drift now against main's packaging (compose.json, boot.env, store folder, azbridge-config version), named in FOR RECORDS: complete? UNDO lines correct in order (upd2 undo before the rows)?
6. Fitness for S-RUN (kit X233, `2026-12-03_B2558_SEAT-X233_*`): does anything here change what S-RUN assumes about the VM (device entry, store, the 127.0.0.1:7627 forward, the image carrying the verbs)?

## Final message
The last line of VERDICT.md and each finding's one-line headline, under 200 words.
