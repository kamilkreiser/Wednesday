# GATE B2479 | G2 review of SEAT-X191's record (B2472: the M577 CA certificate and the OXPdLib re-try) | round 1 of 2

Reviewer: Opus 5.5 (row G2), read only. Started 2026-12-02 about 17:34 AEDT; folder made 17:37:52 AEDT (`date`).
Subject: READY `READY B2472-X191: FAILS | written YES | NEWPIN 436488252755208c | control 4/0 | 9fa20172da0cab2de56dc2eb4d29db708fece53b`.

**What I did:** read the kit B2472 whole, ANSWER-1 to ANSWER-9 whole, and the STATUS (1541 lines) whole except the program listings (lines 476 to 1472: only the headers and the `run_probe` diff read). Re-hashed READY.manifest and every file it names. Re-derived the sha256 values from the saved DER files and from the saved handshake text. Checked the never-twice ledger `ews/executed.txt` against every `ews-*.out` log. Read the keychain and trust-settings listings and their mtimes. Grepped STATUS, logs, scratch, certs, session and ews for key and password shapes.
**What I did not do:** no device contact. No keychain or trust command of any kind (I only read the seat's saved listings). No `.env` read and no `envsecret` run. Never opened, printed or hashed the CA private key (named below by path and mode only). Did not read the three programs' source line by line. Did not re-run any probe or lab command.

## Answers to the six questions

**(1) Every printer write matched an approving ANSWER, in order, each executed once: YES (one Minor below).**
FOUND: `ews/executed.txt` holds 10 keys. Across all logs there are exactly 10 `SENDING the one POST` lines, one each in `ews-w1x, w2x, w3x, w5x, w6x, w7x, w8x, w4x, w10x, w11x`. Their clocks give the order: P1 16:18:25, P2 16:19:10, P3 16:20:39 (ANSWER-1); `.pem` 16:24:19, `.der` 16:24:34 (ANSWER-2 items 1 and 3); CA store 16:27:08, `m577-signed2.pem` 16:27:23, P4 16:27:51 (ANSWER-3 items 2a, 2c, 2d with ANSWER-1 item 3's condition); P4 re-send under tag `a4-p4` 16:30:18, Continue 16:30:29 (ANSWER-4). The ledger order equals that order. No key repeats: the P4 re-send carries its own `ledger_tag` key, as ANSWER-4 allows.
There are five sign-in POSTs (`SignIn/Index v03`), in `ews-s1, w0, w0b, w0c, w0d`, and nowhere else. Each falls in a session an ANSWER approved (Step 3, then ANSWER-1, 2, 3 and 4, one attempt each).
The saved answers agree with STATUS: w3x `The file format is not supported.`; w5x and w6x `Certificate file not valid`; w7x `completed successfully` with `CA|B7FE0AE5`; w8x `completed successfully` with `ID|FCD944BD`.
TESTED: grep counts on the untruncated logs, cross-checked against the ledger. NOT tested: the ledger has no clocks of its own, so I proved the order from the log clocks (Info I5).

**(2) The printer presents NEWPIN2 on 443 and 7627, issued by the lab CA: PROVED.**
FOUND: `shasum -a 256` of `certs/r01-7627-after.der`, `r02-443-after.der` and `w11-443-after-continue.der` each prints `436488252755208c399c5b3fedc9db026804bc889e664dfb32c5d98138911fac`. That equals `_quarantine/ca/m577-signed2.der`.
I also re-derived it independently. I took the first certificate block out of `r01-7627-after.hs` and `r02-443-after.hs` (one certificate block each) and ran `openssl x509 -outform DER | shasum -a 256`: the same hex. The handshake lines read `s:CN=NPI5A4E46.localdomain` and `i:O=Datasec lab, CN=Datasec OXPd lab dev CA X191`, TLSv1.3, `Verify return code: 21`.
`openssl verify -CAfile _quarantine/ca/x191-devca.crt` (the certificate only) on both saved PEMs prints `OK`, and `-verify_ip 192.168.8.157` also passes on 443. The SAN is `DNS:NPI5A4E46.localdomain, DNS:NPI5A4E46, IP Address:192.168.8.157`; the EKU is serverAuth, clientAuth, emailProtection; validity runs to `Jan  1 05:26:33 2027 GMT`.
The baseline DERs (b01, b02, w1, w8, w9c) are all OLDPIN `a36e8cb9…2d96`. SHA-1 values: OLDPIN `3dcfb317…`, NEWPIN2 `fcd944bd…`, CA `b7fe0ae5…`. Each equals the list radios STATUS quotes.

**(3) The OXPdLib verdict: the bottom lines are SUPPORTED; the conclusion drawn from L03 is NOT fully supported (Major M1).**
FOUND, the three bottom lines exactly as STATUS quotes them:
- L01, A1 with `SSL_CERT_FILE` (the log prints the set line): `…rejected by the provided RemoteCertificateValidationCallback.`, at the discovery tree on 443.
- L02, A2 pinned to NEWPIN2: callback accepted, discovery tree OK, then the 7627 read fails with `…errors in the certificate chain: PartialChain`. No NameMismatch text.
- L03, A1: the same 443 rejection as L01.

Was L03 run while the trust was present? YES. `trust-after-add3-user.txt` (mtime 17:31:08) reads `Number of trusted certs = 1 … Datasec OXPd lab dev CA X191 … Policy OID : SSL`, and `kc-after-add3-login.txt` (17:31:08) holds the CA SHA-1 once. `l03-a1-keychain.out` has mtime 17:31:14 (STATUS: run 17:31:13). `kc-remove3.out` has mtime 17:31:21, and the gone-proofs all have mtime 17:31:40. Order: trust at 17:31:08, then L03, then removal. No listing was taken between L03 and the removal, so the trust state at 17:31:13 is inferred from the readings on either side. Item 3's "within 120 s" add case did not arise on attempt 3 (rc 0 after 26 s).

**(4) The keychain trust was removed, proved with controls, and nothing was left: YES.**
FOUND:
- `kc-after3-login.keychain-db.txt`: CA SHA-1 0, CA name 0, against 6 `SHA-1 hash:` entries (the same 6 as `kc-before3`).
- `kc-after3-System.keychain.txt`: 0 against 2 entries.
- `trust-after3-user.txt` and `trust-after3-admin.txt`: `No Trust Settings were found.`
- The after-listings of attempt 1 (`kc-after-*`) and attempt 2 (`kc-after2-*`) also read 0 with controls.
- `kc-remove3-agent-watch.out`: `17:31:54 SecurityAgent: none | remove pid: gone`, so no prompt was left up.
TESTED: `grep -o -i -c` of the SHA-1 and of the CA name in each listing, with the entry count as the control. NOT tested: the live keychain today (that would be a reviewer's keychain read, outside my fence beyond the saved files). Tuesday's own re-check at 17:07:27 (ANSWER-8) covers attempt 2 only.

**(5) ROLLBACK and FOR RECORDS: complete enough for a records pass and for OXPD2-87, with the corrections below.**
FOUND, present:
- The CA-store entry `CA|B7FE0AE54B2D30554F97590620FCA14EA073B0D1` and the identity now in use `ID|FCD944BD6CBD95E823E39441F1E1A3A860909AAE`, each with add time.
- The `RemoveButton` route (its confirmation marked UNMEASURED).
- The route back to OLDPIN (UseForNet on the self-signed row, then Continue, then a 443 read, then Remove), with the honest UNMEASURED that the self-signed row was not re-read after 16:30:30.
- The self-signed re-create and its cost.
- Every refusal text verbatim, in a table with what changed between tries.
- The IP-in-box-not-taken finding.
- The two `certificateFile` controls (use id `CACertFile`).
- The 2027-01-01 expiry.
- All three keychain attempts with their prompts and timeouts.
Corrections are needed: M1 (the L03 conclusion), m2 (the "FIRST" step) and m3 (the stale NOT RUN lines).

**(6) A secret printed anywhere: NONE FOUND.**
FOUND:
- `PasswordTextBox=` appears only as the masked `PasswordTextBox=<the .env value>` (6 occurrences: `logs/ews-s1.out`, `ews-w0*.out`, `scratch/s1.console`).
- The saved sign-in pages hold the empty control only. No password-typed control carries a value in `ews/`.
- No `Authorization: Basic` anywhere.
- `CSRFToken=` never appears with a value.
- The only `sessionId=` with a value is the synthetic `sessionId=v123` (STATUS line 57, `scratch/status/body_x191.md`).
- The `PRIVATE KEY` hits are the page's own words ("…with Private Key", `RsaMarkPrivateKeyExp`), in STATUS lines 57, 74, 158, 427 and two status helpers.
- The `session/` client logs and the c05 log mention a password only as `…the run stopped before the password was sent`. The FIFOs are 0 bytes, mode `prw-------`.
- Jars are in `_quarantine/jar-*.txt`, mode `-rw-------`, each from a signed-out session.
- The CA private key is at `<lane>/_quarantine/ca/x191-devca.key`, mode `-rw-------`, in `drwx------` (named only, never opened). It is not in READY.manifest.
NOT tested: I could not run `envsecret.leaks()` (it reads `.env`), so a literal password string that is not shaped like a key could not be searched for. The search was by shape only.

## Manifest
`shasum -a 256 <lane>/READY.manifest` gives `9fa20172da0cab2de56dc2eb4d29db708fece53bb5ec09dfd4de2ca241115b75`; the first 40 hex equal the READY line. The manifest has 145 lines: 144 file lines and the verdict line. I re-hashed all 144: **144 equal, 0 differ, 0 missing**. No file under `logs/`, `certs/` or `scratch/` is unlisted. Of `_quarantine/ca/` it lists only `x191-devca.crt`, `m577.csr` and `m577-signed.crt`, as the kit says. Its last line equals STATUS line 1.

## Findings

**M1 — Major. The L03 conclusion overreaches: only an SSL-policy-scoped user trust was tested.**
- FOUND: `trust-after-add3-user.txt` shows the one trust setting as `Policy OID : SSL` (from ANSWER-6's `add-trusted-cert -r trustRoot -p ssl`). STATUS line 410 nevertheless says "OS trust of the issuing CA does NOT make OXPdLib 1.8.4 … accept the printer (MEASURED)". Line 461 says "trusting the client's CA in the OS is NOT enough for OXPdLib on macOS". FOR TUESDAY 2 tells the board "the Mac-side option does not rescue OXPdLib".
- Why that goes too far (DERIVED, not run): I recall that .NET's macOS chain builder evaluates with Apple's *basic X.509* policy, not the SSL policy. If so, a trust setting constrained to the SSL policy would not be consulted, and the root stays untrusted. That would give exactly L01's message. The probe also prints no `SslPolicyErrors` flags on A1, so L03 cannot tell a chain error from any other rejection.
- Never tested: a trust with no policy constraint (no `-p`). Never tested: the 7627 path (L02 shape) with OS trust present.
- TESTED: I read the listing. NOT tested: the .NET policy behaviour on this Mac. My .NET reading is from memory, UNMEASURED here.
- HOW to fix: rewrite lines 410 and 461 and FOR TUESDAY 2 as "an SSL-policy-scoped login-keychain trust did not make OXPdLib accept the printer; whether an unconstrained trust does: UNMEASURED". The verdict line itself (FAILS, and its bottom exception) stands. Not a seat fault: ANSWER-6 fixed the `-p ssl` form.

**m2 — Minor. FOR RECORDS presents "CA in the store FIRST" as a required step, though nothing shows it was needed.**
- FOUND: step 3 (STATUS line 439) is headed "Put the CA in the printer's CA store FIRST". But line 452 says which of the two simultaneous changes (CA in store, or certificate matching the CSR's EKU and names) the printer needed is UNMEASURED.
- HOW: mark step 3 "done here; whether required: UNMEASURED (line 452)", so the OXPD2-87 work does not inherit an unproven precondition.

**m3 — Minor. Stale NOT RUN lines contradict the record.**
- FOUND: STATUS line 1528 reads "No third OXPdLib run; no keychain or trust-store change on this Mac (Step 8's STOP)". L03 was a third run, and three keychain changes were made (lines 343 to 409).
- HOW: rewrite it to "no fourth OXPdLib run; keychain changes only as ANSWERS 6, 7 and 9 ruled, each removed and proved gone". A records pass copying NOT RUN would otherwise record a false "no machine change".

**m4 — Minor. P3's first install went out on a field the approved plan did not name.**
- FOUND: ANSWER-1 approved P3 as PLANNED (`--file SignedCertFile=…`, STATUS line 91). `ews-w3x.out` and ledger key 3 show the POST was sent with `certificateFile` (DEVIATIONS 7), without a new ANSWER.
- ANSWER-2 later ratified it ("was right … not a fault"), and the field was the page's own correct one. Record only; no action beyond what DEVIATIONS 7 already says.

**I1 — Info.** Both after-handshakes carry ONE certificate (the leaf); the printer does not send the CA. This is consistent with L02's `PartialChain`, and means any client must hold the issuing CA locally. FOR RECORDS does not say this; it is worth one line for OXPD2-87.

**I2 — Info.** DEVIATIONS 14 says C1 was "approved in ANSWER-1 for P1's form". ANSWER-1 item 4 approved C1 without that limit, so using it for the Continue form was within approval. The wording only is off.

**I3 — Info.** Three things persist on the printer and are recorded: session 3's P4 confirmation (operation `a91690f1…`) was left unanswered; the CA-signed identity and the lab CA expire on 2027-01-01, about 30 days out (FOR TUESDAY 4); the printer's behaviour at expiry is UNMEASURED. Someone needs to own a date before then.

**I4 — Info.** `logs/kc-*.txt` keep full `find-certificate -a -Z` listings of the product owner's login and System keychains (6 and 2 entries). They hold no secrets, but they are personal machine data inside the project's `.tools/`. Worth a privacy glance before anything from this lane is shared.

**I5 — Info.** `ews/executed.txt` carries no clocks, so the order is proved only by joining it to the log clocks. That is sufficient here; a clock per key would make the ledger stand on its own.

**I6 — Info.** Seven admin uses in all (C02, Step 3, W0, W0', W0'', W0''', C06), all accepted. That is above the kit's four (D3), but each of the extra sign-ins was an approved "one sign-in attempt" in ANSWER-2, 3 and 4.

## Summary
The device record is sound:
- Every write was approved, sent once, and in order.
- NEWPIN2 is proved on both ports from the saved DER, chaining to the lab CA.
- The control reads behave as predicted (C05 exit 4, C06 exit 0).
- The keychain trust was present for L03 and proved gone with controls.
- No secret was found.
- The manifest is intact.
The one Major is interpretive: the record states as measured that OS trust cannot rescue OXPdLib on macOS, but only an SSL-policy-scoped trust was tested. Fix M1, m2 and m3 in STATUS before the records pass or the board line; no device or Mac action is needed for that.

GATE B2479: GO WITH FINDINGS @ 9fa20172
