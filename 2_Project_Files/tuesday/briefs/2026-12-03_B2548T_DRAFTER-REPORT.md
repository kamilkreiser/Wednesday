STARTABLE: YES for kit X226 Part B's tool. `vm2547.py` is built and its selftest passes 71 of 71; it has NEVER RUN ON AZURE. Kit X226 now carries ADDENDUM-1, which names the tool's sha256 `ba5c697afe5d2dcd65845979ced84155bdecb5baff9ea81f39692e5ce14b6a0d` for Stamp S8. Part B can start once Tuesday re-runs the checks and stamps.

Drafter B2548T, lane T only (commission B2548). First `date` at writing: `Thu  3 Dec 2026 16:13:27 AEDT`; last: `16:32:42 AEDT`. Read-only: no Azure, device, printer or tenant call, no `az` process started, no write in any project folder.

## BLUF
1. **The tool.**
   - Path: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2548T/seat-tools/vm2547.py`, sha256 `ba5c697a...`.
   - It sits beside `dep2339.py` (pin `d6b09c23...`, loaded by pin and never edited).
   - It holds a closed list of 29 entries: 4 writes (`up-img`, `upd`, `restart`, `dns-a`), 1 boundary probe and 11 refused names.
   - Every write runs once. Each write needs the judge before it to have passed. Each is preceded by the gate and `account show`, which must show the pinned tenant `ec01829b`, subscription `a6b8fe11` and the agent's appId.
   - `--resource-group`, `--subscription`, the storage account, the zone, the VM name and every `--ids` are closed to `oxpd2-dev-rg`.
2. **The run-command update (`upd`).** It is rendered from a template pinned by sha256, which carries seat X129's three before values. It:
   - checks the boot script equals the one `jf` read;
   - backs up both files to `/var/lib/datasec-suite/backups/x226/`;
   - builds the new boot script from base64 and checks it against `BOOT_PIN` (main `7618be4a`'s `boot.sh`, `dcaece3c...`);
   - rewrites ONLY the three keys through a temp file, proving the rest of the env unchanged by sha256 and line count;
   - moves both files, then prints the after values.
3. **The DNS record.** `dns-a` is `network dns record-set a add-record ... --record-set-name printsuite --ipv4-address <mac> --ttl 300 --if-none-match`. `<mac>` must be a private IPv4 address equal to `ipconfig getifaddr en0` at `prep`.
4. **The proof, all MEASURED against the fake az, never Azure:**
   - `plan` prints every az command and sends nothing: `PLAN: 44 az commands (4 writes), nothing sent`.
   - `dryrun fire` ran with the fake az first on PATH, main's real `boot.sh` and the real mock root. Result: `DRYRUN fire: PASS (35 of 35 ...)`, with each write reaching az exactly once.
   - `dryrun refuse`: `DRYRUN refuse: PASS (43 of 43 ...)`. No refused call reached az.
   - `dryrun` with the real az on PATH exits 4 and creates nothing.
   - Seven mutants are all KILLED; the control passes 71 of 71.
5. **The addendum.** ADDENDUM-1 is inserted in kit X226 before `## Stamp`; nothing above it changed (`cmp` of the 24636-byte prefix). It covers:
   - the S8 values;
   - the commands in THE WORK's order;
   - the refusals;
   - the proof;
   - seven deviations D-T1 to D-T7;
   - what is UNMEASURED;
   - Q-T1 to Q-T4.

   The 46 new claims are measured in the sidecar. `stamp_check.py` on the kit: `101 claims, 101 measured`, rc 0.

## Facts re-measured (instruments)
- **Main and the open PRs:**
  - Main is `7618be4a72fc65490a870514d7034c66f4e7b256` (`gh api -X GET .../git/ref/heads/main`, 16:13). It is unchanged since Tuesday's read.
  - PRs 155 and 156 are `open`, not merged (`gh api pulls/N`).
  - Each touches 3 files and no `packaging/` or `deploy/` path (`gh api pulls/N/files`, all six names printed).
  - PR 155 touches `.github/workflows/ci.yml`, which is kit A2's line source.
- **The boot script:**
  - Main's `packaging/linux/boot.sh` (GitHub raw at `7618be4a`) has sha256 `dcaece3c...5bae0d`. It equals B2547's scratch copy (`cmp`).
  - X129's clone `boot.sh` has sha256 `8d6878eb...0af3e3`.
- **Boot env and paths:**
  - The boot env keys and paths are `boot.sh:17`, `:24` and `:116`-`:124`. `stage_image` fetches `images/$SUITE_IMAGE_BLOB` and `check_word` allows `suite-images-<sha12>.tar`.
  - The unit and files are at `cloud-init.yaml:28`, `:49` and `:56`.
  - Compose maps `127.0.0.1:443:8443` (`compose.json`), which is why `jh` uses `--resolve ...:443:127.0.0.1`.
- **X129's parameters** (masked print of `deploy.parameters.json`):
  - `storageAccountName = oxpd2mocksrvbkp`
  - `publicDnsZoneName = mock.datasec-rd.com`
  - `imageBlobName = suite-images.tar`
  - `imageSha256 = 91017ae7...`
  - `serverImage = datasec-suite-server:ca735b72b521`
  - `postgresImage = datasec-suite-postgres:16-ce8115080264`

  `main.bicep:67` has `serverHostLabel string = 'printsuite'`. `main.bicep:573`-`:590` shows the storage account with shared key off and network `Allow`.
- **The mock root** `.tools/ca-ceremony-20261201/public/root.crt`:
  - file sha256 `650c9e06...`;
  - 1 `BEGIN CERTIFICATE` and 0 `PRIVATE`;
  - SHA-256 fingerprint `49:0B:69:5D:...`, matching C-155 (`openssl x509`).
- **Azure CLI 2.92.0** (`/opt/homebrew/bin/az` symlink). Read from its installed source, never run:
  - `storage blob upload --overwrite` defaults to False and fails with ResourceExistsError (`_params.py:1127`-`:1150`).
  - `network dns record-set a add-record` accepts `--ttl` and `--if-none-match` (`_params.py:327`-`:335`).

## D-decisions (the drafter's; each a default in the addendum)
- **D-T1** A `prep` step is added before Step 4. It binds BASE, `<mac>` and Part A's outputs into `inputs.json`, so the writes take nothing typed.
- **D-T2** `--overwrite false` is explicit.
- **D-T3** `--if-none-match` on the A record.
- **D-T4** `upd` builds both new files, then moves both.
- **D-T5** `jh` writes the PEM to a `/run` temp file, which is never deleted.
- **D-T6** `jz` reads the config path from the env and never prints it.
- **D-T7** `dns-a` waits for boot, services and listener.

Not adopted: dryrun through `PATH` for the real run. The real mode uses only `/opt/homebrew/bin/az`; PATH is used only in `dryrun`, which refuses the real az.

## Inputs table (each produced earlier or present at BASE)
| Input | Produced by |
|---|---|
| `<lane>/out/boot.sh` | kit Part A, A5 |
| `<lane>/out/suite-images-<sha12>.tar` | Part A, A4 |
| BASE | Stamp S2 |
| `<mac>` | Stamp S7, and `en0` at `prep` |
| `inputs.json` | `prep` |
| `ids.json` | `ids` (X112 STATUS line 33, as dep2339) |
| `beside.txt` | Step 0, from Stamp S2 |
| the boundary proof | `outside` |
| `pre` | `precheck` (jf, blob-list, dns-list) |
| `blob` | `blobcheck` after `up-img` |
| `upd` | `updcheck` |
| `boot` | `bootcheck` after `restart` |
| `svc` | `svccheck` |
| `listen` | `listencheck` |
| `dns` | `dnscheck` after `dns-a` |
| the root PEM | the project's public `root.crt` by pin |

## Questions for Tuesday (each with a default)
- **Q-T1 (S8):** stamp `ba5c697a...` after re-running `--selftest`, `list`, `plan` and both `dryrun` paths (the commands are in the addendum). Default: yes.
- **Q-T2:** if main moves `packaging/linux/boot.sh` before the stamp, `prep` refuses it and the tool needs a new build (a new `BOOT_PIN`). PRs 155 and 156 do not move it. If PR 155 lands first, re-read A2's `ci.yml` lines. Default: re-read at the stamp.
- **Q-T3 / Q-T4:** keep D-T2 and D-T3; accept the D-T4 order. Default: yes.

## UNMEASURED
- The Azure limit on a run-command script of 18216 characters.
- The shell RunShellScript uses (the scripts are POSIX `sh`).
- GNU `stat -c`, `date -d` and `sha256sum` on the VM. The sandbox ran macOS `/bin/sh` with shims, not Ubuntu.
- The real `dns-list` key names (the judge accepts either case).
- Whether the agent holds Storage Blob Data Contributor on `images` (R6 RELAYED from `az2278.py`'s role table). `roles-rg` prints it; a refusal is a STOP.
- The 4096-byte run-command output limit (the tool warns at 4000).

## Outside the fences
- **Written:**
  - the tool, the fake az, the mutant runner and every scratch file, all under `fleet/state/s371/d2548T/`;
  - `dep2339.py`, copied (`cp -n`, pin verified) beside the tool for testing;
  - kit X226 (ADDENDUM-1 inserted before `## Stamp`, by a temp file and `os.replace`; the pre-addendum copy is kept as `d2548T/kit-X226-before-addendum.md`);
  - 47 lines appended to its `.measured` sidecar;
  - this report.
- **Read in the project:** X129's `deploy.parameters.json` (masked), X129's clone `boot.sh`, the public `root.crt`, and X112's STATUS line 33. Nothing under `4_Credentials/` or `3_Access_Keys/` was opened.
- **`gh`:** GETs only, under OXPd's `GH_CONFIG_DIR`.
- **Selftest temp folders:** left in `/var/folders/.../T/b2548t-vm2547-selftest-*`, never deleted.
- **A stray process:** one earlier recursive `grep` over `fleet/state` was moved to the background by its timeout (task `bafbc6jv2`, read-only).

DONE B2548T: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2548T/seat-tools/vm2547.py /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2547A_SEAT-X226_oxpd2-vm-server-to-main.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2548T_DRAFTER-REPORT.md
