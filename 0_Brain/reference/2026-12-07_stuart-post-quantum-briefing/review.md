# Review: Stuart's "Post-quantum PDF signing: briefing for the technical team" (5 Dec 2026), as it bears on Platform K

Reviewer: Wednesday fleet reviewer, 2026-12-07. Read-only review; nothing was changed, filed or sent.

## BLUF

1. **What it is:** an 8-page briefing from Stuart about **Platform S's** .NET PDF signer (iText 9.8.1.1, BouncyCastle 2.7.0, tickets PS-158 / PS-1920). It says post-quantum (ML-DSA) PDF signing works in the libraries but not in the product, and that Adobe, public CAs and public timestamp authorities do not support it yet.
2. **Is Platform K affected?** Not directly. Platform K has no PDF signer, no iText, no BouncyCastle and no .NET. Every one of the five changes and four decisions in the document is in Platform S code. K is affected at three edges: its X.509 issuer-signing path (`sign-cert`, RSA/EC/Ed25519 only), its RFC 3161 timestamping service (same kind of public TSAs, classical algorithms only), and the anchors it writes for Platform S's `sign` events.
3. **Worth doing now (small):** (a) bring K's own PQC migration plan up to date. It is dated 2026-06-27, says KS-328 is not started although the code shipped, and has nothing on document signatures or timestamps. (b) Write down, as a decision for Kam and Stuart, that a K Cardano anchor of a signed file's SHA-256 is algorithm-independent evidence that the signature existed, which covers part of the "long-term validation" gap Stuart lists in section 5.
4. **Can wait:** ML-DSA in K's issuer-cert signing (KS-330 is archived and "paced by longevity"), PQ timestamp tokens, and the JWT hybrid (KS-329). None of these has a working external service to lean on today, and JWTs are short-lived.
5. **Not verified:** every outside-world claim in the briefing (Adobe, DigiCert, Sectigo/GlobalSign, the ISO 32000 status, the .NET `IsSupported` results), apart from RFC 9882, which I confirmed. I also did not check whether K's runtime (`node:24-alpine`, floating tag) can parse or sign ML-DSA. Frame: K was read at the **local** `develop` = `0e6479d7` (2026-11-10). I did not fetch, so origin may be ahead.

---

## 0. Frame and method

- **Document:** `f-95ae0a6fd8ee_Post-quantum_PDF_Briefing_Dev_26.pdf`. `pdfinfo` reports 8 pages, text-based, with no images (`pdfimages -list` is empty). All 8 pages extracted. Words per page from `pdftotext`: 290 / 272 / 247 / 39 / 245 / 215 / 334 / 168. Page 4 is short because it holds only the section 3 heading and one sentence; I rendered it as an image to confirm, and the rest of the page is blank. **No page was unreadable.**
- **Platform K tree:** `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files`. The checked-out branch is `develop`. `HEAD` = `develop` = `origin/develop` = `0e6479d7b6c06b6f8a77aae1cbad167afbdaa089`, last commit "Tue Nov 10 14:07:53 2026 +1100". **I made no fetch (forbidden)**, so commits pushed to origin after 10 Nov are outside the frame. All reads were `git -C <repo> grep … develop` / `git show develop:<path>`, so untracked working-tree files are also outside the frame.
- **Search scope:** `Blockchain/Dev/` (services, packages, shared, frontend, sdk, connectors, docs, docker). Lockfiles were excluded from text greps and parsed separately. Language census: 605 `.cs/.py/.go/.rs/.java/...` files in the repo, almost all under `systemTest/schemathesis` (Python test tooling). **No `.cs` or `.csproj` exists under `Blockchain/Dev`.** K is TypeScript/Node plus an Aiken contract, a Flutter connector and a Python SDK.
- **Platform S:** a copy exists at `/Volumes/DevMASTER/!CODING/Secuura/platform-s-main`, but it is **not a git repository**. Its `PdfProcessingService.cs` is 818 lines, dated 16 Jun, and contains no line 878 or 922. **Stuart's line references (`PdfProcessingService.cs:878`, `:922`, `IPdfSignatureVerificationService.cs:115`, develop `a448c2a2`) cannot be checked from this workspace.** I did not review Platform S.

---

## 1. Faithful summary of the document

**Author and date:** Stuart Jamieson, 5 Dec 2026. The checks were run on 4 Dec 2026 "for PS-158" (p.1).

**Summary claims (p.1):**
- "The libraries we already ship can sign a PDF with the post-quantum algorithms ML-DSA and SLH-DSA, but the product cannot yet, and the outside services a customer would rely on do not support them. Nothing in the product has changed."
- The product signs with classical algorithms only. An ML-DSA certificate is refused at upload, and signing would fail on the reserved signature space.
- BouncyCastle 2.7.0 and iText 9.8.1.1 sign and verify. OpenSSL and pyHanko confirm the result. A PQ counter-signature leaves the first signature intact.
- Adobe, public CAs and public TSAs do not support it. "A recipient opening the PDF in Acrobat cannot validate the signature."
- "Five changes are required, after four decisions. One of the five is a defect that exists today: a PDF with two signatures reads as not valid. It is ticketed as PS-1920."
- "The next review is due 4 Mar 2027."
- "The full record is a note in the repository, in PR #1691."

**Section 1, Current state (pp.1–2):** describes Platform S `develop` at `a448c2a2` (4 Dec 2026): itext 9.8.1.1, itext.bouncy-castle-adapter 9.8.1.1, BouncyCastle.Cryptography 2.7.0, .NET 10.0.15, Ubuntu 24.04. A table covers certificate upload (`CertificateController.Upload`, `PersonCertificateController.Upload`, which use .NET `X509CertificateLoader.LoadPkcs12` and throw on an ML-DSA key), key loading (BouncyCastle reads the key, then the .NET call throws), PDF signing (`PdfProcessingService`: PAdES/CAdES, SHA-256, append mode, signature space 0, which gives "Not enough space"), timestamps (`PdfSigning:TsaUrls`: DigiCert, GlobalSign and Sectigo, all returning RSA-signed tokens), and PDF verification (`PdfSignatureVerificationService`: .NET cannot build the chain, so trust falls back to "registered signer"). Other formats are detached `.p7s` (SignedCms), Office (SignedXml, RSA only) and images (c2patool); none of these was tried. An algorithm-independent defect: with two signatures, the first reads as not valid.

**Section 2, What works (pp.2–3):** BouncyCastle 2.7.0 handles ML-DSA-44/-65/-87, SLH-DSA, X.509, CMS, .pfx and RFC 3161 tokens; an ML-DSA timestamp token needs the `SignerInfoGenerator` constructor. iText 9.8.1.1 signs and verifies, and calls its own support "pre-standard until ISO 32000 defines it". OpenSSL 3.6.5 verifies the ML-DSA-65 signature and rejects it after a one-byte change. pyHanko 0.38.2 judges it valid, trusted and whole-file. A private CA was not tried (DigiCert lists ML-DSA for its private CA). A self-hosted TSA on BouncyCastle issued a 10,588-byte ML-DSA-65 token that pyHanko and `openssl cms -verify` accept. RFC 9882 (ML-DSA in CMS) is a "Proposed Standard dated October 2025". An ML-DSA-65 counter-signature appended to an RSA-signed PDF leaves both signatures intact, with the first file a byte-for-byte prefix of the second.

**Section 3, What is not available (pp.4–5):** Adobe Acrobat/Reader (staff quotes of 29 Sep 2025 and 30 Mar 2026; not run on their files). No public CA issuing ML-DSA document-signing certificates (DigiCert page last modified 30 Sep 2026; one search found nothing from Sectigo or GlobalSign). No public TSA issuing ML-DSA tokens. .NET 10 `MLDsa`, `SlhDsa`, `MLKem` and `CompositeMLDsa` all report `IsSupported` = False in the app image and on macOS. No published ISO PDF standard. OpenSSL `ts` cannot issue or verify an ML-DSA token. BouncyCastle's FIPS adapter for iText has no PQ support. The document says itself that the CA and TSA rows "rest on one search each plus DigiCert's page. They are not a survey of the market" (p.5).

**Section 4, Changes required (pp.5–6):** "Five places in the product would have to change before it could sign with ML-DSA. None has been changed, and no build is scheduled."
1. Read uploaded certificates without .NET `LoadPkcs12` (PS-158).
2. Reserve the signature space explicitly. `PdfProcessingService.cs:922` passes 0; the counter-signature needed 17,854 bytes, or 28,467 with a timestamp (PS-158).
3. Let an earlier signature read as valid when only signatures follow it (`IPdfSignatureVerificationService.cs:115`; PS-1920). This is a defect today: "Item 3 affects any PDF with two signatures today, so it has its own ticket and can be fixed without waiting for the rest." (p.6)
4. Add a source of PQ timestamps (PS-158, decision 3).
5. Change what the appended revision contains, if a strict validator matters (no ticket).

Also on p.6: "One thing needs no change. The product always signs in append mode (`PdfProcessingService.cs:878`)."

**Four decisions "before any build", recorded on PS-158 (p.6):** (1) which validator counts as independent, given that Adobe has no support; (2) "Whose key counter-signs an archived document. Every signing certificate is uploaded by a person or an organisation, and the platform has none of its own."; (3) where a PQ timestamp comes from; (4) whether detached `.p7s`, Office and image signatures are in scope (PS-158 covers PDFs only).

**Section 5, Not checked (pp.6–7):** Adobe on their files; an ML-DSA signature made by the product itself; publicly trusted certificates or timestamps; SLH-DSA beyond the basics; other formats; long-term validation ("No revocation data and no document timestamp were added"); whether SHA-256 with ML-DSA-65 is acceptable; speed under load. "The next review is due 4 Mar 2027. It comes sooner if any of these happens: the three packages change version, ISO publishes the PDF rules, Adobe validates one of these signatures, the runtime image gains MLDsa support, or a public certificate or timestamp authority offers ML-DSA." (p.7)

**Section 6 (p.7):** the full record is `docs/post-quantum-signing-library-review.md` in PR #1691, which is not on develop until it merges. The ticket is PS-158 in the Linear project "Post-Quantum Cryptography Migration".

**What it asks of anyone, read strictly:** the document does not address Platform K and asks K's developers for nothing. Its asks are internal to Platform S: the four decisions, the five changes, PS-1920 now, and the review on 4 Mar 2027. It contains no instructions to run, install or send anything.

---

## 2. Relevance to Platform K, measured from the code

All evidence below is at `develop` `0e6479d7`; paths are relative to `Blockchain/Dev/`.

### 2.1 What Platform K uses today

| Surface | What K does (evidence) | Quantum-safe? |
|---|---|---|
| **PDF signing / PDF signature verification** | **None.** A grep for `itext\|BouncyCastle\|X509CertificateLoader\|SignedCms\|SignedXml\|c2patool` over `Blockchain/Dev` (excluding lockfiles) returned 3 lines, all unrelated (`cascades`, `author_submitExtrinsic`). A grep for `PAdES\|CAdES\|signpdf\|pyhanko\|ByteRange\|/Sig\|AcroForm` returned only prose, such as `services/originate/src/routes/documents.ts:3257` "(watermark, future PAdES)". The same tool on the same tree returned 58 lines for `pkijs` (control). The only PDF library in K is `pdfkit` 0.17.2 (`services/analytics`), which generates reports. The design decision is recorded at `docs/PLAN-stuart-peter-2026-05-14.md:301`: "JSON envelope is **out-of-band** … NOT embedded in the file … Embedding (XAdES for DOCX, exiftool sidecar for images, PAdES for PDF) is the v2 path." | n/a |
| **Document signing with an issuer X.509 cert** (`POST /api/documents/:id/sign-cert`, the closest K analogue to Stuart's subject) | `services/auth/src/services/issuerCert.ts`. It parses an uploaded PEM cert with Node `crypto.X509Certificate` (l.112), takes a SHA-256 cert fingerprint (l.142) and signs the 32-byte document hash with `crypto.sign` (l.359). The algorithm comes from `pickSignAlgorithm` (l.300–307): `RSA → RS256`, `EC → ES256`, `ED25519 → EdDSA`, **anything else throws `UNSUPPORTED_KEY_ALGORITHM`**. The envelope type is fixed to `'RS256' \| 'ES256' \| 'EdDSA'` (l.289), and so is the OpenAPI (`services/auth/src/auth.openapi.ts:3442` `z.enum(['RS256', 'ES256', 'EdDSA'])`). The chain is not validated in v1 (l.25–27), and `aatl` (Adobe Approved Trust List) is reserved (l.28–29). The envelope is stored out-of-band on a new document row whose contentHash equals the source's (`services/originate/src/routes/documents.ts:3235–3246`, `3393–3420`). | **No** (classical only, and an ML-DSA key would be refused at l.307) |
| **Issuer private-key storage** | K **holds tenants' issuer private keys**, encrypted at rest with `encryptField` and AAD bound to the certId (`issuerCert.ts:245–272`). Compare Stuart's decision 2: "the platform has none of its own". | AES-256-GCM at rest: yes |
| **Verification of the `.sig.json` envelope** | **No server-side or client-side verifier was found.** `crypto.verify` / `createVerify` in services and packages return 3 sites: `packages/shared/src/cardano/wallet.ts:411` (CIP-8), `packages/shared/src/vc/verifier.ts:396` (VC) and `issuerCert.ts:225` (the key-match nonce at upload). A grep for `subtle.verify\|crypto.verify\|sig-json\|sigJson` over `frontend`, `sdk` and `connectors` returned nothing; `contentHash` on the same trees returns lines (control). The envelope is served raw at `GET /api/documents/:id/sig-json` (`documents.ts:3727`). | n/a |
| **Cardano anchor transaction signing** | Ed25519 vkey witness: `services/anchoring/src/cardano/transaction.ts:237` `fixedTx.sign_and_add_vkey_signature(wallet.paymentKey)`. The key is derived from a BIP-39 mnemonic (`cardano/wallet.ts:28–39`). Metadata uses CIP labels 674/675 (`transaction.ts:6`, `214–225`). Also `lucid.selectWallet.fromSeed` in `cardano/threadTokenMint.ts:277`. | **No** (Ed25519; set by the Cardano ledger, not by K) |
| **Document fingerprint / commitment** | SHA-256 of the file bytes: `services/originate/src/routes/verification.ts:870`, `:905`, `verificationV2.ts:518`. The anchor schema is fixed at 64 hex characters: `services/anchoring/src/anchorSchema.ts:220` `contentHash: z.string().regex(/^[a-f0-9]{64}$/i …)`, and **no hash-algorithm field is anchored**. The Merkle batch uses SHA-256 `hashPair` (`services/anchoring/src/index.ts:1978–1980`). BLAKE2b is used by `packages/shared/src/crypto/index.ts:28,39` and `services/originate/src/utils/crypto.ts:19`. Counts across services and packages (non-test): `createHash('sha256` 68, `blake2b` 3, `sha1` 1 (HIBP k-anonymity, `services/auth/src/services/password.ts:162`), `md5` 1. | Generally considered adequate at 256 bits. My understanding, not checked against a standard here |
| **Platform S events anchored by K** | K anchors S's lifecycle events, including the verb `'sign'` (`anchorSchema.ts:20–23`), with `contentHash`, optional `certId` (l.226), the client-asserted `timestamp` (l.246) and S's HMAC-SHA256 `identityCommitment` (l.207, 247–250). | Anchored hash: yes. Chain signature: Ed25519 |
| **RFC 3161 timestamps** | `services/timestamping`. Providers are listed in `src/tsa/qualified-tsa.ts:107–185`: D-Trust, Swisscom, QuoVadis (DigiCert), Certum, GlobalSign UK, DigiCert, Sectigo, Entrust. The verifier (`src/tsa/rfc3161-verify.ts`, KS-1404, last changed `d784b613c` 2026-10-05) has a closed signature table at l.84–90 (RSASSA-PKCS1-v1_5 SHA-256/384/512, ECDSA P-256/P-384) plus rsaEncryption/RSA-PSS handling (l.56–60, 109–152). An unknown OID gives `unsupported signature algorithm` (l.152), which fails closed. Trust anchor: D-Trust root only by default (l.27–33). Not checked: CRL/OCSP (l.35–36). | **No** (an ML-DSA token would be refused, safely) |
| **JWT / session tokens** | RS256 only, through the crypto-agility registry `packages/shared/src/crypto/registry.ts:43–49` (`RS256 … quantumSafe: false`; ML-DSA-65 is a commented placeholder at l.45). Signing is at `services/auth/src/services/jwt.ts:175–181`. The key is loaded from Azure Key Vault secret `jwt-private-key`, with an always-on env fallback (`jwt.ts:48–55`, `106–118`), and `kid` supports rotation. Also `packages/shared/src/security/token-rotation.ts:116,220,290` defaults to `HS256`. | **No** (but short-lived, so there is no harvest-now risk for forgery) |
| **Webhook / emitter signatures** | HMAC-SHA256: `services/originate/src/routes/webhooks.ts:442`, `packages/shared/src/security/emitterSignature.ts:115`. | Yes (symmetric) |
| **Wallet / VC signatures** | CIP-8 COSE Ed25519 verify at `packages/shared/src/cardano/wallet.ts:411`. VC presentations use `Ed25519Signature2020` (`services/vc-issuer/src/routes/presentations.ts:265–267`), with an HMAC dev placeholder (l.276–279). | No |
| **TLS that K configures** | `docker/nginx-gateway/nginx-production.conf:169` `ssl_protocols TLSv1.2 TLSv1.3`, `:192` `ssl_ecdh_curve X25519MLKEM768:X25519:secp256r1`. The Azure ACA edge is classical (plan §2, KS-341 parked). | Hybrid PQ KEM at the self-hosted edge |
| **At-rest key wrap** | `packages/shared/src/crypto/hybrid-kem.ts`: MLKEM768X25519 + HKDF-SHA256 + AES-256-GCM (KS-328, commits `66e2998b7` / `94a4a6b3e`, 2026-06-28), used by `services/nft-certificate/src/services/encryption.service.ts:134`. | Yes (hybrid) |
| **Platform wallet key storage** | Mnemonic from env: `services/anchoring/src/cardano/index.ts:73` `process.env.PLATFORM_WALLET_MNEMONIC`. The plan's Phase 0 KMS move is still listed as pending (plan §5, l.78–81). | n/a (key hygiene, not PQ) |
| **Runtime** | `node:24-alpine`, floating tag (e.g. `services/auth/Dockerfile:8,15,41`, `services/timestamping/Dockerfile:35`). Its OpenSSL version, and whether Node's `crypto` exposes ML-DSA here, is **UNVERIFIED BY ME**. Note that `hybrid-kem.ts:13–14` still says "Node 20's OpenSSL 3.0 has no native ML-KEM", which is stale for a Node 24 image. | — |

### 2.2 Crypto library versions (resolved, from `package-lock.json` at `develop`)

Parsed with a script over every `Blockchain/Dev` service/package lockfile (all lockfileVersion 3). The root `Blockchain/Dev/package-lock.json` resolves:
`@cardano-sdk/crypto 0.4.5,0.4.7` · `@emurgo/cardano-message-signing-nodejs 1.0.1,1.1.0` · `@emurgo/cardano-serialization-lib-nodejs 12.0.0-alpha.30,15.0.3` · `@lucid-evolution/lucid 0.4.34` · `@meshsdk/core 1.9.1` · `@noble/curves 2.2.0` · `@noble/hashes 1.8.0,2.2.0` · `@noble/post-quantum 0.6.1` · `argon2 0.41.1` · `asn1js 3.0.10` · `bcryptjs 3.0.3` · `blake2 4.1.1` · `jose 6.2.3` · `jsonwebtoken 9.0.2,9.0.3` · `libsodium-wrappers-sumo 0.7.10,0.8.4` · `pdfkit 0.17.2` · `pkijs 3.4.1`.
Per service: auth has `jsonwebtoken 9.0.2`, `cardano-serialization-lib 12.0.0-alpha.30`, `cardano-message-signing 1.0.1`. Anchoring and nft-certificate have `cardano-serialization-lib 15.0.3`. Timestamping has `pkijs 3.4.1`, `asn1js 3.0.10`. mcp-server has `jose 6.2.2`.
Side note: `node-forge ^1.4.0` is declared in `Blockchain/Dev/package.json` but has no `node_modules/node-forge` entry in the root lockfile (a grep for it returned nothing, while `node_modules/pkijs` returned line 18360), and nothing imports it. This is lockfile drift, unrelated to PQ.

**None of iText, BouncyCastle, .NET, pyHanko or OpenSSL-as-a-dependency appears in K.** `@noble/post-quantum 0.6.1` is K's only PQ library today, used for ML-KEM. Whether its 0.6.1 release exposes ML-DSA/SLH-DSA is **UNVERIFIED BY ME** (I believe it does, but I did not check).

### 2.3 Claim-by-claim relevance

| # | Document claim / recommendation | Relevant to K? | Why (evidence) |
|---|---|---|---|
| C1 | Product signs classically; ML-DSA cert refused at upload | **Analogous, not the same code.** | K's upload is Node `X509Certificate` (`issuerCert.ts:112`), not .NET. Whether it parses an ML-DSA cert is untested. Signing would be refused at `issuerCert.ts:307` regardless. |
| C2 | Signature space 0 → "Not enough space" (`PdfProcessingService.cs:922`) | **No.** | K embeds nothing in PDFs (§2.1, row 1). |
| C3 | Two-signature PDF reads as not valid (PS-1920) | **No.** | K has no PDF signature verifier. |
| C4 | Append mode keeps the first signature intact | **No.** | K never modifies bytes for `sign-cert` (`documents.ts:3393–3394`). |
| C5 | BouncyCastle/iText/OpenSSL/pyHanko can do ML-DSA | **Informational.** | K uses none of these. The matching question for K is whether Node 24's OpenSSL or `@noble/post-quantum` can sign ML-DSA. UNVERIFIED BY ME. |
| C6 | Self-hosted ML-DSA TSA works; public TSAs return RSA tokens | **Relevant to `services/timestamping`.** | K uses overlapping public TSAs (`qualified-tsa.ts:107–185`, including DigiCert, GlobalSign, Sectigo). Its verifier accepts only RSA/ECDSA (`rfc3161-verify.ts:84–90`), so it would refuse an ML-DSA token. That is correct behaviour today. |
| C7 | Adobe cannot validate PQ PDF signatures | **Only for K's v2 PAdES path** (`PLAN-stuart-peter-2026-05-14.md:301`), which is not started. It also bears on the reserved `aatl` trust level (`issuerCert.ts:28–29`). |
| C8 | No public CA issues ML-DSA document-signing certs | **Relevant to KS-83 issuer certs** if K ever accepts ML-DSA issuer certs. Today it cannot use them anyway. |
| C9 | .NET 10 `MLDsa` etc. unsupported in the image | **No** (K is not .NET). | The K analogue, Node's support in `node:24-alpine`, is unmeasured. |
| C10 | RFC 9882 = ML-DSA in CMS | **Relevant if** K ever emits CMS (PAdES v2, or a K-run TSA). | Not today. |
| C11 | Long-term validation not added (no revocation, no document timestamp) | **Yes, as an opportunity.** | K already anchors S's `sign` events by SHA-256 `contentHash` on Cardano (`anchorSchema.ts:20–23, 220`). An anchor proves that particular bytes existed at a block time, and that proof does not depend on the signature algorithm. For an appended counter-signature, the new file bytes give a new hash and a new anchor. This needs no K code, only a decision to rely on it and to state it. |
| C12 | Decision 2: whose key counter-signs an archived document | **Yes, as a design question for K too.** | K's `sign-cert` uses tenants' uploaded keys, which K stores (`issuerCert.ts:245–272`). K, like S, has no platform document-signing key. The Cardano wallet key is a ledger key, not an X.509 signer. |
| C13 | SHA-256 with ML-DSA-65 acceptability not checked | **Indirectly.** | K signs a raw SHA-256 digest (`issuerCert.ts:353–359`). Any future ML-DSA here would face the same pairing question. |
| C14 | Next review 4 Mar 2027; earlier triggers | **Useful to mirror** for K's plan. | K's plan has no review date (`POST-QUANTUM-CRYPTO-MIGRATION-PLAN.md:4`, "Last updated: 2026-06-27"). |

### 2.4 What K's own PQ plan says, and where it is stale

`docs/security/POST-QUANTUM-CRYPTO-MIGRATION-PLAN.md` (last commit `5f3497f0c`, 2026-06-28):
- l.19: "**Signatures / non-repudiation:** JWTs (RS256) and any document/anchor signature meant to hold for years."
- l.57: target "`ML-DSA-65` (FIPS 204), hybrid with RS256" for "JWT, future document/anchor".
- l.122: "Data-at-rest RSA→ML-KEM, CBC→GCM | ☐ not started (KS-328)". **This is stale for K's half:** `hybrid-kem.ts` shipped in `66e2998b7` (2026-06-28) and is used by nft-certificate. The Platform S CBC→GCM half is not checked here.
- The plan does not mention `sign-cert` / KS-83 issuer signing, RFC 3161 timestamps, or Cardano Ed25519 anchoring as PQ surfaces. The board row `docs/BOARD-CATALOGUE-2026-09-02.md:193` reads: "KS-330 | **ARCHIVED** | Phase 3 — Issuer certs + VC PQC signing (ML-DSA, dual-sign) | Phase 3 — paced by longevity, sequenced behind phase 2." KS-329 (JWT hybrid) is "Kam RULED 2026-09-02 … design is settled, build is mine" (l.192). Whether KS-329 has been built since is outside my frame.

---

## 3. Outside-world claims: verification status

| Claim (page) | Status |
|---|---|
| RFC 9882 "ML-DSA in CMS", Proposed Standard, October 2025 (p.3) | **Partly verified.** rfc-editor.org/rfc/rfc9882.html shows the title "Use of the ML-DSA Signature Algorithm in the Cryptographic Message Syntax (CMS)", "This is an Internet Standards Track document", © 2025. I did not see the month on the page. |
| Adobe Acrobat/Reader do not validate PQ PDF signatures; staff quotes of 29 Sep 2025 and 30 Mar 2026 (p.5) | UNVERIFIED BY ME |
| DigiCert CertCentral does not issue public ML-DSA certs (page modified 30 Sep 2026); DigiCert private CA lists ML-DSA (pp.3, 5) | UNVERIFIED BY ME |
| No ML-DSA offering from Sectigo or GlobalSign; no public ML-DSA TSA (p.5) | UNVERIFIED BY ME (and the document says itself it is "not a survey of the market") |
| DigiCert RSA-4096, GlobalSign RSA-3072, Sectigo RSA-4096 TSA tokens (p.5) | UNVERIFIED BY ME. Consistent in kind with K's verifier, which only needs RSA/ECDSA for its pinned providers (`rfc3161-verify.ts:56–58`) |
| ISO 32000 has no PQ signature rules; iText calls its support pre-standard (pp.3, 5) | UNVERIFIED BY ME |
| .NET 10 `MLDsa`/`SlhDsa`/`MLKem`/`CompositeMLDsa` `IsSupported` = False in their image and on macOS (p.5) | UNVERIFIED BY ME (and specific to S's image) |
| OpenSSL 3.6.5 / pyHanko 0.38.2 results; OpenSSL `ts` cannot handle ML-DSA tokens (pp.3, 5) | UNVERIFIED BY ME |
| BouncyCastle FIPS adapter for iText has no PQ support (p.5) | UNVERIFIED BY ME |
| Platform S line numbers and develop `a448c2a2` (pp.1, 5–6) | UNVERIFIED BY ME. The local `platform-s-main` copy is not a git repository and has 818 lines in `PdfProcessingService.cs` |
| K-side: Node 24 (`node:24-alpine`) OpenSSL version and ML-DSA support in `crypto` | UNVERIFIED BY ME |
| K-side: `@noble/post-quantum 0.6.1` ML-DSA/SLH-DSA availability | UNVERIFIED BY ME |
| Cardano's own post-quantum roadmap (Ed25519 ledger signatures) | UNVERIFIED BY ME, and outside K's control |

---

## 4. Candidate actions for Platform K (proposals only; nothing filed)

### Worth doing now

| # | Title | Why (evidence) | Size | Design decision? | Urgency |
|---|---|---|---|---|---|
| A1 | Refresh `POST-QUANTUM-CRYPTO-MIGRATION-PLAN.md`: fix the stale KS-328 status, add the missing surfaces (issuer `sign-cert`, RFC 3161 timestamps, Cardano Ed25519 anchoring, `.sig.json` long-term verifiability), add a review date and trigger list mirroring Stuart's p.7 | Plan l.4 "Last updated: 2026-06-27"; l.122 vs `hybrid-kem.ts` commit `66e2998b7`; no mention of `issuerCert.ts`, `rfc3161-verify.ts` or `transaction.ts:237` | 2–4 hours | No (documentation) | Now |
| A2 | Record, as a decision, whether K's Cardano anchor of a signed file's SHA-256 is the platform's algorithm-independent "existence-at-time" evidence for S's signed PDFs (including PQ counter-signed revisions), and say so in S/K docs | Stuart p.7: "Long-term validation. No revocation data and no document timestamp were added." K already anchors verb `'sign'` with `contentHash` and `certId` (`anchorSchema.ts:20–23, 220, 226`) | 1–2 hours to write up; 0 code | **Yes**: Kam + Stuart decide whether it counts as evidence | Now (cheap, and it informs S's decisions 1 and 3) |
| A3 | Correct the stale comment in `hybrid-kem.ts:13–14` ("Node 20's OpenSSL 3.0 …") given the services run `node:24-alpine` | `services/*/Dockerfile` `FROM … node:24-alpine` | <1 hour | No | Now (trivial; optional) |

### Plan for (planning horizon; align with Stuart's 4 Mar 2027 review)

| # | Title | Why (evidence) | Size | Design decision? | Urgency |
|---|---|---|---|---|---|
| P1 | Measure whether K's runtime can parse and sign with ML-DSA: Node 24 `crypto` (`X509Certificate`, `crypto.sign`) and `@noble/post-quantum 0.6.1`. A probe outside the product, as Stuart did | K equivalent of Stuart's C5/C9. Upload `issuerCert.ts:112`, sign `:359`. Floating `node:24-alpine` tag | 0.5–1 day | No | Plan (before reopening KS-330) |
| P2 | Reopen or re-scope KS-330: allow an ML-DSA (or hybrid dual-sign) issuer envelope in `sign-cert` | `pickSignAlgorithm` refuses non-RSA/EC/Ed25519 (`issuerCert.ts:307`); envelope type fixed (`:289`, `auth.openapi.ts:3442`). These envelopes are meant to hold for years (plan l.19). But no public CA issues ML-DSA certs (C8, unverified) | 1–2 weeks incl. tests and OpenAPI | **Yes**: hybrid vs pure, which certs, who issues them (private CA?) | Plan |
| P3 | Add a `.sig.json` envelope verifier (server or SDK), and anchor a hash of the envelope itself, not only the unchanged document hash | No verifier found (§2.1). The new row's `contentHash` equals the source's (`documents.ts:3393–3394`), so the anchor does not commit to the signature or its time | 3–5 days | **Yes**: whether to anchor envelopes, and what K means by "verified" for an issuer signature | Plan (it matters for long-lived evidence whatever the algorithm) |
| P4 | Make the anchored fingerprint algorithm explicit (e.g. a hash-algorithm tag beside `contentHash`) so a future hash change does not make old anchors ambiguous | `anchorSchema.ts:220` fixes 64 hex characters, and no algorithm field is anchored | 1–3 days + migration thinking | **Yes**: an on-chain schema change, so S must agree | Plan, low priority (SHA-256 is not under PQ pressure in my understanding) |
| P5 | PQ timestamp source for `services/timestamping`: track public TSAs; if needed, design a self-hosted ML-DSA TSA and extend `SIG_ALG_BY_OID` | `qualified-tsa.ts:107–185`; `rfc3161-verify.ts:84–90, 152`. Mirrors S decision 3 | Days to weeks | **Yes**: running a TSA is a trust and operations decision | Plan (no public supply exists, per the doc, unverified) |
| P6 | KS-329 JWT hybrid: confirm its state | `registry.ts:45` placeholder; board l.192 | As already sized on KS-329 | Already ruled | Low PQ urgency: tokens are short-lived (`jwt.ts:175–181`), so forging one needs a live quantum computer, and recording traffic today gives an attacker nothing to forge later |
| P7 | Phase-0 KMS item: platform wallet mnemonic still from env | `services/anchoring/src/cardano/index.ts:73`; plan l.78–81 | Already on the plan | Already flagged "needs a steer" | Not PQ; noted because the brief asked about key storage |

### Does not apply to Platform K

- **S's five changes** (LoadPkcs12 replacement, signature-space reservation, PS-1920 two-signature verifier defect, PQ TSA in `PdfSigning:TsaUrls`, appended-revision content). There is no such code in K: no .NET, no iText, no PDF signer or verifier (§2.1, row 1).
- **Adobe validation and ISO 32000.** These only matter if K builds the v2 PAdES path (`PLAN-stuart-peter-2026-05-14.md:301`), which has not started.
- **.NET 10 PQ class support.** K is Node.
- **Detached `.p7s`, Office SignedXml and c2patool image signing.** K does not do these. Its connectors (Office, LibreOffice, Outlook and others) were not found to sign; the greps above returned nothing in `connectors`.
- **Webhook HMAC, TOTP HMAC-SHA1, AES-256-GCM at rest.** These are symmetric, and no PQ action is needed in my understanding.

---

## 5. Questions only Stuart or Kam can answer

1. (Kam + Stuart) Should a K Cardano anchor of a signed PDF's SHA-256 count as Secuura's long-term, algorithm-independent evidence for S's signatures, in place of or alongside PQ timestamps?
2. (Stuart) When S adds a PQ counter-signature as an appended revision, will S anchor the new revision through K's `sign` verb, and should the anchor carry a marker that it is a counter-signature?
3. (Kam) Should KS-330 (ML-DSA for issuer `sign-cert`) stay archived until a public CA issues ML-DSA certs, or should K plan a hybrid dual-sign envelope with a private CA sooner?
4. (Kam + Stuart) Should K anchor the `.sig.json` envelope's own hash, so that an issuer signature's existence-time is provable on-chain?
5. (Stuart) Will S's answer to decision 3 (where a PQ timestamp comes from) be shared with K's `services/timestamping`, or should each platform choose its own?
6. (Stuart) Does Platform S verify or display K's `.sig.json` issuer envelopes anywhere, so that a change in K's signature algorithm would break S?
7. (Kam) Is K's `develop` on origin ahead of `0e6479d7` (10 Nov) on any of the files cited here? I could not fetch.

---

## 6. For Stuart's side, not ours

- PS-158 changes 1, 2, 4 and 5, and the four decisions (validator, counter-signing key, PQ TSA source, scope of `.p7s`/Office/image).
- **PS-1920**, the two-signature verifier defect. Stuart says it affects every PDF with two signatures today, which makes it the one item in the document with present-day impact. It is S code (`PdfSignatureVerificationService`, `IPdfSignatureVerificationService.cs:115`).
- PR #1691 (`docs/post-quantum-signing-library-review.md`) review and merge.
- Adobe testing on S files; SLH-DSA beyond the basics; load timings; the SHA-256 + ML-DSA-65 pairing question.
- The 4 Mar 2027 review and its triggers.
- The Platform S `obeden-ssd/ssd/AESHelper.cs` AES-256-CBC → GCM item that K's plan lists (plan l.38, l.91). It sits on S's side and was not checked here.
