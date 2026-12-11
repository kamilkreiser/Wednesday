DL second reader findings: ADDENDUM-6 (DAEMON-LEFTOVERS fix round after NO GO). Second reader, Sat 2026-12-12.
Read whole: the candidate (373 lines), the drafter's notes (172), the order's model (SCANNER-WIRE ADDENDUM-2, its structure and Item 1/Proof/Closing), the lane brief's sections 3 to 9 and the landing section, ADDENDA 4 and 5 whole (1 to 3 by their Q labels), the verdict's lines 1-339 and 600-749 (findings, merge readiness, BLIND LIST, (D), (N), (P) expectations, (S), (F), (B), (R1), (R2), (M)/(PL), (P) results). Code at `H` and `M` by `git show` (my own copies `sr_*` in this folder): engine.rs (ensure_own_relay, on_tick, on_relay_exited, Down arm, cmd_end), relay_child.rs (spawn, the stop arm, kill_pid, guard_main), tests/common/mod.rs, rr_support, dl_saved_port, dl_orphan, dl_cert_line, the red script, env.sh, DAEMON.md section, relay_cmd.rs and server.rs at `M`, the app's as_ipc_against_a_real_daemon.rs at `H` and `M`.

**Verdict on the candidate: SEND WITH THESE CHANGES (21)** — all of them are in DL_fix_order_FINAL.md, marked [SR]. Grades: HIGH 3, MEDIUM 7, LOW 11.

## Findings

### HIGH

**F1 (HIGH). The merge-in brings in a test that contradicts the lane's `end` field; the candidate and the drafter missed it.**
- Candidate: Item 1 says main changes nothing the daemon or its tests share except BACKLOG.md; (g)(iv) "as before"; no word on apps beyond the tree id.
- What is wrong: lane LINK-UI's app test, on main since `aa27664` (2026-12-11 22:35, after the check's main `82617ae`: `merge-base --is-ancestor aa27664 82617ae` false, `… aa27664 M` true), case n-3 at `M:apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs:220-226` asserts `end` after `invite_code` answers exactly `{"ended": false}`. The lane's daemon answers `{"ended": false, "pairing_ended": true}` to that input (`H:crates/coagent-daemon/tests/dl_end_status.rs:69-74`; verdict :698; the coordinator's ruling R4, brief section 5 (3)). After the merge both files sit in one tree and cannot both pass against one daemon. The app's code is not affected (session.rs:125 reads `ended == true` only), so landing sentence (iv) stays true of the app; the app TEST fails when run against the merged daemon. It is gated (`COAGENT_TEST_BIN_DIR`, `COAGENT_TEST_SCRATCH`; apps/desktop is not in the root workspace's cargo runs), so none of the seat's runs will show it. The drafter read exactly these lines (notes §6: ":224-226 at 00afbf1e") for D7 and did not see the contradiction. The verdict's merge readiness could not: its main predates LINK-UI.
- FINAL: Item 1 A6 (the seat quotes both reads in STATUS, no STOP, no edit: apps/** is FORBIDDEN), Item 8 (h) (a BACKLOG entry for the coordinator), Closing (g)(iv) (the two reads under the sentence, for the coordinator), FOR THE CHECK BRIEF (the check reads both and runs the app test against `N`'s binaries).
- FOR FRIDAY (not a dispute of a ruling, a decision the FINAL cannot make): this blocks the landing, not this round. Before H1 lands, someone rules which side changes: the app test n-3 (LINK-UI's ground) or the field on that path (R4). Cut Item 8 (h) if you would rather keep it out of BACKLOG.

**F2 (HIGH). Item 1's "one sentence applies to each" was false: the class of fault that cost a stop before.**
- Candidate lines 40-45: M0 ("A1 to A4 each print what they name: go on") and M1 ("A2's --diff-filter=U prints exactly BACKLOG.md: A3 applies") both apply on the expected path; M1 and M2 are steps, M0 and M4 are ends, in one list. A1 had three checks with two labels and no order (the drafter's own note T1 says "the sentence order decides", but the text did not say so).
- FINAL: A1 checks in a written order, first unlike stops. After A2, exactly one of MA (no conflict, git committed), MB (exactly BACKLOG.md), MC (another path), MD (anything else: the merge refused). A4 ends with either A5 or the figure STOP. Laid against the lane brief: section 7's "do NOT merge it in" is the line departure (1) overrides; nothing in the brief's own Item text contradicts.

**F3 (HIGH). A3/A4 would stop a correct merge.**
- Candidate A3: `git commit --no-edit` ("git's `# Conflicts:` lines stay in it"); A4: "parents H then M, and the A2 message"; M4 stops on "message" unlike.
- What is wrong: with `--no-edit` the cleanup mode is `whitespace`, so `# Conflicts:` / `#	BACKLOG.md` stay in the message [REASONED from git's documented cleanup default]; and the seat's tool appends its `Co-Authored-By:` trailer to every commit it writes. Either makes the message unlike "the A2 message" and M4 fires `STOP Q13` on a correct merge.
- FINAL: `git commit -m "<the A2 text>"` (git's MERGE_MSG is not used, so no `# Conflicts:` lines); A4 checks the first line exactly and allows only the trailer as another line; D11's read-back and scan of the message happen at A4, before any fix.

### MEDIUM

**F4 (MEDIUM). D9's condition was not in the order.** Candidate Scope checked only engine.rs, with no control and not "any src path". FINAL Scope S2: a helper over `git diff -U0 X HEAD -- crates`, every +/- line of every `crates/*/src/**` and `crates/*/build.rs` must be a `//` line; control first over `git diff -U0 D H -- crates` must print a nonzero count; departure (8) says the differential stands on S2.

**F5 (MEDIUM). D5's BACKLOG line and D13's BACKLOG line were missing.** Candidate Item 8 has (a)-(e) only; Item 2 says "Not covered" with a mark. FINAL: Item 8 (f) (the four tests have no red row; proven by hand) and (g) (the `on_tick` call untested); the Item 8 commit message names both; departure (11) points at (f).

**F6 (MEDIUM). The (p2) mutant application was undefined for x1.** Candidate: "the `-` lines of `<ev>/M/<x>.diff` replaced by its `+` lines". x1's hunk is a move (its `-` and `+` lines are in different places), so that is not one edit. FINAL: each hunk's old side (space and `-` lines) replaced by its new side (space and `+`), old side counted 1 before and new side 1 after. Recomputed at `H`: x1 one hunk of 16 lines, x7 one of 7, x8 two of 7, x9 one of 8, each old side count 1, new side 0 (`sr_hunks.py`); Item 7 (a)'s edit (engine.rs:3083-3084, two lines for two) is outside every hunk's context, so the counts hold at `N` [REASONED]. FOR THE CHECK BRIEF says the same.

**F7 (MEDIUM). R2's fixture list missed dlp4's main-thread panic.** The holder thread's panic ("the daemon's first failed try on the saved port") surfaces in the test thread as `join().expect("the holder saw the first failed try")`, a message R2 did not list, so a fixture failure would read as R3 (`STOP Q15`) with no re-run. FINAL R2 adds it and the `expect` messages of the sketches ("the relay pid", "the guard pid", "relay pid", "guard pid", "the stop line").

**F8 (MEDIUM). The disk floor did not follow Friday's ruling.** Candidate: STOP on either volume at 5 or less. Ruling: Laptop-DEV below 6 GiB. FINAL: the floor on `/Volumes/Laptop-DEV` only, both lines quoted; a later build failure for space on /private/tmp falls under R4/R5 with the df quoted. (I do not dispute the ruling. /private/tmp had 210 GiB at the check's read.)

**F9 (MEDIUM). The candidate sent the seat to a file it does not have.** Item 3 "Expected": "Its margins are in the drafter's notes (outcome table T12)". FINAL states the margins inline (H fails only if the last try's bind comes more than about 0.75 s after it starts; X-7 stays green only if tries are spaced more than about 0.75 s apart). It also states why `before` is sound: the daemon's stderr file is opened in append mode at each start (common/mod.rs:194-200).

**F10 (MEDIUM). The byte scan would hit the tool's trailer.** The check's (N) found the `Co-Authored-By: Claude …` trailer hitting a folder-name needle [V:312], and every new commit message of this round carries it. Candidate (e): "A hit on a line this round wrote: STOP Q14". The lane's own earlier scan went READY with six such trailers, so its needle set may not hold that word. Still, the rule must say what such a hit means. FINAL (e): a hit on the trailer only is reported as such, as the check listed it; a hit on a line byte-identical to `M`'s or `H`'s is reported (brief section 7); any other hit is a STOP. The scan covers the 7 Scope paths whole, not "every file this round changes" (that would take in main's 59 paths through the merge).

### LOW

- **F11.** `<dl6>` was used at A3 and made at no step. FINAL A0 makes it (the ls check, the two links, `ls -la`) before A1.
- **F12.** Departure (3) cited "Section 4's every file under apps/ blob-equal". That line is section 8's ("`apps/**` blob-equal"); section 4 lists apps/** as FORBIDDEN. Corrected.
- **F13.** Item 7 (b): "no line wider than 112 columns [CNT]". 112 is the section's widest line in BYTES (`:602`; its arrows are 3 bytes). In characters the widest is 109 (`:595`). FINAL: 109 characters by Python `len`.
- **F14.** The D7 wording of entry (c)(3) is reworded to the source. Checked at `M` (= `N`'s apps tree): the app's code reads only `ended == true` (`src/service/session.rs:125`), and the app's real-daemon test compares the whole reply (fresh daemon, `as_ipc_against_a_real_daemon.rs:62-65`; and n-3, `:220-226`; at `H` the fresh case is `:42-45`). So "(the installed app compares it)" is wrong about the installed app and right about the app's test. The drafter's claim holds. Its line numbers are `00afbf1e`'s; `M`'s are as above.
- **F15.** Closing (b) and (d) did not say the order of reading. FINAL: in (b) the set is read first; in (d) the row count (D3) is read first, then exactly one of D0/D1/D2, and D4 separately.
- **F16.** F-F series (f): a run whose test never ran (a build error after the RED CONTROL BUILD line) counted as "not RED", which skews the table. FINAL: such a run is void.
- **F17.** The A2 message was said to "name no branch". It names main. Reworded to "names no person and no seat".
- **F18.** The verdict's Open item [V:67] (an outside SIGKILL of cargo) was not named among the exclusions. It is added to "Not this round".
- **F19.** In (p2) the build step before each mutant test was only implied (in the section header). Now explicit. R5 also covers a mutant tree that does not build (previously no sentence applied).
- **F20.** Line 9 "never `cargo fmt --all`" against Closing (b)'s `cargo fmt --all --check` is now clarified ("without `--check`"). The socket-path figure is computed: 70 bytes at most, not [DR].
- **F21.** Length: the FINAL is longer than the candidate (380 lines / 72 526 bytes against 373 / 62 134). I cut nothing of substance: the extra text is the code walks for D3/D4 and the exclusive outcome lists. Friday may trim the "Tags" paragraph and the long [READ] citations if a once-reader needs it shorter.

## Friday's rulings: the code walks asked for
- **D3, CONFIRMED.** The input reaches the mutated `on_relay_exited` call with the port still held. The path:
  1. While the guard is SIGSTOPped, the daemon's tokio `child.wait()` on it (relay_child.rs:407-417) does not return, because a stop is not an exit. So no `RelayExited` is sent.
  2. The killed relay's sockets close at its death, so the test's std bind (SO_REUSEADDR) succeeds while the relay is a zombie. TIME_WAIT on the relay's old connections does not refuse it; the check's probe correction [V:692] shows the same.
  3. After SIGCONT, guard_main's `relay.wait()` arm (:679-695) reaps the relay, writes its line and exits.
  4. `on_relay_exited` (engine.rs:3463-3506) then runs `kill_pid` and `wait_pid_gone` on a pid already gone (one `kill -0`), then `ensure_own_relay(false)` at :3502 with the test's listener still bound.
  5. At `H` that is one failed try plus one port-0 start (:1088-1120), fast: the check measured 0.039 / 0.034 s on a similar input [V:733]. Under X-8 the loop runs until 3 s after `failed_at` (:1099-1109), and a status sent meanwhile waits for it, so the hold is about 3.25 s or more. The 2 s bound separates the two by about 1 s on each side.
  6. Not covered: the `on_tick` call alone (D13, now BACKLOG (g)).
- **D4, CONFIRMED: the line is written on that path, so no product change is needed.**
  1. `coagent relay` binds before it prints anything. `Relay::start` binds first (coagent-relay/src/server.rs:185); on an error relay_cmd.rs:179-187 (identical at `H` and `M`: main did not touch relay_cmd.rs) prints `coagent relay: <e>` and returns 1. So on a busy port the relay exits by itself while its guard lives.
  2. The guard's `relay.wait()` arm writes `relay-guard: the relay exited by itself (code …); exiting` to its stderr, then returns.
  3. The daemon's banner read (relay_child.rs:357-362) gets EOF only when the guard exits, because the guard holds the stdout pipe the relay inherited. So the line is in the stderr pipe before `spawn` returns its error and before `failed_at` is set.
  4. The copy task (`:350-355`, started before the banner read) writes it with `relay| `, a few ms either side of `failed_at` [REASONED].
  5. The STOP if the line is absent stays.
  6. I found no daemon log in `<ev>` that shows the line (the (P) logs hold only OBS lines). That is why this is a code walk, not a reading of a log.
- D1, D5, D6, D7 (verified, F14), D8, D10, D11 (via F3), D13, D14, D15: built in as ruled. The slot wait has no cap and each wait gets a STATUS line, as drafted. Lane names in BACKLOG text stay; commit messages carry no lane, seat or person name (both messages checked).
- **Disputed rulings: none.** One note, not a dispute: D11's "-m" alone did not keep git's conflict lines out (F3). The FINAL repeats the text with `commit -m`, which is within the ruling.

## Outcome tables walked (exactly one sentence each, in the FINAL)
- **A1.** Checked in order: main≠M → Q13; head/origin/branch differ → Q14; porcelain line → Q13; none → A2.
- **A2.** `cat-file` not commit after one fetch → Q13. Then exactly one of MA/MB/MC/MD (checked as: list empty with a new merge commit / exactly BACKLOG.md / another path / anything else).
- **A3+A4.** All as named → A5; any figure unlike → Q13. Under MA, a blob other than 117922ce → Q13.
- **(p1)/(p2).** R0 (p1 pass) or R4 (p1 fail: one re-run alone, green → on, red → Q16). (p2) per run: R1 (named assertion), R2 (a listed fixture line: one re-run, then R1 or Q15), R3 (pass, or any other line → Q15). x1 needs R1 in all three runs. Build or count faults → R5 (Q14). A void build → one retry, then Q14.
- **(b).** Set first (other than +4/−0 → Q14). Then fmt/clippy: a line this round wrote → fix and rerun; main's unchanged file → Note; else Q16.
- **(c).** All pass → on; a failure → R4.
- **(d).** Rows≠228 → Q14. Else: all RED → D0; only F-F STILL GREEN → F-F rule; any other row not RED or F-F build error → Q15. D4 separately.
- **F-F alone.** 1-3 RED of 3 → on; 0 → Q15.
- **(f).** p≤0.05 AND g_N>g_D → Q15; otherwise record. Recomputed: 4/10 vs 0/10 p=0.0433 (STOP), 3 vs 0 p=0.105, 5 vs 1 p=0.070, so the drafter's "about 4 or more against 0" holds. A void run is replaced once; a second void in the same place → Q14.
- **Slot.** Laptop-DEV ≤5 → Q14 (read first); else both loads <8.00 → start; else wait 5 min, STATUS line, repeat (no cap, as ruled).
- **Budget.** WHOLE run 2 only after a crates/ or script byte changed after run 1 started, or by an answer; run 3 → Q14.
- **Labels.** Q13-Q16: no use of Q13 or above in the brief, ADDENDA 1-5 or STATUS (counted with `grep -o 'Q[0-9]+'`; the highest is Q12).
- **Words gate.** FINAL headings + the STATUS heading + the file name: 0 hits for merge/push/start/deploy/continue/resume/archive/begin/proceed (`grep -i -c -f`; control "Merge readiness" → 1). **Proposed file name, unchanged: `2026-12-12_coagent_DAEMON-LEFTOVERS_ADDENDUM-6_fix-round-after-no-go.md`.**

## Recomputed (read verbs and Python over `git show` blobs; controls held)
- merge-base H M = D. D..H = 6, D..M = 32. fc59c31c is in M.
- Name lists: lane 14, main 59. Shared: BACKLOG.md only (comm). By area, main changed crypto 7, cli 5, relay 3, proto 1, apps/desktop 40, and daemon/mcp/red script/DAEMON.md/Cargo 0. The protected list (the drafter's 25-path file) has 0 paths in either list; control `BACKLOG.md` 1.
- BACKLOG.md:
  - Sizes: D 426922, H 440760, M 462494. D is a prefix of H and of M (control: a flipped byte is not).
  - The merged file: 476332 bytes, 2530 lines, blob 117922cef43b7214bc19e7924f67adb598c7f736 (control: M's blob recomputed = 21cb1bdd…, equal to rev-parse). The lane's addition is 13838 bytes and 84 lines.
  - Markers: 0 in D, H, M and the merged file (control 1).
- Merge tree 2e3ca74cc027c07220fcdd40478cef9966058583, computed two ways (M + lane, H + main). Controls: M b1b36a1c…, H 3377d570… recomputed equal to rev-parse.
- Ids by rev-parse:
  - apps: M c7c8b601…; D and H d23bcdee….
  - crypto c7d539fd…, proto 2169b4a3… (M).
  - build.rs at H: 3d7da4f3….
  - M0-OUTCOMES: H 6c06659a…; M and D 271313ec….
- Anchors at H, all as the candidate names:
  - x8 line 2; x7 line 1; x1 7-line block 1; x9 two lines 1.
  - dl_saved_port: anchor 1, import 1. dl_orphan anchor 1. dl_cert_line anchor 1.
  - Red-script anchor 1; rows 227; sigterm rows 0 (control: shutdown 1).
  - Engine comment 1. The three DAEMON.md anchors 1 each.
- Line citations: every [READ] line of Items 2-5 checked against my copies (engine 1069-1070, 1092, 1099-1109, 3083-3084, 3096-3097, 3450, 3502; relay_child 350-355, 424-446, 679-693; common 56, 76, 126, 194-200, 580, 749; rr_support 29-84).
- F-F entry text "head was green 5 times on record against 0 at the base" is in H's BACKLOG (count 1).

## Could not verify
- That the sketches compile and pass clippy -D warnings (nothing built).
- Runtimes and loads. The expected counts 413 / 92 / 415 / 418 / 94 / 228 are the drafter's [DR] (main changes no daemon or mcp path, so the arithmetic holds if nothing else moves).
- launchd's reaping speed under X-1 (the check: 6 of 6).
- Whether the seat's tool adds its trailer to a merge commit (the FINAL allows either).
- git's cleanup behaviour, which I reasoned rather than ran.
- Whether the app test n-3 does fail against `N` (it was read, not run: the app test needs its own build).
- That `df -g` floors rather than rounds (the rule reads the printed integer either way).
