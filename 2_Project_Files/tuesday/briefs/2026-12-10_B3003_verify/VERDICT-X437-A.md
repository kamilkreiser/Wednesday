# VERDICT B3003A (whole-lane reader): X437, kit B2994A, OXPd Lane B, phone sign-in server

I read this commission in-session as reader B3003A (claude-opus-5-5). I started at Thu 10 Dec 2026 23:06:55 AEDT and wrote this file at about 23:11 AEDT (from `date`). The commit under review is `a76762cd833206c7e8e7a7d1845348774310b921`, branch `b2994a/x437-oxpd-phone-sign-in-server` of `datasecau/OXPd_2`.

## Read whole
- The commission B3003.
- The kit B2994A, its RULES and its Stamp.
- The drafter report B2994, including Lane B, the BLUF, D1 to D3, Q-A to Q-G and UNMEASURED.
- ANSWER-1.
- The STATUS, including RESULT, DEVIATIONS and FOR RECORDS.
- BACKLOG items 433, 437, 438, 462, 463 and 464, at BACKLOG.md lines 3419-3466 and 3660-3684.
- The full diff 087be3f3..a76762cd, sources and tests.
- These sources at a76762cd: PhoneLink.cs 194-340, PanelPhoneSignIn.cs 146-300, PhoneLinkRoutes.cs 30-200, PanelSignIn.cs 325-350 and 368-384, and README lines 218-284, 336-366 and 884-900.
- The seat's mutant logs (`<lane>/logs/mutants.txt`, `mt-*-server.log`, `mt-*-entra.log`) and `hosted3.out`.

## Verified at source (MEASURED)
- **Commit and parent.** `git log` in the lane clone shows a76762cd with exactly one parent, 087be3f3ba9b8251d806ed97f546a18bd657afbf.
  - Author and committer are kamil.kreiser@datasec.com.au.
  - The subject equals the kit's commit subject.
- **Branch and main.** GitHub GET of matching-refs/heads/b2994a returns one ref, at a76762cd. Main is 087be3f3. There are 0 open PRs.
- **Owned paths.** `diff --name-status --no-renames 087be3f3 a76762cd` lists exactly 10 paths, all `M`.
  - They are equal, line for line, to `<lane>/gate/owned_x437.txt`: PL, PS, PR, AH, SRD, ES, CT, RT, MT, ET.
  - The total is 227 lines added and 21 removed.
- **Hosted run 48540214309.** It is a push run on the branch; its conclusion is success, and check-runs are 4 of 4 success. I read the job logs myself with `gh api --allow-escape-sequences -X GET repos/.../actions/jobs/<id>/logs`:
  - windows: `total: 6256` (x2), `failed: 0`, `skipped: 21`, `GUARD: clean (49 files)`.
  - linux: `total: 6256` (x2), `failed: 0`, `skipped: 4`, `GUARD: clean (48 files)`.
  - rules: `RULES: clean (1217 files)` and `UNIT-TEST FLOOR: ran 162, floor 162`.
  - These match the expected 6256 and 1217.
- **Red at the base, green at the head (MEASURED, my own scratch run).** The scratch copies are under `/private/tmp/claude-501/s/134979776364/scratchpad/b3003a/` and were made by `git archive`. The project's nuget cache served only as a read-only RestoreFallbackFolder, the proxy was closed, and no whole-solution run was made.
  - At 087be3f3 with the head's 4 test files: build rc 0 with 0 warnings. Server.Tests filtered to C27, C28, PL11, PL12 (2 rows), M14 and the controls PL09, M01 and C09: 11 run, **2 failed: PL11 and M14**. Entra.Tests E30: **1 run, 1 failed**. So the red set is exactly PL11, M14 and E30.
  - At a76762cd: build rc 0 with 0 warnings, the same 11 cells with 0 failed, and E30 with 0 failed.
  - My own combined mutant on a copy of the head: mBeginFirst (`begin()` moved above `Live` in `Spend`, nothing cancelled) together with mHoldAny (the `!took` branch never taken). Result: **PL11, PL12 unknown and PL12 full red**; C27, C28, M14, PL09, M01, C09 and E30 green. That agrees with the seat's per-mutant logs. All three seat passes are on file, and each mutant reds only its own named cells; mBeginFirst reds both PL12 rows (failed: 2 in `mt-mBeginFirst-server.log`).

## Rules, each as written (MEASURED by reading the diff and the head source)
- **Rule 1 (437): met.**
  - `PhoneLink.cs:244` keeps the three-argument form as `=> TryHold(phoneKey, error, code, out _)`.
  - The new form at `:250` sets `took = false` first and `took = true` only on the move from Away to Matching (`:275`).
  - `PhoneLinkRoutes.cs:151` uses the new form. At `:152-157`, a Matching result with `took` false returns 400, and it returns before `Set-Cookie` (`:159`), before any body, and before `signIn.Cancel` (`:170`).
  - PL11 pins all of this.
- **Rule 2 (463): met.**
  - `PanelPhoneSignIn.cs:171` reads `PhoneLinkState end = entry.Link.Pick(pick, out string? code);`, and `:172-175` return Waiting for Linked or Away.
  - The old separate state read is gone.
  - `PhoneLink.Pick` (`PhoneLink.cs:287-291`) returns any state other than Matching unchanged, so Linked or Away still changes nothing.
  - The summary at `PS:150-158` says one Pick reads the state.
- **Rule 3 (464): met.**
  - `EntraSignIn.cs:149` calls `Cancel(state);` just before the InvalidArgument throw. The exception and its reason are unchanged.
  - The summary at `:132-134` says so.
- **Rule 4 (462): met as ruled.**
  - The value at `AgentHandlers.cs:86` is still `FromSeconds(330)`. The comment at `:83-84` names the lab M577's 180 s ("210 seconds by this rule") and says "the value is not changed here".
  - README line 224 keeps 330 s. Lines 282, 364, 377 and 892-895 say three minutes.
  - The STATUS RULE 4 TABLE matches my reads: `PanelSessions.cs:30` is `FromMinutes(3)`; `PanelSignIn.cs:391` and `PanelPhoneSignIn.cs:798` pass `PanelSessions.IdleTimeout`.

## LEGAL replies, wiring, items 466 and 467
- **LEGAL replies: none changed (MEASURED by reading the code paths).**
  - The new 400 is reached only by a second callback that passed `FindAway` while the link was still Away. `FindAway` (`PS:284-300`) matches through `HoldsState`, which needs Away (`PhoneLink.cs:221-229`).
  - A later callback, such as a phone reloading the number page, no longer finds the link. It falls to `Oxpd1SignInRoutes.CallbackAsync` (`PanelSignIn.cs:344-350`), exactly as at the base.
  - A single callback answers as before; PL09, M01 and C09 are green at the head.
  - Rule 3 changes no reply on either route. The phone route still draws the Refused end (M14). The panel route's catch at `PanelSignIn.cs:378-381` still answers 403 SignInAgain.
  - Rule 2 gives the same outcome for every state.
- **Nothing newly wired.** The added src lines contain 0 `Map*`, `app.Use`, `AddSingleton` or logger calls (grep count 0; positive control `TryHold` on added lines = 4). The 1.9-floor line holds.
- **466 (Cancel during the redeem): not touched, not worse.** CompleteAsync on a code that passes the rule is unchanged, and `TryPick` and Cancel's ends are unchanged.
- **467 (taps before the panel script): not touched.** No panel asset or page changed.

## Findings
- **Minor-1, README text not true for every path (MEASURED, by reading).** The README lines in question:
  - `src/Datasec.Suite.Server/README.md:895` (this commit's own wording): "The broker session the upload needs idles out on the same three minutes (the panel's sign-ins give the broker the panel session's idle time)".
  - `README.md:364` (the line was edited, its bracket kept): "(the broker session's own idle time)".

  Both hold only for panel sessions made by the panel's own sign-ins, which are the sign-in on open (`PanelSignIn.cs:391`) and the phone sign-in (`PS:798`). A panel session opened by `POST /panel/entry` with the agent's (token, device) pair (README 252-264) rests on the agent route's broker session of 330 s (`AgentHandlers.cs:86`, `:138`).
  - On that path the claim on line 895 that "the host cannot store such an upload even if it kept the scan" is false between 180 s and 330 s.
  - Kit Rule 4 required "three minutes" on these lines, which the seat delivered. The over-broad brackets are the seat's own wording.
  - Fix in a follow-up: say "for a panel session made by the panel's own sign-ins; one opened by the agent's token rests on the agent's 330 s broker session".
  - Not a code defect and no reply change, so it does not block.
- **Minor-2, records (DERIVED from BACKLOG's own closing text).** The kit's step 8 and STATUS "FOR RECORDS" put 462 among the items "met".
  - Item 462's closing clause reads "stays open until the value follows the device's timeout and the README's lines are true". The value is still a fixed 330 by Rule 4, so 462 does **not** close by its own text. It is half-met (comment and README).
  - The records pass should add a note and must not tick it.
- **Info-1 (DERIVED).** The commit body and `PhoneLinkRoutes.cs:36-38` say "a later callback of the same state that finds it Matching is 400". In fact only a callback that raced the first one (both passing `FindAway` while Away) can reach this branch; a truly later one goes to the agent route's callback as before. The wording is accurate in substance but could be read as "a reload gets 400". The PR body below says "racing".
- **Info-2 (MEASURED).** The 400 sets no `Cache-Control: no-store` and leaves the losing request's phone-key cookie uncleared (kit Q1 a: "no `Set-Cookie`"). This is ruled, and the cookie ends at its Max-Age.
- **Info-3.** These are all housekeeping implied by the cells and RULES, not unruled changes: the new `using Microsoft.AspNetCore.Http` in RT, `PhoneRig.StartAsync(noHost)` (ruled by C27), and the range updates in the class summaries (M01-M14, C20-C28, PL01-PL12). STATUS records D3 (the mQrNoHost mutant's `host!`); it is a mutant-only edit, never committed.
- **Unruled changes: none found.**

## Which BACKLOG items close by their own closing text (DERIVED)
- **433: closes.** Both null-host branches are pinned: C27 for the 503, with no cookie and a count of 0, and C28 for the QR 404. The mutants mNoHostStart and mQrNoHost prove each one.
- **437: closes.** The per-call result and its race cell PL11 both landed.
- **438: closes.** It matches the fix shape: PL12 unknown makes 65 posts of an unknown link, then a live start gets 302. The full row adds 48 direct Begins, and mBeginFirst reds both rows.
- **462: does NOT close** (Minor-2).
- **463: does NOT close.** The code is met, but the item reads "and a cell pins it", and by kit Q2 a there is no cell.
- **464: closes.** The fix is in `CompleteAsync`, the one code path that both the phone route (`PS`) and the panel route (`PanelSignIn.cs:376`) use. Cells M14 (phone route, end to end) and E30 (Entra) pin it. No server cell drives the panel route's refused code; the shared code is what is pinned.

## FOUND / TESTED / NOT TESTED / HOW
- FOUND: Minor-1, Minor-2, Info-1 to Info-3. No Blocker, no Major.
- TESTED (MEASURED):
  - Commit and parent, the owned list, the refs and main by GET.
  - Hosted job logs by GET.
  - Base red and head green for all 7 new cells in my scratch copies, with the controls.
  - The combined mutant mBeginFirst + mHoldAny.
  - A grep for new wiring or logging.
  - A non-ASCII count on added lines: 0.
- NOT TESTED:
  - No whole-solution run (the hosted run stands, 6256 and 0 failed).
  - mPendingKept, mNoHostStart and mQrNoHost were not re-applied by me; I read the seat's logs.
  - Nothing on a printer, a phone or a tenant.
  - The race in PL11 is driven by direct calls, not concurrent HTTP.
- HOW: read verbs only in `!CODING` (`git show`, `diff`, `grep`, `gh api -X GET`). Builds and tests ran only in my scratchpad copies.

## PR title and body (draft)
**Title:** Phone sign-in server: the number goes only to the callback that held the code; a refused code frees its pending sign-in

**Body:**
Hardens the phone sign-in by link on the server side. No reply to a single, ordinary sign-in changes.

- `PhoneLink.TryHold` gains a per-call result (`took`), true only when this call moved the link from Away to Matching. The callback route uses it: when two callbacks of the same state race past the lookup, only the one that held the code is shown the number. The other gets 400 with no body and no cookie, and cancels nothing. The three-argument form stays.
- `PanelPhoneSignIn.TryPick` reads the link's state once, through `Pick`, so a callback cannot land between a state read and the pick. A link still live or awaiting its callback is Waiting, unchanged.
- `EntraSignIn.CompleteAsync` drops the started sign-in before it refuses a code outside its rule (InvalidArgument, nothing sent). A refused code no longer holds one of the 64 pending places for 10 minutes. This covers both the phone and the panel callback routes.
- The sign-in agent's idle timeout stays 330 s; its comment records that the lab M577 reads 180 s (210 s by the same rule).
- The server README now gives the panel session and the panel's own broker sign-in their real idle time of three minutes. The agent route's broker keeps 330 s.

Tests (+6 Server, +1 Entra):
- C27: no host name means a proven start answers 503 with no entry.
- C28: no host name means the QR of a held link is 404 with no body.
- PL11: two racing callbacks get 200 then 400, and the sign-in is still pending.
- PL12, rows unknown and full: a pending-bound's worth of refused Sign in posts starts no Microsoft sign-in, and a live link is then spent.
- M14: a held code with a space draws the refused end and frees the pending sign-in.
- E30: InvalidArgument frees the started sign-in, so the same state is then unknown.

Each new cell was shown to fail against a mutant of the code it guards.

Follow-ups, not in this change:
- The README's lines 364 and 895 should name the agent-token panel session's 330 s broker.
- The idle timeout should follow the device's own reading.
- A cell for the pick's single read needs a seam.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

VERDICT B3003A: GO
