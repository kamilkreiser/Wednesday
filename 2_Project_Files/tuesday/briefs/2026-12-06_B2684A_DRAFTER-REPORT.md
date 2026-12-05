STARTABLE: YES, after Tuesday answers Q-M1 (the clock) and Q-M2 (the age) in words at S4. Kit B2684A (seat X290, lane OXM) builds the BEHAVIOUR half of owed 275 (a guarded second send) and fixes gate B2682's M-1, at BASE cdd36548. Six files, 29 frozen edits, 3 product mutants, Opus C2, one G1 gate, one heavy slot.
MAIN: cdd365488c9830c0f87d676967a0e047b38e6d12. At 05:46:57 `Analyze (csharp)` read `in_progress` and the other 6 checks `success`. At 05:57:43 all 7 check-runs read `completed success`. Push run 47555086084 is `success`.
READ LIST: about 165 KB (the kit 56674 B + 108316 B of items 2 to 9: CLAUDE.md 12166, X216 ranges 7509, B2259 HEAVY 2919, expected diff 48867, tool usages and json 4795, MailComposer.cs 17727, ranges 11579, VERDICT M-1 2754). That is under the 250 KB bound. The kit is 56674 B, under 60 KB. The sidecar is 31400 B and holds 167 claims.

# Drafter report B2684A (commission B2684; Tuesday s439, 2026-12-06)

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2684A_SEAT-X290_oxpd2-mailflow-reconcile-guard-275.md`, with sidecar `<kit>.measured`.
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s439/d2684a/`. The seat tools are in its `seat-tools/`.
- **First `date`:** `Sun  6 Dec 2026 05:46:41 AEDT`.
- **Seat id X290 is free:**
  - `ls briefs | grep -c -i X290` printed 0; control X289 printed 4.
  - A content grep over all brief texts was started, ran past 15 minutes, and was stopped with TaskStop. It is UNMEASURED. The commission itself names X290.
- **No target existed before writing.** `ls .../2026-12-06_B2684A*` matched nothing.

## Differences from the commission (read at source; these come first)
1. **Main was unfinished when I first read it, then green.**
   - At 05:46:57, `Analyze (csharp)` read `in_progress`.
   - At 05:57:43, all 7 check-runs read `success`.
   - BASE's hosted total is **5155**, not 5154: PR 204 added a cell. Logs read by GET.
2. **The library has NO clock of its own.**
   - `MF/*.cs` has 0 lines matching `TimeProvider|Stopwatch|DateTime|Task.Delay` (control: `Interlocked` 2).
   - The Graph layer it calls keeps a private `TimeProvider` (`GraphClient.cs:28`). No property exposes it, and Graph's `InternalsVisibleTo` names only its own tests.
   - Per the commission, this is a **STOP-class Q-M1** with a proposed shape: an INTERNAL constructor `MailComposer(GraphClient, TimeProvider)`, with the public constructor unchanged and chaining to it on `TimeProvider.System`.
   - The shape adds no public member, package, ProjectReference or `InternalsVisibleTo`; the Mailflow test project already sees internals (`csproj:6`).
3. **"R04 kept" cannot mean byte-unchanged.**
   - R04's last reconcile ends `SentNow` after one `state` read. Under the guard, that reconcile needs both the minimum age and a second read.
   - The kit keeps every R04 assertion line byte-unchanged. It changes only R04's READ script (one more `state`) and adds one `Advance` line.
   - R05 is byte-unchanged. What R05 pins: only a reference left by an unknown send reconciles, and never-sent, sent and already-reconciled references are each `DraftSpent` before any request. R05 never reaches the guard.
   - What R04 pins: a read without a definite answer sends nothing and hands back the SAME reference, which reconciles again.
4. **Cells beyond R02 also change.** For the same reason as R04, R08, R09, R10, R11 and R12 are re-scripted: extra `state` reads, `Advance`, and read counts +1 in R09/R10/R11/R12. R10 and R11 gain a `reads` parameter. The commission named only R02, R04 and R05.
5. **The README Limits names no age value.** It says only "no caller should reconcile at once after an unknown send" (`README.md:148`-`:149`), so the literal "default if unanswered" cannot be taken from it. Q-M2 is therefore STOP-class. The frozen default is 5 minutes.
6. **M-1 reached three more sentences than the commission listed:**
   - `MailDraft.cs:162`-`:163` "marks it for ONE reconcile". This was Tuesday's mid-task addition; it holds at source and is fixed by E08.
   - `README.md:92` "marked for one reconcile". Fixed by E28.
   - `MailComposer.cs:87` "for ONE ReconcileSendAsync". Fixed by E29.
   - After the group, the four phrases count 0 in `MF/` (BASE: 2, 1, 3, 1).
7. **The X289 sentence "No project under `src/` calls `ReconcileSendAsync` yet" is KEPT, word for word.**
   - Re-measured at cdd36548: `ReconcileSendAsync(` appears on 1 line of `src/`, its definition `MailComposer.cs:120` (control: 22 lines in `tests/`).
   - The only `new MailComposer(` in `src/` is `MailflowRoutes.cs:252`.
   - So FOR RECORDS says the lane ticks 373 and NOT 374.
8. **Panes and slots at 05:50:** no `Datasec/OXPd2` pane was live; `heavy-slots` read `2\n`; no lock name existed. R425's kit was not read; its paths come from the commission.

## BLUF
- **One commit: 6 files modified, 29 frozen edits** (`edits_x290.py`; OLDs sliced from BASE by line range by `gen/gen.py`). Prototype diff: 268 added and 83 removed lines.
- **The guard is in `MailComposer.ReconcileSendAsync`:**
  - It reads first, unchanged: `SentBefore`, `DraftGone`, or re-arm.
  - On `isDraft` true, it sends only if `_time.GetElapsedTime(draft.UnknownSince) >= MinimumReconcileAge` (5 min) AND a second `ReadDraftAsync` still finds a draft.
  - If the send is too young, it returns `SendOutcomeUnknown` with the same reference and no inner exception, and the original time is kept.
  - A new unknown send restamps the time.
- **`MailDraftRef`** gains `UnknownSince`, `MarkUnknownSend(long)`, and `MarkUnknown()` (re-arm, keeping the time). All three are internal.
- **Cells:**
  - New: R13 (too young), R14 (second read finds it sent), R15 (exactly one send, at the boundary), R16 (second read without an answer, 4 rows).
  - R02 changes shape: from `(1, 2, 1, 0)` with one GET to `(1, 2, 2, 0)` with two GETs, after the age.
  - Net change is +7 cases. Mailflow 161 -> 168; hosted 5155 -> 5162 (PREDICTED).
- **Mutants (all in the product), with the reds I predict by tracing each cell:**
  - `mNoAge`: R13 only.
  - `mNoSecondRead`: R02 and R09 to R16.
  - `mNoGuard` (BASE's behaviour): R02 and R09 to R16.
- **275 stays open.** Records decide; SC-M4 and SEC-06 close only on records' word. No tenant was called.

## Facts re-measured, with instruments
- **main:**
  - `cdd36548...` by `commits/main` GET at 05:46:57 and 05:57:43, equal to `ls-remote`. One parent: `e00d8a19`.
  - Open PRs: 0.
  - `matching-refs/heads/b2684a`: 0 (control `b26`: 31).
- **Push run 47555086084:**
  - linux and windows: `total: 5155`; skipped 4 and 21; guards 48/46 and 49/47.
  - rules: `Ran 162 tests`, floor 162/162, `RULES: clean (1129 files)`.
  - Logs fetched by GET with `--allow-escape-sequences`. A first fetch without the flag saved only an error text; it was quarantined.
- **Tree:** GET `truncated False`, 1129 blobs.
- **BASE hashes:**
  - README `126a76bc` and MailComposer.cs `e35eae7c`. These equal kit B2680B's AFTER hashes, so PR 205 landed as frozen.
  - AFTER hashes for all six files are in the kit's THE FILES.
- **Prototype:**
  - `proto` and `apply` each print 29 lines `OLD-count 1`, then `GROUP all: 29 edits in 6 files, 0 new files`, rc 0.
  - A second `apply` refuses with rc 1.
  - `git apply` of the expected diff in a fresh repo: `equal 6 of 6`; control: base differs.
- **Mutants:**
  - `mutants_c3.py --list`: `LIST: 3 mutants, 1 suites, 9 cells`.
  - Each row's `apply` then `undo` printed `equal True`.
- **Added lines:**
  - 0 non-ASCII, 0 trailing spaces.
  - IDs 0 (controls `_B2684_` 1 and `_X290_` 1); `b`+4 digits 0 (control 1); `oxpd2` 0 (control 1).
  - Banned calls: 0 each.
  - `public`/`protected` added in `MF/*.cs`: 0. The one such line in `MF/` is README prose.
- **Scanners:**
  - `words.py`: `WORDS: clean (1 files)`; `--control` printed `CONTROL FIRED: 13 of 13`.
  - `rawcheck`: total 0 over the five C# files (controls 2/0).
  - gitleaks 8.30.1: `no leaks found` on the six AFTER files; the planted control printed `leaks found: 1`.
- **Disjointness:** `disjoint2684a.py` (kit B2680B's tool with this kit's six paths) printed:
  - `pairs 136 overlapping 0`; `43 of 43`; `KIT paths 6 ... inside the OXM row 6`.
  - KIT vs records 0; KIT vs OXP2 0.
  - All controls True.
- **Seat tools:** the six reused programs each hash equal to the lists in kits B2680B and B2676B (`heavy.py` `df9add82`).
- **stamp_check:**
  - `--selftest` printed `selftest: OK`.
  - `stamp_check <kit>` rc 0: `167 claims, 167 measured`.
  - 151 sidecar lines were filled by `tools/fill_sidecar.py`, which runs a fixed-string count over named scratch, BASE and AFTER files. 16 were measured by hand (greps and GETs). Lines that are not match literals are marked so.

## D-decisions (all Tuesday's, as coordinator; none is the product owner's)
- D1: the clock is an internal constructor.
- D2: the minimum age is 5 min, as a named `internal static readonly` field.
- D3: the order is read, then age, then second read.
- D4: a too-young reconcile returns the existing `SendOutcomeUnknown`; no new public enum member.
- D5: the M-1 sentences are rewritten.
- D6: 275 stays open.
- The guard's design (age AND second read) is written in the kit as Tuesday's, under the product owner's 2026-11-29 "No duplicates" ruling. The kit also says that ruling was about the Graph layer, not the reconcile.

## Q-questions for Tuesday (7; STOP-class: Q-M1, Q-M2)
- **Q-M1 (STOP), the clock:** default is the internal constructor. Alternatives: a public optional `TimeProvider?` parameter, or exposing Graph's clock (lane OXG).
- **Q-M2 (STOP), the age:** default is 5 min. The reason: the window is unmeasured, the README names no number, and a long bound costs only a later send. Alternative: 60 s (Graph's `MaxTotalWait`). Any other value means a re-freeze, because the constant and three texts name it.
- **Q-M3, the too-young outcome:** default is `SendOutcomeUnknown`. Alternative: a new public enum member.
- **Q-M4, the order:** default is read, then age, then second read. Alternative: age first (R01, R03, R05 and R07 would change).
- **Q-M5, records:** 275 stays open; 373 ticked; 374 not ticked.
- **Q-M6, the gate:** default is G1, because this changes send-path behaviour (SEC-06). Alternative: G2.
- **Q-M7, names and timing:** Opus C2, round 1 of 2, READY at Step 0 + 150.

## UNMEASURED / PREDICTED / NEVER RUN
- **Nothing was compiled or run:** no build, no test, no mutant `run`.
  - Compiler and analyzer risk is the seat's Step 3 compile pass, which is a STOP-to-Tuesday.
  - Points I checked only by reading: `TimeProvider.GetElapsedTime(long)` and `TimestampFrequency`/`GetTimestamp` overrides (GENERAL KNOWLEDGE); `Volatile.Read/Write(ref long)`; target-typed `new()` in the mailbox's auto-property initializer, used before the constructor body.
- **Predicted, not measured:**
  - The mutant red sets are traced by hand: PREDICTED and NEVER RUN.
  - The Mailflow base total of 161 is RELAYED from gate B2682.
  - The +7 count is DERIVED.
- **Not checked:** R16's `throttled` row assumes 4 GETs per throttled read past the bounds. I take that from R12's landed `(1, 4)` assertion, and I did not re-measure the layer's retry count.
- **Not read:** R425's kit (B2683A). Its paths come from the commission.

## Outside the fences: disclosure
- **Writes:** only the kit, its sidecar, this report and the scratch folder.
  - Scratch git repos `proto-git` and `applyrepo` were `git init`ed, and their `.git` was verified before any write.
  - Superseded prototypes were moved to `_quarantine_1/` and `_quarantine_2/`, not deleted.
- **Hooks refused three of my commands, and none ran:**
  - two `git -C $VAR` write verbs, re-run with literal scratch paths;
  - one accidental `rm -f /dev/null`, removed from the command.
- **Other reads and processes:**
  - One background read-only grep over `tuesday/briefs` was stopped with TaskStop.
  - `tmux list-panes` was read once.
- **Not done:** no `cd`, no `/tmp` write, no `decision_queue.sh`, no Jira, no build/test, no az/ssh/docker.
- **GitHub and BACKLOG:** GitHub was read only with `gh api -X GET` under OXPd's GH_CONFIG_DIR. BACKLOG was read by copy (sha256 `1d5cb87f`, equal to the live file).
- **TUESDAY index:** staged count was 0 at 06:04.

LAST READ: Sun  6 Dec 2026 06:04:45 AEDT
