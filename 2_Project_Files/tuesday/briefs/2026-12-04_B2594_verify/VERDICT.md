# VERDICT B2594: G2 gate of X246 (Universal Print library minors: owed 308, 161, 310's onboarding line), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 22:38:50 AEDT, last read 22:40:46 AEDT 2026-12-04.
Head `9e2229980c04ea2378ac2959e8ba9d3c9a9feb63` on `b2592b/x246-up-library-minors` (pull request 171, open, mergeable_state
`clean`); BASE `f5cb3f899304f749adeaa15e7904663bbd000013`.

**Origin main has NOT moved:** `gh api -X GET repos/datasecau/OXPd_2/commits/main` = `f5cb3f899304f749adeaa15e7904663bbd000013`
(read about 22:39). `pulls/171`: head `9e222998`, base `f5cb3f89`. GH_CONFIG_DIR confirmed by `ls -d` only (no file in it read).
Both tarballs (BASE, head) unpacked under `fleet/state/s388/d2594/{base,head}`; `diff -ru` over them is the diff read below.

## Answers to the seven questions

1. **No accepted address holds a character the filter should refuse.** `IppRequestBuilder.cs:217` is now
   `c <= ' ' || c >= '\u007f'` over UTF-16 code units: DEL, every C1 control, U+00A0, U+2028, U+200E, every letter outside
   ASCII and every surrogate half are refused before `Uri.TryCreate`, so an accepted address is printable ASCII only.
   Percent-encoded forms (`%7F`, `%C2%85`, `%E2%80%8E`, `%C3%A9`) are ACCEPTED, by design (kit D1: "a caller with such an
   address percent-encodes it first"; the `r%C3%A9sum%C3%A9.pdf` row pins it), and the parameter text (`:198` to `:199`) does
   not claim otherwise: see F3. **No landed caller or fixture sends one:** `PrintUri(` under `src` is the definition only
   (`IppRequestBuilder.cs:204`; `IppAnswerReader.PrintUri` is the answer reader, a different method); the test callers use
   `InfraWireFixtures.DocumentUri` (`InfraWireFixtures.cs:15`, pure ASCII) or the U06/U20 rows; the 59 added lines hold 0
   bytes outside printable ASCII (program over the diff).
2. **P4 changes nothing for a seam that does not throw, nor for the real issuer.** The `try` wraps only
   `AfterArrivalCheck?.Invoke(answer)` (`CloudDeviceTokenHolder.cs:304` to `:314`); with no throw control falls to the same
   `Finish(..., Accepted, ..., answer)` at `:316` as BASE `:304`. Issuer faults are handled earlier and unchanged (`:279` to
   `:292`). **The seam is null outside the tests at source:** `AfterArrivalCheck` is `internal` (`:53`), its only writers are
   `CloudDeviceTokenHolderTests.cs:495, :506, :524, :529, :545, :559`, and the library's only `InternalsVisibleTo` is
   `Datasec.Suite.UniversalPrint.Tests` (`Datasec.Suite.UniversalPrint.csproj:6`). **Can the catch hide a fault a cell relied
   on?** No cell but T16 has a throwing seam (T15's two seams do not throw; T15's second seam calls `Invalidate`, which does not
   throw there), and T16 is re-asserted. One edge the catch does not share with `Finish`: F1 (Minor).
3. **T17's call is truly never-ending; its token claim is true; the 10 s guard is still the bound.**
   `FakeIssuer.HangsUntilCancelled()` (`FakeIssuer.cs:137` to `:143`) completes only when the token it is handed is cancelled;
   that token is `flight.Cancel.Token` (`CloudDeviceTokenHolder.cs:272`), cancelled at one place only, the holder's own timeout
   path `:281`, which needs `call.WaitAsync(_issueTimeout, _time)` (`:277`) to fire: `IssueTimeout` defaults to 30 s
   (`CloudDeviceTokenHolderOptions.cs:10`) on the `TestClock`, whose timers fire only when a test moves it (`TestClock.cs:3` to
   `:7`, `:148` to `:174`), and T17 never moves it. `GetWithin`'s token reaches only the caller's wait
   (`CloudDeviceTokenHolder.cs:115`), never the issuer, so `issuer.TokenOf(1).IsCancellationRequested` is false at the assert
   (`CloudDeviceTokenHolderTests.cs:582`): true, and not vacuous (it would fire if the caller's token were ever linked to the
   issuer's). The bound is `Expect.Guard` 10 s (`RegistrationSupport.cs:191`) via `bound.CancelAfter(Guard)` (`:255`), code
   unchanged; T17 asserts the `Late` message and elapsed in [9 s, 25 s]. Side effect: F4 (Info).
4. **Each summary line is true at source**, with one caveat (F1) on the seam's: the seam summary (`:50` to `:51`) is true for
   every throwing seam but the same-object case; the class summary "T01 to T17" matches the 17 cell prefixes (T06 has two
   methods); `GetWithin`'s summary (`RegistrationSupport.cs:244` to `:250`) names T16 and T17 as they are; P1's parameter text is
   true (F3). **The onboarding line** (`Oxpd1CredentialedOnboarding.cs:38` to `:39`) is true: the one `new
   Oxpd1CredentialedOnboarding(` outside the module and its tests is `src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs:263`;
   the verb's text is `oxpd1-onboard-agent` (`:26`); the grant is `Datasec.Suite.Onboarding.csproj:4`; the module README's
   section "The credentialed run (internal; the server's operator verb)" is at `README.md:87` and says the same at `:91` to `:93`.
5. **The mutants are real.** For each of the five, the lane log pair exists and its content can only come from the mutant
   compiled: `mb-<name>.log` is a build of the test project (`Build succeeded`, `0 Warning(s)`, `0 Error(s)`, the
   UniversalPrint dll and the test dll written), and `mt-<name>.log` an xunit run of it, `Total: 524`:
   mNonAsciiPasses `Failed: 5`, the five U20 rows U+0085, U+00A0, U+2028, U+200E, `résumé.pdf` (decoded by program),
   each `No exception was thrown`; mDelPasses `Failed: 1`, the DEL row (`1^?2`); mSeamThrowLeavesCallOpen `Failed: 1`, T16
   `Expected RegistrationException, Actual TimeoutException`, Time 20.117 s (the 10 s hang); mSeamAnswerNotDisposed T16 "the
   answer handed to the seam that threw is not disposed"; mSeamReasonUnavailable T16 "expected TokenAnswerRefused, got
   TokenUnavailable" (only the mutant can produce that reason). Timestamps run in order inside the heavy runner's log
   (`gate.log`: mb/mt pairs 22:08:20 to 22:11:38, each lock taken, each mt after its mb; file mtimes 22:08:22 to 22:11:48 agree;
   the first pair waited about 4 min for slot 2). `s5-mutants.out`: each row `applied ... sha256 <AFTER> -> <mutant>`, each
   `undone equal True`, last `MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal`, rc 0. Undone also at the commit: the six head files
   hash to THE FILES' AFTER column (6 of 6, `shasum` over the tarball), and `s5-up-after` reads `Failed: 0`.
6. **Kam's token property: NO new place.** Every new line of the holder file was read (`:50` to `:51`, `:304` to `:314`): the
   catch binds no exception variable, logs nothing, writes no message, and stores nothing; it disposes the answer and finishes
   the flight with `null` held. The refusal is `RegistrationException(TokenAnswerRefused)`, whose message is a fixed text and
   which carries no inner exception (`RegistrationException.cs:3` to `:12`), so a seam's exception (which could hold token
   text) is not relayed; T16 asserts `InnerException` null (`CloudDeviceTokenHolderTests.cs:554`). No new member, field,
   accessor or `InternalsVisibleTo`. The test lines add no token copy beyond the landed seam list `seen` (BASE already had it)
   and the landed `next` copy pattern of T15; T17 reads only call counts and the cancellation flag. The pull request body's
   line "No new storage, logging or relay of any token" is true.
7. **Hosted and commit: as claimed.** Check-runs of `9e222998` by GET: 12 rows, all `completed success` (the push run:
   linux, windows, rules, secret-scan; the pull request run: those four plus CodeQL, Analyze actions, csharp, python), so the
   8 gated rows Tuesday read are green. Lane `logs/hosted/`: linux and windows `total: 4862` twice, `failed: 0`, guards
   48/46 and 49/47; rules `UNIT-TEST FLOOR: ran 154, floor 154`, `RULES: clean (1112 files)`; secret-scan `no leaks found` x3;
   `s8-hosted3.out` last lines `HOSTED 9e222998...: PASS`, rc 0. Commit: one parent `f5cb3f89`; `pulls/171/files` 6 rows, all
   `modified` (+59 -21), exactly the six of THE FILES; author and committer `kamil.kreiser@datasec.com.au`, equal to
   `user.email` of both `<repo>` and the clone (`git config` read); message subject starts `OXPd Universal Print:`, body the one
   Co-Authored-By line, 0 bytes outside ASCII, 0 B-number or seat ids (underscore-aware, control fired), 0 `oxpd2`, no person,
   card or ruling.

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| F1 | Minor | `src/Datasec.Suite.UniversalPrint/Registration/CloudDeviceTokenHolder.cs:311` | The new catch disposes `answer` unconditionally and outside the entry's lock. When the issuer answered with the very token object already held (T15's second shape, guarded in `Finish` at `:328` to `:335`: "disposing the held one ... would hand out cleared bytes") and the seam then throws, the catch disposes the HELD token while `entry.Held` still points at it; a later `GetAsync` inside the renew share would `CopyOf` a disposed buffer (`:96` to `:98`, `:265`). Reachable only through the test seam (null outside the tests, answer 2), so no production path; no cell has that shape today. The seam summary (`:50` to `:51`) is silent on the case. | Kit-frozen line (D3, P4). Follow-up for a later registration round: dispose in the catch only when `!ReferenceEquals(answer, entry.Held)` under `entry.Sync`, or say so in the seam summary. Not a blocker. |
| F2 | Info | `src/Datasec.Suite.UniversalPrint/Ipp/IppRequestBuilder.cs:221` | The refusal message "the document address is not an absolute https address" is now also thrown for an address refused for a character outside ASCII. Landed text, unchanged by the diff; `ParamName` is right. | No action. |
| F3 | Info | `IppRequestBuilder.cs:198` to `:199`, `:217` | Percent-encoded forms of refused characters (`%7F`, `%C2%85`, `%E2%80%8E`) are accepted and written as given; the device's decode is UNMEASURED (kit OUTSIDE THE FRAME iv). By design (D1, Q-B1); the parameter text promises only that the text written is the text judged, which holds. | No action. |
| F4 | Info | `tests/.../Registration/CloudDeviceTokenHolderTests.cs:567` to `:584` | T17 leaves the issuer's pending task and the holder's `RunFlightAsync` suspended for the life of the test process: `Dispose`/`Retire` (`CloudDeviceTokenHolder.cs:195`, `:218`) never cancel `flight.Cancel`, and the TestClock timer never fires. No thread is held (a `TaskCompletionSource` and a token registration). Landed holder behaviour; the cell only exposes it. | No action; note for the registration round. |
| F5 | Info | kit BLUF 1; STATUS DEVIATIONS D-2 | Kit says 56 added lines; the expected diff and the commit both hold 59 (`pulls/171/files` sum: 2+3+14+9+29+2). The kit's miscount, not the seat's. | No action. |
| F6 | Info | STATUS DEVIATIONS D-3 | The seat typed a no-op `(cd /dev/null 2>/dev/null; true)` subshell, against the no-cd rule; disclosed; changed no recorded value. | Recorded. |

Counts: Blocker 0, Major 0, Minor 1, Info 5.

## FOUND / TESTED / HOW

- **FOUND:** one clean 6-file `M`-only commit on an unmoved main, byte-equal to the kit's frozen AFTER files; the filter now
  admits printable ASCII only; the throwing-seam call ends as `TokenAnswerRefused` with nothing relayed; T17 keeps the 10 s
  bound proved with a truly never-answering issuer; the onboarding line is true; the five mutants ran built and were undone;
  hosted and pull request checks all green. Kam's token property holds: no new storage, logging, copy into an exception or
  message, relay, or wider visibility. One kit-frozen Minor (F1, test-seam only), five Info.
- **TESTED (by reading and read-only commands):** the six changed files whole at head (the holder whole; the test files in the
  changed regions plus T15, `NewHolder`, the header; `RegistrationSupport.cs:180` to `:301`); `FakeIssuer.cs` and
  `TestClock.cs` whole; `RegistrationException.cs`, `CloudDeviceTokenHolderOptions.cs`, both csproj grants, the Onboarding
  README section, the Server verb's caller line; the kit, STATUS and the prior verdict's form; the lane's `gate.log`,
  `s3-up-red.log`, all five `mb-` and `mt-` logs, `s5-mutants.out`, the four hosted job logs and `s8-hosted3.out`; check-runs,
  `pulls/171`, `pulls/171/files`, the commit and `commits/main` by GET; sha256 of the six head files.
- **NOT TESTED:** no build, test or mutant run of my own (no dotnet, per the commission); CodeQL beyond its check-run
  conclusion; a device's parse of `document-uri` (UNMEASURED); the local whole-solution and publish logs (read only through
  STATUS, RELAYED); F1's hazard not exercised by any run (DERIVED from source).
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR (tarballs of both shas, `pulls/171`, `pulls/171/files`, `commits/main`,
  `commits/<sha>`, `check-runs`); `diff -ru`, `sed -n`, `cat -n`, `/usr/bin/grep`, `shasum -a 256` and `python3 -I` over the
  scratch copies in `fleet/state/s388/d2594/`; `git config user.email` (read) in `<repo>` and the lane clone; `stat` and
  `grep` over the lane logs (read only). Nothing written in any project; no credential file opened.

GATE B2594-X246: GO WITH FINDINGS
