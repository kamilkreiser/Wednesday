# G1 GATE B2553: OXPd X224 (Universal Print minors, lane F kit F2 of B2544), round 1 of 2

Reviewer: read-only G1 gate (Opus 5.5), commissioned by Tuesday s372 (B2553, form of B2537).
Clocks (`date`): first 18:44:22 AEDT, main re-read 18:44:34 and 18:50:08 AEDT, 2026-12-03.
Scratch (all writes but this folder): `/private/tmp/claude-501/-Volumes-Datasec-DEV-TUESDAY/ba56212e-f9cc-41e9-a10b-5f77877786b4/scratchpad/g2553/`
(clone `c/` from the seat's clone by `git clone --no-local`, checked out at the head by sha).

## The head
- Branch `b2544f2/x224-up-minors` = `b718c0e6c435506aaf15f039b515f50d5a230d92` (GET `git/ref`), one parent
  `b7757fefec99a78423ee62bb3ff69f1870e3676a`. Origin `main` = `b7757fef...` at 18:44:34 and at 18:50:08 (GET).
  `compare main...b718c0e6`: `ahead_by 1`, `behind_by 0`, merge base `b7757fef`, 8 files, each `modified`. Open pull
  requests: 0; none from this branch.
- Author and committer `kamil.kreiser@datasec.com.au` (the configured identity). Subject starts `OXPd Universal Print:`;
  body the one Co-Authored-By line; no seat id, B-number or person's name in it (read).

## Verdict summary
Every acceptance item of THE G1 BRIEF and of B2553's ask holds; the leave sentence is TRUE on the rendered page. Two
Minor findings on the new F2 refusal (one sentence of its doc overclaims; one clause has no cell), four Info. No Blocker,
no Major.

## Judged items (FOUND / TESTED / NOT tested / HOW)

### 1. Diff read whole; files touched are exactly the kit's 8 OWNED paths
- FOUND: `git diff --name-status --no-renames b7757fef HEAD` = 8 rows, all `M`, exactly THE DECISIONS' table; 79 added,
  7 removed (compare API additions sum 79). No csproj, lock, `build/**`, `.github/**`, `IppAnswerReader.cs`,
  `InfraWireFixtures.cs`, `Release/` or `Registration/` path. Each of the 8 files at the head hashes EQUAL to the kit's
  PREDICTED column and at `b7757fef` EQUAL to its BASE column (8 of 8 each, `git show | shasum -a 256`).
- TESTED: hashes and name-status in my scratch clone.
- HOW: `git diff`, `git show <rev>:<path> | shasum -a 256`, GitHub `compare` by GET.

### 2. Merge cleanliness onto the current main
- FOUND: the head's parent IS the current main (ahead 1, behind 0). `git merge-tree --write-tree b7757fef b718c0e6`
  (scratch clone) rc 0, tree `cca85274...` = the head's own tree. Main's last commit (PR 159, `cea60291..b7757fef`)
  touches 14 files, 0 of them matching the owned folders/files (control: the same grep over the head's diff counts 8).
- TESTED: merge-tree in scratch. NOT tested: a re-run after any later landing (main may move before Tuesday lands).
- HOW: GET `git/ref/heads/main`; `merge-tree`; `git diff --name-only` with a positive control.

### 3. Can a `documentUri` that `System.Uri` alters still reach the packet? (G1 brief)
- FOUND: YES, for characters the new filter does not cover. The filter (`IppRequestBuilder.cs:216`) refuses only
  `c <= ' ' || c == '\u007f'`. A one-file probe on the drive's SDK (runtime 10.0.15) printed: a path ending in U+0085
  (NEL, a Unicode control character, `char.IsControl` true), U+00A0, U+2028, U+3000, U+200E or U+202E is ACCEPTED (filter
  0, parse https 1) and `Uri.AbsoluteUri` escapes it (`%C2%85`, `%C2%A0`, `%E2%80%A8`, ...) while the raw text is written.
  Accepted addresses are also normalised by the parse but written raw (`/a/../documents/1`, `SERVER...:443`). Every
  row with a leading non-ASCII space, a bidi mark in the scheme, backslashes, `https:host` or `https:/host` is REFUSED by
  `Uri.TryCreate` itself. In no probe row did an accepted raw text start with anything but a literal `https://` /
  `HTTPS://`, so the clear-text rule (the scheme judged is the scheme written) held on every row tried. See Finding M1.
- TESTED: 28 probe rows (`probe/probe.out`, `probe/probe2.out` in scratch). NOT tested: an exhaustive search; any device's
  own parse of `document-uri` (OUTSIDE THE FRAME (iv), UNMEASURED).
- HOW: `dotnet run --file probe.cs` (scratch; no project file, no lock, no heavy job).

### 4. Does F2's refusal refuse any address a landed fixture, cell or production caller uses? (G1 brief + B2553 ask)
- FOUND: NO. `git grep -n -F 'PrintUri('` over the whole tree at the head: the builder is called ONLY from
  `InfraRequestTests.cs` (U01 `:29`, U05 `:112`, U06 `:141`, U20 `:161`, U07 `:195`-`:199`); 0 production callers
  (the other hits are `IppAnswerReader.PrintUri`, the answer reader). Values passed: `InfraWireFixtures.DocumentUri`
  `https://server.example.invalid/documents/0123456789abcdef0123456789abcdef` (no space, no control), U06's six rows (no
  space, no control), U07's `string.Empty` (refused earlier by `ThrowIfNullOrWhiteSpace`), U20's rows (by design). No
  landed fixture or cell passes a space or a control character.
- TESTED: targeted run in my scratch clone of `Datasec.Suite.UniversalPrint.Tests` (built `-c Release
  -p:NuGetAudit=false`, `0 Warning(s)`, `0 Error(s)`), methods `InfraRequestTests.U0*`, `U20*`, `InfraAnswerTests.U1*`,
  `U21*`: `Total: 63, Errors: 0, Failed: 0`; U20 + U21 alone `Total: 17, Failed: 0` (= 5 + 12).
- HOW: `git grep` (control: `JobPasswordAttributes(` 3 hits); the test executable with `-method` filters.

### 5. Is each Malformed branch the gate named decided by its own U21 row? Does any refusal message hold a value?
- FOUND: YES and NO. Read against `IppAnswerReader.cs` at the head: `formattag` -> `:49` tag; `impressionsnegative`
  -> `:131`; `nametag`/`usernametag` -> `:151` (falls to `:162`); `useruritag` -> `:173`; `passwordtext` -> `:197`;
  `encryptiontext` -> `:200`; `encryptionupper` -> ctor `IppJobPassword.cs:33` caught at `:209`. Each row carries exactly
  one bad attribute (the job-id/job-state are valid), so no row is decided by an earlier clause. The 9 `mt-<name>.log`
  files (read whole by program): each mutant reds EXACTLY its deciding row(s) and nothing else (Totals 516 / 37; Failed
  3,1,1,2,1,1,1,1,1). `IppAnswerException.MessageOf` (`IppAnswerException.cs:27`-`:33`) is built from fault, status and
  attribute name only; the ctor's ArgumentException is not chained. `passwordtwo`, `passwordlong`, `formattwo`,
  `impressionstext` carry no mutant, as the kit declares.
- TESTED: U21's 12 rows green at the head (item 4); mutant logs re-read. NOT tested: the mutants re-run (the seat's
  runs, on `cea60291`, where all 8 owned files are byte-equal to the head's: item 1).
- HOW: source reading with line numbers; python over `logs/mt-*.log` and `gate/mutants_x224.json` (each OLD occurs once
  at the head; tool hashes equal to THE TOOLS, heavy.py = S8).

### 6. The leave sentence "No print job is released from this page." true whatever the person does? (B2553 ask)
- FOUND: TRUE. The render path is `HeldJobsPage.RenderListUnavailable` (`HeldJobsPage.cs:70`-`:84`) ->
  `StatePage.Render` (`States/StatePage.cs:79`-`:125`), which writes its own markup (it does not go through
  `PanelShell`). The rendered page holds: 0 `<form`, 0 `<button`, 0 `<input`, 0 inline handlers (`on*=`), 0
  `http-equiv`; exactly 4 links, all GET: header Apps `/panel/apps`, header Sign out `/panel/sign-out`, footer Apps
  `/panel/apps`, footer Try again `/panel/universalprint/held`; one stylesheet and one script, `/panel/assets/panel.js`
  = `PanelAssets.Script` (`PanelAssets.cs:11`-`:26`), which only sets `onsubmit` on forms (there are none). CSP
  `default-src 'none'; script-src 'self'; form-action 'self'; ...` (no inline script can run). Same at all three
  profiles. Sign out: `GET /panel/sign-out` renders the question only (`PanelRoutes.cs:508`-`:523`); the POST
  (`:527`-`:568`) ends sessions and the OneDrive scan spool, releases nothing, and needs the form key from the question
  page. No Server route serves this page or `/panel/universalprint/held` yet (`UniversalPrintPaths` in
  `src/Datasec.Suite.Server*`: rc 1; control `PanelPaths.OneDriveBrowse` found at `ServerHost.cs:196`).
- TESTED: rendered `RenderListUnavailable` for Standard, Compact and Large via a file-based probe referencing
  `Datasec.Suite.Panel.csproj` in my scratch clone (`render/render.out`), counts by regex.
  NOT tested: what the host will do on a GET of the pick page (lane U6, OUTSIDE THE FRAME (ii)); no route exists at head.
- HOW: source reading of the whole path + the rendered HTML.

### 7. Did any other landed assertion move?
- FOUND: NO. In the three test files the diff removes exactly one line (U11's old list item,
  `UniversalPrintPageTests.cs:210`); all other test lines are added (U20 21 lines, U21 48 lines). No public or internal
  member added, renamed or removed (`JobsStayHeld` keeps its name).
- TESTED: diff read whole. HOW: `git diff b7757fef HEAD`.

### 8. F3 and m2 texts true at source
- FOUND: TRUE. `IppFetchedJob.cs:14`-`:15` matches `IppAnswerReader.cs:33` (the job group's attributes filtered by
  `IsCreatableJobAttribute`, order kept). The cref target is `public static bool IsCreatableJobAttribute(string)` at
  `Ipp/UniversalPrintAttributeLists.cs:101`, same namespace, one overload. `HeldJobsPage.cs:66` and README `:19` say
  only what item 6 shows. `stay held` 0 in the five product files (the rendered page: 0).
- NOT tested: the cref by the compiler (`GenerateDocumentationFile` is not set in `Directory.Build.props`; Info I3).

### 9. Hosted run 47059141670 (re-read by GET)
- FOUND: event push, head `b718c0e6...`, attempt 1, conclusion success; 4 jobs (secret-scan, linux, rules, windows),
  each attempt 1 success; check-runs at the head: 4, all success; workflow runs for the sha: 1. Job logs fetched by GET
  and scanned (ANSI stripped): linux `total: 4668` x2, `succeeded: 4664`, `skipped: 4`, `failed: 0`, `0 Warning(s)`,
  `0 Error(s)`, `GUARD: clean (40 files)`, `GUARD: clean (38 files; edition oxpd1)`; windows `total: 4668` x2,
  `succeeded: 4647`, `skipped: 21`, `failed: 0`, `GUARD: clean (41 files)`, `(39 files; edition oxpd1)`; rules
  `Ran 149 tests`, `UNIT-TEST FLOOR: ran 149, floor 149`, `RULES: clean (1081 files)`; secret-scan `no leaks found` x3,
  the two `leaks found` lines are the PLANTED controls (`PLANTED-CONTROL secret-scan: rc 1`, `neutral-scan ... 25 of
  25, rc 1`). `[FAIL]` 0, CELL-WATCH 0 in all four. Arithmetic: 4651 (main's push run, STATUS; S2) + 17 = 4668 EQUAL;
  rules 1081 + 0; floor 149.
- HOW: `gh api -X GET` runs, jobs, check-runs, job logs.

### 10. RED PROOFS and the seat's DEVIATIONS
- RED PROOFS (`logs/s4-redproof-up.log`, `s4-redproof-panelup.log`, re-read): U20's four refused rows `[FAIL]`,
  `Total: 516, Failed: 4`; U11 `[FAIL]` `Not found: "No print job is released from this page."`, `Total: 37, Failed: 1`.
- D-1 (stray `cd /dev/null 2>/dev/null`): process only, no claim rests on it. D-2 (docstring "lane X223" in the tool):
  no effect; the outputs hash to PREDICTED (item 1). D-3 (rebase onto `b7757fef`): VERIFIED (item 2; parent
  `b7757fef`; PR 159 disjoint; mutants ran on `cea60291` with byte-equal owned files). D-4 (`CI=true` on publishes):
  no claim effect. D-5 (all four U20 rows red at BASE): VERIFIED in the log above, and consistent with my probe (the
  filter-free parse accepts all four). D-6 (`UniversalPrintAttributeLists.cs` under `Ipp/`): VERIFIED (item 8). D-7
  (`checks.py` third argument): `s8-checks-rebased.out` ends `CHECKS: 8 of 8 PASS with controls FIRED`.
- Sign out (the seat's FOR TUESDAY note): judged in item 6; the sentence stays true.

## Findings
- **M1 (Minor, introduced; `src/Datasec.Suite.UniversalPrint/Ipp/IppRequestBuilder.cs:197`-`:198`, `:216`). The new
  doc sentence "an address holding a space or a control character anywhere is refused, so the text written is the text
  judged" is not wholly true.** U+0085 (a Unicode control character) and the Unicode spaces U+00A0, U+2028, U+3000 (and
  the bidi marks U+200E, U+202E) pass the filter, are escaped by `System.Uri`'s parse and are written raw (probe item 3).
  The scheme judgement was not defeated on any row tried, and no production caller exists, so this is a precision gap,
  not a clear-text bypass. Shapes for round 2 or a follow-up: refuse any non-ASCII character as well
  (`c <= ' ' || c >= '\u007f'`), or word the sentence as "an ASCII space or control character"; add a U20 row
  `.../1\u0085` either way. Instrument: the probe.
- **M2 (Minor, introduced; `IppRequestBuilder.cs:216`, `InfraRequestTests.cs:152`-`:156`). The `c == '\u007f'` clause is
  decided by no cell and no mutant.** No U20 row holds DEL; the probe shows `System.Uri` accepts `.../1\u007F2` (parse
  https 1), so the clause has a real edge, and a mutant deleting it would survive (DERIVED). Add a U20 row with DEL.
- I1 (Info). Accepted addresses are normalised by `System.Uri` (dot segments, host case, default port) but written raw;
  only scheme and absoluteness are judged, which is the clear-text rule's need. No action.
- I2 (Info). 10 added C# lines exceed 120 characters (e.g. `InfraAnswerTests.cs` U21 rows, `HeldJobsPage.cs:66` at 129);
  landed code has the same shape (e.g. `HeldJobsPage.cs:57`, `States/StateAction.cs:23`) and the rules job passed. The
  one added README line is 112.
- I3 (Info). The new cref in `IppFetchedJob.cs:15` is not compiler-checked (no `GenerateDocumentationFile`); resolved by
  reading (item 8). The seat named this under NOT RUN.
- I4 (Info). The mutant runs and Steps 1-7 are on `cea60291`; the rebase changed no owned file (8 of 8 byte-equal) and
  the seat re-ran build, both executables, the whole solution and the 8 checks on `b7757fef`.

## Not tested
- **The pull request's CodeQL: NOT RUN (there is no pull request yet).** Tuesday reads it at landing.
- No whole local solution run (fence); no heavy lock; no mutant re-run; Panel.UniversalPrint executable not run by me
  (U11 rests on the seat's local runs and the hosted run; the rendered page in item 6 was checked directly).
- Any device's parse of `document-uri`; the host's GET of the pick page (lane U6); the hold period (Q-C4).
- `gitleaks` and `words.py` by me (the hosted secret-scan's result is re-read in item 9).

GATE B2553-X224: GO WITH FINDINGS @ b718c0e
