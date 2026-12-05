# VERDICT B2651: Opus G1 gate of X271 (kit B2636F, lane F: the Universal Print pick page's release form reader and page texts), round 1 of 2, PR 195, NOT LANDED

**Made before the commission was read: nothing.** `2026-12-05_B2651_verify/` and `fleet/state/s421/g2651/` were both absent at 19:26:22 (`ls` rc 1). I created them at 19:26:22, after reading the commission whole.

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 19:26:22 AEDT, last GET 19:33:22 AEDT (`evidence/last_get.out`), written about 19:35 AEDT 2026-12-05.
- Head `99a3e01bb675a8d28e7b59a979c0fdb7aa3208e1` on `b2636f/x271-oxpd2-up-release-form-and-page-texts`: PR 195 open, not draft, 1 commit, +145 -12, 5 files, one parent `c60fb985`. Author and committer on the company domain. Message: subject `OXPd panel: ...` (285 chars, ASCII) + the one `Co-Authored-By` line.
- Main `47a92982` at 19:26:36 and 19:33:22 (did not move during the gate). `compare main...99a3e01b`: `diverged`, ahead 1, behind 1, 5 files. `compare c60fb985...47a92982`: 6 files, all under Adapters.Oxpd1 / Lab and their tests.
- `mergeable` true; `mergeable_state` `blocked` at 19:26:36 (PR run in progress), **`clean` at 19:33:22**.
- GH_CONFIG_DIR confirmed with `ls -d` only; no file in it read. Tarballs of head `99a3e01b`, main `47a92982` and base `c60fb985` fetched by `gh api -X GET .../tarball/<sha>` into scratch.

**Read whole:** this commission; the B2650 commission and VERDICT (the form); kit B2636F (240 lines, two pages); X271's STATUS (201 lines); the PR 195 body; `evidence/head.diff` (`diff -ruN` base..head, 145 added, 12 removed).
**Read at head:** `HeldJobsPage.cs` `:1`-`:115`; `UniversalPrintLayout.cs` whole; `AutoReleaseConfirmPage.cs` whole; `PanelHtml.cs` `Handle`/`IsHandle`; every `href=`/`action=` in `A/*.cs`; `PanelPaths.cs` `Apps`/`SignOut`; `PanelShell.cs` links; the mutant json; the seat's `s3-cm-*.log`, `mt-*.log`, `s3-compile-pass.out`, `s8-hosted3.out`, `logs/hosted/*`.
**Limits kept:** no git verb in any OXPd checkout; no write in any project folder; no `wave1-heavy.lock.d*` touched (none existed at 19:27:46); no device, printer or `192.168.8.157` call; no GitHub/Jira write, no mail, no board post; nothing deleted; no `cd`.

## Answers: THE G1 BRIEF (kit FOR TUESDAY)

1. **No form the page can write releases a job the user did not press or tick.** The page writes one form (`HeldJobsPage.cs:51`): hidden `key`, per row a `pick` checkbox and a `job` submit button, each with that row's handle (`UniversalPrintLayout.cs:35`), and Print selected with **no name** (`:58`), so it posts no `job`. Two shapes reach the reader: (a) a row's Print: exactly one `job` (the pressed one) plus 0..rows ticks, released = that job only (`ReadRelease` `jobs.Count == 1` branch never reads `picks`); (b) Print selected: no `job`, released = the ticks in posted order, or null with no tick. With U36 in force the page's handles are distinct, so (b) never hits the twice rule. Exception, UNMEASURED: implicit submission (I3).
2. **A form the page cannot write releases nothing, within what a pure reader can see:** two or more `job`, a `job` or `pick` that is not a handle, null, empty or 129 chars, a tick twice (ordinal), more than 6 ticks, nothing posted: each null (U38 6 rows, U39). It CAN release for posted values that are well-formed handles the page did not draw (a crafted `job=J9`, or 2-6 ticks posted against a Compact 1-row page, I2): only the host's handle table can refuse those (OUTSIDE THE FRAME (i)); the summary and README say so.
3. **A row's Print's win is pinned by a ticks-win mutant.** `mPicksRead` (`jobs.Count == 1 && picks.Count == 0`) reds U37 rows `J1 J3`/`J2` and `J/1 J/1`/`J2` (seat's `mt-mPicksRead.log`, 2 `[FAIL]`, Total 80).
4. **A handle given twice cannot render.** `Render` adds each checked handle to an ordinal set and throws `ArgumentException(..., nameof(view))` before the rows check and before the `StringBuilder` (`:29`-`:37`, `:44`). U36 pins throw + `ParamName`, `J1`/`j1` = 2 rows, `J 1` = BadHandle; `mHandleTwice` and `mHandleCaseFolded` each red U36.
5. **No rendered byte changes.** The diff's removed lines are 11 summary/README lines and `PanelHtml.Handle(job.Handle);` (replaced by the same call inside `handles.Add(...)`); no string, markup or `UniversalPrintStrings.cs` line is touched (`diff -rq` base..head lists only the 5 files). U01-U35 green on the squash tree (UP exe 80/0, Common 61/0).
6. **Each changed sentence is true at head:**
   - Paths summary/README: the pages link `PanelPaths.Apps` (`PullPromptPage.cs:22`, `RegistrationRequiredPage.cs:28`), `PanelPaths.SignOut` (`ReleaseResultPage.cs:20`), and the shell's stylesheet/script/sign-out (`PanelShell.cs:52`, `:62`, `:73`): "also link the module's apps and sign-out addresses and the shell's own" is true.
   - Release summary and README release rule: match `ReadRelease` line for line (D2).
   - Confirmation summary and README policy rule: `AutoReleaseConfirmPage.Render` checks key (`:23`) and policy (`:24`-`:27`) at render; no route posts (FACT 5, `PanelRoutes.cs:146` per STATUS): true.
   - Two Limits lines: name unbuilt parts (FACT 5, RELAYED); they make no claim the code contradicts.
7. **The reader keeps, logs or relays nothing.** `ReadRelease` is static, has no field, no I/O, no logging, no exception message holding a value; its only outputs are null, `new[] { one }` or the local `released` list. Added-line scan: `Console`, `Log`, `ILogger`, `Trace`, `Debug`, `File.`, `Stream`, `Environment`, `Http`, `static readonly` all 0; the one new exception message is a constant (`evidence/q3_added_scan.out`, controls fire).
8. **Hosted run and CodeQL:** see CHECKS.

## Answers: the commission's questions

1. **Squash tree: RUN, 5099/0.** Main `47a92982`'s five lane files are byte-equal to base `c60fb985`'s (`cmp`, 5 of 5): no shared path. `evidence/head.diff` applied by `patch -p1` to a copy of main: rc 0, 5 files, 0 `.rej`/`.orig`; each file `cmp`-equal to head; `diff -rq squash main` = 5 lines (the lane's), `diff -rq squash head` = only PR 194's 6 paths. Negative control: `--dry-run -N` again on the patched tree rc 1. On that tree (load1 1.87 at start): locked restore rc 0; build `0 Warning(s)`, `0 Error(s)`; UP exe `Total: 80, Failed: 0` (U36-U39 in the dll); Common `Total: 61, Failed: 0`; whole solution (`dotnet test --solution ... --no-build`, start load1 5.91, end 11.53) **`total: 5099`, `failed: 0`, `succeeded: 5095`, `skipped: 4`**, 66 assemblies passed, 0 failed, 0 CELL-WATCH (`evidence/m_solution.out`). The PR's own run on `Merge 99a3e01b into 47a92982` agrees: linux/windows `total: 5099` x2, `failed: 0`, rules `RULES: clean (1128 files)`.
2. **THE FILES AFTER: 5 of 5.** Head tarball sha256 equals the kit's AFTER column for all five; base equals BASE; line counts 146/36/37/105/568. `git hash-object` of each equals the blob sha in `commits/99a3e01b`'s file list (bdf7cd18, 51a96aa8, c4508b42, e0547929, 85e761a6), so the tarball is the commit. Kit's `x271_b2636f_expected.diff` (sha256 `188e3733...` = THE TOOLS) applied to base copies: `cmp`-equal to head 5 of 5. Control: one added byte changes the hash (`evidence/q2_hashes.out`). My own ordered +/- counts equal the STATUS's (145/12).
3. **`ReadRelease`:** keeps/logs/relays nothing beyond the returned set (brief answer 7). **The ordinal compare:** intentional (D2/D3, Q-F9) and pinned for `Render` by U36's `J1`/`j1` row (`mHandleCaseFolded` reds it). **For the reader's tick set it is NOT pinned:** my `gTickCaseFolded` (`seen` to `OrdinalIgnoreCase`) builds 0 errors and leaves UP **80/0** (I1); the kit discloses this ("No mutant for ... the reader's ordinal compare of ticks"). Folding would only refuse more (release less), so the unpinned direction is the conservative one. **What the cells do NOT prove:** that a handle names a held job of the signed-in user, the form key, that the host calls the reader at all, or uses its result as given (OUTSIDE THE FRAME (i)); the policy/key re-check on the auto-release post (ii); the auto release and admin console (iii); the panel layout and the device browser's form behaviour, implicit submission included (iv, I3); screen texts (v); the tick box look (vi). Every cell value is synthetic (`J1`, `Doc 1.pdf`, `K1`, `k` x128).
4. **DEVIATIONS 1 and 2 could not have changed what was committed.** The committed bytes are fixed by the frozen group: all five blobs hash to the kit's AFTER values and equal the kit's diff applied to base (Q2). Whatever the shell's cwd was, no other content could produce those hashes. The gate copy's 9 tools still hash to THE TOOLS list (`ls`+`shasum` of `<lane>/gate`). DEV 2 was a read-only `ls | grep` count: the 7 names exist as the STATUS says (5 of lanes D/E, the seat's kit copy 18:37 and STATUS); control `x27` 21.

## CHECKS

- **12 of 12 check-runs success at 19:33:22 AEDT** (`evidence/last_get.out`): push run (linux, rules, secret-scan, windows; the seat's 47496752871); pull_request run 47499043338 on `Merge 99a3e01b into 47a92982` (same four); CodeQL Analyze (csharp), (python), (actions); `CodeQL` (github-advanced-security) success, "No new alerts in code changed by this pull request".
- At 19:26:36 `CodeQL` read `completed neutral` "1 configuration not found" while csharp ran; success by 19:33:22 (I5, transient as in B2645/B2650).
- PR run job logs (`evidence/pr_joblogs.out`): linux `total: 5099` x2, `failed: 0`, `skipped: 4`, GUARD 48/46; windows `total: 5099` x2, `failed: 0`, `skipped: 21`, GUARD 49/47; `0 Error(s)` both; rules `Ran 161 tests`, `RULES: clean (1128 files)`; secret-scan `no leaks found` x3.
- Code-scanning analyses on `refs/pull/195/head` at `99a3e01b`: csharp, actions, python `results_count` 0; open alerts on the PR ref 0.
- Seat's push run (`s8-hosted3.out`): `HOSTED 99a3e01b...: PASS`, 5071 both legs, rules 1127 (pre-PR-194 numbers, correct for its base).
- **Mergeable: `true`, `clean`** at 19:33:22, main `47a92982`.

**PR 195 body against the diff and STATUS.** True: the pr_body_facts block (equals `commits/99a3e01b`'s per-file counts); the relayed runs (65 -> 80, Common 61, 5071/0, 9 of 9, run 47496752871); "main has since moved by one commit (PR 194) which touches none of these five files" (Q1); "No rendered byte of any page changes; no screen text changes" (brief 5). Loose (I4): "this pull request is gated (one review gate)" was written before this gate; the body uses the word `seat`; the title (111 chars) differs from the commit subject (285).

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| I1 | Info | `HeldJobsPage.ReadRelease`'s `seen` set (ordinal) | `gTickCaseFolded` builds 0/0, UP 80/0, survives. Disclosed by the kit (Q-F9 "No mutant for"). Render's ordinal set is pinned (U36). Unpinned direction is the conservative one. | Optional later test row ticking `J1 j1` (expect `J1 j1` released). Not a fix-round item. |
| I2 | Info | Tick cap | The cap is Large's 6 for every profile: 2-6 ticks against a Compact (1-row) or 5-6 against a Standard (4-row) page are accepted though that page cannot write them. `gCapStandard` reds U37's six-tick row, so the cap value is pinned. As D2/Q-F5 rule; the host's table bounds what is released. | No action; the host lane may pass the profile if it wants a tighter cap. |
| I3 | Info | One form, `job` buttons first | GENERAL KNOWLEDGE (HTML form submission): implicit submission uses the form's first submit button, here the first row's Print (`name=job`). The form holds no text input, so implicit submission is unlikely; how the printer's browser treats Enter on a focused tick box is UNMEASURED. If it fired, the first row's job would release alone. | Name in the device run of these pages (gate B2540 i5). |
| I4 | Info | PR 195 body / title | "gated" written before the gate; the word `seat`; title differs from commit subject. | Optional: squash message = the commit's subject + `Co-Authored-By`. |
| I5 | Info | `CodeQL` check | `neutral` "1 configuration not found" at 19:26:36, success by 19:33:22. | No action. |
| I6 | Info | Landing one behind | Disjoint from PR 194 by path; squash tree green locally (5099/0) and on the PR run's merge tree (5099/0, rules 1128). | Land by squash pinned to `99a3e01b` onto `47a92982`; read main's push run (expect 5099 / 1128 / 161). |

Counts: Blocker 0, Major 0, Minor 0, Info 6.

## DEVIATIONS (mine)

- **D1: TMPDIR.** Builds and restore used `fleet/state/s421/g2651/tmp`; the test executables and the solution run used the session scratchpad `/private/tmp/claude-501/s/527893108036/scratchpad/g2651-tmp/` (outside every git work tree), because the Lab refuses a run folder inside a git work tree and `fleet/state` is inside the TUESDAY repo (B2650 D1's reason).
- **D2: process cwd.** `dotnet` ran through `python3 -I -B` `subprocess.run(..., cwd=<squash>)` (`evidence/run.py`) so `global.json`'s test runner is read: a process working directory, not a shell `cd`.
- **D3: `sed -i` on my own evidence file** `evidence/head.diff` to strip the scratch prefix (it held none; no change).
- Gate mutants edited only the scratch squash copy and were each undone `cmp`-equal to head. Nothing deleted.

## FOUND / TESTED / HOW

- **FOUND:** one commit on c60fb985, exactly 5 owned paths, byte-equal to THE FILES AFTER; disjoint from PR 194; a pure, stateless reader whose rule matches D2 and its summary/README; the twice-refusal before any text; no rendered byte change; true summary/README sentences; 12 of 12 checks, CodeQL success, 0 alerts, `clean`; six Info items, nothing to fix.
- **TESTED:** squash tree (main + lane): locked restore, build 0/0, UP 80/0, Common 61/0, whole solution 5099/0. Gate mutants (`evidence/g2651_mutants.out`): `gTickCaseFolded` survives (I1), `gCapStandard` reds U37 as predicted; both undone equal True. Hash, blob, patch-apply and `cmp` compares; added-line scan; link audit; PR job logs; code scanning.
- **NOT TESTED:** the kit's 9 mutants were not re-run (seat's `mt-*.log` and `s3-cm-*.log` read instead: 9 builds `0 Error(s)`, each mutant's expected `[FAIL]`s present, Total 80); the seat's publishes, guard, unittest, gitleaks (STATUS and hosted read instead); any host route, handle table or device behaviour (UNMEASURED, OUTSIDE THE FRAME).
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR; `diff -rq`/`-ruN`, `shasum -a 256`, `git hash-object`, `patch -p1` (with `-N --dry-run` negative control), `cmp`, `/usr/bin/grep` with controls; `python3 -I -B` programs (in `evidence/`); drive-local dotnet 10.0.404 in `fleet/state/s421/g2651/squash` only, `DOTNET_CLI_HOME` in scratch, `LC_ALL=C uptime` printed before each run (load1 1.87 to 9.12 at starts, all under 20). Evidence in `evidence/` with `SHA256SUMS`.

GATE B2651-X271: GO WITH FINDINGS @ 99a3e01
