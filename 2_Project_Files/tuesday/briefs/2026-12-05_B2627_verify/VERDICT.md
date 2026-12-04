# VERDICT B2627: G1 gate of X265 (OXPd server: `secret-put` admits `entra/client-secret`; kit B2620G), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 10:13:46 AEDT, last GET 10:20:47 AEDT, written 10:21 AEDT 2026-12-05.
Head `f6f420c8253f4db1dec7d546ab99c26f3c5e62a3` on `b2620g/x265-secret-put-entra` (pull request 186, open, `mergeable` true,
`mergeable_state` `blocked` at 10:15:51 while its checks ran, `clean` at 10:20:47). It has one parent, `bf950869242df2b24db9f81a3f798d2dbbc6d5a6`,
which equals `commits/main` at 10:14:08. `compare main...f6f420c8`: ahead 1, behind 0, merge base bf950869, 3 files (`M` V +30 -8, `M` R +6 -5,
`A` T +222) = the commission's facts = `pulls/186/files`. I checked that GH_CONFIG_DIR exists with `ls -d` only and read no file in it.
Tarballs of the head and of bf950869 are unpacked under `fleet/state/s405/d2627/{head,base}`. `diff -rq base head` lists exactly the three
paths. I read `d2627/head.diff` (116 lines) whole, and T whole at head (222 lines). sha256 at head: V `bc7c5846...857f` and
R `1a1de773...f0c2`, both equal to the kit's AFTER column; at bf950869: V `9891b665...5532` and R `2ed5f175...d1d4`, both equal to BASE. T `27fd2918...35ec`.
Lane `<project>/.tools/b2620g-x265` read only. No dotnet.

(V = `src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs`, R = `src/Datasec.Suite.Server/README.md`,
T = `tests/Datasec.Suite.Server.Tests/SecretPutEntraTests.cs`; line numbers are at head.)

## Answers

1. **Only `oxpd1/admin/*` and exactly `entra/client-secret` are admitted. Both comparisons are ordinal, and the Entra one is a whole-string match.**
   - `V:149` `if (!IsImportName(name) || !IsSecretName(name))` -> refuse `name`. `V:380`-`:381` `IsImportName` =
     `name.StartsWith(AdminSecretPrefix, StringComparison.Ordinal) || string.Equals(name, EntraClientSecretName, StringComparison.Ordinal)`.
     `IsSecretName` (`V:388`-`:408`, unchanged) is also required. `IsImportName` is `private` (Q-G9).
   - I tested 37 shapes with a Python model of the two predicates (`d2627/tools/names.py`, output in `names.out`). For case, it uses ASCII
     `a`-`z` exactly as `char.IsAsciiLetterLower`. `entra/client-secret` is STORED. Everything below is refused at head AND at BASE:
     - case: `Entra/...`, `ENTRA/CLIENT-SECRET`, `entra/Client-Secret`
     - whitespace: a leading or trailing space, a tab, a line feed, NUL, or a BOM
     - trailing slash: `/` and `//`; a leading `/` or `./`
     - path tricks: `entra/./client-secret`, `entra/../entra/client-secret`, `oxpd1/admin/../entra/client-secret`,
       `oxpd1/admin/../../entra/client-secret`, `entra//client-secret`, `entra\client-secret`
     - prefix and suffix: `entra/client-secret2`, `entra/client-secre`, `entra/`, `entra`, `entra/other`, `xentra/client-secret`,
       `entra/client-secret.bak`, `entra/client_secret`
     - look-alikes: U+2010 hyphen, Cyrillic `е`
     The admin controls `oxpd1/admin/x` are stored at both trees. `oxpd1/admin/`, `Oxpd1/admin/x` and `oxpd1/admin` are refused.
     The only admit at head that BASE lacks is the exact Entra name (4 of 37 admitted at head, 3 at BASE).
   - A name cannot reach a different record through path aliasing: records are files named by the SHA-256 of the name
     (`src/Datasec.Suite.Secrets/README.md:48`, `:54`).
2. **The new constant is the credential's own. There is one literal in `src/` code.**
   - `V:43` `internal const string EntraClientSecretName = SecretClientCredential.DefaultSecretName;`.
   - `grep -r -n -i -F 'entra/client-secret'` over head `src`:
     - one `.cs` hit, `SecretClientCredential.cs:13` (`public const string DefaultSecretName = "entra/client-secret";`)
     - plus README prose at R:385, R:479 and Entra README:77 and :102
     - 0 hits in V (positive control: `oxpd1/admin/` is found at `V:37`, and at BASE the same census finds the credential line)
   - `DefaultSecretName` is used at `V:43`, as the credential constructor's default (`SecretClientCredential.cs:22`) and in
     `EntraFakes.cs:380` (tests).
   - The host builds the credential with that default (`LibraryWiring.cs:54`, `new SecretClientCredential(provider.GetRequiredService<ISecretStore>())`).
     So the writer and the reader share one source.
   - T carries its own literal `EntraName` (`T:19`). The kit requires this (K7), so that the test is a behavioural tie.
3. **No new output, log or exception text carries the value or a path.**
   - Every output goes through the landed `Refuse`/`Line` (`V:353`, `:360`). The words are fixed: `name`, `file`, `value shape`, `usage`.
   - The one success line is `secret-put: stored <name>` (`V:191`). That form is unchanged from BASE. It now may print the fixed name
     `entra/client-secret`, which is a store name, not a value or a file path.
   - There is no added `Console.`, `ILogger` or `.Log*` line: 0 matches in the 258 added lines. The control pattern does fire over head `src`.
   - No exception text is added. `store.Put` failures still end in `RunAsync`'s generic `<verb>: failed` (`V:116`-`:119`).
   - The value bytes are still zeroed (`V:188`).
   - EV01 and EV02 assert the output holds neither V1 nor the path (`T:50`-`:51`, `:79`-`:80`). EV04 asserts the exact output (`T:140`).
   - The only callers of the verb are `Program.cs:7`-`:9` and the tests. No route reaches it (`grep -F SecretPutAsync|RunAsync|IsVerb` over `src`).
4. **EV03 reaches the value only through the credential's public path.**
   - `T:105` `new SecretClientCredential(store)` (the host's form). `T:106` `new EntraOptions(...)` (public constructor, `EntraOptions.cs:24`).
     `T:109` `new EntraTokenClient(http, options, credential)` (public, `EntraTokenClient.cs:21`, `:36`).
     `T:110` `new AppTokenSource(...)` (public, `AppTokenSource.cs:12`). `T:112` `GetTokenAsync` (`:42`).
   - The value is read back only from the HTTP form the handler recorded (`T:115`-`:120`).
   - The Entra module's `InternalsVisibleTo` names only `Datasec.Suite.Identity.Entra.Tests` (its csproj `:8`). Graph's names only Graph.Tests.
     Server.Tests gets internals only from the Server (`Datasec.Suite.Server.csproj:24`). So the internal `WriteTo` (`SecretClientCredential.cs:39`)
     cannot be called from T.
   - The store is the test rig's `MemorySecretStore`, used through `ISecretStore`. See m1 for which half of EV03 has ever been red.
5. **The summaries and the README match the code.**
   - Class summary `V:13`-`:21`: stores "under AdminSecretPrefix or under the one name EntraClientSecretName". True.
   - `SecretPutVerb` `V:24`-`:27`: true. `AdminSecretPrefix` `V:33`-`:36`: "writes these and EntraClientSecretName, no other name". True.
   - The new member `V:39`-`:42`: true, given `LibraryWiring.cs:54`. `SecretPutAsync` `V:132`-`:137`: true.
   - `IsImportName` `V:376`-`:379`: "both ordinal; the Entra name whole". True.
   - R:479-:480 refusal clause: matches `V:149` exactly.
   - R:386 "An operator puts it there with `secret-put` (Operator verbs, below), with the server stopped". This agrees with the sibling
     paragraph R:470-:471 ("one process per partition at a time is assumed ..., so the host is stopped while a verb runs") and with
     `V:71`-`:75`.
   - V's line `:20` ("never a value, a hash, a password, a pin, a path or the serial") still holds.
   - No disagreement found within V or within R. The Entra README (:77, :102) is unchanged and consistent.
   - The rest of the repository holds no text saying the secret cannot be imported. `grep -r -i -F client-secret` outside `src` finds tests only.
6. **All six mutants have the predicted red sets. Each is red for its cell's reason, with one caveat on EV03 (m1).**
   - `s5-mutants.txt`: 6 of 6 `MATCH`, `undone equal True`, last line `MUTANTS: 6 of 6 MATCH, 6 of 6 undone equal`. Each applied
     hash starts from `bc7c5846...` (= AFTER). From the `mt-*.log` files:
     - `mEntraDropped`: Failed 4. EV04 `Expected "...value shape\n" Actual "...name\n"` (`T:140`). EV01 exit `Expected 0 Actual 2` (`T:44`).
       EV03 first and rotated: exit 2 at `PutAsync` `T:164`.
     - `mPrefixWide`: Failed 1. EV02 `entra/client-secret2` exit `Expected 2 Actual 0` (`T:75`).
     - `mEntraFolder`: Failed 3. EV02 `entra/client-secret2`, `entra/other`, `entra/client-secre`. Same reason.
     - `mReversedPrefix`: Failed 1. EV02 `entra/client-secre`.
     - `mNameNotTheReaders`: Failed 5. EV02 `entra/client-secret2` stored. EV04, EV01 and EV03 x2 as `mEntraDropped`.
     - `mAdminDropped`: Failed 5. OV07 exit 0->2 (`OnboardAgentVerbTests.cs:217`). OV08 `nofile`, `emptyfile`, `linefeed` and `space` read
       `name` (`:282`).
   - Every run: `Total: 502`, 0 CELL-WATCH lines. No red outside the 6 cells.
   - Compile pass: 6 `s4-cb-*` builds, 0 Error(s) and 0 Warning(s) each (12 of each across the `s4-cb`/`mb` logs). `gate.log` clocks are in order
     (09:26:49 to 09:42).
   - RP-A (`s4-rpa-server.log`): `Total: 502, Failed: 4` = EV04, EV03 x2 and EV01, exactly as predicted. EV02 and all landed cells are green.
7. **The rebase changed only the base.**
   - By GET: `commits/e789b0b` returns HTTP 422 "No commit found" (never pushed), so it is NOT TESTED by GET.
   - By a git read verb in the lane clone (`--no-optional-locks`, read only): `e789b0be64e9...` exists with parent 4baca52d.
     - `git diff 4baca52d e789b0be` and `git diff bf950869 f6f420c8` are byte-identical (`cmp`, 345 lines each; `d2627/{pre,post}-rebase.diff`).
     - `git diff e789b0be f6f420c8 -- src tests` is 0 lines. The whole difference is X262's three files (`ci.yml`, two `build/tests` files),
       which equals `diff --stat 4baca52d bf950869`.
     - Commit messages: equal (`cmp`).
8. **Hosted run and PR 186 checks: all green.** See CHECKS.
   - Hosted push run 47443874430 (job logs in the lane, ANSI stripped, counted by `grep -o -i`):
     - linux `total: 4961` x2, `skipped: 4`, `failed: 0`, GUARD 48 / 46 (oxpd1)
     - windows `total: 4961` x2, `skipped: 21`, `failed: 0`, GUARD 49 / 47
     - rules `Ran 160 tests`, `UNIT-TEST FLOOR: ran 160, floor 160`, `RULES: clean (1123 files)`
     - secret-scan `no leaks found` x3
     - CELL-WATCH 0
   - `s8-hosted3.out:56` `HOSTED f6f420c8...: PASS`.
   - Arithmetic from the new main's run: 4952 + 9 = 4961 and 1122 + 1 = 1123. Unit and floor are 160 because X262 raised them (seat DEVIATIONS 1).

**PR 186 title and body against the diff:**
- Title (= commit subject): "the operator verb secret-put also stores under the one name entra/client-secret, the client secret the
  Microsoft sign-in's credential reads; any other name outside oxpd1/admin/ is still refused". True (answers 1 and 2). It does not claim the sign-in is live.
- Body: "One commit on main bf950869" (true: commits 1, parent bf950869). "three files (the operator verb, the Server README, a new test file)"
  (true). "HOSTED PASS (its STATUS)" (true, answer 8).
- Additions 258 and deletions 13 = 30+6+222 and 8+5.
- The commit's author and committer are both `kamil.kreiser@datasec.com.au`, equal to the clone's `user.email`.
- 0 bytes above 0x7F in the message and the added lines. 0 seat or B-number tokens (the control `_B2620G_ X265 seat` fires).
- No claim the diff does not make true.

## CHECKS

`commits/f6f420c8.../check-runs`, read by GET at 10:20:41 AEDT: 12 rows, **all `completed success`**.
- Push run suite 128297937305: linux, windows, rules, secret-scan.
- Pull request run 47444912789 (suite 128300598637): linux, windows, rules, secret-scan.
- PR dynamic CodeQL 47444910048 (suite 128300591763): Analyze (actions), (python), (csharp).
- `CodeQL` (github-advanced-security, suite 128300833482): success, "No new alerts in code changed by this pull request". At 10:15:58 and
  10:16:26 it read `completed neutral` "1 configuration not found" while Analyze (csharp) was still in progress. It turned success after that finished.
- `code-scanning/alerts?ref=refs/pull/186/head&state=open`: 0.
- `pulls/186` at 10:20:47: open, `mergeable` true, `mergeable_state` `clean`.

**CHECKS: 12 of 12 success at Sat 5 Dec 2026 10:20:41 AEDT.**

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `T:112`-`:124` (EV03's read-back half); kit THE DECISIONS "mutant `mNameNotTheReaders` and cell EV03 prove the tie"; STATUS R2 (`:164`-`:166`) | In every red run of EV03 (`mEntraDropped`, `mNameNotTheReaders`, RP-A), the failing line is `PutAsync`'s exit assertion `T:164` (stack `T:97`), BEFORE any credential call. No mutant or red proof has ever made the read-back assertions (`T:115`-`:120`: one request, the token address, the `client_secret` value) the red line. Those assertions are not vacuous by source: with no stored value, `SecretClientCredential.cs:53`-`:56` throws `CredentialMissing`, and `T:120` compares exactly. But no measured red shows them, and no V-only mutant can, because V only decides admission. What ties the writer's name to the reader's is `V:43` plus EV01's literal (`T:45`, `:46`), not EV03's read. | Correct the record (STATUS R2 / Tuesday's ledger): EV03's credential read is a positive integration check, green-only. The tie's red proof is EV01 plus `mNameNotTheReaders`. No code change. |
| I1 | Info | `V:37` + `IsSecretName` (pre-existing) | The admin prefix still admits names such as `oxpd1/admin/.` and `oxpd1/admin/entra/client-secret` (both STORE at BASE and head, `names.out`). This diff does not change that. Records are named by SHA-256 of the name (Secrets README `:54`), so neither aliases another record. | No action in this lane. |
| I2 | Info | EV02 row `"Entra/client-secret"` (`T:64`) | It is refused by `IsSecretName` as well as `IsImportName`, so no D1 mutant can turn it red. The kit names this. | Recorded. |
| I3 | Info | `V:19` | D1f's re-wrap leaves a short line ("its hash kept in the store the agent route reads. Each verb prints") before `:20`. Frozen text, layout only. | No action. |
| I4 | Info | Rebase (answer 7) | `e789b0b` cannot be fetched by GET (422). Its equivalence was shown by lane-clone git reads instead (patch byte-identical, message equal). | Recorded. |
| I5 | Info | STATUS DEVIATIONS 4, 5 | A `(cd /; shasum ...)` subshell in Step 1. Publishes and unittest/rules run through small lane scripts. Process only; no measured number changes. | Recorded. |
| I6 | Info | Kit OUTSIDE THE FRAME (iii) | Whether a real Microsoft client secret fits 1-1024 bytes of 0x21-0x7E is GENERAL KNOWLEDGE, UNMEASURED. A non-fitting value fails closed (`value shape`, EV04). | Recorded. |

Counts: Blocker 0, Major 0, Minor 1, Info 6.

## FOUND / TESTED / HOW

- **FOUND:**
  - One commit on bf950869 with exactly `M` V, `M` R, `A` T. V and R are byte-equal to the kit's AFTER column.
  - `secret-put` admits `oxpd1/admin/*` and only the exact, ordinal `entra/client-secret`. 33 near-miss shapes are refused.
  - The name has one source, `SecretClientCredential.DefaultSecretName`, the name the host's credential reads.
  - No new output, log or exception text carries a value or a path.
  - EV03 uses public Entra types only.
  - The summaries and README are true and do not contradict each other.
  - All six mutants and RP-A are red for the reasons predicted.
  - The rebase changed only the base.
  - The hosted run and all 12 PR checks, including CodeQL, are green with no open alerts.
  - One Minor in the record (m1).
- **TESTED (read-only):**
  - Documents: the commission; B2625's commission and B2603's Limits; kit B2620G whole (Read tool, 244 lines in three pages), with its Stamp; STATUS whole.
  - Code: the diff whole; T whole; V `:1`-`:200` and `:330`-`:409` at head.
  - Entra and wiring sources: `SecretClientCredential.cs` whole; `LibraryWiring.cs:54`; `Program.cs:1`-`:20`; R `:360`-`:395` and `:460`-`:500`; Entra README `:74`-`:106`.
  - Census: the IVT census over `src`; Secrets README name/record lines.
  - Lane: `s5-mutants.txt`, the six `mt-*.log` files and the `mb`/`s4-cb` logs, `s4-rpa-server.log`, `gate.log`, `s8-hosted3.out`, the four hosted job logs.
  - Lane-clone git reads: `rev-parse`, `log`, `diff` and `config --get user.email`; porcelain 0.
  - GETs: `pulls/186`, `pulls/186/files`, `compare`, `commits/main`, `commits/f6f420c8`, `commits/e789b0b` (422), check-runs (polled to completion),
    `actions/runs?head_sha`, code-scanning alerts.
- **NOT TESTED:**
  - No build, test or mutant run of my own (no dotnet, per the commission). The name shapes were run in a Python model of the two C# predicates, not in .NET.
  - `e789b0b` by GET (not on the origin).
  - The PR run's job logs (conclusions only).
  - CodeQL beyond its check-runs and the open-alert count.
- **HOW:**
  - `gh api -X GET` under OXPd's GH_CONFIG_DIR. Tarballs go into `fleet/state/s405/d2627/`.
  - Read and compare tools: `diff -rq`/`-ru`, `cmp`, `shasum -a 256`, `sed -n`, and `/usr/bin/grep -i` with positive controls.
  - `python3 -I` only over my copies (`d2627/tools/names.py`, plus byte scans).
  - `git -C <lane clone> --no-optional-locks` read verbs.
  - Nothing written in any project. No credential file opened, and no harness-saved output under `4_Credentials` opened (the one oversized
    kit print was re-read by line ranges from the brief itself).

GATE B2627-X265: GO WITH FINDINGS
