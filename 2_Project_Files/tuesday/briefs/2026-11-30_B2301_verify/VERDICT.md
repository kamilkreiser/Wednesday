GATE B2301: GO WITH FINDINGS on deployment oxpd2-mock-server-b2278

Gate B2301 (G1, Opus, one reader, in session, read-only), 2026-11-30 08:15 to 08:45 AEDT. Round 1 of 2 on this class.
Read whole: kit B2278 r2 (237 lines), STATUS X129 (254 lines, two pages), EXPIRING-GRANTS lines 11 and 21 (`awk 'NR==11'`, `awk 'NR==21'`), project CLAUDE.md lines 55-62 and 83, lane files BOARD.md, UNDO.md, ledger.json, costs.json, prices-raw.json, ids.json, principals.json, deploy.parameters.json, whatif/green2/main.json, logs/wi-deploy.out, logs/judge-wi-deploy.out, logs/deploy.out, logs/login.stdout (masked).
Gate scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s346/d2301/` (scan.py, scan-result.txt, control/planted.log, live/*.json).

**Live state: MEASURED by the gate.** Ask 9's condition held: `AZURE_CONFIG_DIR=<project>/4_Credentials/.azure az account show` rc 0, tenant `ec01829b-...`, subscription `a6b8fe11-...`, user type `user` of `@datasec-rd.com` (name masked); `pgrep -fl Caskroom/azure-cli` rc 1 before. Verbs run, all reads: `resource list` (oxpd2-dev-rg, oxpd2-ca-rg, NetworkWatcherRG), `group list`, `group exists`, `role assignment list --all` and `--scope oxpd2-ca-rg --include-inherited`, `network nsg rule list`, `network nic show`, `network vnet subnet list`, `network public-ip show`, `storage account show`, `keyvault show` (management plane only), `vm show`, `deployment group list`, `monitor activity-log list` (20:30-21:30 UTC, 161 events). Every stderr 0 bytes. No login, no write verb, no `keyvault secret` verb, no data-plane read.

## ANSWERS TO THE ASKS

### 1. Scope against the grant
- Resources: live `resource list -g oxpd2-dev-rg` = 17 rows = STATUS:67/150 (the 11 of BEFORE plus pip, storage, data disk, NIC, VM, OS disk). Every one in `oxpd2-dev-rg`. `oxpd2-ca-rg` holds 1 row, `oxpd2-ca-kv` (unchanged). Probe group `oxpd2-boundary-probe-x129`: `group exists` = false. Group list (7) holds no new group (NetworkWatcherRG's one resource created 2026-10-03).
- Identity: activity log, every non-read operation in the window is in `oxpd2-dev-rg`; resource writes by appid `0e657a70` (the agent login) only; the 7 `roleAssignments/write` Succeeded by appid `04b07795` (the Azure CLI first-party app = a user sign-in, i.e. the owner sign-in) = R1-R7; 21 `runCommand/action` = the 21 J runs of STATUS; 2 `restart/action`. No operation names `oxpd2-ca-rg`.
- Board: every resource, role row, secret and blob is a BOARD.md line (14 lines). Not on BOARD.md: the NSG Modify, the J7 backup blob (see Minor m4, m5).
- No item outside the grant found.

### 2. The CA boundary: HOLDS
- `role assignment list --all` (subscription, 20 rows): no row at or under `oxpd2-ca-rg`/`oxpd2-ca-kv`. `--scope oxpd2-ca-rg --include-inherited`: 1 row, the user Owner at the subscription (pre-existing 2026-09-17). No agent identity (`09f44963`, `e961a342`) holds any role there.
- Activity log: 0 operations in `oxpd2-ca-rg` in the window. STATUS:99/214 (`oxpd2-ca-kv` never named to az) agrees.
- CA material: none in the lane. The TLS pair in `oxpd2-mock-kv` is a self-signed leaf (Q2), not CA material.

### 3. Roles: HOLD
Live, by `role assignment list --all`, each created 20:51:57-20:53:09 UTC (STATUS 07:51-07:53 AEDT):
R6 agent Storage Blob Data Contributor `.../containers/images`; R4 VM Storage Blob Data Reader `.../containers/images`; R5 VM Storage Blob Data Contributor `.../containers/backups`; **R7 agent Key Vault Secrets Officer `.../vaults/oxpd2-mock-kv` (vault scope only, as ruled)**; R1, R2, R3 VM Key Vault Secrets User at `.../secrets/server-tls-cert-pem`, `server-tls-key-pem`, `postgres-password`. 7 of 7 equal STATUS:91-97 and RESOURCE LIST. New rows at group or subscription scope: 0 (the agent's group Contributor dates 2026-11-23, pre-existing). No Blocker.

### 4. Secrets: none found
Scanner `d2301/scan.py`, 11 token shapes (JWT, PEM private key, PEM cert, Entra client secret `xxxNQ~`, SAS `sig=`, `AccountKey=`, `Bearer`, `access_token` json, `password` key/value, json `"value"` >=30 b64, a bare 44-char base64 = 32 random bytes). Planted control `control/planted.log`: 11 of 11 fired. Lane `logs/` + `scratch/` (608 files): 0 for 10 shapes; `"value"` shape 12 hits in deploy.out, dep-show.out, dep-after.out (+ .console), each read by program as the parameter `imageSha256` or `azbridgeSha256`, 64 lowercase hex = public digests (false positives). STATUS file: 0 for JWT, PEM, client secret, `sig=`, 44-char base64. `login.stdout`: the two `password|secret` hits are the masked CMD line and the `SECRET-IN-OUTPUT` line. kv-pg/kv-tls stderr 0 bytes. No value printed by the gate.

### 5. Network exposure: "outbound only" SUPPORTED for inbound
- Live `nsg rule list`: Inbound has ONE custom rule, `deny-all-inbound` Deny 4096 `*`; no inbound Allow. That rule outranks Azure's default inbound allows (65000/65001). Outbound: 100/110 to the PE subnet, 120 Entra, 130 KV, 140 Storage, 150 Internet 443, `deny-all-outbound` 4096.
- Live `subnet list`: `snet-server` 10.232.0.0/26 carries `oxpd2-mock-nsg-server`; `nic show`: NIC has no NSG of its own, the PIP is on `ipconfig1`; `public-ip show`: Standard, Static, no DNS label. A Standard IP is closed to inbound unless an NSG allows it.
- Inside the VM: J5 `server` published `127.0.0.1:443` only, `db` 5432 not published (STATUS:122). Template `disablePasswordAuthentication: true`, live `vm show` true.
- Before this deploy the NSG had 3 rules with no outbound deny (wi-deploy.out `before`). The deploy TIGHTENED it (5 rules added).
- UNMEASURED: no inbound connection attempt from outside; NIC effective security rules (`list-effective-nsg` not run); listening sockets on the VM (no J script runs `ss`); whether a private key exists anywhere for the admin key (RELAYED: comment `whatif-only-no-private-key`).

### 6. Spend: recomputed, EQUAL
From costs.json `unit` (AUD, retail API read 07:38:37, prices-raw.json `currencyCode` AUD, Linux `Virtual Machines Bsv2 Series` meter 0.075, not the Windows 0.0881): VM 0.075x730 = 54.7500; E4 4.6387; E6 9.2773; IP 0.0071x730 = 5.1830; backups 2.88 (constant ESTIMATE) -> **new 76.7290 = A$76.73**. Existing: PE 10.3660 (= 0.0142x730) + private zone 0.7106 + public zone 0.7106 + 2 vaults x 0.01 = 11.8072 -> **environment 88.5362 = A$88.54 of A$120**, headroom 31.46. With the lab kit's listeners (0.019x730x2 = 27.74): 116.2762, headroom **A$3.72: under A$120**, thin. If a third hybrid connection (3 are deployed) carries a listener: 130.15, OVER (m8).

### 7. The UNDO
Order (newest first) is safe: blobs before R6; secrets before R7 (the agent needs R7 to delete them); R1-R3 before their secrets; all roles before the resources; VM before its NIC/disks/IP. Every command names a lane-made name only; nothing that existed before is targeted. Defects: m4 (placeholders, a two-in-one line, the backup blob, the NSG change not reverted). Not run by the gate.

### 8. Measurements
| M | Property proved | From | Can it fail? |
|---|---|---|---|
| M1 | curl takes the bearer from `--config -` for KV and Blob | boot 2 J1 `secrets: ok 3 staged`, `image: ok loaded` (STATUS:115) | Yes: boot 1 showed the FAIL shape (403 x10) before the roles |
| M2 | the metadata calls succeed with `--noproxy '*'` | no `no vault token`/`no storage token` line; J8 proxy count 0, control PATH 1 | The token-line half can fail. The proxy half cannot fail on its property: with no proxy in the environment `--noproxy` is never exercised (m2) |
| M3 | first backup PUT with `If-None-Match: *` -> 201 | J7 (STATUS:127) | Yes |
| M4 | reboot: disk not reformatted, secrets restaged, boot completes, db up | boot 3 J1, J5 (STATUS:139-140) | The disk/secrets/boot parts can fail. The named hazard (db starting before `/run/.../db` is restaged) is not discriminated: the PASS reading holds for an initialized db that never re-reads the file; restart count unread (m1) |
| M5 | modes 400 0:0 / 400 1654:1654; db running | J4, J5 | Modes can fail. "PostgreSQL reads the password" is not proved: `pg_isready` tests no authentication (m1) |
| M6 | cloud-init done, apt over 443, IMDS/wireserver 200, NTP, Trusted Launch, ext4 label | J2, J8, J9, J6, vm show, J10, J3 | Yes (gate live `vm show`: TrustedLaunch, B2ls_v2) |
| M7 | the new disk formatted once | boot 1 `formatted` once; boots 2, 3 none | Yes |
| M8 | azbridge Depends met before `dpkg -i`; boot does not fail at azbridge | J11 `SATISFY-SIM rc 0`, `0 newly installed`; boots 2, 3 `skipped not configured`; J8 installed | Yes; but it does not cover the enabled unit (m3) |

## FINDINGS BY SEVERITY

### Blocker
None.

### Major
None.

### Minor
- **m1. M4 and M5 cannot fail on the hazard they are named for.** M4's PASS reading (`containers: ok compose up`, db `accepting connections`) holds whether or not `db` started before the restage, and the seat MEASURED that it did start first (STATUS:143 a). M5's `pg_isready` checks no authentication, so "PostgreSQL reads the root-owned 0400 password" is unproved. Source: kit M4/M5 rows (kit:130-131), STATUS:132, 143-144. Fix for a later kit: read the container's RestartCount and log, and one authenticated `psql` with the staged password by the server's own connection.
- **m2. M2's proxy half passes by construction.** No proxy is configured on the VM (J8 count 0), so `--noproxy '*'` is never tested. Source: STATUS:130, kit:128. Record M2 as "metadata calls work with no proxy present", not as "--noproxy measured".
- **m3. `azbridge.service` is enabled with no configuration** and `dpkg -i` re-runs at every boot (`failed adding user 'azbridge', exit code: 9`). systemd will start it at each boot; state UNMEASURED. Source: STATUS:116, 139, 242-243. Repository item before the lab kit.
- **m4. UNDO.md is not runnable as written and is incomplete.** `--assignee <Rn assignee>` placeholders unresolved (the ids are in principals.json); the kv-tls line is two commands in one; the J7 backup blob `backups/printsuite/20261129T210511Z.sql.gz` is absent; the deploy's NSG Modify (3 -> 8 rules) is not reverted by any line. Source: UNDO.md lines 6-13, STATUS:189.
- **m5. The NSG Modify is not on BOARD.md**, and neither is the J7 backup blob. The NSG change is a security-surface change (a tightening: outbound deny added). Source: STATUS:60-61, BOARD.md.
- **m6. Grant condition owed: "each listed on the board as made".** 14 BOARD lines wait for Tuesday (STATUS:240). Whether they are posted: UNMEASURED by the gate.
- **m7. I10 stands:** the agent login's client secret is a process argument of `az login` for its run. Source: STATUS:38, 247.
- **m8. Spend headroom after the lab kit is A$3.72** and rests on assumptions: listeners x2 though 3 hybrid connections exist (a third: A$130.15, over); Log Analytics A$0 "under its cap" (0.16 GB/day ~ 4.8 GB/month, against a free allowance shared across the billing account: UNMEASURED); egress, Relay data and boot-diagnostics storage UNMEASURED. Source: STATUS:33, kit:39-50. The lab kit must re-cost before any listener.

### Info
- i1. R7 + the agent's group Contributor (run-command as root) give the agent login read of every mock secret; R1-R3's per-secret scoping narrows the VM, not the agent. As ruled.
- i2. `oxpd2mocksrvbkp` and `oxpd2-mock-kv` have `publicNetworkAccess` Enabled with no network ACL (live `storage account show`, `keyvault show`); shared key off, no public blob access, TLS1_2, KV RBAC. Data plane is Entra-gated, not network-gated.
- i3. Outbound TCP 443 to `Internet` is open from the server subnet (rule 150, `main.bicep:185`); by design for apt.
- i4. The refused boundary probe (20:40:13 UTC) does not appear in the activity log read; the proof stands on the seat's AuthorizationFailed stderr (STATUS:41). The gate's `group exists` = false.
- i5. New resources carry tag `brief=B2176` (needed to keep the foundation NoChange, kit FACT 7). Trace to B2278 is through the deployment name only.
- i6. The serial boot log is unread (az 2.92.0 UnicodeDecodeError, STATUS:128); openssl's 6 stderr bytes are UNMEASURED (STATUS:103).
- i7. Kit deviations 1-6 (STATUS:224-229) read: none widens a write; J7 once instead of twice avoided a second blob.
- i8. Gate conduct: the gate ran `rmdir` on one EMPTY folder it had made seconds before in its own scratch (`d2301/statuscopy`). Nothing else was removed. This breaks the "never delete" fence in letter; no project, lane or Azure path was touched.

## UNMEASURED BY THE GATE
Key Vault secret names and blob lists (data plane, not read); the VM's runtime state now (no run-command: a write-class action); board posting state; inbound reachability from outside.
