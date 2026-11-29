# FOR-RECORDS B2301 (what the records pass should record of deployment oxpd2-mock-server-b2278)

Gate verdict: GO WITH FINDINGS (VERDICT.md, same folder). Every line below carries its instrument.

## The deploy (history.md entry)
1. 2026-11-30 07:43:54 AEDT, the OXPd agent login (appid 0e657a70, object id 09f44963) ran ONE Incremental deployment `oxpd2-mock-server-b2278` into `oxpd2-dev-rg` from main `ca735b72b52112065bf39007f09b6273991de23e` (compiled template sha256 850c87ca...202f1e), what-if first (Delete 0, judge PASS). Instrument: STATUS X129:59-64; live `deployment group list` (gate): one deployment, Succeeded, 2026-11-29T20:43:54Z.
2. Made: VM `oxpd2-mock-vm-server` (Standard_B2ls_v2, TrustedLaunch, password auth off, system identity e961a342), OS disk, data disk `oxpd2-mock-disk-data`, NIC `oxpd2-mock-nic-server`, public IP `oxpd2-mock-pip-server` (Standard, Static, no DNS label), storage `oxpd2mocksrvbkp` (containers `images`, `backups`; shared key off). Group now 17 rows. Instrument: gate live `resource list`, `vm show`, `public-ip show`, `storage account show`.
3. Changed in the foundation: NSG `oxpd2-mock-nsg-server` from 3 rules to 8 (added Entra, Key Vault, Storage, Internet 443 outbound allows and `deny-all-outbound` 4096; inbound still only `deny-all-inbound`). Instrument: logs/wi-deploy.out before/after; gate live `nsg rule list`. Endpoint, zone group, Relay namespace read back unchanged (STATUS:70-72).
4. Role rows, under the product owner's datasec-rd sign-in by an agent (7 `roleAssignments/write` by the Azure CLI user app in the activity log, 20:51:57-20:53:09 UTC): R1-R3 Key Vault Secrets User for the VM on each of the three secrets; R4 Storage Blob Data Reader (VM, images); R5 Storage Blob Data Contributor (VM, backups); R6 Storage Blob Data Contributor (agent, images); **R7 Key Vault Secrets Officer for the agent login on `oxpd2-mock-kv` only** (his card datasec-oxpd-n2-secrets-writer-1130, ruled a). None at group or subscription scope; none on `oxpd2-ca-rg`/`oxpd2-ca-kv`. Instrument: gate live `role assignment list --all`.
5. Data: secrets `postgres-password`, `server-tls-key-pem`, `server-tls-cert-pem` written by the agent login on standard input (STATUS:102-104); blobs `images/suite-images.tar` (91017ae7...4dab), `images/azbridge.deb` (193f1bca...a938) (STATUS:107-109); one backup blob `backups/printsuite/20261129T210511Z.sql.gz` by the VM (STATUS:127). Not re-read by the gate (data plane).
6. Spend: A$76.73 a month new, environment A$88.54 of A$120 (gate recompute from costs.json: 76.7290 and 88.5362). Lab kit's two listeners would take it to A$116.28 (headroom A$3.72).
7. Boundary: the agent login refused outside the group (AuthorizationFailed, STATUS:41); gate `group exists oxpd2-boundary-probe-x129` = false. CA boundary held (VERDICT ask 2).
8. Nothing deleted; UNDO.md in the lane, NOT run by anyone.

## Deviations to record
- TLS: a 30-day self-signed P-256 for printsuite.mock.datasec-rd.com (Q2), until the CA issues one. It expires about 2026-12-30: before then it must be replaced or re-issued (DERIVED from 30 days after 2026-11-30; the cert's notAfter is UNMEASURED by the gate).
- Relay roles deferred to the lab kit (Q4). Second same-name backup PUT not measured (Q8). Boot 1 stopped at `secrets` as planned. J12 not run: deps 0.
- Seat deviations 1-6 (STATUS:224-229).

## Measured on first boots (with the gate's limits)
- MEASURED: M1 curl bearer from `--config -`; M3 first backup PUT 201; M6 cloud-init done, apt over 443, IMDS and wireserver 200 under the deny, NTP synchronized, Trusted Launch; M7 disk formatted once; M8 Depends met by the image (0 to install).
- Record WITH LIMITS: M2 = metadata calls work with no proxy present (`--noproxy` not exercised); M4 = the reboot completes and db is up, but db started before the restage and a restart in that window is UNMEASURED; M5 = file modes correct and db running; that PostgreSQL authenticates with the staged password is UNMEASURED.

## BACKLOG items (repository / tool / lab kit)
1. `azbridge.service` enabled by the package with no config; `dpkg -i` re-runs every boot (`failed adding user`, exit 9). Repository item before the lab kit.
2. UNDO.md: resolve `<Rn assignee>` to the ids, split the kv-tls line, add the backup blob, note the NSG change.
3. BOARD: add the NSG change and the J7 backup blob to the posted lines.
4. The lab kit re-costs first: 3 hybrid connections exist; a third listener gives A$130.15, OVER; Log Analytics free allowance, egress, Relay data UNMEASURED.
5. I10: the client secret on `az login`'s argv.
6. Tools: boot log read (az UnicodeDecodeError); keep a masked copy of openssl stderr; J scripts for db RestartCount/log, an authenticated psql, `systemctl is-active azbridge`, `ss -ltn`.
7. Storage and mock-kv public network access Enabled (Entra-gated only); decide whether to close them before the lab kit.

## Owed by Tuesday
- Post the 14 BOARD.md lines (grant line 11: "each listed on the board as made"); posting state UNMEASURED by the gate.
- R7's removal after the working copy is the product owner's word only.
- Gate conduct note: the gate removed one empty folder of its own scratch (`rmdir d2301/statuscopy`) against its "never delete" fence; record it in the s346 retro.
