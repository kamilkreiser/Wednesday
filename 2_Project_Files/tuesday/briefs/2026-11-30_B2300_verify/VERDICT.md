GATE B2300: GO WITH FINDINGS @ 4b82a6b on main ca735b7

Gate G2, OXPd test bounds and CI limits (kit B2286, seat X134; round 1 of 2 of the class), and the landing texts for
ONE squash of N1 round 1 `cb5c60e8`, round 2 `338f49e8` and the bounds `4b82a6bb` onto main `ca735b72`. One Opus
reader (claude-opus-5-5), in session, read-only, for Tuesday s345. Read whole: the commission; gate B2284's commission
and its folder (VERDICT.md, landing.txt, squash-subject.txt, squash-body.txt, FOR-RECORDS.md, pr-title.txt, pr-body.md);
kit B2286 (231 lines incl. stamp); its ANSWER-1 and ANSWER-2; the seat's STATUS (322 lines, DEVIATIONS read first);
the six files of `338f49e8..4b82a6bb`; `SignInRoutes.cs` and the Server README at the head; feedback_v1.1.txt lines
95-130, 421-460. Clock: first `date` 07:50:02, last read of the origin 08:04:04 AEDT 2026-11-30.

Head `4b82a6bbc841b4a46780d614165fca6b6762b6a5` on `b2286/x134-test-bounds` (matching-refs/heads/b2286: ONE row),
parent `338f49e8` -> `cb5c60e8` -> `ca735b72` (= main at every read); tree `ed61a374e50c4e7a81af93f2bd468f2092fe0004`
(gh api GET and the gate clone agree; 889 files). compare 338f49e8...4b82a6bb: ahead 1, behind 0, 6 files all
`modified` (+233 -9; gh api per file and `git diff --stat` agree); compare main...4b82a6bb: ahead 3, behind 0. Open
pull requests: 89 only (open, clean). Alerts #4, #5 `dismissed` won't fix (19:57:12Z, 19:57:16Z); open alerts
repository-wide 0, on refs/pull/89/head 0; PR 89's csharp analysis at 338f49e8 still results_count 2 (m1).

Measured 07:50 to 08:04 in scratch `fleet/state/s345/d2300/`: `clone` (a `--no-hardlinks` clone of the seat's clone,
detached at the head) and `probe/clone` (the same, plus ONE untracked probe file); runner v3 copied to
`lane/gate/heavy.py` (sha256 df9add82..., = Stamp S8), 4 heavy jobs one at a time, slot 1 each, lock waits 0, no slot
held after (`.tools/wave1*` no match), no probe process left (`pgrep` rc 1). No write to the project checkout, the
seat's lane or GitHub; HTTP only `gh api -X GET`; no az, Jira, mail, card, PR verb; nothing deleted. Outputs whole in
evidence-runs.txt.

## The gate asks

1. **`<R2>..<head>` against THE CHANGE; red first; mutants.** Twelve hashes equal the kit's table, 12 of 12 (`shasum`
   of the clone at the head = the six AFTER values; `git show 338f49e8:<path> | shasum` = the six BEFORE). `git diff
   --quiet 338f49e8 HEAD -- src` rc 0. Red first (the seat's `tests-redfirst.log`, read): 0 `Total:` lines, 14 `[Long
   Running Test]` lines, distinct names 2 (S24 x7, H19 x7), runner `time-out: SIGTERM to group` at 07:16:22 after 180 s.
   Mutants (`mutants-run.out` and the three `mt-*.log`, read): `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal`;
   mLateAwaited `Failed: 2` with `Expected: typeof(System.TimeoutException)` / `Actual: typeof(System.OperationCanceledException)`
   2 each (so the awaited call DOES end on the bound's cancel on macOS); mNoCellName Failed 2; mWrongHelper Failed 1 (H19).
2. **Can any step of either helper still wait past its bound?** No, by reading and by probe. One linked token is
   handed to connect, handshake, writes and reads (`HostRig.cs:174-199`, `SignInFakes.cs:331-364`), and `RunAsync`
   (`HostRig.cs:257-276`) waits on `WhenAny(call, Delay(Infinite, bound))` with `CancelAfter` set before the call
   starts, so the wait ends at the bound even if a step ignores the token. Third (and more) planted shapes, both helpers
   at once (`GateProbe2300.cs`): headers that never end (RawHttp: `TimeoutException` 30.00 s; RawPost reads only the
   status line: 200 at 0.02 s, as by its code); a status line trickled one byte a second (both 30.00 s); answers at
   20 s and 28 s (both `204` at 20.03 and 28.02 s: P2); at 35 s (both timed out at 30.00 s); close after the request
   (both `InvalidOperationException` "no status line" at 0.02 s, unchanged: P2); immediate (200, 0.22 s). R4 (connect
   never completes) is NOT plantable on macOS loopback: a full listen backlog is refused at once (`SocketException`
   "Connection reset by peer" 0.00 s, passed unchanged), so R4 stays by reading (I3). Remaining unbounded waits are
   outside the helpers: the synchronous prefix of a call before its first await (no blocking call there, by reading)
   and the planted server's own `DisposeAsync` (I1).
3. **Can the 30 s bound turn a slow but working loopback call red on a loaded runner?** Not plausibly. Every landed raw
   call (S02, S12, H14 to H16; 24 call sites) goes to the in-process host and is answered by a status decided before
   any wait (400/401/503/200; no server-side delay, by reading); the probe's immediate answer took 0.02 to 0.22 s, and
   under a starved pool (144 threads blocked 40 s on 18 cores, min worker threads 18) 0.92 and 1.80 s, while the bound
   still fired at 30.41 s. A 28 s answer still passes. Against the 60 s client time-out (`HostRig.cs:140`) the raw bound
   is half, but no landed raw call comes near either. The tighter envelope is the cells' own `[29 s, 45 s]`: 15 s of
   scheduling slack, met at 30.41 s under starvation; the hosted Server.Tests assembly took 39.3 s (linux) and 50.1 s
   (windows) against BASE's 20.7 s and 32.5 s, green on both legs (I4).
4. **Did secret-scan and rules change by exactly their one line each?** Yes. Loading the file's own `job_text`,
   `job_sha256` and `workflow_sha256` in-process: each of the four jobs differs from BASE by ONE added line
   (`timeout-minutes: 15 / 25 / 5 / 5`), and the head's job text minus that line equals BASE's, 4 of 4; the other three
   top-level sections (`push`, `pull_request`, `workflow_dispatch` keys) differ 0. The whole-workflow diff is exactly
   the four lines (27, 58, 87, 204; each after its job's `runs-on:` at 26, 57, 86, 203; job level, no step-level limit).
   Constants: BASE values = BASE workflow True 3 of 3; head values = head workflow True 3 of 3; control head values vs
   BASE workflow False 3 of 3. As the reader the rule names (`test_pipeline_controls.py:8-11`), I read the secret-scan
   job (117 lines at the head; its scanner fetch, plants, scans and reach checks unchanged) and the rules job (22
   lines; `FLOOR=117`, unittest, repo_rules unchanged): **the new fingerprints may be set.**
5. **Is any limit too tight?** No. Every green job of the last 60 completed `ci` runs (gh api GET, 2026-11-28T23:19Z to
   2026-11-29T20:38Z, pull_request and push): max linux 255 s (median 208), windows 383 s (311), secret-scan 40 s (32),
   rules 13 s (8), against 900 / 1500 / 300 / 300 s: at most 0.28 of its limit. The head's push run: 178 / 293 / 38 /
   9 s. Note: secret-scan downloads its scanner with `curl` and no `--max-time`; a stalled download now ends at 5 minutes
   as a red job, which is the intended shape.
6. **Kam's feedback 07:32, P0 H3 / AT-03.** FINDING (for B2297, not a gate fail): **the panel sign-in is a top-level
   navigation, not an iframe.** The device's browser opens the record's prompt page (`Oxpd1Writer.cs:897-899`,
   `userPromptTarget` uri = `PromptPage`); `SignInRoutes.cs:109-111` answers `302` with `Location` = the Entra sign-in
   address and no body (README `:108-110`); the callback's closing page ends the prompting with `window.close()`
   (`SignInRoutes.cs:41-45`, README `:127`). No `iframe`, frame or embedding exists in `src/` (git grep 0 hits). But it
   IS an interactive Microsoft prompt rendered in the printer's embedded browser: whether HP's panel hosts that browser
   top-level, and whether Entra's page completes there (MFA, number match, Conditional Access), is UNMEASURED and said so
   (`SignInRoutes.cs:19-20`, README `:101-102`). AT-03's "no interactive Entra iframe dependency" holds for this code as
   written; H3's "supported top-level authentication with HP" and its phone-side alternative remain open device work.
7. **Landing texts**: landing.txt, pr-title.txt, pr-body.md, squash-subject.txt (#PRNUM), squash-body.txt,
   FOR-RECORDS.md. `squash_scan.py` (from the gate clone, subject with #90): `SQUASH-SCAN: clean` (control rc 1 found 2;
   message rc 0 found 0). `words.py`: `WORDS: clean (4 files)` (control 13 of 13). Hosted re-read: `HOSTED 4b82a6bb...:
   PASS` at 3474 / 889 / 32 / 33, run 46307685256, four jobs attempt 1, check runs beside the four 0 (control 3475: FAIL
   4, rc 1). gitleaks 8.30.1 over `338f49e8..4b82a6bb`: `no leaks found` (no planted control run by this gate; the
   seat's and B2284's fired). Added lines: B-numbers, seat ids, names, Microsoft hosts, skip/sleep/time-out 0 each
   (controls fired).

## Findings

**Blocker:** none. **Major:** none.

**Minor**
- **m1 (the landing's code-scanning expectation needs two numbers, not one).** FOUND: commission THE LANE "EXPECTED to
  show 0 OPEN alerts"; B2284's landing required csharp `results_count EXACTLY 2` and two open rows. MEASURED: after the
  dismissal, PR 89's csharp analysis at 338f49e8 reads `results_count 2` while open alerts on refs/pull/89/head read 0
  and both alert rows read `dismissed` (gh api GET, 08:04:00), and its `CodeQL` check reads success. So a lander
  checking `results_count 0` would STOP falsely, and one checking only "open 0" would miss a third result that GitHub
  matched to a dismissed fingerprint. FIX (done in landing.txt step 3 and step 6): require results_count 2, open alerts
  0, the alert rows exactly #4 and #5 `dismissed` at lines 75 and 82; anything else STOP.

**Info**
- I1: `SilentServer.DisposeAsync` (`HostRig.cs:494-507`) awaits its accept loop and every hold task with no bound of its
  own. By reading each ends (the stop token cancels the accept, the handshake and the reads; the clients are disposed
  first), and every run so far ended (the seat's, both hosted legs, the gate's probes using the same shape); a fixture
  wait outside the helpers is the job limit's (L1), not a cell's.
- I2: the README's code-scanning sentence (`README.md:232-234`, "they stand until a context is bound to its device")
  no longer matches the alerts' dismissed state; text for a later ticket beside B2284 m2.
- I3: R4 (a connect that never completes) cannot be planted on macOS loopback (a full backlog is refused at once);
  bounded by reading (the connect takes the bound's token and the wait does not depend on it).
- I4: S24 and H19 add about 18 s to the Server.Tests assembly hosted (linux +18.6 s, windows +17.7 s); their own times
  are not in the logs (L5 of STATUS).
- I5: once the new pull request exists, `hosted3.py` on the head sha prints the duplicate-name FAIL (B2286 ANSWER-1's
  shape); landing.txt reads the pull_request run by its id and keeps hosted3.py for the new main.
- I6: the seat's DEVIATIONS (ANSWER-1, ANSWER-2, the checks-script regex fixed with its control, check 5's B2 id) read
  and sound; the kit's REFUSE and stamp were met (STATUS Step 0).
- I7: a recurrence of the PR 89 hang on the new pull request's run is now a red S24/H19 or a job ended at 15/25
  minutes: landing.txt makes either a STOP and the diagnosis's capture, never a re-run.

## Not run by the gate

The whole solution and the Server executable whole at the head (the seat's runs and the hosted run are read; the gate
ran its two probe classes only), the publishes and the release guard, the mutants' heavy jobs (logs read), CodeQL (the
new pull request's run), a gitleaks planted control. Any device, panel browser, tenant or Microsoft host: how a real
device, HP's panel browser, Entra and Graph behave stays UNMEASURED.
