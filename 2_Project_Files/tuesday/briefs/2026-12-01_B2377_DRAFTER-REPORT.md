STARTABLE: YES (after the stamp; Q-C1 and Q-S2 are the questions that matter most)

# B2377 drafter report: kit X160, the OXPd N7a follow-up and S12 (Tuesday s353)

- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2377_SEAT-X160_oxpd2-n7a-followup-s12.md` (426 lines). The sidecar `.measured` sits beside it.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2377/`.
- First `date`: 01:27:06 AEDT. Last: after 01:42:32.

## Tuesday's SUPERSEDE, applied
1. **BASE is X152's head `56bfaefb` (tree `cec08fb1`), not `main`.**
   - The seat fetches `b2356/x152-n7a-panel-routes` and cuts `b2377/x160-n7a-followup-s12` from it.
   - Tuesday opens one new pull request and closes PR 102.
   - REFUSE fires if `56bfaefb` is no longer reachable. **Do not delete X152's branch before Step 1.**
2. **CodeQL alert 7, read from its SARIF** (analysis 2278071908):
   - The "action" is the call `IsAuthenticationContextId(contexts[0])` at `:297` columns 37 to 93.
   - The "user value" is `context.Request.Headers` at `:295`.
   - The flagged condition is `contexts.Count != 1`, which short-circuits that call.
   - **Gate F1 is not the fix.** By the rule's flow, F1 leaves that condition-controls-call flow intact.
   - The fix (D-C1) calls the check on every request, on `Count == 1 ? contexts[0] : null`. It does not rename, suppress or dismiss anything (check 11).
   - Whether CodeQL 2.27.6 clears that shape is UNMEASURED. The only proof is the new PR's hosted `CodeQL` check; local CodeQL is not runnable. A non-success is a STOP and a new round.
3. **Numbers on both trees** (kit PREDICTIONS):

   | Tree | total | rules | guards |
   |---|---|---|---|
   | branch on 56bfaefb (PREDICTED) | 3614 | 913 | 34/35 |
   | merged tree against dc916df6 (PREDICTED) | 3723 | 943 | 34/35 |
   | BASE 56bfaefb (RELAYED, gate B2373) | 3592 | 911 | 34/35 |
   | PR 102 merge ref 981c97d (MEASURED) | 3701 | 941 | 34/35 |

   With Q-S2 = no, the predictions are 3612/911 and 3721/941.

## Finding Tuesday should see
- **The same rule was DISMISSED twice on `main`** (MEASURED): alert 5 at `SignInRoutes.cs:82` (the identical shape) and alert 4 at `:75` (the HTTPS rule).
- Both say `won't fix`, dismissed by `kamilDatasec` on 2026-11-29 at 19:57Z, with the reason "the rule fires because the guarded call's name contains 'auth'".
- That conflicts with the rule "never dismissed" as you relayed it.
- The kit fixes `:82` in code (Q-C2, default yes; no change in behaviour) and leaves `:75` and any reopening to you or the product owner.

## Part S result
- **No cause could be established by reading.**
- PR 99's log (MEASURED) shows S12 "two" stopped by xunit at 2m00.003s, with no inner-bound TimeoutException. It started about 43 s into its assembly.
- By reading, every await in the cell is bounded at 30 or 60 s. What is left: (i) a synchronous stretch, with each candidate listed by `file:line`; or (ii) continuations that were never run, for example on a test context whose threads were all busy (UNMEASURED).
- Part S is therefore measurement only:
  - a committed CellWatch (Q-S2), which prints the stuck phase, the synchronization context type, pool counters and `/proc` thread states into the job log's Standard output (MEASURED: that block is printed on a failed assembly);
  - a scratch stress run in three variants.
- No fix.

## BASE-dependent facts (BASE is fixed at 56bfaefb, so these depend on `main` and the origin)
- `main` `dc916df6`: 3640 total, 935 rules, guards 32 and 33.
- PR 102 is open and mergeable. `matching-refs/heads/b2377` has 0 rows.
- The merge-ref numbers above.
- PRs 100 and 101 touch no Server path (RELAYED from Tuesday).
- The X152 branch must still exist.

## Frozen sentences and their source lines (MEASURED, `d2377/facts.out`)
- D-C1: replaces `PanelRoutes.cs:295` to `:297`; `:332` uses `contexts[0]!` (from the source).
- D-C2: `SignInRoutes.cs:82`.
- D-F1: `PanelRoutes.cs:115`, `145`, `152`, `176` to `185`, `228`, `267`, `354`, `369`, `390`, `412` and `413`.
- D-F2: `ScanRoutes.cs:45`, `60`, `67`, `70`, `195`, `197`, `208` and `263`; `ServerHost.cs:77` and `:78`; `LibraryWiring.cs:58` and `:64`.
- D-F4: `PanelRoutes.cs:40` and `:41`.
- D-S2:
  - `HostRig.cs:84`, `115`, `239`, `264`, `270` and `472`;
  - `AgentRig.cs:59`, `78`, `97`, `99`, `112` and `117`;
  - `CompositionRig.cs:94`, `135` and `153`;
  - `SignInFakes.cs:326`, `334` and `490`;
  - `PanelFakes.cs:445` and `:462`;
  - `SignInCellTests.cs:358`, `389` and `411`;
  - `CellBoundTests.cs:27`.

## NEVER RUN
- All six tools on this lane.
- The Step-6 checks script.
- The red-first and green runs.
- The 17 mutants.
- The stress run.
- Whether CodeQL clears D-C1.
- Whether Kestrel's over-limit read throws `BadHttpRequestException` with status 413 (P28 `aboveundeclared`).
- Whether `MaxRequestBodySize` is inclusive (P28 `at`).
- Whether the runtime honours `DOTNET_ThreadPool_ForceMaxWorkerThreads`.

## Census of landed cells pinning what the frozen code changes (over ALL of `tests/`)
- **B01** forces the cell bound on every new cell.
- **H12, A03 and W07** do not change (no project reference, no `/oxpd1` route, no asserted options type).
- **P04, P06, P09, P10, P12, P13, P15, P16, P18, P21 and P22** give the same answers. Reasons per cell are in kit FACTS 7. P09's session is now also ended, and P09 does not assert the session count.
- **No landed cell constructs `PanelScans`.** The only case-insensitive hit is `PanelScanStart`.
- **Tokens I add:** each is on 0 lines at BASE, with positive controls of 37 and 5.
- **Cell names:** K01 and K02 are free in Server.Tests. C01 is avoided because 7 other test projects use it.
- **Census:** 12 files, Fact 62, Theory 25, InlineData 114. It goes to 14 files, Fact 67, Theory 30 and InlineData 131 (PREDICTED).

## Fences
- `gh api -X GET` only, under the OXPd `GH_CONFIG_DIR`, used as an environment value.
- One `git archive` from X152's clone; that is a read.
- No build, no port, no lock, no commit, no `cd`.
- No credential file contents were read.
