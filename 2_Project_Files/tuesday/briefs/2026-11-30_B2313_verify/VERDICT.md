GATE B2313: NO GO on kit B2312

G1 reader (Opus, one reader, read-only), Tuesday s347, 2026-11-30 10:33-10:40 AEDT. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s347/d2313/` (`gate/` = byte copy of the six tools, sha256 6 of 6 equal to kit lines 29-34; `selftest-1/` = the kit's own selftest; `fix1/` = the patched helper copy; `selftest-fix/`, `rehearsal/` = the full path with throwaway keys; `img/` = a throwaway encrypted image). Read whole: the kit, the email, the drafter's report, all six tools, the captured `role-*.json`, `kv-*.json`, `h-*.txt`; design B2169 v2 §3 (lines 149-156) and its F5 rows.

**Why NO GO:** the helper fails its own selftest on the installed OpenSSL 4.1.0 (0 of 12), and the same failure would hit the live C7 step. The fix is one block, and I tested it (12 of 12, plus a full rehearsal). The verdict becomes GO once B1, M1 and M2 are amended and the new sha256 is pinned.

---

## BLOCKER

### B1. `tbs` refuses on OpenSSL 4.1.0: the stand-in issuer gets a NEW SKI. Selftest prints `SELFTEST: 0 of 12 PASS`
- **FOUND:** `ca2312.py:141` runs `x509 -in issuing -key dummy.key -out dummy-ca.crt`. On OpenSSL 4.1.0 that re-sign **recomputes subjectKeyIdentifier from the dummy key** and drops the AKI. So the check at `ca2312.py:144-145` always refuses. Kit line 37 ("subject bytes and SKI stay the issuing CA's") is false on this openssl. The drafter's report line 19 named this as the open risk.
- **TESTED:** I ran `python3 -I -B d2313/gate/ca2312.py selftest d2313/selftest-1 <root-req.cnf> <issuing.ext> <leaf.ext>` and it printed:
  `FAIL  tbs: stand-in issuer SKI 'DA:45:31:...:65:89' differs from issuing SKI '4D:A1:A0:...:AE:A7'` / `SELFTEST: 0 of 12 PASS`, rc 3. `x509 -ext subjectKeyIdentifier` on `selftest-1/work/dummy-ca.crt` and `t-iss.crt` confirms the two SKIs differ. The unpatched `tbs` against a real-shaped issuing certificate (root 4096, KV-order CSR, `rehearsal/public/issuing.crt`) gives the same REFUSED, rc 3. **Part P would stop at P3, and Part C could never reach K9.**
- **FIX (tested):** in `ca2312.py`, replace line 141 (`    ossl(['x509', '-in', issuing, '-key', dkey, '-out', dca])`) and line 142 (`    ski_i = ext_value(issuing, 'subjectKeyIdentifier')`) with:
```
    ski_i = ext_value(issuing, 'subjectKeyIdentifier')
    if not ski_i:
        raise Fail(3, 'issuing certificate has no subjectKeyIdentifier')
    sext = os.path.join(work, 'standin.ext')
    write_new(sext, ('[v3_standin]\nbasicConstraints = critical, CA:TRUE, pathlen:0\n'
                     'keyUsage = critical, keyCertSign, cRLSign\n'
                     'subjectKeyIdentifier = %s\n' % ski_i).encode())
    ossl(['x509', '-in', issuing, '-key', dkey, '-extfile', sext, '-extensions', 'v3_standin', '-out', dca])
```
  The patched copy is `d2313/fix1/ca2312_fix.py`, sha256 `0fa8fcf79ea7363dda7123f778350800387fb52381a472d568953d1f2be566bb`, with the diff printed in my log. Its selftest printed all 12 PASS lines and `SELFTEST: 12 of 12 PASS`, rc 0.
- **Kit amendments that go with it:**
  - Kit line 29: the new sha256.
  - Kit line 37: replace "so subject bytes and SKI stay the issuing CA's" with "with an extension file that sets subjectKeyIdentifier to the issuing certificate's own SKI (OpenSSL 4.1 otherwise recomputes it), so subject bytes and SKI stay the issuing CA's".
  - Kit line 36 / drafter report: "the helper has run once, at gate B2313, patched".

## MAJOR

### M1. The kit and the email are timed for TOMORROW. The product owner ruled "do it now" (10:28:50)
- **FOUND:**
  - Email line 1: "Tue 1 Dec at <TIME>". Email line 5: "Tomorrow at <TIME>".
  - Kit line 3 ("TOMORROW THE OFFLINE ROOT"), line 14 ("Part C (tomorrow, from T-20 minutes"), line 56 ("Part P (Mon 30 Nov; by 18:00 AEDT"), line 63 ("Tuesday relaunches you at T-20 minutes tomorrow"), line 65 ("Part C (Tue 1 Dec"), line 115 ("this afternoon AFTER the Stamp ... default b 14:00"), line 145 (S7). The drafter's report line 12 says the same.
- **TESTED:** read and grep (email: `Tue 1 Dec` line 1, `Tomorrow` line 5). Kit and email were written at 10:28-10:29, before the ruling.
- **FIX:**
  - Email line 1: `Subject: OXPd certificate ceremony, today Mon 30 Nov at <TIME> - your steps (about 45 minutes)`.
  - Email line 5: start with `Today at <TIME> we make ...`.
  - Kit line 14: `Part C (today, from T-20 minutes, T = the ceremony time of Stamp S5, launched only after Part P's HANDOVER line reads SELFTEST: 12 of 12 PASS)`.
  - Kit line 63: `Tuesday relaunches you at T-20 minutes today.`
  - Kit line 65: `### Part C (Mon 30 Nov, T-20 to T+60 ...)`.
  - Kit line 115: `Send ... as soon as Part P's HANDOVER is in, with T filled (the product owner ruled "do it now" at 10:28:50)`.
  - Leave the lane name `ca-ceremony-20261201` as it is (cosmetic; renaming it would change every path he pastes). Record it as a deviation.

### M2. A STOP after C2 leaves the root key on an ATTACHED volume, and the email tells him "the image stays locked"
- **FOUND:**
  - Kit line 124: "STOP, nothing more written, on: ... `SAME: FAIL`; a chain that does not verify ...". Only R2 (line 92) detaches, and only for a stop before K5. A STOP at C3, C6 or C8, or a timed-out wait, leaves `/Volumes/OXPD2-MOCK-CA/root/root.key` readable by every process of this Mac's user.
  - Email line 170: "Nothing is lost: the image stays locked on this Mac". That is false while the image is attached.
  - The email never gives him a detach line.
- **TESTED:** read only. `hdiutil attach` could not be exercised here: a scratch mountpoint gave `hdiutil: attach failed - Permission denied` in this sandbox, and I did not work around it.
- **FIX:**
  - Kit, add to STANDING LINES after the STOP list: `On every STOP or timed-out wait after C2, the seat's last acts are, in order: hdiutil detach '<vol>' (rc printed), test -e '<vol>' (rc 1 printed), then NEXT.txt. A STOP never leaves <vol> attached; if detach fails, NEXT.txt says so in plain words.`
  - Email "If something goes wrong", insert as item 3: `Paste ls /Volumes. If OXPD2-MOCK-CA is in the list, paste hdiutil detach /Volumes/OXPD2-MOCK-CA ; you should see a line ending ejected. Paste ls /Volumes again: OXPD2-MOCK-CA is gone.`
  - Email line 170: `Nothing is lost: once it is closed (item 3), the image is locked on this Mac; ...`

## MINOR

- **m1. Step 3's expected output is incomplete.**
  - FOUND: email line 66 says only "a line starting `created:`".
  - TESTED: `printf <throwaway> | hdiutil create -size 64m -fs APFS -volname GATE2313-TEST -encryption AES-256 -stdinpass d2313/img/t.dmg` printed `created: .../t.dmg` and then, glued onto the same line, `hdiutil: WARNING: 'hdiutil create -size -volname -encryption ...' is deprecated.` It returned rc 0, and `hdiutil isencrypted` printed `encrypted: YES`.
  - FIX: add to email step 3 (and step 4): `A WARNING that the command "is deprecated" may follow; that is normal, go on.`
- **m2. The wait lines never end, and the permissions are described as timed.**
  - FOUND: email lines 97, 122 and 135 (`until grep ...; do sleep 5; done`) wait forever if the agent dies. Email line 7 says "Both last only for this hour", but a role assignment has no expiry.
  - FIX: after each wait line: `If nothing appears within 15 minutes, press Control and C together, then go to "If something goes wrong".` Line 7: `Both stay on until step 10 takes them off, so step 10 is never skipped.`
- **m3. A passphrase typo (R1) contradicts the email.**
  - FOUND: kit line 91 says "he does K10 ... a retry is K3 again in the same window". The window is closed by K10. Email line 74 says "step 3 is done again with a fresh image". But `hdiutil create` onto the existing `$IMG` path is refused, and nobody tells him to wait for the seat's `mv`.
  - FIX, email line 74: `...Do not guess. Wait until the agent's message says the old image is set aside (paste cat "$X/NEXT.txt"), then do step 3 and step 4 again. You keep the permissions; step 10 still ends the hour.` Kit R1: `he does NOT do K10; you mv the image, then write NEXT.txt "Agent: the old image is set aside. Do step 3 again."; one retry, then STOP and K10.`
- **m4. K8 needs the second role, and the key's operations are never read.**
  - FOUND: K8's `az keyvault key show` is `keys/read`. That is in Crypto User and not in Certificates Officer (`role-*.json`; also read live, ask 3). So kit line 7 "on Q2 = b the ceremony stops after step K8" is wrong: K8's third line would be Forbidden. Separately, whether a certificate-created key carries `sign` in its key operations is UNMEASURED.
  - FIX: kit line 7: `on Q2 = b the ceremony stops after K8's two certificate show lines`. K8 and email line 116 query: `--query "{managed:managed, keyType:key.kty, keyOps:key.keyOps, exportable:attributes.exportable}"`, and C6 reads `keyOps` holding `sign` (absent = STOP before K9).
- **m5. A failed merge (K7 itself refused) has no rollback line.**
  - FOUND: R3 covers "before K7" and R4 "after K7". R3's "resume at K6 (same CSR)" collides with the helper and the HOLDS:
    - `csr` refuses because `issuing.csr.pem.der` exists (TESTED: rc 3, "refusing to overwrite").
    - C4's `-out '<vol>/root/issuing.crt'` overwrites.
    - HOLDS line 127 says "ONE issuing signature".
  - FIX, add R3a: `K7 refused: the seat records the error and detaches; he does K10. The pending request and the root stay. A retry kit first re-runs K7 with the same <x>/issuing-chain.pem (no new signature); only if Key Vault rejects that content does the SAME root sign the SAME CSR once more into new files (<vol>/root/issuing-2.crt, a new work folder), recorded as the second issuing signature. Never a second root.`
- **m6. The separation from the window is a written fence, not a technical one.**
  - FOUND: the window's data-plane rights sit on the product owner's token in `<project>/4_Credentials/.azure`. That is the folder the drafter read under, and this gate read under on commission (ask 3). Any process of this Mac's user can use that token while the roles are on. The same holds for the attached root volume.
  - The kit's HOLDS (line 127) and line 15 are correct, but they are the only barrier. OXPd `CLAUDE.md:60` says agents work "by the agent login only ... never by his sign-in".
  - FIX (Tuesday hold, no kit change to the steps): `From K2 to the C10 read-back no agent session on this Mac runs az with AZURE_CONFIG_DIR=<project>/4_Credentials/.azure.` Optional, at the cost of one browser login: email step 1 uses a fresh folder (`export AZURE_CONFIG_DIR="$HOME/.azure-ceremony-1130"`, then `az login --tenant ec01829b-...`) and ends step 10 with `az logout`.

## INFO

- **i1. Ask 1, the seat's Azure reach.** No seat step runs `az` or reaches the issuing key or any right on `oxpd2-ca-kv`:
  - Kit lines 3, 15, 124 and 127 (HOLDS); every Azure line in the table (lines 68-83, left column) is K-numbered and labelled KAM RUNS IT; R3 and R5 (lines 93, 95) also say KAM RUNS IT; R4's "second window" is his K2/K9/K10.
  - The FOR TUESDAY AZ-5 commands (line 117) are a later kit under the agent login on `oxpd2-mock-kv`, not this seat.
  - Every seat command is local: openssl, python, `hdiutil info|isencrypted|detach`, mkdir and writes. The parents `3_Access_Keys`, `.tools` and `Briefs` are directories and writable (`test -d`/`test -w` rc 0). The lane, both key folders and `/Volumes/OXPD2-MOCK-CA` are absent (`test -e` rc 1, 10:36:39).
  - The ROOT key is made and used by the seat inside the volume. That is by design (B2169:150).
  - Kam signs whatever digest the seat writes, so the issuing key is a one-shot oracle for the agent. That is bounded: the agent already holds the root key during the same hour.
- **i2. Ask 2, what I ran** (throwaway keys only, all in d2313):
  - **Kit selftest:** 0 of 12 (B1).
  - **Patched selftest:** 12 of 12.
  - **Full rehearsal with the patched helper:**
    - P4: server key and CSR, `-verify` OK.
    - C2: root RSA 4096, 10 years, `CA:TRUE, pathlen:1` critical, KU `Certificate Sign, CRL Sign` critical, SKI.
    - Simulated KV: a 3072 key and a CSR in Key Vault's CN,O,C order as one-line base64 DER (1244 chars); `csr` printed the subject and `(3072 bit)`.
    - C4: issuing 730 days, `CA:TRUE, pathlen:0` critical, KU `Digital Signature, Certificate Sign, CRL Sign` critical, AKI = root SKI; `verify -x509_strict` OK.
    - C5: CRL with the cnf's dir pointed into scratch, rc 0, nextUpdate +1 year.
    - `same`: PASS, and FAIL rc 3 on the root's DER.
    - `tbs`; a `pkeyutl` RS256 stand-in for `key sign`; `assemble`, accepting standard and url-safe base64 (byte-identical output).
    - Refusals, each rc 3: PS256 label, overwrite, a second tbs.
  - **The leaf:** `CN=printsuite.mock.datasec-rd.com`; SAN `DNS:printsuite.mock.datasec-rd.com`; `CA:FALSE` critical; KU `Digital Signature, Key Encipherment` critical; EKU `TLS Web Server Authentication`; validity 365 days; AKI = issuing SKI; leaf issuer DER bytes == issuing subject DER bytes (True); public-key sha256 equal to the server key's.
  - **`openssl verify -x509_strict -purpose sslserver -verify_hostname printsuite.mock.datasec-rd.com`:** positive control OK, rc 0. Each planted wrong chain FAILED, rc 2:
    - another root (error 20);
    - the same-named selftest issuing certificate (error 20);
    - the stand-in planted as the intermediate (error 20);
    - no intermediate (error 20);
    - wrong hostname (error 62);
    - the dummy-signed leaf (error 7).
  - **NOT RUN:** any Key Vault behaviour (the CSR format from `pending show`, merge acceptance, `exportable:false` with PEM, the key's operations, the real `key sign` JSON); `hdiutil attach` (sandbox: Permission denied); a wrong-passphrase attach; Spotlight on the volume.
- **i3. Ask 3, the roles.** The OXPd `AZURE_CONFIG_DIR` is signed in to `ec01829b-...`, subscription `a6b8fe11-...`, type user (`az account show`). `az role definition list --name` for both roles matches the drafter's `role-*.json`:
  - Certificates Officer: `certificatecas/*`, `certificates/*`, `certificatecontacts/write`.
  - Crypto User: `keys/read`, `update`, `backup`, `encrypt`, `decrypt`, `wrap`, `unwrap`, `sign`, `verify`.
  - Minimum: Certificates Officer is needed for K5-K8's certificate lines. `keys/read` (K8 key show) and `keys/sign/action` (K9) need Crypto User, and no smaller BUILT-IN with `sign` was read. Crypto User is broader than needed: the true minimum is the design's custom "OXPd CA Signer" (`keys/read` + `keys/sign/action`, B2169:153). That is acceptable for one hour on a one-key vault.
  - `certificates/*` includes purge, and the vault's purge protection is null (`kv-show.json`), so a mistaken purge inside the window is possible. That is harmless for a mock.
  - Both roles are removed and read back: email lines 139-147, kit lines 81 (K10/C10), 19 and 124 ("K10 runs on EVERY path"). The read-back demands exactly one row, `Owner User`.
- **i4. Ask 4, the email.**
  - Every command is on its own line. Each step says what he should see, and most say what to do if it differs; the gaps are m1-m3 and M2.
  - He is never asked to paste a secret: the passphrase is typed only into hdiutil's no-echo prompt, and lines 11 and 169 forbid chat, board and mail.
  - The grep for `B####`, `X##`, seat, card, `AZ-`, `C-##` and `K#` found 0 hits (the control `oxpd2-ca-kv` counted 9).
  - Remaining names: "Tuesday" (his own coordinator) and "the board". I judge both acceptable.
  - zsh `!` in the paths is safe: inside single quotes, or expanded from variables.
- **i5. Ask 5, rollback.**
  - With M2 fixed, a halfway stop leaves: the image closed, holding the root; at most a pending or merged issuing certificate in the vault, with no data role left after K10; public files in the lane; the server key in `mock-server-tls/`.
  - No path needs a second root, except R1 (where no root exists yet) and a lost passphrase (email line 11).
  - A "lost window" (he walks away after K2) leaves both roles on indefinitely: nothing expires them. The seat's C10 STOP is the only alarm, so Tuesday should chase the board on that STOP.
- **i6. A C7 re-run needs a new folder.** If C7 fails partway, re-running into `<lane>/work/leaf` is refused ("already present: dummy.key", TESTED). Any C7 retry needs a new work folder; the kit names none.
- **i7. Fence note, mine.** At 10:33 one Bash call made and then `rmdir`ed an EMPTY folder of my own (`briefs/2026-11-30_B2313_VERIFY_TMP_CHECK`), created in the same call by mistake. Nothing else was removed. No Azure write, no keychain, no mail, no board, no git verb. The only `az` calls were `account show` and the two `role definition list` reads.
