# B2312 | DRAFTER REPORT: the AZ-CA certificate ceremony kit (seat X138) and the product owner's steps

Drafter for Tuesday s347, read-only, 2026-11-30 from 10:16:50 AEDT (first `date`). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s347/d2312/` (`role-*.json`, `kv-show.json`, `kv-roles.json`, `me.id`, `h-*.txt`, `seat-tools/`).

## ROUND 2 (10:38-10:45, after gate B2313 NO GO; supersedes the lines below where they differ)
- B1 applied: `ca2312.py` lines 141-142 replaced by the gate's stand-in block (extension file keeps the issuing SKI). My copy `cmp` equal to `d2313/fix1/ca2312_fix.py`; sha256 `0fa8fcf79ea7363dda7123f778350800387fb52381a472d568953d1f2be566bb` pinned at kit line 29; kit line 37 amended. Selftest run by me in scratch (`d2312/selftest-r2`, 10:39:24, throwaway keys): `SELFTEST: 12 of 12 PASS`, rc 0. Round-1 copy kept as `d2312/ca2312.r1.py`.
- M1: kit and email re-timed for TODAY, Mon 30 Nov (the product owner's "do it now", 10:28:50); T filled by Tuesday after Part P's HANDOVER shows 12 of 12. Lane name kept.
- M2: every STOP after C2 detaches `<vol>` and checks `test -e` rc 1 before NEXT.txt; the email's recovery gains `ls /Volumes`, `hdiutil detach /Volumes/OXPD2-MOCK-CA`.
- m1-m5 applied (deprecation WARNING explained; 15-minute Control-C timeout on each wait; window end stated, roles described as staying until step 10; R1 passphrase retry without K10, matching the email; K8 needs Crypto User and reads keyOps, C6 requires `sign`; R3a for a refused merge). m6 stated in the kit's HOLDS as a written limit plus Tuesday's hold.
- `stamp_check.py` on the kit: 102 claims, 102 measured (sidecar `.measured`; Azure-side expectations are marked NEVER RUN / DERIVED in it). Email scan for B-numbers, seat, card ids, kit, gate, AZ-, C-, K-steps: 0; control `oxpd2-ca-kv` 9; the same pattern on the kit: 81.

## Files written
1. `2026-11-30_B2312_SEAT-X138_oxpd2-ca-ceremony.md`: the seat kit (B2219 form; 8 stamp slots open).
2. `2026-11-30_B2312_KAM-CEREMONY-STEPS.md`: the email body (steps 1-12 and a recovery block; `<TIME>` is to be filled; no B-number, seat id or card id in it).
3. This report.
4. Seat tools in scratch `seat-tools/` (six files, sha256 pinned in the kit): `ca2312.py` (split-signing helper), `root-req.cnf`, `issuing.ext`, `leaf.ext`, `root-ca.cnf`, `issuing-policy.json`. These hold no key, certificate or secret.

## STARTABLE
**Part P is STARTABLE once Tuesday stamps** S1-S7, answers Q1 and Q2 in words, and fills T. **Part C is STARTABLE today only after** Part P ends with `SELFTEST: 12 of 12 PASS` and the email has gone out with T and Q2 reflected in it.

## What would stop the ceremony (round 1 text; items 2 and 3 are closed by round 2)
1. **Q2, the window's role (MEASURED).** "Key Vault Certificates Officer" has no `keys/sign` dataAction (`az role definition list`, 10:16:58). It can create, read and merge the issuing certificate, but it **cannot sign the server certificate**. The kit and the email therefore assume a second role, "Key Vault Crypto User", for the same window. Kam was told "a short-lived permission" (card bluf). He must accept two, or the server certificate waits for another window.
2. **The helper has never run.** I checked its syntax only. The seat's selftest today is the first real run; a FAIL there leaves the afternoon to fix it. A tier-1 (G1) read of the kit and `ca2312.py` before the stamp is recommended.
3. **The time card is still open** (`datasec-oxpd-ca-ceremony-time-1130`, status open, choice None at 10:17:53; default b, 14:00).
4. **Kam's sign-in token.** It was valid at 10:16-10:18 (account show, Graph, vault reads all rc 0). Whether it is still valid at T is UNMEASURED. If not, step 1 covers `az login`.
5. These behaviours have never been run against Azure, and each is read live in Part C: Key Vault accepting `exportable: false` with a PEM content type on a Standard vault; merge accepting a root-signed certificate whose extensions are the root's; how long the role takes to propagate (step 5 waits 5 minutes and retries once); `hdiutil create -fs APFS -encryption AES-256 -stdinpass` from a terminal; whether `openssl x509 -in cert -key dummy` in OpenSSL 4.1 keeps the SKI (the selftest checks this).

## MEASURED (by me, instrument named)
- `az account show` under the OXPd folder `4_Credentials/.azure`: tenant ec01829b, subscription a6b8fe11, type user (10:16:50).
- Three role definitions, with their dataActions as quoted in the kit (10:16:58).
- `ad signed-in-user show --query id`: rc 0, a GUID starting 60270b08 (10:17:xx; only the prefix and shape were printed).
- `keyvault show oxpd2-ca-kv`: RBAC true, publicNetworkAccess Enabled, networkAcls null, soft delete 90, purge protection null, tags brief=B2219 (10:18:13). Its role list with inherited rows: 1 row, Owner, User, principal 60270b08, at subscription depth. `resource list oxpd2-ca-rg`: the one vault.
- The local CLI's `--help` for key sign, pending show and merge, certificate create, key show, and role assignment create and delete.
- CLI 2.92.0 source lines (DERIVED in the kit): sign output encoding, CSR base64, merge chain parsing, policy snake_case, the key show fields.
- Tools: openssl 4.1.0, python 3.14.10, macOS 27.2.1, az symlink target. `man hdiutil` on `-stdinpass` and `-encryption`.
- Path absence by `test -e`: lane, `3_Access_Keys/mock-ca-root`, `3_Access_Keys/mock-server-tls`, `/Volumes/OXPD2-MOCK-CA`. Project root is not a git repo; `2_Project_Files` is.
- Prior work, by `grep -c -i -F` with controls: as in FACT 5.
- Model id `claude-opus-5-5` from `models_latest.json` (checked_at 09:52:21).
- sha256 of the six seat tools; `ast.parse` OK; policy JSON loads.

## NOT measured
- Nothing in the helper has been run, and no Key Vault data-plane call has been made.
- Not run: K-steps, M577 behaviour (does it need CDP/AIA, does it accept RSA leaf, chain sending by the server), Kestrel/boot handling of an RSA key and two-block PEM (AZ-5's to measure).

## Premises and their sources
| Premise | Source |
|---|---|
| Two-tier CA; root RSA 4096/10y offline in an encrypted APFS image under `3_Access_Keys/mock-ca-root/`; issuing RSA 3072/2y non-exportable inside `oxpd2-ca-kv`; CSR signed offline and merged; server RSA 2048+ CN/SAN printsuite | B2169 v2 section 3 (lines 149-156) |
| Ceremony identity: dedicated principal in the design; his own user as the default | B2169:154; B2176 K3 item 2 |
| Window and passphrase are his; agent does all else | C-102 (2026-11-27 21:23:40, "Agent does all but the CA part"); C-115 (2026-11-29 09:19:46) |
| Vault empty, RBAC, no agent role | X112 STATUS READY; MEASURED today |
| Server holds a 30-day self-signed P-256 for printsuite in `oxpd2-mock-kv` (`server-tls-cert-pem`, `server-tls-key-pem`); R7 gives the agent Secrets Officer there | gate B2301 VERDICT (Q2, ask 3); X129 STATUS line 103, 199 |
| Server cert into mock-kv is AZ-5, Wed 2 Dec; AZ-CA Tue 1 Dec; M-a about Thu 3 Dec | B2174 section 3 |
| Root cert only to the printer (row 3) | B2169:49, :156(4); B2174 C16 |
| Agent login is `.azure-oxpd2-sp`, never his sign-in, for agent work | OXPd CLAUDE.md:60 |
| Opus for every OXPd agent | OXPd CLAUDE.md:7 (C-56) |

## Deviations from the commission, stated
- **"Import into oxpd2-ca-kv" is a merge here.** The issuing key is created inside the vault, and the root-signed certificate is merged back. An off-vault key imported with `certificate import` would break design property (b), "the issuing private key never exists outside Key Vault".
- **The seat runs no `az` at all.** Every Azure verb is KAM RUNS IT, which meets "every command the agent runs works under existing rights" trivially. Uploading the server certificate into `oxpd2-mock-kv` and restarting the VM are left to the AZ-5 kit (exact commands are in FOR TUESDAY). They would need an agent-login tool, which a document-only drafter cannot pin.
- **The lane has no B-number** (`.tools/ca-ceremony-20261201`), because Kam pastes paths inside it.
- **Seat-written key material:** a throwaway selftest CA and a dummy key (quarantined after use), plus the server key on plain disk (Q5).

## Questions (STOP-CLASS first; default in bold)
- **Q1 (STOP-CLASS), the ceremony identity:** **a, his own user**, with roles at vault scope for the window only and every vault command typed by him. b is a dedicated principal, which means an Entra step outside every grant and at least a day's slip.
- **Q2 (STOP-CLASS), the second role:** **a, Key Vault Crypto User at vault scope for the same window.** b is Certificates Officer only; the server certificate then waits for "OXPd CA Signer" or a second window, and AZ-5 and M-a slip. c is Crypto User at key scope after step 5, one more line for him; key scope is UNMEASURED.
- **Q3 (STOP-CLASS), keep or destroy the root after signing:** **keep** the encrypted image in `3_Access_Keys/mock-ca-root/`, opened only by him (B2169 Q-D5).
- **Q4 (STOP-CLASS), the second copy on his removable media:** **yes, at step 11**, the same encrypted file, checked by an equal sha256.
- Q5, the server key: **RSA 2048, mode 600, plain disk in `3_Access_Keys/mock-server-tls/`**; the alternative is inside the image, so AZ-5 would need him again.
- Q6, names and validity: **as in the kit**, with no CRL or AIA URL in any certificate.

## Model (model-routing v1.0)
- Seat: `claude-opus-5-5`, **row C3** (build on a credential or security design surface: Opus 1st, Sonnet no), plus OXPd CLAUDE.md:7.
- P1: the signature-class acts (the window, the passphrase, the vault commands) are Kam's, not the seat's. P4: Datasec work, so no local tier.
- Recommended gate: **G1** (tier 1, security surface), Opus, on the kit and `ca2312.py` before the stamp.
- This drafter: row C8 is Sonnet 1st, with Opus "only if the brief is for a C3 or C4 build". This brief is for a C3 build, so it is Opus.
