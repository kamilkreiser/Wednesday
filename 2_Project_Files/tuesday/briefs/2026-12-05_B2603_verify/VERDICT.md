# VERDICT B2603: G2 gate of X249 (OXPd Server tests: owed 262; kit B2600A), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 02:21:54 AEDT, last GET 02:26:37 AEDT, written 02:27 AEDT 2026-12-05.
Head `300b13c0e39e7b15f826c0750cf01d79721dbb6d` on `b2600a/x249-server-scan-start-answered-device` (pull request 177, open,
`mergeable` true, `mergeable_state` `blocked` at 02:23:26 while its PR checks ran, `clean` at 02:26:37); one parent
`565ed30c2addf774499c5acefe192d0208d9beea` = `commits/main` at 02:23:26. GH_CONFIG_DIR confirmed by `ls -d` only (no file in it
read). Tarballs of head and of `565ed30c` unpacked under `fleet/state/s391/d2603/{head,base}`; `diff -rq base head` lists exactly
one path, `Only in head/tests/Datasec.Suite.Server.Tests: PanelScanStartDeviceTests.cs`; that file is 372 lines, 20516 bytes,
sha256 `1795bc4aa8f35fdbf2abbe30e13ef43ddd120d27b7e25e0d8060079e8ec1ad5c` = the kit's frozen hash. Read whole at head.
`Oxpd1PanelScanStarter.cs` is byte-equal at `565ed30c` and head (`cmp`), sha256 `9ce40023...` = the seat's BASE hash.

## Answers

1. **Yes, each cell asserts what its summary says** (against `SV/Panel/Oxpd1PanelScanStarter.cs` at head).
   - **N26** (`:43`-`:65`): asserts the starter is `Oxpd1PanelScanStarter` (`:50`); operations equal the three in order (`:55`, `:32`);
     each request's Basic user `admin` (`:56`) and Basic value equal to `Basic base64("admin:" + Admin)` (`:57`, `:267`, `:308`);
     the file call's `fileType`/`colorMode` equal the device's answered `Jpeg`/`Grayscale` (`:58`-`:59`), which the starter takes
     from the basic answer at `:53`; the start holds the cell's UI context, destination URI and secret (`:60`-`:62`; the library
     writes `uiContextId`, `uri`, `password` at `Oxpd1Scan.cs:644`, `:663`, `:667`); 3 values handed out, each disposed (`:63`,
     `ReadSetting` `:85`); `AssertNoValueLogged` (`:64`).
   - **N27** (`:74`-`:105`): six rows, a fault (status 500, SOAP Fault in the request's namespace, `:330`-`:336`) or a malformed
     answer (empty options result `:344`, or a non-UUID job text `:342`) at each of the three calls; asserts the one refusal
     (`:101`), the calls made are exactly the first `calls` (`:102`), so the chain stops; `calls` values handed out and disposed.
     The malformed rows reach `MalformedAnswer` by `Oxpd1Scan.cs:501` (answered, no options/no job id), so `Outcome != Answered`
     at starter `:48`/`:54`/`:61`.
   - **N28** (`:112`-`:129`): `"SYNTHETICshort0028"` is 18 characters (counted). `StartScanJob` calls `Nonce` at
     `Oxpd1Scan.cs:279` (`:345`, ArgumentException); the factory runs at starter `:59`, inside the `try` (`:42`-`:65`), so the catch
     at `:70`-`:74` turns it into the refusal. Asserts the refusal, exactly the two option calls, 2 values disposed. The mutant
     log confirms the path (`mt-mCatchRethrows.log`: `Actual: typeof(System.ArgumentException)`).
   - `PanelValues.UiContext(n)` is `"SYNTHETICuicontext" + n:D16` (`ST/PanelFakes.cs:38`), 34 characters, a valid nonce for N26/N27.
2. **D4: `ScanStartDevice` keeps per request only what D4 allows.** `ScanStartRequest` (`:219`-`:220`) holds the operation, the
   Basic user name (`BasicUser` `:360`-`:371` keeps the part before the colon only), `fileType`, `colorMode`, and four booleans. The
   request body (which holds the secret, `:300`) and the header (`:304`) are locals, not kept. The device object does hold the
   cell's OWN synthetic comparators (`_authorization`, `_uiContext`, `_destination`, `_secret`, `:258`-`:270`), not values of a
   request (I3).
   - **The capture:** `LogCapture` (`ST/HostRig.cs:454`-`:491`) is registered as an `ILoggerProvider` on the rig
     (`ST/PanelFakes.cs:473`, `:485`), `IsEnabled` true at every level, rig args `Logging:LogLevel:Default=Trace` (`:457`); the
     host's five filters (`SV/ServerHost.cs:78`-`:82`) apply to every provider. The seat's limit (vii) is correctly stated.
   - **`Assert.NotEmpty` (`:162`) is real as a liveness control** (the rig writes host lines; the landed rig logs show
     `ExceptionHandlerMiddleware` lines in the green run) but it is **not a planted-value control**, and the needles are the plain
     values only (m1).
   - **(vii)-(ix) as the seat wrote them** (STATUS OUTSIDE THE FRAME): (vii) named a LIMIT with the five filtered categories,
     matches source; (viii) "covered": true, `Assert.Null(refused.InnerException)` at `:151`; (ix) "the file writes none": true,
     `/usr/bin/grep -i -E 'Console|Output'` over the file 0 hits (control: `Log` hits at `:159`, `:161`).
3. **Yes, each mutant's red is the cell it names; no red outside the set; the logs are real.**
   - Re-made from the frozen json (`s390/d2600a/seat-tools/mutants_x249_b2600a.json`, sha256 `12ce7e73...` = THE TOOLS) over the
     starter's base bytes in my copy: each OLD count 1, NEW count 0, mutated sha256 `d38685c7`, `3bdb4992`, `4e0a8971`, `c524e4b5`,
     each EQUAL to the `applied ... ->` hash in `s5-mutants.out`. So each build ran with the named mutant applied.
   - Each `mb-` log: `Build succeeded`, 0 warnings, 0 errors, and `Datasec.Suite.Server ->` and `...Server.Tests ->` lines (2 each).
   - Each `mt-` log's failures: mFileFromDefaults N26 `Expected "Jpeg" Actual "Pdf"`; mStartNotExecuted N26 (refusal at
     starter `:63`) + N27 startfault/startnojob (two calls seen); mStartUnchecked N27 start rows (`No exception was thrown`);
     mCatchRethrows N28 (`ArgumentException`). Failed counts 1/3/2/1 = the `[FAIL]` lines; each `Total 493`; `undone equal True` x4.
   - **Clocks in order** (`gate.log`): mb 01:56:40 -> mt 01:56:43 -> mb 01:57:28 -> mt 01:57:31 -> mb 01:59:16 (after 60 s of
     load-rule waits) -> mt 01:59:18 -> mb 02:00:04 -> mt 02:00:06. **Timing accounts for the speed:** builds 2 s each (incremental,
     `Time Elapsed 00:00:02.xx`), test runs 44.7-45.8 s (`Time:` lines), = the 45 s gaps between an mt start and the next mb.
     The kit's "about 2 minutes" for the executable was a prediction; BASE measured 45.028 s.
   - All 21 build/test/solution logs have distinct sha256 (no copied log). The 4 `fail:` lines in every run are landed cells
     (`PanelNoStoreCellTests.cs:105`, `PanelTidyCellTests.cs:95`), present in the green run too.
   - The mutants ran at `eb63df22`, before the rebase; the starter is byte-equal at the head's parent, so the reds carry (I4).
4. **No line claims a printer answers so (FACT 7 holds).** Every answer is marked ASSUMPTION (`:19`, `:37`, `:68`, `:108`) and
   `:19` says "how a printer answers them is UNMEASURED". `:109` ("HP's form of 32 to 128") and `:225`-`:227` (24 elements of
   HP's BasicOptions, four file elements) are schema/library claims: the sets equal landed adapter cell S03
   (`tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScanTests.cs:31`-`:44`) but for `Jpeg`/`Grayscale`; `MinNonceLength` 32 per FACT 3.
5. **The commit is clean.** On `565ed30c`, one parent; `diff --name-status --no-renames 565ed30c 300b13c0`: exactly
   `A tests/Datasec.Suite.Server.Tests/PanelScanStartDeviceTests.cs`. Author and committer `kamil.kreiser@datasec.com.au` = `user.email`
   of `<repo>` and of the clone (`git config --get`). Message: non-ASCII bytes 0 (control `café` 1); `b[0-9]{4}|x2[0-9]{2}|tuesday|
   wednesday|kam|card|ruling|owed|seat` 0 (control 1); body only the Co-Authored-By line. File: non-ASCII 0; seat/B-number 0
   (control 1). **Tokens:** no added line reads, stores, logs or relays a real token or password. Every credential value is a
   synthetic constant (`:24`-`:30`); the only store write is the cell's synthetic admin into the rig's in-memory store (`:135`);
   the device compares and keeps booleans; nothing is written to output or console. Kam's word of 2026-12-04 14:35 is not touched.
6. **PR 177 checks (read at 02:26:37 AEDT):** all 12 check-runs on `300b13c0` `completed`: pull_request suite `128084535939`
   linux, windows, rules, secret-scan success; CodeQL suite `128084523858` Analyze (csharp), (python), (actions) success;
   `CodeQL` (github-advanced-security) success, "No new alerts in code changed by this pull request" (it read `neutral`,
   "1 configuration not found", at 02:23:35 while Analyze (csharp) ran); push suite `128079504080` (run `47362040292`) linux, windows,
   secret-scan, rules success. An `xcode-cloud` suite sits `queued` with no check-run (not a check of this repo's CI).
   `mergeable_state` `clean`.

## Findings

- **m1 (Minor) `tests/Datasec.Suite.Server.Tests/PanelScanStartDeviceTests.cs:159`-`:167`: B4's "no value is logged" is not
  proven against a leaking line.** The needles are the plain admin value, secret and context prefixes; the admin value travels
  on the wire only as Base64 inside `Authorization: Basic ...` (`:267`), so a log line that held the header would pass this
  assert. No mutant or planted line shows the assert can go red; `NotEmpty` (`:162`) proves only that the capture is live.
  Today no breach: the starter's client gets no logger (no record file: `Oxpd1PanelScanStarter.cs:45`, `Oxpd1Client.cs:68`),
  no `HttpLogging` in `src` (`grep -l -i` 0 files, control `logging` 6 hits in `ServerHost.cs`), `Hosting.Diagnostics` is off
  (`ServerHost.cs:78`), and no needle hits in any lane log. Owed note, not a re-round: a later round could add the Base64 form
  as a needle and a planted-line control.
- **m2 (Minor) PR 177 body:** "the test device keeps only yes-or-no answers about what it was sent". The diff keeps the operation
  name, the Basic user name and the file type and color mode as text (`:219`); the file's own summary (`:215`-`:218`) and D4
  say this correctly. The phrase comes from the kit's STANDING LINES (`:184`). Fix the body text; no code change.
- **I1 (Info) `:148`-`:155`:** the refusal text check names the admin value and secret, not the UI context id. Covered by
  `Message` equality (`:150`) and no inner exception (`:151`).
- **I2 (Info) STATUS DEVIATIONS D1:** a stray `(cd /dev/null 2>/dev/null)` at Step 0, which the seat reported itself. It
  broke the no-cd and no-stderr-to-/dev/null lines but changed nothing I could find.
- **I3 (Info) `:258`-`:270`:** the device holds the cell's own synthetic comparators (one a Base64 Basic value). These are not
  request values, so D4 holds as worded.
- **I4 (Info) STATUS D3/D4:** the mutants and THE OWNED PATHS property were measured at `eb63df22`, before the rebase. The
  starter is unchanged at `565ed30c`, and the property is exactly one `A` row against the head's parent (confirmed above).

**Counts:** Blocker 0, Major 0, Minor 2, Info 4.

## FOUND / TESTED / HOW

- **FOUND:** one `A`-only commit on `565ed30c` whose file equals the frozen hash. N26-N28 assert what their summaries say
  against the starter at head. The device keeps only D4's permitted values. Four mutants are re-made byte-exact, each red only
  in its named cells, with real, ordered logs whose timings account for the fast run. No printer-answer claim. No token
  handling added. Hosted and PR checks green, CodeQL clean. Two Minors: the no-value-logged assert has no leaking-line control
  and cannot see Base64 (m1), and the PR body overstates what the device keeps (m2).
- **TESTED (read-only):** the commission; kit B2600A whole (two pages) with Stamp S1-S8; STATUS whole; the B2599 VERDICT for
  the form; the head file whole; at head `Oxpd1PanelScanStarter.cs` whole, `ServerHost.cs:70`-`:90`, `HostRig.cs:454`-`:491`,
  `PanelFakes.cs` (UiContext, rig args, LogCapture registration), `Oxpd1Scan.cs:495`-`:540` and `Nonce`/element-name lines,
  `ScanTests.cs:25`-`:50`; lane `gate.log`, the four `mb-`/`mt-` logs, `s5-mutants.out`, `s5-server-tests.log`, `s8-hosted3.out`
  tail, hosted job logs (totals, rules, CELL-WATCH 0), `keep`/`keep-compile` listings, and sha256 of 21 run logs; GETs
  `commits/300b13c0`, `pulls/177`, `commits/main`, check-runs (twice, plus a wait loop until all completed), check-suites,
  `actions/runs?head_sha`.
- **NOT TESTED:** no build, test or mutant run of my own (no dotnet), so whether a Base64 header line would reach the capture is
  UNMEASURED; the `s6-*` publish logs' contents; the PR run's job logs (I read conclusions only); `s5-list-tests.log`.
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR (tarballs into `fleet/state/s391/d2603/`); `diff -rq`, `cmp`, `sed -n`,
  `/usr/bin/grep -i` with positive controls, `shasum -a 256`; `python3 -I` only over `d2603/tools/remake2.py` (mutant re-make from
  the json in Tuesday's `s390/d2600a/seat-tools/`); `git -C ... --no-optional-locks` `config --get`/`log`/`diff` in `<repo>` and the
  lane clone. Nothing written in any project; no credential file opened.

GATE B2603-X249: GO WITH FINDINGS
