# VERDICT B2640: G1 gate of X269 (lane D: the OXPd 1.x prompt page's setting line, its cells, and the scan start no-value check; kit B2636D), round 1 of 2, PR 190, NOT LANDED

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 15:13:24 AEDT, last GET 15:21:04 AEDT (`pulls/190`, `commits/main`, compare),
written 15:23 AEDT 2026-12-05. Head `920aca055c30ca9bd0c5ba6fb57458e6e9b73030` on `b2636d/x269-oxpd1-signin-setting-line-and-scan-no-value-check`
(PR 190 open, not draft, 1 commit, +219 -13, 3 files; `mergeable_state` `blocked` at 15:13:38 while checks ran, `clean` at 15:21:04);
one parent `9033a91a5600faa85b85f17944b79d5f2b859351` = `commits/main` at 15:13:38 and 15:21:04; compare ahead 1, behind 0, 3 files.
GH_CONFIG_DIR confirmed by `ls -d` only (no file in it read). Tarballs of head and base (`gh api -X GET .../tarball/<sha>`) unpacked under
`fleet/state/s415/g2640/{head,base}`; `diff -rq` lists exactly the **3 paths** of THE FILES; `diff -ruN` saved (`evidence/head.diff`,
335 lines; 219 added, 13 removed) and read whole. Read whole: this commission; the B2638 commission and VERDICT (the form); kit B2636D
(in four pages, with its Stamp S1 to S8 and FOR TUESDAY); STATUS (200 lines); ANSWER-1; PR 190 body; at head `SignInRoutes.cs:95`-`:195`,
`SuiteHostException.cs` whole, `LibraryWiring.cs:20`-`:200`, `SuiteHostOptions.cs:100`-`:140`, `ServerHost.cs:95`-`:130`, `:170`-`:200`,
`HostRig.cs:445`-`:500` (`LogCapture`), `SignInFakes.cs:425`-`:510`, `SignInCellTests.cs:1`-`:30`, `:490`-`:560` (S16),
`PanelScanStartDeviceTests.cs:55`-`:72`, `:300`-`:315`, `Oxpd1Client.cs:185`-`:205`, `PanelDevices.cs:80`-`:100`. Load before every run:
load1 3.86 to 7.99 (all under 20). No `wave1-heavy.lock.d*` folder taken or touched (one, `wave1-heavy.lock.d`, seen by `ls -d` only).

## Answers: THE G1 BRIEF (kit FOR TUESDAY)

1. **No value reaches the new line.** `LogRefusedSetting` (`SignInRoutes.cs:170`-`:193`) passes ONE argument to a constant template:
   `named`, which is either the refusal's `Setting` when it is ordinal-equal to one of six `SuiteHostOptions` key constants, or the
   constant `OtherSetting`. No exception is passed to `LogWarning` (so `LogCapture`'s `exception` slot is empty), no `.Message` is read
   (added-line scan: `.Message` 0, `LogError(` 0, `LogWarning(` 1, `LogInformation(` 2, both in N29's test lines; `evidence/addedscan.out`).
   A refusal's `Setting` can hold more than a key name (`PanelDevices.cs:90` passes `entry.Path`, a configuration path), and the closed list
   keeps such a string off the line. S26 captures at `Trace` (`SignInFakes.cs` `--Logging:LogLevel:Default=Trace`; `LogCapture` keeps every
   level, exception and scope) and finds no line holding `SYNTHETICmalformed0026` (any case); S27 `otherkey` finds no line holding the
   planted key; `mAnyKey` turns that row red. A context id: the line never reads the header.
2. **The six-key list is right and closed.** The sign-in factory resolves `EntraSignIn` -> `EntraTokenClient` -> `EntraOptions` =
   `EntraOptionsOf` (`LibraryWiring.cs:50`-`:56`), whose refusals name exactly `EntraTenantIdKey`, `EntraClientIdKey` (`GuidOf`, `:184`),
   `HostNameKey` (`:136`), `EntraAuthorityKey` (`:142`, `:154`, `:169`), and through `CloudOf`/`GraphDefaultScopeOf` -> `GraphOptionsOf`,
   `GraphCloudKey` (`:116`) and `GraphBaseAddressKey` (`:91`, `:101`). Every other `new SuiteHostException` in `src/` (the TLS keys, the
   spool root, the panel device paths, the two build-time keys of `ServerHost.cs`) names a key that is not on the sign-in's path or none;
   each would print `another setting`. The list is a `private static readonly string[]` of constants: closed.
3. **The catch still takes only the host's refusal.** `IsMissingSetting` is unchanged (any `SuiteHostException` in the chain). S27's six rows
   green in the seat's runs and my 3 runs; `mCatchWide` reds `other`/`wrappedother` at the status assertion (`mt-mCatchWide.log:103`,
   `:113`: Expected `InternalServerError`, Actual `OK`), `mTopOnly` reds `wrappedmissing` (`:125`: Expected `OK`, Actual
   `InternalServerError`), each after the `starts == 1` control passed (the failing line is the status assertion, stack `:947`/`:957`).
   But see m1: "the host's refusal" here is ANY refusal, of any key or kind, not only a sign-in setting's, which the new summaries narrow.
4. **The writer's swallowing catch changes no answer, and its catch is load-bearing (measured, I1).** My probe (`evidence/G1ProbeX269.cs`,
   scratch build of the head) registers a `ThrowingProvider` through the composition rig's landed `Also` seam (no rig change) beside a
   planted flow that throws the refusal of `Suite:HostName`. Premise control: a Warning through the host's factory throws
   `AggregateException` with the provider in, nothing without it. Result 3 of 3 runs: `throwing=True premise=AggregateException status=200`,
   the prompt page byte-equal; `throwing=False` the same 200. Mutant (scratch only): `catch (Exception)` -> `catch (ArgumentException)`:
   the `throwing=True` row reads `InternalServerError` (`evidence/probe_mutSwallow.out`), so without the catch a throwing logger would turn
   the prompt page into the host's 500. Its written reason (`:191`-`:192`, "nothing is written and the answer is not changed") is sound,
   with one correction: with several providers the framework's logger writes to every provider BEFORE it throws (my probe's `LogCapture`
   still held the one line, `categoryLines=1`), so "nothing is written" is true only of the throwing provider. Info, not a fix item.
5. **S26's last-argument-wins control is real.** It reads the host's own `IConfiguration[key]` (the same configuration
   `SuiteHostOptions.Read(builder.Configuration)` reads at build) and must equal the planted value; my negative control P02 (the rig
   without `extra`) reads a value that is not the planted one and answers `302` with 0 lines of the category, so both the configuration
   read and S26's `200` discriminate. `mNoLine` reds both S26 rows at `Assert.Single` (the line is the only difference left).
6. **N29's red is the planted value's.** Each row first writes a line of no value through the same logger and asserts the check green,
   then plants the row's value and requires `ThrowsAny<XunitException>`; `mBasicForgotten` reds `basic` at `:171` (the `ThrowsAny`,
   `Assert.ThrowsAny() Failure: No exception was thrown`), not at the control call. `plain`, `secret`, `uicontext` have no mutant but the
   same green-before control.
7. **The encoded admin form is the one on the wire.** Product: `Oxpd1Client.cs:186` builds
   `Convert.ToBase64String(Encoding.UTF8.GetBytes(user + ":" + password))` and sends it as `AuthenticationHeaderValue("Basic", basic)`
   (`:200`); the cells' device compares `"Basic " + Convert.ToBase64String(Encoding.UTF8.GetBytes("admin:" + admin))` ordinal (`:307`,
   `:348`) and N26 asserts user `admin` and `PasswordHeld` for every request. `Forbidden`'s second entry is that base64 exactly.
8. **S16 holds** (green in the seat's 3 Server.Tests runs, 2 whole-solution runs, the hosted run, and my 3 class runs). It is the happy path
   and never fires the new line (I4); S26 is the cell that holds a planted setting value and the line together.
9. **Hosted run and CodeQL:** see CHECKS.

## Answers: the commission's questions

1. **THE FILES' AFTER hashes hold from the head tarball, 3 of 3** (`6825d0ef...a072`, `717a67a0...8f56`, `26af2bbb...5e75`); BASE 3 of 3
   (`478211e7`, `403b19e0`, `1795bc4a`); the HELD pair equal at base and head (`e1bff1fa`, `83d23cff`); line counts 447, 968, 412 = kit
   (`evidence/hashes.out`). Expected diff sha256 `31363f22...cff3` = THE TOOLS. `evidence/diffcmp.out`: difflib's +/- lines equal the expected
   diff IN ORDER in 3 of 3 files, multiset 3 of 3 (232 lines = 219 + 13); BSD `diff -u` in order 0 of 3; git (the seat's) 1 of 3: the
   placement is the diff program's. **Nothing else in DEVIATION 3 matters:** the blobs are byte-equal to the frozen AFTER, so the order of
   identical lines in a rendering cannot change content; ANSWER-1's ruling is right. Its one visible effect: the PR body's hunk ranges (from
   GitHub's compare) are git's placement (e.g. `+31 new lines 164-194` where difflib would say 162-192); the totals are the same.
2. **The runs are the seat's own, on this change, inside 14:32:36 to 15:02.** `ls -lT` of `<lane>/logs`: `s1-toolsha` 14:33:29 .. `s1-*`
   14:38:37, `s3-apply` 14:39:32, `s3-build` 14:39:38, five `s3-cb-*` 14:40:04 to 14:40:34 with `s3-compilepass.out` 14:40:34, `s4-*` to
   14:47:57, `mb-`/`mt-` 14:48:29 to 14:55:59, `s5-mutants.out` 14:55:59, `s5-*` 14:57:26, `s6-diffcompare*` 14:58:06 to 14:58:13, `s6-*`,
   `s7-*` to 15:01:57; only `s8-hosted3.out` and `hosted` later (15:10:33, after the push, as expected). `gate.log`'s lock lines run in the
   same order and times (14:33:59 to 15:01:42), every heavy job `lock taken` through the runner. Each `mt-` log names the clone
   `b2636d-x269/clone` 14 to 23 times and `d2636d` 0 times; totals `546`, Failed 2/1/9/1/1; the red cells carry the NEW names (S13's new
   name, S26, S27, N29), which exist only after this group. The `s3-cb-` and `mb-` build logs differ in project order (separate builds).
   The five `applied` after-hashes in `s5-mutants.out` and `s3-compilepass.out` equal my own application of the json's five rows to the
   head's files, each OLD-count 1 (`evidence/mutant_hashes.out`). The drafter ran no build, test or mutant (kit header): no prototype log exists.
3. **DEVIATION 5 does not matter.** A `dotnet test --help` prints help; it builds, restores and runs nothing, takes no slot, and every heavy
   job of the lane is in `gate.log` through `heavy.py`. It left no log, so it is the seat's word only (NOT verifiable here). Process, I3.
4. **The catch's reason is sound (answer 4 above, measured); no value of a setting reaches a log line through any path in the diff.**
   Paths: (a) the new line: closed list, no exception, no message (answer 1); (b) the refusal rows: the exception is caught, so the
   framework never sees it; (c) S27's `other`/`wrappedother`: the framework's `ExceptionHandlerMiddleware` logs the WHOLE exception
   (message and stack) at Error (MEASURED: `s4-servertests.log:102`-`:115`, 3 lines holding `SYNTHETIC planted failure 0027`), unchanged by
   this diff (the catch's filter is unchanged, the handler is `ServerHost.cs:178`-`:185`); it carries a value only if an exception of the
   start does, and the start's refusals carry the key only (`SuiteHostException.cs:34`-`:36`, `:54`-`:56`; the wiring re-throws library
   `ArgumentException`s as key-only refusals, `LibraryWiring.cs:98`-`:102`, `:148`-`:155`, `:166`-`:170`; a malformed host name is refused at
   build, `SuiteHostOptions.cs:128`-`:134`). (d) Scopes: the line opens none. Info I2.
5. **The 185-character subject fits the repository.** Main's last 40 subjects (`evidence/main_subjects.txt`): min 86, median 263.5, max 345;
   34 over 120, 31 at 185 or more; the `OXPd 1.x` prefix is used three times there (`agent route:` x2, `agents:`); `sign-in:` is new but in
   the same form. ASCII, ids 0 (control `_B2636_ _X269_` 3), `oxpd2` 0; message one subject and one `Co-Authored-By` line; author =
   committer `kamil.kreiser@datasec.com.au`. PR title = subject (185). Its claim "other start exceptions stay the host 500" carries m1's
   narrowing only loosely (a refusal of another key is not an "other exception" in the subject's sense).

**PR 190 body against the diff and STATUS.** Hunk block: 3 files, +219 -13, per-file +57 -6, +46 -6, +116 -1: true (compare; my `diff`).
"MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal ... FR09 to FR11 not red in any row": true (`s5-mutants.out`, `mt-` logs). "CHECKS: 9 of 9 PASS":
true by the STATUS (`s7-checks.out` not re-run). "HOSTED ...: PASS ... Every total ... equals the PREDICTIONS": true (job logs read by me,
push run). "Fixed: owed 313 server part (line, 500 cell, S13 name), owed 321": true of the diff. The body carries `_B2636_`/`_X269_`
(control text) and `OXPD2-94` (I5).

## CHECKS

**CHECKS: 12 of 12 success at Sat 5 Dec 2026 15:20:02 AEDT** (`commits/920aca05.../check-runs`, `evidence/checks2.json`): push run
`47476463846` (linux, windows, rules, secret-scan; success, attempt 1); pull_request run `47477414765` (same four; success; linux done 04:17:13Z,
windows 04:19:40Z); dynamic CodeQL `47477411141` Analyze (actions), (python), (csharp) success (csharp 04:16:20Z); `CodeQL`
(github-advanced-security) success "No new alerts in code changed by this pull request". At 15:15:03 (`evidence/checks1.json`) that `CodeQL`
check read `completed neutral` "1 configuration not found" while Analyze (csharp), linux and windows were `in_progress` (I6). Code-scanning
analyses for `refs/pull/190/head`: csharp (04:16:11Z), python, actions, `results_count` 0 each, commit `920aca05`; open alerts on the PR ref 0.
Job logs (`--allow-escape-sequences`, ANSI stripped, `evidence/joblogs.out`): linux push and PR `total: 5005` x2, `skipped: 4`, `failed: 0`,
`GUARD: clean (48 files)`, `(46 files; edition oxpd1)`; windows push and PR `total: 5005` x2, `skipped: 21`, `failed: 0`, `GUARD: clean (49
files)`, `(47 files; edition oxpd1)`; rules push and PR `Ran 161 tests`, `UNIT-TEST FLOOR: ran 161, floor 161`, `RULES: clean (1125 files)`;
secret-scan push and PR `no leaks found` x3. `CELL-WATCH` 0 and `[FAIL]` 0 in all eight logs. 5005 = 4993 + 12 (S2).

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `SignInRoutes.cs:24`-`:28` (class summary) and `:93`-`:96` (the start's summary), both new text | They say a host that refuses one of its Microsoft SIGN-IN settings draws the prompt page and writes a line naming "that setting's key", and that ANY OTHER exception of the start is the host's 500 / "not caught here". The code catches EVERY `SuiteHostException` in the chain (`IsMissingSetting`, `:151`-`:162`, unchanged), whatever its key or kind (TLS kinds with no key, a panel device path), draws the prompt page and writes `another setting`. S27 `otherkey` pins exactly that (200, prompt page, `another setting`). So a refusal of a non-sign-in setting is "another exception" by the summaries' words but is not the 500. Behaviour is the kit's D2/B1 and correct; the summaries are narrower than the code. | Not a fix-round item (frozen, no behaviour at fault). Next text change of the file: "the host's refusal of a setting (any key; a sign-in key is named, any other is `another setting`)". Records carry it with D6's README sentences. |
| I1 | Info | `LogRefusedSetting` `:189`-`:192`; kit OUTSIDE THE FRAME (i) and THE MUTANTS "No mutant for: the writer's swallowing catch (no cell can make the host's logger throw without a rig change)" | Measured: the composition rig's landed `Also` seam takes a throwing `ILoggerProvider`; premise control fires (`AggregateException`); head 200 prompt page 3 of 3; `catch (ArgumentException)` mutant turns it to 500. The kit's "without a rig change" is not so. The comment's "nothing is written" holds for the throwing provider only: the other providers already wrote the line. | A cell (and a mutant row) can be added in a later round with no rig change; `evidence/G1ProbeX269.cs` P01 is the shape. |
| I2 | Info | `ServerHost.cs:178`-`:185` with S27 `other`/`wrappedother` | The framework's handler logs the whole exception at Error (MEASURED, 3 lines with the planted message in `s4-servertests.log`). Pre-existing, unchanged, kit OUTSIDE THE FRAME (iii). The class summary's widened "no value of ... a setting reaches ... a log line" rests on every start exception being key-only, true of every path I read, not proven for every library exception. | Records only. |
| I3 | Info | STATUS DEVIATIONS 3 and 5 | Confirmed harmless: AFTER hashes 3 of 3, HELD 2 of 2 from the tarball; difflib order 3 of 3. The help print is process only, NOT verifiable from any log. | No action. |
| I4 | Info | S16 | Holds, but it is the happy path and never fires the new line; S26 is the cell that holds value and line together. | No action. |
| I5 | Info | PR 190 body | Carries `_B2636_`/`_X269_` (as control text), `seat`, `owed`, `OXPD2-94`. If the squash takes the body as its message, those enter repository history; the commit message itself is clean. | Pick the squash message (subject + `Co-Authored-By`) at landing. |
| I6 | Info | CodeQL check-run | `neutral` "1 configuration not found" at 15:15:03 while the csharp analysis ran; `success` at 15:20:02. Transient. | No action. |

Counts: Blocker 0, Major 0, Minor 1, Info 6.

## FOUND / TESTED / HOW

- **FOUND:** one commit on `9033a91a`, three `M` paths, each byte-equal to THE FILES' AFTER, the HELD pair unchanged; one Warning line from a
  closed list, no value, no exception; the six keys are exactly the sign-in factory's refusals; the catch's filter is unchanged and S27 pins
  500 for non-refusals; the swallow is load-bearing and sound (measured); S26's control and N29's control are real; the encoded admin form is
  the product's own; the seat's compile pass, green runs and 5 mutants ran on these bytes inside its window; 12 of 12 checks and CodeQL
  success, 0 alerts. One summary pair narrower than the code (m1).
- **TESTED:** my scratch build of the head's Server.Tests (restore `--locked-mode`, `-p:NuGetAudit=false`, rc 0; build `0 Error(s)`,
  `TreatWarningsAsErrors=false` for my probe file only, its one analyzer warning in the probe) with one probe class: `SignInCellTests`,
  `PanelScanStartDeviceTests` and the probe, `Total: 78, Failed: 0`, 3 of 3 runs; one scratch mutant (the swallow narrowed) 1 red; mutant
  after-hashes recomputed; diff comparisons; added-line scans; GETs `pulls/190` (twice), the commit, `commits/main` (twice), compare, 40 main
  subjects, check-runs (twice), eight job logs, code-scanning analyses and alerts.
- **NOT TESTED:** the whole Server.Tests and whole solution (the seat's and the hosted runs read instead); the seat's five mutants not re-run
  (logs and hashes read); `s7-checks.out`, gitleaks and `words.py` not re-run (STATUS and hosted secret-scan read); the `dotnet test --help`
  call (no trace); a real device or tenant; whether Microsoft's container ever wraps a factory exception (the seat's `mTopOnly` by-product
  says not in this host).
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR; `diff -rq`/`diff -ruN`, `shasum -a 256`, `sed -n`, `ls -lT`, `/usr/bin/grep -c` with
  controls (`b2636d-x269/clone` hits beside `d2636d` 0; ids control 3; mutant control: planted-line differs True); `python3 -I -B` over
  my copies; the drive-local dotnet 10.0.404 only in `fleet/state/s415/g2640/work/` with `TMPDIR`, `DOTNET_CLI_HOME`, `DOTNET_ROOT` there,
  after `LC_ALL=C uptime` (load1 3.86 to 7.99); no lock folder taken or touched. The lane folder and the project read only; nothing written
  in any project; no GitHub, Jira, mail or board write; nothing deleted. Evidence in `evidence/` with `SHA256SUMS`.

GATE B2640-X269: GO WITH FINDINGS @ 920aca0
