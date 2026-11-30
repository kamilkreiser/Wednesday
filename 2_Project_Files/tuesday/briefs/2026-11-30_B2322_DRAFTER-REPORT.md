# B2322 DRAFTER REPORT (Tuesday s348, read-only drafter, 2026-11-30)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2322_SEAT-N198_nexusai-l2-merge-main-recount.md` (sidecar `.measured` beside it). Frozen files: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s348/d2322/frozen/` (5 files). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s348/d2322/` (a stand-in clone `proto/` with a finished stand-in merge; scratch only).

**STARTABLE: NO, not yet.** Pull request 274 was OPEN at 11:52 (main `11735f9b`). The kit becomes startable when Tuesday has landed it and stamped the slots.

## Slots (Tuesday fills them at stamp)
- `NM_SHA40`: main after PR 274 lands. Its parents must be `11735f9b` then `9c1d9361`.
- `NM_PAIR`: expected `6752/426` (L3's head, by gh raw).
- `EXPECTED_PAIR`: DERIVED `6776/428`. `merge2322.py` refuses any EXPECTED that is not NM + 24/2.
- `APPROVAL`: Tuesday's line, as coordinator.
- `HARD_STOP`: a clock. Need is about 75 to 110 minutes plus any FIFO wait.
- The STAMP line also needs Q-ANSWERS for Q-1 to Q-4.

## Where the kit departs from the gate's steps (each measured)
1. **The two new wrappers also move `LOGS` to `.tools/b2288/m2/logs`.** The gate said "only the tag changed". `v2133.sh` writes fixed log names, so the gate's wrapper would overwrite N195's `verify-linux-update.log` and `verify-plain.log`, which are B2318's evidence.
2. **A main that moves at the last look is a STOP, not "repeat from 1".** Repeating would need two more jest acquisitions, and the allowance is exactly two.
3. **No `checkout --detach K` in verify3.** The tree is already at K, so Step 1b requires HEAD = K instead.
4. **The NM counts redirect is typed literally under `bash -c`.** The drafter hit the zsh `$NM:s` modifier. `git show` failed and the redirect still truncated the counts file to 0 bytes. The kit therefore requires the file to parse to NM's pair after the write.
5. **The checks are a frozen program.** The gate's step-5 and step-6 checks are `merge2322.py` (conflicts / counts / staged / post), descended from B2269's `merge2269.py`. It ran end to end on a stand-in NM, with controls that fail.

## What I could not measure
- The real NM: PR 274 is not merged. Its sha and its parents are unknown, and so is whether GitHub's merge tree equals `9c1d9361`'s tree (PREDICTED, since L3 is 0 behind main).
- The project's `--update-counts` on the merged tree, and the pair 6776/428 (DERIVED only).
- Both whole-suite runs at the merged tree, including whether the rd421 race fires. No jest ran.
- The push, and the hosted build at M2.
- The lock FIFO state and the panes at launch.

## Model for N198
**Sonnet, row C2** (`model-routing.md` line 92: "Multi-file build or feature that fails the local predicate, not decision-shaped, not auth-design and not a destroying path"). This is the same row as B2269's counts merge, which reached READY at `5a06c6b`. No product byte and no design decision is made here. Model id `claude-sonnet-5-5`. The reader after it is a G1 delta read (landing.txt B2).

## Questions (Q-1 is STOP-CLASS)
- **Q-1 (STOP-CLASS): the seat id N198 is already used.** Kit B2299 (`2026-11-30_B2299_SEAT-N198_nexusai-rd1041-setup-status-roles.md`, unstamped) has the same pane name `Datasec/NexusAI-N198`. N199 appears in 0 brief files. **Default: keep N198 as commissioned.** The two seats cannot be live together, because B2299 expects L2 landed and that needs this kit's READY. REFUSE 2 also stops on a second live N198 pane. Alternative: rename this kit to N199 at stamp, by program, together with its file and STATUS names.
- Q-2: the gate's tags contain "merge", so the lock's MERGE-FIRST rule files them ahead of waiting builder tickets. **Default: keep them.** The rule exists for landing work.
- Q-3: no local CodeQL for M2. The gate called it optional, the product blobs equal those already scanned, and the PR's CodeQL reads M2. **Default: skip**, as B2269 did.
- Q-4: the message carries the session's attribution line, as the gate says ("as in A3"). K and the precedent `5a06c6b` carry none. **Default: carry it** (`fill2322.py` takes it from a one-line file the seat writes).

Drafter last `date`: 2026-11-30 12:02:38 +1100
