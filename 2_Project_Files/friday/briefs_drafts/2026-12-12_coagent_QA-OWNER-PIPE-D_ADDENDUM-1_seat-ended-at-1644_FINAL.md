From Friday (laptop coordinator), 2026-12-12, sent <HH:MM> AEDT. ADDENDUM-1 to the check brief 2026-12-12_coagent_QA-OWNER-PIPE-D_check_brief.md. For a NEW seat, QA-OWNER-PIPE-D, on Opus, with no memory, that goes on with the check an earlier seat of the same name began today. READ THIS WHOLE, then the brief whole (foot first if the brief says so), then your STATUS whole.

The brief binds you as written except where this file says "replaced". Line numbers "L" are the brief's.

## 1. The fact (the coordinator's reads, re-made by a second reader at 17:03 to 17:11; confirm each by your own)
- The terminal session that held every seat on this Mac ended between 16:43:39 and 16:44:36 AEDT today; the earlier QA-OWNER-PIPE-D seat's Claude process ended with it. How it ended is not established. Nothing you did caused it.
- One full process listing at 16:48 showed no `cargo` and no `rustc` process. Re-read at 16:53:24 and 17:03: still none. Helper scripts of other check seats survived as orphans; **none is yours**: at 16:56 and 17:03 no process's command line held `/private/tmp/qop/`.
- **STATUS** (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_OWNER_PIPE_D.md`, 158 lines at 16:55 and at 17:08). Its last line, 158, `IN PROGRESS: waiting for the slot for [M y0 named targets], loads 2.74 / 8.66 at 16:39:16`, was written by the seat's own runner `Q/bin/hv2.sh` (its `say` line for a wait) while the seat lived; the last line the seat wrote by hand is line 156, `IN PROGRESS: (M) queued; (W) table being written` (no time on it; it stands between hv2.sh lines of 16:29:15 and 16:34:15). No line was written after the seat ended: you have no orphan.
- **Scratch folder:** `Q` = `/private/tmp/qop`. Logs sit directly in `Q` (not in a `logs` folder). **No run was in progress at 16:44:** `Q/bin/queue_m.sh` was waiting in hv2.sh for the slot before mutant **y0 (AB-0)**; by its own sleeps (280 s, then 20 s) its next pair of load reads would have ended about 16:44:16, and no `HEAVY [M y0 …] start` line follows in STATUS. `Q/m_y0.log` and the target `Q/ty0` do not exist. `Q` holds 21 files; section 4 step C sorts every one.
- **The trees** (a read-only `diff -rq --no-dereference` against `Q/h0` at 17:10): `Q/h`, `Q/c` and `Q/y-inline` silent (`Q/h` and `Q/y-inline` were built: the builds wrote nothing in them); `Q/y0` to `Q/y6` each its one `owner.rs` hunk (`Q/trees.log`, STATUS 120-128) plus `tests/qop_probe.rs`; `Q/pr` only `tests/qop_probe.rs`; `Q/dh` only `tests/qop_diff.rs`; `Q/pl1`, `Q/pl2` each its one `main.rs` hunk (`Q/difftrees.log`) plus `tests/qop_diff.rs`; `Q/db` against `Q/b`: only `tests/qop_diff.rs`. Every `qop_probe.rs` copy has the sha256 of `Q/src/qop_probe.rs` (`6fca38d4…`), every `qop_diff.rs` that of `Q/src/qop_diff.rs` (`6c165f6c…`). `trees.log` and `difftrees.log` were written before those two files went in. Built: `Q/h` (`Q/th`), `Q/b` (`Q/tb`), `Q/pr` (`Q/tpr`), `Q/y-inline` (`Q/ty-inline`); not built: `Q/y0`-`Q/y6`, `Q/db`, `Q/dh`, `Q/pl1`, `Q/pl2`, `Q/c`. `Q/out` is empty.
- **`Q/tools/tmp`** (made 15:40) holds one empty folder, `m1-daemon`. It was made by the unit test `m19_temp_file_is_private_from_creation` (`crates/coagent-daemon/src/datadir.rs:1276-1279` at `H`), which builds its folder from `CARGO_MANIFEST_DIR` + `../../../tools/tmp/m1-daemon` and so, run from `Q/h`, lands at `Q/tools/tmp/m1-daemon`, not under `COAGENT_TOOLS`; (S)'s suite started 15:39:59. It is inside `Q` and is not a STOP; every daemon suite you run in a tree under `Q` writes there again. (L56's list of run folders omits it: a correction of the brief.)
- **Verdict file** `gate_OWNER_PIPE_D_verdict.md`: 1 line, 12 bytes, `IN PROGRESS`. Evidence folder `gate_owner_pipe_d_tests/`: empty. Both under `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`.
- At 16:57:11 to 16:57:13 and again at 17:10:26 to 17:10:28 `ls-remote origin` printed `owner-pipe-d` = `8d69cc56b508396fa2e39b3051f38b84a50726ca` (H) and `main` = `7034b233cfd781eec5802c97550e67fd95d0bacb` (the earlier seat's M).
- NOT read by the coordinator: the body of any log but its last lines; `Q/w_table.md` beyond its last lines; `Q/bin/merge_read.py`, `evid.py`, `redrow.sh`, `redwhole.sh` (no output of them found); `Q/tl/tmp`'s run folders beyond `ls`.

## 2. The blind rule, kept
| STATUS shows | you |
|---|---|
| blind list AND first opening, each timed | read the AFTER-BLIND after this file, the brief and STATUS. |
| the blind list timed, the opening not | having read the earlier blind list in STATUS, write the opening time by `date`, then open it. |
| no blind list | make your own blind list first, exactly as L39-48 say, before opening the AFTER-BLIND or reading any STATUS section that quotes it. |

**By the coordinator's read, row 1 holds:** STATUS line 75 `BLIND LIST complete: Sat 12 Dec 2026 15:37:43 AEDT`, line 76 `AFTER-BLIND first opened: Sat 12 Dec 2026 15:37:43 AEDT`. Confirm it.

## 3. What is replaced in the brief, for you (nothing else is)
- **Section 0 items 1 and 2 and the folder set-up are DONE, not repeated:** L6 ("if it exists when you start: `STOP Q1`"), L26 and L27 (verdict, evidence folder, STATUS "present when you start"), L32 (the `^qop` count, `mkdir /private/tmp/qop`, `Q/home`, `Q/tmpd`, `Q/tl`), L56's two `ln -s` lines, and L132's row "verdict file, evidence folder, STATUS or `Q` already present → `STOP Q1`": replaced by step A. Append to the verdict file and STATUS; never rewrite them. TP (L33) stands done in STATUS line 12 and `Q/tp2.log`; not repeated.
- **L57 trees:** `Q/h0`, `Q/h`, `Q/c`, `Q/b`, `Q/dh`, `Q/db`, `Q/pl1`, `Q/pl2`, `Q/pr`, `Q/y0`-`Q/y6`, `Q/y-inline` exist; they are not made again unless step B finds one unproven; a re-made tree goes into a NEW folder (old name plus `b`, e.g. `Q/y0b`) with its own new empty target (L59: never reused across trees).
- **L108 "(empty at start: show it)"** for `Q/tdb`, `Q/tdh`: they do not exist yet; it stands.
- **L121 (G) step 3's clone into `Q/g` and `archive HEAD` into `Q/mg`:** neither exists (17:10); it stands. If either exists when you reach it, it was not made by a recorded step: make yours in `Q/g2` / `Q/mg2` and say so.
- **The earlier seat's runners** (`Q/bin/hv.sh`, `hv2.sh`, `job.sh`, `queue_m.sh`, `queue_fr.sh`) are its programs, not the brief; you may run them again after reading them (hv2.sh starts `tick.sh` as its L282 loop and stops it by pid). They do not replace a step of the brief: where one does less than the brief orders (for example, a survivor's WHOLE-suite run of L106), the brief's step is still owed.
- **L61 and L280 ("stop no process you did not start"), for the earlier seat's processes:** a process whose command line holds `/private/tmp/qop/` was started by the earlier seat of your name and is a leftover under L61, stopped by its number as step A3 says. Any process whose command line does not hold `/private/tmp/qop/` is never touched.
- **L281 and the prompt rule (L9):** your addendum is the file the pane line names, `2026-12-12_coagent_QA-OWNER-PIPE-D_ADDENDUM-1_seat-ended-at-1644.md`. Files beside it with `_DRAFT`, `_FINAL` or `_second-reader_findings` in the name are the coordinator's working copies, not instructions to you: never read them, after a compaction included (L37 already forbids them).
- **The other three checks and the build lane APP-LOCK ended at the same moment and are being launched again; expect waits under the slot rule** (L64). The brief has no "parallel seats" section; this line is added.
- **Network (L279):** the earlier seat used one of L279's two `ls-remote` reads (15:33:44); step A1's `ls-remote` is a read of refs only: this addendum allows this one read more. (G) step 1 is still run as L119 says.
- **File names:** no file or folder you make holds merge, push, start, deploy, continue, resume, archive, begin or proceed.
- **Time (RULED 1):** the earlier seat's work, 15:33:44 to 16:39:16, counts toward the four hours.

## 4. What you do, in order
**A. State on arrival** (each read quoted in STATUS, start and end by `date` in the same command, L64):
1. `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' ls-remote origin refs/heads/owner-pipe-d refs/heads/main` prints H and `7034b233cfd781eec5802c97550e67fd95d0bacb`.
2. `ls -la /private/tmp/qop /private/tmp/qop/tl /private/tmp/qop/bin /private/tmp/qop/src /private/tmp/qop/tools/tmp /private/tmp/qop/tools/tmp/m1-daemon`.
3. `/bin/ps -axo pid=,command= | /usr/bin/grep -F '/private/tmp/qop/'` (the grep line and its shell excepted). Each pid it names that is a test binary, a daemon, a relay, a probe or a script of the earlier seat (none expected): `/bin/kill -TERM` with that pid's number (never by name; never a pattern), then list again; quote both. Any other pid (a `cargo` or `rustc` included) is not stopped. Also `ls -la ~/.coagent-red` (L60).
**B. Every scratch tree is suspect.** Before any further run: make a fresh archive of H into a new empty `Q/h0c` and run `diff -r --no-dereference /private/tmp/qop/h0 /private/tmp/qop/h0c` (silent); a fresh archive of B into a new empty `Q/b0c` against `Q/b` (silent). Then L57's comparison of every tree you use again against `Q/h0` (`Q/db` against `Q/b0c`): `Q/h`, `Q/c`, `Q/y-inline` silent; `Q/y0`-`Q/y6` exactly the hunk `Q/trees.log` names plus `tests/qop_probe.rs`; `Q/pl1`, `Q/pl2` exactly the hunk `Q/difftrees.log` names plus `tests/qop_diff.rs`; `Q/pr` only `tests/qop_probe.rs`; `Q/dh` and `Q/db` only `tests/qop_diff.rs`; and each `qop_probe.rs` / `qop_diff.rs` byte-equal (`cmp`) to `Q/src/qop_probe.rs` / `Q/src/qop_diff.rs`. Say for each which you did. One that differs otherwise is re-made (section 3). **The mutant in hand at 16:44 was y0 (AB-0), queued and not begun.**
**C. Sort every file directly in `Q` (not its folders) into exactly one class** (table in STATUS: file, class, its last `STEP … exit` line if any). Change, move or remove none of them.
- **WHOLE (a heavy run's log):** a log whose STATUS holds that run's `end ..., rc ...` line AND whose last non-empty line is its last step's `STEP … exit` line (job.sh's form, with a time) or that line followed by one `date` line (the brief's L90-97 form). It stands whatever its rc, is not repeated, and its result is read from the LOG, never from STATUS alone, and judged by the brief's own table.
- **CUT:** a heavy run's log without both of those. It is VOID: run it again from its start under L64 into `(old name)-r2.log`, in a NEW empty target named for the old one plus `c` (the old target is used by nothing).
- **LIGHT OUTPUT:** `tp2.log` (TP, L33's form), `scope.log` ((D), STATUS 85-86), `names.log` ((N): its result is not in STATUS; write it there from this log), `trees.log` and `difftrees.log` (the copies' comparisons, STATUS 120-131). Each stands; not repeated.
- **DATA:** `after_blind.md`, `blind_list.md`, `st1.md` (the earlier seat's drafts of STATUS text), `w_table.md` ((W)'s table, 77 lines), `list_b.txt`, `list_h.txt`, `owned.txt`, `ctl_line.txt`, `ctl_bin.bin` ((N)'s planted controls, each holding a needle), `planted_scan.txt` (the evidence scan's planted control). Each stands; the four planted or needle files go into the evidence folder only as `.hex` (L26), if at all.
- **ABSENT:** a step of the brief with no log. Do it as the brief says.
- **A file of none of these kinds, or not written by the earlier seat or you:** write its name and last two lines in STATUS and `STOP Q10: the scratch folder is not as the earlier seat's STATUS says`.
Expected by the second reader at 17:10 (confirm each): WHOLE 6 (`blind_build_h.log`, `suite.log`, `base_list_run.log`, `probe_h.log`, `stall10.log`, `stall_inline.log`; STATUS lines 15, 134, 136, 140, 142, 144); CUT 0; LIGHT OUTPUT 5; DATA 10; none of no kind.
**D. Go on** from the first step not done, in L69's order: (M) y0 to y6 on the named targets, each survivor's whole-suite run and probe; (F); (R) by hand then WHOLE; (G) steps 1-3 (no (G) run is recorded), its build and suite last. Light, beside a heavy run: (W) (read `Q/w_table.md` whole, confirm each row by your own read of the line it names, then write the table in STATUS); (N) (written from `names.log`). Results the earlier seat recorded from WHOLE logs or a LIGHT OUTPUT ((D), (S), (P), (L), (N)) count, and (E)'s run table (STATUS 90-116, a READ cell) stands; any other result with neither to show is made again.
**E. The verdict file:** keep it, append; by L273 line 1 stays `IN PROGRESS` until the VERDICT line is written last; the lines under it say two seats made the check and that the second took over at (M) y0.

## 5. Outcomes (one sentence each)
| read | outcome | what you do |
|---|---|---|
| A1 | `owner-pipe-d` as named, `main` as named | Go on. |
| A1 | `owner-pipe-d` as named, `main` another SHA | Write the line and go on: the check stays at `H` (L29, L140, RULED 7); (G) step 1 reads `MG` as it says. |
| A1 | `owner-pipe-d` another SHA or absent, or the command fails twice | Write the lines and `STOP Q10: origin is not as the check was issued`, changing nothing. |
| A2 | every folder listed, `Q/tl` with its two links and `tmp` | Go on. |
| A2 | any of these missing | Write the listing and `STOP Q10: the scratch folder is not as the earlier seat's STATUS says`, changing nothing. |
| A3 | no pid, or each gone after its `TERM` | Quote the listings and go on. |
| A3 | a pid still listed after its `TERM` | Quote both listings; L61's `-KILL` by number after 15 s applies; go on. |
| A3 | any other pid listed (a `cargo` or `rustc` included) | Quote the listing and `STOP Q10: a program of the earlier seat still runs`, stopping nothing and running nothing. |
| A3 | `~/.coagent-red` exists | `STOP Q8` as L60 says, touched by nothing. |
| B | a tree as named | Go on in it. |
| B | a tree that differs from `Q/h0` (or `Q/b0c`) otherwise | Re-make it (section 3), say so, go on. |
| B | `Q/h0` itself differs from `Q/h0c` | Use `Q/h0c` as the reference from then on, say so, go on. |
| C | WHOLE, LIGHT OUTPUT or DATA | It stands; read its result from the file; do not repeat it. |
| C | CUT | Re-run it under L64 into its `-r2` log in its new empty target; the brief's own table applies. |
| C | ABSENT | Do it as the brief says. |
| C | a file of no kind | `STOP Q10` as step C says. |

`STOP Q10` is this addendum's one new label, with the three causes named above (origin, the scratch folder, a program still running); each fires once per cause, as L276's do (counted 0 in the brief, the AFTER-BLIND and STATUS at 17:10; controls: `STOP Q1` 19 in the brief, `IN PROGRESS` 24 in STATUS). `STOP Q9` is NOT free: L276 names the lane's `STOP Q1` … `STOP Q9`. Every other label is L276's.

## 6. STATUS
Append under `## ADDENDUM-1 (the seat ended at 16:44; a new seat goes on)`: one sentence that you are a new seat under ADDENDUM-1, then A's lines, B's proofs and C's table. The last line keeps L27's forms: `IN PROGRESS: ` + what you do, `STOP Q(n)` (or `STOP Q-DISK`), or `VERDICT WRITTEN: ` + the verdict's first line.

## 7. Nothing new is granted
No push, no fetch, no install, no model run; nothing written outside `Q`, STATUS, the verdict file and its evidence folder; evidence stays in L26's form (`.hex` where L26 says). L275-283 stand whole but where section 3 says "replaced".
