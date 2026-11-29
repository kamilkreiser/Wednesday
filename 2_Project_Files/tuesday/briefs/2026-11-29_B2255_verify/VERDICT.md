GATE B2255: GO WITH FINDINGS @ candidate c219425e14cd over live 52713e553457

Gate G1 (Opus), round 1 of 2. Scope: kit B2251's candidate jest lock (seat N190; RD-1053, RD-1054 lock half, RD-1055, RD-1056), before its install. The gate was read-only toward NexusAI:
- no install, no live-lock acquisition, no `slots-jest` write;
- no Jira, no GitHub, no mail, no `cd`, nothing deleted.

Its writes went only to this folder and to scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s342/g2255/`. Clocks are from `date`: gate start 20:35:40, close 20:56:23 AEDT, Sun 29 Nov 2026.

**No Blocker. One Major. Two Minor. Five Info.**
- **The candidate: GO to install** by kit B2251 Steps 6-11 as `install-steps.md` names them.
- **M-1** is a new failure path that nothing on this machine triggers today: 0 running processes carry `TZ`, and 0 of 32 NexusAI seat kits set it around a lock call. install-steps.md closes it by a fleet rule. Its one-token fix needs its own gate.
- **The coordinator's choice:** install `c219425e` now under that rule (this verdict), OR fix M-1 first and gate the one-line diff as round 2. The gate's preference is the second, if the window allows it (the kit's hard stop is 03:00).

## Lane, re-measured (`shasum -a 256`, 20:35:40 and again at the close, 20:56:23: unmoved)
- **Candidate** `.tools/b2251/lock/nexusai-lock.sh.candidate`: `c219425e14cdc370349a98115d37930d3d5d1cf0ad15db928f4c804b19abc864`, 572 lines. `bash -n` and `/bin/bash -n` both rc 0.
- **Live** `session-tools/nexusai-lock.sh`: `52713e55345726abc769c4601cc52daf5b5496eab96b346ebacaada300356260`, 498 lines, `-rwxr-xr-x 501 20`, inode 40452808. Both equal the commission's values.
- **The seat's copies:** `live-52713e55.sh` = 52713e55; `current-lock.sh` = cf01bafb (the one-slot copy).
- **`install-b2251.sh`** = `b4ece7a1...0c13`.
- **Live base `locks-laptop-1017`, at the start and at the close** (`logs/livebase-before.txt`, `-after.txt`): `queue-docker queue-jest released`, 0 lock directories, both queues 0, `released/` 5591, `slots-jest` absent, 0 `b2251` names in `session-tools/`.
- **No ANSWER file for B2251** at the close (count 0). N190's STATUS last line is the commission's STOPPED line. STATUS was read whole (364 lines); the kit, its `.measured` file and the drafter report were read; RELAYED values were re-measured below.

## 1. The candidate read whole against the live lock
- **The gate's own diff.** `diff live candidate` is 108 lines, and `cmp` says it is byte-equal to the seat's `lock/logs/candidate.diff`.
  - It adds 82 lines and removes 8; 0 of the added lines carry a non-ASCII byte (python count). The reuse message prints its em dash through `printf '\342\200\224'`.
  - The default base line (live line 84, candidate line 86) is byte-equal by `cmp`.
- **What each ticket's code does:**

| ticket | does the code do exactly it? | wider? |
|---|---|---|
| RD-1053: a pre-RD-1051 tree runs alone | YES. After the slot is known, `<tree>/__tests__/rd490-open-access-banner-browser.test.js` matching `PORT_BAND[[:space:]]*=` sets `unknown` with one line. The test runs over `$my_tree` (NEXUSAI_TEST_TREE, else $PWD) | Also runs for docker callers: a harmless extra line (I-3) |
| RD-1054: NEXUSAI_TEST_TREE names the tree | YES. A value that is not a folder gives the line and unknown. A valid declared number that disagrees with the tree's `tree_slot`, or a tree with no slot, gives the line and unknown. A declared number with no tree is trusted (Q-4). No variable: `$PWD`, silent. The owner gains `tree=`. `tree_slot` is the old node call over `<tree>`; the helper's `worktreeSlot()` is `__dirname`-based, so the cwd does not matter | Accepts a RELATIVE value, though the kit says absolute (m-1) |
| RD-1055: `pstart=` recorded and compared; a reused pid moved aside, never signalled | YES. The owner gains `pstart=$my_pstart`. `holder_dead` serves both pid tests (`takeover_candidate` and the loop). An owner with no `pstart=` falls back to `kill -0` alone. The only signal the code sends a holder pid is `kill -0` | The start text depends on `TZ` (M-1) |
| RD-1056: every slot named when there are several; the one-slot line unchanged | YES. With `SLOTS` above 1 the line lists slots 1..SLOTS as `slot k: <owner>` or `slot k: free`, then any held slot above SLOTS. The `SLOTS=1` loop is untouched; RD-755's `2>/dev/null <` order is kept | no |

- **Kept from gate B2192, by reading** (re-proved below): the FIFO; per-slot stale and ownerless takeover; owner `slot=`/`wslot=`; release of the caller's own slot only; `slots-jest` absent = exactly one slot (`SLOTS=1` unless the file holds 1-8; docker always 1); and `--after`, `--replace`, MERGE-FIRST and the ticket name shape (those lines are outside the diff).

## 2. Re-runs by the gate (scratch bases under `g2255/a/r47!base/` and `g2255/a/gruns/`; never the live base)
- **The harness.** The gate ran its own copies of the seat's harness, `g2255/h/`.
  - The only edits are the scratch-root guard in four scripts (`/private/tmp/*` became the gate's scratch path) and `LK` in `slots-arms2251.sh`; the diffs are in `g2255/h/`.
  - Planted trees came from the seat's `mk-trees2251.sh` under the gate root: old-a 2, old-b 6, new-a 11, new-b 5, new-c 2, new-d4 2 (node `worktreeSlot()`). The real trees p1 and p2 read slot 7 and `PORT_BAND` 1 each.
  - Node v24.22.2. NODE_OPTIONS, NEXUSAI_LOCK_BASE, NEXUSAI_WORKTREE_SLOT, NEXUSAI_TEST_TREE and TZ were unset.
- **The whole set on the candidate** (20:40:12-20:52:04; `logs/runarms-GCAND.out`). The sha256 before and after was c219425e.
  - **fifo: 7 arms, 14 ARM lines, 14 PASS.**
  - **arms8: `SUMMARY: 9 PASS, 1 FAIL`, `REAL-BASE-AND-VOLUMES-UNCHANGED PASS`.** The one FAIL is 14b: `subst A: refused: new path must be under /private/tmp/`. That is the read-only tool `session-tools/b702/subst.py`, which refuses any path under `/Volumes/` and so cannot run in this gate's write-allowed scratch. It is not a lock result. 14b tests the default-base mechanics: line 86 is byte-equal to live line 84, and the lines around it are outside the diff. N190 ran 14b green (RELAYED). Info I-5.
  - **slots: `SUMMARY: 16 PASS, 0 FAIL`** (S1-S6, S7', S8-S16).
- **Red-first on the live copy** (S7', S11-S15; `logs/slots-GREDFIRST.log`): **`SUMMARY: 0 PASS, 6 FAIL`.** For example, S7' read `p1-wslot=7 p1-rd490-lines=0`, and S13 read `a:not-acquired-in-5s`.
- **Mutants N1-N6** (`mk-mutants2251.py` over the gate's copy; each sha256 prefix equals the seat's, and each file is byte-equal to the seat's `lock/mut/N*.sh`). **Each turned its arm FAIL, 6 of 6:**
  - N1 -> S11 `a:peak=2 a:oa-wslot=2`;
  - N2 -> S12 `a:wslot=unknown`;
  - N3 -> S12 `b:wslot=16 b:conflict-lines=0`;
  - N4 -> S13 `a:not-acquired-in-5s`;
  - N5 -> S14 `a:pstart=[]`;
  - N6 -> S15 `no-slot1-free no-slot3-free`.
- **The properties the commission names, and their proofs:**

| property | proof |
|---|---|
| two holders of different slots | S1 (K2 peak 2, K3 peak 3), S11b (peak 2, wslots 11 and 5) |
| two of one slot: the second waits | S5 (peak7 1), S12d (first waiting line names `is on worktree slot`) |
| a stale holder per slot | S3 (kill -9 of slot 2, `stale-jest-55683-*`, slots 1 and 3 untouched), ARM 3 |
| a reused pid: moved aside, NOT signalled | S13a, and the gate's arm G2 below |
| FIFO under contention | ARM 1 (r1-r3 `[W1 W2 W3]`), S1 order-ok, ARM 6 (0 FIFO violations in 14 runs) |
| a kill mid-hold | ARM 3, ARM 5 (TERM to the process group, rc 143), ARM 13, S3 |

- **The gate's own arms** (`g2255/h/garms-frozen.sh`, log `logs/garms.log`): **`GSUMMARY: 3 PASS, 1 FAIL, 3 INFO`**, and 0 processes left afterwards. A first attempt, `logs/garms-attempt1-killed.log`, was stopped by the gate after its G1 pass check read the wrong folder. Its measurements equal the re-run's.
  - **G1, a relative NEXUSAI_TEST_TREE (the seat's NOT TESTED item): PASS for safety.** cwd was the trees folder, with `slots-jest` 3:

    | value | result |
    |---|---|
    | `new-a` (bare relative) | `wslot=unknown`, 0 lines: silent. Node `require` reads a bare relative path as a module name |
    | `./new-a` and `../trees/new-a` | `wslot=11`, with `tree=` recorded as the relative text |
    | `old-a` (bare) | `unknown`, 0 lines |
    | `./old-a` | `unknown`, 1 rd490 line |
    | `new-a` with `NEXUSAI_WORKTREE_SLOT=11` | `unknown`, 1 `computes worktree slot none` line |
    | the pair `./new-a` + `./new-b` | ran together (overlap yes) |
    | the pair `new-a` + `new-b` (bare) | serial |

    So a relative value is never unsafe: an old tree never gets a known slot. But it is silently lossy, and it is outside the kit's spec. **m-1.**
  - **G2, a reused pid is never signalled: PASS.** The sleeper was a python process that logs every catchable signal; `kill -0` and the state read prove it got no KILL and no STOP.

    | case | acquired within 8 s | stale record | sleeper | signals logged | `pid was reused` lines |
    |---|---|---|---|---|---|
    | cand, one slot | yes | 1 | alive, state S | 0 | 1 |
    | cand, two slots, the reused pid in slot 2 | yes, took slot 2 | 1 | alive | 0 | 1 |
    | control: live copy | no (the pid answers) | 0 | alive | 0 | 0 |

    In the two-slot case the live slot-1 holder also logged 0 signals and its owner was intact.
  - **G3, the holder's TZ differs from the head's: FAIL (this is M-1).** H held for 8 s; W started after H acquired.

    | shape | two holders at once? | `pid was reused` lines |
    |---|---|---|
    | cand, H `TZ=UTC`, W default | **yes** | 1 |
    | cand, H default, W `TZ=UTC` | **yes** | 1 |
    | cand, both `TZ=UTC` | no | 0 |
    | live copy, H `TZ=UTC`, W default | no | 0 |

    In the first case W acquired 0.23 s after H, while H held for 8 more seconds: events `acq H .632`, `acq W .861`, `rel W 7.885`, `rel H 34.660`. The record `stale-jest-15326-*` is H's live lock moved aside. H's own `release` then printed `released`, but its `mv` had nothing to move.
  - **G4, the install moment: PASS.** The 52713e55 copy and the candidate were mixed in one base with `slots-jest` absent:
    - An old holder H, then an old waiter W, then new callers Wn1 and Wn2: the order was `[g4-Hold g4-Wold g4-Wn1 g4-Wn2]`, with no overlap.
    - The old waiter's owner had 0 `pstart=` and 0 `tree=` lines; the new one's had 1 `pstart=`.
    - kill -9 of an old-copy holder: the new head took its pstart-less record over (`stale` record 1).
    - **With `slots-jest` 3,** an old-copy holder whose cwd was old-a recorded `wslot=2` (old code: no RD-1053), and a new caller on new-a ran BESIDE it (overlap yes). This is why Step 9's idle-twice read matters (I-2).
  - **G5, RD-1053 pattern shapes (INFO):**
    - reformatted `PORT_BAND={start:38900...` fires (`unknown`, 1 line);
    - a comment `// The old PORT_BAND = {...} is gone` fires, a safe false positive;
    - a renamed literal `RD490_FIXED = { start: 38900` MISSES (`wslot=16`, 0 lines). No such tree is known: B2192 found only 38900 under `PORT_BAND`.
  - **G6, Q-4's gap (INFO, by design):** a bare `NEXUSAI_WORKTREE_SLOT=14` from a cwd with no helper got `wslot=14` and ran beside a new-a holder. It names no tree, so the lock cannot test it.
  - **G7, RD-1056 shapes (INFO):**
    - Three slots, with slot 1 held, slot 2 a directory with no owner and slot 5 held above SLOTS: `held by: slot 1: tag=g7-h1 pid=27150 wslot=unknown | slot 2:  | slot 3: free | slot 5: tag=g7-h5 pid=27150 wslot=9 (head waits: the holder of slot 1 has no known worktree slot)`.
    - Lowered to one slot: `held by: tag=g7-h1 pid=27150 wslot=unknown | slot 2: | slot 5: tag=g7-h5 ...`, which is today's form.

    An ownerless slot prints as an empty `slot 2: `, with nothing after the colon. Cosmetic.

## 3. Adversarial: three shapes outside each property, and the install moment
- **RD-1053:**
  - (a) a renamed constant misses (G5);
  - (b) a bare declared number with cwd elsewhere is trusted (G6, Q-4);
  - (c) an OLD-copy holder never runs the test, so under `slots-jest` ≥ 2 an old tree can run beside others (G4).
  - (a) has no known instance; (b) and (c) are closed by FOR THE FLEET (pass the absolute tree) and by Step 9's two idle reads.
- **RD-1054:**
  - (a) a relative value (G1, m-1);
  - (b) the lock trusts the NAMED tree, not the tree the command really runs, so a wrapper naming the wrong tree is believed (by design);
  - (c) a named folder with no helper reads `unknown` silently, which is safe.
  - A tree path holding a newline could add a second `wslot=` line to the owner file. `may_take` would then read two values, fail its 0-18 match and treat the holder as unknown, which is safe. Info, not run.
- **RD-1055:**
  - (a) **the TZ mismatch (G3, M-1);**
  - (b) a pid reused within the same second as the dead holder started reads as live: `lstart` has one-second resolution. It is the same for tickets, and the window is tiny. Info;
  - (c) `ps` failing makes the holder read as live (`have` empty, return 1), which is safe;
  - (d) a reused pid owned by another user fails `kill -0` (EPERM) and is moved aside as dead. Correct, and pre-existing.
- **RD-1056:**
  - (a) an ownerless slot shows an empty `slot k: ` (G7);
  - (b) a lowered `slots-jest` lists the held slots above it (G7, the kit's I-5 intent);
  - (c) an invalid file falls back to the one-slot form (S9).
  - All cosmetic. No decision reads the line.
- **The install moment:**
  - The install is one `mv` to a new inode, so every running 52713e55 process keeps its own bytes.
  - A seat **holding** under 52713e55 keeps its owner line: `slot=`, `wslot=`, no `tree=`, no `pstart=`. New heads test it by `kill -0` alone and wait (G4, ARM I). Its pstart-less record is exposed to pid reuse exactly as today, for that one hold. It releases its own directory with its old code.
  - A seat **waiting** under 52713e55 keeps its FIFO place: its ticket name and fields are unchanged, and new waiters read it through the same `ticket_alive` (G4 order). As head it runs the OLD take and takeover code (one slot: the same lock). Its owner, when it holds, is pstart-less as above.
  - Kit Step 6 installs only after two idle reads, so none of this should arise. The residue is a caller that starts in the second between idle read 2 and the `mv`, which is an old copy of the same kind. Before `slots-jest` is written, Step 9's two idle reads guarantee no old copy is live. G4's third shape shows why that read is needed.

## 4. `install-b2251.sh`, read whole (84 lines), NOT run
- **The two idle reads, 10 s apart (lines 29-40):** lock directories of both kinds and `^[0-9]` tickets in both queues. Any non-zero is a `STOP: not idle`.
- **The preconditions:**
  - the live sha must equal `OLDSHA` 52713e55;
  - the candidate sha must equal the caller's `CANDSHA`, which is the gate's hook: a moved candidate is refused;
  - `.new-b2251` and the pre-copy name must not exist.
- **The kept pre-copy:** `cp -n -p`, then its sha and mode are checked.
- **The copy and the swap:** `cp -p` into `.new-b2251` in the same directory, then the sha is checked; then ONE `mv -f`. The rename's rc is logged.
- **The read-back (lines 68-75):** the live sha equals CANDSHA; the pre-copy is unchanged; the mode is `-rwxr-xr-x 501 20`; the inode changed; `.new` is gone; `bash -n` passes. Any red runs the rollback line (`cp -p PRE NEW && mv -f NEW LIVE`), which never consumes the pre-copy, then prints `STOPPED`.
- **`diff install-b2202.sh install-b2251.sh`** is 26 lines, the same hunks as the seat's: the header and B, NEW, CAND, OLDSHA and PRE. `install-b2202.sh` sha256 is `2f17ca56...`, the real-run form (`INSTALLED OK` 2026-11-27T16:11:21Z, re-read).
- **The `.new-b2175` strings: there are FOUR, not three** (`grep -c` 4; lines 58, 59, 73, 77). All are red-path messages; every operation uses `$NEW`. **m-2.**
- `bash -n` and `/bin/bash -n` both rc 0.
- Its log is truncated by `: > "$OUT"` on every run, so a HOLD 3 re-run erases the first attempt's lines (I-4).

## Findings
- **M-1 (Major; a new path to two holders that nothing triggers today).** `proc_start` pins `LC_ALL=C` but not the time zone. The `lstart` text follows `TZ`: the gate read default `Sun Nov 29 20:38:26 2026` and `TZ=UTC` `Sun Nov 29 09:38:26 2026` for one pid. The holder writes `pstart=` in its own zone; a head compares in its own.
  - When the zones differ, `holder_dead` calls a LIVE holder a reused pid, and its slot is moved aside and taken: G3, both directions, two holders at once, with `slots-jest` absent. The live 52713e55 copy cannot do this (control: no overlap).
  - Exposure today: 0. No running process lists `TZ` in its environment, against 39 that list `LANG`. 0 of 32 NexusAI seat kits of 20-29 Nov set `TZ=` around a lock call (the one hit is a `node` call). The cockpit and `brief_seat.sh` have 0.
  - The same mismatch already affects `ticket_alive` on queue tickets: a live waiter's ticket is moved aside and the waiter re-files it. That is pre-existing and milder.
  - **Remedy (the coordinator's):** `TZ=UTC0` inside `proc_start`. It changes the ticket text too, so install only at an idle base (the kit already requires that), with its own gate. Until then, the FOR THE FLEET rule: no `TZ` around the lock (install-steps.md). FOR-RECORDS candidate 1.
- **m-1 (Minor).** NEXUSAI_TEST_TREE accepts a relative value, though the kit specifies an absolute folder.
  - A bare name (`new-a`) cannot be resolved by node `require`. The caller silently reads `unknown` and runs alone.
  - `./x` works, but `tree=` records the relative text.
  - Never unsafe (G1). Remedy: refuse with a line, or resolve the value, for a non-absolute path. Kits pass an absolute path (install-steps.md Step 8, and FOR THE FLEET). FOR-RECORDS candidate 2.
- **m-2 (Minor, cosmetic).** `install-b2251.sh` has FOUR red-path messages naming `.new-b2175` (lines 58, 59, 73, 77); STATUS says three. The operations are correct. Leave the script as it is (it is the real-run form) and read those messages as `.new-b2251`. Stated in install-steps.md Step 6.
- **I-1 (Info).** Q-4's gap is real and by design (G6). A caller that sets a bare `NEXUSAI_WORKTREE_SLOT` is trusted, whatever tree it runs.
- **I-2 (Info).** An old-copy holder under `slots-jest` ≥ 2 skips RD-1053 (G4, third shape). Step 9's two idle reads close it.
- **I-3 (Info).** RD-1053's test and the NEXUSAI_TEST_TREE lines also run for `docker` callers. They print a "runs only alone" line that means nothing for docker, which has one slot.
- **I-4 (Info).** The install log is truncated on every run (`: > "$OUT"`). Save the first attempt's lines before a HOLD 3 re-run (install-steps.md Step 6).
- **I-5 (Info).** arms8's 14b could not run in this gate's scratch: the read-only `b702/subst.py` refuses `/Volumes/` paths. Its subject is unchanged (cmp of the base line; lines outside the diff). N190's run is green (RELAYED).

## Files
- `install-steps.md`: Steps 6-11 for ANSWER-1, with CANDSHA `c219425e...` gated, the rollback line, and the gate's additions.
- `FOR-RECORDS.md`: the ticket comments and candidates.
- `gate-run.txt`: a pointer to the evidence.
- Scratch `g2255/`:
  - `logs/` (the whole-set, red-first, mutant and garms logs, the diffs, the live-base reads);
  - `h/` (the harness copies with their `.orig` beside them, `garms-frozen.sh`);
  - `a/` (the bases and trees).
