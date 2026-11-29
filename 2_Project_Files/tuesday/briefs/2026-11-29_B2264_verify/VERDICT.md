GATE B2264: GO WITH FINDINGS @ candidate 46ee88418749 over live 52713e553457

Gate G1 (Opus), **round 2 of 2**, on kit B2251's candidate r2 (seat N190), before its install. The gate was read-only toward NexusAI: no install, no live-lock acquisition, no `slots-jest` write, no `install-b2251.sh` run, no `cd`, nothing deleted (moves to `g2264/_quarantine/` only), no Jira, GitHub or mail. Writes: this folder and scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s342/g2264/`. Clocks are from `date`. The gate started at 21:58:56 and closed at 22:27:32 AEDT, Sun 29 Nov 2026.

**No Blocker. No Major. One Minor new in r2. Two Minors from round 1 not discharged, both by Tuesday's decision (named limits). Seven Info.**
- **Round-1 M-1 is DISCHARGED.** S17 is red on `c219425e` and green on r2, in both directions. N7 kills S17. A new arm, GT, shows the same fix for waiters' tickets.
- **The candidate: GO to install** by kit B2251 Steps 6-11, as this folder's `install-steps.md` names them, once N192 and N193 have finished their live-lock runs.
- **The install-moment limit holds as Tuesday named it, with one correction.** The script's idle reads do not see a caller that has not filed its ticket yet. The real window is about 0.15 s, not "about one second", and in it the only possible harm is to FIFO order (I-1).

## Lane, re-measured (`shasum -a 256` at 21:58:56, and again at 22:27:32 at the close: unmoved)
- **Candidate r2** `.tools/b2251/lock/nexusai-lock.sh.candidate`: `46ee88418749597e339d76fdb231fd2c22b2788580dcf0d41c33f5b01280f9b3`. It equals the commission's CANDSHA and the last line of the STATUS file.
- **Live lock** `session-tools/nexusai-lock.sh`: `52713e55345726abc769c4601cc52daf5b5496eab96b346ebacaada300356260`.
- **`install-b2251.sh`**: `b4ece7a1...0c13`, unchanged since round 1.
- **The seat's frozen round-1 copy** `lock/cand-c219425e.sh`: `c219425e14cd...`, which is gate B2255's CANDSHA.
- **Live base, before** (22:04:09, `logs/livebase-before.txt`):
  - holder `b2256-linux-update` pid 51741 (another seat's);
  - 0 tickets in each queue;
  - `released/` 5600;
  - `slots-jest` absent.
- **Live base, after** (22:27:32, `logs/livebase-after.txt`):
  - holder `g2265-extra` pid 19246, `cwd=/Volumes/Datasec_DEV/TUESDAY`, `wslot=11`. That is another Tuesday reader's lane (`fleet/state/s342/g2265/lane-extra.sh`), not this gate's: `pgrep -f g2264` counted 0;
  - 1 jest ticket, `b2256-verify-plain`;
  - `released/` 5604;
  - `slots-jest` absent;
  - 0 `b2251` names in `session-tools/`;
  - 0 B2251 ANSWER files in NexusAI's Briefs folder.
- **Inputs read whole:** ANSWER-1 and ANSWER-2, plus the STATUS file (526 lines). Its round-2 sections, NAMED LIMITS, census and Corrections were read whole; earlier sections were read where they bear on r2. Also read: gate B2255's commission, VERDICT.md, install-steps.md and gate-run.txt.

## 1. The diffs
- **r2 against `c219425e`** (`logs/r2-vs-c219.diff`): exactly ONE changed line, number 274.
  `LC_ALL=C ps -o lstart= ...` became `TZ=UTC0 LC_ALL=C ps -o lstart= ...`. Nothing else differs.
- **r2 against the live lock** (`logs/r2-vs-live.diff`): 111 lines.
  - `cmp` says it is byte-equal to the seat's `lock/logs/candidate-r2-vs-live.diff`.
  - It is round 1's 108 lines plus this hunk. `proc_start` is a line the live file already had, so the hunk shows against live too.
  - Gate B2255's reading of the other 108 lines stands: no byte of them moved.
- **The mutants** come from the gate's own run of `mk-mutants2251.py` over its copy of r2. All seven are byte-equal (`cmp`) to the seat's `lock/mut-r2/N1-N7.sh`. N7's sha256 prefix is `c219425e14cdc370`: removing the token again gives back exactly the round-1 candidate.

## 2. M-1 discharged? The re-runs (scratch base `g2264/a/g4!base/`; never the live base)
- **The harness.** These are the gate's copies of the seat's r2 harness, under `g2264/h/`.
  - The only edits are the scratch-root guard in four scripts and `LK` in `slots-arms2251.sh` (diffs: `h/arms/*.patch.diff`).
  - The trees were planted by the seat's `mk-trees2251.sh`: old-a 18, old-b 17, new-a 1, new-b 8, new-c 5, new-d4 5.
  - A first root, `r64!base`, gave a layout the arms refuse (`TREE SLOT LAYOUT WRONG`: new-c 16, new-d4 18). That run was stopped and moved to `_quarantine/`. The root `g4!base` was picked by computing `worktreeSlot()`'s sha256 mod 19 beforehand. The formula reproduced the measured r64 layout exactly.
  - Node v24.22.2. `TZ` and the `NEXUSAI_*` variables were unset.
- **S17** (holder and head in different TZ, both directions, plus the reused-pid control):

| script | S17 | detail |
|---|---|---|
| `c219425e` | **FAIL** | in each direction: `W-took-over-live-holder`, `stale-record`, `H-lock-moved`, `reused-lines=1`; the controls `reused-taken` |
| live 52713e55 | FAIL, on its control only | both directions waited; `c-*:not-acquired-in-5s`: the live lock cannot detect a reused pid, as expected |
| **r2** | **PASS** | `H.TZ=UTC0,W.TZ=America/New_York:waited H.TZ=America/New_York,W.TZ=UTC0:waited control-America/New_York:reused-taken control-UTC0:reused-taken` |

- **The whole set on r2** (22:08:29-22:20:42; `logs/runarms-GCANDR2.out`). The sha256 was 46ee8841 both before and after.
  - **fifo: 14 ARM lines, 14 PASS.** These are the 7 arms, each printed twice.
  - **slots: `SUMMARY: 17 PASS, 0 FAIL`** (S1-S6, S7', S8-S17).
  - **arms8: `SUMMARY: 8 PASS, 2 FAIL`, `REAL-BASE-AND-VOLUMES-UNCHANGED PASS`.**
    - **ARM I `order=[H W3 W1 W2 W4]`** is the named mixed-run limit. It is the same order N190 printed.
    - **ARM 14b `subst A: refused: new path must be under /private/tmp/`** is the read-only `b702/subst.py` refusing a `/Volumes/` scratch path. This is round 1's I-5, unchanged, and not a lock result: the default-base line is byte-equal to the live file's.
- **Red-first on the live copy** (S7', S11-S15): **`SUMMARY: 0 PASS, 6 FAIL`.**
- **Mutants N1-N7: 7 of 7 turned their arm FAIL:** N1 S11, N2 S12, N3 S12, N4 S13, N5 S14, N6 S15, N7 S17. N7's line is the `c219425e` S17 failure verbatim.
- **The gate's own arm, GT: waiters' tickets** (`h/garm-gt.sh`, `logs/garm-gt.log`).
  - **The shape.** H holds for 8 s with `TZ` unset. Three waiters then queue 1 s apart: W1 with `TZ=America/New_York`, W2 with `TZ=Asia/Tokyo`, W3 with `TZ=UTC0`.

    | script | order | `is dead` lines / ticket-dead records | stale takeovers | holders at once |
    |---|---|---|---|---|
    | **r2** | **H W1 W2 W3** | **0 / 0** | 0 | 1 (each acquired after the previous release) |
    | c219425e | H W1 W2 W3 | 0 / 0 | **2** (`pid was reused` 2) | **4**: H, W1, W2 and W3 all acquired before H released |
    | live 52713e55 | H W2 W3 W1 | **21 / 21**, `vanished` 20 | 0 | 1 |

  - So r2 also fixes the milder, pre-existing ticket form of the bug, which gate B2255 named under M-1: a waiter in another zone reads live tickets as dead and FIFO order is lost.
  - The owner `pstart=` lines on r2 are UTC text, for example `Sun Nov 29 11:26:42 2026` at 22:26 AEDT.

**M-1: DISCHARGED.**

## 3. The install moment, adversarially
**`install-b2251.sh`, read whole again (84 lines; not run).**
- `idle()` counts, in the live base:
  - lock directories of both kinds, including slot directories (`nexusai-jest.lock*`, `nexusai-docker.lock*`);
  - `^[0-9]` names in both queues. These are the FIFO tickets; `.tmp-` files are excluded, and they exist only for microseconds.

  The check runs twice, 10 s apart. The script then makes its sha checks, the pre-copy and `.new`, then ONE `mv -f`. **It reads no processes.**

**Do the two idle reads exclude every live old-copy holder and waiter?**
- **Holders: yes.** A holder is a lock directory from its `mkdir` onward.
- **Waiters with a ticket: yes.**
- **Not seen: a 52713e55 caller that has started but not yet filed its ticket.** Before its first ticket it computes its worktree slot (a `node` call), and with `--replace` or merge-first it also reads the queue.
- **The timings** (`h/prelude.py`, scratch base, cwd a tree with a helper, 5 runs each; `h/install-sim.sh`):

  | measured | result |
  |---|---|
  | spawn to first ticket, 52713e55 | 43.1, 40.6, 39.7, 43.9, 43.1 ms |
  | spawn to first ticket, r2 | 43.8, 45.5, 46.6, 46.1, 58.1 ms |
  | idle read 2 done to the `mv`, scratch copy of the script with only `ST`/`B` moved and two clock lines added | **109.3 ms** (`T_IDLE2_DONE` to `T_MV_BEFORE`) |

  The scratch run printed `INSTALLED OK`, and its read-back was green.
- **So the window is about 0.15 s per install:** a caller that starts less than about 45 ms before idle read 2, or in the 109 ms after it. STATUS says "about one second", which overstates it.
- REFUSE 4 (c) of the kit (`pgrep -f 'nexusai-lock\.sh|...'`), run just before the script, is the only process check on the path. install-steps.md Step 6 asks for it immediately before the script.

**What the residue can do.** ARM I mixed with the REAL old copy: the seat ran it with cf01bafb, and the gate re-ran it with `live-52713e55.sh` as OLD, 3 runs.
- Orders: `[H W3 W2 W1 W4]`, `[H W3 W4 W1 W2]`, `[H W3 W2 W1 W4]`.
- Each run: every rc 0, 5 `lock acquired` lines (each party once), 28 `is dead` lines, 28 `vanished` lines, **0 `stale` records**.
- By reading, 52713e55 tests a holder by `kill -0` only (lines 181 and 450), and r2 tests a pstart-less old owner by `kill -0` alone. With `slots-jest` absent there is one `mkdir` directory, so **no two holders are possible; FIFO order is the only casualty.**
- ARM I all-new (OLD = SUT = r2), 3 runs: **`order=[H W1 W2 W3 W4]` 3 of 3**, 0 timeouts, `REAL-BASE-AND-VOLUMES-UNCHANGED PASS`.
- Before `slots-jest` is written, Step 9's REFUSE 4, twice and with its `pgrep`, proves that no 52713e55 process survived. That matters because an old copy ignores RD-1053 under several slots (gate B2255's G4).

**The rollback (HOLD 4) is the same moment in reverse:** 52713e55 then reads r2's UTC tickets. HOLD 4 already requires two idle reads and no live holder.

**The census, and what it could miss.**
- **The seat's instrument (`raw/census.py`):**
  - It prefilters with `grep -l nexusai-lock`, over script-extension and `u+x` files only: 2539 files, of which 0 are `.md`/`.txt`/`.log`/`.out`.
  - It classifies a file LIVE (1364, the positive control) or OTHER (108).
  - **1067 files fall in neither column and are not reported.** That is any invocation shape it does not parse, for example a direct exec through a variable (`"$LK" jest`).
  - Its token needs the name `nexusai-lock.sh`, so a copy run under another name (`current-lock.sh`, `cand.sh`, `live-52713e55.sh`) is invisible to it. Its process check, at 21:56:46, matched on the same name.
  - It does not reach commands an agent types from a kit, because kits live in Tuesday's briefs folder, outside the project.
- **The gate's checks of those shapes:**
  - **Open-file census (22:02:32, `logs/proc-census.txt`).** For every `bash`/`sh`/`zsh`/`dash` process (`lsof -F pn`, 34 processes, 20 regular files read), each open file was searched for a `ticket_alive()` definition. Exactly one process has a lock copy open: pid 51741, the live path, sha `52713e553457`. That is the positive control, found by content and not by name. 0 other copies.
  - **Environment census (`ps -axwwE`, 1047 lines; values not printed; the raw file was moved unread to `_quarantine/`):**
    - 3 processes carry `NEXUSAI_LOCK_BASE`, all set to the live base;
    - **0 processes carry `TZ=`.**
  - No crontab (rc 1), 0 launchd jobs matching nexusai/datasec out of 547, 0 matching LaunchAgents, 0 `at` jobs.
  - The six live wrappers (`.tools/b2256/run-*.sh`, `.tools/b2257/run-*.sh`), read by the gate: each calls `bash '<...>/session-tools/nexusai-lock.sh' jest ...` with the base exported. The lane folders hold no `ticket_alive()`/`proc_start()` file outside clones and worktrees.
- **Answer.** Yes, there are caller shapes the census could miss: a renamed copy, a variable exec, a typed command, or a non-pane process. The gate checked them by content, file descriptor, environment and scheduler, and found none live now.
- **Any copy that takes part in the live base still shows in the idle reads,** as a ticket or a directory, outside the 0.15 s window above. So the census gap opens no hole beyond I-1. Its only job is to catch a lane that keeps calling a frozen copy after the install. The six live wrappers do not.

## 4. Readers of the ticket start text now in UTC
- **Instrument.** `grep -l -I -E 'pstart|lstart'` over `session-tools/`, pruning `node_modules`, `.git`, `_quarantine`, `locks*` and `logs`, files under 2 MB: **610 files** (`logs/st-readers.txt`).
  - **62** define `ticket_alive()` or `proc_start()`. These are lock copies and pre-copies, and harnesses (`nexusai-lock-fifo-arms.sh*`, `b706`, `b807`, `s87o`, `s96o` copies). None is the live path except `nexusai-lock.sh` itself (`logs/st-lockdefs.txt`).
  - Of the other 548, **400 are records** under `released/`, queue or lock folders inside harness scratch bases (data, not readers).
  - **148** are left (`logs/st-nonlock-code.txt`). They are `CLARIFICATIONS` snapshots, vendor CSS and JS, mails and plans: docs, plus exactly **one program**.
- **That one program is `b702/idle.py`.** It compares a ticket's `pstart=` with `ps` under `LC_ALL=C` and NO `TZ`. After the install it would read a live r2 waiter as dead.
  - Its base paths are under `/Volumes/Laptop-DEV`, which does not exist on this machine, so it reads nothing today.
  - 0 Tuesday briefs name it, and its process check (a) would still say BUSY. (I-3)
- **Outside `session-tools/`:**
  - The B2256 and B2257 lanes hold 0 `pstart`/`lstart` readers outside clones and docs.
  - Tuesday's own tools: `fleet/prerun/prerun_x8.py` reads `lstart` for its OWN slot files, not lock tickets. QA launchers read only the owner's `tag=`.
  - `since=` was already UTC (`date -u`).
- **The harnesses that plant tickets are affected** (I-2). Any harness that plants a "live" ticket or owner with local-time text fails its control against r2 by construction. N190 met this in arm 2c and made `fifo-arms2251.sh`.

## Findings
**New in r2**
- **m-3 (Minor, new).** Round 1's `install-steps.md` Step 7 told the seat to check the smoke's `pstart=` against `LC_ALL=C ps -o lstart=`. Under r2 that instrument prints local time (UTC+11) and differs by design, so the check would read a false red at the install, and a red there names the lock (HOLD 4 rollback). This folder's `install-steps.md` replaces it with `TZ=UTC0 LC_ALL=C ps -o lstart=`. **ANSWER-3 must cite this folder's install-steps, not B2255's.**
- **I-1 (Info, new).** The install-moment limit, measured.
  - The install script's idle reads read no processes.
  - A 52713e55 caller is invisible for about 40-45 ms before its first ticket, and the script takes 109 ms from idle read 2 to the `mv`: a window of about 0.15 s, not about 1 s.
  - Its only effect is FIFO order: in ARM I mixed with 52713e55, 3 of 3 runs had each party acquire once and 0 stale records.
  - Closed by REFUSE 4 (c) run just before the script, and by Step 9's REFUSE 4, twice, before `slots-jest`.
- **I-2 (Info, new).** Old test harnesses (`session-tools/nexusai-lock-fifo-arms.sh`, the b2175 and earlier `fifo-arms.sh`) plant local-time `pstart=`. Against the installed lock their live-ticket controls fail by construction. FOR THE FLEET line in install-steps.md.
- **I-3 (Info, new).** `session-tools/b702/idle.py` is a local-time `pstart=` reader. It is unused (0 briefs) and points at an absent volume. Retire it or pin it before any reuse.
- **I-4 (Info, new).** The census instrument's gaps:
  - a 1067-file neither-bucket that is not reported;
  - name-bound tokens and process match;
  - no reach into kits.

  The gate's content, file-descriptor and environment census found nothing live outside the live path. FOR-RECORDS candidate 3.
- **I-5 (Info, new).** GT (section 2):
  - r2 also fixes the pre-existing ticket churn between waiters in different zones (52713e55: 21 dead-ticket records, order lost);
  - `c219425e` admitted 4 holders at once in that shape.

  This confirms that installing round 1 under a "no `TZ`" rule would have been the weaker choice. Nothing on this machine sets `TZ` (0 processes).
- **I-6 (Info, new).** The default base on line 86 (`/Volumes/Laptop-DEV/...`) is absent here. A caller without `NEXUSAI_LOCK_BASE` exits 2 on `cannot write queue ticket` (the gate ran r2 so, with rc 2 and `mkdir: /Volumes/Laptop-DEV: Permission denied`). It locks nothing and runs nothing. It is unchanged by this kit, and every live wrapper exports the base.

**From round 1**
- **M-1: discharged** (section 2).
- **m-1 (Minor, round 1, not discharged: a named limit by ANSWER-1).** A relative `NEXUSAI_TEST_TREE` is accepted. It is never unsafe; it is silently lossy for a bare name. Kits pass the absolute path.
- **m-2 (Minor, round 1, not discharged: left by ANSWER-1).** Four `.new-b2175` red-path messages in `install-b2251.sh` (lines 58, 59, 73, 77). The operations use `$NEW`.
- **I-7 (Info, round 1 I-5, unchanged).** arms8 14b cannot run in a `/Volumes/` scratch: `b702/subst.py` refuses it. N190 ran it green under `/private/tmp` (RELAYED, both rounds).
- Round 1's I-1 (a bare `NEXUSAI_WORKTREE_SLOT` is trusted) is still by design. B2256's wrappers use it today (14, 2, 2), and 2 matches its verify tree's computed slot (gate's node read).

## For Tuesday
- **N192 and N193 at the close:** `B2256_STATUS.md` last line `WORKING: B2256 step 1`, and its `b2256-verify-plain` ticket was queued. `B2257_STATUS.md` reads `READY B2257: 741b24b4...`. The live lock was held by `g2265-extra` (another reader of yours). Step 6 waits under HOLD 3 until the base is idle and N192 has finished.
- The kit's hard stop is the ANSWER's clock plus 2 h, and never past 03:00 AEDT on 11-30.

## Files
- `install-steps.md`: Steps 6-11 for ANSWER-3, with CANDSHA `46ee8841...`, the idle reads, the rollback line, the N192/N193 condition, and the corrected Step 7 instrument.
- `FOR-RECORDS.md`.
- `gate-run.txt`: the evidence lines.
- Scratch `g2264/`:
  - `logs/` (chain, whole set, red-first, mutants, ARM I runs, GT, census, readers, live-base reads, diffs);
  - `h/` (harness copies with `.orig` beside them, `prelude.py`, `install-sim.sh` and its diff, `garm-gt.sh`);
  - `a/` (bases and trees);
  - `_quarantine/` (the stopped first run, and the unread `ps -E` capture).
