From Friday (laptop coordinator), 2026-12-12, sent <HH:MM> AEDT. ADDENDUM-1 to the check brief 2026-12-12_coagent_QA-ROSTER-NOTES-3_check_brief.md. For a NEW seat, QA-ROSTER-NOTES-3, on Opus, with no memory, that goes on with the check an earlier seat of the same name began today. READ THIS WHOLE, then the brief whole (foot first if the brief says so), then your STATUS whole.

The brief binds you as written except where this file says "replaced". Line numbers "L" are the brief's.

## 1. The fact (the coordinator's reads; confirm each by your own)
- The terminal session that held every seat on this Mac ended between 16:43:39 and 16:44:36 AEDT today; the earlier QA-ROSTER-NOTES-3 seat's Claude process ended with it. How it ended is not established. Nothing you did caused it.
- One full process listing at 16:48 showed no `cargo` and no `rustc` process. Re-read by the coordinator at 16:53:24: still none.
- **Your orphan:** pid 83858, started 15:18:53, `zsh /private/tmp/r3qa/prog/beat.zsh` (STATUS line 165 "status loop pid 83858"; `Q/prog/beat.pid` holds 83858). It loops for ever: every 900 s it appends `IN PROGRESS: (date) IN PROGRESS: check running; load (loadavg); last log (newest log): (its last line)` to your STATUS. Listed again at 16:58:41 under `/private/tmp/r3qa/`: it alone.
- **STATUS** (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_ROSTER_NOTES_3.md`, 276 lines at 16:58). Line 276, `IN PROGRESS: 2026-12-12 16:48:53 AEDT IN PROGRESS: check running; ...`, is the orphan's: beat.zsh's form, after the seat ended. Line 275, `... 16:39:32 AEDT WAIT R_162: load 3.23 then 8.14; ... waiting 5 minutes`, was written by the seat's queue program (`Q/prog/slot.zsh`, form `WAIT (step): ...`) while the seat lived. **The last line the seat wrote by hand is line 250 (16:05:36), the FINDING of probe p13**; lines 251-275 are queue lines (SLOT, RAN, light run, WAIT) and beats.
- **Scratch folder:** `Q` = `/private/tmp/r3qa`. **No run was in progress at 16:44:** `Q/prog/queue2.zsh` was waiting under the slot rule before the by-hand row :162 (`R_162`); by its own sleeps (300 s, then 20 s) its next pair of reads would have ended about 16:44:52. Every cargo log closes in L69's form (coordinator's program over `Q/logs/*.log`, 16:58): `M_qm1`, `M_qm3`, `M_y2`, `M_x9`, `M_yl`, `M_a1`-`M_a3`, `M_o1`-`M_o3`, `P_p1`-`P_p7` and their `_build` logs, `S_*`, `D.log`, `blind_build_n.log`, and `R_161.log` (exit=101, 16:17:42 to 16:17:51). ABSENT: `R_162`-`R_164`, `red_whole`, `M_yp`, every `G_*` log; `Q/prog/queue3.zsh` ((G) and Y-P) waited for `QUEUE2 DONE` and never began.
- NOT in L69's form (no `exit=` and closing `date` lines; run long before the end): `N.log` and `W.log` (15:18, STATUS 161-162), `E6.log` ((E) point 6), and the 19 `prep_*.log` (the seat's `mutate.py` form: a first and a last `date`, no `exit=`).
- **Verdict file** `gate_ROSTER_NOTES_3_verdict.md`: 1 line, 12 bytes, `IN PROGRESS`. Evidence folder `gate_roster_notes_3_tests/` holds `D`, `E`, `G` (empty), `M` (edit diffs and mutant logs, 15:58), `N`, `R` (empty), `S`, `W`. Both under `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`.
- At 16:59:06 to 16:59:09 `ls-remote origin` printed `roster-notes` = `8424e22b12a3de50cd2cb4b4cd54090385a6c95d` (N3), `main` = `7034b233cfd781eec5802c97550e67fd95d0bacb` (M2), `audit-notes` = `77bac8fe342578f5c97a4aa2c2ad16d639d9a031` (AN), as STATUS 13-15.
- NOT read by the coordinator: the body of any log; the evidence folder's files; `Q/tl/tmp`; whether the probe's p13 finding (STATUS 250) is in the verdict (it is not: the verdict is one line).

## 2. The blind rule, kept
| STATUS shows | you |
|---|---|
| blind list AND first opening, each timed | read the AFTER-BLIND after this file, the brief and STATUS. |
| the blind list timed, the opening not | having read the earlier blind list in STATUS, write the opening time by `date`, then open it. |
| no blind list | make your own blind list first, exactly as L50-56 say, before opening the AFTER-BLIND or reading any STATUS section that quotes it. |

**By the coordinator's read, row 1 holds:** STATUS line 103 `2026-12-12 15:12:54 AEDT BLIND LIST complete.`, line 104 `2026-12-12 15:12:56 AEDT First opening of the AFTER-BLIND file.` Confirm it.

## 3. What is replaced in the brief, for you (nothing else is)
- **Section 0 items 1 and 2 and the folder set-up are DONE, not repeated:** L25 (verdict and evidence folder "either present when you start: `STOP Q1`"), L26 (STATUS "present when you start: append one line `STOP Q1` ... and do nothing more"), L33 (the `^r3qa` count, `mkdir /private/tmp/r3qa`, `Q/home`, `Q/tmpd`, `Q/logs`, `Q/tl`) and L43's row "prefix ...": replaced by step A. L64's two `ln -s` lines are not run again; `ls -la /private/tmp/r3qa/tl` stands in step A.
- **L65 trees:** `Q/n`, `Q/c`, the mutant copies and `Q/p1`-`Q/p7` exist and are not made again unless step B finds one unproven; a re-made tree goes into a NEW folder (old name plus `b`, e.g. `Q/cb`) with its own new empty target (L70: never reused across trees). `Q/ga`, `Q/gj`, `Q/gb`, `Q/gn`, `Q/gm`, `Q/gan`, `Q/mg` and `Q/sr` (L178, L183, L185: "new, empty", `git init`) do not exist yet: they stand.
- **The earlier seat's programs** (`Q/prog/env.zsh`, `slot.zsh`, `queue2.zsh`, `queue3.zsh`, `G.py`, `grade.py`) are its own, not the brief; read them before you run any again. Do not run `queue2.zsh` whole: its by-hand row :161 is WHOLE and is not repeated.
- **The other three checks and the build lane APP-LOCK ended at the same moment and are being launched again; expect waits under the slot rule** (L75). The brief has no "parallel seats" section; this line is added.
- **Network:** the earlier seat used one of L235's two `ls-remote` reads (15:10:09); step A1 is a read this addendum orders; (G) step 1 is still run as L177 says.

## 4. What you do, in order
**A. State on arrival** (log `Q/logs/arrival.log` in L69's form; each read quoted in STATUS):
1. `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' ls-remote origin refs/heads/roster-notes refs/heads/main refs/heads/audit-notes` prints N3 for `roster-notes` (main and audit-notes are written, never a STOP, as L44).
2. `ls -la /private/tmp/r3qa /private/tmp/r3qa/tl`.
3. `/bin/ps -axo pid=,command= | /usr/bin/grep -F '/private/tmp/r3qa/'` (the grep line and its shell excepted). Each pid it names that is the earlier seat's (pid 83858 expected): `/bin/kill -TERM 83858` (by its number; never by name; never a pattern without `/private/tmp/r3qa/`; never another seat's), then list again; quote both.
**B. Every scratch tree is suspect.** Before any further run in a tree: make a fresh archive of N3 into a new empty `Q/n3c` and lay `Q/n` against it with L65's tree comparer (0 paths, 3 links: `Q/n` holds no edit; its red builds set a variable, never a file); `Q/c` against `Q/n3c` (0 paths; the red script has not run in it); `Q/yp` against `Q/n3c` (exactly `crates/coagent-roster/src/proposal.rs`, the Y-P edit `Q/logs/prep_yp.log` names). Say for each which you did. A tree that differs otherwise is re-made (section 3). **No mutant was in hand at 16:44:** every (M) run but Y-P is WHOLE; the next step was the by-hand row :162 in `Q/n`.
**C. Sort every run by its log** (table in STATUS: step, log, WHOLE / CUT / ABSENT, its `exit=` line). WHOLE = the log's last two lines are L69's `echo "exit=$?"` line and its closing `date '+%F %T %Z'` line: it stands, is not repeated, its result read from the LOG, never from STATUS alone. CUT, or a program step's log not in L69's form (`N.log`, `W.log`, `E6.log`): VOID; run again from its start, into `(old name)-r2.log` (`N-r2.log`, `W-r2.log`, `E6-r2.log`); no name holds merge, push, start, deploy, continue, resume, archive, begin or proceed. The `prep_*.log` files are replaced by step B's proofs (the trees they made are proved again). A CUT build reuses its target; if the re-run fails naming a corrupt or locked file under it, one more run into a new empty target (old name plus `c`), used from then on. ABSENT is done as the brief says.
**D. Go on** from the first step not WHOLE, in L86's order: (R) by hand :162, :163, :164 (each its own new empty `Q/tr-162` ... `Q/tr-164`), then (R) WHOLE in `Q/c`; (G) step 1 onward; Y-P last (RULED 1 cuts it first); (N), (W), (E) point 6 again as C says. The (M) grades of STATUS 218 and the probe results of STATUS 250 count only as their WHOLE logs show them: read each from its log.
**E. The verdict file:** keep it, append; L239 replaces line 1 with the verdict line at the end (L230), and the lines right under it (after the THIRD NO GO line, if that line is owed) say two seats made the check and that the second took over at the by-hand row :162.

## 5. Outcomes (one sentence each)
| read | outcome | what you do |
|---|---|---|
| A1 | `roster-notes` is N3 | Go on. |
| A1 | `roster-notes` another SHA or absent | Write the lines and `STOP Q13: origin is not as the check was issued`, changing nothing. |
| A2 | `Q` or a folder of section 1 missing | Write the listing and `STOP Q13`, changing nothing. |
| A3 | no pid, or each gone after its `TERM` | Quote the listings and go on. |
| A3 | a pid still listed after `TERM` | Quote both listings and go on; L72's `-KILL` after 15 s applies; the verdict says so. |
| B | a tree as named | Go on in it. |
| B | a tree that differs from `Q/n3c` otherwise | Re-make it (section 3), say so, go on. |
| C | WHOLE | Read its result from the log; do not repeat it. |
| C | CUT or not in L69's form | Re-run it into its `-r2` log (heavy ones under L75). |
| C | the re-run fails naming a file under the old target | One run into the new empty target; the brief's own row applies after. |
| C | ABSENT | Do it as the brief says. |

`STOP Q13` is this addendum's one new label (counted 0 in the brief and in STATUS at 16:59; controls: `STOP Q1` 13 in the brief, `IN PROGRESS` 115 in STATUS). `STOP Q3` and `STOP Q6` are not free (L233 names them unused); L233 names the lane's `STOP Q1` … `STOP Q12`.

## 6. STATUS
Append under `## ADDENDUM-1 (the seat ended at 16:44; a new seat goes on)`: one sentence that you are a new seat under ADDENDUM-1, then A's lines, B's proofs and C's table. The last line keeps L26's forms: `IN PROGRESS: ` + what you do, `STOP Q(n)` (or `STOP Q-DISK`), or `VERDICT WRITTEN: ` + the verdict's first line.

## 7. Nothing new is granted
No push, no fetch, no install, no model run; nothing written outside `Q`, STATUS, the verdict file and its evidence folder. L232-239 stand whole.
