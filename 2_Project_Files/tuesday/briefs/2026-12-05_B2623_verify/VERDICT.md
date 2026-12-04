# VERDICT B2623: G1 gate of X261 (Entra lane: owed 309, 302's README half, 295's sign-in half; kit B2620A), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks from `date`: started 08:51:33 AEDT, last GET 08:58:25 AEDT, written 08:59 AEDT on 2026-12-05.
Head `46e3ec22c79de7b85b8a5956c108e2490cebb034` on `b2620a/x261-entra-owed-302-309-295` (pull request 184: open, `mergeable` true,
`mergeable_state` `blocked` at 08:53:56 while its PR checks ran and `clean` at 08:58:25). One parent, `48fc19ca5c7549f58f80d890b1457fcdcb98e5c5`,
which equals `commits/main` at 08:53:56 and again at 08:58:25. GH_CONFIG_DIR was confirmed with `ls -d` only; I read no file in it. Tarballs of the head and
of `48fc19ca` are unpacked under `fleet/state/s403/d2623/{head,main}`. `diff -rq` lists exactly the eight paths of THE FILES.
`diff -ru` (`d2623/head.diff`, 279 lines) is the diff read below. GET `commits/46e3ec22`: 8 files, all `modified`, +108 -42.
The author and committer are both the project's datasec.com.au address. sha256 of the eight files: 8 of 8 equal THE FILES' AFTER column at the head, and
8 of 8 equal the BASE column at `48fc19ca`.

## Answers

1. **Yes: the buffer is cleared on every end of the read, and the copy is made first.** At the head, `DeviceCodeSignIn.cs:391` allocates the
   buffer and `:392`-`:426` is one `try`/`finally` whose `finally` (`:425`) zeroes the whole buffer. Nothing runs between the allocation and the `try`.
   The declared-length refusal (`:386`-`:389`) comes before the allocation, so no buffer exists on that path. The ends are:
   - normal end: `return buffer.AsSpan(0, held).ToArray();` (`:419`). C# evaluates the return expression, which makes the copy, before the `finally` runs.
   - named transport types: the inner catch (`:409`-`:412`) throws `TransportFailed`, and the outer `finally` then clears.
   - over the bound: `:414`-`:417` sits inside the outer `try`.
   - cancel: an `OperationCanceledException` matches no filter and passes through the `finally`.
   - any unnamed type: the same as a cancel.

   The method is `async`, so its state machine runs the `finally` before the task completes. No caller's code sees the exception before the
   clear (GENERAL KNOWLEDGE of the C# async lowering; not run). `SendAndReadAsync` (`:336`-`:380`) is unchanged: `:367` for a 200 and
   `:371`-`:378` for a 400/401, which catches `DeviceCodeException` only. Measured: RP-A (`s4-rpa-entra.log`) runs BASE's read with the new cells and
   gives `Total: 103, Failed: 2`, both DC18 rows failing at `DeviceCodeTests.cs(398)` "not cleared". The head is green: `s5-entra.log` `Total: 103 ... Failed: 0`.
2. **No: no exception now leaves as a different type than at BASE, and there is no catch-all.**
   - At BASE, the `OperationCanceledException` catch cleared the buffer and then ran `throw;`. At the head the same exception object propagates
     through the `finally`, so its type and its identity are both unchanged.
   - **Caller's cancel at start:** `SendAsync`'s `call.WaitAsync(..., cancellationToken)` throws, `:298` (`when (cancellationToken.IsCancellationRequested)`)
     runs `stop.Cancel()` and `ClearWhenDone`, and `throw;` rethrows. The abandoned read's `ReadAsync(stop)` throws an OCE, the `finally` clears, and the task ends
     canceled. `ClearWhenDone` (`:317`-`:334`) observes it. This is unchanged from BASE.
   - **Caller's cancel at poll:** `_delay.DelayAsync` (`:107`) or the same `SendAsync` path. `WaitAsync`'s `finally` (`:156`-`:159`) clears the prompt.
   - **A cancel below the code:** the OCE passes `ReadBoundedAsync` unchanged, and `:304` maps it to `TimedOut`, as at BASE.
   - Cells: DC12 (`:259`-`:270`, `ThrowsAnyAsync<OperationCanceledException>`, 1 request), DC16 (`:333`-`:345`, `TimedOut`, 25 bytes zero) and
     DC17 (`:351`-`:373`, `Refused` for a broken or over-bound refusal body) are unchanged lines, green at the head (`s5-entra.log`) and in the hosted run.
   - **Catch-alls:** the only `catch (Exception` forms in the file are `:221` and `:257`, which are filtered to JSON/argument types in the parsers, and
     `:409`, which is filtered to the three transport types. Nothing maps an unnamed type to `TransportFailed`, which matches S4's Q-A1 "No catch-all to TransportFailed".
3. **No: the `finally` cannot clear an array a caller holds.** `ToArray()` (`:419`) allocates a new array, and the `finally` zeroes `buffer` only. The returned
   copy is held by `Reply` (`:430`-`:437`), and its own `Clear()` runs in `StartAsync`'s `finally` (`:78`-`:81`), in `WaitAsync`'s finally (`:150`-`:153`)
   and in `ClearWhenDone`. `ScriptedBody.Written` aliases the working buffer by design (test-only), which is how DC16 and DC18 see the clear.
4. **The sentences are true at source, with the Info notes below.**
   - `DeviceCodePrompt.cs:6`-`:11`:
     - "No public member shows the device code": `_deviceCode` is private and `DeviceCode` is internal (`:44`); `ToString` is the fixed mask `:47`.
     - "only the polls of the one wait send it": `:116` is the one use, and a second wait throws `AlreadyUsed` before sending (`:97`-`:100`).
     - "byte copy ... cleared when that wait ends, whatever the end": `WaitAsync` has a `finally` at `prompt.Clear()` (`:156`-`:159`).
     - "two strings": `d.GetString()` at `:178` and `:216`.
     - never-waited prompt: there is no finalizer or `Dispose` (whole file read).
     - Its sibling `:43` ("all zero once the wait has ended") agrees, and so do `WaitAsync`'s summary `:89`-`:90` and the device-code README
       `:53`-`:54` and `:96`-`:98`. These are the same claims, and none of them disagrees with the others (B2609's m1 lesson checked within each file).
   - Device-code README `:13`-`:14`, `:61`-`:62`, `:66`-`:72` and `:99`-`:102`: true by the trace in answer 2. The one sentence elsewhere that is still wider than these is in another, unchanged file (I2).
   - `E/README.md:39`-`:40`, **"Nothing outside this module calls it yet": TRUE.** My census over the head tarball:
     - `/usr/bin/grep -rl -i devicecode` over `src`, `tests`, `build` and `.github` lists 8 files under `src/Datasec.Suite.Identity.Entra/` and 2 under
       `tests/Datasec.Suite.Identity.Entra.Tests/DeviceCode/`, and nothing else.
     - `-E 'device.?code'` outside the two lane folders hits only prose in `src/Datasec.Suite.Panel/README.md:86`, `Panel/Hub/README.md:39` and
       `SignIn/README.md:104`, plus a word list in `tests/Datasec.Suite.Panel.Hub.Tests/HubPageTests.cs:143`. None of them references a type.
     - `src/Datasec.Suite.Server`: 0 lines.
     - Positive control: `EntraTokenRefresher` over `src` gives 4 files, two of them in `src/Datasec.Suite.Server/`.
   - "a public client for the print registration resource": see I1.
   - `E/README.md:53`-`:54` and `EntraTokenRefresher.cs:7`-`:9`: true (answer 6). "The host sets one, the Graph resource's `.default`" is true by
     `src/Datasec.Suite.Server/Composition/LibraryWiring.cs:163` (`ExtraScopes = [GraphDefaultScopeOf(options)]`) and `:179`-`:180`.
   - `E/README.md:118` is a pointer only.
5. **The mutants are real, and each is red for the reason its cell names.** The mutants json, copied with `cat` into `d2623/tools/`, has sha256 `ef7f0bda...c318`,
   equal to the kit's. I re-made the mutants in Python over my head copy: each OLD occurs once at the head. The hashes are mNoClearAtEnd `9f1576b1 -> cef18fbb`,
   mOtherTypeAsTransport `9f1576b1 -> 1a30f1fe` and mRefreshBaseOnly `db20c6f3 -> fd049f46`, equal to the `applied` lines in `s5-mutants.out`. The `mb-*` logs
   show `Build succeeded`, `0 Warning(s)` and `0 Error(s)`, with the Entra dll rebuilt.
   - mNoClearAtEnd (`mt-`): red DC16 (`:344` "the bytes read before the cancel were not cleared") and DC18 x2 (`:398` "not cleared"),
     `Failed: 3`. This is the kit's DC16 DC18, red on the all-zero assertion as the cells name.
   - mOtherTypeAsTransport (`mt-`): DC18 `start` is `Expected NotSupportedException, Actual DeviceCodeException` "failed below HTTP", from
     `DeviceCodeSignIn.cs(411)`, which is the mutated catch, so the tested dll held the mutant. DC18 `poll` is `DeviceCodeException` "refused" from `WaitAsync` `:148`,
     exactly the kit's trace (the 400 branch swallows it as an empty body, then Refused). `Failed: 2`. This is the kit's DC18.
   - mRefreshBaseOnly (`mt-`): E23 `graph` fails at `EntraTests.cs(723)`, with `Actual "...offline_access"` against an expected value with the `.default`. `Failed: 1`, and the `none` row
     stays green because there `Scope == BaseScopes` by `EntraOptions.cs:83`. This is the kit's E23.
   - `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal`. Clocks (`gate.log`) are in step order, s1 08:31:25 through s6-rules 08:40:58, with every lock taken after 0 waits.
6. **E23: yes.** At the head `EntraTokenRefresher.cs:45` sends `_client.Options.Scope`. `EntraOptions.cs:83` gives `BaseScopes`
   (`"openid profile offline_access"`, `:15`) when `ExtraScopes` is empty, and otherwise `BaseScopes + " " + string.Join(' ', ExtraScopes)`. The sign-in sends the same text
   (`EntraSignIn.cs:106`, `:165`). E23 (`EntraTests.cs:705`-`:728`) builds its own options, with `[]` or `["https://graph.example.test/.default"]`, and asserts the
   exact `scope` form value for both rows, 1 request and the subject. It was green in `s5-entra.log` and in the hosted run, and the mutant shows it is not vacuous. The refresher's code is unchanged by the diff
   (only its summary changed), so E23 pins BASE behaviour, as the kit intends.
7. **Hosted run and PR 184:** see CHECKS. Lane `s8-hosted3.out`: run 47431088558, every job attempt 1, linux and windows `total: 4952` x2,
   skipped 4/21, failed 0, guards 48/49, rules `Ran 159`, floor 159, `RULES: clean (1122 files)`, ending `HOSTED 46e3ec22...: PASS`. CELL-WATCH counts 0 in all four
   job logs (positive control: `total:` counts 3 in each of the linux and windows logs). The census by `grep`: indented `[Fact` 27 -> 27, `[Theory` 13 -> 15, `[InlineData(` 72 -> 76,
   so 99 -> 103, which equals `s1-entra.log` and `s5-entra.log`.

**PR 184 title and body against the diff.**
- Title: "OXPd sign-in: the device-code body read clears its buffer on every end; the prompt summary, READMEs and refresh scope
  sentence say what the code does". This is true (answers 1, 4 and 6), and it claims no item closed.
- Body: the full commit subject, which equals `commits/46e3ec22` message line 1. Its claims are true: the read clears on every end, "an exception of a
  type it does not name among them", the READMEs say "where the device-code sign-in is built", and "the refresh's scope sentence names the extra scopes".
- The compare link names `48fc19ca...46e3ec22` (correct). "Seat hosted line: HOSTED 46e3ec22...: PASS" equals the lane log's last line.
- `pulls/184`: additions 108, deletions 42, changed_files 8, commits 1. I found no claim that the diff does not make true.

## CHECKS

`commits/46e3ec22.../check-runs` read by GET at 08:58:25 AEDT: 12 rows, **all `completed success`**.
- Push run `47431088558` (suite 128264724883): linux, windows, rules, secret-scan.
- Pull-request run `47432561895` (`ci`, event `pull_request`, attempt 1, `completed success` at 08:58:21): linux, windows, rules, secret-scan. At 08:53:56 and 08:55:04 its linux and windows were still `in_progress`.
- Dynamic CodeQL `47432556962` (`PR #184`, attempt 1): Analyze (actions), (python) and (csharp), all success.
- `CodeQL` (github-advanced-security): success, "No new alerts in code changed by this pull request". At 08:54:09 it read `completed neutral`, "1 configuration not found",
  while Analyze (csharp) was still in progress, and it turned success when that finished.

`pulls/184` at 08:58:25: `mergeable` true, `mergeable_state` `clean`.
**CHECKS: 12 of 12 success at Sat 5 Dec 2026 08:58:25 AEDT.**

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| I1 | Info | `src/Datasec.Suite.Identity.Entra/README.md:39`-`:40` | "a public client for the print registration resource": the code takes ANY https origin as the resource (`DeviceCode/DeviceCodeOptions.cs:28`-`:42`, scope = origin + `/.default`). The sentence states the purpose, and its sibling README says the same (`DeviceCode/README.md:3`-`:5`, `:25`, `:81`). That the code does not bind the resource is BACKLOG 302's M4, owed to the host's wiring (OUTSIDE THE FRAME (i)). | No action this round. When 302's M4 lands, word the line as "the resource the host passes (the print registration resource)" or bind it in code. |
| I2 | Info | `DeviceCode/DeviceCodeException.cs:35` (unchanged, not in the diff) | "The one failure type of the device-code admin sign-in". The device-code README now narrows its own sentence to "Every failure this code finds" (`:66`) and names the cancel and unnamed types that leave as they are (`:70`-`:72`, `:99`-`:100`). The summary was equally wide at BASE (OCE and unnamed types already left), and it is in a different file from the README's narrowed sentence. | Record. The next change to that file should narrow it to "the one failure type this code throws". |
| I3 | Info | `DeviceCodeTests.cs` DC16, DC17, DC18 | Of the five ends that the `finally`'s comment (`DeviceCodeSignIn.cs:423`-`:424`) lists, a cell reads the working buffer after only two: the cancel below (DC16) and the unnamed type (DC18). The normal end, the transport failure (DC17 `broken` asserts the reason, not `Written`) and the over-bound end are pinned by no cell. `ScriptedBody` has no ending that completes normally. By source, one `finally` covers all five (answer 1), so B1 holds; a future restructure (a clear in a catch only) would escape for those three ends. | No action. Optional later cell: a ScriptedBody end that returns 0 after the first read, then assert `Written` is zero after a successful start. |
| I4 | Info | DC12 (`DeviceCodeTests.cs:259`-`:270`) | No cell drives the CALLER's cancel during a body read: DC12 cancels in the delay before the first poll (1 request, no read), and DC16's cancel is "below the code". I traced the start and poll paths by source (answer 2): they are unchanged from BASE. | Recorded. |
| I5 | Info | `DeviceCode/README.md:61`-`:62`, `:101`-`:102` | "every body buffer [is] cleared ... whatever ends the read" and "the read left behind ... clears its buffer as it ends". A host stream that ignores cancellation may never end, and then the abandoned buffer is never zeroed (it is collected). "(see Limits for when)" points at this; never ending is the limit's edge, and it is not stated. This is 309's third clause, which the kit names (Q-A4). | Record for the records lane's call on 309. |
| I6 | Info | `DeviceCode/README.md:71`-`:72`, `:99`-`:100` | The two sources of unnamed exception types it names are "the host's handler or ... the answer's stream". The host-injectable `IDeviceCodeDelay` (`DeviceCodeSignIn.cs:45`, `:107`) and `TimeProvider` can also throw a type that leaves unchanged; no body bytes exist on those paths, so nothing uncleared follows. | No action. |
| I7 | Info | STATUS `1_Project_Definition/Briefs/2026-12-05_B2620A_X261_STATUS.md:186` | "Fixed: owed 309 (finally + texts) ..., as framed". 309's third clause is named in a Limit, not changed. FOR RECORDS (`:178`) correctly leaves the close to the records lane. | Records lane: do not tick 309 on this line alone. |

Counts: Blocker 0, Major 0, Minor 0, Info 7.

## FOUND / TESTED / HOW

- **FOUND:** one commit of eight `M`-only files on `48fc19ca`, each byte-equal to the kit's AFTER column. `ReadBoundedAsync` clears its working buffer in one
  outer `finally` on every end, the returned copy is made before the clear, and the copy is a separate array. No exception type changed on any path, and there is no catch-all.
  The prompt summary and both READMEs are true at source, including "Nothing outside this module calls it yet" by my own census. E23 pins the refresh's scope text with
  and without an extra scope. The three mutants and RP-A are real and red for their named reasons. Hosted PASS. PR 184: 12 of 12 checks success, CodeQL with no
  new alerts, and title and body true. Seven Info findings, none a fix-round item.
- **TESTED (read-only):**
  - Records: the commission, B2603's Limits, and the B2599 VERDICT (form only). Kit B2620A whole, including its Stamp S1 to S8. STATUS whole. BACKLOG 295, 302 and 309 whole (awk).
  - Diff and source: the diff whole. At the head: `DeviceCodeSignIn.cs:1`-`:170`, `:170`-`:440`; `DeviceCodePrompt.cs` whole; `DeviceCode/README.md` whole;
    `E/README.md:1`-`:60`, `:105`-`:121`; `EntraTokenRefresher.cs:30`-`:64`; `DeviceCodeOptions.cs:1`-`:80`; `DeviceCodeException.cs:30`-`:45`;
    `DeviceCodeFakes.cs:60`-`:160`; DC12, DC16, DC17, DC18 and E23; `LibraryWiring.cs:120`-`:185`; scope lines of `EntraSignIn.cs` and `EntraOptions.cs`.
  - Lane logs: `mb-*`, `mt-*`, `s4-rpa-entra`, `s4-rpa-build`, `s5-mutants.out`, `s1-entra`/`s5-entra` tails, `gate.log`, `s8-hosted3.out`, and CELL-WATCH counts of the
    four hosted job logs.
  - GETs: `pulls/184`, `commits/46e3ec22`, `commits/main` (twice), check-runs (three reads), `actions/runs?head_sha`, `actions/runs/47432561895`.
- **NOT TESTED:**
  - No build, test or mutant run of my own (no dotnet, per the commission). The async-lowering ordering of the `finally` against callers is GENERAL KNOWLEDGE.
  - The PR run's job logs (I read conclusions only); the local publishes and guards beyond STATUS and the lane's hosted logs; CodeQL beyond its check-runs.
- **HOW:**
  - `gh api -X GET` under OXPd's GH_CONFIG_DIR, with the tarballs into `fleet/state/s403/d2623/`.
  - `diff -rq`/`-ru`, `shasum -a 256`, `awk`/`sed -n`, and `/usr/bin/grep -i` with positive controls.
  - `python3 -I` only over my copies in `d2623/tools/` (the mutant re-make), and a Monitor poll of the PR run.
  - Nothing written in any project; no credential file opened; the lane folder was read only.

GATE B2623-X261: GO WITH FINDINGS
