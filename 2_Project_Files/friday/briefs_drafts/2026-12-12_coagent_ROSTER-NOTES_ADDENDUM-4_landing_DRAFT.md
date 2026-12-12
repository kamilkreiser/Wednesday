From Friday (the laptop coordinator), sent Sat 2026-12-12 `<HH:MM>` AEDT. Seat ROSTER-NOTES only. ADDENDUM-4 to your brief `2026-12-11_coagent_ROSTER-NOTES_brief.md`: main taken in by one merge commit, one BACKLOG entry for the third check's Major, the runs on the joined tree, your branch sent to origin, then READY FOR LANDING. After the third check's GO WITH NOTES at `8424e22b12a3de50cd2cb4b4cd54090385a6c95d`. READ WHOLE. You answer in your STATUS file and only there.

MAIN AT ISSUE: <sha filled by Friday>

## Names (each defined once; read before the rest)
In every command you type, write each name as its full value: the quoted path in full, every SHA in full 40 hex. Where this file writes `'<wt>/<rest>'`, type one quoted path: `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/<rest>'`. Never a shell variable, never `cd`, never `$(...)` or backticks.
- `<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes'` (your worktree; git write verbs in it are yours).
- `<s>` = `/private/tmp/lrn4` (this round's scratch, NEW, on the system disk). Under it: `<s>/tl` (two toolchain links; the daemon tests' run folders and the red script's logs land under `<s>/tl/tmp/`), `<s>/logs`, `<s>/h` (helpers), `<s>/mi` (the BACKLOG files and path lists), `<s>/home`, `<s>/tmpd`, and the targets `<s>/t`, `<s>/tc`, `<s>/td`, and `<s>/j` (an archive of `X`; the app's targets `<s>/j/app`, `<s>/j/root` and scratch `<s>/j/it` inside it).
- `M` = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (the merge base, already in your history). `N3` = `8424e22b12a3de50cd2cb4b4cd54090385a6c95d` (your head, the one checked). `MG` = `7034b233cfd781eec5802c97550e67fd95d0bacb` (main when the check made its trial join, "tree A"). `AL` = `4e6673a3e92e539b97cfbb142682ef680f11bb2f` (lane APP-LOCK's head, one commit on `MG`).
- `MI` = the full SHA on the MAIN AT ISSUE line. `X` = the merge commit of Step 1. `Z` = the BACKLOG commit of Step 3, the head you send. Write `X` and `Z` in full in STATUS when made, then use them in full.
- `<V>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_ROSTER_NOTES_3_verdict.md` (231 lines, 27 548 bytes, sha256 `ac6715addaf1194197e3a5430ea6b7eef5c92eb8aca795a5e0c5323046a7d390` [RAN]); `[V:n]` = its line n.
- `<this file>` = this order's full path as Friday issued it; write it in STATUS at 0a.

Tags: [RAN] = run by the drafter with git read verbs on the repository (`ls-remote`, `rev-parse`, `cat-file`, `diff`, `ls-tree`, `merge-base`, `grep`, and one `merge-tree --write-tree`, which writes objects and no ref), or Python over `cat-file` output in the drafter's scratch, with the control named. [CP] = copied, not re-made, with its source. [DR] = reasoning, unrun: confirm it. READ, NOT RUN = a literal of this order that needs a worktree or a build; nobody has run it in this form. Nobody built, merged, fetched or pushed anything for this order.

## FOR A NEW SEAT (read this first; then the rest of this file whole)
You are a NEW seat, ROSTER-NOTES, on Opus, with no memory. The lane has no pane: an earlier seat of the same name built it on 2026-12-11 and 2026-12-12 and ended at `READY FOR QA ROSTER-NOTES`. Wherever this file says "your" (brief, STATUS, head, worktree), it means the lane's, now yours. Nothing you did caused the earlier seat to end.

The facts (the drafter's reads, 18:54:25 to 19:06:33 AEDT today; Step 0 reads them again):
- STATUS `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_ROSTER_NOTES.md`: 418 lines, 97 307 bytes, last written 14:09:30 today; its last two lines are `8424e22b12a3de50cd2cb4b4cd54090385a6c95d` and `READY FOR QA ROSTER-NOTES` [RAN].
- `<wt>` exists; `rev-parse HEAD` printed `N3`, `--abbrev-ref HEAD` printed `roster-notes`, the upstream check failed (`fatal: no upstream configured for branch 'roster-notes'`); origin's `roster-notes` read `N3` at 18:55:45 [RAN]. Its porcelain was not read (Step 0 reads it).
- The earlier seat's scratch folders `/private/tmp/rn2-fd22d1` and `/private/tmp/rn3-bfbcfe` exist: read only; nothing of this round goes there, and none of their logs is a run of this round.
- `git config` in `<wt>`: `core.hooksPath`, `merge.conflictstyle`, `core.autocrlf` unset (rc 1 each); R's `.git/hooks` holds no file but samples; `check-attr -a BACKLOG.md`: `text: auto`, `eol: lf` [RAN 19:05:07].

What this means for you:
- DONE, not repeated: the brief's cut, worktree and base checks (brief :3, Item 0), Items A to G, ADDENDUM-1 (item18), ADDENDUM-2 (the first merge-in, its merge commit `5a81469bfaeec71a0f0bd689c92a70116d2258fa`, and its fix round), ADDENDUM-3 (the second fix round) and their Finals. You cut NO worktree.
- Read WHOLE, in this order, before Step 0, from `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/`: `2026-12-11_coagent_ROSTER-NOTES_brief.md` (not its `_DRAFT` or `_READ-ONCE` twins); `2026-12-12_coagent_ROSTER-NOTES_ADDENDUM-1_answer-Q4.md`; `2026-12-12_coagent_ROSTER-NOTES_ADDENDUM-2_fix-round-after-no-go.md`; `2026-12-12_coagent_ROSTER-NOTES_ADDENDUM-3_fix-round-after-second-no-go.md` (not its `_DRAFT` or `_FINAL` twins); this file; then your STATUS (the lane's memory); then `<V>` whole. Every other file there with `ROSTER-NOTES` in its name (drafts, notes, reader findings, the `QA-ROSTER-NOTES*` check papers) is the coordinator's or the check's working paper, not an order to you.

Your STATUS: a new heading `## ADDENDUM-4 (main in, one BACKLOG entry, the runs on the joined tree, READY FOR LANDING)` at its end; its first line is the output of `date '+%F %T %Z'` at the moment you open this file, then `wc -l -c` of this file; then that you read the seven files above whole (again after any compaction). While you work the last line is `IN PROGRESS: ADDENDUM-4 <step>` (every 20 minutes during a long run, with the last load read). Where this order is wrong about the code or git, the code and git win and you say so in STATUS.

## RULED BY THE COORDINATOR FOR THIS ROUND (R1 to R10)
- **R1. What binds.** Your brief and ADDENDA 1 to 3 bind except where the list "What this order overtakes" below names a line.
- **R2. Main moves.** The drafter's reads are written beside each figure. `main` will move before issue (APP-LOCK lands first, by fast-forward to `AL`; APP-NOTES probably after it). Every figure that depends on `MI` is in the list RE-MADE AT ISSUE; Step 0 re-reads origin and STOPS if `main` is not `MI` or `roster-notes` is not `N3`.
- **R3. The work.** A merge of `MI` into `roster-notes` in `<wt>` (a merge commit; no rebase, no squash, no amend, no history rewrite), the runs, one BACKLOG commit, a plain push of `roster-notes` to origin, and STATUS's last line `READY FOR LANDING ROSTER-NOTES` with `Z` in full on the line above it. You never touch `main` or any other branch. The landing on `main` is Friday's, after her own check.
- **R4. The conflict.** The one expected conflict is at the end of `BACKLOG.md` [V:140-150]: one hunk, base part empty. It is resolved from the blobs, `MI`'s file first, then your lane's bytes after `M`, byte for byte, proven by `cmp` and by the line proofs the check's `G/G.py` used. Any other conflicted path is a STOP. A copy that holds conflict markers is kept only hex-encoded (`xxd -p`), never raw.
- **R5. The BACKLOG entry.** After the join, ONE more commit appends to the end of `BACKLOG.md` the five lines between the fences at [V:191-195], byte for byte: 936 bytes, 5 lines, sha256 `096c733fd9ce2446b85682de40180ef27df426e7d9892db4bb4cab35c2b40718`, git blob `d1726d02d0e14eacc759a72e1f2b516f3326903e` [RAN twice: Python over the file's lines, and `sed -n '191,195p'` then `shasum -a 256` and `git hash-object --no-filters`; the fences at [V:190] and [V:196] are `~~~`, checked by `sed -n '190p;196p'`]. Your brief allows it: "`BACKLOG.md`, `docs/M0-OUTCOMES.md` (append only; both sides kept at a merge)" (brief :108). It holds none of never, every, only, always (brief :155) [RAN: 0 each by `\b` regex, case ignored; controls `only` 9 in your lane's BACKLOG bytes, `every` 199 in `N3`'s BACKLOG]. Its date `2026-12-12` stays as written on any day (the rule of ADDENDUM-3 departure (8), carried; brief :157's `date +%F` does not apply to it).
- **R6. No product line.** No file under any `src/`, no `build.rs`, no test file, no script, no `Cargo.toml` or lock file is edited by you. The Major's fix is its own lane. The verdict's Notes 2 to 9 [V:179-186] are not acted on here.
- **R7. The runs.** After the join: your roster, proto and crypto suites whole; `fmt --check`; clippy with a FRESH target [V:185, Note 8]; the red script whole; the daemon's suite; and every other crate built on the roster that `MI` changes against `M`, as `deps.py` (Step 0d) lists it. After the BACKLOG commit nothing runs again: no file under `crates/`, `apps/` or `scripts/` reads `BACKLOG.md` [RAN: `git grep -n -E '"[^"]*BACKLOG[^"]*"'` over `crates apps scripts` at `AL` and at `N3`: one hit each, an `#[ignore = "... see BACKLOG"]` text (`crates/coagent-daemon/tests/gate/gr3.rs:730`); control: the same form for `DAEMON.md` finds `la_wrap.rs`], and Step 3 proves that `Z` differs from `X` in `BACKLOG.md` alone.
- **R8. The machine.** Other seats work on this Mac (checks of KNOWN-TOOLS, OWNER-PIPE-D, AUDIT-NOTES; the DAEMON-LEFTOVERS lane; Friday's own check under `/private/tmp/mcal`). Your scratch is `<s>` only; your processes are named by pid or by `<s>`; the "Machine rules" below bind.
- **R9. The record.** ADDENDUM-3's record rules (its :32-39) bind every step, with the log folder `<s>/logs`. Times are copied from `date` output, never typed.
- **R10. Never in this order:** a step on `main`; a message to a person; an install; anything outside the project folder and `<s>`.

## What this order overtakes (each line named; the rest of the brief and ADDENDA 1 to 3 binds)
- Brief :3, the last-line forms `IN PROGRESS`, `STOP Q<n>`, `READY FOR QA ROSTER-NOTES`, and Final (g) (:175): this round's last line is `READY FOR LANDING ROSTER-NOTES`, with `Z` in full alone on the line above it.
- Brief :108-109 (Owned, Forbidden): bind. Main's changes to forbidden paths (`Cargo.lock`, `crates/coagent-daemon/**`, `docs/DAEMON.md`, `docs/SCANNER.md`, `scripts/red-controls-daemon.sh`, `apps/desktop/Cargo.lock` for `AL` [RAN]) enter ONLY by the merge and are proven to be `MI`'s bytes (Step 1e, Step 4).
- Brief :110-143 (protected sha256): bind, except `Cargo.lock`, which at `X` and `Z` must be `MI`'s blob. At `N3` all 30 equal; at `AL` and at `MG`, 29 equal and `Cargo.lock` differs (sha256 `5b32e2be98b6469b02580aa8d9b074e638459e0d05a816a880a6b60eaed68869` at `AL`) [RAN]. `head -218 crates/coagent-roster/tests/api_stability.rs` sha256 `c5d8ee6b30ba17c70fc71a8f6d461b5824749ec428a64439b731730b71870b05` at `N3` and `AL` [RAN].
- Brief :147 (heavy runs) and ADDENDUM-2 :217 and ADDENDUM-3 :29 (slot rules): replaced by the slot rule under "Machine rules" (same 8.00 load gate; the floors there).
- Brief :149 "If `origin/main` moves after your cut, do NOT merge it in" and ADDENDUM-3 departure (2) ("no merge-in and no fetch"): this IS the merge-in addendum; ONLY `MI` is taken in, by its full SHA; no fetch (`MI` must already be an object in the clone, Step 0c (4)); `audit-notes` is not taken in.
- Brief :152 (fixtures under `coagent/tools/tmp/rn/`) and ADDENDUM-3 departure (3) (`<rn3>`): this round's scratch is `<s>`.
- Brief :158 (how often each stop fires; the red script at most twice): this order's STOP labels below; the red script runs ONCE.
- Brief section 6 (:161-166): `<base>...HEAD` is replaced by lists between two named commits (Step 1e, Step 4); the differential, the planted loosenings and the `pub` grep are not re-run: the roster, proto and crypto trees at `X` and `Z` are `N3`'s by tree id (Step 1e), which the check graded [V:26-36].
- Brief section 7 Final (b) to (e) (:170-173) and ADDENDUM-3 Closing and Final (:338-343, :421-424): replaced by Steps 2 to 5. Brief :170's `scripts/check.sh` and the release property are not run.
- ADDENDUM-2 Item 1 (its first merge-in) and its folder `<rn2>/merge`: not repeated; this round's merge-in files live in `<s>/mi`.

## STOP labels
Your brief names Q1 to Q4, ADDENDUM-1 Q3 and Q4, ADDENDUM-2 Q1 to Q8, ADDENDUM-3 Q1 to Q12, your STATUS Q1 to Q12; none higher, and no word label (`Q-` followed by letters) in any of the five [RAN 18:55:11: Python `re.findall(r'\bQ(\d+)\b')` over each file; control: the same program over `2026-12-12_coagent_APP-NOTES_ADDENDUM-5_landing_FINAL.md` finds Q1 to Q13 and `Q-DISK` (3)]. This order adds seven: **Q13** = Step 0 not as named; **Q14** = the merge-in (Step 1) not as named; **Q15** = a run of Step 2 not as named; **Q16** = the BACKLOG commit (Step 3) not as named; **Q17** = a scope or names proof (Step 4) not as named; **Q18** = a disk floor met; **Q19** = the send or its read-back (Step 5) not as named. Each STOP is a question on STATUS's last line, its cause on the line above. The same cause after an answer: `STOP Q<n> AGAIN`. On any STOP: a run already going is let finish and written; then no edit, `add`, commit, `merge --abort`, reset, fetch, push or force; remove nothing; wait.

## RE-MADE AT ISSUE (every figure that depends on `MI`; Friday re-makes each on the repository with read verbs once `MI` is known, and writes the result into the step named. `<repo>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'`; `<deps.py>` and `hunks.py` = the DEPS and HUNKS blocks of this file taken by the block rule into Friday's scratch. The drafter's value is for `MI` = `AL` [RAN] unless marked)
1. `main_paths.txt` and its length (0d): `git -C '<repo>' diff --name-only 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac <MI>` (for `AL`: 10 lines, listed at 0d). Shared with your 17: `LC_ALL=C comm -12` of the two lists, `BACKLOG.md` alone.
2. `deps.py`'s list (0d): `python3 -B -I <deps.py> '<repo>' 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac <MI>` (for `AL`: coagent-app and coagent-daemon).
3. `MI`'s `BACKLOG.md` length and the figures built on it (1c, 1d, 3a): `git -C '<repo>' cat-file -s <MI>:BACKLOG.md` and `git -C '<repo>' rev-parse <MI>:BACKLOG.md` (for `AL`: 469 585 bytes, `90bbafbf6b15f2f6e48f92d6b984553cb3f28173`). `X`'s file is that length plus 14 970; `Z`'s, plus 936 more.
4. The tree ids (1e, 3b): for `AL`, `X^{tree}` `d2ede64a0cb3d8665e777aea12b930f2acd8c886`, `Z^{tree}` `28f42bd8b1c51ea8f0c56f09cfaa57a4a9127ae7` [RAN by a tree-hash function whose control reproduced `rev-parse <c>^{tree}` of `M`, `N3`, `MG` and `AL`, and which gives for `MG` the check's tree A, `29a624be62cadc25231d3c3350e845ca76d26faa`, exactly].
5. The conflict's hunk (1b): `git -C '<repo>' -c merge.conflictStyle=diff3 merge-tree --write-tree --name-only 8424e22b12a3de50cd2cb4b4cd54090385a6c95d <MI>`, then `hunks.py` over `cat-file blob <tree>:BACKLOG.md` through a pipe, never stored raw (for `AL`: one hunk at line 2447, lane side 73 lines, base part 0, main side 32 lines, at the end of the file; 4 marker lines).
6. The expected-figure conditions of Step 2 (2e, 2f): `git -C '<repo>' diff --name-only 7034b233cfd781eec5802c97550e67fd95d0bacb <MI> -- crates docs scripts Cargo.lock Cargo.toml` (for `AL`: nothing; control `M AL`: 8 names) and `git -C '<repo>' diff --name-only 4e6673a3e92e539b97cfbb142682ef680f11bb2f <MI> -- apps crates Cargo.lock Cargo.toml` (for `AL`: nothing; control `MG AL`: `apps/desktop/Cargo.lock`). If `MI` is APP-NOTES's landed head, Friday adds to 2f's table the row for that `apps` tree and the app figure that seat's STATUS wrote.
For `MI` = APP-NOTES's landed head [DR, from the APP-NOTES landing order's Step 2a: its `BACKLOG.md` 477 029 bytes, 2 514 lines]: `X`'s file 491 999 bytes, 2 587 lines; `Z`'s 492 935 bytes, 2 592 lines.

## Machine rules
- **Start form** of every cargo command (ADDENDUM-3 :25, with this round's names; `--offline` added as the check did [CP: `QA-ROSTER-NOTES-3_check_brief.md:67`]):
  `COAGENT_TOOLS='/private/tmp/lrn4/tl' CARGO_TARGET_DIR='<the target named>' RUSTUP_TOOLCHAIN=1.100.0 bash -c ". '<tree>/scripts/env.sh' && cargo <subcommand> --manifest-path '<tree>/Cargo.toml' <cargo arguments> -- <test arguments>"`
  `<tree>` is `<wt>` or `/private/tmp/lrn4/j`; `--manifest-path` right after the subcommand; no test arguments: drop `-- <test arguments>`. `scripts/env.sh` keeps a `CARGO_TARGET_DIR` already set [READ `N3:scripts/env.sh:21`]. No variable named `COAGENT_RED`, `COAGENT_RED_ROSTER` or `COAGENT_RED_PAIR` set by you; quote `env | /usr/bin/grep -c COAGENT_RED` (0) once at 0b.
- **Slot rule, before each heavy run** (2b, 2c, 2d, 2e's two, 2f's app build and root build), in its own log:
  `{ date '+%F %T %Z'; bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh; df -g /Volumes/Laptop-DEV /private/tmp; uptime; sleep 20; uptime; date '+%F %T %Z'; } > /private/tmp/lrn4/logs/slot-<step>-<n>.log 2>&1`
  [CP: the form of the APP-NOTES landing order's "Machine rules", without its settings sums; READ, NOT RUN]. If your shell tool refuses a foreground `sleep`, run the same command in its background mode and read the log when it ends (not a STOP). Quote the job count (a record, not a gate: ADDENDUM-2 departure (4)) and both `df` lines. **Floors:** `/Volumes/Laptop-DEV` Available 5 or less (your lane's floor, ADDENDUM-3 :29), or `/private/tmp` (the `/System/Volumes/Data` line) Available below 12 (new here: four targets and the app's two live on it; the check's one join with its mutants took 6.5 GiB [V:231]): `STOP Q18: <disk> <n> GiB, at the floor` and start nothing. They read 31 and 32 at 18:58:47 [RAN]. Both 1-minute loads below 8.00: start. Else write the wait in STATUS yourself, run `{ date '+%F %T %Z'; sleep 300; date '+%F %T %Z'; } > /private/tmp/lrn4/logs/wait-<step>-<n>.log 2>&1` (background mode if refused in the foreground), and make the slot log again under the next `<n>` (never a STOP). The load read 8.12 at 18:58:47 [RAN]: expect waits. One heavy run of yours at a time.
- **Your processes only.** After 2e and 2f each: `/bin/ps -axo pid=,command= | /usr/bin/grep -F '/private/tmp/lrn4/'`, quoted (its own grep line excepted). A `coagentd`, `coagent` or `coagent-mcp` pid it names is stopped with `/bin/kill -TERM <pid>`, then listed again. Never a pattern by program name; a process you did not start is never yours to stop.
- **Names.** No file or folder name you write holds any of the words merge, push, start, deploy, continue, resume, archive, begin, proceed. The red script names its own row logs under `/private/tmp/lrn4/tl/tmp/m3-roster/red/` from its rows' names and targets (`<name>.<target>.log`, script :189 at `N3`), and some hold `start` (7 row lines at `N3` name a control or a target holding it, for example the target `deputy_start` [RAN]): you leave them where the script writes them, copy none and name none in a command.
- **Case.** Your brief and ADDENDA 1 to 3 hold no case-sensitivity rule [RAN: `/usr/bin/grep -i -E 'case-sensitive|case sensitive|case-insensitive'` over the four: 0 lines; control: `case` 9 lines in the brief]; none is added.
- **Sockets.** The daemon tests make their run folders under `$COAGENT_TOOLS/tmp/m1-daemon/<8 hex>/` and the socket at `<run>/<name>/ipc/daemon.sock` [READ `AL:crates/coagent-daemon/tests/common/mod.rs:26-28`, `:131-132`]; macOS allows 103 bytes [READ `AL:crates/coagent-daemon/src/engine.rs:90-91`]. `/private/tmp/lrn4/tl` is 20 characters, the length of the check's `/private/tmp/r3qa/tl`, under which the daemon suite passed on tree A [V:149]. The app's `COAGENT_TEST_SCRATCH` `/private/tmp/lrn4/j/it` is 22 bytes and `<folder>` `lrn4/j` 6 characters, under the README's 32 and 16 [READ `AL:apps/desktop/README.md:100`].
- **Helpers** under `/private/tmp/lrn4/h`, run as `python3 -B -I`, each taken from this file by the block rule: the lines strictly between a line `~~~ <TAG>` and the next line that is exactly `~~~`, each with its newline, taken with `sed -n '<first>,<last>p' '<this file>' > /private/tmp/lrn4/h/<name>` after you print the fence lines with `/usr/bin/grep -n -E '^~~~' '<this file>'`; then `shasum -a 256` of each must print the value given with it.

## Step 0 (before any merge)
- 0a. `date '+%F %T %Z'`; `ls /private/tmp | /usr/bin/grep -c '^lrn4'` must print 0 (it did at 18:58:47 [RAN]; control `'^r3qa'` printed 1); any other: `STOP Q13: /private/tmp/lrn4 exists`. Then `mkdir /private/tmp/lrn4`, then `mkdir /private/tmp/lrn4/tl /private/tmp/lrn4/logs /private/tmp/lrn4/h /private/tmp/lrn4/mi /private/tmp/lrn4/home /private/tmp/lrn4/tmpd /private/tmp/lrn4/j`, then `ln -s '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/cargo' /private/tmp/lrn4/tl/cargo` and `ln -s '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/rustup' /private/tmp/lrn4/tl/rustup`; quote `ls -la /private/tmp/lrn4/tl`. Write the three helpers (block rule) and quote their sha256.
- 0b. In one log: `COAGENT_TOOLS='/private/tmp/lrn4/tl' RUSTUP_TOOLCHAIN=1.100.0 bash -c ". '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/scripts/env.sh' && command -v cargo && rustc -V"` (it must print `/private/tmp/lrn4/tl/cargo/bin/cargo` and `rustc 1.100.0 (0ef1bc386 2026-11-09)` [CP V:18]) and `env | /usr/bin/grep -c COAGENT_RED` (0).
- 0c. In one log: `date '+%F %T %Z'`; `git -C '<wt>' ls-remote origin refs/heads/main refs/heads/roster-notes`; `git -C '<wt>' rev-parse HEAD`; `git -C '<wt>' rev-parse --abbrev-ref HEAD`; `git --no-optional-locks -C '<wt>' status --porcelain`; `echo porcelain-end`; `git -C '<wt>' rev-parse --abbrev-ref roster-notes@{upstream}` (it must fail; quote it); `git -C '<wt>' cat-file -t <MI>`; `git -C '<wt>' merge-base 8424e22b12a3de50cd2cb4b4cd54090385a6c95d <MI>`; `date '+%F %T %Z'`. Lay them in this order; the first unlike stops you: (1) origin's `main` not `MI`: `STOP Q13: main is <sha>, not MAIN AT ISSUE; take in which?`; (2) origin's `roster-notes` or `HEAD` not `N3`, the branch not `roster-notes`, or an upstream printed: `STOP Q13: <what differs>`; (3) a line between the porcelain and `porcelain-end`: `STOP Q13: the worktree is not clean (quoted)`; (4) `cat-file` not `commit`: `STOP Q13: MAIN AT ISSUE is not in the clone; fetch it?`; (5) merge-base not `M`: `STOP Q13: merge-base is <sha>, not M`. [RAN at 18:55:45-18:56:11 for `AL`: every line as named; porcelain not read.]
- 0d. In one log, by program: `git -C '<wt>' diff --name-only 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac 8424e22b12a3de50cd2cb4b4cd54090385a6c95d > /private/tmp/lrn4/mi/lane_paths.txt` (17 lines [RAN]: `BACKLOG.md`, `crates/coagent-proto/src/envelope.rs`, `crates/coagent-roster/build.rs`, `crates/coagent-roster/src/deputy.rs`, `crates/coagent-roster/src/deputy_intake.rs`, `crates/coagent-roster/src/intake.rs`, `crates/coagent-roster/src/lib.rs`, `crates/coagent-roster/src/proposal.rs`, `crates/coagent-roster/tests/deputy_admission.rs`, `crates/coagent-roster/tests/deputy_intake.rs`, `crates/coagent-roster/tests/deputy_props.rs`, `crates/coagent-roster/tests/rn_evidence.rs`, `crates/coagent-roster/tests/rn_item13_starter.rs`, `crates/coagent-roster/tests/rn_observer_list.rs`, `crates/coagent-roster/tests/rn_removed_keys.rs`, `docs/ROSTER.md`, `scripts/red-controls-roster.sh`); `git -C '<wt>' diff --name-only 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac <MI> > /private/tmp/lrn4/mi/main_paths.txt` (for `AL`, 10 lines [RAN]: `BACKLOG.md`, `Cargo.lock`, `apps/desktop/Cargo.lock`, `crates/coagent-daemon/Cargo.toml`, `crates/coagent-daemon/build.rs`, `crates/coagent-daemon/src/gate.rs`, `crates/coagent-daemon/tests/sw_scan.rs`, `docs/DAEMON.md`, `docs/SCANNER.md`, `scripts/red-controls-daemon.sh`); `LC_ALL=C comm -12 /private/tmp/lrn4/mi/lane_paths.txt /private/tmp/lrn4/mi/main_paths.txt`, quoted: exactly `BACKLOG.md` [RAN for `AL`; `LC_ALL=C sort -c` silent on both lists]; any other shared path: `STOP Q13: main changes <path>, which your branch changes too; take it in how?`. Then `python3 -B -I /private/tmp/lrn4/h/deps.py '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes' 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac <MI>`, quoted whole: its `RUN` lines decide 2e and 2f; its `control:` line must end `equal True` (else `STOP Q13: deps.py control`). For `AL` [RAN 19:06:07]: `RUN coagent-app apps/desktop/src-tauri`, `RUN coagent-daemon crates/coagent-daemon`, `count 2`, control equal True; controls of the program: `M` against itself prints `count 0`; `audit-notes` (`77bac8fe342578f5c97a4aa2c2ad16d639d9a031`) prints four `RUN` lines (app, audit, audit-host, daemon), so the transitive walk fires. Then `git -C '<wt>' diff --name-only 7034b233cfd781eec5802c97550e67fd95d0bacb <MI> -- crates docs scripts Cargo.lock Cargo.toml` and `git -C '<wt>' diff --name-only 4e6673a3e92e539b97cfbb142682ef680f11bb2f <MI> -- apps crates Cargo.lock Cargo.toml`, each quoted (for `AL` both print nothing [RAN]): they choose the rows of 2e and 2f.

The dependants program (it reads git only; `RUN` = a package built on the roster, other than roster, proto and crypto, whose dependency closure holds a package that `MI` changes against `M`, by its files or by its lock entries):
~~~ DEPS
import subprocess, sys, re, posixpath
# deps.py <repo> <base> <head>: the packages built on coagent-roster that <head> changes against <base>
repo, base, head = sys.argv[1], sys.argv[2], sys.argv[3]
def git(*a):
    return subprocess.run(['git', '-C', repo, *a], capture_output=True, check=True).stdout.decode()
paths = [p for p in git('diff', '--name-only', base, head).split('\n') if p]
mans = [p for p in git('ls-tree', '-r', '--name-only', head).split('\n')
        if p.endswith('Cargo.toml') and (p.startswith('crates/') or p.startswith('apps/'))]
pkg = {}
for m in mans:
    t = git('show', head + ':' + m)
    nm = re.search(r'^\[package\][^\[]*?^name\s*=\s*"([^"]+)"', t, re.M | re.S)
    if not nm:
        continue
    d = posixpath.dirname(m)
    deps = set()
    sec = None
    for line in t.split('\n'):
        s = line.strip()
        if s.startswith('['):
            sec = s
            continue
        if sec and re.search(r'dependencies\]$', sec):
            mm = re.match(r'^([A-Za-z0-9_-]+)\s*=\s*\{[^}]*\bpath\s*=\s*"([^"]+)"', s)
            if mm:
                deps.add(posixpath.normpath(posixpath.join(d, mm.group(2))))
    pkg[d] = (nm.group(1), deps)
name_of = {d: v[0] for d, v in pkg.items()}
def closure(d, seen=None):
    seen = set() if seen is None else seen
    if d in seen:
        return seen
    seen.add(d)
    for x in pkg.get(d, ('', set()))[1]:
        closure(x, seen)
    return seen
lock_changed = set()
for lk in ('Cargo.lock', 'apps/desktop/Cargo.lock'):
    if lk in paths:
        new = git('show', head + ':' + lk)
        old = git('show', base + ':' + lk)
        def blocks(t):
            out = {}
            for b in t.split('[[package]]')[1:]:
                n = re.search(r'^name = "([^"]+)"', b, re.M)
                v = re.search(r'^version = "([^"]+)"', b, re.M)
                if n:
                    out[(n.group(1), v.group(1) if v else '')] = b
            return out
        o, n = blocks(old), blocks(new)
        for k in set(o) | set(n):
            if o.get(k) != n.get(k):
                lock_changed.add((lk, k[0]))
changed = {d for d in pkg if any(p.startswith(d + '/') for p in paths)}
changed |= {d for d in pkg for (lk, n) in lock_changed if name_of[d] == n}
roster = 'crates/coagent-roster'
core = {'crates/coagent-roster', 'crates/coagent-proto', 'crates/coagent-crypto'}
print('paths', len(paths))
print('packages read', len(pkg))
print('lock entries changed', sorted(lock_changed))
print('packages changed', sorted(name_of[d] for d in changed))
built_on = sorted(d for d in pkg if roster in closure(d) and d != roster)
print('built on the roster', [name_of[d] for d in built_on])
hit = [d for d in built_on if d not in core and closure(d) & changed]
for d in hit:
    print('RUN', name_of[d], d, 'because', sorted(name_of[x] for x in closure(d) & changed))
print('count', len(hit))
lk = git('show', head + ':Cargo.lock')
direct_lock = sorted(re.search(r'^name = "([^"]+)"', x, re.M).group(1) for x in lk.split('[[package]]')[1:] if '"coagent-roster"' in x.split('dependencies = [', 1)[-1] and re.search(r'^name = "([^"]+)"', x, re.M).group(1) != 'coagent-roster')
direct_man = sorted(name_of[d] for d in pkg if roster in pkg[d][1] and d.startswith('crates/'))
print('control: direct dependants by Cargo.lock', direct_lock, 'by the manifests', direct_man, 'equal', direct_lock == direct_man)
~~~
`deps.py` sha256: `058277008a413365333138b1f80becc4f587068873c16d9fc9e4ec54df99495c` (71 lines; this file's lines 88-158 [RAN]).

| Result in Step 0 (first row that matches) | What you do |
|---|---|
| A count, a link, `rustc -V` or a helper's sha256 not as named | Write `STOP Q13` with the lines quoted. |
| A line of 0c unlike, in the order 0c gives | Write the STOP of 0c's first unlike line. |
| `comm -12` prints a path other than `BACKLOG.md`, or `deps.py`'s control is not `equal True` | Write the STOP 0d names. |
| Everything as named | Go to Step 1. |

## Step 1. Main in: one merge commit
- 1a. In one log: `git -C '<wt>' -c merge.conflictStyle=diff3 merge --no-ff -m "Take main in; BACKLOG.md: main's file first, then this branch's additions" <MI>`; `git -C '<wt>' diff --name-only --diff-filter=U`; `git -C '<wt>' log -1 --format='%H %P'`; `/usr/bin/grep -c -E '^(<<<<<<<|\|\|\|\|\|\|\||=======$|>>>>>>>)' '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/BACKLOG.md'`; each quoted [READ, NOT RUN; the `-c` gives the base part, as `G.py` line 10 did; for `AL` the drafter's `merge-tree` with the same option gave one conflicted path, `BACKLOG.md`, and 4 marker lines [RAN 19:05:30]].

| Outcome at 1a (first row that matches) | What you do |
|---|---|
| The merge exits 0, the list is empty and `HEAD` is a new commit whose parents are `N3` then `MI` | Make 1c's files and run 1d's proofs on the committed file with no rewrite, no `add` and no commit, then go to 1e if all are as named and write `STOP Q14: BACKLOG merged by git without a conflict as <blob>; resolve how?` if any is not. |
| The list names any path other than `BACKLOG.md`, alone or beside it | Resolve, abort and commit nothing, and write `STOP Q14: conflict in <each path>; resolve how?`. |
| The list is exactly `BACKLOG.md` and the marker count is 4 | The expected case: go to 1b. |
| The list is exactly `BACKLOG.md` and the marker count is not 4 | Resolve nothing and write `STOP Q14: BACKLOG.md holds <n> marker lines; resolve how?`. |
| Any other result (the merge refused, an empty list with no new commit, other parents) | Write `STOP Q14` with git's lines whole. |

- 1b. The conflicted file, recorded and never kept raw, in one log: `xxd -p '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/BACKLOG.md' > /private/tmp/lrn4/mi/BACKLOG.conflicted.hex`; `shasum -a 256 '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/BACKLOG.md'`; `python3 -B -I /private/tmp/lrn4/h/hunks.py '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/BACKLOG.md'`. Expected for `AL` [RAN on the `merge-tree` blob through a pipe]: `hunks 1`; `hunk at line 2447: lane side 73 lines, base part 0, main side 32 lines, last line of the file: True` (for `MG` the check saw the same hunk, 73 against 27 [V:145]). For another `MI`: one hunk, base part 0, lane side 73, at the end. Unlike: `STOP Q14: the conflict is not one hunk at the end with an empty base (quoted)`.
~~~ HUNKS
import sys
# hunks.py <conflicted file>: each conflict hunk as (line of <<<<<<<, lane lines, base lines, main lines)
L = open(sys.argv[1], 'rb').read().split(b'\n')
h = []; i = 0
while i < len(L):
    if L[i].startswith(b'<<<<<<< '):
        a = i + 1
        x = next((k for k in range(a, len(L)) if L[k].startswith(b'||||||| ')), None)
        y = next(k for k in range(a, len(L)) if L[k] == b'=======')
        z = next(k for k in range(y, len(L)) if L[k].startswith(b'>>>>>>> '))
        h.append((i + 1, (x if x is not None else y) - a, (y - x - 1) if x is not None else 'no base marker', z - y - 1, z + 1 == len(L) - 1))
        i = z + 1
    else:
        i += 1
print('hunks', len(h))
for t in h:
    print('hunk at line %d: lane side %d lines, base part %s, main side %d lines, last line of the file: %s' % t)
~~~
`hunks.py` sha256: `380c303f93cfa5dc5c609e022dd76677c70228b5be605afa9e2092f54155a39f` (17 lines; this file's lines 182-198 [RAN]).
- 1c. The resolution, from the blobs, never from the conflicted file, in one log: `git -C '<wt>' cat-file blob "<MI>:BACKLOG.md" > /private/tmp/lrn4/mi/MI_BACKLOG.md`; `git -C '<wt>' cat-file blob "8424e22b12a3de50cd2cb4b4cd54090385a6c95d:BACKLOG.md" > /private/tmp/lrn4/mi/N3_BACKLOG.md`; `git -C '<wt>' cat-file blob "1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac:BACKLOG.md" > /private/tmp/lrn4/mi/M_BACKLOG.md`; `tail -c +462495 /private/tmp/lrn4/mi/N3_BACKLOG.md > /private/tmp/lrn4/mi/lane_block.bin`; `head -c 462494 /private/tmp/lrn4/mi/MI_BACKLOG.md > /private/tmp/lrn4/mi/MI_head.bin`; `cmp /private/tmp/lrn4/mi/MI_head.bin /private/tmp/lrn4/mi/M_BACKLOG.md` (silent: `M`'s file is a byte prefix of `MI`'s); `wc -l -c` of the four `.md`/`.bin` files and `git -C '<wt>' hash-object --no-filters /private/tmp/lrn4/mi/lane_block.bin`; then `cat /private/tmp/lrn4/mi/MI_BACKLOG.md /private/tmp/lrn4/mi/lane_block.bin > '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/BACKLOG.md'`. Expected [RAN, `cat-file` and the same `tail`, `cat` in the drafter's scratch]: `M_BACKLOG.md` 462 494 bytes, 2 446 lines; `N3_BACKLOG.md` 477 464, 2 519; `lane_block.bin` **14 970 bytes, 73 lines, blob `71447cc66197d328e9ff14d50663bf09ff870d81`**; `MI_BACKLOG.md` for `AL` 469 585, 2 478 (RE-MADE AT ISSUE item 3). Unlike: `STOP Q14`.
- 1d. Proofs before staging, in one log, each quoted: `head -c <len MI> '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/BACKLOG.md' > /private/tmp/lrn4/mi/R_head.bin` and `cmp /private/tmp/lrn4/mi/R_head.bin /private/tmp/lrn4/mi/MI_BACKLOG.md`: silent; `tail -c +<len MI plus 1> '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/BACKLOG.md' > /private/tmp/lrn4/mi/R_tail.bin` and `cmp /private/tmp/lrn4/mi/R_tail.bin /private/tmp/lrn4/mi/lane_block.bin`: silent (for `AL`: `head -c 469585`, `tail -c +469586`); control: `cmp /private/tmp/lrn4/mi/R_tail.bin /private/tmp/lrn4/mi/MI_BACKLOG.md` prints a difference; never `cmp -n`. The marker grep of 1a over `<wt>`'s `BACKLOG.md`: 0. The line proofs of the check's `G.py` (its lines 58-66, with the diff3 base marker added): `python3 -B -I /private/tmp/lrn4/h/gproofs.py /private/tmp/lrn4/mi/M_BACKLOG.md /private/tmp/lrn4/mi/MI_BACKLOG.md /private/tmp/lrn4/mi/N3_BACKLOG.md '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/BACKLOG.md'`: its last line `ALL PROOFS HOLD`, and its three controls each with a `False` [RAN for `AL` on the same bytes: six True; controls as `G_A.log` lines 22-24 show them]. `git -C '<wt>' hash-object BACKLOG.md` and `wc -l -c`: for `AL` **484 555 bytes, 2 551 lines, `ee3e37cc1d911c5b0df3e6065f92c36fe0411e01`** [RAN]. (For `MG` the same method gives 483 493 bytes, 2 546 lines, `e7b866b5fb66a2243398283349bc7ab528313214`, the BACKLOG of the check's tree A byte for byte [RAN; control: the lane block first, then `MG`'s file: unequal].) Any unlike: do not stage; `STOP Q14`. All as named: `git -C '<wt>' add BACKLOG.md`, then `git -C '<wt>' commit -m "Take main in; BACKLOG.md: main's file first, then this branch's additions"`.
~~~ GPROOFS
import sys, re
# gproofs.py <base> <main side> <lane side> <resolved>: the line proofs of the check's G.py (cmp-free)
B, O, S, T = [open(p, 'rb').read() for p in sys.argv[1:5]]
def sub(a, b):
    it = iter(b)
    return all(x in it for x in a)
def proofs(t):
    l = t.split(b'\n'); b_, o_, n_ = [x.split(b'\n') for x in (B, O, S)]; sides = set(o_) | set(n_)
    return dict(marker=not any(re.match(rb'^(<<<<<<<|\|\|\|\|\|\|\||=======$|>>>>>>>)', x) for x in l),
                base=sub(b_, l), main=sub(o_, l), lane=sub(n_, l), lines=all(x in sides for x in l),
                count=len(l) == len(b_) + (len(o_) - len(b_)) + (len(n_) - len(b_)))
p = proofs(T)
print('resolved lines', T.count(b'\n'), 'proofs', p)
l = T.split(b'\n'); bl = set(B.split(b'\n'))
u = next(x for x in O.split(b'\n') if x and l.count(x) == 1 and x not in bl)
d = list(l); d.remove(u)
print('control, a line of the main side dropped', proofs(b'\n'.join(d)))
print('control, a foreign line', proofs(T + b'zz foreign\n'))
print('control, a marker', proofs(T + b'<<<<<<< x\n')['marker'])
print('ALL PROOFS HOLD' if all(p.values()) else 'PROOF FAILS')
~~~
`gproofs.py` sha256: `6eb2890640fc45aa06a4a4e6eb3bdf2e094cd5d44ec44e126ca7e23fc6872f26` (20 lines; this file's lines 204-223 [RAN]).
- 1e. **Proofs at `X`** (one log, each quoted; `X` in full in STATUS first): (i) `git -C '<wt>' log -1 --format='%H %P%n%B'`: parents `N3` then `MI`, the 1d message (another line only your tool's `Co-Authored-By:` trailer). (ii) Every path that differs from main is your lane's, and every one of them: `git -C '<wt>' diff --name-only <MI> <X> > /private/tmp/lrn4/mi/x_over_main.txt`, `cmp` with `lane_paths.txt`: silent. (iii) Every path that differs from your head is main's, and nothing else (this catches an owned file other than `BACKLOG.md` changed inside the merge commit): `git -C '<wt>' diff --name-only 8424e22b12a3de50cd2cb4b4cd54090385a6c95d <X> > /private/tmp/lrn4/mi/x_over_n3.txt`, `cmp` with `main_paths.txt`: silent. Control for (ii) and (iii): `cmp /private/tmp/lrn4/mi/lane_paths.txt /private/tmp/lrn4/mi/main_paths.txt` prints a difference. (iv) `git -C '<wt>' rev-parse <X>:crates/coagent-roster <X>:crates/coagent-proto <X>:crates/coagent-crypto <X>:scripts/red-controls-roster.sh <X>:docs/M0-OUTCOMES.md` prints `22fa04a8984949d985b5e986671cbcb90203ea07`, `17f95b5f8baf73fd61af16ba99330deaf25bf3e8`, `c7d539fd35e48b28da0f24d46bf071c3b8675379`, `e6665a590ae98abf6dc7a45ce7eaeebdbfead288`, `271313ecb3c407f66de7545a0b35659eab3545af` (= `N3`'s each; the last also `AL`'s [RAN]); `git -C '<wt>' rev-parse <X>:Cargo.lock <MI>:Cargo.lock` two equal lines (`ea46eba924903eaa4a40ab3c12b7163ae798b31b` for `AL` [RAN]); control: `git -C '<wt>' rev-parse 8424e22b12a3de50cd2cb4b4cd54090385a6c95d:Cargo.lock` prints `bc4b0a864edbca0f763da1838da451211afc7fcd`, unlike. (v) `git -C '<wt>' rev-parse "<X>^{tree}" <X>:crates`: for `AL`, `d2ede64a0cb3d8665e777aea12b930f2acd8c886` and `a9c54498fe532ae6d4372546d15d91dd04b06e2e` [RAN; the `crates` id is the check's tree A's]. (vi) porcelain: no line. Any unlike: `STOP Q14`.

## Step 2. The runs at `X` (each in its own log, in the record rules' braces form, `rev-parse HEAD` = `X`, porcelain empty)
| Run | Command (start form) | Expected, and where it comes from |
|---|---|---|
| 2a fmt (light) | `cargo fmt --manifest-path '<wt>/Cargo.toml' --all --check`, target `/private/tmp/lrn4/t` | `exit=0` [CP: V:73 at `N3`; main's files at `MI` are not graded by anyone: DR] |
| 2b clippy, FRESH target (heavy) | `cargo clippy --manifest-path '<wt>/Cargo.toml' -p coagent-roster -p coagent-proto --all-targets --locked --offline -- -D warnings`, target `/private/tmp/lrn4/tc` (empty at start) | `exit=0`, and `Compiling` or `Checking` lines naming `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/crates/coagent-roster` (a log with none is VOID: Note 8, V:185) [CP: V:74] |
| 2c suites (heavy) | `cargo test --manifest-path '<wt>/Cargo.toml' -p coagent-roster -p coagent-proto -p coagent-crypto --locked --offline --no-fail-fast`, target `/private/tmp/lrn4/t` | 40 `test result:` lines, **359 passed, 0 failed, 0 ignored** (roster 268, proto 7, crypto 84) [CP: V:75 at `N3`; V:149 on tree A, whose three crate trees are `X`'s by 1e (iv)] |
| 2d red script WHOLE, once (heavy) | `COAGENT_TOOLS='/private/tmp/lrn4/tl' CARGO_TARGET_DIR='/private/tmp/lrn4/t' RUSTUP_TOOLCHAIN=1.100.0 bash '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/scripts/red-controls-roster.sh'` [CP: ADDENDUM-3 :342] | `rows: 122`, 122 `RED`, 0 `NOT-RED`; `equivalence rows: 4`, 4 `GREEN`, with the two `property:` lines of [V:88] word for word; release refused; unknown name refused; `GREEN: 268 tests ok`; `ROSTER RED CONTROLS OK`; `exit=0`; every binary path in `/private/tmp/lrn4/tl/tmp/m3-roster/red/green.log` under `/private/tmp/lrn4/t/`; `shasum -a 256 '<wt>/Cargo.lock'` equal before and after [CP: V:88, 323 s] |
| 2e daemon (when 0d lists `RUN coagent-daemon`) | archive first (light, its own log): `git -C '<wt>' archive <X> | tar -x -C /private/tmp/lrn4/j`, the command printed as text and `git -C '<wt>' rev-parse "<X>^{tree}"` in the log; then (heavy) `HOME=/private/tmp/lrn4/home TMPDIR=/private/tmp/lrn4/tmpd` in front of the start form with tree `/private/tmp/lrn4/j`, target `/private/tmp/lrn4/td`: `cargo build --manifest-path '/private/tmp/lrn4/j/Cargo.toml' --workspace --bins --locked --offline`; then (heavy, about 31 minutes) `cargo test --manifest-path '/private/tmp/lrn4/j/Cargo.toml' -p coagent-daemon --locked --offline --no-fail-fast`, same target and `HOME`, `TMPDIR` [CP: the check's form, `G/GA_bins.log` and `G/GA_coagent-daemon.log` line 2] | Row D1, when 0d's first `MG..MI` list printed nothing: 87 `test result:` lines, **412 passed, 0 failed, 2 ignored** [CP: V:149, 1860 s; the daemon's inputs (`crates`, `docs`, `scripts`, `Cargo.lock`, `Cargo.toml`) are then tree A's]. Row D2, when it printed names: no expected count |
| 2f app (when 0d lists `RUN coagent-app`) | the README block's five commands (`apps/desktop/README.md:105-112` at `AL`, `:123-130` at APP-NOTES's head `e87103bedca836c86cdde01270a19e0cfeabe861`; the same text [RAN]), each in the start form with tree `/private/tmp/lrn4/j` and `--offline` added: `cargo build --manifest-path '/private/tmp/lrn4/j/apps/desktop/Cargo.toml' --locked --offline`, `cargo fmt --manifest-path '/private/tmp/lrn4/j/apps/desktop/Cargo.toml' --all --check`, `cargo clippy --manifest-path '/private/tmp/lrn4/j/apps/desktop/Cargo.toml' --all-targets --locked --offline -- -D warnings` (these three with target `/private/tmp/lrn4/j/app`), `cargo build --manifest-path '/private/tmp/lrn4/j/Cargo.toml' --locked --offline -p coagent-daemon -p coagent-cli --bins` (target `/private/tmp/lrn4/j/root`), and `cargo test --manifest-path '/private/tmp/lrn4/j/apps/desktop/Cargo.toml' --locked --offline -- --test-threads=1` with `COAGENT_TEST_BIN_DIR=/private/tmp/lrn4/j/root/debug COAGENT_TEST_SCRATCH=/private/tmp/lrn4/j/it COAGENT_TEST_NODE=/opt/homebrew/bin/node` in front (target `/private/tmp/lrn4/j/app`) [CP: the APP-NOTES landing order's Step 3b; READ, NOT RUN] | Row A1, when 0d's second `AL..MI` list printed nothing: 68 `test result:` lines, **164 passed, 0 failed, 0 ignored** [CP: `gate_APP_LOCK_verdict.md:43`, at `AL`'s tree; the joined tree differs from it in your lane's paths, which the app's tests reach only through the `coagentd` they start: DR]. Row A2, when it printed names: Friday adds the row at issue (RE-MADE AT ISSUE item 6) |

Report for each: its `exit=`; every `test result:` line counted by program, with totals; every `panicked at` line; the `Compiling` line that names the tree; for 2e and 2f the process listing of "Machine rules". `/opt/homebrew/bin/node` is a link to `../Cellar/node/26.8.1/bin/node` [RAN].

| Result in Step 2 (first row that matches) | What you do |
|---|---|
| A slot read at a floor | Write `STOP Q18` as the slot rule says. |
| A log VOID (record rules, or 2b with no compile line) | Make the run once more under a new log name, and if it is VOID again write `STOP Q15` with both logs. |
| A build, fmt or clippy exit not 0 | Write `STOP Q15` with the first error or report and whether its file is in `lane_paths.txt`. |
| A test failed | Run it once more alone (`--exact <name>`, same package, tree and target, its own log), and if it then passes write both results in STATUS and go on, otherwise write `STOP Q15` with its name, its first `panicked at` line and both logs. |
| A test exit not 0 and no test failed | Write `STOP Q15` with the last 40 lines of the log. |
| 2d: a row `NOT-RED`, an equivalence row `NOT-GREEN`, a `property:` line not word for word, a refusal missing, a row or equivalence count other than 122 or 4, a `green.log` binary outside `/private/tmp/lrn4/t/`, or `Cargo.lock`'s sha256 changed | Write `STOP Q15` naming each. |
| A pid of yours still listed after `kill -TERM` and a second listing | Write `STOP Q15: process <pid> stays (listing quoted)`. |
| Every exit 0, no failure, and a count unlike the expected figure of its row (2c, 2d's green count, D1, A1) | Write `STOP Q15: <run> counts <lines>/<passed>/<failed>/<ignored>, not the expected; land on it?`. |
| Every exit 0, no failure, and each count as its row states, or its row (D2, A2 unfilled) states none | Write the figures in STATUS and go to Step 3. |

## Step 3. The BACKLOG entry (R5; its own commit)
- 3a. One program step (its own log): `git -C '<wt>' cat-file blob "<X>:BACKLOG.md" > /private/tmp/lrn4/mi/X_BACKLOG.md`; `sed -n '191,195p' /Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_ROSTER_NOTES_3_verdict.md > /private/tmp/lrn4/mi/f1.bin`; `sed -n '190p;196p'` of the same file (two lines `~~~`); `shasum -a 256 /private/tmp/lrn4/mi/f1.bin` (`096c733fd9ce2446b85682de40180ef27df426e7d9892db4bb4cab35c2b40718`); `wc -l -c /private/tmp/lrn4/mi/f1.bin` (5 lines, 936 bytes); `git -C '<wt>' hash-object --no-filters /private/tmp/lrn4/mi/f1.bin` (`d1726d02d0e14eacc759a72e1f2b516f3326903e`) [RAN all four at 19:00:53]; `shasum -a 256 /Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_ROSTER_NOTES_3_verdict.md` (`ac6715addaf1194197e3a5430ea6b7eef5c92eb8aca795a5e0c5323046a7d390`, as in Names; another value: `STOP Q16: the verdict file changed`). Then `cat /private/tmp/lrn4/mi/f1.bin >> '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/BACKLOG.md'`. Proofs, quoted: `head -c <len X> '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/BACKLOG.md' > /private/tmp/lrn4/mi/Z_head.bin`, `cmp` with `X_BACKLOG.md`: silent; `tail -c +<len X plus 1> '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/BACKLOG.md' > /private/tmp/lrn4/mi/Z_tail.bin`, `cmp` with `f1.bin`: silent (for `AL`: `head -c 484555`, `tail -c +484556` [RAN on the same bytes]); `git -C '<wt>' diff --name-only` prints `BACKLOG.md` alone; `git -C '<wt>' hash-object BACKLOG.md` and `wc -l -c`: for `AL` **485 491 bytes, 2 556 lines, `31ae259750ac090ddaeba6127cdffe497f0b23c8`** [RAN]. Unlike the first time: `git -C '<wt>' cat-file blob "<X>:BACKLOG.md" > '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes/BACKLOG.md'` and append once more; unlike again: `STOP Q16`.
- 3b. `git -C '<wt>' add BACKLOG.md`, then `git -C '<wt>' commit -m "BACKLOG: the third check's Major, a removed device's key offered in the other key's place, for a later round of lane ROSTER-NOTES"`. This is `Z`; its full SHA in STATUS. Then (one log): `git -C '<wt>' diff --name-only <X> <Z>` prints exactly `BACKLOG.md`; `git -C '<wt>' rev-parse "<Z>^{tree}"` (for `AL` `28f42bd8b1c51ea8f0c56f09cfaa57a4a9127ae7` [RAN]); control: `git -C '<wt>' diff --name-only 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac 8424e22b12a3de50cd2cb4b4cd54090385a6c95d | wc -l` prints 17. Nothing of Step 2 runs again (R7). Unlike: `STOP Q16`.

## Step 4. Scope at `Z` and the names (one log each, every proof with a control that fails)
- (a) No file outside your lane's owned paths differs from main: `git -C '<wt>' diff --name-only <MI> <Z> | /usr/bin/grep -v -E '^(crates/coagent-roster/src/|crates/coagent-roster/build\.rs$|crates/coagent-roster/tests/rn_[a-z0-9_]+\.rs$|crates/coagent-roster/tests/deputy_(intake|props|admission)\.rs$|crates/coagent-roster/tests/deputy_common/mod\.rs$|crates/coagent-roster/tests/api_stability\.rs$|docs/ROSTER\.md$|scripts/red-controls-roster\.sh$|crates/coagent-proto/src/envelope\.rs$|BACKLOG\.md$|docs/M0-OUTCOMES\.md$)'` prints nothing (the filter is brief :108's owned list) [RAN over `M N3`: 0 names]; control: the same filter over `git -C '<wt>' diff --name-only 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac <MI>` prints main's names (9 for `AL` [RAN]).
- (b) No owned file but `BACKLOG.md` changed in the merge commit or the BACKLOG commit: `git -C '<wt>' diff --name-only 8424e22b12a3de50cd2cb4b4cd54090385a6c95d <Z> > /private/tmp/lrn4/mi/z_over_n3.txt`, `cmp` with `main_paths.txt`: silent (every path that differs from your head is main's own); and `git -C '<wt>' diff --name-only <X> <Z>` is `BACKLOG.md` alone (3b). Control: `git -C '<wt>' diff --name-only 8424e22b12a3de50cd2cb4b4cd54090385a6c95d <MI> | wc -l` prints more lines than `main_paths.txt` holds (26 for `AL` against 10 [RAN 19:10:14]: the 17 lane paths and main's 10 share one).
- (c) The joined tree differs from main's only by your lane's own diff: `git -C '<wt>' diff --name-only <MI> <Z> > /private/tmp/lrn4/mi/z_over_main.txt`, `cmp` with `lane_paths.txt`: silent; and for every lane path but `BACKLOG.md`, `Z`'s blob is `N3`'s: `git -C '<wt>' diff --name-only 8424e22b12a3de50cd2cb4b4cd54090385a6c95d <Z> -- . ':(exclude)BACKLOG.md' > /private/tmp/lrn4/mi/z_n3_nobl.txt`, `/usr/bin/grep -c -F -x -f /private/tmp/lrn4/mi/lane_paths.txt /private/tmp/lrn4/mi/z_n3_nobl.txt` prints 0 [DR: the list then holds main's paths but `BACKLOG.md`, 9 for `AL`]; control: the same two commands over `8424e22b12a3de50cd2cb4b4cd54090385a6c95d <MI>` in place of `8424e22b12a3de50cd2cb4b4cd54090385a6c95d <Z>`, into `/private/tmp/lrn4/mi/mi_n3_nobl.txt`, print 16 for `AL` [RAN 19:10:14] (the lane's 16 paths but `BACKLOG.md` differ there).
- (d) Protected files (brief :110-143) at `Z`, by `git -C '<wt>' cat-file blob "<Z>:<path>" | shasum -a 256` for each of the 30 lines: 29 equal and `Cargo.lock`'s blob is `MI`'s (1e (iv)); `head -218` of `crates/coagent-roster/tests/api_stability.rs` at `Z` gives `c5d8ee6b30ba17c70fc71a8f6d461b5824749ec428a64439b731730b71870b05`; control: `N3`'s `Cargo.lock` gives the protected `cd92a00c34d64befb242c730efa51c9ee0b722ff43d1ea23ee05d2541555ef94` and `MI`'s does not (for `AL`, `5b32e2be98b6469b02580aa8d9b074e638459e0d05a816a880a6b60eaed68869` [RAN]).
- (e) The names scan of brief :150 over `f1.bin` and the two new commit messages (`git -C '<wt>' log -1 --format=%B <X>` and the same for `<Z>`), with a helper you write under `/private/tmp/lrn4/h`, the words on the command line at run time, and its two planted controls; a hit on the `Co-Authored-By:` trailer alone is reported as such.
Any unlike, or a control that does not fire: `STOP Q17` naming it.

## Step 5. Send the branch, then READY FOR LANDING (never `main`)
In one log: `git -C '<wt>' ls-remote origin refs/heads/main refs/heads/roster-notes`; `git -C '<wt>' push origin roster-notes` [CP: ADDENDUM-3 :422; READ, NOT RUN]; `git -C '<wt>' ls-remote origin refs/heads/roster-notes`; `git -C '<wt>' rev-parse --abbrev-ref roster-notes@{upstream}`; each quoted. Never `main`, never an amend, a rebase or a force.

| Result in Step 5 (first row that matches) | What you do |
|---|---|
| Origin's `roster-notes` before the push is not `N3` | Push nothing and write `STOP Q19: origin roster-notes is <sha>, not N3`. |
| The push refused | Write `STOP Q19: push refused: <reason>`, and never force. |
| The read-back is not `Z`, or the upstream check prints an upstream | Write `STOP Q19` with the lines quoted. |
| The read-back is `Z` and the upstream check fails | Write `main`'s SHA as read (and whether it is `MI`; another is not a STOP, Friday rules it), then the closing lines below. |

STATUS: each step's logs and results tagged RAN, READ, REASONED or UNVERIFIED; a MERGE-IN NOTE (`MI` taken in; the conflict and its resolution; the round's own diff over `X`, `BACKLOG.md` alone); one UNVERIFIED list (a real session; Windows; the desktop app in use; `scripts/check.sh`; the release property; the audit crates' tests, which `deps.py` did not list). Then `Z` in full alone on a line, and exactly one more line: `READY FOR LANDING ROSTER-NOTES`. Remove nothing: not `/private/tmp/lrn4`, the earlier scratch folders, your branch or your worktree. After that line `Z` stays unchanged: no commit and no push on `roster-notes` until an addendum names one.

## FOR FRIDAY (the coordinator's, not the seat's)
- Before issue: fill the MAIN AT ISSUE line and the send time on the first line; re-make the list RE-MADE AT ISSUE; name the issued file. An edit that adds or removes a line above line 224 moves the helper line numbers and voids their stated ranges (the sha256 values still decide).
- Her check of `Z` before landing: `X` parents `N3`, `MI`; `X:BACKLOG.md` = `MI`'s bytes + the lane's 14 970 bytes after `M`; `X..Z` = `BACKLOG.md` alone, the appended block blob `d1726d02d0e14eacc759a72e1f2b516f3326903e`; `Z:crates` and the daemon's figure; then the landing of `Z` unchanged. If `main` has moved past `MI` by then, a new merge-in in the same by-program form.
- Notes 2 to 7 of the verdict go to the fix lane's brief with finding 1; Notes 8 and 9 are answered by 2b's fresh target and by the record rules.
