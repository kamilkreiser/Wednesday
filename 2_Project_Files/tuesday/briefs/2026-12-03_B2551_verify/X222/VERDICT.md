# G1 VERDICT B2551: OXPd seat X222 (test-certificate keychains, lane K of B2544), round 1 of 2

Reviewer: independent read-only G1 (Opus 5.5) for Tuesday s372. Clock 18:05:46 to about 18:14 AEDT 2026-12-03 (`date`).
Head `e28bce2d1d4e302dde6f549d4c5b00535e177d4c` on main `cea602910212f40bd93c6f7d2d6700dc8c94c92f`.

**WHERE THIS FILE IS, AND WHY (read first).** The commission names `2026-12-03_B2551_verify/VERDICT.md` and `landing.txt`. That folder already held a committed G2 verdict and landing file for seat X225 (Tuesday s371 also numbered that commission B2551; commit `58b505a3`). My first write of `landing.txt` replaced X225's committed file. I copied mine to `X222/landing.txt` (`cp -n`, `cmp` equal) and put X225's back from `git show HEAD:` (git status afterwards: only `X222/` new; X225's `landing.txt` and `VERDICT.md` equal to HEAD). Nothing was deleted. My two outputs are `X222/VERDICT.md` (this file) and `X222/landing.txt`.

Instruments: `gh api -X GET` and `gh run view --job <id> --log` under OXPd's GH_CONFIG_DIR. Git read verbs only (`show`, `diff`, `archive`, `log`, `rev-parse`) on the lane clone, with the head tree extracted to my scratchpad. `python3 -I` over the seat's own raw `kc/*.ndjson` and `-xml` results. `/usr/bin/log show` (read only) over the three whole-run windows. `apply_kc_x222.py sha` over my extracted head tree. **Not run by me:** no build, no dotnet test, no heavy job, no lock, no write verb in any project, no PR touched.

## The head, the merge, the hosted run
- FOUND: main `cea60291`, read at 18:06 and again at 18:12 (unchanged); branch = `e28bce2d`; `compare main...e28bce2d` ahead 1, behind 0, merge base = main, 14 files, each `modified`, each `tests/**.cs`; open PRs 0. One commit, parent `cea60291`. Author and committer are the repo identity. The subject is 271 chars, starts `OXPd tests:`, and has no seat id or B-number. Its body is the one Co-Authored-By line.
- Merge: main has not moved since the base, so the squash tree equals the head tree. **Clean.**
- FOUND: the 14 head files hash equal to the kit's PREDICTED table (`apply_kc_x222.py sha` over my extracted head vs the kit's lines 72-85: `diff` empty, 14 rows).
- Hosted run 47053589127 (GET): head_sha `e28bce2d`, event push, attempt 1, conclusion success. Jobs linux, windows, rules and secret-scan: completed success, attempt 1; check-runs on the commit: the same 4. Logs re-read by me:
  - linux: `total: 4651` x2, `succeeded: 4647`, `skipped: 4`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (40 files)`, `(38 files; edition oxpd1)`.
  - windows: `total: 4651` x2, `succeeded: 4630`, `skipped: 21`, `failed: 0`, `GUARD: clean (41 files)`, `(39 files; edition oxpd1)`.
  - rules: `Ran 149 tests`, `UNIT-TEST FLOOR: ran 149, floor 149`, `RULES: clean (1081 files)`.
  - secret-scan: planted control `leaks found: 1` / rc 1 (the control fired), and `no leaks found` x3.
  - Every number equals S2's push run in STATUS (+0).
- NOT TESTED: **CodeQL**, which has not run (no PR; the branch push runs none). It must be green among the 8 checks before landing.

## The diff (read WHOLE: 14 files, 20 removed / 63 non-blank added / 72 added lines)
- No assertion, attribute or theory data changed. Over the 83 `+`/`-` lines I counted `Assert.|InlineData|[Fact|[Theory|MemberData|ClassData|IClassFixture|Collection(` with `/usr/bin/grep -i -c`: **0**. Control: context lines holding `Assert.` count 6, so the pattern does match. The removed lines are 18 maker lines and 2 `Certificate.Dispose();` lines. B-number or seat id in added lines: 0.
- P edits equal BASE's certificate minus its key. TESTED by source reading against the runtime file the drafter fetched (`fleet/state/s371/d2544K/rtsrc/CertificateRequest.cs:679-712`): `CreateSelfSigned` = `Create(SubjectName, _generator, nb, na, 8 random bytes)` followed by `CopyWithPrivateKey`, and `Create` normalises the serial the same way for both (`:1109-1125`). Every P request was built with RSA and `RSASignaturePadding.Pkcs1` (CompositionRig.cs:76, HostRig.cs:90, CaStoreTests `large`, LabCertTests.cs:61, RegistrationSupport `AuthorityRequest`/leaf, CertificateRuleTests.cs:387/:490) or with ECDsa (OnboardingBindingTests.cs:551). So the generator is the same one, and `Create` returns `LoadCertificate` (a DER load, no keychain).
- No P certificate needs its key:
  - HostRig: Kestrel gets `Certificate:Path` plus `KeyPath` from the key PEM written from `key` (HostRig.cs:105-114).
  - CompositionRig: returns PEM, key PEM from `key`, and pin.
  - CertificateRuleTests: the leaf is signed with `issuerKey` directly (:400, :503); `issuer` is used only for its name, its AKI (`CreateFromCertificate`, which reads the public key) and its `RawData`.
  - Oxpd2 issuer: pin only (DeviceAuthCellTests.cs:110 `Clients.For(stub, issuer)`). Jobs issuer: pin only (HttpIppTransportTests.cs:86).
  - CA-store: `RawData` / `ExportCertificatePem` only. `AuthorityOnly()` has the same subject, extensions and window as `SignedByAuthority`'s CA (StubDevice.cs:63-71 vs :81-87).
  - `HasPrivateKey` in tests: only LabCertTests.cs (2), on the lab command's output (a kept site).
- S stubs: the Oxpd1 stub serves `_current` through `ServerCertificateSelector` (StubDevice.cs:294); `SwitchCertificate` is used only by ClientTests.cs:99 with a new `SelfSigned("rotated")`.
  - No Oxpd1 or Onboarding test disposes `stub.Certificate`: every use is `Sha256(stub.Certificate)` (grep over Oxpd1.Tests).
  - Lab cells read `stub.CertificateSha256` only. The Lab Oxpd1Stub and PrintStub no longer dispose. Onboarding never did.
  - Cells starting two of a kind: K06 only (Q-K4, accepted at the stamp), as in the seat's reading.
- Validity: Oxpd1 and Onboarding are valid from -5 min to +2 h after first use (StubDevice.cs:49, OnboardingStubDevice.cs:186); the Lab, +1 day (Lab StubDevice.cs:25). The local whole run took 48-55 s and the hosted bound is 480 s. The Oxpd1 pin callback checks the pin only, not dates (Oxpd1Client.cs:375-386). No cell reads a stub certificate's `NotAfter` (grep: only LabCertTests.cs:57, the lab command's own certificate). **Covered.**
- `ProcessExit` while a stub serves: every stub is `await using` inside its cell, and ProcessExit fires only at process exit (DERIVED). TESTED indirectly: in my recount, created = deleted for Oxpd1 (17/17), Lab (75/75) and Onboarding (4/4) at head, and their executables' LEAKED is 0. So the shared certificates' keychains were removed at exit.

## The count (re-read from the seat's raw log extracts, my own counter)
- My counter (`scratch kc.py`, pid-attributed `SecKeychainCreate`/`Delete` over each `kc/<label>.ndjson`) reproduces every STATUS number exactly:
  - s1 2016/1991; s5 557/554; s6 556/552.
  - The 14 mutant lines: 676, 372, 401, 71, 18, 88, 147, 473, 101, 76, 62, 48, 7, 9.
  - UniversalPrint executable: 5.
  - Unattributed creates in every window: 0.
- LEAKED is a separate instrument (file names in TMPDIR) and equals create minus delete in all three whole runs (25, 3, 4).
- Can the measure read 0 falsely? The guards: `SAMPLED 0` is a STOP; the BASE control (2016 ≥ 1000); OUTSIDE 0 in every window (no host process was missed); and LEAKED agreeing independently. **No false-low route found.**

## The 14 mutant rows (does each rise prove its own change?)
- **Additive check (DERIVED from the counts above):** for 6 of the 7 executables, BASE minus head equals the sum of that executable's mutant rises:

  | Executable | BASE − head | Sum of rises |
  |---|---|---|
  | Server | 358 | 331 + 27 |
  | Oxpd1 | 439 | 384 + 54 + 1 |
  | Onboarding | 227 | 84 + 143 |
  | Lab | 425 | 398 + 26 + 1 |
  | Oxpd2 | 2 | 2 |
  | Jobs | 1 | 1 |

- The rises match call counts from source:
  - mOxpd1Authority +54 = 3 keychains per `SignedByAuthority` × 18 calls (V01, V02, V03, V04 12 rows, V06 3 rows).
  - mOxpd2Issuer +2: `Chain()` is called twice (DA05 :105, DA18 :436).
  - mJobsIssuer +1 (N04 :81); mOxpd1Big +1 and mLabOtherCa +1 (one cell each).
- These 6 executables gave identical head counts in all three head samples (s5 whole, s5 executable, s6 whole). Their rows rise for their own reason.
- **UniversalPrint rows: see m-2.**

## Tell-the-gate: W09 (judged independently)
- FOUND (source, head):
  - W09 starts one default Oxpd1 stub (the shared certificate) and one client with its own `SocketsHttpHandler` (WriteTests.cs:20-35, :227-243).
  - `TransportFailed` is any `HttpRequestException` with no pin refusal counted, or any `IOException` (Oxpd1Client.cs:217-226). A server-side handshake abort and a connection reset look the same.
  - It failed in 756 ms against a 10 s timeout, so this was not a timeout.
- Mechanisms checked:
  - (a) A disposed shared certificate: **no path** (no cell or stub disposes it; ProcessExit only).
  - (b) A client TLS session cache across stubs: each cell has its own handler; resumption on macOS is **UNMEASURED**.
  - (c) Handshake contention on ONE keychain. At head every Oxpd1 handshake signs with one key in one temporary keychain, where at BASE each stub had its own. That is the one real difference the change makes, and its effect under load is **UNMEASURED** (GENERAL KNOWLEDGE gives no failure mode I can cite).
- TESTED (`log show`, read only), same predicate, the Oxpd1 host pid in each whole-run window:

  | Run | Tree | W09 | `-25294` | `-25304` | Trust failures |
  |---|---|---|---|---|---|
  | s5 | head | red | 957 | 52 | 414 |
  | s6 | head | green | 961 | 52 | 418 |
  | s1 | BASE | green | 1837 | 1375 | 418 |

  The red run's error profile equals the green head run's, class for class, and holds no extra error. securityd itself logged **0** error or fault rows in each window (control: 566 default rows from securityd in s5).
- Samples with the shared default: 6 green and 1 red. The red is s5 whole. The greens are the s5 executable, mOxpd1Authority, mOxpd1Big, s6 whole, hosted linux and hosted windows (the hosted legs use no keychain). The one per-start sample (mOxpd1Default) was green.
- **Judgement: cause unmeasured.** I found no mechanism or logged signal linking W09's red to the shared certificate. The ruling "one-off under load" is reasonable but not shown: at head the local whole run is 1 red of 2, and the only load-level samples are those two. ANSWER-2's own words, "the shared default certificate is NOT shown to cause W09", are accurate. The commission's restatement, "NOT caused by", goes further than the evidence. See m-1.

## Findings
- **m-1 (Minor) W09's cause is unmeasured, and the "one-off under load" ruling rests on 2 local whole-run samples at head (1 red).** No link to the shared certificate was found (log profiles equal, securityd 0 errors, no disposal path). The one remaining hypothesis is the single-keychain handshake path, which is UNMEASURED. Recommend landing with a post-landing tripwire: any Oxpd1 `TransportFailed` red in a later whole run is investigated against D2, not recorded as a flake. Instrument: source plus `log show`.
- **m-2 (Minor) The two UniversalPrint mutant rows rise against a random baseline.** Cell C15 (CertificateRuleTests.cs:423-433) loops `TestAuthority.CreateRoot` (a keyed `CreateSelfSigned`, RegistrationSupport.cs:42) until a modulus fits, so the UP keychain count varies from run to run (head 5 vs 6, recorded by the seat as a determinism difference).
  - Expected from source: mUpSelfSigned +2 (C06 :133, C13 :367) and mUpIssuers +2 (:391, :494). Observed: 7 and 9 against a head of 5 or 6, so mUpIssuers' +4 holds about 2 of C15 noise.
  - These two RISE verdicts are not proved by the count; the edits are proved by source reading (above). Not a code defect.
- **m-3 (Minor, records) STATUS has stale lines.** FOR TUESDAY lines 205-206 ("Nothing staged, committed or pushed"; "The W09 STOP (last line)") contradict COMMIT AND PUSH (:173-178) and the READY last line. They are left from the pre-ANSWER-2 state. Fix at the records pass.
- **i-1 (Info) A failed shared-certificate make now fails every later stub start in the process.** `Lazy<T>(Func<T>)` in its default mode caches the factory's exception (GENERAL KNOWLEDGE, .NET Lazy docs). So a transient keychain failure at the first make fails every later stub start of that kind in that process, where at BASE it failed one cell. This makes the failure louder, not wrong (StubDevice.cs:58, OnboardingStubDevice.cs:168, Lab StubDevice.cs:182-188).
- **i-2 (Info) P4 per executable was not measured at BASE.** It holds by construction: the diff changes no cell line (count 0 above), and the whole totals are equal locally and on both hosted legs.
- **i-3 (Info) Owed:** `CredentialedOnboardingTests.cs:383` (the kit's `:310`).
- **i-4 (Info) Shared behaviour for later lanes.** Lane X229 uses the Lab Oxpd1Stub. Any later cell that compares two Oxpd1Stub or PrintStub certificates, or disposes `stub.Certificate`, breaks D2's invariant; the Lab `Shared` doc comment states the rule.
- **i-5 (Info) Process note.** The seat read "READ WHOLE item 5" by regions (its DEVIATIONS). My reading of the frozen diff found nothing that a whole read would have changed.
- **i-6 (Info) Folder collision.** B2551 was used twice; see the head of this file.

## NOT TESTED
- CodeQL (no PR yet).
- A compile or a test run of mine (none run; the seat's builds report 0 warnings and 0 errors, and the hosted builds were 0/0 when I re-read them).
- A macOS hosted leg (none exists).
- TLS session resumption and single-keychain contention on macOS (UNMEASURED).
- Whether the earlier securityd crash needed this churn (UNMEASURED, OUTSIDE THE FRAME).

No Blocker, no Major. The change introduces no defect found by reading or by the re-read evidence.

GATE B2551-X222: GO WITH FINDINGS @ e28bce2
