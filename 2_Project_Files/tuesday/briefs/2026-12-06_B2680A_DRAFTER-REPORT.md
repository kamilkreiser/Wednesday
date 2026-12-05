STARTABLE: YES — lane OXP2, seat X288: owed 350 is open at main f00bb7f2 (no landed PR touched the lane's 17 files) and is frozen as 2 edits to 1 test file (one U37 row ticking J1 and j1, both released, and its summary), with the case-folding mutant mFoldTicks as its proof.
READ-LIST: about 122 KB for the seat's whole boot read (74131 B of named files and ranges + the kit's 48172 B), under the 250 KB bound.
KIT: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2680A_SEAT-X288_oxpd2-up-release-reader-case-row-350.md`, 48172 B (under the 60 KB target), 8 unfilled stamp slots (S1 to S7 and READ-WHOLE). Sidecar `.measured` beside it: 96 claims, 96 measured; `stamp_check.py <kit>` rc 0; `stamp_check.py --selftest` rc 0 (`selftest: OK`).

## BLUF
- **Seat X288** is free: `ls briefs | /usr/bin/grep -c -i X288` printed 0 (control X287: 3). The only file that names X288 is commission B2680 itself. Branch `b2680a/x288-up-release-reader-case-row`. Size S, one heavy slot, Opus C2 (`model-routing.md:92`), ONE G2 gate (`:109`).
- **The change:** `tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs` only.
  - E01: U37's summary names the ordinal match.
  - E02: a new row `[InlineData("J1 j1", "", "J1 j1")]`.
  - Prototype diff: 24 lines, +5 / -1. No `src/**` change.
  - Hosted total 5154 -> 5155 (PREDICTED). Rules stay at 1129. The UP executable goes 80 -> 81 (80 is RELAYED from seat X271's STATUS `:81`).
- **Mutant:** 1 (`mFoldTicks`: `HeldJobsPage.cs:100` `StringComparer.Ordinal` -> `OrdinalIgnoreCase`). Expected red: U37 only.
- **RP-U:** BASE's test file under the mutant should give `Failed: 0`. This is PREDICTED, and RELAYED from the gate of PR 195 (owed 350 Symptom: "left the 80 cells green").

## DIFFERENCES FROM THE SWEEP AND THE COMMISSION (my read at source wins)
1. **Base moved 2e356dc0 -> f00bb7f2.** `compare` printed ahead 8, behind 0, 43 files. Its list EQUALS the union of PRs 196 to 203's file lists (GET).
   - **0 of the 43 files are under `Panel/Apps/UniversalPrint/**` or `tests/Datasec.Suite.Panel.UniversalPrint.Tests/**`.** `grep -c -i` printed 0; the control `Panel/Apps` printed 6, all in OXA's apps.
   - PR 201 touched the CORE `src/Datasec.Suite.UniversalPrint/**` (lane OXU2), not the panel.
   - **Nothing is dropped:** 350 is not fixed by any landed PR.
2. **350's line pointers hold at BASE.** `HeldJobsPage.cs:100`/`:104` and U37 `:415`/U38 `:430` are the same lines as the item's Where text (2e356dc0).
3. **The live BACKLOG moved** (`1d5cb87f`, 1022800 B, now holding items up to 372). Item 350 is at `:2733`, still `- [ ]`. None of items 352 to 372 names a path in this lane. 366 and 367 are the Universal Print CORE (lane OXU2's territory).
4. The sweep row says "17 files": the tree GET at f00bb7f2 lists exactly 17 in the OXP2 row (`disjoint2680a.py`).

## RE-MEASURED (instrument; control)
- **Main and checks:**
  - main = `f00bb7f2a674b3c7d90910c55e690ce0af5fe84a` (`commits/main`, 04:49).
  - check-runs: 7, all success. Open PRs: 0.
  - Tree GET: `truncated False`, 1129 blobs, equal to the tarball. Key-path filter: 0.
- **BASE's push run 47546751145** (job logs by GET, `--allow-escape-sequences`):
  - linux: `total: 5154`, skipped 4, failed 0, guards 48/46.
  - windows: `total: 5154`, skipped 21, failed 0, guards 49/47.
  - rules: `Ran 162 tests`, floor 162/162, `RULES: clean (1129 files)`.
- **Frozen group:**
  - `edits_x288.py proto` printed `OLD-count 1` for 2 of 2 edits. A second `apply` refuses with rc 1.
  - A fresh `git init` repo (`.git` checked present before any write verb) with `git apply` of the diff gives `equal 1 of 1` to AFTER; control: base differs.
- **Added-line checks:** 0 non-ASCII (control 2), 0 trailing space, longest line 122.
  - `words.py` clean (control 13 of 13).
  - B-number/seat id: 0 (controls fire). `oxpd2`: 0 (control 1). Banned calls: 0 (control 1).
  - `rawcheck` 0 (control opener 2, close 0).
  - gitleaks: `no leaks found` (planted control `leaks found: 2`).
- **Mutant:** `--list` printed `LIST: 1 mutants, 1 suites, 1 cells`; `apply`/`undo` printed `equal True`. Its OLD occurs once: `:29`'s set is named `handles`.
  - `ReadRelease(` has no caller outside U37 to U39 (`grep -rn` over `src` and `tests` `*.cs`).
  - The `UniversalPrintPageTests.U37` label form is confirmed by X271's real mutant lines (`B2636F_X271_STATUS.md:88`-`:94`).
- **Toolchain:** dotnet `10.0.404` (drive-local), gitleaks `8.30.1`.
- **Slots, refs and names (04:52):**
  - `heavy-slots` reads `2\n`; lock names 0.
  - `matching-refs/heads/b2680a` 0 (control `heads/b26` 29).
  - `.tools` x288|b2680: 0 (control x28: 8). Project Briefs x288|b2680a: 0 (control x28: 23).
- **Panes (04:52):** `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` printed `%0 tuesday`, `%1519`, `%1520` (both unnamed). 0 OXPd2 cockpit names.
- **Seat tools:** six programs copied with `cp -n` from `s432/d2669a/seat-tools/`. Each sha256 equals kit B2676A's list (heavy.py `df9add82...`).

## DISJOINTNESS (program, controls firing)
- `fleet/state/s437/d2680a/disjoint2680a.py` is a copy of `disjoint2657.py`'s `owns()` with the OXP2 and OXM rows. It adds the records files as a set (no records seat is live). Run over the 1129-file tree, it printed:
  - OXP2 row 17, OXM row 21;
  - KIT 1 of 1 in the OXP2 row, 0 in OXM; the mutant file 1 of 1 in OXP2;
  - pairs OXP2/OXM, OXP2/REC, KIT/OXM, KIT/REC, MUT/OXM and OXM/REC: `pairs 6 overlapping 0`;
  - 4 controls `True`.
- The sweep's own `disjoint2657.py`, re-run on a copy over this tree, printed `pairs 136 overlapping 0` and `43 of 43`. All controls printed `True`.
- Lane B's kit was not present when I checked (04:58). The two rows are disjoint by path whatever it freezes, unless it widens beyond `src/Datasec.Suite.Mailflow/**` and its tests.

## D-DECISIONS (in the kit)
- D1: the row goes in U37 (an eighth row), not a new cell.
- D2: U37's summary names the ordinal match.
- D3: no product or README change.

## Q-QUESTIONS FOR TUESDAY (each with its default)
- **Q-U1 (STOP-CLASS):** the row plus summary. Default: yes. The alternatives are the row only, or a new cell.
- Q-U2: no product or README change. Default: yes.
- Q-U3: ONE G2 gate. Default: yes.
- Q-U4: Opus C2, round 1 of 2. Default: yes.
- Q-U5: names; READY at Step 0 + 120; launch when a slot is free; X289 does not count against the pane gate. Default: yes.
- **5 Qs, 1 of them STOP-class (Q-U1).**

## CHAIN INPUTS (each step's inputs exist at BASE or come from an earlier step)
- Steps 0 to 8 are in the kit's CHAIN INPUTS table. No step needs a file a later step makes.

## UNMEASURED
- Nothing was compiled, so every test number is PREDICTED. The U37 row's green at BASE's reader is DERIVED (`IsHandle` takes a-z at `PanelHtml.cs:116`; the set is ordinal).
- The mutant's red, RP-U's `Failed: 0` and the Step 7 checks program were NEVER RUN.
- The pane census's control (the seat's own pane) cannot be run before launch.
- Whether the host's route keeps the posted case is outside the frame (`ReadRelease` has no caller under `src`).

## OUTSIDE THE FENCES (disclosure)
- I wrote only the kit, its sidecar, this report and files under my scratch `fleet/state/s437/d2680a/`.
- In scratch, `git init` made two repositories (`proto-git`, `applyrepo`). Each `.git` was verified present before any `add`/`apply`. The TUESDAY index staged count was 0 afterwards (re-read 04:58).
- No `cd` and no `/tmp`. No build, test, lock, az, ssh or docker.
- GitHub reads were GET only, under OXPd's own GH_CONFIG_DIR. BACKLOG was read by copy.
- I read two earlier seats' STATUS files in `<project>/1_Project_Definition/Briefs/` (X286, X271), read-only, for real tool-output forms.
- No Jira, no card read and no `decision_queue.sh`. Ledger: the 2026-12-06 rows (s435 pane census, s432 read list) and the 12-05 headlines.
- No HPSM, NexusAI, MPS or Composer read. Nothing of Log Analytics. Nothing of lane B was written.

LAST READ: Sun  6 Dec 2026 04:58:27 AEDT
