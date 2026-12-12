From Friday (laptop coordinator), 2026-12-12, sent <HH:MM> AEDT. ADDENDUM-1 to the check brief 2026-12-12_coagent_QA-AUDIT-NOTES-2_check_brief.md. For a NEW seat, QA-AUDIT-NOTES-2, on Opus, with no memory, that goes on with the check an earlier seat of the same name began today. READ THIS WHOLE, then the brief whole (foot first if the brief says so), then your STATUS whole.

The brief binds you as written except where this file says "replaced". Line numbers "L" are the brief's.

## 1. The fact (the coordinator's reads; confirm each by your own)
- The terminal session that held every seat on this Mac ended between 16:43:39 and 16:44:36 AEDT today; the earlier QA-AUDIT-NOTES-2 seat's Claude process ended with it. How it ended is not established. Nothing you did caused it.
- One full process listing at 16:48 showed no `cargo` and no `rustc` process. Re-read by the coordinator at 16:53:24: still none.
- **Your orphan:** pid 49375, started 14:41:14, `bash /private/tmp/qn2/prog/loop.sh` (STATUS line 159 "status loop started, pid 49375 (14:41:14)"). Every 900 s it appends `IN PROGRESS: (time) load (loadavg); newest log (name): (its last STEP, test or result line)` to your STATUS; it stops only when `/private/tmp/qn2/stop_loop` exists or STATUS's last line begins `VERDICT WRITTEN`. Listed again at 17:01:03 under `/private/tmp/qn2/`: it alone.
- **STATUS** (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_AUDIT_NOTES_2.md`, 322 lines at 17:00). Line 322, `IN PROGRESS: 16:56:15 load { 1.57 2.03 2.84 }; newest log t_t_1.log: STEP run exit 101`, is the orphan's: loop.sh's form, after the seat ended (line 321, 16:41:15, is the same loop while the seat lived). Line 320, `- 16:39:50 slot before (T) T run 2: loads 8.14, 6.58: wait 5 minutes`, was written by the seat's slot program inside `Q/prog/batch_t.sh`. **The last lines the seat wrote by hand are 305-306 (about 16:35): "NO GO reason N2 CONFIRMED 16:35 (RULED 3 (e)): four survivors on the round's own added lines" and `IN PROGRESS: (T) timing batch`.**
- **Scratch folder:** `Q` = `/private/tmp/qn2` (logs directly in `Q`). **No run was in progress at 16:44:** `batch_t.sh` was waiting 5 minutes from 16:39:50 before (T) step 1's "T run 2" (`Q/t_t_2.log`, absent). Every one of the 27 run logs in `Q` ends with its closing `date` line after its `STEP ... exit` line (coordinator's read, 17:00): `suite.log`, `mut_*.log` (10), `whole_ys.log`, `whole_yc.log`, `rd_*.log` (9), `t_n_norun`, `t_t_norun`, `t_n_1` (exit 0), `t_t_1` (exit 101), `blind_build_n.log`. ABSENT: `t_t_2`, `t_n_2`, `t_n_3`, `t_t_3`, every `t_pt*`, `t_ptt*`, `t_yq*`, `r_hand.log`, `red.log`, and the folders `Q/tc`, `Q/thr`, `Q/redlogs`.
- **Verdict file** `gate_AUDIT_NOTES_2_verdict.md`: 1 line, 12 bytes, `IN PROGRESS`. Evidence folder `gate_audit_notes_2_tests/` holds `d`, `e`, `m`, `n`, `s`. Both under `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`.
- At 17:01:01 to 17:01:03 `ls-remote origin` printed `audit-notes` = `77bac8fe342578f5c97a4aa2c2ad16d639d9a031` (N) and `main` = `7034b233cfd781eec5802c97550e67fd95d0bacb`: **not `M`** (the earlier seat read `main` = M at 14:32:46; it moved at about 14:48:48). L29: not a STOP; you write it as `M2`; L292's second verdict line applies.
- NOT read by the coordinator: any log's body; `Q/batch_t.out` (empty); the evidence folder's files; `Q/tl/tmp`.

## 2. The blind rule, kept
| STATUS shows | you |
|---|---|
| blind list AND first opening, each timed | read the AFTER-BLIND after this file, the brief and STATUS. |
| the blind list timed, the opening not | having read the earlier blind list in STATUS, write the opening time by `date`, then open it. |
| no blind list | make your own blind list first, exactly as L39-48 say, before opening the AFTER-BLIND or reading any STATUS section that quotes it. |

**By the coordinator's read, row 1 holds:** STATUS line 96 `BLIND LIST complete: 2026-12-12 14:37:05 AEDT`, line 97 `AFTER-BLIND first opened: 2026-12-12 14:37:05 AEDT`. Confirm it.

## 3. What is replaced in the brief, for you (nothing else is)
- **Section 0 items 1 and 2 and the folder set-up are DONE, not repeated:** L6 ("if it exists when you start: `STOP Q1`"), L26 and L27 (verdict, evidence folder, STATUS "present when you start"), L32 (the `^qn2` count, `mkdir /private/tmp/qn2`, `Q/home`, `Q/tmpd`, `Q/tl`), L56's two `ln -s` lines, and L157's row "verdict file, evidence folder, STATUS or `Q` already present → `STOP Q1`": replaced by step A. TP (L33) stands done (STATUS 18-22, `Q/tp1.log`, `Q/tp2.log`).
- **L57 trees:** `Q/n`, `Q/c`, `Q/t`, `Q/rh`, `Q/rn`, `Q/pt`, `Q/ptt`, `Q/pl1` and the mutant copies exist and are not made again unless step B finds one unproven; a re-made tree goes into a NEW folder (old name plus `b`, e.g. `Q/tb2` for `Q/t`) with its own new empty target (L59: never reused across trees). `Q/tc`, `Q/thr` (L59) do not exist yet: they stand.
- **The earlier seat's programs** (`Q/prog/batch_t.sh`, `batch_r.sh`, `run1.sh`, `slot.sh`, `t1.sh`, `rhand.sh`) are its own, not the brief; read them before running any again. `batch_t.sh` run whole would repeat the WHOLE runs `t_n_norun`, `t_t_norun`, `t_n_1`, `t_t_1`: do not run it whole.
- **The other three checks and the build lane APP-LOCK ended at the same moment and are being launched again; expect waits under the slot rule** (L64). The brief has no "parallel seats" section; this line is added. **A timing run (L64) is never made beside another run of yours, and each run's two load reads go beside its figures:** the other seats' heavy runs raise the load; read it.
- **Network:** the earlier seat used one of L298's two `ls-remote` reads (14:32:46); step A1 is a read this addendum orders; (G) step 1 is still run as L144 says.

## 4. What you do, in order
**A. State on arrival** (each read quoted in STATUS, start and end by `date` in the same command, L64):
1. `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' ls-remote origin refs/heads/audit-notes refs/heads/main` prints N for `audit-notes`; `main` is written as `M2` (not a STOP).
2. `ls -la /private/tmp/qn2 /private/tmp/qn2/tl`.
3. `/bin/ps -axo pid=,command= | /usr/bin/grep -F '/private/tmp/qn2/'` (the grep line and its shell excepted). Each pid it names that is the earlier seat's (pid 49375 expected): `/bin/kill -TERM 49375` (by its number; never by name; never a pattern without `/private/tmp/qn2/`; never another seat's), then list again; quote both.
**B. Every scratch tree is suspect.** Before any further run in a tree: make fresh archives of N into a new empty `Q/n0c` and of T into `Q/t0c`; then L57's `diff -r --no-dereference` of `Q/n` and `Q/c` against `Q/n0c`, and of `Q/t` against `Q/t0c` (each: nothing but what L57 says `diff` prints for the committed links); `Q/pt` and `Q/ptt` each against its source archive (exactly the probe file and its stanza, `Q/prog/qn2_time.rs` and `qn2_time.stanza`, `cmp` equal in both); `Q/yq` against `Q/n0c` (exactly its one edit, `Q/diff_yq.txt`, and the harness). Say for each which you did. A tree that differs otherwise is re-made (section 3). **No mutant was in hand at 16:44:** the next run was (T) step 1's "T run 2" in `Q/t` (the round's tests on the pre-fix rule), target `Q/ttrl`.
**C. Sort every run by its log** (table in STATUS: step, log, WHOLE / CUT / ABSENT, its exit line). The brief's log form: L64 "Write each heavy run's start and end time by `date` in the same command as the run, in STATUS"; the (S) form L95-105 ends `echo "STEP list exit $?"; date`. So WHOLE = the log's last line is the closing `date` line, after the `STEP ... exit` line of its last step, AND STATUS holds that run's `end` line. WHOLE stands, is not repeated, its result read from the LOG, never from STATUS alone. CUT = VOID: run again from its start under L64, into `(old name)-r2.log`; no name holds merge, push, start, deploy, continue, resume, archive, begin or proceed. A CUT build reuses its target; if the re-run fails naming a corrupt or locked file under it, one more run into a new empty target (old name plus `c`), used from then on. ABSENT is done as the brief says. By the coordinator's read: nothing is CUT. **(T) step 1 is a series:** L117 orders three runs each "in the order N T T N N T" goes on from "T run 2"; the runs already WHOLE (`t_n_1`, `t_t_1`) count, each with its own load reads; graded by section 4a's (T-a) and (T-b) tables over all six.
**D. Go on** from the first step not WHOLE, in L69's order: (T) step 1 (T run 2, N run 2, N run 3, T run 3), step 2 (the probe at N and T), step 3 (Y-Q); then (R) the row by hand, then the script WHOLE; then (W) and (G); the whole-crate runs of Y-A and Y1 (and Y3) only if RULED 1 (L308) leaves time (the cut order names them). Results STATUS records from WHOLE logs count ((S), (D), (X), (N), (E), (M), (RD), the probes): read each from its log.
**E. The verdict file:** keep it, append; L302 replaces line 1 at the end (L292); line 2 is L292's sentence on `main`; the lines under it say two seats made the check and that the second took over at (T) step 1's "T run 2".

## 5. Outcomes (one sentence each)
| read | outcome | what you do |
|---|---|---|
| A1 | `audit-notes` is N | Go on. |
| A1 | `audit-notes` another SHA or absent | Write the lines and `STOP Q9: origin is not as the check was issued`, changing nothing. |
| A2 | `Q` or a folder of section 1 missing | Write the listing and `STOP Q9`, changing nothing. |
| A3 | no pid, or each gone after its `TERM` | Quote the listings and go on. |
| A3 | a pid still listed after `TERM` | Quote both listings and go on; L61's `-KILL` after 15 s applies; the verdict says so. |
| B | a tree as named | Go on in it. |
| B | a tree that differs from its archive otherwise | Re-make it (section 3), say so, go on. |
| C | WHOLE | Read its result from the log; do not repeat it. |
| C | CUT | Re-run it under L64 into its `-r2` log. |
| C | the re-run fails naming a file under the old target | One run into the new empty target; the brief's own row applies after. |
| C | ABSENT | Do it as the brief says. |

`STOP Q9` is this addendum's one new label (counted 0 in the brief, the AFTER-BLIND and STATUS at 17:00; controls: `STOP Q1` 18 in the brief, `IN PROGRESS` 18 in STATUS). L295 names the lane's `STOP Q1` … `STOP Q8`; every other label is L295's.

## 6. STATUS
Append under `## ADDENDUM-1 (the seat ended at 16:44; a new seat goes on)`: one sentence that you are a new seat under ADDENDUM-1, then A's lines, B's proofs and C's table. The last line keeps L27's forms: `IN PROGRESS: ` + what you do, `STOP Q(n)` (or `STOP Q-DISK`), or `VERDICT WRITTEN: ` + the verdict's first line.

## 7. Nothing new is granted
No push, no fetch, no install, no model run, no merge of any kind (L298); nothing written outside `Q`, STATUS, the verdict file and its evidence folder. L294-302 stand whole.
