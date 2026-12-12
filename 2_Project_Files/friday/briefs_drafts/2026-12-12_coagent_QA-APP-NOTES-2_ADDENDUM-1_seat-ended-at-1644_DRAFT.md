From Friday (laptop coordinator), 2026-12-12, sent <HH:MM> AEDT. ADDENDUM-1 to the check brief 2026-12-12_coagent_QA-APP-NOTES-2_check_brief.md. For a NEW seat, QA-APP-NOTES-2, on Opus, with no memory, that goes on with the check an earlier seat of the same name began today. READ THIS WHOLE, then the brief whole (foot first if the brief says so), then your STATUS whole.

The brief binds you as written except where this file says "replaced". Line numbers "L" are the brief's.

## 1. The fact (the coordinator's reads; confirm each by your own)
- The terminal session that held every seat on this Mac ended between 16:43:39 and 16:44:36 AEDT today; the earlier QA-APP-NOTES-2 seat's Claude process ended with it. How it ended is not established. Nothing you did caused it.
- One full process listing at 16:48 showed no `cargo` and no `rustc` process. Re-read by the coordinator at 16:53:24 (`/bin/ps -axo pid=,lstart=,command=` into a file, then `/usr/bin/grep -F`): still none, and three orphan helper scripts, one of them yours (below).
- **Your orphan:** pid 49577, started 16:17:31, `.../Python.app/Contents/MacOS/Python -B /private/tmp/qa2n/prog/loop.py /private/tmp/qa2n/logs/chain_done.txt`. It is the earlier seat's L203 status loop (STATUS line 584 records "loop pid 49577"). It appends a line `IN PROGRESS: background run going, (date), (uptime), (newest log): (its last line)` to your STATUS every 15 minutes until `/private/tmp/qa2n/logs/chain_done.txt` exists; that file does not exist (16:53), so it never stops by itself. Listed again at 16:54:42 under `/private/tmp/qa2n/`: it alone.
- **STATUS** (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_APP_NOTES_2.md`, 601 lines at 16:53). Its last line, 601, `IN PROGRESS: background run going, 2026-12-12 16:47:34 AEDT, ...m_o1_build.log: Compiling icu_locale_core v2.4.0`, is the orphan's: its form is loop.py line 11's, and 16:47:34 is after the seat ended. Line 600 (`- slot before build and suite of Q/o1: ... 16:43:58 ... go`) was written by the seat's program `Q/prog/gate.py`. **The last line the seat wrote itself is line 599, `IN PROGRESS: my own mutants o1 (QO1), o2, o3, 2026-12-12 16:43:44 AEDT`.**
- **Scratch folder:** `Q` = `/private/tmp/qa2n`. **The run in progress at 16:44:** `Q/logs/m_o1_build.log` (first line 16:43:58; last line `Compiling icu_locale_core v2.4.0`; no `exit=` and no closing date): the app build of your mutant **QO1** in `Q/o1` (QO1's edit at `workfolder.rs:173`, applied BY DESIGN to that copy at 16:11:25, `Q/logs/copy_o1.log`), target `Q/to1`, scratch `Q/io1` (empty). It was step 1 of `Q/prog/mut.sh o1 o2 o3`. By the coordinator's program over every `Q/logs/*.log` (16:54:18), 42 logs close in L70's form; the five `m_*_left.log` end with their own `end` line by mut.sh's form; `m_o1_build.log` is the ONLY cut log.
- **Verdict file** `gate_APP_NOTES_2_verdict.md`: 1 line, 12 bytes, `IN PROGRESS`. Evidence folder `gate_app_notes_2_tests/`: empty. Both under `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`.
- At 16:54:40 to 16:54:42 `ls-remote origin` printed `app-notes` = `e87103bedca836c86cdde01270a19e0cfeabe861` (N3) and `main` = `7034b233cfd781eec5802c97550e67fd95d0bacb` (MI, also the earlier seat's M2 and MG).
- NOT read by the coordinator: the contents of any log but the tails and copy logs named here; the trees under `Q` file by file; the probe copies `Q/p1`-`Q/p3` beyond their copy logs (each N3 + one own mutant + `zz_qa2.rs`, made 16:17).

## 2. The blind rule, kept
| STATUS shows | you |
|---|---|
| blind list AND first opening, each timed | read the AFTER-BLIND after this file, the brief and STATUS. |
| the blind list timed, the opening not | having read the earlier blind list in STATUS, write the opening time by `date`, then open it. |
| no blind list | make your own blind list first, exactly as L47-57 say, before opening the AFTER-BLIND or reading any STATUS section that quotes it. |

**By the coordinator's read, row 1 holds:** STATUS line 125 `BLIND LIST complete: 2026-12-12 16:07:21 AEDT`, line 128 `AFTER-BLIND first opened: 2026-12-12 16:07:23 AEDT`. Confirm it.

## 3. What is replaced in the brief, for you (nothing else is)
- **Section 0 items 1 and 2 and the folder set-up are DONE, not repeated:** the verdict file and evidence folder (L25 "either present when you start: `STOP Q1`") and STATUS (L26 "present when you start: append one line `STOP Q1` ... and do nothing more") exist and are yours: append to them, never rewrite. L33's prefix count, `mkdir /private/tmp/qa2n` and `Q/home`, `Q/tmpd`, `Q/logs`, `Q/tools`, and L44's row "prefix ... the count before `mkdir` not 0": replaced by step A. L65's two `ln -s` lines are not run again (they would fail on the links that exist); `ls -la /private/tmp/qa2n/tools` stands in step A. TP (L69) is not repeated: `Q/logs/tp1.log` and `tp2.log` stand if WHOLE.
- **L68 and L71, for a tree that must be re-made (step B):** it goes into a NEW folder named for the old one plus `b` (`Q/o1b`), with its own new empty target (`Q/to1b`); a target is never reused across trees (L71).
- **Section 0 item 3's facts:** STATUS lines 9-21 stand; your arrival read is step A.
- **The earlier seat's own program** `Q/prog/mut.sh` refuses when a target or scratch exists (its lines 4-5). It is not the brief; for o1 run the build and suite in the start form yourself (or a new program of yours), reusing `Q/to1` and the empty `Q/io1`.
- **The other three checks and the build lane APP-LOCK ended at the same moment and are being launched again; expect waits under the slot rule** (L76). The brief has no "parallel seats" section; this line is added, not replaced.
- **Network:** the earlier seat used both of L200's `ls-remote` reads (16:02:50; (G) step 1, `Q/logs/g_ls.log`, 16:13:51). Step A's read is the one more this addendum orders; (G) step 1 is NOT run again.

## 4. What you do, in order
**A. State on arrival** (log `Q/logs/arrival.log` in L70's form; each read quoted in STATUS):
1. `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' ls-remote origin refs/heads/app-notes refs/heads/main` prints N3 and `7034b233cfd781eec5802c97550e67fd95d0bacb`.
2. `ls -la /private/tmp/qa2n /private/tmp/qa2n/tools`.
3. `/bin/ps -axo pid=,command= | /usr/bin/grep -F '/private/tmp/qa2n/'` (the grep line and the shell running it excepted). Each pid it names that is the earlier seat's (pid 49577 expected; a test daemon or relay a run left): `/bin/kill -TERM 49577` (by its number; never by name; never a pattern without `/private/tmp/qa2n/`; never another seat's), then list again; quote both.
**B. Every scratch tree is suspect.** Before any further run in a tree: make a fresh archive of N3 into a new empty `Q/n3c` (L68's form) and lay `Q/ref` against it with the L68 tree comparer (0 differing, 3 links); then lay each tree you will use again against `Q/ref`: `Q/o1`, `Q/o2`, `Q/o3`, `Q/bm1p`, `Q/p1`-`Q/p3` must differ in exactly their named file(s) (their `Q/logs/copy_*.log`) and in the edit those logs name; `Q/h` exactly the six `gen` paths. `Q/mg` against a fresh archive of MI; `Q/gj` against `Q/mg`: `BACKLOG.md` alone. Say for each which you did. A tree that differs otherwise is re-made (section 3). **The mutant in hand at 16:44 was QO1 (`Q/o1`).**
**C. Sort every run by its log** (table in STATUS: step, log, WHOLE / CUT / ABSENT, its `exit=` line). WHOLE = the log's last two lines are `echo "exit=$?"`'s line and the `date '+%F %T %Z'` line of L70's form: it stands, is not repeated, its result read from the LOG, never from STATUS alone. CUT = VOID: run again from its start under L76, into `(old name)-r2.log` (`m_o1_build-r2.log`); no name holds merge, push, start, deploy, continue, resume, archive, begin or proceed. The cut QO1 build reuses `Q/to1`; if it fails naming a corrupt or locked file under it, one more run into a new empty `Q/to1c`, used from then on. ABSENT is done as the brief says.
**D. Go on** from the first step not WHOLE, in L88's order: QO1's build and whole suite, QO2, QO3, `Q/bm1p` (no run of it is recorded), each survivor's probe, (G) step 5 (not run: STATUS line 566), (W), the verdict. Results STATUS records from WHOLE logs count; a result with no log to show is run again.
**E. The verdict file:** keep it, append; when done L204 replaces line 1 with the verdict line (L195), and the lines right under it say two seats made the check and that the second took over at QO1's build.

## 5. Outcomes (one sentence each)
| read | outcome | what you do |
|---|---|---|
| A1 | both SHAs as named | Go on. |
| A1 | another SHA, or a line missing | Write the lines and `STOP Q9: origin is not as the check was issued`, changing nothing. |
| A2 | `Q` or a folder of section 1 missing | Write the listing and `STOP Q9`, changing nothing. |
| A3 | no pid, or each gone after its `TERM` | Quote the listings and go on. |
| A3 | a pid still listed after `TERM` | Quote both listings and go on; L73's `-KILL` after 15 s applies; the verdict says so. |
| B | a tree as named | Go on in it. |
| B | a tree that differs from its archive or `Q/ref` otherwise | Re-make it (section 3), say so, go on. |
| B | `Q/ref` itself differs from `Q/n3c` | Use `Q/n3c` as the reference from then on, say so, go on. |
| C | WHOLE | Read its result from the log; do not repeat it. |
| C | CUT | Re-run it under L76 into its `-r2` log. |
| C | the re-run fails naming a file under the old target | One run into the new empty target; its own result row of the brief applies after. |
| C | ABSENT | Do it as the brief says. |

`STOP Q9` is this addendum's one new label (counted 0 in the brief and STATUS at 16:54; control `STOP Q1` 13 in the brief, `IN PROGRESS` 16 in STATUS). Every other label is L198's.

## 6. STATUS
Append under `## ADDENDUM-1 (the seat ended at 16:44; a new seat goes on)`: one sentence that you are a new seat under ADDENDUM-1, then A's lines, B's proofs and C's table. The last line keeps L26's forms: `IN PROGRESS: ` + what you do, `STOP Q(n)` (or `STOP Q-DISK`), or `VERDICT WRITTEN: ` + the verdict's first line.

## 7. Nothing new is granted
No push, no fetch, no install, no model run; nothing written outside `Q`, STATUS, the verdict file and its evidence folder. L197-204 stand whole.
