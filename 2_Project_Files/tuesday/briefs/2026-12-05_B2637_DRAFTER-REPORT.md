STARTABLE: YES (once Tuesday stamps S1 to S8; nothing in the clone or on the origin blocks an adoption at 14:06 AEDT)

# DRAFTER REPORT, commission B2637 (seat X272, successor of X266 on lane A / OXHR slice 1)

Drafter: read-only Opus, for Tuesday s411. First `date` 13:52:27 AEDT, last 14:06:00 AEDT, Sat 2026-12-05.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2637_SEAT-X272_oxpd2-host-teams-scan-and-mail-send-successor.md` (85093 bytes, 271 lines, sha256 0f3ca440277b04baf79eea66f1b29cb4f0dbd5683627e17cb0ab1e3c68f5889c; 9 four-underscore lines: S1 to S8 and READ-WHOLE).
Sidecar: same path + `.measured` (188 lines). `stamp_check.py <kit>`: 185 claims, 185 measured, rc 0.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s411/d2637/` (`x266.diff`, `anchors.py/.txt`, `correction1.txt`, `logcats*.txt`, `gh-reads.txt`, `tools-state.txt`, `misc.txt`, `pointers*.txt`, `base-delta.txt`, `job-rules.log`, `build_kit.py`, `side.py`, `carry-check.txt`).

## BLUF
The kit is X266's stamped kit with the parts the commission names rewritten: seat X272, STATUS and HANDOVER `2026-12-05_B2637_X272_*`, pane `Datasec/OXPd2-X272`. The lane folder, clone and branch stay X266's. Step 0/1 ADOPT the clone. The reading list is cut. Step 3 is the HANDOVER's Next 1 to 5, then Steps 4 to 8. The window is 240/225/270. CORRECTIONS 1 and 2 have their own section, named by the S1 slot label. FOR RECORDS gains two lines. A program checked the carried sections: D1-D9, OWNED PATHS, SHARED FILES, NEW CELLS, MUTANTS, REQUIRED, CONTROLS, TOOLS, STANDING, HOLDS and the PREDICTIONS rows are all verbatim (`carry-check.txt`; a control with a planted change does not match). X266's S2 numbers are now in the kit body (PREDICTIONS), because the new S2 slot is empty.

## Facts re-measured (instrument; control)
- origin main 06cfc211b38c8382502b0045efb6e6af872fcd1d; open PRs 0; matching-refs heads/b2631a 0 (control heads/b26 14); heads/b2637 0. Source: `gh api -X GET` at 13:54:20.
- Clone: HEAD 06cfc211, branch b2631a/x266-host-teams-scan-and-mail-send, rev-list 06cfc211..HEAD 0, push URL datasecau/OXPd_2. `status --porcelain` shows 8 ` M` rows and no `??`. diff --stat: 8 files, +443, -28. `git diff | shasum`: fc0d4bd08d241dfc5c6d0db4c5772435a7ab62ba9c401aa31382792ee8a667c1.
- Tools: `<src>` and `<lane>/gate` both match THE TOOLS, 6 of 6 (heavy.py df9add82... = S8). Lane state: no `keep` folder, no mutants json, `predictions.txt` sha 273982... (equal to X266 STATUS). `pgrep -fl b2631a-x266` printed nothing (control zsh: 2 lines). No wave1 lock is held (control heavy-slots counts 1). `heavy-slots` reads '2\n'.
- Panes: only %1494 (X267). No X266 pane.
- `bc60ff07..06cfc211` changes only ci.yml and two build/tests files. That is why X266's drafter's MEASURED marks over `<t>` are relayed, by program, for 85 claims on identical lines.
- BASE push run 47457399500, job `rules`, log fetched by gh GET: `Ran 161 tests`, `UNIT-TEST FLOOR: ran 161, floor 161`, `RULES: clean (1125 files)`. Hosted durations of the last 4 main push runs: 5m41s to 8m32s.
- The 12 planned mutant OLD spans each count 1 over X266's tree. Control: the plain `rootList: false` line counts 2 in SharePointRoutes and 2 in MailflowRoutes, and an absent text counts 0.
- BACKLOG: 312 at :2415 and 287 at :2215, both `[ ]`.

## The window arithmetic
X266 allowed 130 heavy minutes. Its Step 1 jobs used about 7 (gate.log 13:33:30 to 13:39:52, plus a 208 s test run), so 123 remain. Adoption 15 + cut reading and Step 3 rest 75 + heavy 123 + checks, commit and push 12 = **push by Step 0 + 225**. Plus the hosted run, 15 (measured 5.7 to 8.5 min) = **READY at Step 0 + 240**. No new heavy job after +245. **HARD STOP at +270** (READY + 30 for slot waits).

## Where the HANDOVER disagreed with the clone or BASE
1. `StartAsync(AppGraph, PanelProfile)` is at `PanelAppRouteCellTests.cs:478`, not `:653` (`:653` is a brace).
2. "Moved verbatim": the helper's starter call drops the `!` of `uiContext!`.
3. "Class summary extended" (MailflowRoutes): it also rewrites the landed sentence at BASE `:20`-`:21`, "nothing marks, moves, writes or sends a message". The ScanRoutes, PanelScans and PanelScan summaries are rewritten too. D7 says "no other summary line changes", so the kit KEEPS these rewrites as DEVIATIONS and the G1 brief asks about them.
4. ScanRoutes adds the usings `Datasec.Suite.Graph` and `Datasec.Suite.Teams`; the HANDOVER does not name them.
5. The SharePointRoutes summary adds "a later page's handle keeps it" and a `SitesPage` cref. This compiles: `using ...Apps.SharePoint` is at :6.
6. `ServerHost.cs:70` (also in the commission) is a comment. The AddFilter is at `:78`.

Everything else in "In hand" matched the diff, and every D-order matched by reading.

## CORRECTIONS as the kit words them (section CORRECTIONS)
- CORRECTION 1: source lines printed at 06cfc211:
  - `LibraryWiring.cs:211` `        Client = new HttpClient(Handler, disposeHandler: false);`
  - `ServerHost.cs:78` `        builder.Logging.AddFilter("Microsoft.AspNetCore.Hosting.Diagnostics", LogLevel.None);`
  - `ServerHost.cs:70` is the comment "...so the category is off (None), not at Warning..."
  - `IHttpClientFactory|AddHttpClient` in src: none, rc 1.

  Added, MEASURED: the product's only M.E.Logging category is `Datasec.Suite.Server.Oxpd1.AgentFrame` (AgentFrameRecorder.cs:30). GraphClient's logger is Serilog and the host passes none (LibraryWiring.cs:36-39).

  The new rule: STATUS prints the distinct categories LogCapture saw in TS05's flow and in MC03's. The seat STOPs only if a category the product's code logs under on those flows is absent. A missing Hosting.Diagnostics or System.Net.Http.* goes under OUTSIDE THE FRAME. Items (vii) and (viii) stand.
- CORRECTION 2: `OutcomeOf`'s default arm tells `DraftSpent` as MayHaveBeenSent; `MailComposeException.cs:12` reads "nothing was sent". The arm is KEPT and named under DEVIATIONS, and the G1 brief asks B3.

## D-decisions (the drafter's; Tuesday may overturn)
- D-A: the mutant file keeps X266's name `mutants_x266.json` (THE MUTANTS is token for token). The header names it as the one exception to "every new file carries x272".
- D-B: run labels are prefixed `x272-` so X266's `logs/s1-*` are never overwritten. The heavy owner label becomes `'B2637 seat X272'`.
- D-C: Step 7 check (5) adds `_B2637_` and `_X272_` controls (the pattern already matches them).
- D-D: Q-D2 and Q-D8 are rewritten; Q-D1, Q-D3 to Q-D7 and Q-D9 are carried. The kit relays X266's S4 answers and Tuesday answers again.
- D-E: the summary rewrites (disagreement 3) are kept as DEVIATIONS, not reverted.

## Q for Tuesday (each with a default)
- Q1: Should S3 also print the clone's diff sha256? (default: yes, as the slot label says)
- Q2: Is the S2 re-pin rule clear for an adopted clone? Its HEAD stays 06cfc211 until the pre-push rebase. (default: yes, as written)

## UNMEASURED
- The hosted totals 4985 and skipped 4/21, and GUARD 48/49 and 46/47. These are relayed from X266's S2; the linux and windows job logs were not fetched.
- TeamsMessages `:106`, relayed from X266's FACT 3.
- GraphClient `:462`-`:530` no-wait rules, relayed from the HANDOVER.
- `dotnet --version` and gitleaks, relayed from X266's STATUS.
- Whether X266's code compiles: no one has built it.

## Outside the fences
None. Writes went only to the kit, the sidecar, this report and scratch. In `<clone>` the drafter used READ git verbs only, all with --no-optional-locks. `gh` was `-X GET` only, under OXPd's GH_CONFIG_DIR, and printed no token. No cd, no /tmp, no write in `<project>`.
