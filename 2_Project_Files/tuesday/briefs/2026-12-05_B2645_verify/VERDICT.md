# VERDICT B2645: Opus gate of X274 (kit B2643: Mailflow new-message outcome cells; closes gate B2641 m2 and m1 once landed), round 1 of 2, PR 192, NOT LANDED

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 17:03:32 AEDT, last GET 17:14:08 AEDT (`pulls/192`, `commits/main`, check-runs, PR 193),
written about 17:20 AEDT 2026-12-05. Head `439ed6bd46eca72b0b94f952e2258515f738b94f` on `b2643/x274-mailflow-send-outcome-cells`
(PR 192 open, not draft, 1 commit, +46 -5, 2 files). One parent `4d75e7a5`.
**Main moved during this gate:** `4d75e7a5` at 17:03:50; **`b1aeb527` at 17:13:58** = the squash of PR 193 (lane X270, merged 06:12:02Z = 17:12:02 AEDT, one parent 4d75e7a5, 7 files, `PN/**` and `PT/**` only). Head vs the new main: ahead 1, behind 1.
`mergeable` true; `mergeable_state` `blocked` at 17:03:50 (checks running), `unknown` at 17:13:58 (recomputing after main moved), **`clean` at 17:14:08**.
I confirmed GH_CONFIG_DIR with `ls -d` only and read no file in it. Tarballs of the head, base 4d75e7a5, PR 193's head fc469dff and the new main b1aeb527 were fetched by `gh api -X GET .../tarball/<sha>` into `fleet/state/s418/g2645/{head,base,x270,main2}`.
`diff -rq` base..head lists exactly the 2 owned paths; `evidence/head.diff` (`diff -ruN`, 46 added, 5 removed) read whole.
Read whole: this commission; the B2641 commission and VERDICT (the form); kit B2643 (226 lines, Stamp S1 to S8, FOR TUESDAY); X274's STATUS (186 lines); ANSWER-1 and ANSWER-2; the PR 192 body (31 lines).
Read at head: `MailflowRoutes.cs:1`-`:36`, `:184`-`:292`; `MailComposer.cs:40`-`:130`, `:205`-`:317`; `MailComposeException.cs` whole; the fake `AppGraph` (`PanelAppRouteCellTests.cs:662`-`:728`, `:840`-`:880`, `:1040`-`:1051`); `GraphClient.cs:478`-`:492`; `PanelMailComposeCellTests.cs:1`-`:60`, `:120`-`:262`; `PanelRouteCellTests.cs:120`-`:175`, `:218`-`:246`, `:441`-`:480`; `PanelShell.cs` (body class, linked stylesheet); kit B2636E's THE FILES and THE OWNED PATHS.
In the OXPd checkout I used no git verb; I read the lane's logs and STATUS only. I took and touched no `wave1-heavy.lock.d*` folder.

## Answers: THE GATE BRIEF (kit FOR TUESDAY)

1. **E01 is a comment and nothing else.** The product file's changed lines are one removed and one added `///` line; with every `///` line taken out, BASE and head are equal (True; planted non-comment control: False). Both files 371 lines. The head blob hashes `8f7e903f...0eb0` = THE FILES AFTER (`evidence/e01_comment_only.out`, `q1_hashes.out`). The seat's C2 PASS stands (STATUS CHECKS).
2. **`createnoid` reaches `MalformedDraft`, not an earlier refusal.**
   - Path: the fake answers the create `Refused(201)` = status 201 with `{"error":{"code":"synthetic"}}` (`PanelAppRouteCellTests.cs:862`, `:1050`). 201 is the layer's success (`GraphClient.cs:485`), so no `GraphCallException`. `ReadDraftId` finds no `id` and `CreateDraftAsync` throws `MalformedDraft` (`MailComposer.cs:53`). That is the route's first catch (`MailflowRoutes.cs:256`-`:258`) to `OutcomeOf` and NotSent.
   - The cell's controls rule out the other NotSent sources: exactly ONE request after `before` (`POST me/messages`), its body holds `Subject 0001`, 0 sends, 0 deletes. A refused send needs a send, and the create403/create500 paths answer 403/503, not 200.
   - Measured: under `mMalformedAsSent` and under my `gMalformedAsMay`, MC05 `createnoid` goes red at `:195` (the NotSent page line), never at a control.
3. **The reflection read is the route's real table.**
   - MC07 takes `OutcomeOf` by name, `NonPublic | Static`, parameter `[typeof(MailComposeFailure)]`, and asserts `ReturnType == MailSendOutcome`. The only method of that name is `MailflowRoutes.cs:284`, also called at `:258`.
   - Measured: both of the gate's mutants of that table turn the MC07 row of the mutated arm red at `:257`.
   - Measured: my `gRenamed` (OutcomeOf -> OutcomeFor, both sites) turns all 5 MC07 rows red at `:251` (`Assert.NotNull`): a rename cannot leave MC07 silently green.
4. **The 5-value control makes a new kind a visible decision.** Measured: my `gSixthKind` (a sixth `MailComposeFailure` member, appended) builds clean, because the route's `_ =>` arm takes it silently. It turns all 5 MC07 rows red at `:255` (`Assert.Equal(5, ...)`), and nothing else goes red (Total 595, Failed 5).
5. **Each mutant's red ends at the outcome assertion, and the paired rows stay green.**
   - Seat logs: `mt-mMalformedAsSent.log` [FAIL] 2 (MC07 MalformedDraft at `(257,0)`; MC05 createnoid at `(195,0)`). `mt-mDefaultArmAsSent.log` [FAIL] 1 (MC07 DraftSpent at `(257,0)`). CELL-WATCH 0 in both.
   - Paired greens by `/usr/bin/grep -c -i -F`: `send400` 0, `SendRefusedDraftDeleted` 0, `SendRefusedDraftKept` 0, `SendOutcomeUnknown` 0, MC05 in the DefaultArm log 0. Controls: createnoid 1, MalformedDraft 1, DraftSpent 1.
   - The json rows equal gate B2641's `g2641_extra.json` rows in path, OLD and NEW (True x3 each). OLD occurs once at head and NEW 0 times. Applying each row to the head file gives exactly the after-hashes in `s5-mutants.out` (`9eefb427...`, `67313ab3...`) (`evidence/mutants_reread.out`).
   - **I re-ran both rows myself** on the exact squash tree (see Q3), with the same reds at the same lines (`evidence/g2645_extra_mutants.out`).
   - The second stack frame `(207,0)` under MC05 is not "the method's end": `:207` is `Assert.Equal(0, sends);` in the default arm. It is the async rethrow frame's line mapping, not a red at a control (I3).
6. **Every value in the cells is synthetic.**
   - Added lines: email 0, URL 0, GUID 0, IPv4 0, non-ASCII 0, logging calls 0, sleep/env/platform 0, raw strings 0. Planted controls fire for each (`evidence/added_scan.out`). The 4 long-token hits are identifiers.
   - The values used are the landed `Subject 0001`, `graph.example.test` and the status 201.
   - MC07 returns `Task.CompletedTask` without `async` and carries `Timeout = HostRig.CellTimeoutMilliseconds`. `CellBoundTests.B01` was green in every run.
7. **Hosted run and CodeQL:** see CHECKS.

## Answers: the commission's questions

1. **ANSWER-2's substitution lost nothing.**
   - The head's GitHub blob ids (`contents` API) equal `git hash-object` of the tarball files: `e61970b6...` and `195f9d31...`, equal True x2. Their sha256 are `8f7e903f...0eb0` and `dede2ab0...788f` = THE FILES AFTER, 2 of 2. Control: one byte added gives `65e5e6a9...`, which differs.
   - The kit's `x274_b2643_expected.diff` (sha256 `c966c510...` = THE TOOLS) applied by `patch -p1` to copies of the BASE files: rc 0, `cmp` equal to the head files (rc 0 x2). Negative control: a dry-run onto head copies refuses (rc 1, "previously applied").
   - Moreover, my `diff -ruN` gives the SAME ordered +/- lines as the expected diff (51 = 51, ordered equal True, multiset True; planted control False). Only git's diff slides the repeated `break;`. Byte equality is the stronger proof (`evidence/q1_*.out`).
2. **R03: this lane cannot reach it, and Tuesday's reading holds (with one correction of detail).**
   - Reach: `PanelRouteCellTests.cs` is byte-equal at base and head. Names R03 uses (`PanelDevices`, `RootPage`, `BrowsePage`, `PanelShell`, `OneDriveBrowse`, `PanelRouteCellTests`) occur 0 times in the lane's two files (control `MailComposePage` 5). The product change is a comment.
   - Reading: `:151` passed, so the body's class is `p-s`. The stylesheet is linked, not inlined (`PanelShell.cs:62`), so a Standard body holds no `p-l` of its own. `:152` counts the bare 3-character `p-l` over the whole body, and `:153` equals the page built with the session's handles.
   - The per-session values are the two entry handles (`session.AddHandle`, 16 random bytes, 22 base64url characters, `PanelSessions.cs:149`, `:125`), not the session key: `BrowsePage.Render` takes no key. The base64url alphabet holds `-`.
   - Simulated (Python, 2,000,000 handles): 6.1e-05 per handle hold `p-l`, about 1 red in 8,200 R03 runs. The failure's `Actual: 1` fits one such handle. The body was not logged, so this is DERIVED/SIMULATED, not measured on that run.
   - **The same latent shape is at `PanelRouteCellTests.cs:241`:** `Assert.DoesNotContain("p-c", body)` over the sign-out ask page, which carries the session key (`SignOutPage.RenderAsk(rig.KeyOf(cookie))`, 43 base64url chars) (m1).
   - What a fix would test: that no element carries the Large (or Compact) profile class, decided by markup, not by random text. For example `Count(body, "class=\"p-l\"") == 0` (or drop `:152`, since `:153` already pins the whole page at Standard), and the same for `:241`.
   - Its control: a mutant drawing the unknown device at Large must still turn R03 red, and a planted handle holding `p-l` must not.
3. **The lanes are disjoint, and the squash tree is already tested.**
   - By path: compare 4d75e7a5...439ed6bd has 2 files and compare 4d75e7a5...fc469dff has 7 files (`PN/` x4, `PT/` x3). The intersection is 0 and they share no directory (control: self-intersection 2).
   - PR 193's changed lines name `Mailflow`/`MailCompose`/`OutcomeOf` only in `PN/README.md` (5 doc lines). Its `.cs` changes have 0 such lines. `PanelStyle`/`lst-full` occur 0 times in `ST`. `Panel.Tests` references only `Datasec.Suite.Panel`.
   - **PR 193 has since landed (b1aeb527).** I built the merged tree, head plus PR 193's 7 files. It equals new main b1aeb527 plus this lane's 2 files exactly (`diff -rq` main2..merged: these 2 files only), so **it is PR 192's squash tree**.
   - Results on that tree: locked restore rc 0; build `0 Warning(s)`/`0 Error(s)`; Server.Tests `Total: 595, Failed: 0`; Panel.Tests `Total: 170, Failed: 0`. The 5 mutant rows each ran the Server.Tests executable whole with only their expected reds (`evidence/g2645_extra_mutants.out`). A whole-solution run after the rebuild gave `total: 5056`, Server.Tests 0 reds, and 145 Lab reds of this shell's environment, not a lane path (NOT TESTED, `evidence/merged_solution.out`).
   - **Neither squash needs a re-run for the other.** PR 193 is already on main. PR 192's hosted runs tested the merge onto 4d75e7a5, and its tree on b1aeb527 is green locally above. Main's push run after landing is the confirmation; expect `total: 5056` (5048 + 6 + 2: PR 193's two rows; 5056 matches my run).

**PR 192 body against the diff and STATUS.**
- True: the pr_body_facts block (per-file counts and hunk lines match `head.diff`; the `192-202` placement is git's slide of `break;`). The four "Seat's results" lines are copied verbatim from STATUS (True x4). "Base 4d75e7a5 = main at the time of writing" was true until 17:12. "The one product-file line is a `///` comment" is true.
- Not said: the recorded `s4-solution` red of R03 (ANSWER-1). The body quotes only the green `s6-solution` (I4). The body carries the word `Seat` (I5).
- Commit: subject 269 characters, ASCII, starts `Panel Mailflow:`, = PR title. The message is the subject and one `Co-Authored-By` line. Ids 0 (control fires). Author and committer are on the company domain.

## CHECKS

- **CHECKS: 12 of 12 success at 17:10:22 and 17:13:58 AEDT** (`evidence/checks2.json`, `last_get.out`):
  - push run 47485299145 (linux, windows, rules, secret-scan);
  - pull_request run 47486897381 on `d75c22a Merge 439ed6bd... into 4d75e7a5` (the same four);
  - CodeQL Analyze (actions), (python), (csharp);
  - `CodeQL` (github-advanced-security) success, "No new alerts in code changed by this pull request".
- PR run job logs: linux `total: 5054` x2, `failed: 0`, `skipped: 4`, GUARD 48/46; windows `total: 5054` x2, `failed: 0`, `skipped: 21`, GUARD 49/47; rules `RULES: clean (1127 files)`, `Ran 161 tests`, `UNIT-TEST FLOOR: ran 161, floor 161`; secret-scan `no leaks found` x3 with its planted controls firing. `0 Warning(s)`/`0 Error(s)` (`evidence/pr_joblogs.out`).
- At 17:03:50 the CodeQL check read `completed neutral` "1 configuration not found" while the analyses ran (`evidence/checks1.json`). It was success by 17:10:22 (I6, transient, as B2641's I7).
- Code-scanning analyses on `refs/pull/192/head`: csharp, python, actions, `results_count` 0 each, commit 439ed6bd. Open alerts on the PR ref: 0. Main's: 0 (no positive control available).
- Mergeable state: **`clean`** at 17:14:08 (after main moved).

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor (outside the lane) | `PanelRouteCellTests.cs:152` (R03) and `:241` | Bare substring counts of a profile class over bodies carrying random base64url values (two 22-char handles; the 43-char session key). Simulated: about 1 in 8,200 R03 runs red with a right page; R03 was seen red once (X274 `s4-solution`). Not reachable from this lane. | Records only. A later test-only lane: match the class attribute (or drop `:152`), same at `:241`, each with a mutant (unknown device at Large) and a planted handle control. Not a fix-round item for PR 192. |
| I1 | Info | Main moved | PR 193 landed at 17:12; head is behind 1. The squash tree was built and run green locally (Server 595, Panel 170, 5 mutant rows as expected). Mergeable `clean`. | Land by squash pinned to 439ed6bd; read main's push run (expect total 5056). |
| I2 | Info | MC07 coupling (Q-D2, intended) | Measured: rename gives red at `:251`; a sixth kind gives red at `:255`; each is a control red, so a STOP question, never a product edit. | No action. |
| I3 | Info | STATUS THE MUTANTS | "`(207,0)` is the method's end frame": `:207` is the default arm's `Assert.Equal(0, sends)`; it is the async rethrow mapping. The first frame `(195,0)` is the real red. | Words only. |
| I4 | Info | PR 192 body | It does not mention the recorded R03 red of `s4-solution` (ANSWER-1); it quotes only the green `s6-solution`. | Optional: one line at landing. |
| I5 | Info | PR 192 body | It carries the word `Seat`. The commit message is clean. | Pick the squash message (subject + `Co-Authored-By`) at landing. |
| I6 | Info | CodeQL check-run | `neutral` "1 configuration not found" at 17:03:50, success by 17:10:22. | No action. |

Counts: Blocker 0, Major 0, Minor 1, Info 6.

## DEVIATIONS (mine)

- **D1:** the merged tree's FIRST Server.Tests run started in the same shell command as an `uptime` that printed load1 **23.69** (over the commission's 20). The command did not hold the run back. Its result (`Total: 595, Failed: 0`) is backed by later whole runs at load1 6.0 to 9.8: 5 mutant rows (only the expected reds) and the rebuilt solution run (Server 0 reds). After D1, every run checked load before starting.
- **D2:** my mutant runner restored the sources after each row but did not rebuild, so whole-solution run 2 ran the last mutant's binaries (2 Server reds = exactly `gMalformedAsMay`'s). I discarded it, rebuilt and ran again (run 3, Server 0 reds). Recorded in `evidence/merged_solution.out`.
- Nothing deleted. Scratch copies only. No write in any project, no GitHub, Jira, mail or board write.

## FOUND / TESTED / HOW

- **FOUND:**
  - One commit on 4d75e7a5, exactly 2 owned paths, byte-equal to THE FILES AFTER.
  - E01 is comment-only. `createnoid` reaches `MalformedDraft`. MC07 reads the real table, and its controls catch a rename and a new kind.
  - The gate's two mutants MATCH, at the outcome lines, with paired greens green.
  - Synthetic values only.
  - 12 of 12 checks, CodeQL success, 0 alerts, mergeable `clean`.
  - The squash tree over the new main is green.
  - One latent flake outside the lane (m1).
- **TESTED:**
  - On the scratch squash tree (b1aeb527 + the 2 files): restore `--locked-mode` rc 0; build 0/0; Server.Tests 595/0; Panel.Tests 170/0.
  - 5 mutant rows: the kit's 2, plus `gSixthKind`, `gRenamed` and `gMalformedAsMay`. All behaved as predicted, each undone equal True.
  - Hash, blob, patch-apply and multiset compares; the added-line scan; the R03 handle simulation; the path partition; PR job logs; code scanning.
- **NOT TESTED:**
  - Lab.Tests in my shell (145 environmental reds; Lab references no path of either lane; the cause is UNMEASURED: `dotnet` is not on this shell's PATH).
  - The hosted run on b1aeb527 + this head (not run by GitHub until landing).
  - The seat's publishes, guard, unittest, rules and gitleaks: not re-run here (STATUS and hosted read instead).
  - R03's failing body (not logged).
  - Any real device, tenant or Graph answer (the 201-with-no-id is the cell's ASSUMPTION, UNMEASURED against Microsoft Graph).
- **HOW:**
  - `gh api -X GET` under OXPd's GH_CONFIG_DIR.
  - `diff -rq`/`diff -ruN`, `shasum -a 256`, `git hash-object` on scratch files, `patch -p1` on scratch copies, `cmp`, `sed -n`, `/usr/bin/grep -i` with controls.
  - `python3 -I -B` over my copies.
  - The drive-local dotnet 10.0.404 in `fleet/state/s418/g2645/merged` only, with `TMPDIR` and `DOTNET_CLI_HOME` there, and `uptime` before runs (see D1).
  - Evidence is in `evidence/` with `SHA256SUMS`.

GATE B2645-X274: GO WITH FINDINGS @ 439ed6b
