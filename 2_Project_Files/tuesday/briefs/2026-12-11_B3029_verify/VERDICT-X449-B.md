# VERDICT X449 reader B (B3029; adversarial, security)

Read at `date` 2026-12-11 07:21:54 to 07:22:51 AEDT. Clone `<lane>/clone` HEAD fba2c5a752b2848ae2e16b64e5a1ff6b30f40ad9 (= expected). GET: main 244ec064bad2632746f70645023d2b939e1177c8 (did not move); compare main...branch ahead 1, behind 0, 4 files, last commit fba2c5a7. Read only throughout; no builds; no writes under `!CODING`.

## 1. StoreCertificate: the new catch (SC:107-126)
- **Scope of the catch.** The try holds only the enumeration of `certificate.Extensions`, the OID compare, the `X509EnhancedKeyUsageExtension` wrap (SC:114) and the lazy decode in `EnhancedKeyUsages` (SC:115). Only `CryptographicException` is caught. Every earlier refusal (store, missing, unreadable, not valid now) has already been decided before SC:105, so the catch cannot swallow any of them. The name check (SC:134-150) comes after it.
- **Wrong kind possible? (Info.)** A `CryptographicException` raised while enumerating `Extensions` for a reason other than the usage extension would be reported as `TlsNotServerAuth` rather than `TlsUnreadable`. In practice this is unlikely: the certificate has already loaded through `LoadPkcs12` (SC:83), and the typed extensions .NET creates decode lazily. Even in that case the build is still refused (fail closed), and only the kind name is off. Not a security issue.
- **Can a certificate without server auth get through? No new path.**
  - *Absent extension:* passes (`!ekuPresent`, SC:128). This is unchanged and documented ("no such extension passes", SRM:726), and it matches RFC 5280 (no extended key usage means no restriction).
  - *Critical flag:* `Critical` is passed into the wrap but does not change the decode. A malformed critical extension takes the same catch and is refused. Untested; the seat's STATUS LIMITS says so.
  - *Multiple usage extensions:* the loop ORs over every instance. If one instance lists `clientAuth` only and a second lists `serverAuth`, the certificate passes. If any instance is unreadable, the certificate is refused (fail closed, and new in this change). RFC 5280 forbids duplicate extensions, so whether the platform loader even admits such a certificate is UNMEASURED. This behaviour predates the diff and was not widened by it (Info; a backlog candidate for a "more than one usage extension is refused" rule).
  - *anyExtendedKeyUsage (2.5.29.37.0):* not matched against 1.3.6.1.5.5.7.3.1, so it is refused. That is stricter than RFC 5280's any-purpose reading (fail closed). Unchanged by the diff (Info).
- **Who supplies the certificate.** The operator does. `Suite:Tls:CertificateSecret` and `Suite:Tls:KeySecret` (SuiteHostOptions.cs:23,26) name two secrets in the host's `ISecretStore`, and the deployment copies their values in from the client's key vault (SRM:706-711). `ServerHost.Build` (ServerHost.cs:161-165) is the only caller. No HTTP caller or device chooses the value. The input is trusted configuration, read once at build.

## 2. Disposal and exception types
- **New catch:** `throw Refused(TlsNotServerAuth, certificate, issuers)` disposes the PKCS#12-loaded certificate and every issuer before the throw (SC:201-213), so the private key handle is released. On Windows this also removes the ephemeral key container that the PKCS#12 import created, instead of leaving it for the finalizer. The `finally` (SC:154-172) still disposes both store values and zeroes `certificateChars`, `keyChars` and `export` on this path. The temporary `made` certificate was disposed earlier by `using` (SC:78). All refused paths after SC:83 now go through `Refused`.
- **Minor (UNPINNED):** no cell asserts that the certificate or issuers are disposed on a refused path. W12 asserts Kind, `Setting` null and the message prefix only. W01 checks disposal of the store values on the success path only (CCT:28,47). The claim "disposed before the throw" in the commit message and in STATUS FOR RECORDS is true by reading SC:125 and SC:203-209, but no test measures it.
- **Exception types escaping Load:**
  - Before: a `CryptographicException` ("ASN1 corrupted data.", as STATUS red-first measured) escaped `Load` and `ServerHost.Build` (the catch-all at ServerHost.cs:167 disposes the app and rethrows), and the certificate was left undisposed.
  - Now: the same input yields `SuiteHostException(TlsNotServerAuth)`, which is already the documented type (`<exception cref="SuiteHostException">`, SC:35). No exception type escapes now that did not before.
  - A non-`CryptographicException` from the usage read would still escape undisposed, as before. STATUS LIMITS records this; the constructor at SC:114 can throw only `ArgumentNullException`, on a null argument, which is not reachable here (Info).
- The framework's message is not passed on: `Refused` builds a fresh `SuiteHostException(kind)`.

## 3. ScanRoutes (+3 -1)
Comment only: SR:720-722 turns a one-line `<summary>` into three lines. The `ListId` property, the `SharePoint` factory (SR:744-759, `values.Count > 0 && listId is null` throws) and every route are byte-identical to main. There is no behaviour change, so no caller can pass a value it chooses through this change.

## 4. Hosted and hygiene
- **check-runs on fba2c5a7 (GET):** 4 in total: linux success, rules success, secret-scan success, windows success. All are completed and all have head_sha fba2c5a7.
- **STATUS hosted line against kit S2:**
  - total 6283 on both legs = 6282 + 1 (the job logs read `total: 6283` twice on linux and twice on windows);
  - rules Ran 166, floor 166 (the S2 stamp correction, 166/166);
  - RULES clean (1217 files) = S2's 1217;
  - skipped 4 on linux and 21 on windows (hosted3.out and STATUS);
  - guards 48 on linux and 49 on windows = S2;
  - hosted3.out ends `HOSTED fba2c5a752b2848ae2e16b64e5a1ff6b30f40ad9: PASS`.
  - All of these match.
- **Commit message:** it equals kit M1-M6. Non-ASCII 0. Pattern `X4nn`, `B30nn`, `seat`, `tuesday`, `kam`, `kreiser` (case ignored): 0 in the message and 0 in the added lines. Author and committer are `Kam Kreiser kamil.kreiser@datasec.com.au` (the configured identity, which is git metadata and not message text). Non-ASCII in the diff: 0.

## Findings
- Blocker: none.
- Major: none.
- Minor: refused-path disposal of the certificate and issuers is UNPINNED by any cell (true by reading SC:125, SC:203-209).
- Info:
  - Two usage extensions are ORed, so one with `serverAuth` passes beside one without it (this predates the change; candidate backlog item).
  - An unrelated `CryptographicException` from enumerating `Extensions` would be named `TlsNotServerAuth` (fail closed).
  - The critical malformed usage extension is untested (same code path).
  - A non-`CryptographicException` from the usage read still escapes undisposed (as before; recorded in STATUS LIMITS).

VERDICT B3029B: GO
