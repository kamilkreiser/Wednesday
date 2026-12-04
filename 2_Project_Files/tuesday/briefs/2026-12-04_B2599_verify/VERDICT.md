# VERDICT B2599: G2 gate of X248 (OXPd 1.x agents: owed 269 whole, owed 270's second note; kit B2596), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 23:39:02 AEDT, last GET 23:46:00 AEDT, written 23:46 AEDT 2026-12-04.
Head `d7d725b74703373c101b9940dca0cb22c121ecb9` on `b2596/x248-oxpd1-agents-census-and-readmes` (pull request 174, open,
`mergeable` true, `mergeable_state` `blocked` at 23:43:01 while its PR checks ran, `clean` at 23:46:00); one parent `7186810acd41378b76d5e49ef1ce51fb418265a4`
= `commits/main` at 23:41:42; `compare main...d7d725b7`: ahead 1, behind 0, 4 files. GH_CONFIG_DIR confirmed by `ls -d` only
(no file in it read). Tarballs of head and of `7186810a` unpacked under `fleet/state/s389/d2599/{head,main}`; `diff -rq main head`
lists exactly the four paths; `diff -ru` (`d2599/head.diff`, 77 lines; 16 added, 12 removed) is the diff read below. Each of
the four files read whole at head.

## Answers

1. **Yes, K13's census counts what it says.** At head `CallbackCredentialTests.cs:381`-`:386`:
   `typeof(IOxpd1HashComparer).Assembly.GetTypes().Where(type => type != typeof(IOxpd1HashComparer) && typeof(IOxpd1HashComparer).IsAssignableFrom(type))`,
   then `Assert.Equal(typeof(FixedTimeOxpd1HashComparer), Assert.Single(implementers))`.
   - The assembly is the Agents library's (the interface is declared at `Oxpd1CallbackCredentials.cs:8`). The fake
     `CountingComparer` (`AT/Callbacks/CallbackFakes.cs:52`, `internal sealed class CountingComparer : IOxpd1HashComparer`) is
     declared in the test project, so it is outside `GetTypes()` of that assembly: not counted.
   - The interface itself is excluded by `type != typeof(IOxpd1HashComparer)` (`:384`).
   - A nested implementer: nothing filters on `IsNested`/`DeclaringType`; `Assembly.GetTypes()` returns nested and non-public
     types (GENERAL KNOWLEDGE, not measured here: no dotnet). The only measured shape is the mutant's top-level class
     (`mt-mSecondComparer.log`: `Collection: [typeof(...Callbacks.SpanOxpd1HashComparer), typeof(...Callbacks.FixedTimeOxpd1HashComparer)]`).
   - Whole head tree: `IOxpd1HashComparer` occurs at `Oxpd1CallbackCredentials.cs:8`, `:14`, `:46`, `:55`, `CallbackFakes.cs:52`
     and K13 only. So today exactly one implementer exists, and K13 is green by source and by the lane's runs.
   - **S4 (a) another assembly:** true. The interface is `internal`; the Agents csproj `:3` grants `InternalsVisibleTo` only to
     `Datasec.Suite.Adapters.Oxpd1.Agents.Tests`; no `.cs` file under `src/` declares an `InternalsVisibleTo` attribute (`grep -l -i`
     over `src/` lists csproj files only, 26, the Agents csproj among them as the control).
   - **S4 (b) abstract or open generic:** true that none exists. Under `AG`: `abstract` 0 lines (control `sealed` 20); generic
     type declarations `(class|record|struct) Name<` 0 of 30 type declarations. What `IsAssignableFrom` answers for an open
     generic is UNMEASURED, as S4 says. An abstract implementer, a struct implementer, or an interface that extends
     `IOxpd1HashComparer` would be counted (GENERAL KNOWLEDGE): K13 goes red (fail-closed), it does not escape.
   - **S4 (c) a comparison that implements no type:** outside the frame, as stated. But see m1: K07 bounds calls THROUGH the
     comparer, not a comparison that bypasses it.
   - **Does the kit's OUTSIDE THE FRAME name each?** The body's list (i)-(vi) names (c) as (v) only; (a) and (b) are named
     in Stamp S4 and in STATUS `:124`, not in the kit's own OUTSIDE THE FRAME (I1).
2. **Yes, each README line is true at source.**
   - **Client sentence** (`CL/README.md:189`-`:193`), its four claims:
     (i) seven reads call `FrameHoldsText` (defined `Oxpd1Soap.cs:144`): `Oxpd1Soap.cs:168` (ReadAnswer), `:224` (ReadEmptyAnswer),
     `:260` (ReadTextAnswer), `Oxpd1Scan.cs:595`, `Oxpd1Session.cs:195`, `Oxpd1Writer.cs:681`, `:759`. Every SOAP read in `CL` goes
     through one of them: `Oxpd1Client.cs:249` -> `ReadAnswer` (`:263`), `:293` -> `ReadEmptyAnswer` (`:299`), `:325` -> the caller's
     reader, which is `Context.Read` (`Oxpd1Context.cs:368`: `ReadTextAnswer` at `:372` for the reserve, the empty response for the other five), `Echo.Read` (`Oxpd1Echo.cs:233`/ReadEmptyAnswer),
     `Scan.Read` (`Oxpd1Scan.cs:572`, `:595`), `Session.Read` (`:195`), Writer `:681`/`:759`; and `Oxpd1Echo.cs:218` -> `:224`.
     (ii) `CallbackMessage` reads through `ReadTextAnswer` (`Oxpd1Echo.cs:224`) and returns `null` unless `Answered` (`:225`).
     (iii) `Oxpd1Client.cs:72`-`:73` "The tree is checked to be well-formed XML and returned masked"; code `:249`-`:260`: parse,
     then for the null row mask and return, no envelope read (I4 on the word "only").
     (iv) `grep -r -l -i FrameHoldsText` over head `AG`: rc 1, 0 files (control: `IsXmlWhiteSpace` 2 files under `AG`).
     The new last clause is true: `Oxpd1AuthenticationAgent.cs:334`-`:336` checks the body's text nodes with `IsXmlWhiteSpace`
     only (no envelope-level text, whitespace CDATA passes); `Oxpd1CheckedAccessoriesEndpoint.cs:161` the same through `HasText` (`:364`).
   - **Callbacks line** (`AG/Callbacks/README.md:48`-`:50`): true. `Oxpd1CheckedAgentEndpoint.AnswerAsync` (`:37`-`:48`) builds
     `Oxpd1AuthenticationAgentEndpoint` over the device's handler only after `TryVerify`; that endpoint calls `ReadRequest` (`:380`)
     and faults on null (`:381`-`:384`) before any handler call (`:391`, `:396`, `:401`); `ReadRequest` returns null unless
     `IsNonce(context)` (`:484`); `IsNonce` (`:80`) = length 32 (`:55`) to 128 (`:58`) and `char.IsAsciiLetterOrDigit` each. So only a
     context id of HP's form reaches the handler, for all three operations.
   - **Accessories line** (`AG/Accessories/README.md:75`-`:76`): true, length AND characters. `IsStamp`
     (`Oxpd1CheckedAccessoriesEndpoint.cs:383`) = `Length 1..MaxTimestamp` (64, `:27`) `&& IsCarriedText(s)`
     (`Oxpd1AuthenticationAgent.cs:90`: tab, LF, CR or >= U+0020, no surrogate, not U+FFFE/U+FFFF). Used at `:255` and `:284`.
     `:73`-`:74` (unchanged) agrees.
3. **No line claims a request reader refuses what it does not.** The three changed READMEs say the readers are "not held to
   this rule" (true, above), the context id reaching the handler is of HP's form (true: refused otherwise at `:484`), and the
   timestamp is checked for length and characters (true). K13's summary (`:365`-`:369`) claims nothing about a reader.
4. **The mutant and the census-escape pair are real.**
   - `mutants_x248_b2596.json` (copied by `cat` into `d2599/tools/`) sha256 `94567f0b...` = the kit. Re-made in Python from my
     head and main copies: OLD count 1, before `b0d125a9...` (head = main = BASE bytes of `Oxpd1CallbackCredentials.cs`), after
     `ea7333d62815f938...afe9b`: equal to the logged `applied ... b0d125a9... -> ea7333d6...` (STATUS `:67`, `:94`, `s5-mutants.out`).
     The three keep folders each hold `pre-mSecondComparer/Oxpd1CallbackCredentials.cs` = `b0d125a9...`.
   - Built and run with the mutant: `mb-mSecondComparer.log` `Build succeeded`, `0 Warning(s)`, `0 Error(s)`, the Agents dll
     line; `mt-mSecondComparer.log` `K13_... [FAIL]`, `Assert.Single() Failure: The collection contained 2 items`, the collection
     naming `SpanOxpd1HashComparer` (so the tested dll held it), stack `CallbackCredentialTests.cs(386,0)` (the head's `:386`),
     `Total: 183, Errors: 0, Failed: 1`. `s5-mutants.out`: `MATCH | undone equal True`, `MUTANTS: 1 of 1 MATCH, 1 of 1 undone equal`.
   - Green at BASE: `s3-base-mut-build.log` (build ok) then `s3-base-mut-agents.log` `Total: 183, Failed: 0`. The proof that this
     build held the mutant (dll mtime, `cmp`, `grep -a -c` 1) and that half's `undone equal True` are in STATUS `:68`-`:70` only,
     not in a lane file (I6); by source the old census was blind to it anyway (it counted FILES holding `: IOxpd1HashComparer`
     and the mutant sits in the one such file), and `s3-tests-agents.log` green after the tests group shows the mutant was gone.
   - Compile pass `s4-compile-mut.log`: build ok; its undo `equal True` in STATUS `:82`.
   - Clocks in order (`gate.log`, the only clocked log): `s3-base-mut-build` 23:20:00 < `s3-base-mut-agents` 23:20:12 <
     `s3-tests-build` 23:20:21 < `s3-tests-agents` 23:20:34 < `s4-build` 23:21:06 < `s4-compile-mut` 23:21:13 < `s5-*` 23:21:32 ..
     `s5-solution` 23:22:03 < `mb-` 23:23:18 < `mt-` 23:23:20 < `s5-build-after` 23:23:34 < `s5-agents-after` 23:24:18 < `s6-*`
     23:24:40 .. 23:27:27 < `s8-*` 23:28:38 .. 23:29:36; every lock "after 0 waits" (load waits only at s5-agents-after, s6-pub-linux*,
     s8-agents, 20 s each). File mtimes agree.
   - **The 13 minutes against 70:** the logs account for it. Step 0 23:14:47; first heavy job 23:16:58; last Step 6 job 23:27:27.
     The builds are incremental (`Time Elapsed` 00:00:11.30 for the first whole solution, 00:00:01.5x for the project builds), the
     Agents executable runs in 0.080 s, Oxpd1.Tests in about 8 s, the whole solution in 56.9 s (`s5-solution.log`
     `duration: 56s 922ms`), publishes 27+23+6+3 s, unittest 12 s; summed from STATUS's runner lines, about 5 minutes of heavy
     work across Steps 1-6 with 0 lock waits. The kit's 70 was DERIVED for cold jobs and slot waits that did not occur.
5. **Rebase: contents are the frozen ones; no path in common with PR 173.** sha256 at head: Accessories README `0dab992c...2c762`,
   Callbacks README `f2451ded...9c3e7`, CL README `5be00546...b9d45d`, `CallbackCredentialTests.cs` `9bdf2d50...94d4a`: 4 of 4
   equal THE FILES' AFTER column. At `7186810a` the four hash to BASE's column (`bc907675`, `2578e21b`, `0bdb9299`, `71d6f56a`).
   `git diff --name-status 37f7efc7 7186810a` (PR 173): `src/Datasec.Suite.Jobs/{PrintJobSender.cs,README.md}`,
   `tests/Datasec.Suite.Jobs.Tests/{HttpIppTransportTests.cs,PrintReconcileTests.cs}`: intersection with the four 0.
6. **The commit is as required; no token handling.** GET `commits/d7d725b7`: one parent `7186810a`; 4 files all `modified`
   (+2 -2, +2 -1, +6 -3, +6 -6), exactly the four paths (`git diff --name-status --no-renames` in the lane clone: four `M`).
   Author and committer `kamil.kreiser@datasec.com.au`, equal to `git config --get user.email` in `<repo>` and in the lane
   clone (read only). Message 329 bytes, 0 above 0x7F; subject one line starting `OXPd 1.x agents:`, body the one
   Co-Authored-By line. Scans (underscore-aware) over the message and the 16 added lines: B-number/seat id 0 (control `_B2596_`,
   `X248` fire); `seat|brief|card|ruling|tuesday|wednesday|kam|kreiser|owed|commission|gate` 0 (only `stamp` inside
   "timestamp"; control fires); added lines 0 non-printable/non-ASCII. **Token:** `token|password|secret|credential|bearer|authoriz`
   over the added lines: 0 hits (control fires). The change is three README texts and one reflection census over type
   metadata; no added line reads, stores, logs or relays a token, consistent with Kam's 14:35 word. Seat gitleaks `no leaks found`
   (STATUS `:149`); hosted `secret-scan` success on the push run and on the PR run.
7. **PR 174 checks:** see CHECKS below.

**PR 174 title and body against the diff:** title "K13 counts comparer implementers by type; three README lines say what the
code does": true. Body: "census of types, not a search of file text" (true, `:381`-`:386`); "the timestamp check covers length and
characters" (true); "the checked endpoint hands on only a context id of HP's form" (true, `:484`); "the client's frame check covers
its answers and the callback's message but not the Agents library's request readers" (true); "No product code changes" (true: no
`.cs` under `src/`); "4 modified, +16 -12; 3 READMEs and 1 test file" (= `pulls/174` additions 16, deletions 12, changed_files 4);
"a mutant adding a second comparer class turns K13 red. The old file-text census stayed green with the same mutant" (= the logs,
I6); "Hosted run at the head: PASS" (`s8-hosted3.out` last line `HOSTED d7d725b7...: PASS`; run 47334954096 attempt 1, linux/windows
`total: 4892` x2, skipped 4/21, failed 0, guards 48/49, rules `Ran 154`, floor 154, `RULES: clean (1112 files)`; CELL-WATCH 0 in
all four job logs). No claim the diff does not do.

## CHECKS

`commits/d7d725b7.../check-runs` read by GET at 23:46:00 AEDT: 12 rows, **all `completed success`**. Push run `47334954096`
(suite 128005621803): linux, windows, rules, secret-scan. Pull request run `47336129515` (event `pull_request`, attempt 1, suite
128008792411): linux, windows, rules, secret-scan. PR dynamic CodeQL `47336125292` (suite 128008780751): Analyze (actions),
(python), (csharp). `CodeQL` (github-advanced-security, suite 128009117789): success, "No new alerts in code changed by this pull
request" (at 23:42:08 and 23:43:01 it read `completed neutral`, "1 configuration not found", while Analyze (csharp) was still in
progress; it turned success when that finished). `xcode-cloud` suite 128005616503 `queued` with no check-run (not a job of this
repo's ci.yml). `pulls/174` at 23:46:00: `mergeable` true, `mergeable_state` `clean`.
**CHECKS: 12 of 12 success at Fri 4 Dec 2026 23:46:00 AEDT.**

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | STATUS `1_Project_Definition/Briefs/2026-12-04_B2596_X248_STATUS.md:124` (and `:122`) | "(c) ... bounded by the landed counting cell as (v)". K07 (`CallbackCredentialTests.cs:184`-`:206`) asserts `comparer.Calls == 4` (`:203`), i.e. calls THROUGH the injected comparer (`Oxpd1CallbackCredentials.cs:99`). A second comparison that bypasses the comparer (a loop or static helper with an early exit) and gives the same results changes no count of K07; K13 sees it only if it is spelled `SequenceEqual` in `Oxpd1CallbackCredentials.cs` (`:380`). The kit's (v) and S4 say "bounds the comparer's calls", which is literally true; STATUS's paraphrase reads as if (c) were covered. Record only; no repository text says it. | Correct the record (or Tuesday's ledger of owed 269's close): (c) is outside the frame, not bounded by K07. Not a proof the READY rests on. |
| I1 | Info | kit B2596 OUTSIDE THE FRAME (i)-(vi) | Names S4's (c) as (v); (a) and (b) appear only in Stamp S4 and STATUS `:124`. Both are true at source (answer 1). | Recorded. |
| I2 | Info | `CallbackCredentialTests.cs:383`-`:384` | Nested, abstract, struct and open-generic implementers: the census's behaviour is GENERAL KNOWLEDGE, UNMEASURED (no dotnet here); none exists at head. Every such shape except perhaps the open generic would be counted (fail-closed, K13 red). | No action. |
| I3 | Info | `CallbackCredentialTests.cs:365`, `:372` | The summary's first sentence "read from the library's source" and the name `..._by_the_library_s_source` now front a cell whose last check reads compiled types; the summary's last clause says so. Text only. | No action. |
| I4 | Info | `src/Datasec.Suite.Adapters.Oxpd1/README.md:192` | "its tree is checked to be well-formed XML only": the code also refuses a masked tree that still holds a secret (`Oxpd1Client.cs:255`-`:260`) and the parser's depth bound applies (README `:260`); both are stated elsewhere in the README (`:164`-`:166`, `:260`). "only" is true of framing. | No action. |
| I5 | Info | `src/Datasec.Suite.Adapters.Oxpd1/README.md:194` | P3's re-wrap leaves a 47-character line ("to 256 characters only after the call's own ids") in a paragraph wrapped at about 118. Frozen text; layout only. | No action. |
| I6 | Info | STATUS `:68`-`:70`, `:82` | The BASE half's proof that its dll held the mutant (mtime, `cmp`, `grep -a -c` 1) and both non-run-tool `undone equal True` lines live in STATUS only, not in a lane log; the build logs' `->` lines do not prove a recompile. Corroborated: keep folders hold the head's bytes, `s3-tests-agents` green after the tests group, and the old census is blind to the mutant by source. | Recorded. |
| I7 | Info | STATUS DEVIATIONS `:172`-`:175` | A `cd /` inside a read-only command; heavy jobs chained with `date`/`grep` in one call; guard/unittest/rules by absolute paths. Process only; no measured number changes. | Recorded. |

Counts: Blocker 0, Major 0, Minor 1, Info 7.

## FOUND / TESTED / HOW

- **FOUND:** one four-path `M`-only commit on `7186810a`, each file byte-equal to the kit's AFTER column, no path in common with
  PR 173; K13 now counts the Agents assembly's implementers by type, excludes the interface and cannot see the test fake; the
  three README lines are true at source (seven `FrameHoldsText` reads cover every SOAP read in the client, the callback returns
  null, the discovery GET reads no envelope, no Agents file names `FrameHoldsText`; only an `IsNonce` context id reaches a handler;
  the timestamp check is length and characters); the census-escape pair and the mutant are real and re-made from the head's
  bytes; no token handling added; PR title and body true; one Minor in the seat's record (m1).
- **TESTED (read-only):** the commission; kit B2596 whole (two pages) with its Stamp; STATUS whole; the B2598 VERDICT for the
  form; the head diff and the four files whole at head; at head `Oxpd1CallbackCredentials.cs:1`-`:30`, `:99`;
  `CallbackFakes.cs:45`-`:70`; the Agents csproj; `Oxpd1CheckedAgentEndpoint.cs` whole; `Oxpd1AuthenticationAgent.cs:50`-`:130`,
  `:328`-`:342`, `:375`-`:410`, `:460`-`:500`, `:538`-`:539`; `Oxpd1CheckedAccessoriesEndpoint.cs:26`-`:27`, `:155`-`:165`, `:253`-`:284`,
  `:362`-`:383`; `Oxpd1Soap.cs:136`-`:170`, `:212`-`:270`; `Oxpd1Echo.cs:205`-`:236`; `Oxpd1Client.cs:60`-`:80`, `:232`-`:335`;
  every `Body`/`Parse`/`Send*Async` site under `CL`; lane `gate.log`, `s3-base-mut-{build,agents}.log`, `s3-tests-agents.log`,
  `s4-compile-mut.log`, `mb-`/`mt-mSecondComparer.log`, `s5-mutants.out`, `s1-build`/`s8-build` tails, `s5-solution.log` tail,
  the three `.load` files, `s6-repo-rules.log`, `s8-hosted3.out`, CELL-WATCH counts of the four hosted job logs, keep folders'
  hashes, `predictions.txt`; GETs `commits/d7d725b7`, `pulls/174`, `pulls/174/files`, `commits/main`, `compare`, check-runs,
  check-suites, actions runs by head_sha.
- **NOT TESTED:** no build, test or mutant run of my own (no dotnet, per the commission), so nested/abstract/generic census
  behaviour stays GENERAL KNOWLEDGE; the publishes, guards and unittest beyond STATUS and the hosted run; the PR run's job logs
  (conclusions only); CodeQL beyond its check-runs; `s6-*` publish logs' contents.
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR (tarballs into `fleet/state/s389/d2599/`); `diff -rq`/`diff -ru`, `sed -n`,
  `/usr/bin/grep -i` with positive controls, `shasum -a 256`; `python3 -I` only over my copies in `d2599/tools/` (mutant re-make,
  message and added-line scans); `git -C ... --no-optional-locks` `config --get`/`rev-parse`/`status`/`diff`/`log` in `<repo>` and
  the lane clone. Nothing written in any project; no credential file opened.

GATE B2599-X248: GO WITH FINDINGS
