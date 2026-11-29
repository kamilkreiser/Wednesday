STARTABLE: YES (r2 kit `2026-11-30_B2280_SEAT-X131_oxpd2-n1-signin-round2-r2.md`, after Tuesday's stamp: S2 BASE `<R1>` = `cb5c60e8`, S3 panes, S4 answers to STOP-CLASS Q2 and Q3 in words plus amendment 2's ruling on Q8, S8 `heavy.py` placed into `seat-tools-r2/`. The first cut `...-round2.md` is SUPERSEDED: do not stamp it.)

## AMENDMENT 2 (read by the drafter at `Mon 30 Nov 2026 02:55:07 AEDT`, its own `date`) -- the r2 kit
- Q8 answered NOT (a): the `OneContextId` helper is REMOVED (a restructure aimed at the query is a bypass in substance). New tool `fleet/state/s344/d2280/seat-tools-r2/apply2280r2.py` (sha256 `1ddb9469...`): stages `tests` 7, `s20` 2, `code` 14 replacements. The README's M1 limit now also says code scanning's two `cs/user-controlled-bypass` reports on the prompt page's start conditions (`Oxpd1/SignInRoutes.cs`, its HTTPS test and its one-header-line test) flag the same unbound start. `StartAsync` (lines 73 to 112) is byte for byte round 1's: the first changed line of `SignInRoutes.cs` is 120 (`git diff -U0`).
- Kept: M2 (S20, S21, `mStaleEnds`), M4 (S22, `mSurrogate500`), M3 named limit (S23, `mNoHostingFilter`), M1 named limit. Rows file `mutants_x131_r2.json` (3 rows, sha256 `e6542f34...`, the same bytes as the first prototype's 3-row file).
- **r2 prototype totals, MEASURED on a third clean clone of `cb5c60e8` (`lane/clone3`):** after `tests` Server.Tests `Total: 111, Errors: 0, Failed: 5` (S21 `Not found: "person0001@example.test"`; S22 x4 `Actual: InternalServerError`); after `s20` build `4 Error(s)`, 8 `error CS1501` lines; after `code` `0 Warning(s)`, `0 Error(s)`, `Total: 112, Errors: 0, Failed: 0`; `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal` (mStaleEnds Failed 2 S20 S21; mSurrogate500 Failed 4 S22; mNoHostingFilter Failed 3 S16 S23); `RULES: clean (889 files)`; `WORDS: clean (2 files)` over 278 added lines (40 removed) and the 319-byte commit message. The AFTER hashes were made by three applications (applycheck3, clone3; cmp equal 6 of 6); every second stage run REFUSES.
- **Predicted hosted totals for the head (UNCHANGED by amendment 2):** `--total 3472 --rules 889 --guard-linux 32 --guard-windows 33`; linux `succeeded: 3468`, windows `succeeded: 3451` (round 1's 3462 RELAYED + 10 rows; no file added).
- **FOR TUESDAY (in the kit):** the new PR's csharp analysis is EXPECTED to read `results_count` 2 (#4 and #5 at the lines round 1 wrote; PR 88 read 2, MEASURED); the PR does NOT land until the product owner rules Tuesday's card on #4 and #5.
- r2 sidecar: `stamp_check.py` 176 claims, 176 measured, rc 0 (46 marked `NOT A MATCHED OUTPUT`: commands, paths, `<...>` forms).
- Heavy jobs added for r2 (runner v3, slot 1, scratch clone3 only): restore 1, builds 3, executable runs 2, one mutants run (6 jobs). No slot held at 03:05. One stray scratch write outside my folder: `/tmp/sc.out` (a stamp_check output, 1 file).
- The text below this section is the first cut's report (amendment 1 era); where it mentions `OneContextId`, `authcalls.py`, 17 replacements, four mutants or Q8 (a), the r2 section above supersedes it.

---


# B2280 DRAFTER REPORT: kit `2026-11-30_B2280_SEAT-X131_oxpd2-n1-signin-round2.md` (lane N1 round 2 of 2, seat X131)

Drafter: Opus (claude-opus-5-5), read-only toward the project, for Tuesday s344. First `date` 02:13:31 AEDT 2026-11-30. **Amendment 1 (PR 88 cannot land: CodeQL alerts #4 and #5; new scope; new base `cb5c60e8`) was read at `Mon 30 Nov 2026 02:34:26 AEDT` by the drafter's own `date`**; the kit was re-cut to it. Last `date` before writing the outputs: Mon 30 Nov 2026 02:53:27 AEDT.

## BLUF
- The kit freezes the round in a drafter's edit tool (`<src>/apply2280.py`, stages `tests` 7, `s20` 2, `code` 17 replacements over 6 files), round-2 kit B2270's form, with a measured prototype. The seat writes no code: it applies, builds, runs, runs four frozen mutants (`<src>/mutants_x131.json`), the chain, commits once on `b2280/x131-n1-round2` cut FROM `cb5c60e8` (history: main, `cb5c60e8`, the round), pushes by sha, reads the hosted run.
- In code: M2, M4, and amendment 1's alerts #4/#5. Named limits: M1 and M3 (README and the comment; M3 pinned by cell S23).
- Measured on the final prototype (`<d>/lane/clone2`, a clean clone of `cb5c60e8`): after `tests` `Total: 111, Errors: 0, Failed: 5` (S21 by assertion, the stale user answered; S22 x4 500); after `s20` `4 Error(s)` (8 `error CS1501` lines); after `code` `0 Warning(s)`, `0 Error(s)`, `Total: 112, Errors: 0, Failed: 0`; `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`; `RULES: clean (889 files)`; `WORDS: clean (2 files)`.
- The HTTP-level M2 shape IS scriptable (the gate said not): `FakeEntra.Held` holds each code redemption; S21 is P3 over HTTP, red by assertion at `cb5c60e8`.
- CodeQL is NOT runnable here (MEASURED: `Bad CPU type in executable`, the C# extractor of CodeQL 2.27.4). The alerts' clearing is DERIVED from the query text and PREDICTED; the drafter's text list `authcalls.py` shows the one flagged call at `cb5c60e8` and none after. The new PR's csharp analysis is the real check (Q8 STOP-CLASS).

## M1 to M4 (and the alerts): fixed in code or named as a limit
| Item | Kit | Proof |
|---|---|---|
| M1 D14 wider reach | NAMED LIMIT (README (a) to (d); binding waits on the writer's record; no bounded in-lane fix, D4) | gate probes P1 to P1d (RELAYED) |
| M2 outcome bound to context, not state | FIXED IN CODE (D1: Complete/Cancel/Fail take the state; `Ending` matches `entry.State` ordinal) | S20 (red by compile at head), S21 (red by assertion at head), `mStaleEnds` MATCH |
| M3 filter yields to provider-scoped rule | NAMED LIMIT in README + ServerHost comment (D5, Tuesday's default; the drafter recommends it) pinned by S23 | S23 4 rows green at head by design (`providerdefault` MEASURED to leak too: a `Logging:<provider>:LogLevel:Default=Information` rule also re-enables), `mNoHostingFilter` MATCH (S16, S23) |
| M4 lone surrogate -> 500 | FIXED IN CODE (D3: catch `InvalidOperationException` with `JsonException`) | S22 x4 red at head, `mSurrogate500` MATCH |
| Alerts #4/#5 cs/user-controlled-bypass | FIXED IN CODE (D7: header rule in unconditional helper `OneContextId`; behaviour kept) | S01/S02/S19 green, `mOneContextUnchecked` MATCH (S02), `authcalls.py` 1 -> 0; CodeQL PREDICTED |

## What D7 changes (for the gate)
The query (`ConditionalBypass.ql`, `ConditionalBypassQuery.qll`, `SensitiveActions.qll` in the local pack, read) flags a user-controlled condition that `directlyControls` the basic block of a call to an `AuthMethod`, i.e. any method whose lower-case name holds `auth` or `login` (not `get%`/`set%`). The flagged call was the nonce format check `Oxpd1AgentRequest.IsAuthenticationContextId`, behind `if (!context.Request.IsHttps)` (#4, :75) and the short-circuit `lines.Count != 1 ||` (#5, :82). The helper runs the call on every path of its own method (`only = lines.Count == 1 ? lines[0] : null`; `IsAuthenticationContextId(null)` is false by reading `IsNonce`), so no request branch guards it. The check decides only a refusal; no sign-in is decided by the header before or after. This is a restructure the name heuristic reads differently, not a change of what is checked: the gate judges fix vs mask (Q8).

## Facts re-measured (instrument; control)
- Origin (`gh api -X GET`, 02:27:29): main `ca735b72`; open PRs 1 (88, head `cb5c60e8`); `matching-refs/heads/b2280` 0 (control `heads/b22` 19); `heads/b2259` one row `cb5c60e8`.
- PR 88 (02:34 onward): check runs at `cb5c60e8` include `CodeQL failure`; analyses `refs/pull/88/head` csharp `results 2`, python 0, actions 0; main csharp 0 (control). Open alerts on `refs/pull/88/head`: #5 :82 and #4 :75, high; main 0.
- `cb5c60e8`: tree `f6320caa`, `ls-files` 889; six BEFORE sha256 by `git show | shasum` (SignInFlow `361c89b2` equals X125's mutant pre-edit hash: an independent control).
- AFTER hashes: three independent applications (`clone2`, `applycheck`, `applycheck2`) `cmp` equal 6 of 6; second run of each stage REFUSES (7, 2, 17); `s20` before `tests` REFUSES.
- Server.Tests: head + `tests` 111/5 (exactly S21, S22 x4); final 112/0 (on both prototype clones).
- Mutants: first prototype (before amendment) 3 of 3 MATCH; final clone2 4 of 4 MATCH.
- Diff: 288 lines added, 43 removed; `SignInCellTests.cs` added only; `SignInFakes.cs` 1 removed (K4's signature line).
- `words.py` over the added lines and the commit message: `WORDS: clean (2 files)`; `--control` 13 of 13; `B2[0-9]{3}`, `X1[0-9]{2}` 0 (controls fired); `AllowAutoRedirect = true`, `DefaultRequestHeaders.Authorization`, `Console.Write`, `Thread.Sleep`, `Task.Delay` 0. Fixed before measuring: the fake's variable `gate` (hits words.py's class) renamed `waiter`.
- `repo_rules.py` over clone2 (no `--source-documents`; no `1_Project_Definition` in the lane): rc 0, `RULES-NOTE: R5 hash half NOT RUN ...`, `RULES: clean (889 files)`.
- `authcalls.py` over the Server's 15 `.cs` files: at `cb5c60e8` `AUTHCALLS: 2 calls, 1 in a method that reads the request with a branch before them` (SignInRoutes.cs:82 StartAsync); after `2 calls, 0 ...` (the call in `OneContextId`; the other is `PresetAuthorityHost` in `EntraOptionsOf`, configuration only, unchanged).
- Toolchain: `.tools/dotnet/dotnet --version` 10.0.404; gitleaks 8.30.1; `heavy-slots` `2\n`; panes `%0 tuesday`, `%755 Datasec/OXPd2-R355`; X131 in 1 briefs file (the commission), 0 project Briefs (underscore-aware, control fired); `<lane>` absent.

## D-decisions
D1 state binds the ending (Q1); D2 held token answers (test file only); D3 unreadable member fails the whole read (Q4); D4 M1 named limit (Q2); D5 M3 text + S23 (Q3; `form_post` is N5's; a post-configure guard is unmeasured and still loses to a wildcard rule); D6 nothing else; D7 unconditional helper (Q8).

## Q-questions for Tuesday (defaults)
- Q1 M2 shape: taken state passed. Alt: one-use ending token.
- **Q2 STOP-CLASS** M1: a, named limit. Alt b: wait on the writer lane.
- **Q3 STOP-CLASS** M3: a, text pinned by S23. Alt b: N5 `form_post` then re-draft; c: post-configure guard (unmeasured).
- Q4: whole read fails on an unreadable optional member. Alt: drop the member.
- Q5: cells S20 to S23 (S23 green at head by design). Alt: no S23.
- Q6: frozen tool + measured prototype. Alt: B2259's spec form.
- Q7: X131, `.tools/b2280-x131`, `b2280/x131-n1-round2`, READY +180, push +160, one G1 gate round 2 of 2, Opus.
- **Q8 STOP-CLASS** alerts #4/#5: a, the unconditional helper; the PR's csharp analysis must read 0 before landing (non-zero is a finding under the G-cap). Alt b: rename the Agents member (outside owned paths, frozen); c: a product-owner question first.
- Stamp note: PR 88 may stay open until the new PR exists (the kit allows open or closed-unmerged; merged is a STOP).

## UNMEASURED
- CodeQL on the round's code (local extractor cannot run); PR analysis reading 0 is PREDICTED.
- Whole-solution total (PREDICTED 3472 = 3462 RELAYED + 10), succeeded 3468/3451, guards 32/33 (RELAYED, no reference change), the hosted run, publishes, release guard: NOT RUN by the drafter.
- Windows leg of S21 (held answers, concurrency) and S23 (logging rules): macOS arm64 only.
- Console/event-log/Windows-service providers under provider-scoped rules; a wildcard category rule; other exception types in the Graph parse.
- How Microsoft Entra, Graph and a device answer (fakes only).

## Chain inputs
| Step | Inputs | From |
|---|---|---|
| 0 | kit, stamp slots | Tuesday |
| 1 | `<src>` (9 files + Tuesday's `heavy.py`), `<repo>` local values, origin `b2259/x125-n1-signin-route` at `cb5c60e8` | drafter scratch; repo; GitHub (exists, MEASURED) |
| 2 | six files at `<R1>`, `ci.yml` | Step 1 clone |
| 3 | `apply2280.py`, restored clone | Steps 1-2 |
| 4 | green tree, `mutants_c3.py`, `mutants_x131.json` | Steps 1, 3 |
| 5 | green tree, mutants undone | Step 4 |
| 6 | staged tree, `words.py`, `authcalls.py`, `commit-message.txt`, the seat's checks script | Steps 1, 5, 6 |
| 7 | commit, `origin/main`, `run_step.py`, `hosted3.py` | Steps 1, 6 |

## stamp_check
`stamp_check.py <kit> --init` wrote 191 TODO lines; all 191 replaced; `stamp_check.py <kit>` printed `stamp_check: 191 claims, 191 measured, 0 not measured`, rc=0. 124 lines are `grep -c -F` hits in the drafter's logs, prototype files, tools, the gate's files or the round-1 kit/STATUS; 17 hand-measured (gh api, git grep, --list, logs); 50 are marked `NOT A MATCHED OUTPUT` (commands, paths and `<...>` fill-in forms the seat types or writes). Spot-check those first.

## Outside-the-fences disclosure
- Wrote only: the kit, its `.measured` sidecar, this report (in `tuesday/briefs/`), and scratch under `fleet/state/s344/d2280/` (two clones of gate B2276's scratch clone; `seat-tools/` with `apply2280.py`, `authcalls.py`, `mutants_x131.json`, `commit-message.txt` and five byte copies of kit B2259's tools; lane logs; apply-check folders; a failed CodeQL database folder `lane/codeql/db-head`; kit draft and edit scripts). Nothing deleted.
- Heavy jobs via runner v3 (`df9add82`), one at a time, slot 1, in my scratch clones only (the commission allows builds/probes there): restores 2, builds 7, Server executable runs 5, two `mutants_c3.py` runs (3 + 4 rows: 14 jobs), one `codeql database create` (rc 2, refused by the machine). Load reached about 20 from another program at 02:29 and 02:44; the runner waited. No slot held at the end (`ls -d .tools/wave1*` matched nothing at 02:53).
- No write to the project folder, seat lanes, GitHub or Jira; `gh api -X GET` only under the project GH_CONFIG_DIR; git write verbs only in my scratch clones; no az; no Microsoft or device host; no Source_Documents; no 4_Credentials contents (deploy key existence by `ls` only); no cd; no mail, cards or board posts.
- Read gate B2276's `GateProbe.cs` and its `SignInFakes.cs` diff in `fleet/state/s344/g2276/probe/clone` (read only).
