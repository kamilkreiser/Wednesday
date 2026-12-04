# VERDICT B2615: G1 gate of X259 (OXPd Jobs: owed 278's reconcile redesign at fake level, owed 318's README line; kit B2613B), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 06:04:08 AEDT, last GET 06:09:19 AEDT, written about 06:12 AEDT 2026-12-05.
Head `6bd73afb8d2c07b5e4e4a9883fb7ab1454f5b9dc` on `b2613b/x259-jobs-reconcile-278-and-readme-318` (pull request 182, open, not
draft, `mergeable` true; `mergeable_state` `unstable` at 06:06:44 while the PR run's windows leg ran, `clean` at 06:09:19). One parent
`d34e499c380b67df1906aa4cae70f14553761281` = `commits/main` at 06:06:44; `compare main...6bd73afb`: ahead 1, behind 0, 3 files.
GH_CONFIG_DIR confirmed by `ls -d` only (no file in it read). Tarballs of head and of `d34e499c` unpacked under
`fleet/state/s397/d2615/{head,main}`; `diff -rq main head` lists exactly the three paths; `diff -ru` (`d2615/head.diff`, 480 lines,
213 added lines) read whole. sha256 at main = the kit's BASE column (`783cf413`, `2cc959e1`, `f5df2e71`); at head = the kit's AFTER
column (`6af8b65c`, `f0e027ca`, `462327fe`): 6 of 6 equal.

## Answers

1. **No: the redesign cannot print twice where BASE printed once.** `PrintJobSender.cs` at head:
   - A found job is never sent again: `:250`ff `if (found is not null) return found;` unchanged from BASE.
   - A refused find still ends the call: the first find, the wait and the second find all sit inside one `try` (`:236`-`:244`)
     whose `catch (JobServiceException)` (`:245`) throws the send's own reason; nothing is sent.
   - The second send happens only if BOTH finds return null (`:238`-`:242`). The predicate is a superset of BASE's: `IsFrontOf`
     (`:272`) is true for `listed == name` (a send name is 14 + n characters, so the `>= 13` floor holds). So for the same printer
     answers, every BASE "found" stays "found" and BASE's "not found" gets a second chance. A broader match can only raise more
     two-match refusals (`:359`), which end the call with no send.
   - `MaxSends` stays 2 (`:30`); the loop and the `send >= MaxSends` throw are unchanged.
   - After the second send, BASE looked for name2 only; head looks for name1 and name2. Head therefore returns job1 or refuses where
     BASE returned job2 or failed. Neither path sends again.
   - Outside the code: the name now starts with `#`. Whether a device treats a leading `#` differently is UNMEASURED (README `:157`
     "whether a given printer model accepts the Print-Job as built is UNMEASURED" covers it).
2. **Yes, 13 characters is enough and never too loose by source.** `IsFrontOf` = `listed.Length >= 1 + 12 && name.StartsWith(listed,
   Ordinal)`. A listed name of 13 or more characters that is a front part of one of this call's names holds `#` and the whole
   12-hex token (48 random bits, `RandomNumberGenerator.GetBytes(6)`, `:266`).
   - Another call's name `#<other token> job-0001` is not a front part. PR05 pins this (held `#0123456789ab job-0001`).
   - A name with the same first 13 characters means the same token: a 48-bit collision, never by design.
   - Anything shorter, `#` above all, is refused (PR05 held `#`, PR13 `short` 12). `mFrontAnyLength` is red on exactly those.
   - Two sends of one call never cross-match: their tokens differ.
3. **Yes, the wait runs only before a second send, on the sender's clock, and it cannot hang.**
   - Guard `send < MaxSends` (`:239`), so it runs on send 1 only. Send 2's catch has one find and no wait: PR14's 5 reads = 2 + 2 + 1.
   - `Task.Delay(_pollInterval, _time, cancellationToken)` (`:241`) is the tracker's pattern (`:467`). `_time` is the injected
     `TimeProvider` (`:58`). `mWaitOnSystemClock` is red on all 6 Settle cells.
   - `_pollInterval` is checked by `IsTimeBound` (`> 0`, `<= MaxTimeBound` = `uint.MaxValue - 1` ms, `ScanReceiver.cs:327`-`:329`), so
     the wait is bounded.
   - Cancellation passes by source: the caller's token goes into `Task.Delay`, and the only catch around it is for
     `JobServiceException`, so `OperationCanceledException` leaves the method with nothing sent (README `:21`-`:22`: OCE leaves "when
     the caller's own token is cancelled"). No cell covers this (kit OUTSIDE THE FRAME (iv)). **UNMEASURED by run**; a cell would
     settle it: cancel the token after `WaitForTimerWithinAsync`, then assert OCE, `PrintJobCalls` 1 and `GetJobsCalls` 2 (I2).
4. **Yes, the public `FindJobAsync` keeps its exact rule.** The validation is unchanged. `FindJobAsync` calls `FindAsync` with
   `string.Equals(listed, jobName, Ordinal)`, and `Match` keeps its refusals and its two-match refusal (`:359`).
   - PR15 pins this: `... and more` gives null, the exact name gives 101.
   - PR11's 7 rows still look for `job-0001` by exact name.
   - `mPublicFindFrontPart` is red on PR11 (7 rows) and PR15 (`mt-mPublicFindFrontPart.log`: `Total: 186 ... Failed: 8`).
5. **Not every README sentence says only what the code does: two Minors (m1, m2). The device behaviour is named UNMEASURED.**
   - True at source:
     - part 3 (`:16`-`:17`);
     - the name form and its 255-octet check (`:106`-`:110`; `1 + 12 + 1 + bytes > 255`, `:206`-`:207`; PR07 `longest` 241 + 14 = 255);
     - "nothing is sent before a find has looked for the jobs of every send of the call" (`:112`-`:113`);
     - the match rule with 13 characters (`:118`-`:120`) and `FindJobAsync` exact (`:121`);
     - the wait after one `PollInterval` on the library's clock, before a sure "not found" (`:123`-`:126`);
     - one find with no wait after the second send (`:128`-`:129`, first clause);
     - the Limits bullet (`:165`-`:172`), including its admission that "a first job listed only after the second send was made can
       be the result of the last find while the second job prints too".
   - The XML summary (`:188`-`:199` of head, diff lines 59-67) agrees with the code and with the README, except for the two items
     below, which it does not repeat.
   - **m1** README `:129` "(when both are listed the find refuses)" says more than the code does. See Findings.
   - **m2** README `:5` "the Limits below name what it does not" (frozen D1 text). The Limits name only `SendReconciledAsync` and
     `Sweep` (`:176`), but the host also does not call `TrackAsync` or `FindJobAsync`. This is the B2609 m1 class: a sentence and
     its sibling disagree. See Findings.
   - UNMEASURED is stated: `:165` "its cells on a fake printer only"; `:170`-`:172` "How HP's devices list, shorten and keep jobs is
     UNMEASURED". Capping is named as a cause (`:168`) but not repeated in the UNMEASURED clause (I3).
6. **Yes: all 8 red sets are as the kit predicted, and reading them on 4701fd49 is sound for the head.**
   - `s5-mutants.out`: 8 of 8 `MATCH`, every red list equal to the kit's FULL set, and 8 of 8 `undone equal True`.
   - Failed-row counts by `mt-` log: 8 / 8 / 2 / 2 / 2 / 2 / 2 / 8. These are the rows the kit traced (for example
     mNoSecondRead = PR02 x2, PR05, PR08, PR12, PR13 `short`, PR14 x2).
   - The `mt-` logs show the mutant was in the tested dll:
     - mTokenAtEnd lists sent names `job-0001 #21ad3a24a4b5`;
     - mPublicFindFrontPart returns job 101 for PR15 `... and more`;
     - mExactNameOnly times out PR13 `token`/`front`;
     - mLastSendOnly and mTwoMatchesTakeFirst show `Assert.Throws() Failure: No exception was thrown` on PR14 `both` and PR04
       `twomatch`;
     - each run reports `Total: 186`.
   - Compile pass (`s4-compile-pass.out`): 8 builds with `0 Warning(s)`/`0 Error(s)`, each undone `equal True`.
   - RP-A (`s4-rpa-jobs.log`): `Total: 186, Failed: 10`, exactly the predicted set. PR13 `token`/`front` show `Expected: 101
     Actual: 102`; the rest hit the guard. PR15 and every landed cell are green.
   - **Rebase soundness:** 4701fd49 was never pushed, and `GET commits/4701fd49` returns 422 "No commit found". So the bytes were
     compared by git read verbs in the lane clone (read-only):
     - `rev-parse 4701fd49:<path>` = `rev-parse 6bd73afb:<path>` for all three (blobs `86fa01b4`, `c28f5a5a`, `6c92124e`);
     - `git show 4701fd49:<path> | shasum` = the AFTER sha256 for all three;
     - `GET contents/<path>?ref=6bd73afb` returns the same three blob ids.
     - 4701fd49's parent is `4842d543`. `diff --name-status 4842d543 d34e499c` lists 11 paths, 0 matching
       `Jobs|UniversalPrint|Panel/Panel|ScanRoutes|.props|.slnx|global.json` (all under PR 181's Panel app folders and their tests),
       so the Jobs test executable's inputs are unchanged.
     - Post-rebase runs are green: `s8r-jobs.log` `Total: 186, Failed: 0`; `s8r-solution.log` `total: 4948`, `failed: 0`.
     - Sound (I6 records that this was done by clone and not by GET).
7. **Both runs on the head are green.**
   - Hosted run: push run `47402171874`, attempt 1, linux/windows/rules/secret-scan `completed success`. Its numbers from
     `s8-hosted3.out` and `logs/hosted/`: `total: 4948` x2 per leg, skipped 4/21, failed 0, guards 48/49, `Ran 159`, floor 159,
     `RULES: clean (1122 files)`, CELL-WATCH 0/0, last line `HOSTED 6bd73afb...: PASS`.
   - PR run `47403909849` (pull_request, attempt 1): linux log `total: 4948` x2, `failed: 0`, `skipped: 4`, `GUARD: clean (48 files)`,
     `(46 files; edition oxpd1)`. Windows log `total: 4948` x2, `failed: 0`, `skipped: 21`, `GUARD: clean (49 files)`,
     `(47 files; edition oxpd1)`. CELL-WATCH 0 in both.
   - CodeQL: dynamic run `47403907214` Analyze (python, csharp, actions) success, and `CodeQL` (github-advanced-security) success,
     "No new alerts in code changed by this pull request".

**PR 182 title and body against the diff:**
- Title "OXPd print jobs: reconcile redesign on the fake printer, README opening line" is true.
- Body:
  - token at the front: true (`:266`);
  - "a front part of 13 or more characters matches": true, though it leaves out "of one of this call's send names" (I1);
  - second read after one poll interval before any second send: true;
  - last find looks for both sends: true;
  - device behaviour not measured, no item claimed closed: true;
  - head 6bd73afb, one parent d34e499c, 3 files: true (`pulls/182` changed_files 3, +213 -60);
  - "Hosted run on the head: PASS": true.
- The body does not mention the README's reconcile, part-3 and Limits edits. That is an omission, not a false claim (I1).
- Commit message (GET, 352 bytes, 0 above 0x7F): it claims nothing the diff does not do. 0 B-number/seat/person/`oxpd2`/`owed`/`gate`
  hits over the message and the 213 added lines (pattern control `X259 B2613` fires 1). Author and committer
  `kamil.kreiser@datasec.com.au`. No token handling in any added line.

## CHECKS

`commits/6bd73afb.../check-runs` by GET at 06:09:19 AEDT: 12 rows, all `completed success`.
- Push run 47402171874 (suite 128187360888): linux, windows, rules, secret-scan.
- PR run 47403909849 (suite 128192067430): linux, windows, rules, secret-scan.
- PR dynamic CodeQL 47403907214 (suite 128192060665): Analyze (python), (csharp), (actions).
- `CodeQL` (suite 128192418599): success.

`pulls/182` `mergeable_state` `clean`.
**CHECKS: 12 of 12 success at Sat 5 Dec 2026 06:09:19 AEDT.**

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `src/Datasec.Suite.Jobs/README.md:129` | "(a first job listed late is the result; when both are listed the find refuses)". The code refuses two matches only within ONE Get-Jobs answer (`Match`, `PrintJobSender.cs:357`-`:359`). `FindAsync` reads `not-completed` first and returns at the first list holding a match (`:34`, `:177`-`:181`). With job1 completed (state 7-9, completed list) and job2 still pending, the find returns job2 and never reads the completed list: the call succeeds while two jobs printed. BASE gave the same outcome here (its last find looked for name2 alone), so this is not a new double print. The Limits `:169`-`:170` names a related case. But the sentence says more than the code does. PR14 `both` holds both jobs in state 3 (one list), so no cell contradicts the README. | Owed: in the next change of the Jobs README, say "when both are listed in the same list the find refuses; one in each list gives the not-completed one". Not a fix round. |
| m2 | Minor | `src/Datasec.Suite.Jobs/README.md:5` (frozen D1) against `:174`-`:176` | ":5" says the Limits "name what it [the host] does not" use. Limits `:176` names only `SendReconciledAsync` and `Sweep`. Under head `src/`, outside `Datasec.Suite.Jobs/`, `TrackAsync` and `FindJobAsync` have 0 hits; the control hits `PanelPrinter.cs:62` `SendAsync` and `PanelRoutes.cs:674` `WipeSession`. So the Limits do not name two parts the host does not use. Same class as gate B2609's m1 (a sentence and its sibling disagree). Line 5's list of what the host uses is true (it also calls `OpenScan`/`CloseScan`/`WipeJob`, `PanelRoutes.cs:762`-`:765`, which "the scan receiver" and the spool cover loosely). | Owed with m1: either line 5 drops "the Limits below name what it does not", or `:176` adds `TrackAsync` and `FindJobAsync`. Kit text, so Tuesday's records lane decides. |
| I1 | Info | PR 182 body | "a front part of 13 or more characters matches" leaves out "of one of this call's send names". The commit subject says the same. The README edits beyond line 5 go unmentioned. Elliptical, not false. | No action. |
| I2 | Info | `PrintJobSender.cs:241` | Cancellation during the wait: OCE leaves and nothing is sent, by source and by general knowledge of `Task.Delay(TimeSpan, TimeProvider, CancellationToken)`. No cell; UNMEASURED by run (kit OUTSIDE THE FRAME (iv)). The wait is outside the 30-minute send bound, so a call can take one `PollInterval` longer. The interval is bounded by `IsTimeBound`. | No action; a cell could pin it later. |
| I3 | Info | README `:170`-`:172` | The UNMEASURED clause names "list, shorten and keep", where the kit's D2 said "list, shorten, keep and cap" (capping is named as a cause at `:168`). "The prefix is 14 characters that the device shows at the front of the job's name" is a device-display claim inherited from BASE's suffix sentence; it is itself unmeasured. "(5 seconds)" at `:126` is the default `PollInterval` (configurable), the same convention as `:101`. | No action. |
| I4 | Info | `PrintReconcileTests.cs:158` | Landed cell name `PR07_a_name_the_suffix_would_push_past_255_octets...` now covers a prefix. The kit's HOLDS keep landed cells unchanged. Text only. | No action. |
| I5 | Info | README `:11` | The one README line over 118 characters is unchanged since BASE (awk over head: 1 line, line 11). | No action. |
| I6 | Info | mutants / RP-A / compile pass on 4701fd49 | Not GET-verifiable: the commit was never pushed (422). The file-identity proof was done in the lane clone by `rev-parse` and `git show` (read only), with GET `contents` confirming the head's blob ids. Answer 6 gives the evidence. | Recorded. |
| I7 | Info | STATUS DEVIATIONS | A stray `(cd /dev/null 2>/dev/null)` in a Step-0 refuse check (the seat's own record). The compile pass's 1-second builds rest on a dll mtime that is stated in STATUS only. The `mt-` logs independently prove that each mutant reached the tested dll. | Recorded. |

Counts: Blocker 0, Major 0, Minor 2, Info 7.

## FOUND / TESTED / HOW

- **FOUND:**
  - One three-path `M` commit on `d34e499c`, byte-equal to the kit's AFTER column.
  - The redesign never sends where BASE would not: a superset predicate, an extra read only before send 2, and a refused find
    still ending the call.
  - The 13-character floor is the mark plus the whole 48-bit token.
  - The wait runs on send 1 only, on the injected clock, bounded, and cancellable by source.
  - `FindJobAsync` is exact.
  - The mutants, RP-A and compile pass are real and apply to the head's bytes.
  - Hosted and PR checks are 12 of 12 green, CodeQL with no new alerts.
  - Two README sentences say more than the code (m1, m2).
- **TESTED (read-only):**
  - The commission; commission B2603's Limits; the B2599 VERDICT for the form; kit B2613B whole (244 lines, two pages); STATUS whole.
  - `head.diff` whole; head `PrintJobSender.cs:1`-`:80` (grep), `:125`-`:262`, `:295`-`:371`; head README `:1`-`:30`, `:150`-`:180`;
    head `PrintReconcileTests.cs:49`-`:52`, `:150`-`:180`, `:252`-`:282`, `:353`-`:361`; `PrintJobTypes.cs:28`-`:32`;
    `ScanReceiver.cs:327`-`:329`; `PanelRoutes.cs:760`-`:766`.
  - Host call sites by grep over head `src/`.
  - Lane logs: `s5-mutants.out`, `s4-compile-pass.out`, `s4-cb-mNoSecondRead.log`, `mb-mTokenAtEnd.log`, all eight `mt-` logs
    (FAIL/guard lines), `s4-rpa-jobs.log`, `s5-jobs.log`, `s8r-jobs.log`, `s8r-solution.{log,out}`, `s6-solution.out`,
    `s6-unittest.log`, `s6-rules.log`, `s8-hosted3.out`, CELL-WATCH over `hosted/job-{linux,windows}.log`.
  - GETs: tarballs, `commits/4701fd49` (422), `commits/6bd73afb`, `contents` x3 at head, `pulls/182`, `pulls/182/files`,
    `commits/main`, `compare`, check-runs (twice), `actions/runs?head_sha`, the PR run's jobs and its linux and windows job logs.
- **NOT TESTED:**
  - No build, test or mutant run of my own (no dotnet, per the commission), so cancellation during the wait stays UNMEASURED by run.
  - The publishes and guards beyond STATUS and the hosted/PR logs.
  - The rules and secret-scan job logs of the PR run (conclusions only).
  - CodeQL beyond its check-runs.
  - Any device behaviour.
- **HOW:**
  - `gh api -X GET` under OXPd's GH_CONFIG_DIR.
  - `diff -rq`/`diff -ru`, `sed -n`, `/usr/bin/grep -i` with controls, `shasum -a 256`, `awk`; `python3 -I` over my copies only (byte
    scan).
  - `git -C <lane clone> --no-optional-locks` `rev-parse`/`show`/`log`/`diff`/`status` (read verbs).
  - Nothing written in any project; no credential file opened.

GATE B2615-X259: GO WITH FINDINGS
