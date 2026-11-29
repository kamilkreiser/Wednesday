# FOR RECORDS: gate B2274 (G1), OXPd lane N2 round 2 of 2, gate B2267's M1 to M3 plus I4 and I5 (kit B2270, seat X128)

For the records pass. The LAST round of lane N2 (round 1 was gate B2267, GO WITH FINDINGS; this round GO, so NO GO 0
of 2 on the lane and the lane closes). Every number here was measured by the gate (Opus, read-only, scratch
`fleet/state/s343/g2274/`) unless marked RELAYED. Verdict: see `VERDICT.md` (first line).

## What lands

- Branch `b2270/x128-n2-round2` at `f4c2dadf8a3df39d22821607da5339df91107fa6`, ONE commit, one parent `07afc5fc`
  (PR 85, main at the gate's last read 00:58), tree `471202196f6d55a5d43e3d9817bed1fe01af3e4b` (863 files), 5 rows all
  M: `packaging/linux/boot.sh` (280 lines, `8d6878eb...`), `backup.sh` (89, `ee4fea0a...`), `compose.json` (40,
  `b63f3d72...`), `packaging/linux/README.md` (154, `7643da6c...`), `deploy/azure/README.md` (111, `1618e9d9...`);
  each byte-equal to the frozen `apply2270.py` (`d3eae2f8...`) run by the gate over BASE's files. Message the kit's
  `commit-message.txt` byte for byte.
- The boot gives the managed identity's bearer token to curl as its configuration on standard input (one `header =`
  line written by the shell's builtin `printf`), never as a process argument, and refuses a token outside letters,
  digits, dot, dash and underscore; the metadata calls carry `--noproxy '*'`; the backup PUT carries `If-None-Match: *`;
  `db` mounts `/run/datasec-suite/db` (its password alone), the server's `kv/` holds the TLS certificate and key only;
  the template README says the OS disk's storage type and the boot text are checked over the compiled template, not in
  what-if's answer.
- Checked: boot cells 16 of 16 (23 controls), static checks 14 of 14 (43 controls), both re-run by the gate from copies
  of the lane; the gate's 31 probes (no token in any fake's environment, control fires; 27 hostile tokens refused across
  the boot's two tokens and the backup's; a JWT-shaped token passes); the compiled template differs from main's build
  in exactly 4 leaves (`metadata._generator.templateHash`, `variables.$fxv#1`, `$fxv#2`, `$fxv#3`), rebuilt by the gate
  (green `1b038e5a...` = the round-1 what-if input, green2 `850c87ca...`); X126's eleven saved what-if answers all show
  the VM's customData as `'*******'` and no `osDisk.managedDisk`. No what-if, no az, A$0.
- macOS curl 8.7.1 measured by the gate (`--libcurl -`, `file://` only): `header = "..."` from `--config -` becomes the
  request header, and without the character check a quote plus newline in the token adds a second URL carrying the
  header. Ubuntu's curl UNMEASURED.
- Hosted push run of the head (run 46268793396): `HOSTED f4c2dadf...: PASS` at 3316 / 863 / 30 / 31 (control 3317:
  FAIL 4). Main `07afc5fc`: PASS at the same numbers (RELAYED, Tuesday's stamp S2).
- Decisions (RELAYED from the kit's Stamp S4): Q1 "a" and Q2 "a" in words; Q3 the stdin form; Q4 root ownership; Q5 I4
  and I5 taken, I1 and I2 limits; Q6, Q7 as stamped. ANSWER-1 (Tuesday's): the two README hashes of THE CHANGE
  corrected to the frozen tool's output. Every choice is the coordinator's.

## Deviations to record

- **Q1, a folder of one, not the finding's literal single-file mount.** `db` mounts `/run/datasec-suite/db`, which
  holds `postgres-password` alone. Reason (the kit's D5): Docker's short bind form creates a missing source as a folder
  (RELAYED, Docker's documentation; UNMEASURED here), so at a reboot Docker could make `.../postgres-password` a folder
  before the boot restages `/run`, and the boot's `os.replace` of the file would then fail. The gate adds a second
  reason: a single-file bind holds the file's inode, so the boot's `os.replace` on a re-run (B08 restages) would leave
  the container on the old file (Docker bind semantics, RELAYED, UNMEASURED here). The deviation meets the finding's
  property: `db` reads no secret but its password (B15, S8).
- **Q4, root ownership.** `postgres-password` is `0400` owned `0:0` in a `0700` root folder (the kv files stay owned
  by `SUITE_APP_UID`). Whether the PostgreSQL image's entrypoint reads it as root before it drops to its own user is
  UNMEASURED (the deploy seat's first database start).
- **ANSWER-1 (Tuesday's):** the kit's two README prototype hashes (`1b226eb9...`, `8d5d1934...`) were the drafter's
  quarantined proto-1; the frozen tool gives `7643da6c...` and `1618e9d9...` (prose re-wraps and two words). The seat's
  P07 and P08 stand as written, failed by kit error.
- The seat's own (its STATUS DEVIATIONS, RELAYED): B10 c2/c3 counted FIRED only when the first failed predicate is
  `argv-token`; the landed "bearer masked in curl's arguments" predicate removed (the shape M2 removes); `parse()` made
  strict; S12 also decodes each `$fxv` leaf to its file; S1's range rule replaced by blob equality.

## Named limits (carried and new)

- I1 (not taken): E1's rule list is not pinned in the what-if judge; this round sent no what-if; S4 proves the eight
  rules over the compiled template.
- I2 (not taken): no `blkid -p` partition-table check; the disk step is byte-unchanged (round-1 probes P1 to P3).
- L1 (carried): what-if's answer on a changed customData is never measured (it masks it).
- L2 (carried): the cells run bash 3.2 on macOS against fakes; Ubuntu's bash and curl, Docker, the metadata service,
  Key Vault and Blob storage are UNMEASURED.
- L4 (new): the fakes see only the arguments of the programs they replace; unfaked programs are covered by S13's line
  rule and the gate's token-flow listing (the token reaches only bash builtins and curl's standard input).
- Gate Info (VERDICT.md I1 to I7): an in-place upgrade without a reboot would leave a stale `kv/postgres-password`
  (no VM exists); the README backup sentence on `If-None-Match` carries no source mark; a short README line; B16 covers
  the vault token only (the gate's probes cover the rest); the fake curl does not model escapes; `flat()` in the static
  runner drops empty containers; the kit hash error.

## Owed (each to its own lane; none the seat's)

- Lane N2 is closed by this round: no finding is owed to a third round.
- The deploy seat (its own kit, under its own az word): the create, the role assignments under the product owner's
  sign-in, the tarball upload, real digests, and the first boot's measurements below.
- The records lines for any later in-place update of a running VM (gate Info I1).

## The deploy seat's measurements (its brief's list; each UNMEASURED today)

1. Ubuntu 24.04's curl takes `header = "Authorization: Bearer ..."` from `--config -` (the first Key Vault GET answers
   200; the first blob GET answers 200).
2. `--noproxy '*'` on the metadata calls (the token answer arrives; no proxy is configured on the VM, RELAYED).
3. Blob storage's answer to `If-None-Match: *`: the first PUT 201; a second PUT of the same name refused (a conditional
   failure), never an overwrite.
4. Docker and the `db` folder at a REBOOT before the database holds data: Docker may start `db` before the boot
   restages `/run`; after the boot, `db` reads its password and the boot did not stop.
5. The PostgreSQL image reads the root-owned `0400` password file through `POSTGRES_PASSWORD_FILE` at its first
   start (Q4).
6. From round 1 (RELAYED, gate B2267): cloud-init reading the JSON body; apt over HTTPS with port 80 denied; the
   outbound deny against `169.254.169.254` and `168.63.129.16`, time sync with UDP 123 denied; Trusted Launch on
   `Standard_B2ls_v2`; blkid on the new empty disk (I2); the platform addresses under the deny.
