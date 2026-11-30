GATE B2330: GO WITH FINDINGS on X140 (B2328)

G1 read (Opus, read-only), 15:56 AEDT 2026-11-30. I read these whole: the kit B2328 (151 lines), the STATUS `2026-11-30_B2328_X140_STATUS.md` (166 lines), the lane's `ledger.json`, `UNDO.md`, `BOARD.md`, `ids.json`, `principals.json`, the docstring of `gate/az2328.py` (lines 1-61) and its `do_bootcheck` and `do_jtcheck` (640-722), and every `logs/*.cmd`. I read the raw answers the asks rest on. I ran no az command, used no network, and opened nothing under `3_Access_Keys/` or `4_Credentials/`. Scratch (the positive controls): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s348/d2330/control/`.

## Ask 1: the writes (PASS)
- `ledger.json` holds exactly 2 rows: `kv-ca-tls` and `restart`, each `monthly 0.0`.
- **The two secret versions.** `logs/ra-kv-ca-tls-x140.out` shows `CMD: az keyvault secret set --vault-name oxpd2-mock-kv --name server-tls-key-pem --file /dev/stdin --encoding utf-8 --output none  (value on standard input)` with `RC 0`, then the same command for `server-tls-cert-pem` with `RC 0`. It ends `LEDGER: 1 writes by this lane; A$0.00/month new; the environment A$88.54 of A$120`. `logs/kv-ver-cert-b.out` shows the new version `server-tls-cert-pem/2f9e1967422d4b498dd086e9d8dc114a`. `logs/kv-ver-key-b.out` shows the new version `server-tls-key-pem/1837a13c14a943a4962b223384d4b446`. Both are `enabled: true` and `created 2026-11-30T04:43:44+00:00`. Each secret has 2 versions; the `-a` reads before the write had 1 each.
- **The one restart.** `logs/restart.cmd` is `vm restart --resource-group oxpd2-dev-rg --name oxpd2-mock-vm-server`. `restart.rc` is 0 and `restart.out` shows `"status": "Succeeded"` (04:44:06 to 04:44:36 UTC).
- **No recreate.** There is no `recreate.*` file in `logs/`.
- **Every az command in the run logs** (TESTED by `grep -h '^CMD: '` over `logs/*.out`, `sort | uniq -c`):
  - account show
  - the refused `group create` probe
  - kv list and list-versions
  - the two secret sets
  - login and logout
  - res-list and roles-rg (reads)
  - vm get-instance-view
  - the one vm restart
  - 7 `vm run-command invoke`: J1 ×2, J4, J5 ×2, JT ×2, all allowed by the kit's OWNED PATHS (iv)
  
  None of these is a delete, purge, show, download, set-attributes or role write.
- **Names used.** Every `--resource-group` names `oxpd2-dev-rg` (13 uses) and every `--vault-name` names `oxpd2-mock-kv` (8 uses). There are 0 hits for `oxpd2-ca*`. The only name outside `oxpd2-dev-rg` is the refused probe `oxpd2-boundary-probe-x140`, which the kit allows.
- `before.out` and `after.out` are both 14510 bytes (the seat's program printed SAME-NAMES PASS). `_quarantine/` is empty.

## Ask 2: P2, the key (PASS on substance; see F1)
- **TESTED.** I ran `/usr/bin/grep -r -l -i -F` for each of the four headers over the lane (239 files) and separately over the STATUS. The positive controls were synthetic files in my scratch, `control/c1..c4.txt`, one per header (c2 in lower case). Each control was found (rc 0). The negative file `neg.txt` was not listed.
- **The lane.** `BEGIN RSA PRIVATE KEY`, `BEGIN EC PRIVATE KEY` and `BEGIN ENCRYPTED PRIVATE KEY` each return rc 1 (0 files). `BEGIN PRIVATE KEY` finds 1 file, `gate/az2328.py`. Line 459 is the tool's own shape check, `re.fullmatch(r"-----BEGIN PRIVATE KEY-----\n[A-Za-z0-9+/=\n]+...`, which is code and not a key. The logs, outs and records have 0 hits.
- **The STATUS.** The STATUS has 1 hit: line 133 quotes the seat's own search string (`` `-----BEGIN PRIVATE KEY` / `-----BEGIN RSA PRIVATE` ``) in prose. No line in the STATUS starts with `-----BEGIN` (`grep -c -E '^-----BEGIN'` = 0).
- **Base64 sweep.** A plain grep would not see a key inside base64, so I decoded every base64 run of 200 or more characters in every lane file. Only `jt-before.cmd` and `jt-after.cmd` decode to PEM, and they hold `CERTIFICATE` blocks only, with no `PRIVATE`. Their DER sha256 values are `490B695DE249AA72` (root) for `root.pem`, and `490B695DE249AA72` plus `F7B75F7EB110695F` for `bundle.pem`. These are all public pins. The two JT commands are byte-identical (`cmp` rc 0).

## Ask 3: the control and the after (PASS; CHAIN-SERVED is right)
- **Before** (`logs/jt-before.out`): `HEALTH-ROOT 000`, `CURL-ROOT rc 60`, `SERVED served-1 sha256 Fingerprint=04:21:31:ED:B0:34:0D:64:...`, `issuer=CN = printsuite.mock.datasec-rd.com`, `Verify return code: 18 (self-signed certificate)`. The mock-root client was REFUSED. `logs/jtcheck-before-x140.out` reads `JT jt-before CONTROL OLD-CERT`.
- **After** (`logs/jt-after.out`): `HEALTH-ROOT 200`, `CURL-ROOT rc 0`, `BODY-ROOT ok`, `SERVED-COUNT 2`, `SERVED served-1 sha256 Fingerprint=50:DE:F2:07:A5:5B:09:BB:76:24:...`, `SERVED served-2 sha256 Fingerprint=F7:B7:5F:7E:B1:10:69:5F:6D:0D:...`, `Verify return code: 0 (ok)`. The mock-root client was ACCEPTED.
- **The tool's rule** (`az2328.py:714-716`): PASS CHAIN-SERVED needs openssl present, a TLS answer, a served leaf equal to `der:leaf`, `croot == "0"`, `hroot == "200"`, a body starting with `ok`, `count == "2"`, `served[1] == der:issuing` and `verify == "0"`.
- **My check.** I re-derived the values from `jt-after.out` with my own parser. It returned rc 0, JT-END present, insecure 200, croot 0, hroot 200, body ok, count 2, verify 0, openssl True. The served values were `50def207a55b09bb7624c6576008de2fb801b3a1e88e47af3bce9e8facfface8` and `f7b75f7eb110695f6d0dc00b1632dac51d177f5f22427757873f4455dc64c76b`, equal to the pins at lines 86-87. Every condition holds, so CHAIN-SERVED is correct.

## Ask 4: the boundary probe and the logout (PASS)
- **The probe.** `logs/outside.rc` is 1. `logs/outside.err` reads: `ERROR: (AuthorizationFailed) The client '0e657a70-...' with object id '09f44963-bc95-416e-9314-9dccf9ef13f9' does not have authorization to perform action 'Microsoft.Resources/subscriptions/resourcegroups/write' over scope '/subscriptions/a6b8fe11-.../resourcegroups/oxpd2-boundary-probe-x140'`. Line 43 of `logs/ra-outside-x140.out` reads `BOUNDARY: REFUSED AS REQUIRED (AuthorizationFailed, object id 09f44963...)`.
- **The logout.** `logs/logout.rc` is 0. `logs/ra-acct-after-x140.out` shows `CMD: az account show --output json  (must FAIL after the logout)`, `RC 1`, `ERROR: Please run 'az login' to setup account.`, then `LOGGED-OUT: PASS`.

## Ask 5: the product owner's sign-in folder (PASS)
- **TESTED.** `grep -r -n -E '4_Credentials/\.azure($|[^-])'` over `logs/` and the lane's records returns rc 1 (0 hits). Control: `4_Credentials/.azure-oxpd2-sp` appears in 25 log files.
- All 49 `ENV:` lines read `AZURE_CONFIG_DIR=<project>/4_Credentials/.azure-oxpd2-sp`.
- In the tool source, `CFG` (line 67) is the only folder path. The selftest at line 1060 asserts that the source has no `4_Credentials/.azure"` path.

## Ask 6: FOR RECORDS (accurate)
- **Matches the logs:**
  - Both secrets got one new version each, key first, on stdin, `--output none`.
  - Leaf `50DEF207A55B09BB`, then issuing `F7B75F7EB110695F`.
  - One restart, and the boot staged the files: `j1-b.out` holds `secrets: ok 3 staged`, `containers: ok compose up`, `boot: ok done`.
  - CHAIN-SERVED, and `/health` 200 `ok` with the root alone, on the VM.
  - The old versions `8c5e5943...` and `0906a093...` are still listed and enabled.
  - A$0, and no delete verb was run.
  - The new version ids and timestamps match `kv-ver-*-b.out`.
  - The two JT folders `/tmp/x140-jt.YYIt7M` and `/tmp/x140-jt.CUXEbW` match the JT outputs.
- **"Unused" (the old versions)** is DERIVED, not read. The boot reads the latest version, and the VM serving the new leaf supports it. It is acceptable as written.
- **"Read from its one file ... never on an argument, a log or another file"** is consistent with the `.cmd` files and the P2 sweep. The in-process read itself can only be verified by code reading, not by a log.

## Findings (none blocks)
- **F1. The literal header count is 1, not 0.**
  - FOUND: `BEGIN PRIVATE KEY` matches `gate/az2328.py:459` (a regex) and STATUS:133 (prose quoting a search string).
  - TESTED: grep -r -l -i -F with 4 positive controls, plus the base64 decode sweep.
  - HOW: neither hit is a key. Judged PASS on substance. A future kit could state that the tool source and quoted search strings are expected hits.
- **F2. Some judge outputs are not saved in the lane.**
  - FOUND: `bootcheck` (j1-a, j1-b), `jtcheck ... jt-after after` and `ledger` left no file in `logs/`; only `jtcheck-before-x140.out` exists. The STATUS quotes for `BOOT j1-b: OK`, `JT jt-after PASS CHAIN-SERVED` and `LEDGER: 2 writes` therefore rest on the seat's terminal.
  - TESTED: `ls logs | grep jtcheck` gives 2 files, both for jt-before.
  - HOW: I re-derived all three from the saved raw answers (`j1-b.out`, `jt-after.out`, `ledger.json`), and all three agree. A later kit could have the seat tee every judge into `logs/`.
- **F3. The bootcheck header and its code disagree (the seat's D-2, confirmed).**
  - FOUND: the header says "no `failed`". The code (`az2328.py:647`) matches only `datasec-suite-boot: \S+: failed`. `j1-b.out` holds 1 `failed` (`failed adding user 'azbridge', exit code: 9`, from dpkg's own script). Every `datasec-suite-boot:` step line is ok or skipped.
  - HOW: the OK reading is correct by the code, and the seat named the gap. Fix the wording in the next tool.
- **F4. The secret set calls carry no `--subscription` (informational).**
  - FOUND: `kv-ca-tls.cmd` has none, unlike the other entries. The vault is named by its globally unique DNS name, and the login answer lists one subscription (`a6b8fe11`), so there is no ambiguity.
  - TESTED: read of `kv-ca-tls.cmd`.
  - HOW: no action needed.
- **F5. The login secret sits on the process argv (RELAYED, X129's item, restated by the seat).**
  - FOUND: `CMD: az login ... --password=<from the login file, not shown>`.
  - HOW: the logs mask it (`SECRET-IN-OUTPUT: stdout 0, stderr 0`), but it is visible to `ps` on the Mac for the length of the call. This stays open for the tool family.

## Verdict
P1, P2, P3, P4, P5 and P6 hold on the lane's own evidence. The READY line matches the logs: cert 2, key 2, boot OK, CHAIN-SERVED leaf 50DEF207A55B09BB, health 200 ok with the mock root, recreate 0, A$0 against A$88.54 of A$120. GO WITH FINDINGS (F1 to F5, none blocking).
