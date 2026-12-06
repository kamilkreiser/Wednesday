# VERDICT B2710: G1 gate of seat X298 (kit B2701A, lane OXHR2 PART B1), round 1 of 2

Gate reviewer: Opus 5.5, read-only. Head `2ad986ee629b442b329ab7a4ff40a3b86767401e` on `b2701a/x298-up-pull-dialog`, BASE `5ba45756fabadd0c7a90c87860b88cab49102cb2`, repo `datasecau/OXPd_2`. First clock 10:58:10 AEDT 2026-12-06, last evidence 11:05:12.
Output folder created empty at 10:58 (`ls -la`: 0 entries). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s448/g2710/`.

## Read whole
- Commission B2710; kit B2701A (lines 1-244, Read tool, two pages); STATUS of X298 (lines 1-228, last line `READY B2701A-X298: 2ad986ee...`).
- The diff `5ba45756..2ad986ee` by `gh api -X GET` with the diff media type: 728 lines, sha256 `9e5f0fd9...eef`, read whole (copy: `evidence_diff_5ba45756..2ad986ee.txt`).
- At head (tarball): `UniversalPrintRoutes.cs` (summary, `HeldAsync` read path, `ReleaseAsync`, both new routes, `ReleaseTakenAsync`), `PanelSessions.cs` (`AddRef`, `TryGetRef`, `TryTakeRefs`, `DropRef`, `KeyMatches`), `PanelHeldJobs.cs` whole, `HeldJobsPage.ReadRelease`, `ServerHost.cs` `#if` map and the route lines.
- Seat logs (read only, grep/tail): `s9-hosted3.out` last line `HOSTED 2ad986ee...: PASS`; `s6-mutants.out` nine `MUTANT ... MATCH` lines and `MUTANTS: 9 of 9 MATCH, 9 of 9 undone equal`; `s4-compile-pass.out` `COMPILE PASS: 10 of 10 built, 9 of 9 undone equal`; `s8-checks.out` `CHECKS: 9 of 9 PASS, 14 of 14 controls fired`; `gate/mutants_x298.json` rows 3-9 read (each NEW is a real behaviour change of the named property, none a no-op).

## Re-measured (gh api -X GET, OXPd GH_CONFIG_DIR, 10:58)
- `commits/main` = `5ba45756...` (main unmoved). `compare main...2ad986ee`: ahead 1, behind 0, merge base `5ba45756`, 10 files, all `modified`, +/- as the commission lists (UP README +9 -8, UniversalPrintPaths.cs +6 -2, Panel README +5 -3, States README +2 -1, PanelRoutes.cs +2 -2, PanelSessions.cs +39, UniversalPrintRoutes.cs +122, Server README +27 -11, ServerHost.cs +2, cell file +300).
- `matching-refs/heads/b2701a`: one ref, `b2701a/x298-up-pull-dialog` at `2ad986ee`. Pull requests from it (state all): 0. Open pull requests: none.
- Check-runs on head: `rules`, `windows`, `secret-scan`, `linux`, each `completed success` (4 of 4). CodeQL: NOT RUN (it runs on the pull request, which does not exist yet).
- Commit: one parent; subject starts `Server:`, body the one Co-Authored-By line; author and committer `kamil.kreiser@datasec.com.au` (the repo identity, as STATUS says).

## Run by the gate (heavy slot discipline)
- `heavy-slots` = `2\n` (od -c); slot 1 held by X300 (`B2703A seat X300 ... s7-restore`, cwd the X299 clone); slot 2 free. Every job below went through a copy of `heavy.py` (sha256 `df9add82...` = S7) with lane = the scratch folder, one at a time, foreground, working folder the head tarball copy (no `certificates`, `.key`, `.pem` names: 0 in each tarball listing; 1132 files each, equal to the rules count).
- `g-restore: rc 0` (CI=true, `--locked-mode`, `-p:NuGetAudit=false`; `error|NU1` lines 0, control `restore` 60 lines).
- `g-build: rc 0` Server.Tests Release: `0 Warning(s)`, `0 Error(s)`.
- `g-servertests: rc 0`: `Datasec.Suite.Server.Tests  Total: 685, Errors: 0, Failed: 0, Skipped: 0, Not Run: 0` (= BASE 662 + 23, matches STATUS; `evidence_servertests_head.txt`).
- Probe copy (`probe/`, a clone of the head copy, three gate cells added; never in any project folder): `g-probe-build: rc 0`, `0 Warning(s)`, `0 Error(s)`; `g-probe-run` (`-method '*GZ0*'`): `Total: 3, Failed: 1` (`evidence_probe_cells.cs.txt`, `evidence_probe_run.txt`):
  - GZ01 PASS: the source lists `JobId(1)`, `JobId(2)`, `JobId(1)`; the dialog is 200 byte-equal to a count of 3; the press is 200 and the ONE release asks `[JobId(1), JobId(2), JobId(1)]` (see F1).
  - GZ02 PASS (control for F1): the pick page's release of the same handle posted twice as `pick` is 400 General and releases nothing.
  - GZ03: its first half PASSED (a press on a second session after a dialog on the first: 404 NotFound, nothing released); its second assertion was the gate's own wrong assumption (opening a second session ends the first, so the old cookie got 403 SignInAgain, not NotAllowed). Not a product finding; nothing released.
- NOT RUN by the gate: the whole solution, the Panel.UniversalPrint.Tests executable, the mutant run, publishes and guards (each RELAYED green from STATUS and the seat's logs; the hosted run re-measured green by check-runs).

## THE G1 BRIEF: each question answered
1. **A pull release without the key:** 403 NotAllowed before `TryTakePull` (`UniversalPrintRoutes.cs:244` < `:250`), nothing released, set kept. Pinned by UP20 `nokey`/`wrongkey` and mutant `mPullNoKey` (MATCH). Key compare is `KeyMatches` (fixed time, landed). OK.
2. **Without a dialog:** `TryTakePull` false is 404 NotFound (UP20 `nodialog`, UP17). A dialog on another session does not serve this one (GZ03 first half). OK.
3. **Twice for one dialog:** `TryTakePull` forgets the set under `_sync`; the second press is 404 (UP21, UP23 both rows; `mPullNoSpend` MATCH). Two concurrent presses: only one takes the set (atomic under the one lock; DERIVED, no cell). OK.
4. **A refusal that spends or drops the pull set:** the 413, 403 SignInAgain and 403 NotAllowed refusals all precede `TryTakePull`, so none drops it (UP20 proves it for the key). A `TryTakeRefs` refusal forgets the set and spends nothing, as D3 and Q-B3 rule. OK.
5. **A pull that releases part of its set:** `TryTakeRefs` is all or none (landed); UP22 + `mPullNotAllOrNone` MATCH. OK.
6. **A job the pick page released that the pull releases again:** the pick page and the dialog share one handle per job (`AddRef` keeps the same handle for the same `PanelRef` key), so a pick-page release spends the pull set's handle and the press is 404 (UP22); the reverse spends the pick handle (UP21). OK. Caveat: F1 (a job the source lists twice is asked twice within one pull release).
7. **A path to the printer, the spool or a service but `IPanelHeldJobs`:** in head `UniversalPrintRoutes.cs`, `IPanelPrinter`, `PrintJobSender`, `SendReconciledAsync`, `JobSpool`, `ScanReceiver`, `GraphClient`, `HttpClient`, `Datasec.Suite.UniversalPrint` each count 0 (`/usr/bin/grep -i -c -F`; control `PanelRoutes.cs`: `IPanelPrinter` 1, `JobSpool` 3, `ScanReceiver` 3). The only service call is `IPanelHeldJobs.ListAsync` / `.ReleaseAsync`. OK.
8. **A typed value in a link:** `Query[` reads in the file: ONE (`:65`, the landed `page` of `HeldAsync`); form reads of the new route: `One(form, "key")` `:244` only. No job id rendered (UP14 `DoesNotContain` of the id prefix) or read. The 303 `Location` is the constant `PanelPaths.Apps`. OK.
9. **A production release:** `ServerHost.cs:137` registers `NotWiredHeldJobs` outside every `#if` (blocks end at `:192`), which throws on every read and release; UP17 drives the host's own registration: dialog 503 list-unavailable, press 404. The two new MapGet/MapPost lines are `:221`-`:222`, outside every `#if` (both editions). OK.
10. **A public member:** added lines of `src/**` starting with `public`/`protected`: 0 (the diff's 13 such added lines are all `public async Task UP..` test methods under `tests/`; control `+    public int X;` counts 1). New members are `internal` / `private`. No csproj, lock, slnx, props change (compare file list). OK.
11. **Whether D4's move left `ReleaseAsync`'s order and statuses as landed:** the diff deletes 0 lines of `UniversalPrintRoutes.cs`, `PanelSessions.cs`, `ServerHost.cs` and the cell file (the only `-` lines in `.cs` are the frozen summary texts of `UniversalPrintPaths.cs` and `PanelRoutes.cs`, 2 each); the tail BASE `:146`-`:179` is unchanged context now inside `ReleaseTakenAsync`, called once after `TryTakeRefs` in each POST; the below-zero line is byte-equal (mutant `mBelowZero` applied with OLD count 1 and MATCHed). UP01-UP11 green in the gate's run. OK.
12. **Hosted run and CodeQL:** hosted 4 of 4 success on head (re-measured); the seat's `hosted3.py` printed PASS with totals 5219/5219, rules 1132, unit/floor 162. CodeQL NOT RUN (the pull request's check; Tuesday must read it on the pull request before landing).

## THE PARTITION with lane SIGN1 (kit B2702A; X299 handed over, X300 resumed in the X299 clone)
- No `b2702a*` branch on the origin (`matching-refs/heads/b2702a` empty; control `heads/b2701a` 1). Measured instead the X299 clone's working tree by read verbs only (`git diff 5ba45756` at 10:59, while X300 held slot 1 at its `s7-restore`): 3 files; hunks `PanelRoutes.cs` +67, +92..99; `ServerHost.cs` +104, 196; Server README 29-30, +246..256.
- This change's hunks: `PanelRoutes.cs` 125-126 (the `AppsAsync` summary, not `EntryAsync`); `ServerHost.cs` +221..222; Server README 13-16, +55..56, 272, 399-401 (+ 402..416), 593-595. No shared line, no adjacent hunk.
- Stacking test in scratch (base copies of the three files, a scratch `git init`): X299's working diff applies rc 0, then this change's three-file part applies on top rc 0; control: re-applying this change's `ServerHost.cs` hunk on the result refuses (rc 1). **The change stays on its side of the partition.** Caveat: SIGN1's tree was in flight (X300 resume); re-check at landing per SHARED FILES AND MAIN.
- No path in `src/Datasec.Suite.UniversalPrint/**`, `Mailflow/**`, `Panel/Hub/**`, `SharePointRoutes.cs`; `EntryAsync`, `EntryPageAsync`, `MicrosoftPageAsync` untouched (diff file list and hunks).

## Findings

### F1 Minor: a job the source lists twice is counted twice and asked twice in ONE pull release
- FOUND: `PullPromptAsync` adds `session.AddRef(PanelRef.HeldJob(job.JobId))` per listed job and keeps the list as is; `AddRef` returns the SAME handle for the same job, so a repeated id yields a pull set `[h1, h2, h1]`. `TryTakeRefs` checks every entry before dropping (`DropRef` is idempotent), so it succeeds and gives the ref twice; `ReleaseTakenAsync` then asks `ReleaseAsync([id1, id2, id1])`, and the dialog shows a count of 3 for 2 jobs. The pick page's release refuses a repeated handle (`HeldJobsPage.ReadRelease` `seen` set: 400 General). The Server README line this change adds says the POST "Releases every held job ... all or none, once"; `IPanelHeldJobs.ListAsync`'s contract ("Every held job of the session's user, in the source's order") does not promise unique ids.
- TESTED: gate probe GZ01 PASS (asserts the duplicate is asked: `[JobId(1), JobId(2), JobId(1)]`); control GZ02 PASS (the pick page refuses the same handle twice). NOT tested: what the real Universal Print service lists or does with a repeated id (UNMEASURED; no job source is wired, so production releases nothing today).
- HOW: probe cells in `probe/` copy, `heavy.py ... g-probe-build` then `... g-probe-run -- <exe> -method '*GZ0*'`: `Total: 3, Failed: 1` (the one red is GZ03's own wrong second assertion, see above).
- Remedy (for round 2 or B2, Tuesday's call; it touches the D2 wording): keep the pull set distinct in the order first read (and count that), or refuse a list with a repeated id as the list-unavailable state; add a cell with a repeated id.

### F2 Info: the dialog's GET changes session state (handles and the pull set)
- FOUND: GET `Pull` replaces the session's pull set, so any later GET of the dialog (second tab, a prefetch, a re-draw) re-captures the list; a press then releases jobs that arrived after the dialog the user read (its count may differ from what was shown). By design (Q-B3 "a later dialog replaces the set", UP24); the release still needs the form key and a POST. No cross-session effect (GZ03 first half).
- TESTED: UP24 (green in the gate's run). NOT tested: a browser prefetch on the device (UNMEASURED).
- HOW: reading `UniversalPrintRoutes.cs` `PullPromptAsync` and `PanelSessions.SetPull`.

### F3 Info: untested branches of the pull release
- FOUND: the 413 (form over the bound) and the not-a-form-content-type branches of `PullAsync` have no cell; neither does the forgetting of the set after a `TryTakeRefs` refusal (the kit named the latter as unobservable). Same as the landed `ReleaseAsync` (no `RequestEntityTooLarge` in `PanelUniversalPrintCellTests.cs`; control: the name is present in `HostCellTests.cs` and `PanelCellTests.cs`).
- TESTED: by reading only; the code shares `PanelRoutes.IsForm`/`ReadFormAsync` with the landed route.
- HOW: `/usr/bin/grep -n -i -E 'RequestEntityTooLarge|PayloadTooLarge|413'` over the cell file: 0 lines; control `NotFound` 13 lines; `grep -rl --include='*.cs'` over the test project: 2 files.

### F4 Info: CodeQL not yet run
- FOUND: the head has 4 check-runs (rules, windows, secret-scan, linux), all success; CodeQL runs only on the pull request. TESTED: check-runs re-measured. NOT tested: CodeQL. HOW: `gh api -X GET repos/datasecau/OXPd_2/commits/2ad986ee.../check-runs`. Tuesday reads it on the pull request before landing.

## Descriptions checked for truth
- Commit subject, class summary paragraph, `PullAsync`/`PullPromptAsync` summaries, Server README route table and route text, UP/Panel/States README edits: each matches the code read, except the word "once" of the Server README POST row and route text under F1's repeated-id case. The 14 frozen texts were not re-hashed by the gate (RELAYED: `AFTER HASHES: 6 of 6 equal`, `DIFF EQUAL: 6 of 6`, `CHECKS (2) PASS`).

## Counts
Blocker 0, Major 0, Minor 1 (F1), Info 3 (F2, F3, F4).

GATE B2710-X298: GO WITH FINDINGS
