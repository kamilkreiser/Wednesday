STARTABLE: YES — kit B2680B (seat X289, lane OXM: owed 320 and the Limits/summary TEXT half of 275) is stamp-ready at BASE f00bb7f2; text only (two doc files, 4 frozen edits, no code line), one heavy slot, Opus C2, gate G2.
READ LIST: about 128 KB (128441 bytes by the kit's READ table: kit 50625 + CLAUDE.md 12166 + kit X216 ranges 7509 + kit B2259 HEAVY 2919 + edits_x289.py 6361 + expected diff 4498 + two files whole 32045 + ranges 12318), under the 250 KB bound. Kit 50625 bytes (under the 60 KB target), sidecar 14558 bytes.

# Drafter report B2680B (commission B2680, lane B only; Tuesday s437, 2026-12-06)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2680B_SEAT-X289_oxpd2-mailflow-reconcile-wording-320-275.md`; sidecar `<kit>.measured` (115 claims). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s437/d2680b/`; seat tools in its `seat-tools/`. First `date`: `Sun  6 Dec 2026 04:49:10 AEDT`. Seat id X289: `ls briefs | grep -c -i X289` printed 0 (control X287: 3). A content grep over the 8959 brief files was started and stopped unfinished (UNMEASURED); the commission itself names X289.

## Differences from the sweep and the commission (read at source; these come first)
1. **No item dropped as already fixed.** `compare/2e356dc0...f00bb7f2` printed `[8,0,43]`, and its file list EQUALS the union of PRs 196-203. 0 of those 43 files lie under `src/Datasec.Suite.Mailflow/` or `tests/Datasec.Suite.Mailflow.Tests/` (control: 1 path holds `Mailflow`, the PANEL Mailflow README). PR 203's patch of that README (lane OXA's file, not OXM's) only rewrote its host sentences, and says nothing of one send, one delete or a reconcile. **320 is open at f00bb7f2:** `Mailflow/README.md:80`-`:81` and `MailComposer.cs:23`-`:24` still say "one send or one delete at most".
2. **275's "state the second-send window in the Limits" is ALREADY on main.** `README.md:145`-`:147` states the window and "no caller should reconcile at once". That sentence predates the item (275's Symptom quotes it). What 275 names as missing is "nothing enforces a wait". So the kit adds that statement, as built, to the Limits (E02) and the reconcile's summary (E04). Q-M2 is STOP-class for this reason: the alternative is to drop 275 from this lane.
3. **New fact behind E02:** since PR 191 the host calls `MailComposer.SendAsync` (`MailflowRoutes.cs:253`) and never `ReconcileSendAsync`. `ReconcileSendAsync(` appears on 1 line of `src/`, its own definition (control: 22 in tests). 275's condition "owed before any caller wires the reconcile" therefore still holds.
4. **Lane A (X288) is LIVE.** The census `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` at 05:01 printed `%1599 Datasec/OXPd2-X288`. Its kit (read by grep only) commits one path, `tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs`, and fences the Mailflow paths. The two lanes are disjoint. The kit says X288 does not count against X289's gate and may hold a heavy slot.
5. Since the sweep: BACKLOG is now sha256 `1d5cb87f`, with item lines 320 `:2498` and 275 `:2123`. The tree is 1129 files. BASE's hosted total is 5154 (was 5151 at dea675b3).

## BLUF
- **One commit, two files modified, 4 frozen edits** (`edits_x289.py`). Prototype diff: 12 added, 4 removed lines.
  - E01 and E03 (320): the README rule and the composer's class summary now name "one reconcile after each send of unknown outcome, whose own send goes on the same reference". The README also says what is `DraftSpent`.
  - E02 and E04 (275 text half): "nothing in this module enforces that wait" (a reference keeps no time; the reconcile reads once and sends at once), and "no project under `src/` calls `ReconcileSendAsync` yet".
  - In `MailComposer.cs` only `///` lines change (6 added, 2 removed).
- **No cell, no mutant, no red proof** (D3). Test counts are unchanged; hosted total 5154 -> 5154 (PREDICTED).
- **275 is NOT closed.** Its behaviour half waits for Kam (sweep NEED KAM 2).

## Facts re-measured, with instruments
- **main:** `f00bb7f2a674b3c7d90910c55e690ce0af5fe84a` (`ls-remote` at 04:49:22 equals `commits/main`). 7 check-runs, all success. Open PRs: 0.
- **Push run 47546751145** (job logs by GET with `--allow-escape-sequences`):
  - linux and windows: `total: 5154`; skipped 4 and 21; guards 48/46 and 49/47.
  - rules: `Ran 162 tests`, floor 162/162, `RULES: clean (1129 files)`.
- **Tree:** GET `truncated False`, 1129 blobs, key-path names 0.
- **File hashes:** README `766a50e3` -> `126a76bc` (152 -> 156 lines); MailComposer.cs `3616ae0d` -> `e35eae7c` (317 -> 321 lines).
- **Prototype:**
  - `proto` and `apply` print 4 lines `OLD-count 1`; a second `apply` refuses with rc 1.
  - `git apply` of the expected diff in a fresh repository: `equal 2 of 2`; control: base differs.
  - Added lines: 0 non-ASCII, 0 trailing spaces, 0 `oxpd2`, 0 banned calls; B-number/seat-id scan 0 (controls 2 and 1).
  - `words.py`: `WORDS: clean`, control 13 of 13.
  - `rawcheck` 0 (controls 2/0).
  - gitleaks `no leaks found`; planted control `leaks found: 1`.
- **Toolchain:** dotnet `10.0.404` (drive-local), gitleaks `8.30.1`.
- **Repository:** private and push both true. `matching-refs/heads/b2680b` 0 (control `b26` 29).
- **Local state:** `.tools` names x289|b2680: 0 (control x28: 8). Briefs names x289|b2680b: 0 (control x28: 23). `heavy-slots` reads `2\n` with 0 lock names at 04:52.
- **Seat tools:** five copied with `cp -n` from `s435/d2676b/seat-tools`, each sha256 equal to kit B2676B's list (heavy.py `df9add82`).
- **Disjointness:** `disjoint2680b.py` (the sweep's program plus KIT, OXP2 and the records files) printed:
  - `pairs 136 overlapping 0`, `43 of 43`, OXM 21 files;
  - KIT 2 of 2 in the OXM row; KIT vs OXP2 0; KIT vs records 0;
  - all controls True (10).
  - The sweep's own program re-run on a copy printed the same.
- **stamp_check:** `--selftest` printed `selftest: OK`. `stamp_check <kit>` rc 0: 115 claims, 115 measured.

## D-decisions
- D1: 320 wording as frozen.
- D2: 275 text half = no enforced wait, and no caller yet.
- D3: no cell (C08, R02 and R05 pin the statements).
- D4: 275 stays open.

## Q-questions for Tuesday (6; STOP-class: Q-M1, Q-M2)
- **Q-M1 (STOP):** use the 320 wording as frozen (default). The alternative is the item's shorter wording.
- **Q-M2 (STOP):** the 275 text half as E02 and E04 (default). The alternative is to drop 275 and build 320 alone.
- Q-M3: no new cell.
- Q-M4: 275 is not closed by this landing.
- Q-M5: one G2 gate.
- Q-M6: Opus C2, round 1 of 2; READY at Step 0 + 120; launch when a slot is free (X288 may hold one now).

## UNMEASURED / PREDICTED / NEVER RUN
- **Nothing was compiled or run.** The compile of the two doc-comment edits is the seat's Step 3. No `GenerateDocumentationFile` is set, so cref checking is GENERAL KNOWLEDGE; the same cref is already in that summary.
- The Mailflow executable's BASE total was not measured (the seat records it).
- The Step 7 checks program was NEVER RUN on a staged tree.
- The content grep for X289 in brief texts was stopped unfinished.

## Outside the fences: disclosure
- Writes went only to the kit, its sidecar, this report and the scratch folder. The scratch git repositories `proto-git` and `applyrepo` were `git init`ed and `.git` was verified before any `add`. The TUESDAY index staged count was 0, re-read at 05:02.
- A superseded `after/` and the first sidecar were moved to `_quarantine_1/`, not deleted.
- One background grep over `tuesday/briefs` (read-only) was stopped with TaskStop.
- `tmux list-panes` was read once (read-only).
- No `cd`, no `/tmp` write, no `decision_queue.sh`, no Jira, no build or test, no az/ssh/docker.
- GitHub reads used `gh api -X GET` only, under OXPd's GH_CONFIG_DIR. BACKLOG was read by copy.
- Ledger rows 2026-12-05/06 were read by headline; the s435 row was read whole.
- Lane A's kit was read by grep only. Nothing of lane A was written.

LAST READ: Sun  6 Dec 2026 05:02:32 AEDT
