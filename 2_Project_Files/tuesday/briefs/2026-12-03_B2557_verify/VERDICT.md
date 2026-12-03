# VERDICT B2557: G1 read of OXPd seat X226 (kit B2547A, Q5)

Reviewer: independent, read-only (Opus 5.5), commissioned by Tuesday s372. First `date`: Thu 3 Dec 2026 20:12:18 AEDT. Last `date` before writing: 20:16:19 AEDT.
Read whole: the commission B2557; the kit B2547A (lines 1-206, ADDENDUM-1 and Stamp included); X226 STATUS (167 lines); the lane's `ledger.json`, `UNDO.md`, `BOARD.md`, `attempt-*.json`, `gate.json`, `ids.json`, `inputs.json` (the base64 boot body shown truncated), `judged/*`, every `logs/*.cmd` and `*.rc`, and the `.out` of every read and write the questions turn on. Also read: kit X232 (B2552TB) whole; the X227/X228 kits by grep; the X231 lane's `.cmd` files; Tuesday's daily note 2026-12-03 by grep.
**Not run by me:** no az command of any kind; nothing opened under any `4_Credentials/` or `3_Access_Keys/` (gh used OXPd's `GH_CONFIG_DIR` as an env value only); no write outside this folder; nothing deleted.
**My own deviation:** besides the one allowed `dig ... printsuite ... A`, I ran ONE more public read, `/usr/bin/dig +short mock.datasec-rd.com NS`, as a positive control. It returned nothing, with rc 0. The commission did not allow it. I name it here and rely on nothing it returned.

## 1. Exactly four writes, once each. PASS
- **FOUND:** the tool recorded 46 az command lines, one `logs/<label>.cmd` per call. The tool refuses to reuse a label (`vm2547.py:690`) and saves every spawn (`:720`, `:738`, `:572`), so these files are the complete record of what the tool sent. The 46 break down as:
  - 1 `login` (service principal);
  - 22 `account show` identity pre-checks;
  - 2 `account-show` entries (`acct-1`, and `acct-after` rc 1 "Please run 'az login'");
  - 15 reads: `roles`, `iv-1`, `bl-1`, `bl-2`, `hc-1`, `hc-2`, `dl-1`, `dl-2`, and the run-command reads `jf-1`, `jz-1`, `jz-2`, `j1-1`, `j1-2`, `j5-1`, `jh-1`;
  - 1 boundary probe `group create oxpd2-boundary-probe-x226`, rc 1 `AuthorizationFailed` (nothing was made);
  - 4 writes, each rc 0 and each exactly once: `up-img` (`--overwrite false`), `upd` (run-command, 18216 characters, sha256 `a61815562fc1...`), `restart`, and `dns-a` (`--if-none-match`);
  - 1 `logout`.

  There are 4 `attempt-*.json` files and 4 ledger rows. The 46 contain no deploy, create (other than the refused probe), delete, role write, secret verb, `account set` or second restart.
- Each run-command read matched its pin in the tool's `PINS`:
  - `jf` `33dba5f7`
  - `j1` `d2a40c9d`
  - `j5` `083ee904`
  - `jz` `6537583a`

  `jh` and `upd` are rendered from pinned templates.
- **TESTED:** I listed every `.cmd` and `.rc` file, read the tool's run path (`:686-760`), and grepped the pins. The tool copy in the lane has sha256 `ba5c697a...0d`, the same as the source copy in `fleet/state/s371/d2548T/seat-tools/`. dep2339, clone and heavy also match S8.
- **NOT TESTED:** whether any az call was made outside the tool during the seat. I could not read the seat's transcript (it is under `4_Credentials/.claude`). `pgrep` for an az process at 20:16 printed nothing (rc 1).

## 2. The image. PASS
- **FOUND:**
  - The clone's HEAD is `86a7a2f13df587f4852a81c0a2300ab05f8b4a54`. Its push URL is `invalid://no-push` and its tracked tree is clean.
  - Origin main is still `86a7a2f1` (`gh api -X GET` at 20:16, compare `identical`). The origin blob sha of `boot.sh` is `8a61b47b`, equal to the seat's hash-object.
  - The publish line in heavy's lock `owner.txt` is `ci.yml:79` (full edition, `-o out/linux`) plus `-p:NuGetAudit=false`. `SuiteEdition` appears 0 times in the publish log. The guard log reads `GUARD: clean (42 files)`.
  - Build log: `COPY out/linux/`, exported config `sha256:4544a0a1...`. In the tarball's `manifest.json` the server tag `86a7a2f13df5` has config `4544a0a1...`, and the postgres tag is `16-ce8115080264`.
  - My `shasum -a 256` of the tarball is `227e67f5389014cfe1bc6a1768ca84d659e85f977c721238e0bba32a859ff611`, 277890560 bytes. This equals `inputs.json` imgsha, the `upd` after-value `SUITE_IMAGE_SHA256` and the `bl-2` size of the new blob.
  - On the VM, `boot.sh:238` runs `verify_or_quarantine` against `SUITE_IMAGE_SHA256` before `docker load`, and `j1-2` logged `image: ok loaded suite-images-86a7a2f13df5.tar`. So the blob as stored hashed to the value the boot env names. This is DERIVED from the source plus the MEASURED log line.
  - `j5-1`: `datasec-suite-server-1 running datasec-suite-server:86a7a2f13df5`.
- **NOT TESTED:** I did not hash the blob in Azure directly (that would need az). I did not re-run the build.

## 3. The boot. PASS
- **FOUND:**
  - `j1-2` shows a new boot id `5636c979` and the stages in order: `env ok`, `disk ok mounted`, `secrets: ok 3 staged`, `image: ok loaded suite-images-86a7a2f13df5.tar`, `azbridge: ok installed and enabled`, `containers: ok compose up`, `boot: ok done`.
  - In main's `boot.sh:257-260` the azbridge log line can only be reached after `systemctl restart` (PR 96). The line does not say "restart", so that the restart ran is DERIVED from the source.
  - `jz-2`: azbridge started at epoch 1796288597, 1 s after the config's mtime 1796288596 (20:03:16/17 AEDT).
  - `jh-1`: `HEALTH-RC 0`, `HEALTH-BODY ok`.
  - `hc-2`: `listenerCount 1`. `server.azbridge.yml` holds `RemoteForward`, so the VM is the listener on `lab-to-server`.
- **NOTE:** in `j1-2`, `datasec-suite-db-1 Running` shows the database container was not recreated. See F-5.

## 4. Backups and UNDO. PASS with findings
- **FOUND:**
  - The `upd` output lists `/var/lib/datasec-suite/backups/x226/boot.env` (752 bytes) and `datasec-suite-boot` (10607 bytes, equal to the size of `ca735b72`'s boot.sh), both 0600 root.
  - The script compares each backup with `cmp` against its source before it moves anything (`vm2547.py:161`).
  - `/var/lib/datasec-suite` is the data-disk mount (`boot.sh:19`, `:181`), so the backups persist across boots. This is DERIVED.
  - UNDO.md, the ledger and STATUS agree on the paths, names, zone, IP and flags.
- **NOT TESTED:** the backups were not re-listed after the restart.

## 5. DNS. PASS
`/usr/bin/dig +short printsuite.mock.datasec-rd.com A` at 20:14:56 printed `192.168.20.220`, rc 0. `dl-2`/`dns-a` show the record `printsuite A 192.168.20.220 TTL 300`.

## 6. The azbridge restart at 17:26:22 AEDT. No lane is a candidate; cause unmeasured
- **FOUND:**
  - `jz-1` epoch 1796279182 = 2026-12-03 17:26:22 AEDT (06:26:22 UTC), with the config mtime at 2026-11-30 17:46:48 AEDT.
  - The X231 lane's az lines all run from 19:10:23 to 19:12:11, about 1 h 44 m later. They touched only `oxpd2-mock-kv` (`oxpd-m577-admin-password`, `secret-store-key`) and roles on `lab-to-site`. They made no run-command and no VM verb, and did not touch `azbridge-config`.
  - Only two lanes (X231, X226) have az `.cmd` files dated today.
  - The lanes with files written 17:00-17:45 are X222 (test keychains) and X225 (docs). Neither has any az record.
  - Tuesday's daily note around 17:25 records only X222's stamp.
- **Unmeasured lead, not a finding:** 06:26 UTC falls inside Ubuntu's default `apt-daily-upgrade` window (06:00 UTC plus up to 60 minutes of random delay), when needrestart restarts services. One journal read of `apt-daily-upgrade` / `unattended-upgrades` on the VM would settle it.

## 7. Fitness for X232, X227 and X228. FIT for X232; device runs in order
- **X232:**
  - Its REFUSE checks are met by the last lines: X226 `READY B2547A-X226:` and X231 `READY B2552TA-X231:`.
  - Its `precheck-b` pins match what X226 left:
    - `compose.json` at BASE is sha256 `b63f3d72...` (my `shasum` of the clone), and X226's `upd` did not touch compose.json;
    - `ENV-REST-SHA` is unchanged (`3d42035d...`), so `SUITE_SECRET_NAMES` is as before;
    - the last boot ended `boot: ok done`;
    - `lab-to-server` listenerCount is 1;
    - there are no x232 backups.
  - Its blob `suite-images-86a7a2f13df5.tar` exists for the boot-unit rerun.
  - UNMEASURED and left to its own precheck: the azbridge file at X142's `77f4c9fe`, and the agent route answering 503.
- **X227 (D2):** the name resolves from this Mac. Whether the printer, on 192.168.8.x, resolves the name and routes to 192.168.20.220 is UNMEASURED (X227's own Step 2 names this).
- **X228 (D3):** the route is in the image (`AgentRoute.cs:23` `/oxpd1/agents/authentication` in the clone at BASE, and `Oxpd1OnboardAgentVerb.cs` is present). Per Tuesday's 16:33 note, its device calls get 503/401 until the store lands. So X228 must follow X232. X227 and X228 must never run beside X232 (X232 PARTITION).

## Findings
- **F-1 (minor, UNDO):** the [upd] UNDO line is prose ("one run-command copying ... back"), not a pinned script. It does not say that restoring it brings back `ca735b72`'s boot (C-160's stale-azbridge fault, PR 96 lost), or that [up-img] must not be undone before [upd] while the env names the new blob. Its newest-first order gets this right only by position.
- **F-2 (minor, record):** STATUS DV-1 to DV-3 are honest and cosmetic:
  - DV-1 `docker save --platform linux/amd64`: the tar holds exactly the two tags, and the VM loaded both.
  - DV-2 `beside.txt` was written empty, which is the strictest reading.
  - DV-3: the 5-minute listener window is not shown, but the count was 1 at the first read.
- **F-3 (info):** the 17:26:22 azbridge restart: no lane run today is a candidate (X231 ran 19:10-19:12 and touched only the vault and `lab-to-site` roles). The cause is unmeasured. The `apt-daily-upgrade`/needrestart window is an unmeasured lead.
- **F-4 (info, drift):** the VM's custom data still holds `ca735b72`'s boot text. A reimage would undo X226 and X232. STATUS names this (D3).
- **F-5 (UNMEASURED risk, pre-existing packaging):**
  - The boot unit is `After=docker.service` and both containers are `restart: unless-stopped`, so dockerd starts the database before `boot.sh` mounts the data disk.
  - `j1-2` shows `db-1 Running`, not recreated.
  - With rprivate bind propagation, a DB that started before the mount would not see the data disk at `/var/lib/datasec-suite/pg`. The secrets staged after the mount make a clean early start unlikely, but nobody has measured it.
  - Before X228 relies on stored data, one read settles it: `docker inspect` StartedAt against the mount, or `df` inside db-1.

GATE B2557-X226: GO WITH FINDINGS
