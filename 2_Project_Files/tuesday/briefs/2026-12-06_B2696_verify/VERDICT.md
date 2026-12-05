# VERDICT B2696: G1 gate of OXPd seat X295 (kit B2691A, lane OXE2), round 1 of 2

Gate reviewer: Opus 5.5, read-only. Started 07:56 AEDT, finished about 08:01 AEDT, 2026-12-06 (clock printed by `date`/`uptime` in each command).
Head under review: `659620f18fc4a5dcf8d9fc2e21b9d5cf892aa208` on branch `b2691a/x295-device-code-body-read-cells`, one commit on `68bd66d0e318f2bf0fc7ec1ea61056337bb3e714`. There is no pull request yet.

## Sources read (whole, with the Read tool)
- The diff `68bd66d0..659620f1` (9910 B, the same size as the STATUS states), saved as `diff_68bd66d0_659620f1.patch`.
- At the head: `DeviceCodeException.cs`, `README.md`, `DeviceCodeFakes.cs` and `DeviceCodeTests.cs` (all four exported with `git show` into scratch), plus `DeviceCodeSignIn.cs`, which is unchanged.
- The seat's STATUS (183 lines) and the kit (227 lines, read in two parts).
- BACKLOG items 309 (lines 2413 to 2420) and 334 (lines 2612 to 2618). The controls, 308 at line 2405 and 333 at line 2604, both read `[x]`. Items 309 and 334 both still read `[ ]`.
- The logs: `mt-*.log` (all 4), `s5-mutants.out`, `s1-entra.log`, `s5-entra.log`, the DC19 and DC20 rows of `s5-entra-verbose.log`, and the tail of `s8-hosted3.out`.

## Has main moved past BASE?
No. `gh api -X GET repos/datasecau/OXPd_2/commits/main` printed `68bd66d0…` at 07:57 and again at 08:00. Nothing has moved, so nothing this change relies on has changed.

## Does the diff agree with GitHub's compare? Yes.
`gh api -X GET repos/datasecau/OXPd_2/compare/68bd66d0...659620f1` reports ahead 1, behind 0, and one commit, `659620f1…`. It lists four files, all `modified`, with +5 -3, +3 -0, +29 -2 and +63 -0, which totals 100 insertions and 5 deletions.
- **Blob SHAs:** GitHub's four blob SHAs equal `git rev-parse 659620f1:<path>` in the clone, 4 of 4.
- **Patch text:** GitHub's patch text equals the local diff, 4 of 4, once git's hunk-header function context is set aside. Three hunk headers differ only in that context (they name a different enclosing function). The positive control, a perturbed patch, compared unequal.
- **Evidence:** `evidence_compare.txt`.

## Answers to the brief's questions

**Q1. Does each new row reach the end it names? Yes, 3 of 3 for DC19 and 2 of 2 for DC20.**
- **DC19 `overbound`.** The rig is built with `maxAnswerBytes: 1024`, so `buffer = new byte[1025]` (`DeviceCodeSignIn.cs:391`). The first read copies 1025 bytes into `buffer.AsMemory(0)`, so `held` becomes 1025, the loop condition `held < buffer.Length` is false, and there is no second read. Then `held > bound` holds and it throws `AnswerInvalid` (`:414`-`:416`).
  - The kit's mutant `mNoClearOverBound` changes only that branch, and it turned this row red. That proves the row passes through `:414` at the head.
  - The length of `Written` is asserted as 1025.
- **DC19 `end`.** The whole start answer comes back on read 1, read 2 returns 0, the code breaks out of the loop, the copy is returned (`:419`), and the `finally` clears the buffer. `StartAsync` returns a prompt carrying the synthetic user code.
- **DC19 `broken`.** Read 2 throws `IOException`, which maps to `TransportFailed` (`:409`-`:411`), and the `finally` runs.
- **DC20.** `atSecondRead = caller.Cancel` runs inside `HangAsync`, which only the second `ReadAsync` reaches. So the caller's cancel lands during the second read, not before it.
  - `Written.Length == 25` could not hold if the cancel had come before the first read.
  - The kit's mutant `mNoClearOnCallerCancel` catches only an `OperationCanceledException` that arrives with `stop.IsCancellationRequested`. It went red on both rows, which proves the read ended as that cancel through the caller's linked token (`SendAsync:286`). DC16 is the control: its cancel is not the caller's, and it stayed green.

**Q2. Can DC20 read the buffer before the read has ended? No.**
- `Released` completes only in `ScriptedBody.Dispose(bool)`. The only disposers are `SendAndReadAsync`'s `using (response)` (`:352`) and the test's own `using`. `FakeEndpoint` disposes nothing (EntraFakes.cs:97-142, by grep).
- `using (response)` ends only after `ReadBoundedAsync` has left, and that is after its `finally` (`:421`-`:426`) has run. Releasing the content when the response is disposed is how .NET's `HttpResponseMessage.Dispose` works. That behaviour was not measured here beyond the green runs.
- So DC20 does not depend on the order in which the abandoned read finishes relative to the caller (309's third clause).
- **Could a new cell pass for some other reason than the clearing it names?** For the clearing probe, no: `Written` is a slice of the reader's own array, so a mutant that swaps the array leaves the bytes non-zero (4 of 4 mutants went red on the probe line).
- **Exception: the reason probe in the DC19 `overbound` row does not tell the ends apart.** See finding F1.

**Q3. Do the fake's new members change any landed cell or any of the body's three landed ends? No.**
- **The enum:** `End` and `Hang` are appended to the enum, so `CancelBelow=0`, `Broken=1` and `Other=2` keep their values.
- **`ReadAsync`:** the `CancelBelow`, `Broken` and default (`Other`) arms are byte-for-byte as before. The two new arms sit before the default.
- **The constructor:** its third parameter is optional. The three landed calls (`DeviceCodeTests.cs:337`, `:355`, `:382`) are unchanged, and the diff only adds lines in `DeviceCodeTests.cs`.
- **The `Dispose` override:** it only calls `TrySetResult()`, which is idempotent and runs continuations asynchronously, and then calls the base. `_never` never completes.
- **The runs:** DC16, DC17 and DC18 were green in every green run, the seat's and mine (108 with 0 failed, three runs).

**Q4. The two text changes.**
- **A1 (`DeviceCodeException.cs`) touches `///` lines only.** Every changed line in `src/` that is not a `///` line or in the README: 0 lines. The positive control, the same filter over `tests/`, found 88. The AFTER sha256 is `7fbeee08…`, equal to the kit.
- **Does A1 say what the code throws, and no more? Yes.**
  - The caller's cancel leaves as an `OperationCanceledException`: `SendAsync:298`-`:303`, and the delay.
  - An argument leaves as an `ArgumentException` or a subclass: `:47`-`:48`, `:96`, `Validate`, and DC14's `resource`.
  - An exception of a type the code does not name leaves unchanged.
  - Messages are fixed, and no inner exception is attached.
  - Minor wording point: finding F4.
- **A2 (the README's new Limit) says what `SendAsync` does, and no more.**
  - `call.WaitAsync(RequestTimeout, _time, cancellationToken)` ends the caller's wait at once, and `stop.Cancel()` is signalled.
  - A stream that ignores `stop` never completes, so `ReadBoundedAsync`'s `finally` and `ClearWhenDone` never run.
  - Wording point: finding F3.
- **Product-owner attribution:** no added line attributes any decision to the product owner. A scan of the added lines for owner, ruling, decided and approved, or for a B-number or seat id, found only the fake's pre-existing parameter name `owner`. The control word `cancel` was found 17 times. No secret or token value was added; the only hits for "token" are `CancellationToken` and `guard.Token` identifiers and prose.

**Q5. Is any product line changed? No.**
- `git diff --quiet 68bd66d0 659620f1 -- DeviceCodeSignIn.cs` returned 0 (the file is unchanged), and its sha256 at the head is `9f1576b1…`, the same as BASE.
- No public member was added or removed: 0 lines in the `src` diff mention `public`.
- No csproj, props, slnx, lock or targets file changed: 0 paths. The control, `075adb6..68bd66d0`, lists one path.

**Q6. Do the four mutants each turn red exactly the rows the STATUS says? Yes, 4 of 4.**
- The `mt-*.log` files show:
  - `mNoClearAtNormalEnd` → DC19 `end` only
  - `mNoClearOnTransport` → DC19 `broken` only
  - `mNoClearOverBound` → DC19 `overbound` only
  - `mNoClearOnCallerCancel` → DC20 `start` and `poll`
- Each run shows Total 108. Every failure is the `IndexOfAnyExcept` probe (line 431 or 461), never the guard.
- `mutants_x295.json` hashes to `0ac76049…`, equal to the kit.
- **I re-ran `mNoClearOverBound` myself as a positive control:** DC19 `overbound` went red, and only that row.
- **Clearing paths still unpinned:**
  - Inside `ReadBoundedAsync`, none. Every end in the `finally`'s comment is now read by a cell: the copy handed out (DC19 `end`), a cancel (DC16 below the code, DC20 the caller's), transport (DC19 `broken`), over the bound (DC19 `overbound`), and an unnamed type (DC18).
  - The time-out during a read is outside this lane's frame (item vi). It goes through the same `finally` and the same `stop` cancel.
  - Outside `ReadBoundedAsync`, the clearing of the returned copy (`Reply.Clear`, `ClearWhenDone`) is pinned by no cell. That is finding F2, and it is outside 334's ask.

**Q7. The hosted run.**
- Run `47567349842` ("ci", event `push`, branch `b2691a/x295-device-code-body-read-cells`, head `659620f1…`) is completed with conclusion success.
- Its jobs, by `actions/runs/…/jobs`, are all completed / success at attempt 1: `secret-scan`, `linux`, `rules` and `windows`.
- The check-runs for the head, at 08:00, are those same four, all completed success. There is no other check-run.
- CodeQL's pull-request analysis does not exist, because there is no pull request; open pull requests: 0. It was not waited on; it is owed at the pull request.
- The seat's `s8-hosted3.out` ends with `HOSTED 659620f1…: PASS`, rc 0.

## Findings

**F1, Minor. The reason probe in DC19 `overbound` does not distinguish the over-bound refusal from a JSON refusal, so the read-above-bound refusal (`DeviceCodeSignIn.cs:414`-`:416`) is still pinned by no cell.**
- **FOUND:** the first read is 1025 bytes of `a`. If the `held > bound` check were removed, those bytes would be returned, `ReadPrompt` would fail the JSON parse, and the result would still be `AnswerInvalid`. The row's clearing probe would still pass, because the same `finally` clears the buffer.
- **The gap predates this change.** At BASE, DC02 `over-bound` and DC17 `overbound` are refused earlier, at `:386`, on their declared length (`Answers.Json` makes a `StringContent`).
- **This does not weaken what 334 asks for** (clearing on that end, which `mNoClearOverBound` proves).
- **TESTED:** my own mutant `gNoBoundCheck` deletes `:414`-`:417`. It built with 0 warnings and 0 errors, and the Entra executable gave `Total: 108, Failed: 0`. The positive control, the kit's `mNoClearOverBound` in the same harness, gave `Failed: 1` on DC19 `overbound`.
- **NOT TESTED:** the whole solution and the hosted run under the mutant.
- **HOW:** `python3 -I gmut.py` over a `git archive 659620f1` copy in scratch, then `dotnet build` of the Entra tests csproj, then the test executable (`evidence_gate_runs.txt`).
- **Suggested follow-up (owed, not this round):** make the 1025-byte first read a valid start answer padded with spaces, so that removing the bound check turns the row's `ThrowsAsync` red.

**F2, Info. The clearing of the returned copy (`Reply.Clear`, `:436`, reached from `StartAsync:80` and `WaitAsync:152`) and of an abandoned call (`ClearWhenDone`, `:317`-`:334`) is pinned by no cell.**
- 334 asks only for the working buffer, and the kit's OUTSIDE THE FRAME already names the time-out and abandoned read. This is recorded for the records lane, not counted against this lane.
- **TESTED:** my mutant `gNoReplyClear` makes `Clear()` a no-op, and the Entra run stayed green (`Total: 108, Failed: 0`).
- **NOT TESTED:** `ClearWhenDone`, which was not mutated.
- **HOW:** as F1.

**F3, Info. A2's ending, "stay in memory, not zeroed, until they are collected", implies the bytes will eventually be collected.**
- If the read that never ends stays reachable (for example, held by a live connection's pending receive), the buffer is never collected.
- The wording matches 309's I5 and the kit's frozen text, so this is not a deviation. An optional tightening for later: "until they are collected, if ever".
- **TESTED:** by reading `SendAsync:283`-`:314` and `ClearWhenDone`. **NOT TESTED:** no run (the kit notes that a cell cannot show memory that is never cleared).

**F4, Info. A1 points to "the module README's errors and Limits" for "an argument or an option out of range as an ArgumentException".**
- The README's errors section names only `Validate`'s `ArgumentOutOfRangeException`. It does not name `ArgumentNullException` (`:47`-`:48`, `:96`) or `DeviceCodeOptions`' `ArgumentException` on `resource` (DC14).
- The summary is true to the code; the README is narrower than the pointer suggests.
- **TESTED:** by reading README `:64`-`:74` and `DeviceCodeSignIn.cs:43`-`:49`, `:96`. **NOT TESTED:** the `DeviceCodeOptions` source was not read whole; its behaviour here is taken from DC14's assertions.

## What I ran
- **The gate's own Entra run.** `git --no-optional-locks archive 659620f1 | tar -x` into `fleet/state/s443/g2696/tree`, then the drive-local dotnet 10.0.404 with `DOTNET_CLI_HOME` and `TMPDIR` in scratch:
  - `restore --locked-mode -p:NuGetAudit=false` (rc 0)
  - `build -c Release --no-restore -p:NuGetAudit=false` (0 warnings, 0 errors)
  - the Entra test executable whole, 3 runs, each `Total: 108, Failed: 0` with the 5 DC19 and DC20 rows finished
  - load1 was 4.5 to 5.6 before each job
  - then 3 scratch mutants (`posctl_mNoClearOverBound`, `gNoBoundCheck`, `gNoReplyClear`); the product file was restored afterwards and compared equal (`9f1576b1…`)
- **The only project run:** `Datasec.Suite.Identity.Entra.Tests`.
- **Git and GitHub:** in the seat's clone, git read verbs only, each with `--no-optional-locks`. On GitHub, `gh api -X GET` only, against `repos/datasecau/OXPd_2/...`.
- **Not run:** the whole solution, publishes, CodeQL, anything hosted. There was no write in any project folder, and no PR, comment, Jira, mail, device or Azure action.

## Count
Blocker 0, Major 0, Minor 1 (F1), Info 3 (F2, F3, F4).

GATE B2696-X295: GO WITH FINDINGS
