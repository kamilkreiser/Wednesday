GATE B2410: GO WITH FINDINGS @ e1dae07 on main a8a07d6

# Gate B2410 (G1, round 1 of 2, read-only): head e1dae0703dd19e9e0bf375abea111ca43af5ebea on BASE 89d64c90, main a8a07d6a

Written 2026-12-02, first clock `Wed  2 Dec 2026 04:04:02 AEDT`. No build, no test, no lock, no heavy slot, no write to the project, its lanes or GitHub. GitHub reads by `gh api -X GET` only, under the project `GH_CONFIG_DIR`. Code read by `git --no-optional-locks show <sha>:<path>` in the lane clone. Working copies are in `fleet/state/s356/g2410/`.

## What was read (MEASURED unless marked)
- The commission. The kit (stamped, 285 lines), its drafter report, ADDENDUM-1 and ANSWER-1 to ANSWER-5. The STATUS (239 lines, last line `READY B2403-X171: e1dae070...`). Gate B2394's VERDICT (F1 to F7).
- GitHub at 04:04:
  - `commits/main` = `a8a07d6ae524bfa9e234987a8051c14c19929432`.
  - `matching-refs/heads/b2403` = `b2403/x171-server-followup e1dae070...`.
  - `compare/main...e1dae070`: `diverged ahead 1 behind 1`.
  - Pull requests from the branch: 0.
  - Check runs on a8a07d6a: linux, windows, secret-scan and three `Analyze` runs completed success; `rules` conclusion success.
- The diff `89d64c90...e1dae070` whole (719 lines, 9 files: 7 M, 2 A, all under the two Server folders). `compare/89d64c90...a8a07d6a`: 9 files, all under `src/Datasec.Suite.Adapters.Oxpd1/`, `tests/Datasec.Suite.Adapters.Oxpd1.Tests/` and one Lab test file.
- At the head, read whole or by range:
  - `ScanRoutes.cs` (1 to 300, and `PanelScans` 300 to 500);
  - `PanelSessions.cs` (1 to 220);
  - `PanelRoutes.cs` (300 to 370 and 455 to 642);
  - `PanelDevices.cs` (60 to 161);
  - `HttpIppTransport.cs` (113 to 135);
  - `SessionGraphTokens.cs` (its token calls); `Sessions/README.md` lines 38 to 46;
  - `AgentHandlers.cs:85` and `:137`; `PanelFakes.cs:507` to `:512`; `ScanRoutes`' summary of `ScanReceiver` (`ScanReceiver.cs:16`).
- Also: `PanelRoutes.cs` at 21764321 (by gh api raw); `ci.yml` at the head; the lane's `mutants_x171.json` (sha256 `63ed8e1e...`, the ANSWER-1 value); and `hosted-read3.out` (last line `HOSTED e1dae070...: PASS`). The `[FAIL]` lines of `mt-mSecretNotDisposed`, `mt-mPruneReceiving`, `mt-mKeptStaysReceiving` and `mt-mTidyEager` each name the expected cell.

## Answers to THE QUESTIONS
1. **Can a tidy close a scan a request is receiving? Can a mark outlive its request?** A tidy closes a receiving scan only by the scan window (`Prune`, `ScanRoutes.cs:374`, first term). A session's end (`RemoveSession`, unchanged) also closes it. Both are the README's stated rule. No other way exists.
   - The mark is taken at `:81`, after `TryFind`, the two `413` checks and the two resolves. The only statements between `:81` and the `try` at `:90` are `new LimitMark(...)` and `bool keep = false`, which cannot throw by reading.
   - Every way out of the `try` (a receipt, a refusal, the `502` catch, an `OperationCanceledException`, any other exception) runs the `finally` at `:118`. The `keep` path runs `EndReceive`. Every other path runs `Remove`, which drops the entry with its count.
   - A false `TryBeginReceive` takes no mark and answers `404` with nothing read (`:81` to `:86`).
   - `EndReceive` on an entry that is already gone does nothing (`:451`).
   - A JobBusy second request goes 2 to 1 by `EndReceive`.

   **No mark can outlive its request, by reading.** Mutants: `mPruneReceiving` and `mKeptStaysReceiving` MATCH on N12.
2. **Does a late upload (after 330 s) still read nothing?** Yes. The receiver's tidy runs before `TryFind` (`:52`). A scan with `Receiving == 0` whose session `IsLive` reports swept (`PanelSessions.cs:130`, `>=`) is forgotten. `TryFind` then fails, giving `404` before any service is resolved or any byte is read.
   - N11 pins this: the `BodyReads` count is unchanged, 0 folders, no upload session.
   - `mReceiverNoTidyLate` MATCH (N11, N03).
3. **Is the lock order kept?** Yes. `TryBeginReceive` and `EndReceive` take only `PanelScans._sync`. `Prune` and `TryOpen` still ask `isLive` under it (scans, then sessions). No `PanelSessions` member calls out under its own lock (`PanelSessions.cs:44` to `:135`). `EndSession` takes each lock alone (`PanelRoutes.cs:625`, `:626`).
4. **STATUS T-1 (graded in F1 below): INFO, fails closed.**
   - After the receipt, the only step that uses the session is `UploadAsync`. It asks the broker (`ScanRoutes.cs:181`) and then takes tokens per file through `SessionGraphTokens` (`:188`), on the broker handle only. It reads nothing from `PanelSessions`.
   - An idled broker answers `SessionExpired`, as do a sign-out and a new sign-in on the device (Sessions README `:42` to `:46`). Each answer becomes a `502` (`:110` to `:114`), and the `finally` forgets the scan, closes it and wipes its job.
   - No step assumes the panel session is live.
5. **The spool.**
   - **Resolved with nothing to close?** The pages' and the receiver's tidy resolve nothing when `Prune` hands out none (`ScanRoutes.cs:390` to `:401`, the return at `:395`); N13 shows this for three pages, and `mTidyEager` MATCHes.
   - **Left without it?** No spool-needing path lacks it:
     - the scan POST resolves both (`PanelRoutes.cs:319` to `:320`);
     - the receiver resolves them once the scan is found (`ScanRoutes.cs:63`, `:79` and `:80`);
     - the sign-out POST's `EndSession` resolves both (`PanelRoutes.cs:624`, `:631`).
   - One page path still resolves them with nothing to close: a broker refusal on a page runs `EndSession`. It did so at 21764321 too (`:498`, `:509`, `:516`). See F4.
6. **The device table against the transport.** The transport (`HttpIppTransport.cs:117` to `:131`) refuses each of: not absolute; scheme `ipp`/`http` or not `ipps`/`https`; empty host; `Port <= 0`; user info; query; fragment. The table (`PanelDevices.cs:104` to `:110`) refuses all of these:
   - absolute;
   - scheme `ipps` or `https`;
   - user info, query and fragment;
   - `Port < 1` (the same set as `<= 0`);
   - the host equal to the validated `Host`, so it is never empty.

   **Every transport refusal is a table refusal, by reading.** Each throw is `SuiteHostException(InvalidOptions, entry.Path + ":<Key>")`, the key path only. N04 asserts `Setting == key`, `Message` contains the key, and `Message` does not contain `Planted` (cell lines 125 to 129).
   - The seven new rows are each red-proved by their own mutant (six rows MATCH, `mSoapPortAnyRange` reddening both port rows). `ippsnoport` was red at BASE in red-first with `No exception was thrown`.
   - **N04 `twoserials` gaining `:631` is sound.** Without it, entry 1 would be refused at `:1:PrinterUri` before the duplicate serial. With it, entry 1 is valid in every key but the serial, so the row still tests exactly the duplicate serial (`Suite:Devices:1:Serial`, unchanged).
7. **N16 and N17.**
   - **N16:** the control (`printed` equals the document) proves the printer was handed the document itself. `Handed` is the memory the host passed, with no copy, and it is all zero after the host returns. The zeroing is the `finally` at `PanelRoutes.cs:470`, over `MemoryMarshal.AsMemory(document.Bytes)`. `mPrintNoZero` MATCH.
   - **N17 `secret`:**
     - exactly one store value is handed out, and `AsSpan` throws `ObjectDisposedException` (the re-frozen `mSecretNotDisposed`, NEW `/* value not disposed */`, MATCH on `row: "secret"`, `[FAIL]` line read in `mt-mSecretNotDisposed.log`);
     - one device request reaches the rig (`mBasicDryRun` MATCH);
     - another secret name gives `mReadsWrongName` MATCH.
   - **N17 `nosecret`:** no value is handed out and `Seen` is 0. That makes B2394 F4's N06 `nosecret` gap discriminate.
   - **Value reach.** The nine files add no `ILogger`, log call or `Console.Write` in `src` (STATUS CHECKS (6), and my read of the diff). The new `404` has no body. The new exception paths reuse the fixed answers. The README states no value. N17's secret is synthetic (`SYNTHETICadmin0017`). **No password, pin, item id or file byte is reachable in a log or an answer, by reading.**
8. **`Taken` made `internal`.** The Server's only `InternalsVisibleTo` is `Datasec.Suite.Server.Tests` (`Datasec.Suite.Server.csproj:20`), so `Taken` is visible to the test assembly only.
   - The other new members are `TryBeginReceive` and `EndReceive` (`internal`, on the `internal sealed` `PanelScans`) and `OpenScan` (a `private sealed` nested class). The test-side additions are `FakePrinter.Handed` and `DeviceCalls`, both `internal` in the test assembly.
   - **Nothing else is exposed.**
9. **The merge with main a8a07d6a.** The two nine-file sets are disjoint (no path in both).
   - Of main's move, only `Oxpd1Client.cs` and `Oxpd1ClientOptions.cs` sit in a project the Server compiles against.
   - Their only added `public`/`internal`/`protected` member line is `internal TimeProvider Clock { get; init; } = TimeProvider.System;` (an `init` property with a default). By reading, it breaks no caller.
   - The pull request's merge-ref build is the proof (UNMEASURED by me).

## Findings (ranked; none blocks landing)

### F1 (LOW; the records): D1 protects the UPLOAD phase, not the receipt phase; the FOR-RECORDS line over-states it
- **FOUND:**
  - The broker session idles on 330 s (`AgentHandlers.cs:85`, given at `:137`), and so does the panel session (`PanelSessions.cs:27`). Both are reset by the same panel pages (`Find`, then `GetTokenAsync` at `PanelRoutes.cs:606`). A receive is not broker activity (Sessions README `:42` to `:43`).
  - **Receipt phase:** a receipt that ends more than about 330 s after the last panel page meets `SessionExpired` at `ScanRoutes.cs:181`, giving `502`, the scan forgotten and the job wiped. At BASE the same upload was either closed by another request's tidy or met the same `502`. So for the receipt phase the gain is close to none, as the seat's T-1 says.
  - **Upload phase:** the seat's T-1 misses this. After `:181` passes, each file's Graph upload takes a token through `SessionGraphTokens` (`:188`; `SessionGraphTokens.cs:46` to `:47`), and that IS broker activity, so the broker stays live while the panel session does not. At BASE, a multi-file or large (up to 100 MB a file) upload whose Graph phase crossed the panel session's 330 s could be closed and wiped under it by any other device's page. D1 now holds it. **This is D1's real, user-visible gain.**
  - N12 `running` proves the mark in the receipt phase only. The rig's broker sessions idle at 1 hour (`PanelFakes.cs:507` to `:511`), and the cell's ASSUMPTION does not name that.
- **TESTED:** reading only, no cell and no run.
- **HOW:** the README Limits already say "the broker must still give the session when the files are uploaded (else `502` ...)". In the records, say that a running upload is held once received and accepted by the broker, and that a receipt ending after the broker's 330 s is lost with `502`. Optional, test only: name the 1-hour broker idle in N12's ASSUMPTION. Measure real scan-to-receipt times at the device run (as gate B2394 F1 asked).

### F2 (INFO): once its panel session is swept, a receiving scan can no longer be ended by "the session's end"
- **FOUND:** sign-out and a page's broker refusal reach `EndSession` only through `SessionOf`/`Find` (`PanelRoutes.cs:509`, `:597`), and a swept session is not found.
  - So a scan that is still receiving after its panel session idled out ends only by its own request (including the receiver's own receive time-out, `408`) or by the 30-minute window.
  - Until then it holds one of the table's 64 slots (`ScanRoutes.cs:345`).
  - The README sentence "only its own request's end, the scan window or the session's end ... ends it" is true, but the third branch is moot after the idle-out.
  - Holding it needs the scan id and the 43-character secret (the capability). Any later broker call fails closed (answer 4).
- **TESTED:** reading.
- **HOW:** none now. Name it with F1 in the records if wanted.

### F3 (INFO; test strength): the `TryFind` / `TryBeginReceive` race path has no cell and no mutant
- **FOUND:** the `404` at `ScanRoutes.cs:81` to `:86` (the scan forgotten between `TryFind` and the mark) is not driven by any cell. An edit that ignores the `false` would stay green. By reading it would still fail closed: the receiver answers JobNotFound for a closed or wiped scan (`ScanReceiver.cs:16`), `JobLives` is false, and the `finally` forgets it.
- **TESTED:** reading.
- **HOW:** none needed. A deterministic cell would need a seam between the two calls.

### F4 (INFO; unchanged from 21764321): a page whose broker refuses still resolves the receiver and the spool
- **FOUND:** `LiveSessionAsync`'s refusal path runs `EndSession` (`PanelRoutes.cs:610`), which resolves `ScanReceiver` and `JobSpool` unconditionally (`:624`, `:631`).
  - On a host whose spool cannot be made, that page answers `500` rather than SignInAgain.
  - 21764321 did the same (`PanelRoutes.cs:498`, `:509`, `:516` there), so it is not a regression. Gate B2394 F3's case (every page, every time) is closed.
- **TESTED:** reading.
- **HOW:** none now. If wanted later, resolve inside `EndSession` only when `RemoveSession` returns a scan, keeping `WipeSession` behind a spool that exists.

## The record (relayed, re-read where marked)
- Red-first: `Total: 270, Failed: 5`, the five predicted rows with the predicted causes. Green: `277/0`, twice after the mutants.
- Mutants: `16 of 16 MATCH, 16 of 16 undone equal` (with ANSWER-1). The lane json's sha256 equals ANSWER-1's (re-read).
- Hosted at e1dae070 on its own tree: `HOSTED e1dae070...: PASS`, totals 3948 on both legs, rules 971, guards 40/41, floor 121, CELL-WATCH 0 (`hosted-read3.out` last line re-read). The reader's two retries were GETs of a completed run.
- Local whole-solution reds were all owed item 204's class, in a project this head does not touch, RECORDED by ADDENDUM-1 and ANSWER-3. Main a8a07d6a carries that class's fix.
- CodeQL: the pull request's `Analyze` checks (a branch push starts none).

## FOR-RECORDS
- Server: a scan upload the host is receiving or uploading is no longer forgotten, closed and wiped by another request's tidy because its panel session idled out. The tidy skips a scan while a request receives it; only that request's end, the 30-minute scan window or the session's end (sign-out, broker refusal) ends it.
- The real gain is in the upload to My Drive: each file's token call keeps the broker session live while the panel session idles. A receipt that ends more than 330 s after the user's last panel page still fails at the broker check (`502`, the job wiped).
- An upload that begins more than 330 s after the last panel page still finds the scan forgotten (`404`, nothing read). The README Limits name both. Real scan-to-upload times are owed to a device run.
- The device table refuses every printer address the printer transport refuses, now including an `ipps` address with no port. It names the setting's key, never its value.
- A panel page that closes no scan no longer needs the job spool's settings. The scan POST, the receiver and the sign-out POST still do. A page whose broker session is refused still does, as before the device table landed.
- Cells now prove:
  - every printer job state against the rule;
  - the zeroing of the printed bytes;
  - the disposal of the admin secret's store value;
  - that a scan start calls the device only with the secret held;
  - every printer address, SOAP port and entry-index refusal;
  - the sign-out POST's tidy.
- Still open:
  - the scan start's checks of an ANSWERED device call (needs an OXPd stub device in the Server tests);
  - the after-start re-check after a stored scan, and the library's unzeroed copies (left as documented);
  - the hosted start stall.
