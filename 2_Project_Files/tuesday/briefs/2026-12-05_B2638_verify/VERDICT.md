# VERDICT B2638: G1 gate of X267 (lane B: the agent frame recorder's guard and no pooled buffer; kit B2631B), round 1 of 2, PR 189, NOT LANDED

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 14:10:21 AEDT, last GET 14:17:03 AEDT (check-runs, `pulls/189`, `commits/main`),
written 14:18 AEDT 2026-12-05. Head `1eed58221b9e8a3fcd3dd77273dde66256da35f1` on `b2631b/x267-oxpd1-agent-recorder-guard-and-pool`
(PR 189 open, not draft, 1 commit, +294 -11, 4 files; `mergeable` true, `mergeable_state` `blocked` at 14:10:39 while checks ran,
`clean` at 14:17:03); one parent `06cfc211b38c8382502b0045efb6e6af872fcd1d` = `commits/main` at 14:10:39 and 14:17:03 (ahead 1, behind 0).
GH_CONFIG_DIR confirmed by `ls -d` only (no file in it read). Tarballs of head and base (`gh api -X GET .../tarball/<sha>`) unpacked under
`fleet/state/s412/g2638/{head,base}`; `diff -rq` lists exactly the **4 paths** of THE FILES; `diff -ruN` saved (`evidence/head.diff`,
434 lines; 294 added, 11 removed) and read whole. Read whole: this commission; the B2633 commission and VERDICT (the form); the B2628
VERDICT; kit B2631B with its Stamp (S1 to S8) and FOR TUESDAY (in pages, see I7); STATUS (172 lines); PR 189 body; at head
`AgentRoute.cs` (192 lines), `AgentFrameRecorder.cs` `:1`-`:215`, `AgentFrameRecorderCellTests.cs` `:1`-`:60`, `:270`-`:460`,
`:555`-`:590`; `Oxpd1AuthenticationAgent.cs` `:300`-`:335`. Load before every run: load1 1.13 to 2.80 (all under 20).

## Answers: THE G1 BRIEF (kit FOR TUESDAY)

1. **No exception of the switch read or the stream's make can leave the route.** `AgentRoute.cs:43` is the route's only recorder
   call: `using Oxpd1CaptureStream? capture = Oxpd1AgentFrameRecorder.Start(context, body);`. `Start` (`AgentFrameRecorder.cs:48`-`:58`)
   wraps `IsOn(context) ? new Oxpd1CaptureStream(body, context) : null` in `try { } catch (Exception) { return null; }` (an allocation
   failure of the 65537-byte `_kept` is an `Exception` too). `IsOn` has exactly one caller in `src/` and `tests/` besides FR09's control
   (`grep -rn 'IsOn('` over the head tree: `:42` its definition, `:52` in `Start`, cell `:300`). After the make, `Dispose`
   (`:193`-`:201`) runs `Finish` once, which catches every exception and clears in `finally` (`:61`-`:79`); `base.Dispose` is
   `Stream`'s no-op. FR09 (2 rows) green in my 3 runs; under `mStartUnguarded` / `mRouteUnguarded` the seat's `mt-` logs show both rows
   red with `SYNTHETIC services failure` / `SYNTHETIC configuration failure` leaving the route (the 500 path). `new ReadMark(...)`
   (`:38`) is the route's own and pre-existing. **Gate B2628 m1: CLOSED.**
2. **Every read or copy path of both streams' OWN code avoids the shared pool; the span read still reaches the pool one level down
   when the inner stream lacks a span override, and Kestrel's request stream lacks one (m1).** Measured (my probe, `evidence/G1Probe.cs`,
   `pool_probe_head.out`, on my scratch build of the head): a spy inner stream records every array it is handed; after each operation
   the shared pool is asked, on the same thread, for an array of that length and compared BY REFERENCE. With an inner that overrides
   `Read(Span)` and `ReadAsync(Memory)`: capture, ReadMark and the route's chain (capture over ReadMark) hand the inner **0 pooled
   arrays** for span read (4096 and 100 bytes), `ReadByte`, `ReadAtLeast`, `BeginRead`/`EndRead`, `ReadAsync(byte[])`,
   `ReadAsync(Memory)`, `CopyTo`, `CopyToAsync`; bytes equal every row. Positive control: the bare spy (base `Stream`) `CopyTo` 1 pooled;
   with the spy's span override off, its own span / span100 / ReadAtLeast / CopyTo / CopyToAsync 1 pooled each. `ReadByte` allocates a
   new 1-byte array per call (2013 distinct arrays, 0 pooled); `BeginRead` 0 pooled. **But** with an inner that does NOT override
   `Read(Span)`, the span read, span100 and `ReadAtLeast` through capture, ReadMark and the chain each give the inner **1 pooled array**:
   `ReadMark.Read(Span)` forwards to `_inner.Read(Span)` (`AgentRoute.cs:166`-`:170`), whose base rents. Reflection on the shared
   framework 10.0.15: `Microsoft.AspNetCore.Server.Kestrel.Core.Internal.Http.HttpRequestStream` (base `System.IO.Stream`) declares
   `Read(Byte[],..)`, `ReadAsync(Byte[],..)`, `ReadAsync(Memory)`, `BeginRead`/`EndRead`, `CopyToAsync` and **no `Read(Span)`**. The
   copies are safe whatever the inner is (`CopyCleared` reads by `Read(byte[])` into its own cleared array: 0 pooled with either spy).
   **Gate B2628 I1: CLOSED for the two streams' own code;** the residual is m1.
3. **FR10/FR11's probe is non-vacuous and deterministic on the synchronous rows; the async rows are non-vacuous in practice too (I1).**
   The premise control (`AssertPoolHandsBack`, cell file `:425`-`:431`) rents the row's size, writes the marker, returns it and
   asserts the next rent on this thread holds it, then leaves that array cleared; the span and copy rows have no thread switch between
   control, read and probe (`ReadWhole` completes synchronously over a `MemoryStream`). The seat's four pool mutants each red on the
   `Assert.False` probe text, 0 on the premise text. My extra mutant (both `CopyToAsync` overrides renamed, `evidence/mutCopyToAsync.diff`):
   FR10 `copyasync` and FR11 `copyasync` red on the probe line (`:325`, `:346`), 3 of 3 runs, premise text 0; head 32 of 32 green, 3 of 3.
4. **FR07 holds:** no field added (my scan: 0 added field or static field declarations; `_inner`, `_context`, `_kept`, `_count`,
   `_finished` unchanged at `:90`-`:94`); FR07 green in my runs.
5. **No added line writes, keeps or relays a value.** Over the 294 added lines: `Log*(`, `BeginScope`, `Console.Write`, `File.Write`,
   `StreamWriter`, `Thread.Sleep`, `Task.Delay` 0 (control `Task.Delay(1)` fires); token words only `CancellationToken`/`IChangeToken`
   and one README mention of an `Authorization` line (pre-existing text, reflowed). `CopyCleared(Async)` write only to the caller's
   destination and zero their own buffer in `finally`. No new log line, field, static or sink.
6. **README with the switch on and off.** `:135`-`:136` ("no log line while its frame recorder is off"): true. The new item `:137`-`:145`:
   off unless exactly `on`; one line per HTTPS request at `Information` in category `...Oxpd1.AgentFrame`; a switch that cannot be read is
   off and the answer is the same (FR09): true. "No read of the route's body stream or of the recorder's, by any of a stream's read or
   copy methods, leaves a request byte in a buffer of the shared array pool" (`:142`-`:144`): **not true by construction for the span
   read on the real host (m1).** Settings row `:386`: true. Limits `:607`-`:610`: true. **Gate B2628 I5: CLOSED.**
7. **Hosted run and checks:** see CHECKS.

## Answers: the commission's questions

1. **THE FILES' AFTER hashes hold from the head tarball, 4 of 4** (`cfa433ed...0124271`, `354c2d98...caad8596`, `d72ae3b3...a5bf261`,
   `ad342d46...4ab4d5`); BASE 4 of 4 (`e412f5ac`, `1e911f7c`, `dfff7eae`, `1a1de773`); line counts 192, 484, 632, 638 = kit. The four head
   files are `cmp`-equal to the drafter's `s406/d2631b/after/` (which differs from head only in PR 188's three files). Expected diff
   sha256 `760cb1c1...2d482` = THE TOOLS. `evidence/diffcmp.out`: difflib's diff of base -> head equals the expected +/- lines IN ORDER
   in 4 of 4 files; multiset equal 4 of 4 (294 / 11); BSD `diff -ruN` equals in order in 2 of 4 (a different two from git's: the slide
   depends on the diff program). Nothing else in DEVIATION 3 matters: the blobs are byte-equal to the frozen AFTER, so the order of
   identical lines in a rendering cannot change content; the only visible effect is that `pr_body_facts.py`'s hunk ranges (GitHub compare)
   differ from the drafter's hunks, and the PR body takes its ranges from compare (I3).
2. **The runs are the seat's own, on this change, inside 13:26:22 to 13:54:54.** `ls -lT` of the lane's logs: `s1-clone` 13:28:10 ..
   `s3-group-build` 13:32:08, six `s3-cp-*` 13:32:44 to 13:33:00, `s4-servertests` 13:34:35, `s4-solution` 13:35:43, `mb-`/`mt-` 13:37:53
   to 13:48:27, `s5-mutants.out` 13:48:27, `s6-*` to 13:54:08, `s7-*` to 13:54:36; only `s8-hosted3.out` and `hosted` later (14:02:15,
   after the push, as expected). `gate.log` heavy-lock lines in the same order and times. Each `mt-` log holds the clone path
   `b2631b-x267/clone` 14 times and `d2631b` 0 times; totals `534` with Failed 2/2/1/1/1/1. The drafter ran no build, test or mutant
   (kit header), so there is no prototype log to copy. The six `applied` after-hashes in `s5-mutants.out` and `s3-compile-pass.out` equal
   my own application of the json rows to the head's files (`evidence/mutant_hashes.out`, each OLD-count 1), so the mutants ran on these
   exact AFTER bytes. Wall times (base build 11 s, group build 5 s, compile-pass builds 2 to 3 s, Server.Tests 47 s) match my own
   scratch timings (restore + build 7 s; FR class 1.5 s).
3. **What the pool probe proves:** for each row, after a read of the stream on this thread, the array the shared pool's thread-local
   slot hands back for that row's size holds no copy of the planted id; the control proves that slot would hold a returned array.
   Combined with the mutants, it proves each override is what keeps the base `Stream` path (rent, read, return uncleared) from running.
   **What it does not prove:** (a) any other size bucket (the span row checks 4096 only; a 100-byte span would rent from the 128 bucket;
   my span100 row covers that path by reference); (b) another thread's slot or the per-core stacks (a rent on another thread would pass
   the probe; in the sync rows none happens, measured `sameThread=True` in all 72 probe rows); (c) the inner stream's own use of the
   pool: both cells use a `MemoryStream`, which overrides `Read(Span)`, so the case of m1 (an inner without a span override, i.e.
   Kestrel's) is invisible to FR10/FR11; (d) pool trimming between read and probe would give a false green (GENERAL KNOWLEDGE; not
   observed); (e) Kestrel's own transport buffers (I6). The `copyasync` rows: see answer 3 above (non-vacuous in 3 of 3).
4. **The 247-character subject fits the repository.** Main's last 40 subjects (`evidence/main_subjects.txt`): min 86, median 263.5,
   max 345; 34 over 120, 25 at 247 or more; one earlier `OXPd 1.x agent route:` subject (237). ASCII, 0 ids (control `_B2631_ _X267_`
   2), 0 `oxpd2`, 0 seat/person words; message 304 bytes, one `Co-Authored-By` line; author = committer, `@datasec.com.au`. Its claim
   "no span read ... of the body leaves request bytes in the shared array pool" carries m1's overstatement. PR title (101 characters)
   differs from the subject (I4).

**PR 189 body against the diff.** BLUF "can no longer change the route's answer (a failure there means the recorder is off)": true.
"no span read or copy of the request body, through either the recorder's stream or the route's own body stream, leaves request bytes in
the shared array pool": true of the copies; the span read holds only because Kestrel's span read goes through its synchronous read,
which the host leaves disallowed (m1). "526 at base, 534 after (+8)", "whole solution 4993 total, 0 failed, 4 skipped": true (STATUS
logs). "Six mutants, each red only in its named cell ... each undone byte-equal": true. "Push run 47470285796 ... total 4993, failed 0;
... Ran 161, floor 161, rules clean 1125 files; release guard clean 48/49 (oxpd1 46/47)": true (job logs read by me). Diff block:
4 files, +294 -11, per-file counts true.

## CHECKS

**CHECKS: 12 of 12 success at Sat 5 Dec 2026 14:17:03 AEDT** (`commits/1eed5822.../check-runs`, `evidence/checks2.json`): push run
`47470285796` (linux, windows, rules, secret-scan; event push, attempt 1, success); pull_request run `47471647701` (same four; at 14:15:22
`windows` was `in_progress`, done 03:16:52Z); dynamic CodeQL `47471646608` Analyze (actions), (python), (csharp) success; `CodeQL`
(github-advanced-security) success "No new alerts in code changed by this pull request". Code-scanning analyses for `refs/pull/189/head`:
csharp (03:14:49Z), python, actions, `results_count` 0 each (control: main's csharp analysis `results_count` 2); open alerts on the PR ref
0. Job logs (`--allow-escape-sequences`, ANSI stripped): linux push and PR `total: 4993` x2, `skipped: 4`, `failed: 0`, `GUARD: clean
(48 files)`, `(46 files; edition oxpd1)`; windows push and PR `total: 4993` x2, `skipped: 21`, `failed: 0`, `GUARD: clean (49 files)`,
`(47 files; edition oxpd1)`; rules push and PR `Ran 161 tests`, `UNIT-TEST FLOOR: ran 161, floor 161`, `RULES: clean (1125 files)`.
`CELL-WATCH` 0 and `[FAIL]` 0 in all six read logs (control: `GUARD: clean` 2 per .NET log).

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `AgentRoute.cs:166`-`:170` (`ReadMark.Read(Span)` forwards to `_inner.Read(Span)`); claims at `README.md:142`-`:144`, `AgentRoute.cs:115`-`:116`, `AgentFrameRecorder.cs:85`-`:86`, commit subject, PR title and BLUF | Kestrel's `HttpRequestStream` declares no `Read(Span)` (reflection, 10.0.15); with any inner lacking that override, a span read / `ReadAtLeast` / `ReadExactly` through ReadMark, the capture or the route's chain hands the inner a pooled array (`pool_probe_head.out`: 1 pooled each; 0 with an inner that overrides; bare positive control 1). On the real host it holds only because Kestrel's sync read refuses (default `AllowSynchronousIO` false, GENERAL KNOWLEDGE; the head sets it nowhere: `AllowSynchronousIO` 0 hits in `src/`+`tests/`, control `ConfigureKestrel` 1) and the landed endpoint reads only by `ReadAsync(Memory)` (`Oxpd1AuthenticationAgent.cs:315`), which Kestrel overrides. FR10/FR11 cannot see it (`MemoryStream` inner). Not exploitable today; the sentence "No read ... by any of a stream's read or copy methods" is stronger than the code. | Not a fix-round item for this PR (theoretical, frozen lines). Next lane on the route: make `ReadMark.Read(Span)` read through `_inner.Read(byte[])` via its own cleared array (as `CopyCleared` does) with an FR11 row over an inner without a span override, or say "the streams' own code" in the README. Records carry this. |
| I1 | Info | THE MUTANTS "No mutant for: the `CopyToAsync` overrides" | Both async overrides renamed: FR10 and FR11 `copyasync` red on the probe, 3 of 3 runs; premise text 0 (`run_mutCopyToAsync_*.log`). Over a `MemoryStream` the async copy completes synchronously, so the rows are deterministic here. | Two mutant rows may be added in a later round. |
| I2 | Info | FR10/FR11 scope | What the probe does not prove: other buckets, other threads, the inner's pool use (m1), pool trim (commission answer 3). | Records only. |
| I3 | Info | STATUS DEVIATIONS 3 | Confirmed harmless: AFTER hashes 4 of 4 from the tarball; difflib order 4 of 4; git and BSD diff slide identical lines in different files. | No action. |
| I4 | Info | PR title vs commit subject | Title 101 chars ("recorder failure cannot change the answer; no pooled buffer keeps request bytes"), subject 247; which one the squash keeps is Tuesday's. Both carry m1's wording. | Pick at the squash. |
| I5 | Info | `Start` `:54`-`:57` | A switch set `on` whose read throws is silently off: no line, no sign to the operator. By design (B2628 m1's disposition; README `:141`, Settings `:386` say so). | No action. |
| I6 | Info | README `:144`-`:145` | Kestrel's own transport buffers (its memory pool, not `ArrayPool<byte>.Shared`) hold the request bytes and are not cleared; the README names the XML reader's and the endpoint's buffers only (GENERAL KNOWLEDGE, UNMEASURED here). | Name with OUTSIDE THE FRAME (ii) in the next device kit. |
| I7 | Info | this gate's process | One Bash read of the kit (41.9 KB) was saved by the harness under `/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude/projects/.../tool-results/`; I did NOT open it and read the kit in pages from its own path. No credential file opened. The seat's DEVIATIONS 2 (`cd /` once, one stderr to `/dev/null`) are process only. | Recorded. |

Counts: Blocker 0, Major 0, Minor 1, Info 7.

## FOUND / TESTED / HOW

- **FOUND:** one commit on `06cfc211`, four `M` paths, each byte-equal to THE FILES' AFTER; the switch read and the make are inside
  `Start`'s catch-all and the route calls only `Start` (B2628 m1 closed); both streams override span read, `CopyTo` and `CopyToAsync`
  and route the copies through a cleared buffer of their own (B2628 I1 closed for their code, residual m1 through the inner's span read);
  README names the switch in four places and is true but for the pool sentence (B2628 I5 closed, m1); FR07 holds; no value written;
  the seat's compile pass, green runs and 6 mutants ran on these bytes in its window; 12 of 12 checks and CodeQL success.
- **TESTED:** my scratch build of the head's Server.Tests (restore `--locked-mode`, `-p:NuGetAudit=false`, `0 Warning(s)`, `0 Error(s)`;
  `TreatWarningsAsErrors=false` for my probe file only) with one extra probe class: 33 of 33 green (the FR class + probe); FR class
  32 of 32 green 3 of 3 runs; one extra mutant tree (both `CopyToAsync` renamed) 2 red 3 of 3; reflection on Kestrel's request stream;
  mutant hashes recomputed; diff comparisons; added-line and message scans; GETs `pulls/189` (twice), `commits/main` (twice), the commit,
  40 main subjects, check-runs (twice), two runs, six job logs, code-scanning analyses and alerts.
- **NOT TESTED:** the whole Server.Tests and whole solution (the seat's and the hosted runs read instead); the seat's six mutants not
  re-run (logs and hashes read); a real Kestrel request with a span read (the sync-IO refusal is GENERAL KNOWLEDGE); pool trimming;
  Kestrel's transport buffers; gitleaks and `words.py` (seat's logs and hosted secret-scan read).
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR; `diff -rq`/`diff -ruN`, `cmp`, `shasum -a 256`, `sed -n`, `cat -n`, `ls -lT`,
  `/usr/bin/grep` with positive controls; `python3 -I -B` over my copies; the drive-local dotnet 10.0.404 only in
  `fleet/state/s412/g2638/work/` with `TMPDIR`, `DOTNET_CLI_HOME` there, after `LC_ALL=C uptime` (load1 under 3 each time); no lock
  folder taken or touched. The lane folder and the project read only; nothing written in any project; no GitHub, Jira, mail or board
  write; nothing deleted. Evidence in `evidence/` with `SHA256SUMS`.

GATE B2638-X267: GO WITH FINDINGS @ 1eed582
