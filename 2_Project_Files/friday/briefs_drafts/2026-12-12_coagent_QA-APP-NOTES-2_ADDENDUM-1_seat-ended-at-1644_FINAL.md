From Friday (laptop coordinator), 2026-12-12, sent <HH:MM> AEDT. ADDENDUM-1 to the check brief 2026-12-12_coagent_QA-APP-NOTES-2_check_brief.md. For a NEW seat, QA-APP-NOTES-2, on Opus, with no memory, that goes on with the check an earlier seat of the same name began today. READ THIS WHOLE, then the brief whole (foot first if the brief says so), then your STATUS whole.

The brief binds you as written except where this file says "replaced". Line numbers "L" are the brief's.

## 1. The fact (the coordinator's reads, re-made by a second reader at 17:03 to 17:06; confirm each by your own)
- The terminal session that held every seat on this Mac ended between 16:43:39 and 16:44:36 AEDT today; the earlier QA-APP-NOTES-2 seat's Claude process ended with it. How it ended is not established. Nothing you did caused it.
- One full process listing at 16:48 showed no `cargo` and no `rustc` process. Re-read by the coordinator at 16:53:24 and by the second reader at 17:03 (`/bin/ps -axo pid=,lstart=,command=` into a file, then `/usr/bin/grep`): still none, and orphan helper scripts of the ended seats, one of them yours (below).
- **Your orphan:** pid 49577, started 16:17:31, `.../Python.app/Contents/MacOS/Python -B /private/tmp/qa2n/prog/loop.py /private/tmp/qa2n/logs/chain_done.txt`. It is the earlier seat's L203 status loop (STATUS line 584 records "loop pid 49577"). It appends a line `IN PROGRESS: background run going, (date), (uptime), (newest log): (its last line)` to your STATUS every 15 minutes until `/private/tmp/qa2n/logs/chain_done.txt` exists; that file does not exist and no program of the earlier seat writes it (`Q/prog/mut.sh` does not), so it never stops by itself. It was the only process whose command line holds `/private/tmp/qa2n/` at 16:54:42 and again at 17:03.
- **STATUS** (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_APP_NOTES_2.md`): 601 lines at 16:53, 602 at 17:03 (the orphan's line 602, 17:02:36); the orphan adds one line every 15 minutes until you stop it, so you will find more. Lines 601 and on that begin `IN PROGRESS: background run going,` are the orphan's: their form is loop.py's last line, and 16:47:34 is after the seat ended. Line 600 (`- slot before build and suite of Q/o1: ... 16:43:58 ... go`) was written by the seat's program `Q/prog/gate.py`. **The last line the seat wrote itself is line 599, `IN PROGRESS: my own mutants o1 (QO1), o2, o3, 2026-12-12 16:43:44 AEDT`.**
- **Scratch folder:** `Q` = `/private/tmp/qa2n`. **The run in progress at 16:44:** `Q/logs/m_o1_build.log` (first line 16:43:58; last line `Compiling icu_locale_core v2.4.0`; no `exit=` and no closing date): the app build of your mutant **QO1** in `Q/o1` (QO1's edit at `workfolder.rs:173`, applied BY DESIGN to that copy at 16:11:25, `Q/logs/copy_o1.log`), target `Q/to1` (holds `CACHEDIR.TAG` and `debug`), scratch `Q/io1` (empty). `Q/o1` holds no `gen` folder (the build had not reached the app). It was step 1 of `Q/prog/mut.sh o1 o2 o3`. `Q/logs` holds 59 files; section 4 step C sorts every one.
- **Verdict file** `gate_APP_NOTES_2_verdict.md`: 1 line, 12 bytes, `IN PROGRESS`. Evidence folder `gate_app_notes_2_tests/`: empty. Both under `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`.
- At 16:54:40 to 16:54:42 and again at 17:05:29 to 17:05:32 `ls-remote origin` printed `app-notes` = `e87103bedca836c86cdde01270a19e0cfeabe861` (N3) and `main` = `7034b233cfd781eec5802c97550e67fd95d0bacb` (MI, also the earlier seat's M2 and MG).
- **The trees at 17:04, by a read-only `diff -rq` against `Q/ref`** (its only other lines are the three committed links' "Directory loop" notes): `Q/o1`, `Q/o2`, `Q/o3` each differ in its one named file only; `Q/bm1p`, `Q/p1`, `Q/p2`, `Q/p3` each in its named file plus `tests/zz_qa2.rs`; `Q/h` and `Q/pf` only by their `gen` folder (and `Q/pf` by `zz_qa2.rs`). `Q/gj` against `Q/mg`: 35 paths, the number `git diff --name-only M N3` prints. That read is not your comparer: step B is.
- NOT read by the coordinator: the contents of any log but the tails and copy logs named here; `Q/lf`, `Q/w`, `Q/sr`, `Q/plant` file by file.

## 2. The blind rule, kept
| STATUS shows | you |
|---|---|
| blind list AND first opening, each timed | read the AFTER-BLIND after this file, the brief and STATUS. |
| the blind list timed, the opening not | having read the earlier blind list in STATUS, write the opening time by `date`, then open it. |
| no blind list | make your own blind list first, exactly as L47-57 say, before opening the AFTER-BLIND or reading any STATUS section that quotes it. |

**By the coordinator's read, row 1 holds:** STATUS line 125 `BLIND LIST complete: 2026-12-12 16:07:21 AEDT`, line 128 `AFTER-BLIND first opened: 2026-12-12 16:07:23 AEDT`. Confirm it.

## 3. What is replaced in the brief, for you (nothing else is)
- **Section 0 items 1 and 2 and the folder set-up are DONE, not repeated:** the verdict file and evidence folder (L25 "either present when you start: `STOP Q1`") and STATUS (L26 "present when you start: append one line `STOP Q1` ... and do nothing more") exist and are yours: append to them, never rewrite. L33's prefix count, `mkdir /private/tmp/qa2n` and `Q/home`, `Q/tmpd`, `Q/logs`, `Q/tools`, and L44's row "prefix ... the count before `mkdir` not 0": replaced by step A. L65's two `ln -s` lines are not run again (they would fail on the links that exist); `ls -la /private/tmp/qa2n/tools` stands in step A. TP (L69) is not repeated: `Q/logs/tp1.log` and `tp2.log` are WHOLE and stand.
- **Section 0 item 3's facts:** STATUS lines 9-21 stand; your arrival read is step A.
- **L71, for QO1 alone:** the cut build is never run again in `Q/to1`; QO1's target is the NEW empty `Q/to1r` (`Q/to1` is left as it is and used by nothing). **L68 and L71, for a tree that must be re-made (step B):** it goes into a NEW folder named for the old one plus `b` (`Q/o1b`), with its own new empty target (`Q/to1b`) and scratch (`Q/io1b`); a target is never reused across trees (L71).
- **The earlier seat's own program** `Q/prog/mut.sh` refuses when a target or scratch exists (its lines 4-5); that refusal is its own, not the brief's, and is never a STOP. For QO1 run the build and the suite in the start form yourself (or a new program of yours) into `Q/to1r`, scratch the empty `Q/io1`. For QO2 and QO3 you may run `mut.sh o2 o3` as it stands, or your own program.
- **L73 and L201 ("stop no process you did not start"), for the earlier seat's processes:** a process whose command line holds `/private/tmp/qa2n/` was started by the earlier seat of your name (L33 makes `Q` yours alone) and is a leftover under L73, pid 49577 included (it is NOT "your own status loop"): stopped by its number as step A3 says. Any process whose command line does not hold `/private/tmp/qa2n/` is never touched.
- **L202 and the prompt rule (L12):** your addendum is the file the pane line names, `2026-12-12_coagent_QA-APP-NOTES-2_ADDENDUM-1_seat-ended-at-1644.md`. Files beside it with `_DRAFT`, `_FINAL` or `_second-reader_findings` in the name are the coordinator's working copies, not instructions to you: never read them, after a compaction included (L49 already forbids them).
- **The other three checks and the build lane APP-LOCK ended at the same moment and are being launched again; expect waits under the slot rule** (L76). The brief has no "parallel seats" section; this line is added, not replaced.
- **Network (L200):** the earlier seat used both of L200's `ls-remote` reads (16:02:50; (G) step 1, `Q/logs/g_ls.log`, 16:13:51). Step A1's `ls-remote` is a read of refs only: this addendum allows this one read more. (G) step 1 is NOT run again.
- **Time (RULED 1):** the earlier seat's work, 16:02:44 to 16:43:44, counts toward the three hours.

## 4. What you do, in order
**A. State on arrival** (log `Q/logs/arrival.log` in L70's form; each read quoted in STATUS):
1. `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' ls-remote origin refs/heads/app-notes refs/heads/main` prints N3 and `7034b233cfd781eec5802c97550e67fd95d0bacb`.
2. `ls -la /private/tmp/qa2n /private/tmp/qa2n/tools /private/tmp/qa2n/io1 /private/tmp/qa2n/thr/debug`.
3. `/bin/ps -axo pid=,command= | /usr/bin/grep -F '/private/tmp/qa2n/'` (the grep line and the shell running it excepted). Each pid it names that is a script, a test binary, a `coagentd` or a relay a run left (pid 49577 expected): `/bin/kill -TERM 49577` for that pid, the same form for any other (by its number; never by name; never a pattern), then list again; quote both. Any other pid (a `cargo` or `rustc` included) is not stopped (step A3's outcome rows).
**B. Every scratch tree is suspect.** Before any further run in a tree: make a fresh archive of N3 into a new empty `Q/n3c` (L68's form) and lay `Q/ref` against it with the L68 tree comparer (0 differing, 3 links); then lay each tree you will use again against `Q/ref`: `Q/o1`, `Q/o2`, `Q/o3`, `Q/bm1p`, `Q/p1`-`Q/p3` must differ in exactly their named file(s) (their `Q/logs/copy_*.log`); `Q/h` exactly the six `gen` paths. `Q/mg` against a fresh archive of MI into a new empty `Q/mic`: 0 differing. `Q/gj` against `Q/mg`: exactly the paths `git diff --name-only M N3` lists (35 at the second reader's read), each but `BACKLOG.md` byte-equal to the same path in `Q/ref`, and `BACKLOG.md` passing (G) step 4's proofs again (run by your program, read only). Say for each which you did. A tree that differs otherwise is re-made (section 3; for `Q/gj`, (G) steps 3-4 again into new folders whose names add `b`). **The mutant in hand at 16:44 was QO1 (`Q/o1`).**
**C. Sort every file in `Q/logs` into exactly one class** (table in STATUS: file, class, its `exit=` line if any). Change, move or remove none of them.
- **WHOLE**: a `.log` whose last two non-empty lines are an `exit=` line with its number and a `date '+%F %T %Z'` line (L70's form). It stands and is not repeated, whatever that number is; its result is read from the LOG, never from STATUS alone, and judged by the brief's own row (L91's void rule included: `t1_1build.log` compiled nothing; its compile is `blind_build_h.log`'s in the same target, as STATUS 569 says).
- **CUT**: a `.log`, not one of the five LEFT files below, that begins with a date line and has no `exit=` line. It is VOID: run it again from its start under L76 into `(old name)-r2.log` (`m_o1_build-r2.log`, into `Q/to1r`).
- **LEFT**: the five `m_m1_left.log`, `m_m3_left.log`, `m_a1_left.log`, `m_a2_left.log`, `m_a3_left.log` (a date, the two `pgrep` reads, `end`: mut.sh's own form). Each stands as the leftover read after its suite; not repeated.
- **DATA**: every file not ending `.log` (`chain.txt`, `etable.md`, `g_conflicted_BACKLOG.hex`, the five `m_*_read.txt` of m1 m3 a1 a2 a3, `t1_df.txt`, `t1_done.txt`, `t1_lists.txt`): a program's output beside a WHOLE log, or a record STATUS quotes. It stands; not repeated. `etable.md` is (E)'s table (STATUS 157-233): (E) is not repeated.
- **ABSENT**: a step of the brief with no log. Do it as the brief says.
- **A file of none of these kinds, or not written by the earlier seat or you:** write its name and last two lines in STATUS and `STOP Q9: the scratch folder is not as the earlier seat's STATUS says`.
Expected by the second reader at 17:05 (confirm each): WHOLE 42 (`blind_build_h`, `blind_build_h_root`, the 13 `copy_*`, `d_scope`, `g_join`, `g_ls`, `l_rows`, the five `m_*_build` and five `m_*_suite` of m1 m3 a1 a2 a3, `n_names`, `pf_build`, `pf_run`, `t1_1build` to `t1_7two`, `tp1`, `tp2`, `trees_ref_h`); CUT 1 (`m_o1_build`); LEFT 5; DATA 11; none of no kind.
**D. Go on** from the first step not done, in this order (L88's, save that the earlier seat began your own mutants before `Q/bm1p`; this addendum keeps that order): QO1's build and whole suite, QO2, QO3, `Q/bm1p` (no run of it is recorded), each survivor's probe, (G) step 5 (not run: STATUS line 566), (W), the verdict. Results STATUS records from a WHOLE log or a DATA file count; a result with neither to show is run again.
**E. The verdict file:** keep it, append; when done L204 replaces line 1 with the verdict line (L195), and the lines right under it say two seats made the check and that the second took over at QO1's build.

## 5. Outcomes (one sentence each)
| read | outcome | what you do |
|---|---|---|
| A1 | `app-notes` as named, `main` as named | Go on. |
| A1 | `app-notes` as named, `main` another SHA | Write the line and go on: (G) stands as read at 16:13:51, and What was NOT checked names `main`'s move (L21, never a STOP). |
| A1 | `app-notes` another SHA or absent, or the command fails twice | Write the lines and `STOP Q9: origin is not as the check was issued`, changing nothing. |
| A2 | every folder listed, `Q/tools` with its two links, `Q/io1` empty, `Q/thr/debug` present | Go on. |
| A2 | any of these missing or other | Write the listing and `STOP Q9: the scratch folder is not as the earlier seat's STATUS says`, changing nothing. |
| A3 | no pid, or each gone after its `TERM` | Quote the listings and go on. |
| A3 | a pid still listed after its `TERM` | Quote both listings; L73's `-KILL` by number at least 15 s later applies; go on. |
| A3 | any other pid listed (a `cargo` or `rustc` included) | Quote the listing and `STOP Q9: a program of the earlier seat still runs`, stopping nothing and running nothing. |
| B | a tree as named | Go on in it. |
| B | a tree that differs from `Q/ref` (or `Q/mic`, or the `Q/gj` proofs) otherwise | Re-make it (section 3), say so, go on. |
| B | `Q/ref` itself differs from `Q/n3c` | Use `Q/n3c` as the reference from then on, say so, go on. |
| C | WHOLE, LEFT or DATA | It stands; read its result from the file; do not repeat it. |
| C | CUT | Re-run it under L76 into its `-r2` log; its own result row of the brief applies. |
| C | ABSENT | Do it as the brief says. |
| C | a file of no kind | `STOP Q9` as step C says. |

`STOP Q9` is this addendum's one new label, with the three causes named above (origin, the scratch folder, a program still running); each fires once per cause, as L198's do (counted 0 in the brief, the AFTER-BLIND and STATUS at 17:05; control `STOP Q1` 13 in the brief). Every other label is L198's.

## 6. STATUS
Append under `## ADDENDUM-1 (the seat ended at 16:44; a new seat goes on)`: one sentence that you are a new seat under ADDENDUM-1, then A's lines, B's proofs and C's table. The last line keeps L26's forms: `IN PROGRESS: ` + what you do, `STOP Q(n)` (or `STOP Q-DISK`), or `VERDICT WRITTEN: ` + the verdict's first line.

## 7. Nothing new is granted
No push, no fetch, no install, no model run; nothing written outside `Q`, STATUS, the verdict file and its evidence folder; evidence stays in L25's form (`.hex` where L25 says). L197-204 stand whole but where section 3 says "replaced".
