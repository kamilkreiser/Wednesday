STARTABLE: YES (after Tuesday's stamp: S8 must name both tool sha256s, S2 must show `heavy-slots` still absent, S4 must answer Q4)

# B2218 DRAFTER REPORT: seat X111, micro-kit `<project>/.tools/heavy-slots` = 2

Commission: `tuesday/briefs/2026-11-29_B2211-B2219_OXPD-WAVE3-KITS_COMMISSION.md`, section 8. Drafter: read-only, Opus, for Tuesday s338. My first `date` printed 2026-11-29 09:23:12 +1100, and this report was written after 09:31:38 (also by `date`). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s338/d2218/` (below `<d>`).

Outputs:
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2218_SEAT-X111_oxpd2-heavy-slots.md`. It has 122 lines, and its sha256 at 09:31:38 was `6fb7559aa294f033b1ebb96c97dea71b4e9334a7a2b8a8647ae6f7f7aa12fb0e`.
- Sidecar: the kit's `.measured` file. It holds 56 claims, and all 56 are measured. `stamp_check.py <kit>` returned rc 0 (`<d>/gen/stamp_check.out`).
- Seat tools in `<d>/seat-tools/`:
  - `heavy.py`, sha256 `89223aca309c11b228f99460c5209167840b45483281eb3c05f7b7e94bca3e5d`. This is the B2172 counting runner, copied unchanged.
  - `slots_b2218.py`, sha256 `cf4feb6cd1a983b6a895a4fe58408b481e4ce8ddbea1730848f8928247de2200`. This is the writer plus the proof.

## BLUF
1. **The kit does one write.** It puts the two bytes `2\n` into `<project>/.tools/heavy-slots` (sha256 `53c234e5e8472b6ac51c1ae1cab3fe06fad053beb8ebfd8977b010655bfdd3c3`). The writer creates a temp file with exclusive create, runs fsync, then uses `os.replace`. It never overwrites, and it reads the file back.
2. **The runner's read of the file:** `heavy.py:69` is `s = open(TOOLS + '/heavy-slots').read().strip()` and `:72` is `n = int(s)`. A broken file stops the job. It never quietly falls back to 1 slot.
3. **The proof is a scratch-root run of the runner itself.** It runs two runners with `HEAVY_LOCK_ROOT` set to scratch, a load file and `/bin/sleep`. The seat runs it twice: once on a rehearsed copy before the write, and once on a copy of the live file after it. Two controls are built in:
   - absent file: peak 1;
   - the text `two`: `ValueError`, peak 0.

   There is also a must-fail control: a file holding `1` gives `SLOTS PROOF: FAILED file`, rc 1.
4. **No repository change, proved by measurement.**
   - `<project>` is not a git repository: `rev-parse` gave rc 128.
   - `.tools/` is listed in `<project>/.gitignore` at line 25.
   - The code repository is `<project>/2_Project_Files`.
5. **One side effect for Tuesday (Q4, FOR TUESDAY 1).** I derived this from the source; I did not run it.
   - Live seat X103 uses the canonical runner, which waits for load1 < 7 before it tries the lock.
   - Under two slots, a counting job joins on two reads below 24, and it also takes slot 1 when slot 1 is free.
   - B2157 measured load1 at 18 to 32 under one whole-solution run.
   - So once a wave-3 counting job runs beside X103, X103's jobs may wait the full 30 minutes and exit 97 with `BLOCKED: load`. X103's kit only describes that exit; it gives no rule for handling it.
   - The file alone does nothing to X103: its runner reads no `heavy-slots` (count 0; the control count is 2).

## Facts re-measured (each with its instrument)
- **The file is absent:** `<project>/.tools/heavy-slots` and `heavy-light-projects` were absent by `ls -d` at 09:23. I checked `heavy-slots` again at 09:31:38 and it was still absent.
- **Runner census.** The frame is every `heavy.py` under `<project>/.tools/b*/`, excluding clones: 94 files.

  | Runner copies | Count | Contain `heavy-slots` |
  |---|---|---|
  | `31adedc8` (canonical) | 80 | no |
  | `89223aca` (counting) | 3 | yes |
  | older copies | 11 | no |

  Positive control: the `89223aca` source itself contains `heavy-slots`.

  Under Tuesday's state folders s335 to s338, the `89223aca` runner is in d2172, d2197, d2198, d2199 and gates g2207, g2208 and g2209. Your wave-2 gates already ran the counting runner.
- **Live seat X103.** Pane `%659 Datasec/OXPd2-X103`. Its lane's runner is `31adedc8`. At 09:31:28 it held `wave1-heavy.lock.d`, with owner line 1 `B2200 seat X103 | pid 31625 | green-test: dotnet test -c Release --no-build | 2026-11-29 09:31:28`. I only read that lock; I did not touch it. No other `Datasec/OXPd2` pane was live.
- **main** = `e078e6f60b6bc8061ee7088bd437cbb3d461145d` by `gh api -X GET` at 09:27:50. The kit does not depend on it.
- **Machine load** was `5.89 3.07 1.56` at 09:23:58.
- **Seat id X111.** An underscore-aware scan found it only in the commission (1 file in the briefs folder, 0 in the project's Briefs folder). The planted control `a_X111_b` fired. The control counts for X103 were 16 and 6.
- **Model:** `claude-opus-5-5`, at `models_latest.json:17`. Opus is required by `<project>/CLAUDE.md:7`. Gate tier G3 is at `model-routing.md:110`.

## What I ran (STOP-severity checks, rehearsed; outputs are in `<d>/gen/`)
- **Writer, with `SLOTS_TEST_ROOT` pointing at scratch:**
  - First run: `WRITTEN: heavy-slots = 2 sha256 53c234e5...`, rc 0 (`write1.out`).
  - Second run: `REFUSED: already present ...`, rc 3 (`write2.out`).
  - Run without the test root on a scratch folder: `REFUSED: tools folder is not .../OXPd_2/.tools`, rc 3 (`write3.out`).
- **Proof on the rehearsed file:** `SLOTS PROOF: 3 of 3 as required`, rc 0 (`prove1.out`).
  - file case: peak 2, `wave1-heavy.lock.d` and `.d.2`, the two locks quarantined as `-slot1` and `-slot2`;
  - absent case: peak 1, and the second job showed `lock waits 2`;
  - broken case: rc 1 for both jobs, `ValueError`, peak 0.
- **Must-fail control on a `1` file:** `SLOTS PROOF: FAILED file`, rc 1 (`prove-ctl.out`).
- **Run-folder reuse:** `REFUSED: run folder exists`, rc 3 (`prove-exists.out`).
- **NOT RUN:** the live write and the proof on the live file. Those are Steps 3 and 4 and belong to the seat.

## Chain inputs
| Step | Inputs | From |
|---|---|---|
| 0 | kit, stamp | Tuesday |
| 1 | `<src>` (2 files) | `<d>/seat-tools` (exists) |
| 2 | `<lane>/gate/*` | Step 1 |
| 3 | the writer, with Step 2 passing | Steps 1 and 2 |
| 4 | the live file, plus the rehearsed copy for `cmp` | Steps 3 and 2(a) |

## D-decisions (each Tuesday's default as coordinator)
- **D1:** the bytes are `2\n`.
- **D2:** do not write `heavy-light-projects`. The commission names one file. The UP lane does not exist yet.
- **D3:** prove with a scratch-root run of the runner rather than B2172's 739 s `test_heavy.py`. The runner itself is already accepted. This run proves the file's bytes through it.
- **D4:** never overwrite. If the file is present in any form, the kit refuses.

## Q-questions for Tuesday (each with its default)
- **Q1, the bytes.** Default `2\n`. Alternative: `2` with no newline. It reads the same but has a different sha256.
- **Q2, `heavy-light-projects`.** Default: not written. Alternative: also write `Datasec.Suite.UniversalPrint.Tests`, as B2172 ADOPTION item 2 suggests. That needs a re-draft.
- **Q3, the gate.** Default: no gate (G3), and Tuesday re-hashes the file. Also Opus, READY at Step 0 + 45 minutes, pane `Datasec/OXPd2-X111`, and names `.tools/b2218-x111` and `2026-11-29_B2218_X111_*`.
- **Q4, write now beside live X103?** Default: YES. That launches it first, as the commission orders. X103 is unaffected until a counting job runs beside it. Alternative: hold this kit, or the wave-3 code launches, until X103 is READY. The other way to remove the side effect is to tell X103 that `BLOCKED: load` is a relaunch for Tuesday.
- **Undo by the seat (part of S4).** Default: NO. The UNDO line in the kit is Tuesday's. It moves the file to the lane's `_quarantine`, after which every runner reads 1 slot again.

## UNMEASURED
- Real load and the real 120 s gap with real dotnet under two slots. B2172 did not test this either.
- The canonical-runner wait beside a counting job (FOR TUESDAY 1). It is derived from source lines `31adedc8:50` and `89223aca:223/228` and B2157 line 8.
- Whether X103 is still mid-chain when the wave-3 code seats start.

## Outside-the-fences disclosure
- **What I wrote:** only `<d>/**`, the kit, its `.measured` and this report. In `<d>` that is the seat tools, the rehearsal scratch root, the proof run folders, `gen/` outputs and `fill_measured.py`. The scratch also holds a first sidecar skeleton, which I moved (not deleted) to `<d>/gen/measured.init1` after a one-line rewording of the kit.
- **The project:** nothing written. No lock was taken and no `.tools` file was created; at 09:31 `<project>/.tools` still had no `heavy-` name. The only process I started was the counting runner with `HEAVY_LOCK_ROOT` set to scratch, running `/bin/sleep`. No dotnet.
- **Read-only commands:** one `gh api -X GET` under the project `GH_CONFIG_DIR`, `git rev-parse` (a read verb), `tmux list-panes`, and reading X103's lock `owner.txt`.
- **Not done:** no az, Jira, mail, cards or HTTP otherwise. I did not open `Source_Documents/`, `4_Credentials/` (beyond the GH config) or any key folder.
- **Shell:** no `cd`, nothing deleted. One command was refused by the zsh word-split hook because of an `======` separator. I re-ran it with `----`.
