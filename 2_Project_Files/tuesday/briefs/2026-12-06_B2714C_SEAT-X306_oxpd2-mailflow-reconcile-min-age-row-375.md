From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is seat X306 (commission B2714, kit B2714C = lane OXM2): ONE new reconcile cell, R17, pins the restamp of a reference's age when the reconcile's OWN send ends unknown (owed 375).** After that send, the clock moves by LESS than the minimum age and the reconcile must end `SendOutcomeUnknown` with nothing sent. One commit: ONE landed test file modified (`tests/Datasec.Suite.Mailflow.Tests/ReconcileTests.cs`), added lines only, NONE added, **NO product line changes**. The cell is YOURS, written exactly to THE CELLS. Its label, rows, scripts, expected tuples and properties are frozen; the drafter compiled nothing. The drafter's never-compiled prototype is `<src>/r17_prototype.txt`, and you MAY start from it. **The three mutant rows are FROZEN whole** (`mutants_x306.json`, every OLD counted once at BASE by the drafter). Every file, folder and branch of yours carries `X306`, `x306` or `b2714c-x306`. Any `.tools/b*` folder, branch, STATUS or `owner.txt` without one of these is NOT yours: read it as a claim only, never write it, never break its lock. **No history.md entry, even at wrap: STATUS only.**

**Seats share ONE inbox and ONE process table.** Beside you may run: a records seat (`Datasec/OXPd2-R*`, R429 above all), a gate pane, and any OXPd seat Stamp S3 names (seat X304 and seat X305 above all). None counts against you or is yours. You work in YOUR clone only (`<clone>`), never in another seat's clone and never in `<repo>`. Every heavy job goes through `heavy.py` and its lock. **You never start azbridge, never touch the M577 or its address, never run `az`, never open a browser. Nothing deploys, prints or sends mail. No tenant, mailbox or Graph service is called: every cell runs against the landed fakes (`ReconcileMailbox`, `StepClock`).** No HPSM or HPSM-POC item. No Jira call. No records file. Nothing of Log Analytics, telemetry or an audit feed.

Marks: **MEASURED** = printed by the drafter (sidecar `.measured`); **DERIVED** = reading or arithmetic; **RELAYED** = read in another record; **UNMEASURED**; **PREDICTED** = expected, never run; **NEVER RUN** = a STOP-severity check nobody ran on a real output (a failure traced to this kit's wording is `STOPPED: NEEDS TUESDAY`, never yours to amend).

Drafted 2026-12-06 by a read-only drafter (Opus) for Tuesday s451 (commission B2714, lane C), from sweep B2705 row Q1 and owed item 375 (`<project>/BACKLOG.md` line 2932 at sha256 `f627ea7b...`; a records landing may move it, so find it by `grep -n -E '^375\. '`). THE FORM is kit B2706C (seat X303, landed as pull request 213), with its report and X303's STATUS. The drafter's first `date` printed `Sun  6 Dec 2026 12:38:35 AEDT`. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s451/d2714c`.

**What the drafter RAN:**
- `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`: main, check-runs, open pulls, `matching-refs`, `compare`, the main push run's jobs and job logs, and BASE's tarball into `<d>/src/`. The tarball was unpacked without `certificates`, `.key` or `.pem` names; a listing of 1389 entries held 0 such names, and 1132 files were written.
- `shasum`, `grep`, `sed`, `awk`, `wc`.
- `gen_mutants.py`; `mutants_c3.py --list`.
- `apply` then `undo` of each of the three rows on a scratch copy of BASE with the prototype cell inserted.
- `git init`, `add` and `write-tree` in a scratch copy of BASE (`<d>/proto/lane/clone`, no commit), then `checks_x306.py` over it.
- `moved_x306.py`; `readlist2714c.py`; `words.py`; `tmux list-panes`.

**NOT run by the drafter:** a clone, restore, build, compile, test, mutant RUN, lock, commit, push, card read, device, tenant or Azure call. **No C# of this lane was compiled by the drafter.** Every test number below is PREDICTED.

**BASE is the origin's `main` `d1092ee0e869ce6820fd746536c2cf9b2f173810`.** MEASURED: `commits/main` by GET at 12:39:25, one parent `2bc821b2`, the squash of pull request 213; seven check-runs `completed success`; open pull requests 0.

**THE BASE RULE:** the seat STOPs if `git merge-base --is-ancestor d1092ee0e869ce6820fd746536c2cf9b2f173810 HEAD` is not rc 0. It is checked at Step 1 after the switch, and again before the push.

Stamp S2 may re-pin BASE to a later `main` that holds `d1092ee0`. **The landing of seat X304 (SIGN1 fix round 2, branch `b2702a/x300-signin-on-app-open-rb2`) is EXPECTED before or during your run.** It touches none of THE FILES and none of the STOP list: see SHARED FILES AND MAIN.

You cut ONE branch `b2714c/x306-mailflow-reconcile-min-age-row` from BASE, add ONE commit inside THE OWNED PATHS, and push only that branch. Tuesday opens and lands the pull request.

## THE AUTHORITY (quoted, never paraphrased)
- **Owed 375** (`<project>/BACKLOG.md:2932`): "the restamp of a reference's age when the reconcile's own send ends unknown is pinned by no cell, so a change that kept the first stamp would let a reconcile after that send pass the age check at once"; its WHERE: "`src/Datasec.Suite.Mailflow/MailComposer.cs` lines 363 and 370 (`MarkUnknownSend` with the clock's time, in the settled send that the reconcile shares) and `src/Datasec.Suite.Mailflow/MailDraft.cs` line 193 (`MarkUnknownSend`), against cells R10 and R11 of `tests/Datasec.Suite.Mailflow.Tests/ReconcileTests.cs` (lines 353 and 373)"; its WHY: "owed to a later Mailflow cell change: a row shaped like R10 that, after the reconcile's own unknown send, advances the clock by less than the minimum age and asserts SendOutcomeUnknown with nothing sent; this item stays open until it lands".
- **Its source** (RELAYED, gate B2688's VERDICT, finding m-1): mutant `mKeepFirstStamp` ("`MailDraft.cs` `MarkUnknownSend` writes the stamp only when `_unknownSince == 0`") "Built 0/0; ran 168, **Failed 0**". **This kit freezes that mutant and two narrower ones** (THE MUTANTS).
- **NOT in this lane:** owed 374 (the README's Limits sentence, which waits on the first caller of the reconcile) and owed 275 (the window measured against a tenant). Sweep B2705 says: "374 is NOT in it".
- **Every D-line and Q-line below is Tuesday's, as coordinator; none is the product owner's.**
- Landing rule (`<project>/CLAUDE.md:82`, MEASURED `grep -n -i squash`): "Tuesday lands a pull request by SQUASH, pinned to the reviewed head (`--match-head-commit`), one parent". Seats push a branch only.

## BLUF
1. **One path, `M`** (THE FILES): `MT/ReconcileTests.cs`, by you, ADDED lines only. No file under `src/**` changes; check (2) proves it.
2. **The cell:** R17 in `ReconcileTests`, a Theory with **2 rows** (`notacted503`: the reconcile's own send not sent again after a 503; `cancel`: the caller cancels that send). That makes **2 test cases**.
3. **Three product mutants, all FROZEN:**
   - one over `MailDraft.cs` (keep the first stamp everywhere);
   - one over each of the composer's two restamp lines (`:363` and `:370`).
   Every one is applied and undone, never committed.
4. **Totals:**
   - Mailflow executable `Total:` + 2 (PREDICTED 168 -> **170**).
   - Hosted total + 2 (PREDICTED 5226 -> **5228** at BASE).
   - Rules + 0 (**1132**); unit `162` / floor `162`.
5. **Gate and slot:** ONE G2 gate (commission B2714; Q-5). One OXPd heavy slot.

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). `<project>/2_Project_Files` (`<repo>`) is **READ ONLY**.

**Your clone:** `<project>/.tools/b2714c-x306/clone` (`<clone>`), origin `git@github.com:datasecau/OXPd_2.git`. **Lane folder:** `<project>/.tools/b2714c-x306` (`<lane>`). It was absent at drafting: a listing of `<project>/.tools/` matched 0 names for `x306|b2714c` by `/usr/bin/grep -i -c` (control `x30[0-9]|b27`: 7 names, MEASURED 12:47:23).

**Tools** `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s451/d2714c/seat-tools/` (READ and COPY only).

**Short names:**
- `MF` = `src/Datasec.Suite.Mailflow`; `MT` = `tests/Datasec.Suite.Mailflow.Tests`.
- `<F>` = kit B2706C, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2706C_SEAT-X303_oxpd2-sharepoint-scan-cells-and-limits.md` (THE FORM; READ ONLY, by the ranges of THE READ LIST).
- `<F1>` = kit B2701A (`.../briefs/2026-12-06_B2701A_SEAT-X298_oxpd2-up-pull-dialog-and-release-pins.md`, `<F>`'s own form).
- `<K>` = kit B2686A (`.../briefs/2026-12-06_B2686A_SEAT-X291_oxpd2-up-pick-and-release-host.md`).
- `<M>` = kit B2684A (`.../briefs/2026-12-06_B2684A_SEAT-X290_oxpd2-mailflow-reconcile-guard-275.md`: the landed Mailflow lane that wrote R13 to R16, pull request 206).

**THE WORKING DIRECTORY:** you never type `cd`. Every path you hand a tool is ABSOLUTE and single-quoted (`<project>` holds `!`). `heavy.py` runs its ONE command with its working directory set to its 4th argument, always `'<clone>'`. **Port block: none.** **No Chrome, no browser of any kind.**

**You do NOT:**
- open, comment on, close or merge a pull request;
- push any ref but your branch; force-push; or amend, reset or rebase a pushed commit;
- call Jira;
- write any file of `<repo>`; any file of `<project>/1_Project_Definition/**` but your STATUS, HANDOVER and Step-0 copy in `Briefs/`; or any file of `<project>/.tools/b*/**` but `<lane>`;
- write `heavy-slots` or a lock folder except through the runner;
- change any path outside THE OWNED PATHS (every `MF/**` file, `MT/ComposeFakes.cs` and `MT/MailFakes.cs` above all);
- read `Source_Documents/`, a key folder, `<project>/4_Credentials/.env` or a sibling project;
- send HTTP but through `gh api -X GET` and `git`;
- delete anything (quarantine to `<lane>/_quarantine/`).

model: **claude-opus-5-5** (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `grep -n -i opus`). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (MEASURED). The routing row is C2 (`fleet/specs/model-routing.md:92`, MEASURED). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.**

Gate: **ONE G2 gate** (`model-routing.md:109`, "tests-only ... follow-ups whose mechanism a prior gate already measured"; the commission's gate; Q-5). **Round count: this is round 1 of 2 on lane OXM2.** The one earlier gate of this code by name is `GATE B2688-X290: GO WITH FINDINGS` (VERDICT line 118, MEASURED), which wrote m-1 = owed 375.

## PRIOR WORK (Step 1 prints this table with the line that proves each row: `ALREADY-ON-MAIN` or `WORK`)
| Item | At BASE (MEASURED over `<d>/src`) | After this round |
|---|---|---|
| 375 | The label `R17_` is on 0 lines of `MT/ReconcileTests.cs` (control `R1[0-6]_` 7 lines: `:353` to `:469`). R10 (`:358`, `:364`) and R11 (`:379`, `:383`) advance the clock by the WHOLE `MinimumReconcileAge` before each reconcile. `MF/MailComposer.cs:363` and `:370` call `created.MarkUnknownSend(_time.GetTimestamp());` (2 lines). | R17 |

**PRIOR-WORK CHECK** (Step 1, right after the clone and the switch, before any build; in `<clone>` at YOUR BASE, each with its control; Tuesday re-runs (a) and (b) at the stamp):
- (a) `gh api -X GET repos/datasecau/OXPd_2/git/matching-refs/heads/b2714c --jq length` prints `0`, and no pull request comes from such a branch. Control: the same over `heads/b27` printed `5` at 12:42:13 (MEASURED).
- (b) `git -C '<clone>' --no-optional-locks grep -c -E 'Task R17_' HEAD -- tests/Datasec.Suite.Mailflow.Tests` prints nothing, rc 1. Control: `'Task R1[0-6]_'` prints one line ending `ReconcileTests.cs:7` (the drafter's same `git grep -c` over BASE's tree in its scratch repository printed `37f933de4462c83c8949f75cb1491f02242e5218:tests/Datasec.Suite.Mailflow.Tests/ReconcileTests.cs:7`; at HEAD the prefix is `HEAD`).
- (c) `python3 -I -B '<lane>/gate/mutants_c3.py' '<lane>/gate/mutants_x306.json' --list` prints three rows and the last line `LIST: 3 mutants, 1 suites, 56 cells`, rc 0 (MEASURED).
- (d) `ls '<project>/1_Project_Definition/Briefs/' | /usr/bin/grep -i -c -E 'x306|b2714c'` prints 0 before your Step-0 copy. Control: `x303|b2706c` printed 3 (MEASURED 12:50:49).

**If R17 is already at YOUR BASE: `STOPPED: NEEDS TUESDAY already on main at <sha>: 375`.** A READY without `## PRIOR WORK` is returned unread.

## THE READ LIST (sized; bytes MEASURED by `<d>/tools/readlist2714c.py`, output `<d>/readlist.txt`; read each range with `sed -n '<a>,<b>p'` or the Read tool with offset and limit)
| # | What | Bytes |
|---|---|---|
| R1 | This kit (your Step-0 copy), whole | about 54000 |
| R2 | `<project>/CLAUDE.md`, whole | 12166 |
| R3 | `<F>` lines 107-111 (THE CONTROLS), 131-143 (THE WORK), 173-182 (REFUSE AT ONCE), 184-186 (SHARED FILES AND MAIN), 192-193 (HEAVY) | 1849 + 8808 + 1400 + 1931 + 1431 |
| R4 | `<F1>` lines 145-157 (THE WORK: the Step 1 setup form that `<F>` Step 1 points to) | 8710 |
| R5 | `<K>` lines 126-130 (the compile pass, the red classes), 147-159 (THE WORK's command forms), 210-211 (HEAVY) | 3038 + 8720 + 1404 |
| R6 | kit B2695A `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2695A_SEAT-X296_oxpd2-up-pick-and-release-host-resume.md` lines 91-92 (the Step 7 forms and the MAIN MOVED mechanism) | 3802 |
| R7 | kit B2259 `.../tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md` lines 244-246 (`## HEAVY`) | 2919 |
| R8 | `<M>` lines 101-105 (THE CONTROLS of the Mailflow lane: its compile pass, the Mailflow executable's form, the red classes) | 3273 |
| R9 | usages: `<src>/mutants_c3.py` 1-25, `<src>/checks_x306.py` 1-10, `<src>/moved_x306.py` 1-9 | 2388 + 677 + 549 |
| R10 | In `<clone>` at BASE, whole: `MT/ReconcileTests.cs`. It is THE FORM of your cell: `ReconcileMailbox`, its SEND and READ scripts, `SendUnknownAsync`, R10, R11, R13. | 28990 |
| R11 | In `<clone>` at BASE: `MF/MailComposer.cs` lines 123-173 (`ReconcileSendAsync`, the guard at `:159`) and 329-373 (`SendSettledAsync`, the restamps at `:363` and `:370`); `MF/MailDraft.cs` lines 159-204 (`MailDraftRef`); `MT/ComposeFakes.cs` lines 100-117 (`StepClock`) | 6050 + 2409 + 690 |
| R12 | `<src>/r17_prototype.txt`, whole (the drafter's prototype of R17, NEVER COMPILED) | 2478 |

**Total about 158 KB** (DERIVED: 103682 B of R2 to R12 by `<d>/readlist.txt`, plus the kit). That is under the commission's 220 KB. Logs are read by `grep` and `tail` only, never whole. **NOT on your list:** `<F>`, `<F1>`, `<K>` and `<M>` except the ranges above; any other kit; any other seat's STATUS; `Source_Documents/`.

## THE DECISIONS (each Tuesday's default; each a Question at the stamp; names, rows, scripts, tuples and properties are FROZEN; the C# text of the cell is yours)
- **D1 (the cell), `MT/ReconcileTests.cs`, in `public class ReconcileTests`:**
  - Place: ADDED after R16 and before the helper `SendUnknownAsync`. At BASE, R16 ends at `:482` (`    }`), `:483` is blank, and `:484` opens the helper's summary.
  - Method: ONE `[Theory]` with two `[InlineData]` rows and ONE `/// <summary>` line, in the landed form of R10 and R11 (no `Timeout`: no landed reconcile cell carries one, MEASURED).
  - Name: `R17_<lower_snake>(string step)`. Check (10) reads `^\s+public (async Task|void) R17_[a-z0-9_]+\(`.
  - Insertion only (check (4): no `-` line). The drafter's prototype diff head is `@@ -483,0 +484,36 @@` (MEASURED).
  - **Nothing else of the file changes.** That includes `ReconcileMailbox` and its scripts, and every landed cell.
- **D2 (no product change):** no file under `src/**` changes. The three mutants change `MF/MailDraft.cs` and `MF/MailComposer.cs` only while a mutant is applied, and each is undone.
- **D3 (records):** 375 is ticked by this landing; 374 and 275 are NOT touched (FOR RECORDS).

## THE FILES
| Path | BASE sha256 (MEASURED over `<d>/src`) | AFTER | Lines at BASE |
|---|---|---|---|
| `MT/ReconcileTests.cs` | `2c76de9a2f2c6c957f349fc40c113b9bf323a365471d9a8191b44f7a75434030` | yours (D1) | 492 |

**Pinned unchanged (BASE sha256, MEASURED):**
- `MF/MailComposer.cs` `6c45fff6de43d1c933b41ab85eca4732e187034a07b8110a15d20ad8d1461bba`
- `MF/MailDraft.cs` `4fb4e092e1f534f57eefe2b63054c386e5baddfdb90f2c0864eb891f043960e0`
- `MT/ComposeFakes.cs` `f3495570249f1ea8fdfe58403d663ad8b01b09c5923f07b096257811fe53a49c`

**A BASE hash that differs at YOUR BASE is `STOPPED: NEEDS TUESDAY base moved under <path>`.** In the cell file the landed lines are NOT changed: `git diff <BASE> -U0 -- MT/ReconcileTests.cs` shows `+` lines only (print the `-` count, 0).

## THE CELLS (frozen label, rows, scripts, tuples and properties; the mailbox's every answer is its ASSUMPTION; every id and value is synthetic)
The cell uses the landed helpers only: `MailGuard.TenSeconds()`, `ReconcileMailbox`, `SendUnknownAsync`, `box.Clock.Advance`, `MailComposer.MinimumReconcileAge`, and the tuples `(box.Sent, box.SendPosts, box.Reads, box.Deletes)`.

| Cell | Rows | Property |
|---|---|---|
| R17 | Theory: `notacted503`, `cancel` (the `step` argument, used as the SECOND send step) | See the trace below. |

**R17, step by step:**
1. **The mailbox.** `caller` = `CancellationTokenSource.CreateLinkedTokenSource(guard.Token)`. The box is `new(["notacted503", step, "accepted"], ["state", "state", "state", "state", "state"], caller)`.
2. **The first send.** `SendUnknownAsync(box, guard.Token)` gives the reference.
3. **The first reconcile.** `Clock.Advance(MailComposer.MinimumReconcileAge)`; then the reconcile with `caller.Token`.
   - Row `notacted503`: it ends `MailComposeException` `SendOutcomeUnknown` with `Draft` the same reference.
   - Row `cancel`: it ends an `OperationCanceledException` (`Assert.IsAssignableFrom`, as R11 writes it).
   - Then the tuple is `(0, 2, 2, 0)`.
4. **The young reconcile.** `Clock.Advance(MailComposer.MinimumReconcileAge - TimeSpan.FromSeconds(1))`; then the reconcile with `guard.Token`.
   - It must end `MailComposeException` with `Kind` `SendOutcomeUnknown`, `Draft` the same reference, and `InnerException` null.
   - The tuple is `(0, 2, 3, 0)`: **nothing sent; ONE more read; the age counts from the reconcile's own unknown send.**
5. **The last reconcile.** `Clock.Advance(TimeSpan.FromSeconds(1))`; the reconcile with `guard.Token` returns `MailSendReconciled.SentNow`, and the tuple is `(1, 3, 5, 0)`: one message.

**2 test cases** (DERIVED). The tuples are DERIVED by tracing:
- `ReconcileSendAsync` (`MF/MailComposer.cs:144`-`:173`): read, then the age check at `:159`, then read, then send.
- `SendSettledAsync` restamps: `:363` (the 503 is `NotResent`, not a refusal by `IsRefusal`, `:230`-`:233`) and `:370` (the caller's cancellation).
- The mailbox's `state` read answers `isDraft` true while `Sent` is 0 (`MT/ReconcileTests.cs:138`-`:139`). `notacted503` and `cancel` add nothing to `Sent` (`:115`-`:116`, `:124`-`:125`); `accepted` adds one (`:119`-`:121`).
- `StepClock` starts at one day of ticks, not 0 (`MT/ComposeFakes.cs:109`, MEASURED). So the first stamp is never 0, and "keep the first stamp" is a real mutant.

The tuples are PREDICTED green and were never compiled or run. **The red that matters:** with the first stamp kept, step 4's reconcile is 10 minutes less 1 second after the FIRST send. It passes the age check and sends: `SentNow` instead of an exception, so `Assert.IsType<MailComposeException>` fails. That is a probe of the outcome, never a time-out.

## THE MUTANTS (rows FROZEN whole: copy `<src>/mutants_x306.json` to `<lane>/gate/`; never write a row)
**One suite, `mailflow`:**
- project `MT/Datasec.Suite.Mailflow.Tests.csproj`; executable `MT/bin/Release/net10.0/Datasec.Suite.Mailflow.Tests`; prefix `MF/`;
- cells: EVERY cell of that project at BASE (55, by its `[Fact]`/`[Theory]` declarations, `mutants_c3.py`'s label rule) plus `ReconcileTests.R17`, which makes 56;
- **a red outside the list is a DIFFER** (`mutants_c3.py`: "at least these, nothing outside"). With every cell listed, a collateral red inside this project cannot DIFFER, but the expected cell must be red.

| Row | The edit (OLD -> NEW, frozen) | Red at least (PREDICTED by tracing) |
|---|---|---|
| `mKeepFirstStamp` | `MF/MailDraft.cs:195` `        Volatile.Write(ref _unknownSince, timestamp);` -> `        _ = Interlocked.CompareExchange(ref _unknownSince, timestamp, 0L);` (a stamp is written only when none is held: gate B2688's mutant) | R17 (both rows) |
| `mUnknownSendKeepsStamp` | `MF/MailComposer.cs:363` (with its next line, to be unique) `created.MarkUnknownSend(_time.GetTimestamp());` -> `created.MarkUnknownSend(created.UnknownSince == 0 ? _time.GetTimestamp() : created.UnknownSince);` | R17 (row `notacted503` only) |
| `mCancelledSendKeepsStamp` | `MF/MailComposer.cs:370` (with its next line `throw;`) the same edit | R17 (row `cancel` only) |

- `--list` prints `LIST: 3 mutants, 1 suites, 56 cells` (MEASURED).
- Each row's OLD occurs once in its file at BASE: `OLD-count 1` three times (MEASURED, `gen_mutants.py`). Each `apply` then `undo` printed `equal True` on the drafter's scratch copy, 3 of 3 (MEASURED, `<d>/proto/mutants_proto.out`).
- **A theory's rows count once** (`mutants_c3.py`: "the label is the cell"). So a row that reds ONE of R17's two rows still reds `ReconcileTests.R17` and MATCHES. Print `Failed` per row anyway: PREDICTED 2, 1 and 1.
- **Not compiled by the drafter:** the compile pass (Step 4) builds each. The discard form `_ = ...` is landed in `src` (`Lab/Commands/Oxpd1/LabFiles.cs:448`, `Data/Audit.cs:124`, MEASURED). `UnknownSince` is an internal `long` property of the same assembly (`MF/MailDraft.cs:190`). Neither NEW touches a nullable reference.
- A row that does not compile, or does not MATCH, is `STOPPED: NEEDS TUESDAY <name> <its MUTANT line>` (kit B2706C's row `mRootLocation` failed CS8602 at its compile pass and was re-frozen by ANSWER-1: the same path applies here).
- **Landed cells under these rows (RELAYED):** gate B2688 ran `mKeepFirstStamp` over the 168 cells: `Failed 0`. The two narrower rows each restamp at one site of the two, DERIVED green for the landed cells.
- **No mutant for:** the cell's own wording (pinned by check (10) and the tuples).

## THE REQUIRED SECTION (properties; at least these shapes)
- **R1 (no product change):** no line of `src/**` changes (check (2) and check (3)). The three mutants are undone `equal True` before Step 7.
- **R2 (public surface):** no added line under `src/**`, and no csproj, lock file, slnx or props change. The cell method's `public` line is in `tests/**`, which R2 does not cover (it is the landed cell form).
- **R3 (added only):** the cell file loses no line (check (4)), and the new label is declared once (check (10)).
- **R4 (synthetic and offline):** every value in the new cell is synthetic and made in the test. No sleep or delay: the cell moves `StepClock` and never waits (check (5)). No raw string literal (check (9)).
- **R5 (no regression):** every cell of `Datasec.Suite.Mailflow.Tests` and the whole solution stays green.

**OUTSIDE THE FRAME (name each in STATUS; no cell):**
- (i) a real clock: the host's composer runs on `TimeProvider.System` through the public constructor (RELAYED, gate B2688 Q2); the cell runs on `StepClock`;
- (ii) a real mailbox: how Microsoft Graph answers the read after a send (the fakes' `state`, `notacted503` and `cancel` are ASSUMPTIONS), and the window's real length (owed 275);
- (iii) two reconciles of one reference at once (`TryTakeReconcile` is an `Interlocked.Exchange`: RELAYED, gate B2688 Q1; no cell here);
- (iv) a clock that goes backwards (fails safe by reading, gate B2688 Q2; no cell);
- (v) the README's Limits sentence (owed 374, not this lane).

**Security surface (stamp checklist item 11: who else can call this with a value they choose):**
- This lane adds no input surface and changes no product line.
- `ReconcileSendAsync` is public, but only a `MailDraftRef` this module made can be passed (its constructor is internal, `MF/MailDraft.cs:172`).
- The clock is injectable only through the internal constructor (`InternalsVisibleTo` names `Datasec.Suite.Mailflow.Tests` only: the csproj's line 6, MEASURED).
- No project under `src/` calls the reconcile yet (owed 374, RELAYED).
- So no caller outside the module and its tests chooses the stamp or the age.

## THE CONTROLS
- **Compile FIRST (Step 4):** `<M>` line 102's form with THREE mutants:
  - After your cell, build once (the solution, `-p:NuGetAudit=false`).
  - Then, for EACH mutant: apply (`mutants_c3.py '<lane>/gate/mutants_x306.json' '<clone>' '<lane>/keep-compile' apply <name>`); ONE heavy job building `MT/Datasec.Suite.Mailflow.Tests.csproj` `-c Release --no-restore -p:NuGetAudit=false`; then `undo <name>`, which must print `equal True`, also after a failed build.
  - `TreatWarningsAsErrors` is on (`Directory.Build.props:6`, MEASURED).
  - **Fix YOUR cell to THE CELLS. A compile error in a frozen mutant row is `STOPPED: NEEDS TUESDAY <the compiler's line>`, never a row you change.**
  - Print `COMPILE PASS: 4 of 4 built, 3 of 3 undone equal`.
- **Green (PREDICTED):**
  - The build: `0 Warning(s)`, `0 Error(s)`.
  - The Mailflow executable (`'<clone>/tests/Datasec.Suite.Mailflow.Tests/bin/Release/net10.0/Datasec.Suite.Mailflow.Tests' -noColor`): `Total:` YOUR BASE's + 2 (PREDICTED 168 -> 170), `Failed: 0`. 168 is X290's `s4-mailflow` (RELAYED from its STATUS) and equals the indented count at BASE: 29 `[Fact` + 139 `[InlineData` over the project's seven `.cs` files (MEASURED; column-1 count 0). No Mailflow file changed since pull request 206: `compare 11a39c02...d1092ee0` lists 24 files, 0 matching `mailflow` (control `SharePointRoutes` 1, MEASURED).
  - The whole solution: `failed: 0` (`TIMEOUT=1800`), `total:` PREDICTED 5226 + 2 = 5228 (5226 RELAYED from X303's `rb-solution` on the tree that landed as BASE).
- **Selectors: NONE.** Print every run's `Total:` and `Failed:` lines. A total of 0, or none, is a STOP.
- **Reds of other cells:** `<M>` line 105 applies token for token: the 247, 204, Lab-under-load and W11 classes are RECORDED in a LOCAL run; a keychain-class red goes under `## KEYCHAIN`; never delete a temporary keychain file or any file in `$TMPDIR`. **EVERY red of `Datasec.Suite.Mailflow.Tests` is a STOP** (outside the mutant runs), and so is EVERY red of the hosted run.

## THE TOOLS
`<src>` holds:
- six programs copied with `cp -n` from kit B2706C's `seat-tools/`, each sha256 equal to that kit's THE TOOLS (MEASURED);
- `mutants_x306.json`, generated by `<d>/gen/gen_mutants.py` from BASE;
- `checks_x306.py`, the drafter's adaptation of `checks_x303.py`;
- `moved_x306.py`, the MAIN MOVED path check;
- `r17_prototype.txt`.

A difference is a STOP:
```
a627aa6adaa9619eb9ee4b239885a1a1dd56ed8f3387c41e8a93c1dad271346a  checks_x306.py
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28  heavy.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
96fc06863b9ef5062468b18b08be82101c179e0073772e409289e64f89781a54  moved_x306.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
3e44fd1ee4e48b01fa145e821070f76b97564021e0f5305d983f91d202cb9223  mutants_x306.json
9c10806ba4cc39ed9ffeaa47a42acfbc2c20d36ee2e8ab296b13dd77bb1ca70b  r17_prototype.txt
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
HEAVY-SHA (Stamp S7)                                                 heavy.py
```

**What the drafter ran on these tools:**
- `words.py --control` printed a line starting `CONTROL FIRED: 13 of 13` (MEASURED 12:46). `words.py` over the prototype's 36 added lines and a sample message printed `WORDS: clean (2 files)` (MEASURED).
- **`checks_x306.py` was run by the drafter** on a scratch copy of BASE: `git init`, `add`, `write-tree` `37f933de...`, no commit, with `r17_prototype.txt` inserted before BASE line 484 and staged. It printed `CHECKS: 10 of 10 PASS, 14 of 14 controls fired`. With one landed line of the cell file deleted and staged, it printed `CHECK (4) FAIL` and `CHECKS: 9 of 10 PASS` (MEASURED, `<d>/proto/checks_proto.out`, `checks_planted.out`). On YOUR staged tree it is NEVER RUN.
- **`moved_x306.py`** printed `MOVED: 6 changed paths, 0 on the STOP list`, rc 0, over seat X304's six paths. Those are the five of `compare 2bc821b2...48e49eb9` by GET at 12:42:13, plus `SV/Panel/PanelDevices.cs` from its kit's Step 7. With a planted `MT/ReconcileTests.cs` it printed `MOVED: 7 changed paths, 1 on the STOP list`, rc 1 (MEASURED). Over the 24 paths landed since pull request 206 it printed `MOVED: 24 changed paths, 0 on the STOP list`.
- **NEVER RUN by this drafter:** `clone.py`, `hosted3.py`, `run_step.py`, `heavy.py` and `mutants_c3.py run`. Each ran in seat X303's lane (RELAYED by X303's STATUS).

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-12-06_B2714C_X306_STATUS.md`.
   - FIRST line `PROGRESS B2714C-X306: PENDING`, within your first 5 minutes. **The REFUSE checks come FIRST.**
   - Copy the kit into `Briefs/` as `2026-12-06_B2714C_X306_oxpd2-mailflow-reconcile-min-age-row-375.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots).
   - Print `date`, `LC_ALL=C uptime`, `df -g`. **Target READY and HARD STOP = Stamp S6.**
   - The LAST line is a `WORKING:` line, updated after each step. **Its clock is printed by `date` in the same command that writes it, with the statusline's context figure (or your own estimate marked `ESTIMATE`).**
   - STATUS is built whole by a helper of yours (`<lane>/scratch/status_x306.py`) and `os.replace`d.
1. **Setup, then the PRIOR-WORK CHECK:** `<F>` Step 1 (R3, itself `<F1>` Step 1, R4) with `x306`/`b2714c` names:
   - `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; THE TOOLS' sha256 (10 of 10, `heavy.py` against S7); `words.py --control`.
   - The toolchain; `.private`; `clone.py '<clone>' seat`; `rev-parse HEAD` = S2; THE BASE RULE; `status --porcelain` 0 lines; `switch -c b2714c/x306-mailflow-reconcile-min-age-row`.
   - The cwd proof (`heavy.py ... s1-cwd-x306 '<clone>' -- /bin/pwd`).
   - THE FILES' BASE hash and the three pinned hashes (4 of 4); PRIOR WORK (a) to (d).
   - **BASE's hosted run:** do NOT re-run `hosted3.py` on BASE when S2 names its green jobs.
   - **BASE's local runs (HEAVY):** the locked restore with `CI=true` and `-p:NuGetAudit=false`; the build with `-p:NuGetAudit=false` (`0 Warning(s)`, `0 Error(s)`); the Mailflow executable whole (`TIMEOUT=900`), its `Total` recorded as YOUR BASE's, `Failed: 0`.
   - Write `predictions.txt` (sha256 printed) BEFORE any change.
2. **READ WHAT YOU BUILD ON** (R10, R11). Write `<lane>/scratch/reading.md`: for each THE CELLS step, the BASE `file:line` it builds on, printed by `grep -n`.
   - At least: `MailComposer.cs:38`, `:144`, `:159`, `:161`, `:230`, `:363`, `:370`; `MailDraft.cs:172`, `:190`, `:193`, `:195`, `:200`; `ReconcileTests.cs:115`, `:119`, `:124`, `:138`, `:353`, `:373`, `:414`, `:482`, `:484`; `ComposeFakes.cs:109`.
   - **If the source differs from this kit, STOP** (`STOPPED: NEEDS TUESDAY source differs: <what>`).
3. **WRITE** D1. You may start from `<lane>/gate/r17_prototype.txt`; it was never compiled, and the text you commit is yours and must meet THE CELLS.
   - Insert it as the drafter did: before BASE line 484, so line 483 (blank) stays above it and the inserted block ends with one blank line.
   - Print the file's `wc -l` and its `-` count (0).
   - `mutants_c3.py '<lane>/gate/mutants_x306.json' --list` (last line `LIST: 3 mutants, 1 suites, 56 cells`).
   - R1 to R4 printed.
4. **COMPILE FIRST** (heavy jobs): THE CONTROLS' compile pass. Print `git -C '<clone>' --no-optional-locks diff --stat <BASE> -- '*.csproj' '*.json' '*.slnx' '*.props'` (nothing).
5. **GREEN:**
   - The Mailflow executable whole (`TIMEOUT=900`): `Total` = YOUR BASE's + 2, `Failed: 0`. `-list tests` shows R17 of `ReconcileTests` once (its two rows by the Total).
   - The whole solution (`dotnet test -c Release --no-build`, `TIMEOUT=1800`, one background call, its load line into `<lane>/logs/s5-solution.load`): `failed: 0`.
6. **THE MUTANTS:**
   - `mkdir '<lane>/keep'`; ONE mutant run call (`python3 -I '<lane>/gate/mutants_c3.py' '<lane>/gate/mutants_x306.json' '<clone>' '<lane>/keep' run '<lane>' 'B2714C seat X306'`, one background call). Last line `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal`.
   - Copy the three `MUTANT <name> |` lines into STATUS, each with R17's `[FAIL]` line(s) and its failing assertion from `<lane>/logs/mt-<name>.log` (grep only). **Each failing assertion must be a probe of the reconcile (an exception type, a kind, an outcome, a tuple), never a time-out.**
   - Then the build and the Mailflow executable once more, `Failed: 0`, and the three pinned hashes again (3 of 3).
7. **THE CHAIN:** `<K>` Step 7 (line 155) with R6's forms (kit B2695A line 91):
   - `git add` of exactly the one path by name (never `-A`). `git diff --cached --name-status --no-renames <BASE>` prints 1 row, `M`, the path as THE FILES.
   - The locked restore (`CI=true`, `--locked-mode`, `-p:NuGetAudit=false`), every lock file equal to its blob at BASE; the build; the whole solution (load line into `<lane>/logs/s7-solution.load`).
   - The four `dotnet publish` lines of `ci.yml` (with `-p:NuGetAudit=false`, `CI=true`, `-o '<lane>/out/<leg>'`), and `release_guard.py` on each as `ci.yml` calls it. PREDICTED `GUARD: clean (48 files)`, `(46 files; edition oxpd1)`, `(49 files)`, `(47 files; edition oxpd1)`, MEASURED in BASE's push run logs.
   - `unittest discover -s build/tests` (`Ran 162 tests`, `OK`).
   - `repo_rules.py .` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (1132 files)`. No file is added, so S2's rules count + 0.
8. **CHECKS before the commit:**
   - Write the message file first: subject at most 300 characters starting `Mailflow:`, no seat id, no B-number, no person's name, no word `words.py` counts; body the one line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
   - `python3 -I '<lane>/gate/checks_x306.py' '<lane>' '<lane>/scratch/commit-message.txt' <BASE sha40>`, last line `CHECKS: 10 of 10 PASS, 14 of 14 controls fired`. Print its lines whole once.
   - `gitleaks git --staged` over `<clone>` (`no leaks found`). Its control: `gitleaks dir` over `<lane>/scratch/leakctl_x306` holding one planted `ghp_` token (`leaks found: 1`, rc 1; the folder is then MOVED to `<lane>/_quarantine/`).
   - `words.py` over the added lines and the message (`WORDS: clean`).
   - `CodeQL local: NOT RUN (not runnable here; the proof is the pull request's check)`.
9. **Commit, push by sha, the hosted run:**
   - ONE commit, `git -C '<clone>' commit -F '<lane>/scratch/commit-message.txt'`. **The repo's configured identity only: never `git -c user.name` or `user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`. Print `git log --format='%h %ae | %ce' -1`, both addresses equal to the clone's `user.email` (compared in-process).**
   - Then MAIN MOVED (SHARED FILES AND MAIN) if the origin's `main` is not BASE. `merge-base --is-ancestor origin/main HEAD` rc 0 and THE BASE RULE rc 0.
   - Push by sha to `refs/heads/b2714c/x306-mailflow-reconcile-min-age-row` (no force). `compare` by `gh api -X GET`: `ahead_by` 1, `behind_by` 0.
   - `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 2> --rules <S2 rules> --skipped-linux 4 --skipped-windows 21 --unit <S2 unit> --floor <S2 floor> --hardened-scan --guard-linux 48 --guard-windows 49`, last line `HOSTED <sha40>: PASS`. Print the arithmetic from S2; after a rebase, from the new main's own push numbers, + 2.
   - **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.** Copy any CELL-WATCH line of the hosted logs under `## 247` first.
10. **CONTEXT BAND AND HANDOVER:**
    - At about 70% context, start no new step.
    - At about 75%, stop at a safe boundary: files whole, processes stopped by pid, no slot held, every mutant undone, no rebase in progress. Write `<project>/1_Project_Definition/Briefs/2026-12-06_B2714C_X306_HANDOVER.md` with: done; in hand (`status --porcelain`, `diff --cached --name-only` and the pinned hashes); next; processes left; decisions a successor keeps; the bytes a successor must read. Its last line is `HANDOVER B2714C-X306: next <step> | done <steps>`.
    - **A HANDOVER after Step 6 (nothing staged), or after the push and before `hosted3.py` returns (the pushed sha named), is a normal end.**
    - **To stay inside one window:** read logs by `grep`/`tail` only; never print a whole test log or a whole file over 40 KB; keep STATUS to the lines this kit names.
11. **STATUS sections:** Step 0 | Q AS STAMPED | Toolchain | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | WRITE | COMPILE FIRST | GREEN | THE MUTANTS | 247 | 204 | RED OUTSIDE THE LANE | KEYCHAIN | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | MAIN MOVED | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits.
    - **The round ends at READY FOR QA.**
    - **LAST LINE on finish is EXACTLY one of:** `READY B2714C-X306: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2714C-X306: next <step> | done <steps>`.

## FACTS (MEASURED by the drafter over `<d>/src` at `d1092ee0` unless marked; re-print each at YOUR BASE with `git grep -n` or `sed -n`)
1. **The guard and the restamps:**
   - `MinimumReconcileAge` is five minutes (`MailComposer.cs:38`).
   - The age check is at `:159` (`if (_time.GetElapsedTime(draft.UnknownSince) < MinimumReconcileAge)`). Under it, `draft.MarkUnknown()` (`:161`) re-arms with no restamp (`MailDraft.cs:200` writes only `_reconcile`).
   - The settled send restamps at `:363` (any Graph failure that is not a refusal) and `:370` (the caller's cancellation), each `created.MarkUnknownSend(_time.GetTimestamp());` (2 lines).
   - `MarkUnknownSend` (`MailDraft.cs:193`) writes the stamp at `:195`.
2. **The fakes:**
   - `StepClock` starts at `TimeSpan.FromDays(1).Ticks` (`ComposeFakes.cs:109`) and moves only by `Advance`.
   - The mailbox's SEND steps `notacted503` (`ReconcileTests.cs:115`), `accepted` (`:119`) and `cancel` (`:124`); its READ step `state` (`:138`).
   - `SendUnknownAsync` is at `:485`.
3. **Censuses:**
   - `R17_` is on 0 lines of `MT/` (MEASURED; another project's `KeyRingCheckTests.R17_` exists, a different class and project, outside the suite).
   - Mailflow's `InternalsVisibleTo` names only its test project (`MF/Datasec.Suite.Mailflow.csproj:6`).
   - 55 cells in the project at BASE (`[Fact`/`[Theory` indented count 55, of which `[Theory` 26, MEASURED).
4. **BASE's push run** (MEASURED by GET: run `47591518309`, `ci`, push, attempt 1, `completed success`; job logs):
   - linux `total: 5226` (twice), `skipped: 4`;
   - windows `total: 5226` (twice), `skipped: 21`;
   - guards `48`/`46` and `49`/`47`;
   - rules `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1132 files)`.
   - Tree by tarball: 1132 files (MEASURED).
5. **Toolchain by PATH:** `<project>/.tools/dotnet/dotnet --version` `10.0.404`, `/opt/homebrew/bin/gitleaks version` `8.30.1` (MEASURED at drafting, between 12:42 and 12:47; the seat re-prints both).
6. **Machine (MEASURED 12:47:23):**
   - `heavy-slots` holds `2` and a line feed; no `wave1-heavy.lock.d*` folder at 12:42.
   - Panes by cockpit name: `%0 tuesday`, `%1659 Datasec/OXPd2-X304`. X304's last STATUS line read `Steps 6-8 done; Step 9 (commit, MAIN MOVED) next` (12:45:58).

## PREDICTIONS (write into `predictions.txt` at Step 1; DERIVED from FACT 4 and THE CELLS)
| Tree | total (both legs) | rules | unit/floor | Mailflow.Tests |
|---|---|---|---|---|
| BASE (local) | n/a | n/a | n/a | YOUR BASE's (168 RELAYED and counted) |
| after your cell (local) | n/a | n/a | n/a | BASE's + 2 |
| your head, the push run | **S2's total + 2** | **S2's rules + 0** | S2's / S2's | |

(At `d1092ee0`: 5226 -> 5228, rules 1132, PREDICTED. After seat X304's landing, read that main's own push run.)

## CHAIN INPUTS
| Step | Inputs | Made by |
|---|---|---|
| 0 | the kit and S1-S7 | the stamp |
| 1 | `<src>`, `heavy.py`, the origin, S2 | the drafter's scratch; S7 |
| 2 | BASE files | Step 1 |
| 3 | `<lane>/gate/r17_prototype.txt`, the json | Step 1 |
| 4 | the cell written, the built BASE, the json, an empty `keep-compile` | Steps 3, 1 |
| 5 | the compiled tree | Step 4 |
| 6 | the green tree, the json, `keep` (made here) | Steps 5, 1 |
| 7 | the tree after the mutants | Step 6 |
| 8 | the staged tree; `checks_x306.py` and `words.py`; the message file (written in Step 8 before the checks) | Steps 7, 1 |
| 9 | the commit, `origin/main`, `moved_x306.py`, `hosted3.py`, S2 | Steps 8, 1 |

No step needs a file a later step makes (DERIVED).

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- **Owed 375: ticked by this landing.** R17 pins the restamp at both sites, with three product mutants: the gate's `mKeepFirstStamp` and one per restamp line.
- **Owed 374 and 275: NOT touched** (374 waits on the first caller of the reconcile; 275 on a tenant measure of the window).

## FOR TUESDAY
- **THE G2 BRIEF** (round 1 of 2): read `<BASE>..<head>` whole (1 file), the compile pass and the three `MUTANT` lines. Ask:
  - a cell whose young reconcile is not less than the minimum age after the reconcile's OWN send;
  - a tuple that would hold with the first stamp kept;
  - a landed line changed;
  - any product line changed;
  - a failing assertion in a mutant log that is a time-out.
  - Plus the hosted run and CodeQL.
- **Landing order:** disjoint from seat X304 by file (SHARED FILES AND MAIN). A landing of X304 before this push is a rebase, not a STOP.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- **Unfilled slots:** REFUSE when `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` prints ANY number other than 0 (a correctly stamped kit prints 0; control: `STAMPED` counts at least 1). REFUSE also when the last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- S4 names no answer for one of Q-1 to Q-6.
- S7 names no sha256, or `<src>/heavy.py` does not hash to it; or any other file of THE TOOLS differs.
- **The pane census reads registered names, never titles:** `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` (and `cockpit.sh status` beside it). Refuse on any pane whose cockpit name holds `OXPd2` but yours and those S3 allows, or on more than ONE `Datasec/OXPd2-X306` pane. Control: the census lists `Datasec/OXPd2-X306` once.
- THE BASE RULE fails; or the origin's `main` is not S2 at Step 1 and a commit since S2 touches a path `moved_x306.py` lists; or a branch named `b2714c/x306*` exists.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; or less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse). `<lane>` exists and no HANDOVER file names it.
- **Load, a held slot, or a moved `main` after the clone is NOT a refuse.**

## SHARED FILES AND MAIN
- **NO line in:** the slnx, `Directory.Packages.props`, `Directory.Build.props`, `NuGet.config`, `global.json`, `.gitignore`, any csproj, any lock file, `.github/**`, `build/**`, `contracts/**`, `deploy/**`, `packaging/**`, any README, any file of `MF/**`, `src/Datasec.Suite.Graph/**`, `MT/ComposeFakes.cs`, `MT/MailFakes.cs`, any other file of `MT/**`, and every file of seat X304 (its kit `.../briefs/2026-12-06_B2712A_SEAT-X304_oxpd2-signin-on-open-device-binding.md`, Step 7: `SV/Oxpd1/PanelSignIn.cs`, `SV/Panel/PanelDevices.cs`, `SV/Panel/PanelRoutes.cs`, `SV/README.md`, `ST/SignInOnOpenCellTests.cs`, plus `SV/ServerHost.cs` of its round 1; `SV` = `src/Datasec.Suite.Server`, `ST` = `tests/Datasec.Suite.Server.Tests`).
- **MAIN MOVED** (inside Step 9, after the ONE commit and its identity print, BEFORE the push), kit B2695A line 92's mechanism:
  - fetch; `git -C '<clone>' --no-optional-locks diff --name-only <BASE> origin/main > '<lane>/scratch/moved.txt'`; `python3 -I '<lane>/gate/moved_x306.py' '<lane>/scratch/moved.txt'`. Its `CONTROL FIRED` line must print.
  - Its STOP list is THE FILES, `MF/**`, `MT/**`, `src/Datasec.Suite.Graph/**`, `Directory.Build.props`, `Directory.Packages.props`, `Datasec.Suite.slnx`, `global.json`, `NuGet.config`.
  - **Any `STOP-PATH` line (rc 1) is `STOPPED: NEEDS TUESDAY main moved under <path>`.**
  - **The landing of seat X304 is NOT a STOP:** its six paths hit 0 of the list (MEASURED). Name the pull request, then `git rebase origin/main`. ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY rebase conflict: <paths>`.
  - A records landing, a landing of seat X305, or any landing `moved_x306.py` passes, is NOT a STOP: name it and rebase.
  - **After a rebase:**
    - the checks again (`checks_x306.py` with the new BASE as its third argument);
    - the locked restore, the build, the Mailflow executable and the whole solution again (`rb-*` labels);
    - **no mutant re-run, no publish re-run**;
    - `hosted3.py` on the new main's own push numbers (total + 2, rules + 0; print the arithmetic). After X304's landing the main's rules count is expected to rise by its two added files: read it, never assume it.

## THE OWNED PATHS (closed list; property first; the PARTITION from both sides)
**The property:** `git diff --name-status --no-renames <BASE>` lists exactly ONE row, `M`: `MT/ReconcileTests.cs`. At least these shapes break it:
- any `A`, `D` or `R` row;
- any other path (`MF/**`, `MT/ComposeFakes.cs`, `MT/MailFakes.cs` above all);
- any csproj or `packages.lock.json`; any `build/**` or `.github/**` path; the slnx.

Any other shape: prove it meets the property or STOP.

**The partition (MEASURED):**
- **From this side:** one test file of the Mailflow test project.
- **Against seat X304** (in flight): its round-1 commit by `compare 2bc821b2...48e49eb9` (GET 12:42:13): `ahead 1`, five paths, all under `src/Datasec.Suite.Server/` or `tests/Datasec.Suite.Server.Tests/`; plus its round-2 `PanelDevices.cs`. `moved_x306.py` over those six: 0 on the STOP list, its control FIRED. **0 shared files.**
- **Against X304's own lists:** its MAIN MOVED STOP-list and shared-path names (kit B2712A Step 9 (2): `SV/Oxpd1/PanelSignIn.cs`, `ST/SignInOnOpenCellTests.cs`, `PanelRoutes.cs`, `PanelDevices.cs`, `SV/README.md`, `ServerHost.cs`) hold no Mailflow path (DERIVED by reading).
- **Against the records seat R429:** its files (`BACKLOG.md`, `CLARIFICATIONS.md`, `history.md`) lie outside `<repo>`.
- **Against seat X305** (lane B, being drafted beside this kit): its scope (sweep B2705's B2 list: Server, Panel, UniversalPrint) names no Mailflow path. Its file list is UNMEASURED at drafting, so its landing goes through `moved_x306.py` like any other.

## HEAVY
**THE LOCK: ONE OXPd heavy slot, through `heavy.py` only** (`<project>/.tools/wave1-heavy.lock.d` or `.d.2`, taken by the runner; RELAYED). `<K>` HEAVY (R5, line 211) applies **token for token** with `<lane>` and `'B2714C seat X306'`, through kit B2259's HEAVY (R7):
- every `dotnet restore` carries `CI=true` before `--`, `--locked-mode` and `-p:NuGetAudit=false`;
- every `dotnet build` and `dotnet publish` the runner runs carries `-p:NuGetAudit=false`;
- **any restore error that is not NU1900 stays a STOP.**
- Every heavy job goes through `<lane>/gate/heavy.py`, in the foreground, ONE at a time, its 4th argument `'<clone>'`.
- `ORPHAN` lines are ended by pid only. Exit 96 is `STOPPED: NEEDS TUESDAY checkout busy: <its owner line>`; 97 and 98 are `BLOCKED: <its line>`.
- A long run (the whole solution, the mutant run, `hosted3.py --wait`) is ONE background call.
- **The two slots are shared with every OXPd lane Tuesday runs (X304 above all): inside the run a wait for a slot is normal; never break another lane's lock.**

Allow about 60 minutes of heavy work. DERIVED from X303's 51 minutes from Step 0 to READY with 8 builds and 7 mutants: here Step 1 has 4 jobs, Step 4 has 4 builds, Step 5 has 2 runs, Step 6 has 6 jobs plus a rebuild and a run, and Step 7 has the restore, build, solution and 4 publishes. **READY at Step 0 + 150 (Q-5).** Print `LC_ALL=C uptime` with `date` before each heavy job. **Never delete a temporary keychain file or any file in `$TMPDIR`.**

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without it is returned unread). **No message to any human. No mail sent. No Jira call. Every value in a cell is synthetic.** Never skip a failure. **Never delete** (quarantine). Not run = NOT RUN. **A frozen cell label, row, script, tuple, mutant row or hash is never changed by you.** **No invented fact:** a claim about Microsoft Graph or .NET carries its source or UNMEASURED. Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own. Landing is Tuesday's. **NOTHING is deployed, released, printed or sent. No Azure, no spend, no printer, no tenant, no mailbox, no Graph service, no device, no browser, no azbridge.** **No token, password, key, id or user name is stored, logged, printed or relayed by anything this lane adds.**

## HOLDS
- No path outside the property. No landed line changed; the cell is ADDED lines only. No line under `src/**` (R1, R2). **No package, `ProjectReference`, csproj, lock file, `InternalsVisibleTo` or `FLOOR` change.**
- No raw string literal in any line of yours. A mutant edit is never committed; every mutant is undone `equal True` before Step 7.
- `checks_x306.py`, `moved_x306.py`, `mutants_c3.py`, the json and the prototype never sit inside `<clone>`.
- No download, `sudo`, `brew` or `apt-get`. **The repo's configured git identity only: never `git -c user.name/user.email`, never `GIT_AUTHOR_*` / `GIT_COMMITTER_*`.**
- `repo_rules.py` WITHOUT `--source-documents`.
- **Records files:** this lane rewrites no records file (`BACKLOG.md` above all). STATUS and a HANDOVER are built whole, ENCODED whole, written to a temp file beside the target, then `os.replace`d. Encode the ADDED bytes only if the file already holds non-ASCII bytes, and `cmp` the prefix against a before-copy.
- **No history.md entry, even at wrap: STATUS only.**
- Every working clock you write is printed by `date` in the same command. **No repository text names who decided anything, a B-number, a seat id or a person.**

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q-1 (R17's rows):** default: a Theory with two rows, `notacted503` and `cancel`, so that both restamp sites the item's WHERE names (`:363`, `:370`) are pinned. Alternative: a Fact with the `notacted503` shape only, which is the item's "a row shaped like R10" read narrowly. It drops `mCancelledSendKeepsStamp` (which would then survive) and makes the total + 1.
- **Q-2 (mutants):** default: the three rows of THE MUTANTS. Alternative: `mKeepFirstStamp` alone (the gate's own mutant).
- **Q-3 (the prototype):** default: the seat may start from `r17_prototype.txt` (the drafter's text, never compiled). The committed text is the seat's, and THE CELLS bind it. Alternative: the seat writes from THE CELLS alone.
- **Q-4 (a landing of seat X304, or any other, first):** default: a rebase, never a STOP, when `moved_x306.py` passes, as SHARED FILES AND MAIN says.
- **Q-5 (gate, names, model, window):** ONE G2 gate (the commission's; `model-routing.md:109`); Opus, C2, round 1 of 2; pane `Datasec/OXPd2-X306`; READY at Step 0 + 150, push by + 130 (default).
- **Q-6 (records):** as FOR RECORDS.

## Stamp
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 12:55 AEDT 2026-12-06 by Tuesday s451. Tuesday read the kit whole (448 lines, Read tool, two pages) and the drafter report whole. Re-printed at source in the stamp action: MF/MailComposer.cs:363 and :370 `created.MarkUnknownSend(_time.GetTimestamp());` (drafter BASE tarball AND GitHub contents at d1092ee0, equal), MF/MailDraft.cs:195 `Volatile.Write(ref _unknownSince, timestamp);`, MT/ComposeFakes.cs:109 `private long _ticks = TimeSpan.FromDays(1).Ticks;`, MailComposer.cs:38 (five minutes) and :159 (the age check). PRIOR WORK (a) heads/b2714c 0 (control heads/b27 6); (b) `Task R17_` 0 in ReconcileTests.cs at main (control `Task R1[0-6]_` 7). THE TOOLS: shasum -c over lines 222-231, 10 of 10 OK. Who-decided grep (product owner|Kam|ruling|ruled): 1 hit, line 31, which says every D and Q line is Tuesday's. Unfilled slots before the stamp: 8. REFUSE bullet 1 checked against a correct stamp: it refuses on ANY number other than 0 (direction correct).
- (S2) BASE (40 hex: `d1092ee0e869ce6820fd746536c2cf9b2f173810` or a later `main` holding it; its hosted numbers for Step 1 and Step 9; whether Step 1 re-runs `hosted3.py` on BASE; open pull requests; `matching-refs/heads/b2714c`; whether X304 has landed): d1092ee0e869ce6820fd746536c2cf9b2f173810 (origin main by gh GET in the stamp action; open pull requests 0; matching-refs heads/b2714c 0). Hosted numbers for Step 1 and Step 9 = FACT 4 as the drafter MEASURED from push run 47591518309 (RELAYED, not re-read by Tuesday): total 5226 both legs, skipped linux 4 / windows 21, guards 48/46 and 49/47, unit 162 / floor 162, rules 1132. Step 1 does NOT re-run hosted3.py on BASE. Seat X304 has NOT landed at the stamp (its STATUS: Step 9, pushed 464b1315, hosted run waiting); its landing is EXPECTED and is a rebase (Q-4), and after it the seat reads that main's own push numbers.
- (S3) PANES (the live `Datasec/OXPd2` panes by `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` and `cockpit.sh status`, and which may run beside this one; `<lane>` absent; `heavy-slots`; which slot is free): By tmux list-panes -a -F '#{pane_id} #{@cockpit_name}' and cockpit.sh status in the stamp action: %0 tuesday, %1659 Datasec/OXPd2-X304 (live; MAY run beside). Also allowed beside when launched: Datasec/OXPd2-R429 (records), Datasec/OXPd2-X305 (lane B), and a G1/G2 gate pane. Four bash panes %1519 %1520 %1660 %1661 carry NO cockpit name (not seats). <lane> `.tools/b2714c-x306` absent. heavy-slots holds `2` and a line feed (od -c); no wave1-heavy.lock.d* folder, so both slots were free at the stamp (X304 is on a remote hosted wait).
- (S4) Q-ANSWERS (Q-1 to Q-6): Q-1 default: a Theory with two rows, notacted503 and cancel (pins both restamp sites the item names; the narrow Fact would leave mCancelledSendKeepsStamp alive, and a gap left open is not chosen when closing it costs one row). Q-2 default: the three frozen rows. Q-3 default: the seat may start from r17_prototype.txt; the committed text is the seat's and THE CELLS bind it. Q-4 default: a landing of X304 (or any landing moved_x306.py passes) is a rebase, never a STOP. Q-5 default: ONE G2 gate, Opus, C2, round 1 of 2, pane Datasec/OXPd2-X306, READY at Step 0 + 150, push by Step 0 + 130. Q-6 default: as FOR RECORDS.
- (S5) MODEL-AND-LEVEL (model id, routing row, level; both variables inside the quotes; port block none): claude-opus-5-5 (models_latest.json as the kit cites; project CLAUDE.md:7 newest Opus); routing row C2 (model-routing.md:92); BRIEF_SEAT_LEVEL=opus and CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude both inside the quotes of the launch line; port block none. Weekly gauge 86% by the Tuesday statusline (a guide, not a stop).
- (S6) HARD-STOP (absolute latest start; READY = Step 0 + 150; push by Step 0 + 130; hard stop): Absolute latest start 15:30 AEDT 2026-12-06. READY = Step 0 + 150; push by Step 0 + 130. HARD STOP 18:30 AEDT 2026-12-06: at it, stop at a safe boundary and write the HANDOVER.
- (S7) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (shasum -a 256 of <src>/heavy.py in the stamp action; equals THE TOOLS line 224).

**Launch (Tuesday), after the Stamp, only when a heavy slot is free, with no OXPd pane live but those S3 names, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X306 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2714C_SEAT-X306_oxpd2-mailflow-reconcile-min-age-row-375.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane shows the seat's statusline AND the STATUS file exists.** **Your commission is THIS file (read-only);** Step 0 copies it unchanged.

READ-WHOLE-BY-TUESDAY: DONE 12:55 by Tuesday s451 (448 lines; slots 8 before, 0 after)
