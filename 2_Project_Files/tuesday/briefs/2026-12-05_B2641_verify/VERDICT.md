# VERDICT B2641: G1 gate of X273 (lane A of B2631: Teams channel scan, Mailflow new message, owed 312, owed 287 fakes part; kit B2639), round 1 of 2, PR 191, NOT LANDED

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 15:27:12 AEDT, last GET 15:42:54 AEDT (`check-runs`, `pulls/191`, `commits/main`),
written about 15:45 AEDT 2026-12-05. Head `bfa31ad9e99311ca6dc7333e52a428abc20792f0` on `b2631a/x266-host-teams-scan-and-mail-send`
(PR 191 open, not draft, 1 commit, +1231 -35, 11 files). One parent `9033a91a`. Main is `6d8ff2ca4a87c3e97358eace3f2a6e74953b2d1b` (PR 190; parent 9033a91a)
at 15:27:26 and 15:42:54. `mergeable` true. `mergeable_state` read `blocked` at 15:27:26 and `unstable` at 15:33:24 while checks ran, then **`clean` at 15:42:54**.
I confirmed GH_CONFIG_DIR with `ls -d` only and read no file in it. I fetched tarballs of the head, base 9033a91a and main 6d8ff2ca by `gh api -X GET .../tarball/<sha>`
and unpacked them under `fleet/state/s415/g2641/{head,base,main}`. `diff -rq` base..head lists exactly the 11 paths of THE OWNED PATHS (9 M, 2 A).
`diff -ruN` is saved as `evidence/head.diff` (1569 lines: 1231 added, 35 removed) and I read it whole. Its per-file counts equal the PR body's 11 rows.
Read whole: this commission; the B2640 commission and VERDICT (the form); kit B2639 (277 lines, with Stamp S1 to S8, CORRECTIONS and FOR TUESDAY);
X273's STATUS (177 lines); X272's HANDOVER (31 lines); the PR 191 body (91 lines).
Read at head: `MailComposer.cs` whole, `MailComposeException.cs` whole, `GraphClient.cs:534`-`:572` (token failures), `ScanRoutes.cs:60`-`:192`,
`MailflowRoutes.cs:1`-`:34`, `:318`-`:end`, `PanelSessions.cs:240`-`:300`, `:360`-`:430`, `SitesPage.cs:25`-`:50` and lane D's `PanelScanStartDeviceTests.cs` diff and `:50`-`:105`, `:195`-`:240`.
Load before every run: load1 1.08 to 6.23 (all under 20). I took and touched no `wave1-heavy.lock.d*` folder. In the clone I used only git read verbs (`rev-parse`, `status`, `reflog`) and `stat`.

## Answers: THE G1 BRIEF (kit FOR TUESDAY)

1. **No mail is sent and no channel message is posted without the key, while the app is off, or to a channel the session did not list.**
   - Mail: `SendAsync` checks in this order: HTTPS, live session, form (413), `KeyMatches(One(form,"key"))`, `IsOff(Mailflow)`, Compact, then the fields and the draft. Only then does it make ONE `MailComposer.SendAsync`. No Graph call comes before every check (`evidence/head.diff:60`-`:128`).
   - Teams: a channel message is posted only by the receiver's upload, of a scan that a POST started after: the key, Teams on, one well-formed context header, and `ChannelOf`. `ChannelOf` needs both handles held by the session, of their kinds, and an ordinal match of `channel.Owner` with the team handle. The ids then come from the session's own refs (`ScanTarget.Teams(team.Id!, channel.Id!)`). Handles are base64url, so the `Location` text is safe.
   - Cells MC02/MC04 and TS02/TS04 hold this, and mutants mMailNoKey, mTeamsOffNotChecked and mTeamsNoOwnerCheck MATCH (X272's run and mine).
   - The receiver does not re-check Teams on at upload time (same as OneDrive's landed design): I3.
2. **No outcome is told better than it is (B3), including the default arm.**
   - A send-phase failure always comes back as `MailComposeException`: a refusal becomes `SendRefused*`, anything else `SendOutcomeUnknown` (`MailComposer.cs:277`-`:313`).
   - A token failure inside the Graph layer becomes `GraphCallException(Unauthorized)` (`GraphClient.cs:547`-`:552`). In the send phase that is a refusal, so the draft is deleted and the route tells NotSent (true). So no `EntraException` or raw `GraphCallException` from the SEND reaches the route's "create failed" catch, and that catch's comment holds.
   - A request cancelled by the device writes no page. Any exception the route does not catch is the framework's 500, never "sent".
   - `MalformedDraft` becomes NotSent. That is true: the send was never asked. A draft may exist, and the page does not claim otherwise.
   - The default arm `_ => MayHaveBeenSent` (`MailflowRoutes.cs:289`) takes only `DraftSpent`, and `DraftSpent` cannot happen in `SendAsync`: the reference is made and spent once in the same call (`MailComposer.cs:95`-`:97`). The arm tells worse, never better. CORRECTION 2 stands.
   - But neither arm is pinned by a cell (m2, measured).
3. **B2 holds.** For a Teams target, the receiver makes ONE `GetFilesFolderAsync(teamId, channelId)` and then, per file, `TeamsFiles.UploadAsync(folder.DriveId, folder.ItemId, ...)` and `PostFileAsync(teamId, channelId, ...)`. The ids come only from the scan's `ScanTarget`, which only the session's refs fill. Any exception of the folder read, an upload or a post is the landed 502, and the scan is forgotten and its job wiped. TS05 asserts the folder, the upload session under the channel folder, the stored read and ONE post to that team and channel, plus the bytes. mTeamsTargetAsOneDrive and mNoChannelPost MATCH.
4. **B4: no value reaches a log or an exception text through the diff.**
   - Added product lines: `ILogger` 0, `.Log*(` 0, `Console.` 0, `.Message` 0, non-ASCII 0. Control: a planted `LogWarning` counts 1 (`evidence/addedscan.out`).
   - The draft's `ArgumentException` is caught and not kept. The upload's exceptions are swallowed into 502. `MailComposeException`'s text is built from its kind only. `ScanTarget` and `PanelScan` have a fixed `ToString`.
   - TS07 and MC06 capture at every level with a planted control. X272's category probe found 8 framework categories and no product category (RELAYED).
   - Their flows are the success flows only. The failure flows write no line of the product's, by reading (I4).
5. **The OneDrive scan is unchanged.** The 57-line start moved into `StartScanAsync` differs from BASE in exactly three lines: `TryOpen(..., target, ...)` with `ScanTarget.OneDrive(into?.ItemId)`, `uiContext` without `!`, and `Location = location`, where `location` is the same expression computed before the call (`evidence/startscan_move.out`). No landed P-cell file is in the diff. `HandleIn` (PanelFakes) is now stricter: one `class="rn"` row link only. Every landed caller (`PanelCellTests.cs:269`, `:958`, `PanelPermissionCellTests.cs:116`, `PanelDeviceCellTests.cs:191`, `:427`, `PanelAppRouteCellTests.cs:381`, `:411`) stays green in X273's run, the hosted runs and my run, so none reads a v1 page and D8's STOP did not fire.
6. **The summary rewrites of THE ADOPTED STATE (3) are true to the code, with one stale sentence (m1).**
   - True: ScanRoutes (target, a folder read once per receipt, one message per file, a stored file stays after a failed post), PanelScans/PanelScan (target), TeamsRoutes' new paragraph (order, no Graph call, 303 to the channels), MailflowRoutes' "the read routes ... nothing marks, moves or writes a message there" and its new send paragraph (order and outcomes as built).
   - True: D7's SharePointRoutes text (the query is shown back through `PanelHtml.Text` at `SitesPage.cs:37`, and a later page's handle keeps it, `SharePointRoutes.cs:94`) and PanelSessions' text.
   - Stale: the class summary's untouched opening, "Every route answers, in this order: ... 403 NotAllowed ... while Mailflow is off ...", is no longer true of the new POST. There the form (413) and the key come before the Mailflow switch. The new paragraph states the send's own order.
7. **Hosted run and CodeQL:** see CHECKS.

## Answers: the commission's questions

1. **Lane B's move cannot change what the 12 mutants proved, and I re-proved it.**
   - Lane B's 4 paths (`SV/Oxpd1/AgentRoute.cs`, `AgentFrameRecorder.cs`, `SV/README.md`, `ST/AgentFrameRecorderCellTests.cs`) are disjoint from the 4 mutated files and the 4 cell files. No line of the 11 files names `AgentRoute` or `AgentFrame` except `ServerHost.cs:192`'s landed map line, which is unchanged (control 1).
   - Each mutant's before-hash in `x272-s5-mutants.out` equals the head's file, and each after-hash equals my own application of the row. That is 12 of 12, each OLD count 1, with a planted-differs control True (`evidence/mutant_hashes.out`).
   - **I ran all 12 rows myself on main 6d8ff2ca + the diff (scratch, my own runner, the lane's json read only): 12 of 12 MATCH**, each with the same red cells as X272's, Total 589, every row undone equal True (`evidence/g1_mutants_merged.out`).
   - Note: my runner's own end line printed `0 of 12` because its first red parser matched the assert line. The MATCH lines come from parsing the saved `mt-*.log` files again (`evidence/g1_mutants_raw_runner.out` is kept as printed).
2. **The runs are on this diff.**
   - Product files: the clone's mtimes equal the last mutant undo of each file (MailflowRoutes 14:44:26 = `mt-mEmptyPieceTaken`, SharePointRoutes 14:43:15, ScanRoutes 14:31:09, TeamsRoutes 14:29:26). The other three are 13:47 to 13:48.
   - Test files: the new cell files are 14:23:02 (the probe's undo, after `x272-s5-probe-run2` 14:22:55) and PanelAppRouteCellTests 14:18:12. All of these come before `x272-s5-build` 14:23:26, `x272-s5-server-tests` 14:24:17 (569), `x272-s5-solution` 14:25:25 (5028), the mutants 14:25:57 to 14:44:26 and `x272-s5-server-tests2` 14:49:51 (569). No byte of the 11 files changed after 14:44:26.
   - The reflog shows the fast-forward to 9033a91a at 14:50:18 (it touched only lane B's 4 files, mtime 14:50:18), then the commit at 15:18:58. Status shows 0 rows, so the committed bytes are the worktree's. The commit's diff equals the staged 788d6b29 (STATUS; GitHub's compare per-file counts equal mine).
   - X273's Step 6 logs (`x273-s6-*` 15:12:06 to 15:18:07, each `lock taken` in `gate.log`) fall between the fast-forward and the commit, so they ran on 9033a91a + the diff: 577, `total: 5036`, `failed: 0`. Mutant rows are not under heavy names in `gate.log` but appear as `mb-`/`mt-` with lock lines (14:25:34 on).
   - Limit: the test files carry no hash in any log, so their identity at mutant time rests on mtimes and the 569 total (I5).
3. **Merged onto 6d8ff2ca: conflict-free, and green locally and hosted.**
   - `diff -rq` base..main lists 3 files, none of the 11. The merged tree is main plus the head's 11 files, and differs from the head only in lane D's 3 files.
   - Lane D's N29 and `StartAsync` use `PanelRig.StartAsync(also:)`, `rig.App`, `rig.Logs`, `rig.Https` and `rig.Pin`, none changed here. This lane's `PanelFakes.cs` change is `HandleIn` only, which lane D does not call. Lane D's files name no `ScanTarget`, `TryOpen`, `FolderItemId`, `HandleIn` or `AppGraph` (grep, 0).
   - Local: restore `--locked-mode` rc 0, build `0 Warning(s)`/`0 Error(s)`, Server.Tests `Total: 589, Failed: 0` (577 + lane D's 12), CELL-WATCH 0 (`evidence/merged_build_run.out`).
   - Hosted: the PR's pull_request run 47478670826 checked out `dad2a62 Merge bfa31ad9... into 6d8ff2ca...`. Linux and windows each logged `total: 5048` (5005 + 43) twice, `failed: 0`, skipped 4/21, GUARD 48/46 and 49/47, `RULES: clean (1127 files)`, `UNIT-TEST FLOOR: ran 161, floor 161`, `no leaks found` x3 (`evidence/pr_joblogs.out`).
   - **The squash needs no re-run before landing:** its tree is that merge's tree, already tested green. Main's push run after landing is the confirmation.
4. **The 224-character subject fits the repository.** Main's last 40 subjects: min 86, median 263.5, max 345, 35 over 120, 28 at 224 or more (`evidence/main_subjects.txt`). `Panel:` is used twice there, so the `Panel host:` form is not new. It is ASCII. Ids 0 in the message (control `_X273_ _B2639_` fires). The message is the subject and one `Co-Authored-By` line. Author and committer are on the company domain. PR title = subject.

**PR 191 body against the diff and STATUS.**
- True: the hunk block, per file (my `diff`); "MUTANTS: 12 of 12 MATCH" (but on 06cfc211 + the diff, which the body does not say; true again on 6d8ff2ca by my run); the CHECKS line and `HOSTED ... PASS` (STATUS and job logs); the OXPD2-92 and 312/287 lines (the diff); "main has since moved to 6d8ff2ca (PR 190, a disjoint set of files)".
- The body carries `<lane>`, `x272`, `x273`, `seat`/`owed` text and `OXPD2-92` (I6).

## CHECKS

- **CHECKS: 12 of 12 success at 15:42:54 AEDT** (`evidence/checks3.json`):
  - push run 47478004439 (linux, windows, rules, secret-scan);
  - pull_request run 47478670826 on the merge commit (the same four);
  - CodeQL Analyze (actions), (python), (csharp);
  - `CodeQL` (github-advanced-security): success, "No new alerts in code changed by this pull request".
- At 15:27:32 that CodeQL check read `completed neutral` "2 configurations not found" while the analyses ran. It was success by 15:33:24 (I7, transient).
- Code-scanning analyses for `refs/pull/191/head`: csharp, python and actions, `results_count` 0 each, commit bfa31ad9. Open alerts on the PR ref: 0. Main's own csharp analysis holds 2 results (pre-existing, not this PR).
- Mergeable state: **`clean`**.

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `MailflowRoutes.cs:12`-`:16` (class summary's opening, landed text left in place) | "Every route answers, in this order: ... 403 NotAllowed ... while Mailflow is off; ... Compact ..." The new POST checks the form (413) and the key before the switch (`head.diff:74`-`:92`); the new `<para>` states the send's own order. | Not a fix-round item (frozen diff, no behaviour at fault). Next text change: "Every read route ...". |
| m2 | Minor | `OutcomeOf` `MailflowRoutes.cs:286`-`:289`; MC05 | MEASURED: mutant `MalformedDraft => Sent` and mutant `_ => Sent` each leave all 589 green (`evidence/g1_extra_mutants.out`). The code is right (answer 2), but B3's "never told better" is unpinned for a create whose answer names no draft. No cell covers the `EntraException`/`ArgumentException` create branch either. | A later round: an MC05 row `createnoid` (the fake's create answers 201 with no id) asserting NotSent and 0 sends, plus its mutant row. |
| I1 | Info | X273 DEVIATIONS | Staged index adopted unchanged; 6.8/6.9 run through `heavy.py`; main did not move during the seat. X272's carried deviations (ff for rebase, one-driver compile/probe, failed first probe build) are confirmed harmless by the hashes and mtimes above. | No action. |
| I2 | Info | Create failure statuses | A token failure on the create (`GraphCallException(Unauthorized)`) is 503 TryLater, not SignInAgain, consistent with the landed read routes (`RefusedAsync`). | Records only. |
| I3 | Info | Receiver | Teams on/off is not re-checked at upload; a scan started while Teams was on posts even if Teams was switched off before the device uploads (OneDrive's landed design is the same). | Records only. |
| I4 | Info | TS07, MC06 | Log scans cover the success flows only; the failure flows add no product line by reading. | Records only. |
| I5 | Info | Q2 | Test-file identity at X272's runs rests on mtimes and the 569 total (no hash logged). My merged run and mutants re-prove the result on the head bytes. | No action. |
| I6 | Info | PR 191 body | Carries `<lane>`, `x272`, `x273`, `seat`, `owed`, `OXPD2-92`. The commit message is clean. | Pick the squash message (subject + `Co-Authored-By`) at landing. |
| I7 | Info | CodeQL check-run | `neutral` "2 configurations not found" at 15:27:32, success at 15:33:24. Transient. | No action. |

Counts: Blocker 0, Major 0, Minor 2, Info 7.

## FOUND / TESTED / HOW

- **FOUND:**
  - One commit on 9033a91a, exactly the 11 owned paths, equal per file to the PR body's facts.
  - D2 to D9 as the kit orders them. The OneDrive start moved with three intended line changes only.
  - Every send and post is gated by key, app state and listed handles. No outcome is told better than it is. No value reaches a log.
  - The 12 mutants hold on this head merged onto current main.
  - Conflict-free merge onto 6d8ff2ca, green locally (589) and hosted (5048). 12 of 12 checks and CodeQL success, 0 alerts, mergeable `clean`.
  - One stale summary sentence (m1) and one unpinned B3 arm (m2).
- **TESTED:**
  - Scratch merged tree (main 6d8ff2ca + the head's 11 files): restore `--locked-mode` rc 0; build `0 Warning(s)`/`0 Error(s)`; Server.Tests executable whole `Total: 589, Failed: 0`.
  - 12 mutant rows (12 MATCH) and 2 extra rows of mine (both survive), each undone equal True.
  - Mutant hash recomputation, the OneDrive move diff, the added-line scan, clone mtimes and reflog.
  - GETs: `pulls/191` (three times), `commits/main` (twice), the commit, 40 main subjects, check-runs (three times), 4 PR job logs, code-scanning analyses and alerts.
- **NOT TESTED:**
  - The whole solution locally (the hosted merge run read instead, 5048 both legs).
  - X273's publish, guard, unittest, rules, gitleaks, `words.py` and `x272-checks.py` not re-run (STATUS and hosted read). The push run's job logs not re-read (STATUS and check success).
  - Any real device, tenant or Graph answer. The draft or channel-message request bodies beyond what MC03 and TS05 assert.
- **HOW:**
  - `gh api -X GET` under OXPd's GH_CONFIG_DIR. `diff -rq`/`diff -ruN`, `shasum -a 256`, `stat`, `sed -n`, `/usr/bin/grep -i` with controls (planted LogWarning 1; ids control fires; mutant planted-differs True; `AgentRoute` control 1).
  - `python3 -I -B` over my copies.
  - The drive-local dotnet 10.0.404 only in `fleet/state/s415/g2641/merged`, with `TMPDIR` and `DOTNET_CLI_HOME` there, after `LC_ALL=C uptime` (load1 1.08 to 6.23). No lock folder taken or touched.
  - Nothing written in any project, no GitHub, Jira, mail or board write, nothing deleted. Evidence is in `evidence/` with `SHA256SUMS`.

GATE B2641-X273: GO WITH FINDINGS @ bfa31ad
