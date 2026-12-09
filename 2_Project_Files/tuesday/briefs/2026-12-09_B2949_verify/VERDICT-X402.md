# VERDICT B2949: G1 gate, code-only, seat X402 (kit B2910A), HEAD 667deaac

Reader: one (Opus), Wed 2026-12-09, verdict written about 21:16. Read only. Writes: this file and scratch under `/private/tmp/claude-501/s/298584148433/scratchpad/` only. No build or test run in the project, no fetch, checkout, commit or push, no PR, no comment, no message. Nothing opened under `4_Credentials` or `3_Access_Keys` (the gh config dir was used as `GH_CONFIG_DIR` only, as the commission names it).

Read whole: commission B2949; kit B2910A including Stamp S1-S7 and `READ-WHOLE-BY-TUESDAY: DONE`; prep B2917; ANSWER-1; STATUS (81 lines, last line `READY B2910A-X402: 667deaac...`); diff 3ab03792..667deaac (118+, 4-).

## FOUND

No Blocker, no Major, no Minor. Notes (Info, none against the change):

- **I1 (Info, out of lane, Q2 records).** `src/Datasec.Suite.Server/Oxpd1/AgentHandlers.cs:82-85` (at 667deaac, `git show | sed -n 81,85p`) still says the printer's own session is "the device's inactivity timeout plus 30 seconds, with 300 seconds as the device's" and keeps 330 s. With tonight's device setting of 180 s that comment's premise is stale. X402 does not touch it (Rule 4, Q2 a); it is Tuesday's to card, alongside the README 330 s lines STATUS:74 already records.
- **I2 (Info, instrument).** The commission's `gh run view ... --allow-escape-sequences` is refused by gh 2.103.3 (`unknown flag`); `gh api --allow-escape-sequences repos/.../actions/jobs/<id>/logs` works and is what I used.

## TESTED (instrument inline)

**Q1 Rules as written, nothing more, nothing outside the 3 files.**
- `git diff --stat --no-renames 3ab03792 667deaac` (seat clone): exactly `M src/Datasec.Suite.Server/Panel/PanelSessions.cs`, `A tests/Datasec.Suite.Server.Tests/PanelScreenTimeoutCellTests.cs`, `M tests/Datasec.Suite.Server.Tests/ScanResultRoutesCellTests.cs`. HEAD's one parent is 3ab03792 (`log --format=%H %P`); merge-base 3ab03792.
- Rule 1 (as amended by ANSWER-1 (b)): `PanelSessions.cs:29` `cmp`-equal to ANSWER-1:5's line (LINE29_EQUAL); `:30` is A1 exactly (grep -cF 1).
- Rule 2: A2 `PanelSessions.cs:99` count 1; A3 `:133` count 1; A4 `src/Datasec.Suite.Panel/PanelFrame.cs:54` `grep -cxF` 1 at 667deaac. PanelFrame.cs blob equal at BASE and main (bb0ad4af).
- Rule 3: `ScanResultRoutesCellTests.cs:291` `step < 11`, `:294` `FromSeconds(170)`; the only two changed lines in that file. DERIVED arithmetic: checks at 0..1700 s, gaps 170 < 180; final read `:298` at 1870 s, 170 s after the last press (live) and past the 30-minute window.
- Rule 4: no page, script, Hub, README, `SV/Oxpd1/**` path in the diff (stat above).
- Rule 5: `grep -cF 'FromSeconds(330)'` on PS at 667deaac = 0; control `AgentHandlers.cs` = 1.
- Census: T01 Theory "2:59"/"3:00" (`PanelScreenTimeoutCellTests.cs:18-40`), T02 (`:42-73`), T03 (`:75-98`), T04 (`:100-101`) match the kit's census line for line, including the cookieless Script GET (`GetAsync(client, PanelPaths.Script, null)`, and the rig's client sets `UseCookies = false`, `PanelFakes.cs:519`, so "no cookie" is real). Method names start `T01_`..`T04_` (F11).

**Q2 Time-out values.** An untouched signed-in screen: `PanelSessions.IdleTimeout = TimeSpan.FromMinutes(3)` (`PanelSessions.cs:30`); every `Find` sets `LastUse` (`:99`); `Count`, `Open`, `Find`, `IsLive` all sweep and drop at `>= IdleTimeout` (`:53,65,93,120,133`). So at 179 s the session lives, at 180 s the next request or count drops it and the panel gets 403 SignInAgain (T01, T02, T03). The panel's sign-ins hand the same value to the broker (`Oxpd1/PanelSignIn.cs:391`, `Oxpd1/PanelPhoneSignIn.cs:617`, `git grep IdleTimeout`). That is the rule the kit quotes from C-326 Q4 b (3 minutes; RELAYED via kit WHY and B2917 section 2). Device value: the code reads nothing from the device and names no device value; PS's summary no longer ties the value to anything external (the old "(the broker session's own idle timeout)" is gone). The host's 180 s and the M577's 180 s set tonight are independent and coincide; neither depends on the other (DERIVED). The lab's 180 s read-back itself is NOT TESTED by me (I1 covers the stale AgentHandlers premise).

**Q3 New cells fail on revert, each by a real assertion.** `<lane>/logs/mutants.out`: 4 of 4 MATCH, 4 of 4 undone equal; each mutant build `0 Warning(s) 0 Error(s)` (`mb-*.log`), each run Total 1233, Errors 0. Failure messages read from `mt-*.log`:
- mIdleOld (= revert of the product change, 330 s): T01 "3:00" `Expected: Forbidden Actual: OK` (:31); T02 `Expected: 0 Actual: 1` (:69, Count); T03 `Expected: Forbidden Actual: OK` (:97); T04 `Expected: 00:03:00 Actual: 00:05:30` (:101).
- mSweepAfter: T01 :31, T02 :69, T03 :97, same assertion shapes.
- mNoPressReset: T03 `Expected: OK Actual: Forbidden` (:90); CR10 "window" `Expected: OK Actual: Forbidden` (`ScanResultRoutesCellTests.cs:487` via `:293`).
- mOutcomeReturn: T02 `Expected: 0 Actual: 1` (:54, the `http-equiv` count; the byte compare at :53 cannot see it because ErrorPage renders through the same mutated frame, so :54 is the cell that carries it).
- No time-out and no compile error in any. Tests-first red (`s2-st.log`): exactly T01 "3:00", T02, T03, T04 [FAIL].

**Q4 No product owner name, ticket or C-number in product code.** `grep -cEi 'product owner|C-[0-9]{3}'` on each of the 3 files at 667deaac: 0, 0, 0. Added lines grep `B[0-9]{3,5}|X[0-9]{3}|seat|C-[0-9]+|product owner|Kam|ticket|BACKLOG|CLARIF|tuesday|wednesday` (case-insensitive): 0 hits (pattern control `B2949` matched 1). Commit message: same grep, 0 hits (it carries "Q4 b, Q5 a" and "M577", which ANSWER-1 places in the message).

**Q5 Hosted proof by GET.** `GET actions/runs/48276419426`: head_sha 667deaac9597243cc0f967418f1e7d696350700c, branch `b2910a/x402-panel-timeouts`, event push, attempt 1, completed success. Jobs: linux, windows, rules, secret-scan, each success, attempt 1. Job logs (`gh api --allow-escape-sequences .../jobs/<id>/logs`): linux `total: 6082` x2, `failed: 0`, `skipped: 4`, `0 Warning(s)`, `0 Error(s)`; windows `total: 6082` x2, `failed: 0`, `skipped: 21`, `0 Warning(s)`, `0 Error(s)`; rules `Ran 162 tests`, `RULES: clean (1187 files)`. Equals the expected 6082 / 1187.

**Q6 Non-ASCII, seat ids, B-numbers in repository text.** Non-ASCII bytes (python byte > 127) in the 118 added lines 0 and in the whole diff 0; control file with `\xc3\xbc` counts 2. (My first `LC_ALL=C grep $'[\x80-\xff]'` instrument failed its control under zsh and was discarded.) Seat ids / B-numbers: 0 (Q4 grep).

**PR 280 intersection.** Main by GET `6ba8db43e96231775b73963e37ae6174083d7eac`; PR 280 merged true, merge commit 6ba8db43, 10 files all `added` under `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/` and `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Security/`. Compare `main...667deaac`: ahead 1, behind 1, merge base 3ab03792, the same 3 files. Intersection with PR 280's files: 0 (control: PR 280 against itself 10). PS, SR and PanelFrame.cs blob shas at main equal BASE's (543a1110, 88de4d86, bb0ad4af). Open PRs 0; `matching-refs/heads/b2910a` = the one branch at 667deaac.

## NOT TESTED

- No build, test or mutant re-run by me (commission forbids); mutant and red results are read from the lane's logs.
- The M577's 180 s setting and its read-back (another seat's write); STATUS Step 1b's 60 s read is RELAYED.
- CodeQL / code scanning results for 667deaac.
- The merged result on 6ba8db43 (disjoint by path, DERIVED to add X407's cells to the total; not built).

## HOW

Read tool for the kit, prep, ANSWER-1, STATUS. Read-only git verbs (`diff`, `show`, `log`, `rev-parse`, `merge-base`, `grep`) in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2910a-x402/clone` with `--no-optional-locks`. `gh api` GET only with the project's `GH_CONFIG_DIR`. Lane logs read with grep. Every grep count paired with a control where a zero carried the claim.

GATE B2949-X402: GO
