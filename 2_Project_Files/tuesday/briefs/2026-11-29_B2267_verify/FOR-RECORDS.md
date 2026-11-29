# FOR RECORDS: gate B2267 (G1), OXPd lane N2 round 1, the server VM template and its boot (kit B2260, seat X126)

For the records pass. Round 1 of 2 of lane N2. Every number here was measured by the gate (Opus, read-only, scratch
`fleet/state/s342/g2267/`) unless marked RELAYED. Verdict: see `VERDICT.md` (first line).

## What lands

- Branch `b2260/x126-server-vm-template` at `6363a3fda318c5713a991f05b9f276d37e19f5a0`, ONE commit, one parent
  `db0892d4` (PR 84, main at the gate's last read 23:02:25), tree `beb62d77568fe8f4068a5cce099702afc07fe10c` (863 files),
  7 rows: M `deploy/azure/main.bicep` (614 lines), M `deploy/azure/README.md`, A `packaging/linux/cloud-init.yaml`,
  `boot.sh`, `backup.sh`, `compose.json`, `README.md`; its message the kit's `commit-message.txt` byte for byte. The seat
  rebased its unpushed commit `f840499` from `3f9d411a` onto `db0892d4` under ANSWER-5 (no conflict; the move touched
  `src/` and `tests/` only).
- The template gains the server of the mock client environment: VM `oxpd2-mock-vm-server` (`Standard_B2ls_v2` by
  ANSWER-2's rule, Ubuntu 24.04 LTS, system identity, Trusted Launch, key-only sign-in, managed boot diagnostics), NIC
  `oxpd2-mock-nic-server` (10.232.0.4), Standard static public IP `oxpd2-mock-pip-server` (outbound only), data disk
  `oxpd2-mock-disk-data` (64 GiB, `DenyAll`), storage account (name a parameter; no shared key, no anonymous access,
  HTTPS, TLS 1.2, soft delete 7 days, containers `images` and `backups`), and the server subnet's outbound list: 443 to
  `AzureActiveDirectory` 120, `AzureKeyVault.AustraliaEast` 130, `Storage.AustraliaEast` 140, `Internet` 150, then
  `deny-all-outbound` 4096. The boot: cloud-init (JSON body), a boot that mounts the data disk (formatting it only when
  blkid finds nothing), stages three vault secrets in memory, loads the image tarball and installs azbridge only after
  their digests match, then starts the server and PostgreSQL containers; a nightly backup by bearer token.
- Checked: Bicep 0.48.1 0 warnings; static checks 11 of 11 (37 controls); boot cells 14 of 14 (16 controls); what-if
  under the agent login against `oxpd2-dev-rg` (green2): 8 Create with every pin, the NSG Modify on its rules only, the
  foundation NoChange or N1-N6 only; 9 of 9 mutants MATCH, each answer differing from green2 in exactly its planted
  leaf (gate's flatten); `mBootData` NOT JUDGED (L1); group resources and deployments SAME; A$0 spent.
- Plan cost (gate's read 2026-11-29T22:59:00+11:00): `PLAN TOTAL: A$116.28 of A$120 (always on)`, headroom A$3.72.
- Hosted push run of the head (run 46258556178): `HOSTED 6363a3fd...: PASS` at 3316 / 863 / 30 / 31 (control 3317:
  FAIL 4). Main `db0892d4`: PASS at 3316 / 858 / 30 / 31 (RELAYED, Tuesday's read).
- Decisions (RELAYED from the kit's Stamp S4 and the answers): Q1 "a", Q2 "a" in words; Q3 to Q15 as stamped;
  ANSWER-2 the size rule (`Standard_B2ls_v2`; mutant NEW `Standard_B2s_v2`); ANSWER-2 A4 the tag names kept with a
  README line; ANSWER-3 the OS disk pin moved out as L3 with S11, the customData mask as L1; ANSWER-4 the login labels;
  ANSWER-5 the rebase and the hosted numbers. Every choice is the coordinator's.

## Deviations to record (RELAYED from the kit's FOR RECORDS, with the gate's measurement where it has one)

- The public IP for outbound: the lane plan's outline said none; the priced plan has it (Q1 "a"). MEASURED: no
  inbound allow in green2's NSG `after`.
- The Internet 443 allow beside the service tags (no tag names Microsoft Graph). MEASURED: `allow-out-internet-443`
  is the only rule to `Internet`.
- The VM size `Standard_B2ls_v2` in place of the plan's B2s (B2s `NotAvailableForSubscription` in australiaeast,
  MEASURED by the seat's `vm-skus` read and RELAYED here; ANSWER-2's rule).
- The service tag names not printed by any read (the region's tags read answered `{"nextLink": ""}`); README line.
- The secrets staged in memory and read through the framework's PEM settings; the copy into the server's encrypted
  store owed to a Server lane (Q2 "a").
- No immutability on the backups; the storage account's public endpoint (`networkAcls` `Allow`).
- The platform addresses under the outbound deny unmeasured; the database container with no database start;
  azbridge's sign-in, service name and config path unmeasured.
- The seat's own (its STATUS DEVIATIONS 1-7, RELAYED): three systemd units with the timer's `[Install]`; the azbridge
  skip line in the boot's log form; the kv folder owned by the app user under a root-only parent; B09 at 4 retries;
  the judge's extra `edits` command; `ls-files` 854/859/863 by the moving BASE.
- Named limits: L1 (what-if masks customData; S6's static assembly checks the boot text), L2 (cells on macOS bash 3.2
  against fakes), L3 (what-if's VM Create payload omits `osDisk.managedDisk`; S11 asserts `StandardSSD_LRS`), J3's
  pins only (the gate's flatten narrows it for the mutants), the bearer token on curl's argv.

## Owed (each to its own lane; none the seat's)

- **Round 2 of lane N2 (gate findings):** M1 the README's "how it is checked" clause on the OS disk and the boot text;
  M2 the bearer header off curl's argv; M3 `db` mounting `postgres-password` alone. Info I1 (pin E1's rule list), I2
  (`blkid -p` and a partition-table check), I5 (`If-None-Match: *` on the backup PUT) at the round's choice.
- The importer that puts the staged secrets into the server's encrypted store (Server or Secrets project, D9), and
  when the host takes the Entra credential.
- The host's use of the database (D12).
- The role assignments: the VM identity's Key Vault Secrets User per secret, Storage Blob Data Reader on `images`,
  Storage Blob Data Contributor on `backups`, the uploader's right on `images` (Owner-level, under the product owner's
  sign-in; grant line 20 does not cover them, RELAYED).
- The `printsuite` record in the public zone; data collection; the Relay's per-connection roles; backup retention; the
  lab side.
- Kit NOT DECIDED 1: whether the Marketplace `mainTemplate.json` comes from this Bicep, its size default, and the
  region-bound tag names (Info I6).

## The deploy seat's measurements (its brief's list; each UNMEASURED today)

1. cloud-init reads `cloud-init.yaml`'s JSON body after `#cloud-config`; `docker compose -f compose.json` reads JSON.
2. apt over HTTPS from `azure.archive.ubuntu.com` with port 80 denied; Ubuntu 24.04's `docker.io` and
   `docker-compose-v2` install.
3. The outbound deny against `169.254.169.254` (the metadata service) and `168.63.129.16` (VM agent, DNS); time sync
   with UDP 123 denied (I8).
4. Trusted Launch (secure boot, vTPM) on `Standard_B2ls_v2` with the image's version of the day; the real PUT accepts
   the four service tag names.
5. `/dev/disk/azure/scsi1/lun0` names LUN 0; blkid on the new empty disk exits 2 and the disk is formatted ONCE; a
   reboot does not format it again.
6. `/run` is a memory file system; the secrets' modes and owners as B05 states them.
7. The metadata service's token answers; Key Vault's 403 before the roles exist and 200 after; curl prints the status
   with `--fail` on a 403; the boot's 10 x 30 s retry window against the order of roles, secrets and first boot (I3).
8. Blob GET and PUT with `x-ms-version: 2021-08-06` and the bearer; the backup blob lands under
   `backups/printsuite/`.
9. User id 1654 in the server image; TLS from the PEM files through `Certificate:KeyPath`; the server under a
   read-only root file system; PostgreSQL reading its password file and taking its data folder on the data disk.
10. azbridge's service name, config path and sign-in by the VM identity.
11. systemd orders the boot after Docker; the timer's calendar form fires at 16:30 UTC.
12. A probe of the public IP from the Internet is refused on every port.
13. The deployment's parameters file holds the real digests (the lane's file holds 64 zeros, which the boot refuses)
    and is kept with the deployment, never in the repository.
14. Boot diagnostics' price inside the plan's A$2.88 estimate; the plan stays within A$120 once the resources exist.

## Not built (RELAYED from the kit)

Role assignments, secret values, the DNS record, the CA, azbridge's credential, data collection, the importer, the
lab's side, backup retention, a NAT gateway. Nothing is deployed by this commit or by its merge.
