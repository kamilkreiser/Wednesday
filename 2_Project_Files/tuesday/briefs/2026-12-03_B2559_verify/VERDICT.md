# B2559 G1 READ of OXPd seat X232 (kit B2552TB + ADDENDUM-1 + ADDENDUM-2), for Tuesday s372

Reviewer: independent read-only G1 (Opus 5.5). First `date`: `Thu  3 Dec 2026 21:27:12 AEDT`; verify folder made at `21:30:58 AEDT` (it was absent, so it held nothing).
Fences kept: no az command; nothing written except this file; nothing opened under any `4_Credentials/` or `3_Access_Keys/`; `upd2.out` and the quarantined `.keychain` never opened; the serial never read or printed; nothing deleted.

## What was read
- Whole: the kit `2026-12-03_B2552TB_SEAT-X232_oxpd2-vm-lab-to-site-and-secret-store.md`, ADDENDUM-1, ADDENDUM-2 (both end `READ-WHOLE-BY-TUESDAY: DONE`), ANSWER-1, ANSWER-2, the STATUS (407 lines, the READY line at :407).
- `diff`: the five Tuesday copies are byte-equal to the project's `Briefs/2026-12-03_B2552TB_X232_{BRIEF,ADDENDUM-1,ADDENDUM-2,ANSWER-1,ANSWER-2}.md`. Printed SAME for each.
- The lane `.tools/b2552tb-x232`: `ledger.json`, all six `attempt-*.json`, `BOARD.md`, `UNDO.md`, `gate.json`, `ids.json`, every `judged/*.json`, every `logs/*.cmd`, `*.entry` and `*.rc`. Also the `.out` of ja-1, ja-1b, ja-1c, ja-2, jl-1b, jl-2, jc-1c, jt-ctl, jt-1, boot-restart, boot-restart-2, j1-3, jv-1b, jv-2, rkvs-2c, rkva-2c, ra-kvs, ra-kva and kv-azb2. Also the sha256 of the gate tools and the quarantine copies.
- For item 5: `packaging/linux/boot.sh` at blob sha256 `dcaece3cbaf7` (the VM's boot.sh per X226's READY), from `.tools/b2547a-x226/clone/`, lines 137-139 and 160-276.
- For item 6: kit X233 `2026-12-03_B2558_SEAT-X233_*`. Read by grep and `sed` of lines 3, 5, 10, 11, 14, 15 and 42-48, plus a grep of every X232, restart and role mention. Not read whole.

## Item 1: six Azure writes, once each; which tool build ran each
FOUND: the ledger has exactly 6 rows, each with one `attempt-*.json` and one log label:
- `kv-azb2`: `az keyvault secret set ... azbridge-config --file /dev/stdin`, at 20:39:03 (agent).
- `upd2`: run-command, script sha256 `a4755c3c1f4b...`, at 20:39:07 (agent).
- `boot-restart`: run-command `ab602c52123b...`, at 20:39:55 (agent). Its answer was `RESTART-RC 1`, `BOOT-ACTIVE failed`.
- `ra-kvs` (`ra-kv-storekey`): at 21:14:53 (owner).
- `ra-kva` (`ra-kv-admin`): at 21:14:58 (owner).
- `boot-restart-2`: the same script pin `ab602c52...`, at 21:19:54 (agent). Its answer was `RESTART-RC 0`, `BOOT-ACTIVE active`.

Every other `.cmd` in the lane is a read: `account show`, `keyvault secret list --query [].name`, `role assignment list`, `resource show`, read-only run-commands jv/jl/j1/ja/jc/jt, plus `login` and `logout`. `outside` (`az group create oxpd2-boundary-probe-x232`) has rc 1, AuthorizationFailed, so nothing was made. No `delete`, no VM restart, no deploy, no role beyond the two rows.

Tool build per write:
- `gate/az2552.py` = `1db7f4e7...` (mtime 21:12).
- `_quarantine/run1/az2552-755454e2.py` = `755454e2...` (run 1, 0 writes).
- `_quarantine/run2/az2552-83fa8dfb.py` = `83fa8dfb...` (copied in at 20:35, moved aside at 21:12).
- So `kv-azb2`, `upd2` and `boot-restart` (20:39-20:44) ran under **83fa8dfb**, and `ra-kv-storekey`, `ra-kv-admin` and `boot-restart-2` (21:14-21:20) ran under **1db7f4e7**.
- `dep2339.py` `d6b09c23...` and `envsecret.py` `53174619...` = S8. The `seat-tools/` source copies match.

TESTED: shasum of every copy; ledger and attempt clocks against the copy mtimes; every `.cmd` with its `.entry` and `.rc`.
NOT TESTED: the Azure activity log (no az allowed), so "no other write" holds for what the tool recorded. A write sent outside the tool would not show in the lane. The tool's selftest and dryruns were not re-run (they write outside the verify folder).

## Item 2: the two Key Vault rows
FOUND (`ra-kvs.out`, `ra-kva.out`, `rkvs-2c.out`, `rkva-2c.out`):
- Both rows: role `Key Vault Secrets User`, roleDefinitionId `.../roleDefinitions/4633458b-17de-408a-b874-0445c86b69e6`. Principal `e961a342-ef0e-4260-834f-38f4bd9880d2`, `principalType ServicePrincipal`.
- Scopes, exactly: `/subscriptions/a6b8fe11-d1b5-4293-8727-b34aba08a705/resourceGroups/oxpd2-dev-rg/providers/Microsoft.KeyVault/vaults/oxpd2-mock-kv/secrets/secret-store-key` (assignment `260f8989-0265-4359-8fbd-e3371b642751`) and `.../secrets/oxpd-m577-admin-password` (assignment `59b3620c-05c9-4d84-bba2-6d7b8354ffd8`). Neither is at the vault scope.
- The create argv used `--assignee-object-id` and `--assignee-principal-type ServicePrincipal`, not a name lookup.
- Before the writes, `rkvs-1c` and `rkva-1c` read `[]`. After, `role-kv-*.json` read `{"n": 1}`.

Owner mode: exactly 7 calls had owner identity output (`-id.out` 373 bytes, one distinct sha256, `user.type` = user). They were `o-acct-1c`, `rkvs-1c`, `rkva-1c`, `ra-kvs`, `ra-kva`, `rkvs-2c` and `rkva-2c`, all on ADDENDUM-2's x232 allow list. The only owner writes were the two rows. The other 39 calls had the agent identity (`servicePrincipal`, one distinct sha256).

TESTED: JSON fields read directly; the identity files counted and hashed by size, sha256 and user type. The user name was not printed.

## Item 3: the proofs
- **503 before, 401 after (ADDENDUM-1).** The agent route answered:
  - `ja-1` 401: the old 19-character value, as the seat diagnosed;
  - `ja-1b` **503** at 20:38, before upd2;
  - `ja-1c` 503 at 21:14, after the failed boot, with the old containers still running;
  - `ja-2` **401** at 21:22, after BOOT DONE.

  The pair discriminates as ADDENDUM-1 derived: the same script (`89ae920e28db...`) read 503 and then 401.
- **BOOT DONE, 5 staged.** `j1-3`: invocation `9351c3b6...`, `secrets: ok 5 staged`, `azbridge: ok installed and enabled`, `containers: ok compose up` (the server recreated), `boot: ok done`. `judged/boot.json` ok.
- **7627 bound.** `jl-2` (21:22:07): `LISTEN 127.0.0.1:7627 users:(("azbridge",pid=4594...))`, `LISTEN-COUNT 1`; azbridge started 10:20:12Z, after the old 09:03:17Z start.
- **R3 leaf.** `jt-1` `LEAF-SHA256 436488252755208c399c5b3fedc9db026804bc889e664dfb32c5d98138911fac` equals the pin exactly. The control `jt-ctl` (21:23:14, before R2) read `e3b0c442...b855`, the sha256 of nothing. `pin.json` ok.
- **R2 up, then down.**
  - `ht-2` listenerCount 1, then `ht-3` 0.
  - The azbridge log runs 10:23:53Z to 10:24:38Z, with 1 `Exception` line (control `lab-to-site`: 2).
  - One `.keychain` is in `_quarantine/keychains/r2/` (dir 700, file 600). It was moved, not deleted.
  - `tmp/r2` still holds a 0-byte, mode 0400 file `.flE5BE67F8`. It is not a keychain.
  - No `azbridge-0.16.1` or az process at 21:30 (pgrep rc 1; control `zsh` rc 0).

## Item 4: secrets and the serial
- **Serial.** Every 10-character alphanumeric window in STATUS, the kit, both addenda and all 482 lane files (21,226 windows; `upd2.out` and the keychain skipped) was hashed and compared with the serial's known sha256 prefix `f50ea2425e34`, which the kit already prints. **0 hits.** Control: a planted token in a scratch file was found (1 hit).
- **Values.**
  - `BEGIN `, `PRIVATE KEY`, `password=`, `SharedAccessKey`, `client_secret` and `Bearer ` occur 0 times in STATUS and the lane (control: a planted `BEGIN ` counted 1).
  - The 19 lane files with `"value":` are all run-command response arrays (`"value": [`).
  - `kv-azb2.out` has no `value` key.
  - No 43-character base64url token (the password shape) anywhere: 0.
- **Hashes of values:** see F-5.

## Item 5: VM drift and UNDO
FOUND: FOR RECORDS (STATUS :393-397) names:
- `compose.json` `ba91565f...` (3 store and 6 device keys);
- `boot.env` with 5 names;
- the store folder (700, owned by 1654);
- the backups;
- the new `azbridge-config` version (`3c95c74d...`);
- the two rows.

That matches `jv-2` and `upd2.json`. It is not complete: see F-4. The UNDO lines are correct in content for rows and upd2, but not in order or in the kv-azb2 option: see F-2 and F-3.

## Item 6: fitness for S-RUN (kit X233)
X233 Step 4's `STATE: PASS` needs:
- the data disk mounted;
- the store folder on it;
- the server `86a7a2f13df5` and the db running;
- `oxpd-m577-admin-password` and `secret-store-key` staged;
- compose with 3 and 6 keys;
- one listener on `127.0.0.1:7627`;
- no `oxpd1/` record.

Against what this lane measured:
- `disk: skipped already mounted`;
- `STORE-DIR 700 1654` under `/var/lib/datasec-suite`;
- the server recreated on `86a7a2f13df5`;
- both names `STAGED` in the server's kv folder (`postgres-password` goes to the db folder, `boot.sh` :203-209, which settles the seat's run-1 note);
- 3 and 6 keys;
- 7627 bound with R2 down;
- the store made empty, with only reads of `x232-synthetic`.

The serial is in the server container's environment through compose (D6). The image carries the verbs (S4: built from main `86a7a2f1`, which has X230). **Nothing here changes what S-RUN assumes**, except that S-RUN's gate needs "a GO verdict line" (F-6).

## FINDINGS
- **F-1 (record, low): STATUS FOR TUESDAY :405 says 7627 is bound only while a lab azbridge listens; its own `jl-2` shows 7627 bound at 21:22:07 with R2 not yet up (21:23:50).** The VM's azbridge binds the LocalForward whenever it runs on the new config. Only a *connection* needs R2, as `jt-ctl` shows. S-RUN's Step 4 order (listener checked before R2) agrees with the measurement, not with that line.
- **F-2 (UNDO, medium): `UNDO.md` is newest-first, so it reads ra-kva, ra-kvs, then upd2, the reverse of ADDENDUM-2's required order (upd2's undo before the rows).** The file itself carries no order note; only STATUS :379 does. Deleting the rows first leaves every boot failing at the secrets stage, with HTTP 403.
- **F-3 (UNDO, medium): `UNDO.md` [kv-azb2] offers "a soft delete of azbridge-config" as an option.** That removes the whole secret, X142's base text with it. Every later boot then logs `azbridge skipped` (`boot.sh` :262-264), and a reimage loses the lab-to-server route. The kit's own undo (a new version holding X142's text `77f4c9fe...`, then one boot-unit restart) is the safe one. The ledger line also omits the restart.
- **F-4 (record, low): FOR RECORDS' "a reimage brings main's back" is incomplete.** Every boot, a reimage included, fetches the LATEST `azbridge-config` (`boot.sh` :138, no version), so the 7627 forward survives a reimage. The two role rows also survive. Every boot now stages the M577 admin password and the store key into `/run/datasec-suite/kv` (owed for grant row 18's end-of-grant removal). The assignment ids `260f8989...` and `59b3620c...` and the secret version `0bd9c33fb44b...` are not in STATUS.
- **F-5 (hygiene, low): no serial or value is printed, but two serial-derived hashes are on disk.** The kit's D3 prints the serial's sha256 prefix `f50ea2425e34` (48 bits). STATUS (`ba91565f...`, partial), `jv-2.out` and `judged/upd2.json` (full) carry the sha256 of `compose.json`, whose every other byte is the tool's deterministic render, so a serial guess can be checked offline. This is not a value leak. Tuesday should decide whether the "never printed" rule covers hashes of the serial.
- **F-6 (gate wording, low): kit X233's STARTABLE (1) and REFUSE-AT-ONCE need "a GO verdict line" of this read, and its line 5 still RELAYS X232 as "STOPPED at 20:25".** Tuesday must rule whether `GO WITH FINDINGS` meets S4, and re-stamp line 5's relayed state. X233 also refuses a live `Datasec/OXPd2-X232` pane, which this read did not check.
- **F-7 (housekeeping, low): the quarantined lab keychain (a copy of the lab key, per B2379 F1) and the leftover `tmp/r2/.flE5BE67F8` wait for Tuesday's disposal.** BOARD line 3 ("secrets, azbridge and the server re-read") is untrue for the failed first restart; the seat and ADDENDUM-2 already flagged it. Use ADDENDUM-2's wording.

## Verdict
Every item the commission asks about matches its record. Exactly 6 writes, each once, by the named builds. Both rows are exact, per-secret, and made by object id. Owner mode was used only for ADDENDUM-2's list. The 503/401 pair, BOOT DONE 5, 7627 and the pin are proven, and the control saw no certificate. No serial and no secret value appears. Nothing changes S-RUN's assumptions about the VM. The findings are record and UNDO corrections for Tuesday. F-2 and F-3 should be fixed in UNDO before anyone runs an undo.

GATE B2559-X232: GO WITH FINDINGS
