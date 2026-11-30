# B2383F DRAFTER REPORT (lane F, read-only diagnosis) -- DONE

Instruments (all in /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2383F): hist.py (names, sizes, modes, mtimes only; no keychain opened), hist.out, tree.json/cs.json/src/ (695 .cs blobs of datasecau/OXPd_2 at 7c4dede56c0d47f1786b0612f2667647c15cee08 via gh api GET), grep.out (84 lines).

## Measured (hist.out, program-printed)
- MEASURED: 18564 names containing .keychain in the user TMPDIR (dir now 15.78 MB entry, mode 700). 18559 are the form 32hex.keychain (mode 644, sizes 90 distinct, 0 / 20460-26 KB class); 5 other (1 mode 700, Apple sharing/ sandbox style names). Earliest mtime 2026-11-20 10:35 (1 file), the run starts 2026-11-22 17:00, newest 2026-12-01 03:28.
- Per day: 11-22 2079, 11-23 4714, 11-24 1522, 11-25 922, 11-26 1385, 11-27 954, 11-28 2013, 11-29 3004, 11-30 1360, 12-01 610 (to 03:28). Bursts of 100-900 files per hour, many hours; none after 03:28 at 04:46 (growth is per test run, not continuous).
- MEASURED: no dotnet on PATH; no dotnet process running now except an orphaned test host (pid 2177, Sessions.Tests from /private/tmp/b1839-gate, started 21 Nov 17:15, ppid 1) -- RELAYED as a leak, not the keychain producer (it predates the 22 Nov start, idle).

## Producer
- DERIVED (strong, not instrumented): .NET on macOS loads a PKCS#12 into a per-import temporary keychain file named 32hex.keychain in TMPDIR; X509CertificateLoader.LoadPkcs12(..., null) with no X509KeyStorageFlags. grep.out: ZERO files in the repo mention X509KeyStorageFlags or EphemeralKeySet (positive control: the grep hit LoadPkcs12 lines in the same blob set). Sites doing LoadPkcs12 at main: tests Adapters.Oxpd1.Tests StubDevice.cs:81, Adapters.Oxpd2.Tests DeviceAuthCellTests.cs:521 (Reload), Jobs.Tests HttpIppTransportTests.cs:357, Lab.Tests StubDevice.cs:27 and :38, Server.Tests HostRig.cs:494 (per-host cert, so once per rig/cell); src Server Composition StoreCertificate.cs:82 (production code, same pattern, runs in hosts the Server.Tests create).
- Size fit: ~26 KB = an empty keychain plus one key; consistent with one-key PKCS#12 imports. Hour bursts line up with heavy runs (e.g. 12-01 02-03h with b2377-x160 at 03:32, b2374-x157 02:51); correlation is by hour only, DERIVED.
- UNMEASURED: which single project contributes most (needs one test project run on the Mac with a TMPDIR count before/after: a Tuesday decision, heavy).

## Test keys or real keys?
Every certificate in the test code is generated in-process (RSA.Create + CreateSelfSigned, synthetic CN). So keychains from test runs hold synthetic test keys only. src StoreCertificate.cs:82 loads an operator-supplied PEM (real key if used outside tests); the tests exercising it use generated certs. Real keys could appear only if a run used a real store path: UNMEASURED, and azbridge (gate B2379 F1) is a separate producer of lab-key keychains in its own TMPDIR (lane E).

## Recommended fix (OXPd lane queue)
Pass X509KeyStorageFlags.EphemeralKeySet to every LoadPkcs12 above, with a shared helper; on macOS EphemeralKeySet is, to my knowledge, not supported for PFX, so the cell must be RED on BASE and measured on macOS (UNMEASURED): fallback is a helper that never round-trips through PKCS#12 (keep the generated key via CopyWithPrivateKey and use it directly; Kestrel needs the round trip only on Windows). Cell: run the cert helper N times with TMPDIR set to a fresh folder, assert zero *.keychain entries. Also give every dotnet test run its own TMPDIR (same pattern as lane E).

## Cleanup proposal for Kam (his word, NOT done)
Move, never delete, to an owner-only quarantine: mkdir -m 700 quarantine; move the *.keychain whose mtime is older than 1 hour and not held open (lsof), by one program that prints count before/after and takes no file contents. Stop test runs first (the dir is a 15.8 MB directory entry; it slows every TMPDIR user).

NEVER RUN: any dotnet test, any keychain open/hash/move.
