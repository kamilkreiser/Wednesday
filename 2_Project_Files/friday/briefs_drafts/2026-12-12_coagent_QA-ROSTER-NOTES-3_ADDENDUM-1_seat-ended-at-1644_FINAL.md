From Friday (laptop coordinator), 2026-12-12, sent <HH:MM> AEDT. ADDENDUM-1 to the check brief 2026-12-12_coagent_QA-ROSTER-NOTES-3_check_brief.md. For a NEW seat, QA-ROSTER-NOTES-3, on Opus, with no memory, that goes on with the check an earlier seat of the same name began today. READ THIS WHOLE, then the brief whole (foot first if the brief says so), then your STATUS whole (section 2 says when to stop reading it early).

The brief binds you as written except where this file says "replaced". Line numbers "L" are the brief's. This file is issued as `2026-12-12_coagent_QA-ROSTER-NOTES-3_ADDENDUM-1_seat-ended-at-1644.md` (the pattern of L12 and L237). Files beside it whose names hold `_DRAFT`, `_FINAL` or `_second-reader_findings` are working copies of the coordinator's, not instructions: you never open them (L48's "never, at any time" covers them).

## 1. The fact (the coordinator's reads; confirm each by your own)
- The terminal session that held every seat on this Mac ended between 16:43:39 and 16:44:36 AEDT today; the earlier QA-ROSTER-NOTES-3 seat's Claude process ended with it. How it ended is not established. Nothing you did caused it. (The coordinator's read; not re-made by the second reader.)
- One full process listing at 16:48 showed no `cargo` and no `rustc` process under `/private/tmp/r3qa/`. Re-read at 17:03:54: none under `/private/tmp/r3qa/`; other seats' cargo runs (other folders under `/private/tmp`) are going again and are not yours.
- **Your orphan:** pid 83858, started Sat 12 Dec 15:18:53 2026, command exactly `zsh /private/tmp/r3qa/prog/beat.zsh` (STATUS line 165 "status loop pid 83858"; `Q/prog/beat.pid` holds 83858). It loops for ever: every 900 s it appends to your STATUS one line of the form `IN PROGRESS: (date) IN PROGRESS: check running; load { … }; last log (newest log): (its last line)`. Listed again at 17:03:54 under `/private/tmp/r3qa/`: it alone.
- **STATUS** (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_ROSTER_NOTES_3.md`, 277 lines at 17:04:06). **Which lines are the orphan's:** every line of the form above whose time is after 16:44:36 (line 276 at 16:48:53, line 277 at 17:03:53, and one more each 900 s, at 17:18:53, 17:33:53 and so on, until you stop it); none of them is a seat's, and each may stand between your own lines until A3 is done. The same loop wrote lines 193, 211, 241, 270 and 273 while the seat lived. Line 275, `… 16:39:32 AEDT WAIT R_162: load 3.23 then 8.14; … waiting 5 minutes`, was written by the seat's queue program (`Q/prog/slot.zsh`, form `WAIT (step): …`) while the seat lived. Every line from 164 on begins `IN PROGRESS: (date)` because the seat's `st` function (`Q/prog/env.zsh`) wrote them all; **the last line the seat wrote by its own command is line 250 (16:05:36), the FINDING of probe p13**; lines 251-275 are queue lines (SLOT, RAN, light run, WAIT, `IN PROGRESS: probe …`, `IN PROGRESS: (R) by hand row :161`) and beats.
- **Scratch folder:** `Q` = `/private/tmp/r3qa`. **No run was in progress at 16:44:** `Q/prog/queue2.zsh` was waiting under the slot rule before the by-hand row :162 (`R_162`); by its own sleeps (300 s, then 20 s) its next pair of reads would have ended about 16:44:52; there is no `Q/tr-162` and no `R_162.log`. Every cargo log closes in L69's form (32 files: `M_qm1`, `M_qm3`, `M_y2`, `M_x9`, `M_yl`, `M_a1`-`M_a3`, `M_o1`-`M_o3`, `P_p1`-`P_p7` and their `_build` logs, `S_fmt`, `S_clippy`, `S_suite`, `S_list`, `D.log`, `blind_build_n.log`, and `R_161.log` (exit=101, 16:17:42 to 16:17:51)). ABSENT: `R_162`-`R_164`, `red_whole`, `M_yp`, every `G_*` log; `Q/prog/queue3.zsh` ((G) and Y-P) waited for `QUEUE2 DONE` and never began.
- NOT in L69's form (no `exit=` and closing `date` lines): `N.log` (file time 15:17) and `W.log` (15:16), reported at STATUS 161-162 (15:18:32); `E6.log` ((E) point 6, 15:26, STATUS 186); `E_table.txt` (the data of the (E) run table at STATUS 116-136, 15:13); and the 19 `prep_*.log` (the seat's `mutate.py` form: a first and a last `date` line, no `exit=`; each holds the tree comparer's proof for one mutant or probe copy).
- **What STATUS reports but no log grades:** the (S) summary at line 181 (its list multiset), the (M) grades at line 218, the probe judgements at line 250 (A-I, A-J and A-K only; the probes of O-1, O-2 and O-3, `P_p5`-`P_p7`, are WHOLE logs no STATUS line judges), and the RED rule on `R_161.log` (line 268 is only its `exit=` line).
- **Verdict file** `gate_ROSTER_NOTES_3_verdict.md`: 1 line, 12 bytes, `IN PROGRESS`. Evidence folder `gate_roster_notes_3_tests/` holds `D`, `E`, `G` (empty), `M` (edit diffs and mutant logs, 15:58), `N`, `R` (empty), `S`, `W`. Both under `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`.
- At 17:06:46 to 17:06:49 `ls-remote origin` printed `roster-notes` = `8424e22b12a3de50cd2cb4b4cd54090385a6c95d` (N3), `main` = `7034b233cfd781eec5802c97550e67fd95d0bacb` (M2, the same as MI), `audit-notes` = `77bac8fe342578f5c97a4aa2c2ad16d639d9a031` (AN), as STATUS 13-15.
- `P_p1.log` (the probe at `N3`, exit=0, 15:58:26 to 15:58:29) holds probe p13's lines at its lines 231-236 (read by the second reader). NOT read by the coordinator: the body of any other log; the evidence folder's files; `Q/tl/tmp` (absent at 17:04).

## 2. The blind rule, kept
| STATUS shows | you |
|---|---|
| blind list AND first opening, each timed | read the AFTER-BLIND, `<a3>`, `<v2>` and `<ls>` from its ADDENDUM-3 heading (L59, L237) after this file, the brief and STATUS; the comparison lists and the run table L59 orders are written (STATUS 110-136) and are not written again. |
| the blind list timed, the opening not | having read the earlier blind list in STATUS, write the opening time by `date`, then open it. |
| no blind list | stop reading STATUS at once; make your own blind list first, exactly as L50-56 say, before opening the AFTER-BLIND or any file L48 forbids, or reading any more of STATUS. |

**By the coordinator's read, row 1 holds:** STATUS line 103 `2026-12-12 15:12:54 AEDT BLIND LIST complete.`, line 104 `2026-12-12 15:12:56 AEDT First opening of the AFTER-BLIND file.` Confirm it.

## 3. What is replaced in the brief, for you (nothing else is)
- **Section 0 is DONE (STATUS 7-45), not repeated:** L25 (verdict and evidence folder "either present when you start: `STOP Q1`"), L26 (STATUS "present when you start: append one line `STOP Q1` ... and do nothing more"), L27-32's fact reads (STATUS 12-32; L28's `ls-remote` is replaced by A1), L33 (the `^r3qa` count, `mkdir /private/tmp/r3qa`, `Q/home`, `Q/tmpd`, `Q/logs`, `Q/tl`) and L38-43's rows: replaced by step A. L24's disk read stands, first. L64's two `ln -s` lines are not run again; `ls -la /private/tmp/r3qa/tl` stands in step A.
- **L65 trees:** `Q/n`, `Q/c`, the mutant copies, `Q/yp` and `Q/p1`-`Q/p7` exist and are not made again unless step B finds one unproven; a re-made tree goes into a NEW folder (old name plus `b`, e.g. `Q/cb`) with its own new empty target (L70: never reused across trees). `Q/n3c` is a new tree of this addendum (step B), used for proofs only. `Q/ga`, `Q/gj`, `Q/gb`, `Q/gn`, `Q/gm`, `Q/gan`, `Q/mg` and `Q/sr` (L178, L183, L185: "new, empty", `git init`) do not exist yet: they stand.
- **The earlier seat's programs** (`Q/prog/env.zsh`, `slot.zsh`, `queue2.zsh`, `queue3.zsh`, `G.py`, `grade.py`, `trees.py`, `N.py`, `W.py`, `E.py`, `E6.py`) are its own, not the brief; read them before you run any again. Do not run `queue2.zsh` whole: its by-hand row :161 is WHOLE and is not repeated.
- **L72 and L236, for one process only:** you stop pid 83858 (`zsh /private/tmp/r3qa/prog/beat.zsh`, started 15:18:53), which you did not start, by its number, as A3 says; this adds that one process and nothing else.
- **L86's order, for Y-P only:** Y-P runs after (G), not before (R) (RULED 1 cuts it first).
- **The other three checks and the build lane APP-LOCK ended at the same moment and are being launched again; expect waits under the slot rule** (L75). The brief has no "parallel seats" section; this line is added.
- **Network (L235):** the earlier seat used one of L235's two `ls-remote` reads (15:10:09). Step A1 is one read of refs only, and this addendum allows this one read more; (G) step 1 is still run as L177 says. Nothing else on the network.

## 4. What you do, in order
**A. State on arrival** (L24's `df` first; log `Q/logs/arrival.log` in L69's form; each read quoted in STATUS):
1. `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' ls-remote origin refs/heads/roster-notes refs/heads/main refs/heads/audit-notes` prints N3 for `roster-notes`; `main` and `audit-notes` are written as L44 writes them (L44: "whatever `main` and `audit-notes` read … (none of these is a STOP)"; L7: "a `main` other than `M` is not a STOP"); (G) step 1 reads them again.
2. `ls -la /private/tmp/r3qa /private/tmp/r3qa/tl /private/tmp/r3qa/logs /private/tmp/r3qa/prog`, and `ls -d /private/tmp/rn3-bfbcfe` (`<lsw3>`).
3. `/bin/ps -axo pid=,lstart=,command= | /usr/bin/grep -F '/private/tmp/r3qa/'` (the grep line and its shell excepted). If it lists pid 83858 with start `Sat 12 Dec 15:18:53 2026` and command `zsh /private/tmp/r3qa/prog/beat.zsh`: `/bin/kill -TERM 83858` (by its number; never by name; never a pattern), list again after 15 s, and if it is still listed `/bin/kill -KILL 83858`; quote each listing. Any other line the listing shows is written in STATUS and touched by nothing.
**B. Every scratch tree is suspect.** Make a fresh archive of N3 into a new empty `Q/n3c` (L65's form) and lay each tree below against it with L65's tree comparer (its planted control first; each run's output quoted, with the number of links compared, 3 expected):
- `Q/n` and `Q/c`: 0 paths (`Q/n` holds no edit; its red builds set a variable, never a file; the red script has not run in `Q/c`).
- `Q/yp`: exactly `crates/coagent-roster/src/proposal.rs` (the Y-P edit `Q/logs/prep_yp.log` names).
- `Q/qm1`, `Q/qm3`, `Q/y2`, `Q/x9`, `Q/yl`, `Q/a1`-`Q/a3`, `Q/o1`-`Q/o3`: each exactly the one file its own `prep_` log names.
- `Q/p1`: exactly `crates/coagent-roster/tests/qa_rn3_probe.rs`; `Q/p2`-`Q/p7`: exactly that file and the one file of the mutant its `prep_p` log names (p2 a1, p3 a2, p4 a3, p5 o1, p6 o2, p7 o3), and `qa_rn3_probe.rs` byte-equal to `Q/prog/qa_rn3_probe.rs`.
These proofs stand in for the `prep_*.log` files. **No mutant was in hand at 16:44:** every (M) run but Y-P is WHOLE; the next step was the by-hand row :162 in `Q/n`.
**C. Sort every file of `Q/logs` by its form** (a table in STATUS: file, class, its `exit=` line; exactly one class each):
- **WHOLE** = a log whose last two non-empty lines are L69's `exit=` line and its closing `date '+%F %T %Z'` line (the 32 files of section 1): it stands, is not repeated, and its result is read from the LOG, never from STATUS alone.
- **CUT** = a log that holds L69's first `date` line and not its closing pair (none at 16:58): VOID; run again from its start into `(old name)-r2.log`; a CUT build reuses its target, and if the re-run fails naming a corrupt or locked file under it, one more run into a new empty target (old name plus `c`), used from then on.
- **PROGRAM STEP NOT IN L69's FORM** = `N.log`, `W.log`, `E6.log` and `E_table.txt`: VOID; run again from its start in L69's form into `N-r2.log`, `W-r2.log`, `E6-r2.log` and `E-r2.log` (each is Python over git read verbs and files, seconds, no cargo, no slot; `N.py` takes its needles on the command line, L199). If `<lsw3>` is gone (A2), `E6-r2` and `E-r2` cannot be made: say so, and the run table at STATUS 116-136 and `E6.log` stand as the earlier seat's reads, said so in the verdict.
- **PREP** = the 19 `prep_*.log`: not re-run; step B's proofs replace them.
- **ABSENT** = a step of section 1's ABSENT list: done as the brief says.
No file name you write or wait for holds merge, push, start, deploy, continue, resume, archive, begin or proceed.
**D. Judge what the earlier seat ran and did not judge, from the WHOLE logs (reading and your own programs, no cargo), before any new run:** the (S) results and the list multiset of L134 from `S_*.log` and `Q/list_n3.txt`; the (M) grades from `M_*.log`; each probe from `P_p1.log`-`P_p7.log`, including the probes of O-1, O-2 and O-3 (`P_p5`-`P_p7`), each graded by RULED 2; and the RED rule of L148 on `R_161.log`. A result unlike STATUS's: the log's counts, and STATUS's line is written beside it as a correction.
**E. The probe finding (RULED 2 row 1, a Major):** STATUS 250 says probe p13 at `N3` ACCEPTS a removed device's signing key offered in the Noise key's place at the starter's intake, the deputy's intake and propose, and REFUSES the reverse. You carry it into the verdict FROM `Q/logs/P_p1.log` (its lines 231-236 by the second reader's read), quoted, never from STATUS. If that log does not show it, run p1 again as a light run in `Q/p1` with `Q/tp1` (after step B proves `Q/p1`) into `P_p1-r2.log` and grade what that log shows.
**F. Go on** from the first step not WHOLE: (R) by hand :162, :163, :164 (each its own new empty `Q/tr-162` ... `Q/tr-164`), then (R) WHOLE in `Q/c`; (G) step 1 onward; Y-P last; the C re-runs (`N`, `W`, `E6`, `E`) while a heavy run is going.
**G. The verdict file:** keep it as it stands until the end; L239 replaces line 1 with the verdict line (L230), and the lines right under it (after the THIRD NO GO line, if that line is owed) say two seats made the check and that the second took over at the by-hand row :162.

## 5. Outcomes (one sentence each)
| read | outcome | what you do |
|---|---|---|
| A1 | `roster-notes` is N3 | Go on. |
| A1 | `roster-notes` another SHA or absent, or the command fails twice | Write the lines and `STOP Q13: origin is not as the check was issued`, changing nothing. |
| A2 | `Q`, `Q/tl` with its two links, `Q/logs` or `Q/prog` as section 1 names them | Go on. |
| A2 | one of them missing, or `Q/logs` without a file section 1 names | Write the listing and `STOP Q13`, changing nothing. |
| A3 | pid 83858 not listed | Quote the listing and go on. |
| A3 | pid 83858 listed as section 1 names it, gone after `TERM` or after `KILL` | Quote the listings and go on. |
| A3 | pid 83858 listed with another start time or command | Write it, touch it not, and go on. |
| A3 | pid 83858 still listed after `KILL` | Quote the listings, write it, and go on; the verdict says so. |
| A3 | any other process under `/private/tmp/r3qa/` | Write it, touch it not, and `STOP Q13: a process I did not start runs in Q`. |
| B | each tree as named | Go on in it. |
| B | a tree differs otherwise | Re-make it (section 3) and say so; every WHOLE log run in it is VOID and is run again in the new tree with its new empty target. |
| C | WHOLE | Read its result from the log; do not repeat it. |
| C | CUT | Re-run it into its `-r2` log (heavy ones under L75). |
| C | program step not in L69's form | Re-run it into its `-r2` log, then lay its result against STATUS's. |
| C | PREP | Nothing more; step B stands in for it. |
| C | the re-run of a CUT build fails naming a file under the old target | One run into the new empty target; the brief's own row applies after. |
| C | ABSENT | Do it as the brief says. |
| D | a log's result as STATUS reports it | Write it, from the log, as the check's result. |
| D | a log's result unlike STATUS's | The log's result stands; write STATUS's line beside it as a correction. |
| E | `P_p1.log` shows p13 as STATUS 250 says | Grade it by RULED 2 row 1 (a Major), with its BACKLOG entry and owner line (L250). |
| E | `P_p1.log` does not show it | Run p1 again as E says and grade what `P_p1-r2.log` shows by RULED 2. |

`STOP Q13` is this addendum's one new label (counted 0 in the brief, in STATUS and in the AFTER-BLIND at 17:06; controls: `STOP Q1` 13 in the brief, `IN PROGRESS` 116 in STATUS at 17:07, case ignored). `STOP Q12` is not free (L233 names the lane's `STOP Q1` … `STOP Q12`); `STOP Q3` and `STOP Q6` are named unused by L233.

## 6. STATUS
Append under `## ADDENDUM-1 (the seat ended at 16:44; a new seat goes on)`: one sentence that you are a new seat under ADDENDUM-1, then A's lines, B's proofs, C's table and D's judgements. The last line keeps L26's forms: `IN PROGRESS: ` + what you do, `STOP Q(n)` (or `STOP Q-DISK`), or `VERDICT WRITTEN: ` + the verdict's first line.

## 7. Nothing new is granted
No push, no fetch, no install, no model run; nothing written outside `Q`, STATUS, the verdict file and its evidence folder. L25's evidence forms (`.hex` for conflict markers and secret- or name-shaped text, the word list, `MANIFEST.sha256` last) and L232-239 stand whole, but for what section 3 replaces.
