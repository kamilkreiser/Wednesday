STARTABLE: YES

# B2343 drafter report: kit SEAT-X145 (OXPd lab principal and azbridge on this Mac) and the new tool lab2343.py

Drafter: read-only, Opus, for Tuesday s350. Clocks by `date`: first 18:26:30, last 18:55:25 AEDT Mon 30 Nov 2026. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s350/d2343/` (`seat-tools/lab2343.py`; `ev/` every print; `edits/` the drafter's scripts `mutate.py`, `realscope.py`; `mutants/`; `src-v0.16.1/` the GitHub source files read; `igncheck.git` a bare folder for `git check-ignore`; `realscope-lane` and three `_quarantine_realscope-lane-*` folders of my own runs). Kit `2026-11-30_B2343_SEAT-X145_oxpd2-lab-principal-azbridge-mac.md` (128 lines, sha256 `7f25fadf...6b05`), sidecar `.measured` (stamp_check rc 0: 60 claims, 60 measured). Ten slots left as four underscores (S1 to S9 and the last line).

STARTABLE YES has one condition, which the commission sets: **stamp only after seat X144 (kit B2341) ends.** Stamp S4 Q1 must quote X144's verdict line. The tool's gate also refuses every entry until X144's STATUS ends.

## BLUF
1. **The tool is new; dep2339.py is not edited.** `lab2343.py` (1352 lines) has sha256 `45c1829d5013a73b47908bd7ebb06bd54ef76b52fb36db3de50f1a0cf91e1275`. Its selftest drives every entry through `run`, using a stub az and a stub gh, and printed `SELFTEST: 93 of 93 PASS` three times. I made 28 mutants and each one makes the selftest FAIL (`MUTANTS: 28 made of 28, 28 made the selftest FAIL`). They include the three refusals the commission names:
   - a wider scope (m05, m07);
   - a second role (m04, m06, m08);
   - a credential path not ignored (m01, m02, m03, m27).
2. **Credential form, default a (Q1, STOP-class at the stamp): a certificate credential, no secret.** The evidence:
   - azbridge v0.16.1 uses `new DefaultAzureCredential()` for both the listener and the sender when no SAS is given: `Host.cs:43` and `:47`, `RemoteForwardBridge.cs:83`, `TcpLocalForwardBridge.cs:39`.
   - It pins Azure.Identity 1.14.2 (`Directory.Packages.props:34`).
   - In that version, EnvironmentCredential takes `AZURE_CLIENT_CERTIFICATE_PATH`, "certificate and private key pair in PEM or PFX" (`EnvironmentCredential.cs:32`, `:110`).

   So the key pair is made on this Mac by `/usr/bin/openssl`. The private key and its certificate go to `3_Access_Keys/oxpd2-lab-connector-x145.pem`, and only the public certificate is uploaded (`az ad app credential reset --cert @file`).
3. **The asset pin is confirmed by a live read of GitHub at 18:29:34 (gh GET).** Asset `315984482` `azbridge.0.16.1.osx-arm64.tar.gz` is 33398423 bytes, digest `sha256:11b6a4c25c92443dc1272a9302c2b092447761aed2942c4b0eff5b683d935212`. It belongs to release v0.16.1 (id 262127046), which is the latest release. The handover's relayed figures are right. **It is the same version as the server's copy:** X132's `.deb` sha256 `193f1bca...a938` equals the published digest of asset 315984445 in the same release (gh GET 18:48:47).
4. **Spend is A$0.** The environment stays at A$116.28 of A$120.

## FACTS RE-MEASURED (instrument; control)
- **The project root is not a git repository.** `git -C <project> rev-parse` returns rc 128.
  - Because of that, `git check-ignore` runs through a bare git folder with `--work-tree=<project>`. On the key path it printed `.gitignore:3:3_Access_Keys/`. The control `README-control.txt` printed no line.
  - The repository root is `2_Project_Files` (rev-parse).
  - `3_Access_Keys` and `4_Credentials` are both mode `drwx------` (stat).
- **Azure returns the hybrid connection id in lower case** (`.../hybridconnections/lab-to-server`), seen in X143's two real `hyco-show` answers. The tool's `scope` check passes on both real answers (`SCOPE: OK` twice). The control, with the namespace id planted, gives `SCOPE: FAIL`.
- **az 2.92.0 makes a password when no certificate is given.** Its own source says so: `custom.py:2052` "By default, add password", and the help text at `_help.py:116`. The tool therefore refuses any credential entry that does not pass `--cert @<public file>`, and treats a non-null `password` in the answer as exit 10 (STOP).
- **azbridge has no version option.** No version option is declared in `CommandLineSettings.cs`.
  - With no forwarder it prints "You must specify at least one -L or -T forwarder." (`Program.cs:76`). `Press Ctrl+C` (`:159`) appears only once a host has started.
  - Its configuration paths are `/etc/azbridge/azbridge_config.machine.yml` and `$HOME/.azbridge/azbridge_config.yml` (`Config.cs:470`, `:480`). Neither exists on this Mac (ls rc 1).
- **The Mac's tools:**
  - `/usr/bin/openssl` is LibreSSL 3.3.6.
  - `git` is 2.54.0.
  - `gh` is 2.103.3.
  - `python3` is 3.14.10, which has the tar extraction filter.
- **Repository and panes:**
  - Origin main is `ee89ecfd...` with 0 open PRs, and the repository is private.
  - Panes at 18:33: only `%0 tuesday`.
  - pgrep finds no az process (rc 1).
- **Prior work:** 0 for each term (`OXPd Site Connector`, `Relay Sender`, `B2343`, `X145`, `osx-arm64`). The controls count 117 and 287.
- **Model and routing:** `models_latest.json:17` is `claude-opus-5-5`. Routing rows are C3:93, C6:96 and G1:108.
- **Leak scans of the kit, all 0, each with a control that fires (1):**
  - names, underscore-aware;
  - card ids;
  - egress-like addresses.

## D-DECISIONS
- D1 does the offline steps first (the key pair, then the asset) before any Entra call.
- D2 handles the key path: folder rule, mode 0700, outside the repository, and `check-ignore` with a control.
- D3 uses owner mode and STOPs on any Graph authorisation error.
- D4 allows no secret.
- D5 takes the scope from the namespace read; only Sender is allowed, and only once.
- D6 is the gate, which now also requires X144 to have ended.
- D7 runs azbridge with `help` or `version` only, an empty HOME, no `AZURE_*` variables and a timeout.

## Q-QUESTIONS FOR TUESDAY (defaults)
- **Q1 (STOP-class, stamp after X144): the credential form.** The default is a certificate, given the evidence above.
  - It stands if X144 finds a cause specific to the VM.
  - If X144 finds that the DefaultAzureCredential path itself fails, re-decide: b, a client secret (that needs a new tool), or c, wait.
- **Q2: the display name.** Default `OXPd Site Connector lab` (B2169:128).
- **Q3: the certificate.** Default RSA 2048, valid 30 days.
- **Q4: the key's folder.** Default `3_Access_Keys/`.
- **Q5: the scope read.** Default: the agent login reads it; the owner identity is used only for the Entra and role entries.
- **Q6: the gate.** Default G1 on Opus.
- **Q7: names and window.** Default X145 / b2343, READY at Step 0 + 90 min.

## CHAIN INPUTS
The table is in the kit. These inputs are UNMEASURED:
- whether the owner sign-in is valid now (it was valid at X143 at 17:43);
- X144's STATUS (written at the stamp).

## UNMEASURED / NEVER RUN
- Every Entra and Azure entry.
- Whether the owner's saved az sign-in can reach Microsoft Graph and create app registrations in the tenant.
- The real shape of the answers from `az ad app create`, `ad app show` and `role assignment list --assignee --all`. `customKeyIdentifier` is accepted as hex or base64, which is DERIVED.
- `gh api` with octet-stream for this asset. Its bytes are judged by size and sha256 either way.
- The real binary: its help text, Gatekeeper and code signing, and its member count.
- Whether EnvironmentCredential accepts the PEM in key-then-certificate order.
- Whether the lab principal can actually sign in to the Relay. That is the tunnel kit's job (L1 to L3).

## OUTSIDE-THE-FENCES DISCLOSURE
- **I made no az call of any kind**, no Azure or Entra call, no login, no download of the asset and no docker run. `gh` was GET only, under the project's `GH_CONFIG_DIR`; that folder was not listed or read.
- **I read GitHub beyond azbridge.** I fetched two Azure.Identity source files from `Azure/azure-sdk-for-net` at tag `Azure.Identity_1.14.2`, using gh GET.
- **The card printout did not follow the rule exactly.** `decision_queue.sh show` on the exact id printed straight to my output, not into a scratch file read through an id filter (DRAFTER_RULES fence 1). Only that one card printed.
- **I counted names in `3_Access_Keys/`.** `ls <project>/3_Access_Keys | grep -c` gave 0 names matching x145 and 4 entries. No name was printed and no file was opened. Its mode was read with `stat`.
- **I read the real `hyco-show` answers from X143's lane, read-only.** I copied them (the `.out`, `.rc` and `.cmd` of `hyco-before` and `hyco-after`) into my scratch. They hold no address and no secret.
- **I read files of the installed az CLI 2.92.0** (role module help, params, custom and validators). I did not invoke az.
- **My selftest runs left temp folders.** Each one is under `/var/folders/.../T/b2343-lab-selftest-*` and holds a THROWAWAY RSA key pair made by `/usr/bin/openssl` that is registered nowhere. The folders are left in place, never deleted. 28 mutant runs made more of them.
- **I moved, not deleted, three of my own scratch folders** (`_quarantine_realscope-lane-1` to `-3`).
- **I wrote nothing in the project folder or in X142's, X143's or X144's lanes**, and I never touched `fleet/state/s350/d2341` or `d2342`.
- **A finding for Tuesday (no action taken):** azbridge's listener on the VM uses the same DefaultAzureCredential chain (the citations above). Managed identity is third in that chain (`DefaultAzureCredential.cs:24`). This may help read X144's verdict.
