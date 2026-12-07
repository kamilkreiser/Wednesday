BLOCKERS: 2  FIXES: 12  NOTES: 8
Read whole: FILE 1, FILE 2, the FOR-FRIDAY note, ADDENDUM-1, ADDENDUM-3. In part: lane brief (RULED :272-286), ADDENDUM-2 (:1-40, PART B), old brief (:181-231), STATUS_LAUNCH.md (each line FILE 2 cites). Code at 50fb78d in part (`launch/mod.rs`, `commands.rs`, `service/mod.rs`, `service/daemon.rs`, `sv_support`, `ln_program_state`, `as_daemon`, README :95-116); at 3f800cd the `service/mod.rs` lines FILE 2 cites. Every disk path FILE 1 names: tested for existence. Not read: CLARIFICATIONS.md, `<proj>/CLAUDE.md`, the WO records.

## Findings

1. BLOCKER (FILE 1). The blind part bans the checker's only answer channel. Line 32: "You may NOT read … any `<bd>` file holding `LAUNCH` in its name other than this brief". Its addenda (line 9, line 118: `2026-12-08_coagent_QA-LAUNCH-2_ADDENDUM-<n>*.md`) hold `LAUNCH`. A `STOP Q1` in section 0 or 3 comes BEFORE the blind list, so Friday's answer cannot be opened without breaking the rule. The same line leaves this pair's own `_DRAFT`, `_FOR-FRIDAY` and `_second-reader_findings` files open once the blind list is written; their expectations would then read as rulings. Block 1.

2. BLOCKER (FILE 1). The real launch's `Service` must outlive an open-ended wait, and FILE 1 does not say how. R1 starts the daemon through "the harness's `Service`". R3 waits for an addendum, which can take hours. R4 uses "the Program part from that `Service`'s `page_ask`". A cargo test cannot wait on STATUS. The obvious way round is two harness runs, which gives R4 a new `Service`. That service meets R1's daemon through `found`: adopted only if `adoptable` holds ("the arguments this app would give it now", `service/mod.rs:635`), otherwise `not_ours` and BLOCKED. With "no retry" (line 123), the owner's one launch is lost. Not verified: whether a second `Service` with the same `Config` adopts. Block 2.

3. FIX (FILE 1, Friday's ruling 1). R3 (line 118) and RULED 2 (line 164) say "the owner was told and is at the Mac". Missing: "on the board that day", and that the 2026-12-06 sentence is not an approval for a later day. RULED 2 says it is "carried from the 2026-12-06 check brief's RULED point 1", which a reader can take as carrying the approval. Blocks 3, 4. FILE 2 line 18 likewise: FILE 2 block 4.

4. FIX (FILE 1, ruling 3). RULED 6: "no aim is set for the whole; past four hours of work". The ruling confirms a four-hour aim. Block 5.

5. FIX (FILE 1, ruling 7). The README block writes `/private/tmp/<folder>/…` (README :103-110), so `<folder>` is a name under `/private/tmp`, not "under `{{CHECK_DIR}}`" (line 104). It runs only if `Q` sits directly under `/private/tmp`, which FILE 1 never says. With 25 bytes, `<Q's last name>/rd` is 15 characters, the scratch 31 bytes, matching `Q/rd/app` and `Q/rd/root`. Blocks 6, 7.

6. FIX (FILE 1, ruling 2, runnability C). A harness outside the crate CAN build a `Service` and start a daemon: `Service::new(Config{..})` and all `Config` fields are `pub` (service/mod.rs :125-162, :269), as are `start`, `quit`, `page_ask`, `line` and `daemon_pid`. `sv_support::Run::mac_probe` (:145) builds one; `ln_program_state` row o calls `s.start()`. FILE 1 leaves this to "find how at `H`" (lines 46, 74). It also does not say that a `Service`'s daemon takes `HOME`/`TMPDIR` from `Config.env` (daemon.rs :187-200), so line 46's "Every daemon: environment cleared …" cannot hold for it. Nor does it say that `adopted_probe` is the checker's choice: `ln_program_state`'s 600 s makes (PG)'s "three of its periods" 30 minutes. Block 8.

7. FIX (FILE 1, runnability). Line 54 says to call "the lane's public check and start functions". The `pub` `check`/`start` (launch/mod.rs :488, :502) use `Ctx::production()`: the process's own environment and `/usr/bin/open`. The seam is `gather`/`start_with` (:455, :478) over a `Ctx` the harness builds (all fields `pub`, :177-189), whose `opener` and `mac_system_places` are the fake-open and (F) seams. The cell (Q)/(B) literal `render_into_with(<programs folder>, &paths_with(env), env)` does not compile as written: `paths_with` returns `Result` (plugin/mod.rs :179). Block 9.

8. FIX (FILE 1, consistency with FILE 2). (M), line 106: "Then your rows Q2 and E1 against the copies". FILE 2 §7 names three re-runs (Q2/M-1, E1/M-6, S13/M-11). RULED 5's "the harness once per row" names none. Blocks 10, 11.

9. FIX (FILE 1, runnability and absolutes). Section 8's closed program list omits tools its own steps use (`tar`, `bash`, `env -i`, `diff -r`, `cmp`, `od`, `du`, `date`, `grep`, `wc`). The network list omits section 0.3's `ls-remote`. Line 40 says "Nothing under `<proj>`", yet the STATUS file (0.2) is under `<proj>`. Blocks 12, 13.

10. FIX (FILE 1). Line 44 puts STUB `coagent-hook`/`coagent-mcp` in every row. But each OK row's `Service` needs `coagentd` and `coagent` in its `Layout.bin` and passes `--gate-dir <bin>` (daemon.rs :157-160). The add-on's folder must also equal `Ctx.bin_dir`. `Q/tr/debug` holds all four real programs (ADDENDUM-1 A3), so a stub folder only adds a second folder to keep in step. Block 14.

11. FIX (FILE 1, leak). (RC), line 102: "(a skip without `COAGENT_TEST_BIN_DIR`, an empty loop, a row whose `until` never asserts)". This is read in the blind part and points at FILE 2's U1, [R3] NOTE 13 and M-12 ("without it the test passes"). Block 15.

12. FIX (FILE 1, coverage). ADDENDUM-3 R6 names a third refusal text, `off_thread`'s `CoAgent's service step did not finish` (commands.rs :69 at 50fb78d). No row can make it, and no READ item covers it. Block 16.

13. FIX (FILE 1, Friday's order and E). Lines 171-172, the foot block for Friday, move out (list below). Line 3 tells the checker that the file is a DRAFT and that "Friday fills `{{HEAD}}` …". After filling, that sentence reads as nonsense. Blocks 17, 18.

14. FIX (FILE 2, ruling 6). The RULED heading carries "DRAFT: Friday confirms or replaces each", and line 1 says "DRAFT". RULED 2 says "worse", where the ruling says "worse than main's page commands". The foot block (lines 85-86) is drafter-to-Friday; line 3 already tells the checker to re-find every line number. FILE 2 blocks 1-3, 5.

15. NOTE (FILE 1, leak, Friday's call). Blind item (10), line 34, "(owner, generation, line, threads, app.log, a daemon started, a wait on a lock)", is ADDENDUM-3 PART C's list (FILE 2 §5 item 5). G8 "(time the wait)" says a wait exists; line 74's "start a daemon, stop one" points at `died`. They repeat what the kept (PG) sentence shows. Optional blocks 19, 20.

16. NOTE (FILE 1, leak, low). (S7) line 98, "`fake-open` only under `tests/`", gives away an assertion of `ln_mac_start_standin` that the blind checker cannot read.

17. NOTE (FILE 1, grading). N1 (line 129) holds "a partial `F(home)` after a kill". A partial file lies INSIDE `L(home)`, so it is not a write outside it; by its kind it is N9 (launch file trusted). FILE 1 (K) says "Note or N1". Friday's call.

18. NOTE (FILE 1). (P) gives the controls `<ws>/…` and `C(home)/launchX/f` without their expected decision. The second lies under the same `--gate-dir <CoAgent>` as `F(home)`, so it cannot tell `L(home)` apart. A path outside both gate folders and the work folder would.

19. NOTE (FILE 1, coverage). No row for `WrongOwner` (ADDENDUM-3 R2; needs another user, so NOT CHECKED) or for a `remove_file` planted in a NEIGHBOURING folder (ADDENDUM-1 B3's red control; P-1 and P-2 plant `Command::new`). (S)'s swap attack is not promised and has no grade: say Note or N16. It also needs the folder replaced by `rename`, since line 156 bans removal.

20. NOTE (FILE 1). G6 can be reached: `Service::for_app()` in the harness's cleared environment fails `Config::for_app` and gives `NoFolders` (service/mod.rs :369). Reasoned, not run. R1's `shutil.which("claude")` gives `None` under a cleared `PATH`: say which `PATH` it uses.

21. NOTE (FILE 1). Possible writes outside `Q`, not stated: rustup through the `Q/tools/rustup` link, and `cargo xwin` into `XWIN_CACHE_DIR`. The toolchain 1.100.0 and the msvc std are present today.

22. NOTE (FILE 2 and E). Line 3 says "733 lines"; `wc -l` gives 732. Every other STATUS cite I opened fits its text. The verdict form matches the old brief (path, first line with U+2014 as in `gate_APP_SHELL_verdict.md`, STATUS last lines, kinds now N1-N18). Changed headings: "findings against the coordinator" (old: "…coordinator's rulings") and BLUF five points (old four). Align them if Friday's tools read headings.

Holding (D): 30 paths and one merge; the regex; `lib.rs`; `index.html`; the S7 zero-words and `claude.js` needles; one `remove_file(&new)`; 57 socket bytes; README's 32/103/16; v0.0.1; `ctl`, `p1p_support`; FILE 2's service lines; U1 and U2's mechanism sentences.

## BLOCKS FOR FILE 1

### REPLACE 1 (finding 1)
<<<OLD
any `<bd>` file holding `LAUNCH` in its name other than this brief;
OLD>>>
<<<NEW
any `<bd>` file holding `LAUNCH` in its name other than this brief and your own addenda (`2026-12-08_coagent_QA-LAUNCH-2_ADDENDUM-<n>*.md`; read each as it comes); and, at any time, any `<bd>` file whose name begins `2026-12-08_coagent_QA-LAUNCH-2` other than this brief, the AFTER-BLIND file and those addenda;
NEW>>>

### REPLACE 2 (finding 2)
<<<OLD
The harness calls the lane's start ONCE with the env of `Q/L/h`, the Program part from that `Service`'s `page_ask`, and the PRODUCTION opener.
OLD>>>
<<<NEW
The harness calls the lane's start ONCE with the env of `Q/L/h`, the Program part from that `Service`'s `page_ask`, and the PRODUCTION opener: the SAME harness process and `Service` as R1, which waits through R3 by polling for a file of yours, `Q/L/go`, made after `LAUNCH NOW`. If that process has ended, do not launch: say so in STATUS and wait for an addendum.
NEW>>>

### REPLACE 3 (finding 3)
<<<OLD
saying the owner was told and is at the Mac.
OLD>>>
<<<NEW
saying the owner was told on the board that day and is at the Mac.
NEW>>>

### REPLACE 4 (finding 3)
<<<OLD
It is made only after the addendum of R3 says the owner was told and is at the Mac.
OLD>>>
<<<NEW
It is made only after the addendum of R3 says the owner was told on the board that day and is at the Mac; the 2026-12-06 brief's sentence that he "will have been told" is not an approval for a later day. The Claude Code version you find is recorded, whatever it is.
NEW>>>

### REPLACE 5 (finding 4)
<<<OLD
**Time:** no aim is set for the whole; past four hours of work,
OLD>>>
<<<NEW
**Time:** the aim is four hours of work; past them,
NEW>>>

### REPLACE 6 (finding 5)
<<<OLD
`Q` = `{{CHECK_DIR}}` (your one folder;
OLD>>>
<<<NEW
`Q` = `{{CHECK_DIR}}` (a folder directly under `/private/tmp`, 25 bytes or less; your one folder;
NEW>>>

### REPLACE 7 (finding 5)
<<<OLD
only `<folder>` replaced by a name of at most 16 characters under `{{CHECK_DIR}}` that keeps the scratch within 32 bytes (if none fits, say so and do not run it)
OLD>>>
<<<NEW
only `<folder>` replaced by `<the last name of Q>/rd` (the block writes `/private/tmp/<folder>/…`; at most 16 characters, so the scratch `/private/tmp/<folder>/it` is at most 32 bytes; if it is longer, say so and do not run it)
NEW>>>

### REPLACE 8 (finding 6)
<<<OLD
(find how at `H`; say which constructor and why); a `coagentd` you start yourself is a program this app did not start, and is used only in the rows that ask for one. Every daemon: environment cleared but `PATH=/usr/bin:/bin`, `HOME` and `TMPDIR` inside `Q`;
OLD>>>
<<<NEW
(main's `Service::new(Config { .. })`, all of whose fields are public, as `tests/sv_support/mod.rs` `Run::mac_probe` builds one at `M`: its `env` gives the daemon `HOME`, `PATH` and `TMPDIR` inside `Q`, `listen` a `127.0.0.1` port, `adopted_probe` and `silent_probe` short and recorded (the app's are in `Config::for_app`); say what you set and why); a `coagentd` you start yourself is a program this app did not start, and is used only in the rows that ask for one. Every daemon you start by hand: environment cleared but `PATH=/usr/bin:/bin`, `HOME` and `TMPDIR` inside `Q` (a `Service`'s daemon: record what its `Config.env` gave it);
NEW>>>

### REPLACE 9 (finding 7)
<<<OLD
the add-on rendered with `coagent_app::plugin::render_into_with(<programs folder>, &paths_with(env), env)`, the settings written by main's writer unless the row writes its own bytes), starts the home's daemon as section 3 says, then calls the lane's public check and start functions with the `env` of that home, the programs folder and the stand-in opener [use what is at `H`; say which].
OLD>>>
<<<NEW
the add-on rendered with `coagent_app::plugin::render_into_with(<programs folder>, &paths_with(&env)?, &env)`, the settings written by main's writer unless the row writes its own bytes), starts the home's daemon as section 3 says, takes the Program part as the two LAUNCH commands do (through that `Service`'s `page_ask`), then calls the lane's check and start over a context YOU build (the `env` of that home, the programs folder, the stand-in opener, the injected system places), never a function that reads the process's own environment [find them at `H`; say which].
NEW>>>

### REPLACE 10 (finding 8)
<<<OLD
Then your rows Q2 and E1 against the copies the AFTER-BLIND names, each in its own target.
OLD>>>
<<<NEW
Then the harness rows the AFTER-BLIND names against the copies it names, each in its own target.
NEW>>>

### REPLACE 11 (finding 8)
<<<OLD
the harness once per row,
OLD>>>
<<<NEW
the harness once per row (and the re-runs on mutants the AFTER-BLIND names),
NEW>>>

### REPLACE 12 (finding 9)
<<<OLD
`sandbox-exec` and `/usr/bin/touch` once as its control. **Network:** the `git fetch` and the two `cargo fetch --locked` only;
OLD>>>
<<<NEW
`sandbox-exec` and `/usr/bin/touch` once as its control, and the text and file tools your steps name (`bash`, `env`, `tar`, `grep`, `sed`, `wc`, `diff`, `cmp`, `od`, `date`, `du`, `mkdir`, `ln`, `chmod`). **Network:** section 0's `ls-remote`, the `git fetch` and the two `cargo fetch --locked` only (Claude Code's own traffic in cell (R) aside);
NEW>>>

### REPLACE 13 (finding 9)
<<<OLD
Nothing under `<proj>`.
OLD>>>
<<<NEW
Nothing under `<proj>` but your STATUS file.
NEW>>>

### REPLACE 14 (finding 10)
<<<OLD
Every row but (R) uses STUB add-on programs `Q/stub/coagent-hook`, `Q/stub/coagent-mcp` (empty, 0755) unless a row needs the real ones.
OLD>>>
<<<NEW
Every row's programs folder is `Q/tr/debug` (the `Service` starts `coagentd` from it; the add-on names `coagent-hook` and `coagent-mcp` in it): the add-on's folder, the context's programs folder and the `Service`'s are the same one.
NEW>>>

### REPLACE 15 (finding 11)
<<<OLD
emptily (a skip without `COAGENT_TEST_BIN_DIR`, an empty loop, a row whose `until` never asserts) or
OLD>>>
<<<NEW
emptily or
NEW>>>

### REPLACE 16 (finding 12)
<<<OLD
READ by program: the two command bodies in `commands.rs` ask through
OLD>>>
<<<NEW
READ: every refusal text that can reach the Program part, including any no row can make. READ by program: the two command bodies in `commands.rs` ask through
NEW>>>

### REPLACE 17 (finding 13)
<<<OLD
DRAFT by an in-session drafter for Friday, 2026-12-07; replaces `2026-12-06_coagent_QA-LAUNCH_check_brief.md` (staged, never sent). STAGED, NOT LAUNCHED: Friday fills `{{HEAD}}`, `{{MAIN}}`, `{{LSREMOTE_TIME}}` and `{{CHECK_DIR}}` before sending.
OLD>>>
<<<NEW
From Friday, 2026-12-08; replaces `2026-12-06_coagent_QA-LAUNCH_check_brief.md` (staged, never sent).
NEW>>>

### REPLACE 18 (finding 13, Friday's order: the foot block out)
<<<OLD
---
**For Friday, before sending (delete this block when filled).** Sentences to re-read when the placeholders are filled, because they depend on the head, main or the folder: section 0.3 (`wc -l` 30, the 2026-12-07 head); section 3 "Socket paths" (computed from the length of `{{CHECK_DIR}}`; the earlier brief's figures assumed a 25-byte folder); (T) the README block's `<folder>` (at most 16 characters and a scratch of at most 32 bytes under `{{CHECK_DIR}}`); (H) the owned-list regex and the "NOT this lane's" list, if the coming main adds or moves files; (P) the two crate paths named [READ at the 2026-12-07 head]; the Marks paragraph's two SHAs (the drafter's reading points, not `H` or `M`); section 2's "any addendum to the lane written after these" (fill its name if one is issued for the merge of the coming main). No test total, line number of the lane's code or the 30-path list itself is given in this file.
OLD>>>
<<<NEW
NEW>>>

### REPLACE 19 (finding 15, optional)
<<<OLD
and every change a check press makes to the app's service (owner, generation, line, threads, app.log, a daemon started, a wait on a lock)
OLD>>>
<<<NEW
and every change a check press makes to the app's service
NEW>>>

### REPLACE 20 (finding 15, optional)
<<<OLD
G8 a check pressed while Start session or Quit holds the service (time the wait).
OLD>>>
<<<NEW
G8 a check pressed while Start session or Quit runs (time the press).
NEW>>>

## BLOCKS FOR FILE 2

### REPLACE 1 (finding 14, Friday's ruling 6)
<<<OLD
## RULED BY THE COORDINATOR (DRAFT: Friday confirms or replaces each)
OLD>>>
<<<NEW
## RULED BY THE COORDINATOR (Friday, 2026-12-08; binding)
NEW>>>

### REPLACE 2 (finding 14)
<<<OLD
(DRAFT, 2026-12-07; Friday publishes it as `2026-12-08_coagent_QA-LAUNCH-2_AFTER-BLIND.md`)
OLD>>>
<<<NEW
(from Friday, 2026-12-08)
NEW>>>

### REPLACE 3 (finding 14, Friday's ruling 6)
<<<OLD
it is a lane finding only where LAUNCH's own code makes it worse (
OLD>>>
<<<NEW
it is a lane finding only where LAUNCH's own code makes it worse than main's page commands do (
NEW>>>

### REPLACE 4 (finding 3, Friday's ruling 1)
<<<OLD
(a statement of that brief, dated 2026-12-06; your brief adds the wait for an addendum before `LAUNCH NOW`)
OLD>>>
<<<NEW
(a statement of that brief, dated 2026-12-06, and NOT an approval for a later day; your brief makes the launch wait for an addendum saying the owner was told on the board that day and is at the Mac)
NEW>>>

### REPLACE 5 (finding 14: the foot block out)
<<<OLD
---
**Re-read when the placeholders are filled** (they depend on the head): every `H3`/`M3` line number in this file (`launch/mod.rs:17-19`, `:20-23`; `ln_program_state.rs:90-94`; `ln_check_states.rs:113-117`; `as_daemon/mod.rs:33-44`, `:88-100`; `sv_support/mod.rs:96-117`, `:124-137`; `service/daemon.rs:20`, `:46-51`, `:142-165`; `service/mod.rs` `:102`, `:109`, `:591`, `:628-651`, `:655-663`, `:671-677`, `:718`, `:720-726`, `:737`, `:779`, `:972-1011`, `:1175`; `README.md:90-92`); every STATUS line number (the file will grow); section 4's claimed figures (57 `test result: ok`, 86 passed, "13 files scanned", the 30-path scope, the 20 tree ids, the 4716 added lines); the mutant anchors of section 7. Also: the published name of this file (line 1) and of your brief.
OLD>>>
<<<NEW
NEW>>>

## FOR FRIDAY AT FILL TIME
FILE 1 placeholders: `{{HEAD}}` (lines 5, 150, 163), `{{MAIN}}` (5, 163), `{{LSREMOTE_TIME}}` (5, 162, 163), `{{CHECK_DIR}}` (6, 47, 104, 122, 159; line 3 and the foot go by blocks 17-18). FILE 2 has none; it rests on `H3`/`M3`. Re-read at fill:
- FILE 1:
  - 0.3: `wc -l` 30, the numstat, the merge rule (the new merge's second parent is the new `M`).
  - 0.1/0.2: the verdict, `gate_launch_tests/` and `STATUS_QA_LAUNCH.md` absent (all three absent 2026-12-08).
  - Section 3's sockets and (T)'s `<folder>`, from `{{CHECK_DIR}}`.
  - (H): the regex; the NOT list (`scripts`: root or `apps/desktop`?); `lib.rs` three lines; the `tray.rs` hunks; `commands.rs` added-only.
  - (P): the two crate paths. (S7): `#!/bin/sh`, the opener. (G7): the P-3 and P-9 texts.
  - The Marks SHAs (reading points); section 2's lane addendum for the coming main; R0's time words; FILE 1's published name (section 8).
- FILE 2: every `H3`/`M3` line in its foot (block 5); every STATUS line and "733 lines"; §4's figures (57, 86, "13 files", 30, 20, 4716); §7's mutant anchors.

## NOT VERIFIED
- That a second `Service` adopts the first one's daemon (finding 2); `/usr/bin/open` with a throwaway `HOME` (R4); the build time per fresh target against the four-hour aim.
- Whether rustup or `cargo xwin` write outside `Q`. Not read: CLARIFICATIONS, `<proj>/CLAUDE.md`, WO-15's text in W1. [R2]/[R3] note numbers: NOTE 12 only, by grep.
- Each mutant's expected red: reasoning, not run. `ln_program_state.rs:90-94`: row s is at about :88-93. `index.html`'s panel "after `#activity`": not read in context.
