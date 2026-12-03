STARTABLE: YES for kit X231 (R0 and V-a) on the stamp. Kit X232 (R1, V-b, R2, R3) is NO until X226 and X231 are both READY; the tool's gate and precheck enforce that. The tool `az2552.py` is built and proven against its fake az only: NEVER RUN ON AZURE.

## BLUF
1. **The tool exists.** It is `az2552.py`, sha256 `755454e22c23cf284663da6e981b362beac575e527418213bd7b97e44e64654d`, 1996 lines, in `fleet/state/s372/d2552T/seat-tools/`. It loads `dep2339.py` (`d6b09c23...`) and `envsecret.py` (`53174619...`) by pin.
   - **Closed list:** 37 entries. Seven are writes, each allowed once and bound to its lane: `kv-admin`, `kv-storekey`, owner `ra-site-send`, owner `ra-site-listen`, `kv-azb2`, `upd2`, `boot-restart`. One is the boundary probe, 15 are refused by name, and 14 are reads.
   - **How a secret is written:** only by `--file /dev/stdin`. The tool compares the value in the set answer with what it sent, in-process, using `hmac.compare_digest`. It then removes the value from the answer before saving, masks it, and re-reads the saved files to check it is gone (`LEAK-CHECK`). A secret value found on argv exits 4.
   - **What the drafter ran:**
     - `--selftest`: `SELFTEST: 77 of 77 PASS`.
     - Dryruns against the fake az: x231 fire 24/24, x231 refuse 56/56, x232 fire 39/39, x232 refuse 47/47.
     - With the real az first on PATH, the dryrun exits 4 and nothing is created.
     - 11 of 11 mutants are KILLED, and the unmutated control passes.
2. **I split the lanes into two kits by when they may run, not into R and V.**
   - **X231** (`B2552TA`) touches only the vault and two role rows, so it can run tonight. If the owner sign-in fails, V-a still runs and R0 ends BLOCKED with a `NEEDS KAM` line (Q-T3 as answered).
   - **X232** (`B2552TB`) runs after X226. It writes R1's secret version and makes V-b's VM edit, both covered by ONE boot-unit restart. Then R2 runs on this Mac and R3 does one handshake, judged against the M577's pin. **V-b is drafted now:** X226 does not change its before-values, and the tool re-measures them on the VM.
3. **Two findings change the PLAN.**
   - **A bare `systemctl restart azbridge` (PLAN R1) would keep the OLD config.** Only the boot fetches `azbridge-config` (`packaging/linux/boot.sh:246`, `:252`). The tool refuses `azb-restart` by name and uses the boot unit's restart (`Type=oneshot`, `cloud-init.yaml:56`-`:60`).
   - **X226 and X231/X232 share the agent login folder,** so one seat's `logout` ends the other's session. The gate refuses X226's pane beside either kit.

## Facts (instruments; OXPd `main` `b7757fef` read at 18:41:17. Main moved to `0b61c05f` by 19:05:17: pull request 160, 8 files, all under `src/Datasec.Suite.Panel/Apps/UniversalPrint/`, `src/Datasec.Suite.UniversalPrint/` and `tests/`, by `gh api compare`. None of them is a pinned path)
- **Names.** All MEASURED.
  - X129's `hybridConnectionNames` holds `lab-to-site`, `lab-to-server` and `lab-admin` (masked print of `.tools/b2278-x129/deploy.parameters.json`).
  - `namePrefix` is `oxpd2-mock`. The bicep names the vault `'${namePrefix}-kv'` (`deploy/azure/main.bicep:355`) and the namespace `-relay` (`:257`).
  - dep2339 pins the same names, `NS`/`KV` (`dep2339.py:89`, `:91`).
- **Principals.** Both RELAYED.
  - VM identity `e961a342-ef0e-4260-834f-38f4bd9880d2`: X143 STATUS `:186` (the undo line) and `:91`.
  - Lab principal's service-principal object `cd0bf5e2-8faf-41d3-94ea-7e68b729c44a`: X150 STATUS `:202`. The appId is `81d0ea73-bc01-446d-9520-452798225adc` (`tun2375.py:84`).
- **CLI 2.92.0, installed.** MEASURED by `sed -n`.
  - `secret set` returns `"value"`: `keyvault/_transformers.py:208`-`:217`.
  - `--file` is read with `open(file_path, 'r')` (`_validators.py:92`).
- **Boot.**
  - `stage_secrets` runs `:189`-`:231`, `log secrets ok "$# staged"` (`:231`).
  - `value.encode("utf-8")` (`:44`).
  - Disk skipped "already mounted" (`:166`-`:167`).
  - `compose up -d` (`:272`).
  - `boot.sh` sha256 `dcaece3c...` equals vm2547's `BOOT_PIN`.
  - `compose.json` sha256 `b63f3d72...`, and `json.dumps(indent=2)+"\n"` of it equals the file (so upd2's edit changes no formatting).
- **Server.**
  - `PanelDevice(string Serial, ...)` (`Panel/PanelDevices.cs:16`).
  - The printer address's host must equal `Host` (`:120`-`:128`).
  - `Secrets:RootFolder/Partition/KeyFilePath` (`ServerHost.cs:82`-`:87`).
  - 503 when the store fails before the body (`Oxpd1/AgentRoute.cs:16`-`:17`, `:49`).
- **The serial.** `.tools/b2044/logs/r03b-device-info-2004.out` holds one `deviceSerialNumber` of length 10, sha256 `f50ea2425e34...`. I read it in-process and never printed it.
- **X142's azbridge text** is 8 lines, sha256 `77f4c9fe...`. It holds no key (`grep -c -i -E 'key|sas|secret|password'` printed 0; control `lab-to-server` printed 1). The new text appends 4 `LocalForward` lines: sha256 `3c95c74d...`, 387 characters.
- **Grant rows** (`awk NR==`): `EXPIRING-GRANTS.md:9` (15:59:23), `:16` (owner steps), `:18` (printer, admin credential), `:26` (group).
- **Routing and model.** G1 is `fleet/specs/model-routing.md:108`. The model `claude-opus-5-5` is at `models_latest.json:17`.
- **X numbers.** The briefs list ends `X228`, `X229`, `X230`, so X231 and X232 are free (MEASURED by the commission's `ls | grep -o` line).
- **Ports.** None assigned and none needed: R2 is a RemoteForward and binds no local port. R3 runs on the VM.

## The chain (each step's inputs exist at BASE or come from an earlier step)
| Kit step | Inputs | Made by |
|---|---|---|
| X231 4 precheck-a | `kv-1`, `roles-1` answers | X231 Step 4 reads |
| X231 5-6 kv-admin, kv-storekey | `prea` record; `envsecret.py` + Tuesday's `.env` (by NAME); generated key | Step 4; BASE |
| X231 7 ra-site-* | `prea`; the owner folder's existing sign-in | Step 4; BASE (UNMEASURED validity) |
| X232 4 precheck-b | X231's 2 secrets + 2 rows; X226's VM at main | X231; X226 |
| X232 5 kv-azb2 | `preb`; pinned text | Step 4; the tool |
| X232 6 upd2 | `preb`, `match-kv-azb2`; serial file; pinned compose text | Steps 4, 5; BASE |
| X232 7 boot-restart | `upd2` record | Step 6 |
| X232 8 svccheck | `boot` record; jv/jl/ja/hs reads | Step 7; Step 8 |
| X232 9-11 jt-ctl, R2, sitecheck, pincheck | `svc` record; `<AZB>` binary + lab cert PATH | Step 8; BASE (X145 lane) |

## D-decisions (Tuesday's defaults)
- **D-T1:** two kits split by timing (X231 tonight; X232 after X226).
- **D-T2:** one boot-unit restart for R1 and V-b, never a VM restart, never a bare azbridge restart.
- **D-T3:** the MATCH comes from the set answer, never from a `secret show`.
- **D-T4:** the run-command scripts are root-prefixed by `X232_ROOT` (unset on the VM: an empty prefix). This is boot.sh's own `SUITE_ROOT` pattern, so the fake can run them in a sandbox without rewriting paths.
- **D-T5:** the serial is read in-process and travels only inside upd2's script on az's argv (kit Q4).

## Questions for Tuesday (each with its default)
- **Q-T1 (STOP-CLASS): stamp S8 of both kits.** Default: `755454e2...`, after re-running `--selftest` (`SELFTEST: 77 of 77 PASS`), `list` and the four dryruns, with `<d>/fake` first on PATH. Optionally also run `mutants_az2552.py`.
- **Q-T2: X231 Q2 (R0 without his sign-in).** Default: V-a runs; R0 is BLOCKED and carded only on `IDENTITY: FAIL` in owner mode, which matches your Q-T3.
- **Q-T3: X232 Q2 and Q3 (the device entry; R2 and R3 in this kit).** Default: yes to both.
- **Q-T4: the ledger row on a refused run-command write.** This behaviour is inherited from vm2547: az's rc is 0 even when the VM script refuses. Default: post the upd2 and restart board lines only after their judges pass. The kit says so.
- **Q-T5: X232 and the device seats.** X227 and X228 can never run beside X232 (R2 and R3 touch the lab azbridge and the printer). Default: X232 runs after X228 or on the next window, never inside his Friday window unless you schedule it there.

## NEEDS KAM
None as a choice. His sign-in in the owner folder is an ACTION, and only if X231's owner `account-show` fails (as you answered Q-T3).

## UNMEASURED (each a NEVER-RUN-ON-AZURE risk named in the kits)
- Whether his owner sign-in is valid.
- The run-command scripts on Ubuntu: GNU `stat -c`, `ss -H`, `date -d`, `journalctl _SYSTEMD_INVOCATION_ID=`, `timeout`, `openssl s_client`. They ran only under macOS `/bin/sh` with shims.
- How long `systemctl restart` of the boot unit holds the run-command (image re-download and load).
- Whether Key Vault echoes the value: the CLI keeps it (MEASURED), and the service's echo is GENERAL KNOWLEDGE.
- Whether az's own command log under `AZURE_CONFIG_DIR` records answers. The value is never on argv.
- azbridge's `-R lab-to-site:192.168.8.157:7627` form on 0.16.1.
- Whether the VM's managed identity signs in as a Sender, and whether the NSG carries it.
- The store's parent-folder rule for `/run/secrets` and `/var/lib/datasec-suite/server` in the container.
- Whether a bad device entry stops the host at start (SERVICES would FAIL).
- Whether the agent route answers 503 today (DERIVED by B2548C; precheck-b requires it as the control).
- The lab principal's certificate ends 2026-12-30 (RELAYED, `CLARIFICATIONS.md:2212`).

## Outside the fences (disclosure)
- **Writes:** only the six `2026-12-03_B2552T*` files under `tuesday/briefs/` (the report, two kits and two sidecars, besides the commission already there) and scratch under `fleet/state/s372/d2552T/`. The scratch holds `seat-tools/` (the tool plus copies of the pinned `dep2339.py` and `envsecret.py`, taken from TUESDAY's `s371/d2548T` and `s334/d2171` copies), the dryrun folders, the mutants, `branch/`, `tools/fill2552t.py` and the `.out` files. Nothing in any project.
- **Commands and services:** git read verbs only. `gh api -X GET` under OXPd's `GH_CONFIG_DIR`. No az, device, printer, relay or tenant call: the only `az` executed was the tool's FAKE.
- **Credential:** no value opened or printed. I read the headers of `envsecret.py` and `dep2339.py`. The X129 parameters were printed with key-named values masked. The serial was read in-process for its length and sha256 only.
- **Hook refusal:** one `cp` that read from the project was refused by pathguard (a source path misread as a write target). I used TUESDAY's own copy of the same pin instead.

DONE B2552T: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2552T_DRAFTER-REPORT.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2552TA_SEAT-X231_oxpd2-relay-roles-and-vault-secrets.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2552TA_SEAT-X231_oxpd2-relay-roles-and-vault-secrets.md.measured /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2552TB_SEAT-X232_oxpd2-vm-lab-to-site-and-secret-store.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2552TB_SEAT-X232_oxpd2-vm-lab-to-site-and-secret-store.md.measured /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s372/d2552T/seat-tools/az2552.py
