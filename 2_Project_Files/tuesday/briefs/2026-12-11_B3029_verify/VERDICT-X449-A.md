# VERDICT X449 reader A (B3029, whole lane)

Read at `date` Fri 11 Dec 2026 07:22:56 AEDT (printed). Clone HEAD `fba2c5a752b2848ae2e16b64e5a1ff6b30f40ad9` (rev-parse; expected fba2c5a7). GET at 07:22:56: compare 244ec064...branch ahead 1 behind 0, 4 files, head fba2c5a7; main still 244ec064; check-runs linux, rules, secret-scan, windows all completed success. Model Opus; read only (clone by `git --no-optional-locks` show/diff/log/grep only; no build, no fetch, no GitHub write, no write under `!CODING`).

Read whole: the commission, the kit B3019A (with stamp S1-S7), the seat's STATUS, BACKLOG 173 and 364, project CLAUDE.md, C-375 and C-376. Drafter report not opened separately (kit WHY and stamp S1 relay its lines, and the stamp says Tuesday read it whole).

## 1. Diff 244ec064..fba2c5a7 against the kit

4 files, all M, +53 -8 (SC +15 -6, SR +3 -1, SRM +1 -1, CCT +34 -0): exactly OWNED PATHS; no CR, ServerHost.cs or other path.
- **SC Rule 1**: T2 inserted as the new line after `/// throw.` (SC:32 -> T2 at SC:33), byte-equal to T2. The foreach (BASE SC:106-117) is now SC:109-120 inside `try {` (SC:107-108), body unchanged except +4 indent; `catch (CryptographicException)` SC:122 with T3 at SC:124 (byte-equal) and `throw Refused(SuiteHostFailure.TlsNotServerAuth, certificate, issuers);` SC:125. Nothing else in SC changed.
- **SR Rule 2**: BASE SR:720 replaced by SR:720-722 `/// <summary>`, T1 (byte-equal, 4 leading spaces), `/// </summary>`. No code.
- **SRM**: line 726 replaced by T4, byte-equal (2 leading spaces). Nothing else.
- **CCT**: the two usings (`System.Security.Cryptography`, `...X509Certificates`) and W12 (CCT:246-276), placed after W11 and before W11's `RefusalShapes` helper. W04, W11, `AtBuild`, the count 19 unchanged (CCT:229, CCT:291).
- **Commit message** = M1, blank, M2-M6 byte-for-byte; author and committer the configured `@datasec.com.au` identity; one parent 244ec064.

Product behaviour change: exactly Rule 1's (an EKU read that throws CryptographicException is now a `TlsNotServerAuth` refusal with the certificate and issuers disposed, where it was the platform's exception with the certificate undisposed). No other behaviour changed. **No unnamed change: no finding.**

## 2. Truth of every new or changed text at fba2c5a7

- **SC:33 (T2)** "An enhanced key usage extension that cannot be read is TlsNotServerAuth too." TRUE for a read that throws CryptographicException (SC:122-125), which is what an undecodable extension throws on .NET (measured by the seat at BASE: `CryptographicException 'ASN1 corrupted data.'` from `X509EnhancedKeyUsageExtension.get_EnhancedKeyUsages`). The existing summary sentence SC:31-32 "A refused certificate is disposed before the throw" is now TRUE on the new path too (SC:125 -> `Refused` SC:201-213 disposes certificate SC:203 and every issuer SC:204-210 before returning the exception).
- **SC:124 (T3)** "its message is not passed on": TRUE, `Refused` builds `new SuiteHostException(kind)` (SC:212) with no inner exception or message. "allows no server authentication": TRUE, the kind is TlsNotServerAuth.
- **SRM:726 (T4)** TRUE under the same scope as T2. SRM:716 "The host refuses to build, with one of these kinds" is now true for the malformed-usage shape that BACKLOG 173 named. See Info A1 for the scope.
- **SR:721 (T1)** "A SharePoint target's list id: set whenever it carries values (the factory's rule); null for any other." TRUE against the factory it names: `ScanTarget.SharePoint` SR:752-755 throws `ArgumentException` when `values.Count > 0 && listId is null`, so a SharePoint target with values always has a list id; the OneDrive (SR:732) and Teams (SR:739) factories pass no list id (null). It no longer states the route's choice (`SharePointRoutes.cs:439`, `values.Count == 0 ? null : listId`) as a rule. The factory summary SR:743-744 ("the list id is null only when there is no value") is unchanged and consistent with T1.
- **Commit message M2-M4**: "refused at build ... and disposed before the throw ... (cell W12)". The refusal is pinned by W12; the disposal is TRUE by code read (SC:125 -> SC:203) but NOT pinned by W12 (see 3). The parenthetical can be read as covering both; it is frozen kit text, so Info only (A2); the PR body below says which part the cell pins.

## 3. Cell W12

- **Calls the product**: `rig.Build(CompositionRig.StoreTlsArgs())` (CCT:272) -> `CompositionRig.Build` (CR:132-150) -> `ServerHost.Build` -> `StoreCertificate.Load(...)` (ServerHost.cs:165, reached since `CertificateSecret` is set by StoreTlsArgs CR:110-115). Real composition, the rig's in-memory store holding the cell's PEM and key PEM (`rig.Put(made)`, CR:103-107). The certificate is made as `CR.MakeCertificate` does: `CellWatch.Sync("certificate")`, RSA 2048, CN and one DNS name `CompositionRig.HostName`, -5 min to +1 h, public only; its ONLY usage extension is `new X509Extension("2.5.29.37", new byte[] { 0x04, 0x00 }, false)` (CCT:250, 259). Asserts `SuiteHostException`, kind `TlsNotServerAuth`, `Setting` null, message starts `Host composition refused: ` (CCT:272-275). Matches the kit's CELLS text.
- **Goes red without the catch**: `Assert.Throws<SuiteHostException>` is exact-type, so the platform's CryptographicException fails it. Relayed from STATUS: red-first at BASE code, CompositionCellTests 44 total, failed 1 = W12 only (actual CryptographicException 'ASN1 corrupted data.' from `get_EnhancedKeyUsages` in `Load`); **mEkuCatch** (try/catch removed) Server.Tests 1269 failed 1 = W12 only; **mEkuKind** (catch kind TlsUnreadable) failed 1 = W12 only (Expected TlsNotServerAuth, Actual TlsUnreadable); each undone, `git diff --quiet` rc 0. Reds as the kit predicted.
- **Control meaningful**: CCT:268 `Assert.ThrowsAny<CryptographicException>(() => new X509EnhancedKeyUsageExtension(unreadable, false).EnhancedKeyUsages.Count)` proves on the running leg that the very extension in the certificate cannot be read by the framework, so a green W12 means the catch path was taken, not that the shape happened to decode (if a leg decoded `04 00` as an empty usage list, the product would still refuse TlsNotServerAuth through SC:128-131 and W12 would be green for the wrong reason; the control turns that into a red). It passed locally (macOS) and on both hosted legs (W12 green on linux and windows, relayed). Meaningful.
- **Disposal on the refused path**: YES by code read: SC:125 `throw Refused(...)`, and `Refused` disposes the certificate (SC:203) and every issuer (SC:204-210) before the throw; the `finally` (SC:154-172) disposes the two store values and zeroes buffers, never the certificate. **No cell shows it: UNPINNED.** W12 asserts kind, setting and message only; W01 (CCT:28-47) pins the store values' disposal, not the certificate's. BACKLOG 173's own words "no cell checks that a refused certificate is disposed" remain true at fba2c5a7 (A3).

## 4. BACKLOG points, met / open (quoting each item)

**173** (open item, `[ ]`):
- "a malformed usage extension leaves the certificate's load as the platform's own exception with the certificate undisposed, so the README's sentence that the host refuses with one of its kinds is wider than the code": **MET** at fba2c5a7 (SC:107-126, SRM:726; W12 pins the refusal; disposal by code read).
- "and no cell checks that a refused certificate is disposed": **OPEN** (UNPINNED, section 3).
- "a refused build leaks the half-built host, which the tests' rig cannot dispose": not this change (ServerHost.cs:167-181 already disposes the host on a refused build, cell HC01 per its comment; not re-verified here, out of scope); left as the records pass reads it.
- "the certificate secret's first certificate is always the one served ...", "a store that cannot open refuses the build with the store's own exception, not the TLS kind", the Graph client, HTTPS-only, item 137 hang, Windows time, and "Owed to the host's next part (relayed): the Microsoft sign-in's refresher ..., the OneDrive file calls ...": **OPEN**, untouched.
- Agrees with STATUS FOR RECORDS: "173: the key usage point met ...; its other points stay open". The item stays open.

**364** (open item, `[ ]`): "a list id line describes the route, not the factory" / owed "the list id line naming the factory's rule; this item stays open until it lands". The first half ("each by a handle") landed earlier (records note: PR 213, C-330; `SharePointRoutes.cs` lines 34-35 at fba2c5a7 read "each by a handle (a column the session already holds for that library keeps its handle)"). The second half is **MET** at SR:720-722 (T1). Both halves met: **364 can close** at fba2c5a7. Agrees with STATUS FOR RECORDS. (The item's stale location "ScanRoutes.cs line 627" is now line 720-722; records pass, Info.)

C-375/C-376: this change wires nothing into the card tap, the Action route or the Security check; consistent with both.

## FINDINGS

No Blocker. No Major. No Minor.
- **Info A1** (scope of T2/T4/SRM:726): "cannot be read" holds for a read that throws CryptographicException. An exception of another type from the usage read would still leave `Load` raw with the certificate undisposed; a CRITICAL malformed usage extension and a certificate with two usage extensions go through the same catch but are untested. All named in the stamp's correction (4) and STATUS LIMITS; no new behaviour. Record as a residual on 173 if wanted.
- **Info A2** (commit message frozen text M2-M4): "(cell W12)" sits after "and disposed before the throw"; W12 pins the refusal, not the disposal. The disposal is true by code read. The PR body below separates the two.
- **Info A3** (disposal UNPINNED): 173's "no cell checks that a refused certificate is disposed" stays open; FOR RECORDS already keeps 173's other points open, so nothing new is owed by this change.
- **Info A4** (relayed from STATUS OBSERVATION): the kit's read list says "CLAUDE.md 32590 B"; `<project>/CLAUDE.md` measures 12166 B (confirmed by `wc -c` here). Kit text only.
- **Info A5** (records): BACKLOG 364's location "ScanRoutes.cs line 627" is now SR:720-722.

## PR BODY

```
Server: a certificate whose key usage cannot be read is refused at build; list id text

What changed
- StoreCertificate.Load: the read of the enhanced key usage extensions is wrapped in a
  catch of CryptographicException. A usage extension the framework cannot read is now
  refused at build as TlsNotServerAuth, and the certificate and its issuers are disposed
  before the throw (through the same Refused helper as every other refusal). Before, the
  platform's own exception left Load and the certificate was not disposed. The
  framework's message is not passed on.
- StoreCertificate summary and the Server README's TlsNotServerAuth row say so.
- ScanTarget.ListId summary now names the factory's rule (a SharePoint target that carries
  values always has a list id; null for any other kind), not the route's choice. Text only.
- No other behaviour changes. 4 files modified, 0 added.

Cell
- W12 (CompositionCellTests): a certificate whose only enhanced key usage extension is an
  empty octet string is put in the store; building the host through the real composition
  throws SuiteHostException of kind TlsNotServerAuth, with no setting and the host's
  refusal message. Its control asserts, on the same leg, that the framework cannot read
  that extension's usages. W12 pins the refusal; the disposal before the throw is by code
  read and is not pinned by a cell.
- Red first: at the base code W12 was the only red (the platform's CryptographicException
  left the build).

Mutants (measured by the build seat, relayed)
- Catch removed: Server.Tests 1269, failed 1 = W12 only.
- Catch kind changed to TlsUnreadable: failed 1 = W12 only.
- Each undone; tree clean after each.

Totals (relayed)
- Server.Tests 1268 -> 1269, failed 0, 0 warnings. Whole solution local 6283, failed 0,
  skipped 4.
- Hosted at fba2c5a7: linux 6283 failed 0 skipped 4; windows 6283 failed 0 skipped 21;
  rules 1217 files clean; unit 166, floor 166; secret scan clean; check runs linux,
  rules, secret-scan, windows all success.

Limits
- W12 covers one non-critical malformed usage extension. Not tested: a critical malformed
  usage extension, two usage extensions, or an exception type other than
  CryptographicException from the usage read (that would still leave Load as before).

NOT RUN
- No device, no tenant, no Azure. The rules check's supplied-source hash half was not
  run locally (no supplied-source folder).

Records
- Backlog 173: its key usage point met; its other points stay open (including that no
  cell checks a refused certificate is disposed).
- Backlog 364: its second half met; with its first half already landed, the item can close.
```

(ASCII only; no seat id, B-number or person's name in the body above.)

VERDICT B3029A: GO
