# VERDICT B2698 — G1 gate of OXPd seat X296 (kit B2695A resuming B2686A), lane OXHR2 PART A, round 1 of 2

Reviewer: Opus G1 gate, re-commissioned by Tuesday s444 (the first gate died with s443 before writing). Read-only. Verify folder was empty at start (`ls -A | wc -l` = 0).
Head `cda8403822402edd6dbda77fa2e3f9c5a87542eb` on `b2686a/x291-up-pick-and-release-host`, one commit on `68bd66d0e318f2bf0fc7ec1ea61056337bb3e714`, repo `datasecau/OXPd_2`. No pull request (GET `pulls?state=all&head=datasecau:b2686a/...` length 0).

## Sources read
- Diff 68bd66d0..cda84038 from the clone (`git --no-optional-locks`), read whole (code 403 lines, texts 209 lines) and checked against `gh api -X GET repos/datasecau/OXPd_2/compare/68bd66d0...cda84038`: `ahead 1 0`, 12 files, per-file additions/deletions equal to `git diff --numstat` (12 of 12). `git diff --name-status 68bd66d0 cda84038`: 9 M, 3 A, exactly the twelve paths of kit B2686A THE OWNED PATHS, nothing else. Evidence: `EVIDENCE_compare_68bd66d0_cda84038.json`.
- At head, whole: `UniversalPrintRoutes.cs`, `PanelHeldJobs.cs`, `PanelSessions.cs`, `PanelRoutes.cs`, `HeldJobsPage.cs`, `PanelUniversalPrintCellTests.cs`; ServerHost.cs diff and its `#if` lines and exception handler (:179); unchanged callees `UniversalPrintViews.cs`, `ReleaseResultPage.cs`, `UniversalPrintPaths.cs`. `IPanelHeldJobs` by `git grep -n`: interface PanelHeldJobs.cs:8, one product implementation `NotWiredHeldJobs` (:45), one registration ServerHost.cs:137, one test fake.
- Seat records whole: X291 STATUS (187 lines), HANDOVER, ANSWER-1, X296 STATUS (289 lines). Kits whole: B2686A (248 lines, two parts) and B2695A (148 lines).
- The twelve blobs at head hash (sha256, first 8) to THE TWELVE / HANDOVER values: 12 of 12 equal.
- Lane logs by grep/tail: `s4-compile-pass.out` last line `COMPILE PASS: 8 of 8 built, 7 of 7 undone equal`; `s6-mutants.out` last line `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal`; `[FAIL]` counts per mt-log 2/4/1/4/2/2/11 = the MUTANT lines' Failed column; `s5-server-tests.log` and `rb-server-tests.log` `Total: 662 ... Failed: 0`; `s9-hosted3.out` `HOSTED cda84038...: PASS`, `hosted3 rc 0`.
- Mutant rows read from `gate/mutants_x291.json`: each NEW is the property the kit names (mNoKey `&& form.Count < 0`; mNoSpend `DropRef` -> `_ = handle`; mNotAllOrNone drop inside the find loop; mNoSlice `jobs`; mListFailError ErrorAsync TryLater; mCountsTrusted never-true condition; mPicksOnly picks without ReadRelease).

## Answers to the G1 brief
1. **Key / unlisted handle / twice / refusal spends.** Key: `KeyMatches` (fixed-time) precedes `ReadRelease` precedes `TryTakeRefs` precedes the one `source.ReleaseAsync` (lines 125, 133, 140, 157 by grep). No release without the key (UP08 nokey/wrongkey; mNoKey reds them). A handle not held as `HeldJob` in the session's second table is 404 and nothing is released (UP08 unknown/mixed). Twice: `TryTakeRefs` checks all then drops all under the session lock, so two concurrent presses cannot both take a handle (structural; concurrency NOT tested); a second press is 404 (UP09, mNoSpend). A job ticked twice is refused by `ReadRelease` (null on duplicate), so one form cannot name a job twice. Refusals: every refusal returns before `TryTakeRefs`, or `TryTakeRefs` returns false having removed nothing (UP08 then releases h0 with 200; mNotAllOrNone reds it). Nuance: "listed" means listed in this session on ANY page view, not only the latest page (see I2).
2. **Path to printer, spool or service but `IPanelHeldJobs`.** Direct calls of the two new files equal X291's call list (THE REQUIRED SECTION) line for line; R1 names 0 in the two new files (control: PanelRoutes.cs IPanelPrinter 1, JobSpool 3, ScanReceiver 3, ITokenBroker 5). `IPanelPrinter` is reached only from `PanelRoutes.PrintAsync`, never from these routes. Indirect: `PanelRoutes.LiveSessionAsync` reaches the token broker and the scan/spool tidy, and on a broker refusal `EndSession` wipes the session's spool jobs: the same session check as every panel route, disclosed in the call list (I4). No print path.
3. **Typed value into a link or route.** No. The only query read is `page` (one `Query[` line, :53), parsed by `TryPage` to an int 2..999; the only link value handed to a page is `(page + 1)` as decimal. Form values go only to `KeyMatches`, `ReadRelease` (`IsHandle` shape check) and a dictionary lookup; none is rendered or put in a path. Handles are 16 random bytes; job ids are never rendered (UP01/UP02 `DoesNotContain`).
4. **Production release.** None possible from this change. Production registers only `NotWiredHeldJobs` (ServerHost.cs:137, outside every `#if`; no other `IPanelHeldJobs` registration in `src`), whose `ListAsync` throws, so no `HeldJob` handle is ever minted in production; every release POST therefore fails `TryTakeRefs` (404) before the source, and the source's `ReleaseAsync` would also throw. UP05 pins both halves against the host's own registration.
5. **Public surface.** Added `public`/`protected` lines in `src/**/*.cs` (`git diff -U0 | grep -E '^\+\s*(public|protected)\b'`, positive control: 314 added src .cs lines): exactly the two ANSWER-1 lines (`HeldJobsPage.PageSize`; `PanelHeldJob.ToString` override inside the `internal sealed record`). `NotWiredHeldJobs`' two methods are explicit interface implementations (`IPanelHeldJobs.ListAsync`, `IPanelHeldJobs.ReleaseAsync`). Everything else new is `internal`/`private`.
6. **Mutants and unpinned guards.** The seven MUTANT lines MATCH as recorded (logs agree). Two guards are NOT pinned (M1, M2), shown by the gate's own surviving mutants; a control mutant reds as expected.
7. **Hosted run, check-runs, rebase.** Run 47568496742 `ci`, push, attempt 1, `completed success`; jobs linux, secret-scan, rules, windows each `completed success` attempt 1. Check-runs on cda84038: 4 (those four), no CodeQL: no pull request exists, so no pull-request CodeQL ran; not waited for. Rebase: X296 STATUS records `Successfully rebased`, no conflict; consistent with head's parent 68bd66d0 and the 12-row diff. Main has since moved (I3).

## Findings

### M1 — Minor — the `HeldJob` kind check in `TryTakeRefs` is not pinned by any cell
- FOUND: `PanelSessions.cs:333` refuses a handle of another kind (`held.Ref.Kind != kind`). No UP cell posts a handle of another kind (a SharePoint/Teams/Mailflow ref) to the release; with the check removed, such a ref's `Id` would go to the job source as a job id and the ref would be spent.
- TESTED: gate mutant gK (the `|| held.Ref.Kind != kind` clause removed) built and ran the UP class: `Total: 29, Failed: 0` (survives). The product code is correct; only its pin is missing. NOT tested: the whole Server.Tests suite under gK (other suites cannot reach this method's release use).
- HOW: scratch tree from `git archive cda84038`; `dotnet build tests/Datasec.Suite.Server.Tests -c Release --no-restore -p:NuGetAudit=false`; `Datasec.Suite.Server.Tests -noColor -class Datasec.Suite.Server.Tests.PanelCells.PanelUniversalPrintCellTests`. Positive control gCtl (= mCountsTrusted) reds UP10 short and zero (`Failed: 2`); clean head `Total: 29, Failed: 0`. Undone `cmp` equal. Evidence: `EVIDENCE_gate_mutants.txt`.

### M2 — Minor — the below-zero halves of the counts check are not pinned
- FOUND: `UniversalPrintRoutes.cs:174` `counts.Sent < 0 || counts.Failed < 0 || sum != asked`. UP10 covers sum mismatches only; counts such as (-1, 2) (sum equal) are untested. Without the halves, `new ReleaseResultView(-1, 2)` throws `ArgumentOutOfRangeException` inside the render lambda (not a `PanelRenderException`), so the answer would be the pipeline's bare 500 (ServerHost.cs:179) instead of 503 TryLater; handles stay spent either way, nothing extra is released.
- TESTED: gate mutant gNeg (check reduced to the sum comparison) survives the UP class, `Total: 29, Failed: 0`. NOT tested: a real source (none exists).
- HOW: as M1; same control.

### M3 — Minor — texts that still say the Universal Print routes are not built
- FOUND: after this change the routes exist, but (a) `PanelRoutes.cs:125-126` (a file this change modifies) still says "Universal Print not (no route serves its pages yet)"; (b) `UP/UniversalPrintPaths.cs:7` (unowned) "The host's routes for these paths are not built yet."; (c) `UP/README.md:46-49` (a modified README) still mark `HeldJobView`, `HeldJobsView`, `ReleaseResultView` as built by "the host's release core (not built yet)". The kit froze each (D6 "nothing else of the file changes", the 17 frozen text edits, THE OWNED PATHS), so this is a records/follow-up item, not the seat's fault.
- TESTED: `git grep -n -i -E 'not built yet|no route serves' cda84038 -- <UP> <SV> LauncherPage.cs` (7 hits, listed above; the Server README's same sentence WAS updated, :140-141, which is the positive control that the text is meant to change).
- HOW: the grep above; NOT tested: other modules' READMEs.

### I1 — Info — job-source data is not validated by the host
- A source answer with two equal `JobId`s (same handle twice -> `HeldJobsPage.Render` ArgumentException), `Pages` below 1 (`HeldJobView` ArgumentOutOfRange) or a null `Name` would throw outside a `PanelRenderException` catch: bare 500 by the pipeline handler, handles already minted for the shown jobs. Latent until a real source is wired; nothing leaks (handler reads nothing). TESTED by reading `HeldJobsPage.Render`, `HeldJobView` ctor, `WriteAsync`; NOT run.

### I2 — Info — a release accepts any unspent `HeldJob` handle of the session, not only the current page's
- By D4's own words ("a held job the session listed and has not spent"); handles live until sign-out, idle drop (330 s) or the 1024-handle LRU. The source decides what is still held (UP09's note). Read only.

### I3 — Info — main moved after the push
- `commits/main` by GET now `4671d4579eadf1905e2588bf6e42d7953d72dc3b` (pull request 209, X295, merged 2026-12-05T21:11:03Z): 4 files, all under `src/Datasec.Suite.Identity.Entra/DeviceCode/` and its tests (a summary text, a README, fakes, cells). Overlap with the twelve 0 and with B2686A's 21 STOP paths 0 (by reading the four names). `DeviceCodeException` in Server source: 0 source references (only built binaries matched; control: 10 files in the Entra project). It changes no path or behaviour this change relies on. `compare 4671d457...cda84038`: `diverged 1 1`. Main's own checks were still `in_progress` for linux, windows and CodeQL csharp at the read. A squash landing pinned to cda84038 will merge onto 4671d457; expected hosted total after it is 5191 + X295's cases (5196 by kit B2691A's prediction, RELAYED, NOT measured). No conflict expected (disjoint paths); NOT tested.

### I4 — Info — the class summary's "any service but `IPanelHeldJobs`" is true of direct calls only
- Through `PanelRoutes.LiveSessionAsync` both routes reach the token broker and the scan/spool tidy, and a broker refusal ends the session (spool wipe), as every panel route does; X291's call list says so. No printer or print-path call. Read only.

### I5 — Info — gate deviation
- My three mutant test runs started at load1 7.65, 7.68 and 7.38 (`uptime` printed before each), above the commission's 7 bound; load was 2.21 and 5.44 when the build and the clean run started and rose with my own builds. Each run was the UP class only (29 cases, about 4 s). No further runs made.

## Count
Blocker 0, Major 0, Minor 3 (M1, M2, M3), Info 5 (I1 to I5). Round: NO GO 0 of 2; this is round 1.

No text in the diff attributes a decision to the product owner (`grep -i -E 'product owner|kam|ruling|decid|owner said|approved'` over added lines: 0; control `handle`: 60). Commit author/committer are the clone's configured identity; message names no seat, B-number or person.

GATE B2698-X296: GO WITH FINDINGS
