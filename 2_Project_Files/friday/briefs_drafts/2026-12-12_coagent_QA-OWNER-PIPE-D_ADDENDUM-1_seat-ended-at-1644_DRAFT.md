From Friday (laptop coordinator), 2026-12-12, sent <HH:MM> AEDT. ADDENDUM-1 to the check brief 2026-12-12_coagent_QA-OWNER-PIPE-D_check_brief.md. For a NEW seat, QA-OWNER-PIPE-D, on Opus, with no memory, that goes on with the check an earlier seat of the same name began today. READ THIS WHOLE, then the brief whole (foot first if the brief says so), then your STATUS whole.

The brief binds you as written except where this file says "replaced". Line numbers "L" are the brief's.

## 1. The fact (the coordinator's reads; confirm each by your own)
- The terminal session that held every seat on this Mac ended between 16:43:39 and 16:44:36 AEDT today; the earlier QA-OWNER-PIPE-D seat's Claude process ended with it. How it ended is not established. Nothing you did caused it.
- One full process listing at 16:48 showed no `cargo` and no `rustc` process. Re-read by the coordinator at 16:53:24: still none. Three helper scripts of other check seats survived as orphans; **none is yours**: at 16:56 `/bin/ps -axo pid=,command= | /usr/bin/grep -F '/private/tmp/qop/'` listed nothing but the coordinator's own shell and grep.
- **STATUS** (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_OWNER_PIPE_D.md`, 158 lines at 16:55). Its last line, 158, `IN PROGRESS: waiting for the slot for [M y0 named targets], loads 2.74 / 8.66 at 16:39:16`, was written by the seat's own runner `Q/bin/hv2.sh` (its `say` line for a wait) while the seat lived; the last line the seat wrote by hand is line 156, `IN PROGRESS: (M) queued; (W) table being written` (no time on it; it stands between hv2.sh lines of 16:29:15 and 16:34:15). No line was written after the seat ended: you have no orphan.
- **Scratch folder:** `Q` = `/private/tmp/qop`. Logs sit directly in `Q` (not in a `logs` folder). **No run was in progress at 16:44:** `Q/bin/queue_m.sh` was waiting in hv2.sh for the slot before mutant **y0 (AB-0)**; by its own sleeps (280 s, then 20 s) its next pair of load reads would have ended about 16:44:16. `Q/m_y0.log` and the target `Q/ty0` do not exist. Every log the seat started closes by its own form (below): `blind_build_h.log`, `suite.log`, `base_list_run.log`, `probe_h.log`, `stall10.log`, `stall_inline.log`, each with STATUS's matching `end ..., rc ...` line (lines 15, 134, 136, 140, 142, 144).
- The trees `Q/y0` to `Q/y6` were made 15:42 with their edits (STATUS 120-128; `Q/trees.log`) and never built; `Q/y-inline` was built into `Q/ty-inline`; `Q/db`, `Q/dh`, `Q/pl1`, `Q/pl2` made 15:44, not built; `Q/out` empty.
- **Verdict file** `gate_OWNER_PIPE_D_verdict.md`: 1 line, 12 bytes, `IN PROGRESS`. Evidence folder `gate_owner_pipe_d_tests/`: empty. Both under `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`.
- At 16:57:11 to 16:57:13 `ls-remote origin` printed `owner-pipe-d` = `8d69cc56b508396fa2e39b3051f38b84a50726ca` (H) and `main` = `7034b233cfd781eec5802c97550e67fd95d0bacb` (the earlier seat's M).
- NOT read by the coordinator: the body of any log but its last three lines; `Q/w_table.md`, `Q/names.log` beyond their last line, `Q/merge_read.py`'s output (none found); `Q/tools/tmp` (a folder beside `Q/tl`, made 15:40; what made it); `Q/tl/tmp`'s run folders.

## 2. The blind rule, kept
| STATUS shows | you |
|---|---|
| blind list AND first opening, each timed | read the AFTER-BLIND after this file, the brief and STATUS. |
| the blind list timed, the opening not | having read the earlier blind list in STATUS, write the opening time by `date`, then open it. |
| no blind list | make your own blind list first, exactly as L39-48 say, before opening the AFTER-BLIND or reading any STATUS section that quotes it. |

**By the coordinator's read, row 1 holds:** STATUS line 75 `BLIND LIST complete: Sat 12 Dec 2026 15:37:43 AEDT`, line 76 `AFTER-BLIND first opened: Sat 12 Dec 2026 15:37:43 AEDT`. Confirm it.

## 3. What is replaced in the brief, for you (nothing else is)
- **Section 0 items 1 and 2 and the folder set-up are DONE, not repeated:** L6 ("if it exists when you start: `STOP Q1`"), L26 and L27 (verdict, evidence folder, STATUS "present when you start"), L32 (the `^qop` count, `mkdir /private/tmp/qop`, `Q/home`, `Q/tmpd`, `Q/tl`), L56's two `ln -s` lines, and L132's row "verdict file, evidence folder, STATUS or `Q` already present → `STOP Q1`": replaced by step A. TP (L33) stands done in STATUS line 12 and `Q/tp2.log`; not repeated.
- **L57 trees:** `Q/h0`, `Q/h`, `Q/c`, `Q/b`, `Q/dh`, `Q/db`, `Q/pl1`, `Q/pl2`, `Q/pr`, `Q/y0`-`Q/y6`, `Q/y-inline` exist; they are not made again unless step B finds one unproven; a re-made tree goes into a NEW folder (old name plus `b`, e.g. `Q/y0b`) with its own new empty target (L59: never reused across trees).
- **L108 "(empty at start: show it)"** for `Q/tdb`, `Q/tdh`: they do not exist yet; it stands.
- **L121 (G) step 3's clone into `Q/g` and `archive HEAD` into `Q/mg`:** neither exists (16:55); it stands. If either exists when you reach it, it was not made by a recorded step: make yours in `Q/g2` / `Q/mg2` and say so.
- **The earlier seat's runners** (`Q/bin/hv.sh`, `hv2.sh`, `job.sh`, `queue_m.sh`, `queue_fr.sh`) are its programs, not the brief; you may run them again after reading them (hv2.sh starts `tick.sh` as its L282 loop and stops it by pid).
- **The other three checks and the build lane APP-LOCK ended at the same moment and are being launched again; expect waits under the slot rule** (L64). The brief has no "parallel seats" section; this line is added.
- **Network:** the earlier seat used one of L279's two `ls-remote` reads (15:33:44); step A1 is a read this addendum orders; (G) step 1 is still run as L119 says.

## 4. What you do, in order
**A. State on arrival** (each read quoted in STATUS, start and end by `date` in the same command, L64):
1. `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' ls-remote origin refs/heads/owner-pipe-d refs/heads/main` prints H and `7034b233cfd781eec5802c97550e67fd95d0bacb`.
2. `ls -la /private/tmp/qop /private/tmp/qop/tl /private/tmp/qop/bin /private/tmp/qop/tools/tmp` (say what made `Q/tools/tmp`, if you can tell; it is not a STOP).
3. `/bin/ps -axo pid=,command= | /usr/bin/grep -F '/private/tmp/qop/'` (the grep line and its shell excepted). Each pid it names that is the earlier seat's (a daemon, relay or runner a run left; none expected): `/bin/kill -TERM` with that pid's number (never by name; never a pattern without `/private/tmp/qop/`; never another seat's), then list again; quote both. Also `ls -la ~/.coagent-red` (L60).
**B. Every scratch tree is suspect.** Before any further run: make a fresh archive of H into a new empty `Q/h0c` and run `diff -r --no-dereference /private/tmp/qop/h0 /private/tmp/qop/h0c` (silent); a fresh archive of B into `Q/b0c` against `Q/b` (silent). Then L57's comparison of every tree you use again against `Q/h0`: `Q/h`, `Q/c`, `Q/y-inline` silent; `Q/y0`-`Q/y6`, `Q/pl1`, `Q/pl2`, `Q/pr`, `Q/dh` exactly the hunk or file STATUS 120-131 and `Q/trees.log` name. Say for each which you did. One that differs otherwise is re-made (section 3). **The mutant in hand at 16:44 was y0 (AB-0), queued and not begun.**
**C. Sort every run by its log** (table in STATUS: step, log, WHOLE / CUT / ABSENT, its exit line). The brief's log form: L64 "Write each heavy run's start and end time by `date` in the same command as the run, in STATUS"; the suite form L90-97 ends `echo "STEP list exit $?"; date`. So WHOLE = the log's last line is the `STEP ... exit` line of its last step (or that and a `date` line, as `suite.log`) AND STATUS holds that run's `end ..., rc ...` line. WHOLE stands, is not repeated, its result read from the LOG, never from STATUS alone. CUT = VOID: run again from its start under L64, into `(old name)-r2.log`; no name holds merge, push, start, deploy, continue, resume, archive, begin or proceed. A CUT build reuses its target; if the re-run fails naming a corrupt or locked file under it, one more run into a new empty target (old name plus `c`), used from then on. ABSENT is done as the brief says. By the coordinator's read: nothing is CUT.
**D. Go on** from the first step not WHOLE, in L69's order: (M) y0 to y6 on the named targets, each survivor's whole-suite run and probe; (F); (R) by hand then WHOLE; (G) steps 1-3 (no (G) run is recorded); (W) and (N) as tables in STATUS (`Q/w_table.md` and `Q/names.log` exist, no result is in STATUS: read them; a result with no log to show is run again). Results the earlier seat recorded from WHOLE logs ((S), (P), (L), (D), (E)) count.
**E. The verdict file:** keep it, append; by L273 line 1 stays `IN PROGRESS` until the VERDICT line is written last; the lines under it say two seats made the check and that the second took over at (M) y0.

## 5. Outcomes (one sentence each)
| read | outcome | what you do |
|---|---|---|
| A1 | both SHAs as named | Go on. |
| A1 | another SHA, or a line missing | Write the lines and `STOP Q10: origin is not as the check was issued`, changing nothing. |
| A2 | `Q` or a folder of section 1 missing | Write the listing and `STOP Q10`, changing nothing. |
| A3 | no pid, or each gone after its `TERM` | Quote the listings and go on. |
| A3 | a pid still listed after `TERM` | Quote both listings and go on; L61's `-KILL` after 15 s applies; the verdict says so. |
| A3 | `~/.coagent-red` exists | `STOP Q8` as L60 says, touched by nothing. |
| B | a tree as named | Go on in it. |
| B | a tree that differs from its archive or `Q/h0` otherwise | Re-make it (section 3), say so, go on. |
| B | `Q/h0` itself differs from `Q/h0c` | Use `Q/h0c` as the reference from then on, say so, go on. |
| C | WHOLE | Read its result from the log; do not repeat it. |
| C | CUT | Re-run it under L64 into its `-r2` log. |
| C | the re-run fails naming a file under the old target | One run into the new empty target; the brief's own row applies after. |
| C | ABSENT | Do it as the brief says. |

`STOP Q10` is this addendum's one new label (counted 0 in the brief and in STATUS at 16:56; controls: `STOP Q1` 19 in the brief, `IN PROGRESS` 24 in STATUS). `STOP Q9` is NOT free: L276 names the lane's `STOP Q1` … `STOP Q9`. Every other label is L276's.

## 6. STATUS
Append under `## ADDENDUM-1 (the seat ended at 16:44; a new seat goes on)`: one sentence that you are a new seat under ADDENDUM-1, then A's lines, B's proofs and C's table. The last line keeps L27's forms: `IN PROGRESS: ` + what you do, `STOP Q(n)` (or `STOP Q-DISK`), or `VERDICT WRITTEN: ` + the verdict's first line.

## 7. Nothing new is granted
No push, no fetch, no install, no model run; nothing written outside `Q`, STATUS, the verdict file and its evidence folder. L275-283 stand whole.
