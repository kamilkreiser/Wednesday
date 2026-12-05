# VERDICT B2688: G1 gate of OXPd_2 pull request 206 (seat X290, kit B2684A, lane OXM), round 1 of 2

Reviewer: read-only Opus gate. First `date` about 06:34 AEDT 2026-12-06; GETs at 06:36:36 AEDT.
Head `68fd3ea6a7716c39bce363008c0a7e5ab844ea07` on `b2684a/x290-mailflow-reconcile-guard-275`, one parent `cdd365488c9830c0f87d676967a0e047b38e6d12`. 6 files, +268 -83.
Verify folder: did not exist before this gate (created empty by me). Scratch: `fleet/state/s440/g2688/`.

## Sources read
1. Diff `cdd36548..68fd3ea6` from the clone (643 lines, read whole with Read). Checked against `gh api -X GET .../compare/cdd36548...68fd3ea6`: `ahead 1, behind 0`, 6 files. For each file the ordered `+`/`-` lines of GitHub's patch equal the clone's: 6 of 6 (4/4, 114/114, 20/20, 48/48, 22/22, 143/143). Only hunk headers differ. **They agree.**
2. At head, read whole with Read: MailComposer.cs (377 lines), MailDraft.cs, MailComposeException.cs, README.md, ComposeFakes.cs, ReconcileTests.cs. Also the Mailflow csproj, `MailflowRoutes.cs:249-260` and `MailSendReconciled.cs` (unchanged).
3. The seat's STATUS, whole (216 lines). Last line `READY B2684A-X290: 68fd3ea6...`.
4. The kit, whole (lines 1-170, then 171-224). BACKLOG 275, 373 and 374 (controls 274 and 372 found). Gate B2682 VERDICT M-1 (lines 100-129).
5. The evidence logs: `s5-mutants.out` whole, `mt-*.log` FAIL lines, the tail of `s8-hosted3.out`.

## Main
`commits/main` = `cdd365488c...` and `compare/cdd36548...main` = `identical 0 0`. **Main has not moved.** X292 and X294 have not landed, so nothing touches a path this change relies on.

## Tests I ran (load1 3.1 < 7)
- Tree from `git --no-optional-locks archive 68fd3ea6`, unpacked into scratch.
- Built `tests/Datasec.Suite.Mailflow.Tests` with OXPd's `.tools/dotnet` (10.0.404), `-c Release -p:NuGetAudit=false`, `DOTNET_CLI_HOME` in scratch: 0 warnings, 0 errors.
- Ran the executable `-noColor` with `DOTNET_ROOT` set to OXPd's `.tools/dotnet`. Total 168, Failed 0.
- Then three mutants of my own, on the scratch copy only, each restored afterwards (`cmp` equal; rebuilt and re-run: 168/0). Output is in `evidence_gate_mutants.txt` in this folder.

## Answers to the questions

**Q1 (any send without the age check AND a second read?): No.**
- `SendSettledAsync(` occurs 3 times, both at head and at base (control): its definition and 2 calls. The calls are `:120` (SendAsync, a fresh reference) and `:171` (the reconcile).
- `:171` is reached only by falling through, in this order:
  1. `TryTakeReconcile` (`:148`);
  2. the first `ReadDraftAsync` returning null, meaning `isDraft` true (`:153`);
  3. `GetElapsedTime(UnknownSince) < MinimumReconcileAge` being false (`:159`);
  4. the second `ReadDraftAsync` returning null (`:165`).
- `ReconcileSendAsync` itself has no try/catch, so every exception or cancellation in either read leaves the method before `:171`:
  - a Graph failure is re-armed and thrown as SendOutcomeUnknown;
  - a body that is not a JSON object with a boolean `isDraft` is re-armed and thrown;
  - a cancellation (OCE) is re-armed and rethrown;
  - a 404 returns DraftGone; `isDraft` false returns SentBefore.
- Concurrency: `TryTakeReconcile` is an `Interlocked.Exchange`, so a second concurrent reconcile is DraftSpent.

**Q2 (time kept on re-arm, restamped on a new unknown send; clock):**
- **Kept on re-arm:** `MarkUnknown()` writes only `_reconcile`. R13 and R16 pin this; my mutants turning either re-arm into a restamp went red (below).
- **Restamped on a new unknown send:** `MarkUnknownSend(_time.GetTimestamp())` at `:363` and `:370`. This is correct in the code but **pinned by no cell** (finding m-1).
- **Injected clock only:** the age is read only through `_time` (`GetElapsedTime`, `GetTimestamp`). The internal constructor can be reached only from `Datasec.Suite.Mailflow.Tests` (the csproj's only InternalsVisibleTo). The host builds each composer with the public constructor, which uses `TimeProvider.System` (`MailflowRoutes.cs:252`).
- **Clock going backwards:** elapsed time is negative, which is less than 5 minutes, so nothing is sent (fails safe; DERIVED, no cell).
- **Initial zero:** cannot be reached. `_reconcile` is first set only by `MarkUnknownSend` (`:363`, `:370`). Every `MarkUnknown` call (`:161`, `:197`, `:202`, `:208`) follows a successful `TryTakeReconcile`. Census: `MarkUnknown(Send)?\(` gives exactly these lines in src, plus test `R06:278`, where the null argument is refused before any read.

**Q3 (cells are probes; mutants; untested clause):**
- Every failing assertion is a probe, not a time-out. Read in `mt-*.log`:
  - mNoAge: R13 `IsType ... Actual null`.
  - mNoSecondRead: R14 `Expected SentBefore, Actual SentNow`, and the read-count tuples.
  - The FAIL counts are 1, 17 and 17, as STATUS says, and `s5-mutants.out` ends `3 of 3 MATCH, 3 of 3 undone equal`.
- R15 kills a `<=` boundary. R13 (minus 1 s) kills a missing age check.
- My own mutants:

| My mutant | What it changes | Result |
|---|---|---|
| mYoungRestamps | the young re-arm restamps | R13 red |
| mReadRestamps | a read failure restamps | R16 x3, R12(4), R04 x2 red |
| mKeepFirstStamp | `MarkUnknownSend` keeps the first stamp | **survives (168 / 0)**, see m-1 |

**Q4 (wording):**
- R3 holds. The positive control is the same pattern at `cdd36548`: `once for each unknown send` at `MailComposer.cs:113` and `keeps no time`/`reads ONCE` at `README.md:149` both hit there. At head they hit nothing in src.
- The five minutes is called "a choice, not a measure" (MailComposer.cs:36, README:158-159), and the window is called UNMEASURED.
- README:157 says the guard "narrows it and does not close it". No over-claim found.
- No text in the diff or the PR body names who decided anything. The 2026-11-29 ruling is not cited as the guard's authority (grep `owner|ruling|ruled|decid|Kam|No duplicates` over the diff: 0 hits; control: `reconcile` gives 178).
- Census "no project under src calls ReconcileSendAsync": `grep -rn -i --include=*.cs ReconcileSendAsync src` outside `src/Datasec.Suite.Mailflow/` gives **0**. Positive control: the same grep gives 9 Mailflow lines, and `composer.SendAsync` is found at `MailflowRoutes.cs:253`. **The sentence is true.**
- Leftovers: see I-1.

**Q5 (surface):**
- New members: `MinimumReconcileAge`, the second constructor, `UnknownSince`, `MarkUnknownSend` and `ReadDraftAsync`. All are `internal` or `private`. No public or protected member was added.
- The public constructor has the same signature. It now chains to the internal one with `TimeProvider.System`. For its one caller (`MailflowRoutes.cs:252`, `SendAsync` only), behaviour is unchanged: `SendAsync` never reads the clock except to stamp an unknown send.

**Q6 (checks by GET, 06:36:36 AEDT):**
- Push run 47559405202 (`ci`, push, attempt 1): `completed success`. Jobs linux, windows, rules and secret-scan each `completed success`.
- Check-runs on the head: 12.
  - success: rules, secret-scan, Analyze (actions), Analyze (python), and the push pair's linux, windows, rules and secret-scan;
  - **in_progress:** linux, windows (the pull-request run) and **Analyze (csharp)**;
  - **CodeQL `completed neutral`**, titled "1 configuration not found" (`/language:csharp` from main's default setup, not yet uploaded for this ref).
- I did not wait. Tuesday must see Analyze (csharp), linux and windows finish before landing.

## FINDINGS

### m-1 (Minor): the restamp of the age on a reconcile's own unknown send is pinned by no cell
- **FOUND:**
  - The kit's D3 and the README (lines 111-112, "the age then counts from that send") rely on `SendSettledAsync` restamping (`MailComposer.cs:363`, `:370`). The code is correct.
  - If that restamp were lost, a reconcile after the reconcile's own unknown send would pass the age check at once, because the age would count from the first send. That reopens the duplicate window the guard exists to narrow.
  - R10 and R11 advance the clock by the full minimum age before EACH reconcile, so they pass whether or not the restamp happens.
- **TESTED:**
  - Mutant mKeepFirstStamp in scratch: `MailDraft.cs` `MarkUnknownSend` writes the stamp only when `_unknownSince == 0`. Built 0/0; ran 168, **Failed 0**.
  - Controls: mYoungRestamps (R13 red) and mReadRestamps (6 red) show the same harness kills the neighbouring clauses.
  - NOT TESTED: a hosted run of any of my mutants.
- **HOW:** a python replace of exactly one line; `dotnet build` of the test csproj; the executable `-noColor`; then restore, `cmp` equal, and re-run 168/0. Output in `evidence_gate_mutants.txt`.
- **Suggested fix (a later lane, not required to land):** an R10-shaped row that, after the second unknown send, advances by less than the minimum age and asserts SendOutcomeUnknown with nothing sent.

### I-1 (Info): two leftover "once / the read" phrasings, both true
- `MailSendReconciled.cs:12` (unchanged file): SentNow is "The read found the message still a draft". Now two reads find it.
- Cell name `R05_..._reconciles_once` (unchanged): it means once to a definite end.
- Neither caps the code. Not a "ONE reconcile per unknown send" sentence.
- **TESTED/HOW:** `grep -rn -i -E "reconcil[a-z]* (once|one)|once for each|reads? ONCE|..."` over MF and MT at head, with the same grep at base as the positive control. NOT TESTED: nothing more.

### I-2 (Info): the stamp is taken when the failure is caught, not when the request starts
- `GetTimestamp()` is called in the catch, after the layer's own waits and time-out. The age therefore counts from a slightly later moment than "the send". This errs toward waiting longer, which is safe.
- **TESTED/HOW:** read `:337-:372`. NOT TESTED: no cell measures this.

### I-3 (Info): a clock going backwards fails safe, but no cell shows it
- `GetElapsedTime` turns negative, which is less than 5 minutes, so nothing is sent. `StepClock` only moves forward.
- **HOW:** DERIVED from `TimeProvider.GetElapsedTime(long)` (GENERAL KNOWLEDGE: `(GetTimestamp() - start) * TicksPerSecond / TimestampFrequency`). NOT TESTED by a run.

### I-4 (Info): CodeQL is not finished on the head
- Analyze (csharp) and the pull-request linux and windows jobs were `in_progress`, and CodeQL `neutral` ("1 configuration not found"), at 06:36:36.
- **HOW:** `gh api -X GET .../commits/68fd3ea6.../check-runs`. NOT TESTED: the final conclusion (not waited for).

## Summary
- Behaviour: the guard is correct on every path (Q1). There is no public surface (Q5). The texts are truthful and the census is true (Q4).
- Gate B2682's M-1 is resolved: none of the four OLD phrasings remains, and the README now says one unknown send may take more than one reconcile.
- Diff and compare agree; main has not moved.
- Counts: Blocker 0, Major 0, Minor 1, Info 4.

GATE B2688-X290: GO WITH FINDINGS
