STARTABLE: YES WITH three conditions at the stamp: (1) it lands only after X219 has pushed (X219's rebase rule stops it on any change under tests/Datasec.Suite.Onboarding.Tests/); (2) Tuesday checks lane F's kits against the 14 paths at the stamp (S3); (3) the drafter compiled nothing, so the seat's Step 4 compile is the first build of the frozen C#. A compile error is a STOP question, not something the seat fixes.

# B2544 lane K drafter report: the OXPd test-certificate keychain fix (kit X222)

Drafted 2026-12-03 by a read-only drafter (Opus) for Tuesday s371. First `date` 15:39:30 AEDT, last before this report 16:00:01 AEDT. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2544K/`.

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544K1_SEAT-X222_oxpd2-test-keychains.md` (266 lines). Sidecar `.measured` beside it holds 124 lines. `stamp_check.py <kit>` printed `124 claims, 124 measured, 0 not measured` with rc 0. The kit has 9 unfilled `____` slots (S1 to S8 and READ-WHOLE).

## BLUF
- **One seat, one commit, 14 test files in 7 test projects, 0 product files, 0 cells.** The change is applied by the drafter's frozen program `seat-tools/apply_kc_x222.py`, so the seat types no code.
  - **P edits (10 sites):** certificates whose callers use only the bytes, the PEM, the pin or the name become public-only. They are made with `request.Create(subject, X509SignatureGenerator..., same window, 8 random bytes)`. This is the same as what `CreateSelfSigned` does inside the runtime, without `CopyWithPrivateKey` (measured in dotnet/runtime `release/10.0` `CertificateRequest.cs:679-712`). The sites include `CompositionRig.cs:93`, which is the item owed in the handover, and `HostRig.cs:97`.
  - **S edits (4 sites):** the Oxpd1 stub default, the Onboarding stub, and the Lab's `Oxpd1Stub` and `PrintStub` each serve one shared certificate per run. It is made with `Lazy`, and a `ProcessExit` handler disposes it.
- **Kept per call, with reasons:**
  - The Lab `StubDevice` default stays per call. Cell P06 (`ProbeTests.cs:107`) starts two default stubs and asserts that the second shows a different certificate.
  - TLS server certificates of the Oxpd2 and Jobs suites stay; they are disposed.
  - Certificates that sign (Entra, the UP authorities) stay.
  - `LabCertTests.cs:44` stays: loading it is the check that the key file matches.
  - Both product makers (`StoreCertificate.cs:77/82`, `LabCertificate.cs:170`) stay, under the hard limit on product behaviour.
- **The proof is a count.** The new `seat-tools/kc_meter.py` samples the test hosts' pids from `ps`, then counts `SecKeychainCreate`/`Delete` for those pids in `log show` and `*.keychain` names left in a `TMPDIR` set per job. `TMPDIR` is passed as a `K=V` word to `heavy.py`, so the runner does not change.
- **STOP predicates:**
  - The head's whole run must make fewer creates than BASE's and leave no more files.
  - Each of the 14 measurement mutants (one maker reverted) must raise its executable's create count.
  - Totals must stay equal, locally and hosted.
- **Why pids and not image paths:** every OXPd test-host row in today's log names one image path (`<repo>/tests/Datasec.Suite.Core.Tests/...`) whichever lane clone ran it. A lane-path filter counted 0.

## Facts re-measured with instruments
- OXPd `main` `7618be4a72fc65490a870514d7034c66f4e7b256` at 15:39:51 (`gh api -X GET .../git/ref/heads/main`). It has not moved from Tuesday's read. Open pull requests: 0. The tarball of BASE holds 1081 files, with 0 paths matching key folders.
- Census of keyed-certificate call sites in `tests/**` and `src/**`, using the five call names: **38 lines** (`d2544K/keyed_sites.txt`). Control: the wider maker scan finds 107 lines (`d2544K/makers.txt`). Every line has a verdict in the kit's THE MAKER CENSUS.
- `kc_meter.py count` over 11:27:29 to 11:29:05 with the diagnosis's 8 pids printed `KC TOTAL create 1986 delete 1962 pids 8`. That equals the diagnosis's 1986. With pid 1 only it printed `KC TOTAL create 0` and `KC OUTSIDE create 1986`.
- `kc_meter.py sample` caught 1 of 1 planted processes and 0 of 1 decoys. `leaked` printed 2 of 2 planted names and 0 over BASE.
- Unified log, 09:00 to 11:27 today: OXPd test hosts made 12261 `SecKeychainCreate`, all under one `processImagePath`. A `processImagePath BEGINSWITH <a nonexistent lane>` filter counted 0.
- User temp folder (`getconf DARWIN_USER_TEMP_DIR`) at 15:43: 23757 `*.keychain` names (control: 58038 files in all), 43 of them newer than 15:00. Tuesday's count before 15:32 was 23736. I counted names only.
- Prototype (`d2544K/proto`):
  - `apply` changed 14 files; a second `apply` was refused (control).
  - All 14 rows passed `mutate` then `unmutate` with `undone equal True`. The 10 rows in files without a helper equal BASE byte for byte when mutated.
  - Diff size: 63 lines added, 20 removed.
  - `repo_rules.py` over BASE plus the prototype in a scratch git printed `RULES: clean (1081 files)`. `unittest discover -s build/tests` printed `Ran 146 tests` `OK`.
  - Over the 63 added lines, `words.py` printed `WORDS: clean (1 files)`. The underscore-aware id scan found 0 (control 2). Sleep/delay/Console found 0. 40-hex literals found 0. Non-ASCII found 0.
- Partition, by `d2544K/partition.py` over each live kit's OWNED table: X219 0, X220 0, X221 0. Control: planting `CredentialedOnboardingTests.cs` counts 1 against X219.
- Live OXPd panes at 15:53: X219, X220, X221. `heavy-slots` read `2\n`.
- Seat numbers at 15:53: X223 is taken by lane F (`2026-12-03_B2544F1_SEAT-X223_*`), so this kit uses X222.
- `timeout 10 /usr/bin/git --version` at 15:59:42: rc 0, so securityd was answering.

## D-decisions (Tuesday's defaults in the kit)
- **D1:** P sites become public-only. The two issuer returns use `LoadCertificate(issuer.RawData)`. The CA-store cells use a new key-less `TestCertificates.AuthorityOnly()`.
- **D2:** S stubs use one certificate per run, disposed at `ProcessExit`. The Lab `Oxpd1Stub` and `PrintStub` no longer dispose it.
- **D3:** the frozen list of makers kept per call (above).
- **D4:** measurement through `TMPDIR` passed as a `K=V` word, plus the pid-sampled log count. `heavy.py` is unchanged, so no other kit needs re-stamping.
- **Proof:** strict direction only, no numeric target. The mutants are measurement mutants: no unit cell is added, because the commission keeps totals equal.

## Q-questions for Tuesday (each with a default; all repeated in the kit)
- **Q-K1:** one lane (default) or two (P, then S). Two lanes would be serial, because `Oxpd1.Tests/StubDevice.cs` is in both.
- **Q-K2:** `CredentialedOnboardingTests.cs:310` is **not** in this round (default), because X219 owns the file. It is owed after X219 lands.
- **Q-K3:** the Lab `StubDevice` default stays per start (default), because of cell P06.
- **Q-K4:** under the shared default, cell K06 (`ClientTests.cs:115`) runs two stubs with one certificate. Default: accept. Its assertions are unchanged, and `Assert.Empty(elsewhere.Seen)` can now see a followed redirect that a pin refusal would have hidden at BASE.
- **Q-K5:** strict-direction predicates (default) or a numeric ceiling.
- **Q-K6:** product makers out of scope (default). The alternative is a later kit on `StoreCertificate.cs`.
- **Q-K7:** gate G1, Opus, round 1 of 2 (default).
- **Q-K8:** names X222 and `b2544k-x222`. READY at Step 0 + 300 minutes, push by Step 0 + 270.
- **Q-K9:** `TMPDIR` passed as a `K=V` word (default) or the diagnosis's Fix B inside `heavy.py`, which would re-stamp every kit that pins the runner.
- **For the stamp (not a question):** S3 must intersect lane F's kit F1 (X223, device code, Entra) and any F2 with the 14 paths. The drafter did not read F1. Lane F's X211 or X214 minors might touch `tests/Datasec.Suite.Server.Tests/**` or `tests/Datasec.Suite.UniversalPrint.Tests/**`.

## UNMEASURED / NEVER RUN
- **No dotnet was run, so nothing was compiled.** `TreatWarningsAsErrors` is true (`Directory.Build.props:6`), so a warning in the frozen C# is a compile STOP. Specific risks:
  - the target-free `Lazy<X509Certificate2>(MakeShared)` method group;
  - `ConcurrentDictionary.GetOrAdd` with a static lambda (`System.Collections.Concurrent` is already imported in the Lab `StubDevice.cs`).

  Usings are already present in every file (checked with `grep -c -x` for `using System.Security.Cryptography;` and `.X509Certificates;`).
- **The RISE column of the 14 mutants is NEVER RUN.** The smallest rows (`mJobsIssuer`, `mOxpd2Issuer`, `mUpIssuers`, `mUpSelfSigned`, `mLabOtherCa`) should add only 1 or 2 creates each (derived). The kit's determinism control is there to expose noise.
- Whether the xunit v3 host exits normally, so that `ProcessExit` runs and the shared keychains are deleted, is UNMEASURED. The head's LEAKED count will show it; the predicate is only "no more than BASE".
- That `ps` shows `<clone>/tests/` in each test host's command line is RELAYED from a whole-run log's `Running tests from <clone>/tests/...dll` line, not seen live. The `SAMPLED 0` STOP and the BASE positive control (at least 1000 creates) guard against a false zero.
- The per-assembly split at BASE is unknown. In the diagnosis's log, every pid shows one image name.
- Hosted CI has no macOS leg, so the count can be proved only on this Mac.

## Chain inputs (MEASURED LITERALS rule 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | kit, Stamp S1 to S8 | Tuesday's stamp |
| 1 | `<src>` (`d2544K/seat-tools/` plus heavy.py placed by Tuesday); origin; S2 | drafter scratch; GitHub; stamp |
| 2 | files at BASE | Step 1 clone |
| 4 | clone at BASE; `apply_kc_x222.py` | Step 1 `<lane>/gate` |
| 5 | green tree; BASE `KC`/`LEAKED` lines; `kc_meter.py` | Steps 1, 4 |
| 6 | green tree, mutants undone | Step 5 |
| 7 | staged tree; `words.py`; message file | Steps 6, 1, a file written before 7 |
| 8 | commit; origin/main; `hosted3.py` | Steps 7, 1 |
No step needs a file that a later step makes.

## Outside-the-fences disclosure
- **`log show` reads of the system unified log (read-only).** Windows: 11:27:29 to 11:29:05, and 09:00 to 11:27. Saved as ndjson in scratch.
- **`ps` sampler prototype.** It spawned two short `python3 -c time.sleep(1.5)` processes of my own, which ended by themselves.
- **One `git init` and `git add`, in my scratch copy only (`d2544K/rulesrun/tree`), not in any project repo.** Then `python3 -I -m unittest discover` (light Python, 11 s) and `repo_rules.py` ran over that scratch copy at load1 about 6.5. No .NET, no lock taken.
- **GitHub GETs under OXPd's `GH_CONFIG_DIR` included one read of a public non-OXPd repository:** dotnet/runtime `CertificateRequest.cs`, `release/10.0`.
- **I read the last line only of the X219, X220 and X221 STATUS files**, to learn where they were, and listed lane F's kit name. I did not act on them.
- **I read whole-run logs of an earlier lane** (`<project>/.tools/b2505d-x207/logs/s6-solution.log`, `s6-onedrive.log`) for the summary-line format, read-only.
- **In the user temp folder I counted names only** (`find -maxdepth 1 -name '*.keychain'`). No file was opened, moved or deleted.
- **`rm -rf` was refused by the hook and not retried.** I made `proto/` fresh, because it did not exist.
- Nothing was written in any project folder. No git write verb was used in a project repository. No Jira, mail, board, device, Azure or browser.
- The project's `CLAUDE.md` (read whole) and this commission do not conflict. Its "Never delete: quarantine" rule is in the kit as the keychain no-touch rule.

DONE B2544K: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544K1_SEAT-X222_oxpd2-test-keychains.md
