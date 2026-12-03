# G1 gate B2554: OXPd X223 (device-code sign-in minors, kit B2544F1), round 1 of 2

Reviewer: read-only Opus 5.5 gate (Tuesday commission B2554). First `date` Thu 3 Dec 2026 18:55:49 AEDT; last before writing 19:34:59 AEDT.
Head `b2544f1/x223-devicecode-minors` = `6246b77fc163a484f955375e56db42d66d304705` (GET `git/ref`), one parent `b7757fefec99a78423ee62bb3ff69f1870e3676a`.

## How I worked (instruments)
- Git READ verbs only on the seat's clone (`--no-optional-locks`: `show`, `diff`, `log`, `ls-tree`, `grep`, `cat-file`). The shared checkout `2_Project_Files` does not hold the head (cat-file failed), so the seat's clone was the object source; object ids are content hashes, so the content read is the head's.
- GitHub: `gh api -X GET` only, under OXPd's own GH_CONFIG_DIR (refs, compare, pulls, runs, jobs, job logs).
- My own scratch clone (`git clone --no-hardlinks` of the seat clone, then checkout of the head SHA) in my session scratchpad. There I ran a targeted restore (`--locked-mode`, `CI=true`, `-p:NuGetAudit=false`) and a build of the Entra test project only, then the Entra test executable with `-class` and `-method` selectors, plus one whole run of that single test executable. I took no heavy lock and made no whole-solution run.
- A scratch-only probe cell (`GateProbe.cs` in my scratch clone, never committed or pushed) for the two cancel sources that DC16 does not cover. I ran it at the head and at BASE's `DeviceCodeSignIn.cs`.

## Head, base, merge cleanliness, owned paths
- FOUND: at 18:56 the compare `main...6246b77f` gave `ahead_by 1, behind_by 0`, with exactly 4 files, all `modified`. While I worked, **main moved to `0b61c05f39b5637c308fe3be595a8782257e22ce`**: PR 160 (X224) landed with one parent `b7757fe`. Its 8 files are under `src/Datasec.Suite.Panel/Apps/UniversalPrint/`, `src/Datasec.Suite.UniversalPrint/Ipp/` and their tests, and 0 of them match `Identity.Entra` (GET compare b7757fe...0b61c05). The compare now reads `diverged, ahead 1, behind 1`, merge base `b7757fe`. The two sides share no path, so the squash merges cleanly. This is DERIVED from path disjointness; I did not run a git-level merge against 0b61c05 (NOT tested).
- New main's own push run 47062431657 (attempt 1, success; jobs rules, windows, linux and secret-scan all success). I read its logs: linux `total: 4668` x2, `failed: 0`, `skipped: 4`; windows `total: 4668` x2, `failed: 0`, `skipped: 21`; `GUARD: clean` 40/38 and 41/39; `UNIT-TEST FLOOR: ran 149, floor 149`; `RULES: clean (1081 files)`. So the solution total after landing is PREDICTED at 4668 + 4 = 4672. That figure has not been run.
- Owned paths: `git diff --name-status --no-renames b7757fe 6246b77f` gives exactly the kit's 4 rows, all `M`: DeviceCodeSignIn.cs, DeviceCode/README.md, DeviceCodeFakes.cs and DeviceCodeTests.cs. No csproj, lock, build/ or .github/ path is touched. Each head blob's sha256 equals THE DECISIONS' PREDICTED column (4d41ace8, 961254ee, a135968c, 9a6ca59e), and each b7757fe blob equals the BASE column. The test file's diff removes 0 lines, so DC01 to DC15 are byte-equal.
- Commit: author and committer are both `kamil.kreiser@datasec.com.au` (the repo identity); the subject is 269 characters and starts `OXPd sign-in:`; the body is the Co-Authored-By line. Over 122 non-empty added lines plus the message: seat ids and B-numbers 0 (controls `_B2544_` 1 and `_X223_` 1); 40- to 64-hex literals 0 (control 1); `Thread.Sleep`, `Task.Delay`, `Console.Write` and `"""` 0 (control fires).

## THE G1 BRIEF
1. **Can any end of a body read leave the buffer uncleared?** FOUND (source read of `DeviceCodeSignIn.cs:383-428` at head): the ends are success (`:425-426`, copied then zeroed), over the bound on read (`:421`), over the bound by declared length (`:386-388`, no buffer made), transport failure (`:407-410`) and now cancel (`:412-417`). All five clear the buffer. An exception of any OTHER type escapes uncleared: see **F3** (landed code, Info).
2. **Does the cancel leave with the same exception and reason as at BASE?** Yes for all three sources.
   - FOUND: the new catch is `catch (OperationCanceledException) { ZeroMemory(buffer); throw; }`. It rethrows the same object, so `SendAsync`'s catches at `:292-309` decide the reason exactly as at BASE.
   - TESTED, below-the-code source: DC16 is green at head (5 repeats of 4 of 4 in my clone) and red at BASE's source in my clone on the every-byte-0 clause only, which matches the seat's `s4-red-proof.log:5-12`.
   - TESTED, caller's cancel and request time-out (my probe, n=200 each, a body whose second read waits on its token):
     - head: caller's cancel left as `OperationCanceledException` 200/200; time-out left as `TimedOut` 200/200.
     - BASE: the same, 200/200 and 200/200.
     - **Is the buffer cleared before the exception leaves?** For the below-the-code source, always: the read's own failure is what carries the exception out (DC16). For the caller's cancel, zero at the throw 114/200 at head and zero within 1 s 200/200. For the time-out, zero at the throw 81/200 and zero within 1 s 200/200. At BASE all four of those counts are 0/200. See **F2**.
3. **Does any README sentence or source summary still claim more than the byte copy is cleared?** One does: `DeviceCodePrompt.cs:7-8`. See **F1**. Everything else at head is true or qualified:
   - README `:53-54` names the byte copy and points to Limits.
   - README `:61-62` ("every body buffer ... also when a cancel or the time-out ends a read") is true eventually, per item 2, within the five ends of F3.
   - The new Limits bullet `:94-96` names the two strings: `d.GetString()` at `:178` (check) and `:216` (copy). It also names the never-waited prompt (`prompt.Clear()` only at `:158`, in `WaitAsync`'s finally).
   - The `WaitAsync` summary `:89-90` says "bytes".
   - `DeviceCodePrompt.cs:41` and `:50` say "bytes".
   - README `:13-14` ("never leaves the module") makes no clearing claim; it was kept per D2.
   - Instrument: `git grep -n -i` for `clear` (19 hits) and `device[ -]?code` (control: 99 matching lines across 10 files). README `byte copy` 4 lines, `two strings` 1, lines over 117 characters outside tables 0 (control: table lines over 117 = 2).
   - Other READMEs naming the device code (Entra `:39` and `:116`, Panel `:84`, SignIn `:104`) make no clearing claim. Entra `:116` is I4, owned by the records lane and outside this frame.
4. **Is DC17 decided by the refusal's catch alone?** Yes.
   - FOUND: the seat's `mt-mRefusalBodyFailureEscapes.log` shows all 3 rows red on the `Refused` clause (`:363` start; `:371` poll), with the read's own reason escaping: TransportFailed, TransportFailed, AnswerInvalid.
   - By reading: start 400 is `Refused` by `StartAsync:71-73` only once the catch at `:375-378` turns the failure into a reply. Poll 400 with `[]` gives `ErrorWordOf` null, which gives `Refused` (`:148`). Poll 401 over the bound fails on declared length at `:386-388`, the catch turns that into `[]`, which gives `Refused`.
   - TESTED: DC17's 3 rows are green at head and at BASE's source in my clone.
5. **Does the fake hold real time, a socket or a value that is not synthetic?** No.
   - FOUND: `ScriptedBody` and its `Body` stream complete synchronously (`ValueTask.FromResult` / `FromException`), with no Delay, no socket and an undeclared length. The values are `{"device_code":"synthetic`, `{"error":` and 2000 x `a`.
   - The only real time is the landed `Guard.TenSeconds()` hang guard (EntraFakes.cs:352-359), the same one DC01 to DC15 use.
   - `Written` is a slice of the reader's own buffer. Proof: DC16 is red when the buffer is not zeroed and green when it is.
6. **Mutants.** FOUND in `s5-mutants.out`: `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal`.
   - mCancelKeepsBuffer is red only on DC16's every-byte-0 clause (`:344`).
   - mCancelAsTransport is red on the TimedOut clause (`:341`, Actual TransportFailed).
   - mRefusalBodyFailureEscapes: see item 4.
   - Each mutant is decided by its own clause; none is decided by another clause.
   - The mutants ran on the pre-rebase tree (D-4); the rebase touched 0 owned paths, so they still apply.
7. **Hosted run.** FOUND by GET: run 47060784241 at the head (event push, attempt 1, success). Jobs rules, linux, secret-scan and windows were each success at attempt 1, and there are no check runs beyond those 4.
   - linux: `total: 4655` x2, `succeeded: 4651`, `skipped: 4`, `failed: 0`, 0 W / 0 E, GUARD 40 and 38 (oxpd1).
   - windows: `total: 4655` x2, `succeeded: 4634`, `skipped: 21`, `failed: 0`, GUARD 41 and 39.
   - rules: `Ran 149 tests`, `UNIT-TEST FLOOR: ran 149, floor 149`, `RULES: clean (1081 files)`.
   - secret-scan: `PLANTED-CONTROL secret-scan: rc 1`, `no leaks found` x3, `352 commits scanned`, `NEUTRAL-SCAN ... not among them 0`.
   - CELL-WATCH lines: 0 (control: `total:` lines 3).
   - Arithmetic: 4651 (main b7757fe's run, per STATUS and the S2 stamp) + 4 = 4655, which equals the hosted figure.
   - TESTED locally in my clone: the Entra executable whole gives `Total: 99, Failed: 0`, which equals the seat's 95 + 4.

## The seat's DEVIATIONS and FOR TUESDAY
- D-1 (a stray `cd /dev/null` that failed at once): no effect on any claim. D-2 and D-3 (how the guard jobs and the python jobs were run): no effect.
- D-4 (Steps 6 and 7 ran on the pre-rebase tree): I re-measured the claims that depend on the tree at the head itself: sha256 of all 4 files, name-status, removed lines, README counts, catch/zero counts (3 and 4; BASE 2 and 3), and the id/hex/banned scans. All hold. The hosted run covers the build, tests, publish guards and rules on the rebased tree. No claim rests on the pre-rebase tree alone.
- D-5 (the seat wrote its own check program): I re-ran the checks independently above. D-6: no effect.
- The FOR TUESDAY note on `DeviceCodePrompt.cs:7-8` is correct and is F1. The `(lane X222)` docstring in the drafter's program writes nothing into the repo (my scan finds 0 ids), so I make no finding on it.

## Findings
- **F1 Minor (landed at 2fa0ba9 / PR 151; M2 not fully closed; a kit-scope gap, not the seat's):** `src/Datasec.Suite.Identity.Entra/DeviceCode/DeviceCodePrompt.cs:7-8` still says "The device code itself never leaves this module; it is cleared when the one wait on this prompt ends." Only the byte copy is cleared, the two strings are never cleared, and a prompt that is never waited on is never cleared. The kit froze `DeviceCodePrompt.cs` as unchanged, so the seat was right not to edit it. Fix in round 2: say "its byte copy is cleared ... (see the module README's Limits)". Instrument: `git grep -n -i clear` at the head.
- **F2 Info (introduced behaviour, as designed; no cell):** for the caller's cancel and the request time-out, the buffer is cleared by the abandoned read as it unwinds, NOT always before the exception reaches the caller. Measured at the throw: 114/200 (caller) and 81/200 (time-out); within 1 s: 200/200 and 200/200; at BASE: 0/200 everywhere. The reason is unchanged on both sources (200/200 at head and at BASE). The README and the code comment make no ordering claim, so both are true. The kit names this race (THE NEW CELLS; OUTSIDE THE FRAME ii). Instrument: scratch probe `GateProbe.cs`, one run each at head and at BASE.
- **F3 Info (landed at 2fa0ba9):** `DeviceCodeSignIn.cs:407` and `:412` clear the buffer only for `IOException`, `HttpRequestException`, `ObjectDisposedException` and `OperationCanceledException`. Any other exception from the content stream or the handler escapes `ReadBoundedAsync` with the bytes read so far uncleared, and it does not leave as a `DeviceCodeException`. Which types real handlers throw is GENERAL KNOWLEDGE / UNMEASURED. Q-F1-1's rejected alternative (zero in a `finally`) would have closed this. README `:61` "every body buffer" is true only of the named ends. Instrument: source read.
- **F4 Info (new text, wording):** README `:95-96` "A prompt that is never waited on keeps its byte copy until it is collected." Collection frees the array but does not zero it, so the bytes may stay in heap memory until it is reused (GENERAL KNOWLEDGE of the .NET GC, UNMEASURED). Suggested wording: "keeps its byte copy uncleared".
- **F5 Info (landing):** main moved to 0b61c05 (PR 160) after the hosted run, so the head is now behind by 1. The paths are disjoint, so the squash is clean (DERIVED). A squash pinned with `--match-head-commit 6246b77f...` needs the protection to allow a behind branch; otherwise update the branch and re-gate the new head. Post-landing total PREDICTED 4672 = 4668 + 4.

## Not tested
- **The pull request's CodeQL** (no pull request exists yet; the head's check runs hold no Analyze run).
- A git-level merge or merge-tree of the head with 0b61c05, and a hosted or local run of the combined tree.
- A local whole-solution run and the Windows leg locally (the commission does not allow them; the hosted run covers both legs at b7757fe + head).
- My own re-run of the three mutants (I read the seat's logs only).
- The `JsonDocument`'s internal buffers and the HTTP handler's own connection buffers (OUTSIDE THE FRAME iv; UNMEASURED).
- Any device, tenant, Azure or browser: none was touched.

## Verdict
No Blocker and no Major. The change does what M1, M2 and M3 asked, within the kit's frozen scope. F1 is the remainder of M2 that the kit's scope left out (owed for round 2), and F2 to F5 are Info.

GATE B2554-X223: GO WITH FINDINGS @ 6246b77
