DL drafter notes for ADDENDUM-6 (DAEMON-LEFTOVERS fix round after NO GO). Drafter, 2026-12-12. Candidate: DL_fix_order_candidate.md (same folder).

WHICH MAIN: every main figure in the candidate rests on main = 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac (after Friday's 08:02 correction). The object was already in the local repo (`cat-file -t` = commit); my own `ls-remote origin main` printed 1d4f136d too. Nothing still rests on 00afbf1e: its name is gone from the candidate (`grep -c -i 00afbf1e` = 0; control `1d4f136d` = 6 lines).

## 1. The verdict's findings, counted by grade (verdict line numbers)
- NO GO reasons (N2): 2. N2-1 X-8 at :17-22. N2-2 X-7 at :24-28. Heading at :15.
- Major: 3. X-1 at :31-36 and X-9 at :37-41. Both are "over the cap, same kind, graded Major here because of the cap" (:30). F-F at :44-47 is a Major for the owning lane.
- Minor: 3. X-2 at :50, X-3 at :51, X-10 at :52.
- Notes in "Findings against the lane": 8 top-level bullets: :55, :56, :57 (two sub-items, :58 and :59), :60, :61, :62, :63, :64. That is 9 items if the sub-items are counted apart.
  - Notes elsewhere: 2 "Notes against the lane's STATUS (RULED 7)" at :175-177 (rows 3, 4, 7 and row 9); 1 "listed, not graded" at :312 (the Co-Authored-By trailer matches a folder name). The duplicates are :249 (= :61), :604 (= :56), :743 (= :58), :720 (= :55).
- Open (not the lane's): 1 at :67 (an outside SIGKILL of cargo).
- Findings against the coordinator: 10, at :70, :71, :72-76, :77, :78, :79, :80-83, :84-89, :90, :91.

Where each one goes in the candidate:
| finding | verdict lines | candidate |
|---|---|---|
| N2-1 X-8 | :17-22 | Item 2 (test dlp3) |
| N2-2 X-7 | :24-28 | Item 3 (test dlp4) |
| X-1 | :31-36 | Item 4 (test dlo5) |
| X-9 | :37-41 | Item 5 (test dlc2) |
| F-F Major | :44-47, plus coordinator finding 4 at :77 | Item 8 (a) BACKLOG; Closing (d) F-F rule; Closing (f) series (RULED 5) |
| X-2, X-3, X-10 Minor | :50-52 | Item 8 (b) BACKLOG, one entry |
| Note: zombie suffix wording | :55 | Item 8 (c)(1) BACKLOG; Item 4 says the words stay |
| Note: engine.rs:2535 reason | :56 | Item 8 (c)(3) BACKLOG, corrected (see section 6) |
| Note: Down-arm comment | :58 | Item 7 (a), fixed this round |
| Note: kill_pid doc | :59 | Item 8 (c)(2) BACKLOG (outside the W-10 functions) |
| Note: SIGTERM row missing | :60 | Item 6 (one red row) |
| Note: 5f1b881 message | :61 | named "not this round, no entry" (history) |
| Note: confirming after end | :62 | Item 8 (e) BACKLOG (owner's, by Friday's ruling on finding 10) |
| Note: IPC silence at restore | :63 | Item 7 (b), a docs sentence; landing sentence (iii) in Closing (g) |
| Note: :2196 figures | :64 | named "not this round, no entry" |
| RULED-7 Notes | :175-177 | named "not this round, no entry" (the check's runs confirm them) |
| (N) trailer Note | :312 | none for the seat; see section 6 |
| Open: cargo SIGKILL | :67 | not in the order (not the lane's; Friday's record) |
| Coord 3: file birth times | :72-76 | the header line: STATUS starts with a `date` read |
| Coord 5: the cap | :78 | ruled by Friday: all four in this round (Why section) |
| Coord 7: combined end state | :80-83 | Item 8 (d) BACKLOG (owner's) |
| Coord 8: landing sentences | :84-89 | Closing (g) |
| Coord 10: word after unproven end | :91 | Item 8 (e) BACKLOG |
| Coord 1, 2, 6, 9 | :70, :71, :79, :90 | Friday's; nothing for the seat |

## 2. The [DRAFTER] marks
- D1, the merge-in in this round. The model (SCANNER-WIRE ADDENDUM-2) puts the merge-in IN the fix round as Item 1, before any fix, with no build between the merge and the first fix item. It does not leave it to the landing order. I followed the model. Friday rules. With main at 1d4f136d (RELAY-NOTES landed), the shared path is still BACKLOG.md only (recomputed).
- D2: withdrawn. Friday ruled the cap (all four survivors get a test).
- D3, the X-8 test. (a) The input differs from the verdict's. I stop the guard (SIGSTOP), kill the relay, take the port, then send SIGCONT. The verdict's probe took the port 1 ms after the kill, which is a race against the daemon's restart. (b) The bound is 2 s, not the verdict's 1 s. Each status read is a process start (`coagentd ctl`), and under X-8 the hold is at least about 3 s. Friday may prefer 1 s.
- D4, the X-7 test with no product change. The first failed try is seen from the daemon's own log line "relay| relay-guard: the relay exited by itself". I read the code that makes that line (relay_child.rs:350-355 copies guard stderr; :679-693 prints the line on the relay's exit). I did NOT see the line in a log of a busy-port failure. If it is missing, the seat STOPs Q14. The alternatives, if Friday prefers: (i) a new diagnostic log line in ensure_own_relay giving the ms of the last try after the first failure (a product change, deterministic); (ii) a 4.0 s hold timed from the spawn (no change, but it fails at H if the daemon's first try comes more than 1 s after its spawn).
- D5, no red variant or row for the four new tests. Each is proven by applying the check's own mutant by hand. This departs from the model (it added a variant and a row per new test). Reason: variants would edit the mutants' anchor lines (for example the two `ensure_own_relay(false)` calls) and add product code, and the re-check re-applies the mutants by text.
- D6, the Down-arm comment at engine.rs:3083-3084 is fixed this round (an owned function; the new X-9 test contradicts the old wording). kill_pid's doc goes to BACKLOG (relay_child.rs:488-489 is outside the W-10 functions; the check's (D) rule allows relay_child hunks only inside the spawned task). engine.rs:292-293 (the Sess field doc) is judged accurate by its first clause, so there is no edit.
- D7, the engine.rs:2535 Note. It goes to BACKLOG, not a code edit: those comment lines are context lines of the check's X-4 and PL-2 hunks, so editing them would break a by-text re-application. The verdict's reading is also partly wrong (section 6).
- D8, the three docs sentences in the lane's DAEMON.md section (Item 7 b). They are optional, and Friday may drop them. They name the new cases and the IPC silence (:63).
- D9, no differential and no planted loosenings this round, because no executed product line changes (only a comment). This departs from brief Final (d).
- D10, the F-F treatment. I read "a red from it" as "the row not RED in the red script" (STILL GREEN), and I also covered the plain test failing in a clean run (R4's rule). Friday's correction makes RULED 5 apply, so the seat now also runs its own 10+10 F-F series (Closing f) with a fixed Fisher rule. The design (10 a side, the check's interleave, a STOP only when N is higher at p <= 0.05) is mine.
- D11, the merge message is given with `-m`, so that git's default "… into daemon-leftovers" (the branch name, which is also the seat's name) is not in it. Under a conflict, git keeps the -m text in MERGE_MSG for `commit --no-edit` [DR, not run].
- D13, the X-8 test exercises the `on_relay_exited` call only. A mutant that changes only the `on_tick` call (:3450) would survive it. Building the tick path needs a failed port-0 start, which I found no clean way to plant. Should it be a BACKLOG line? Friday rules.
- D14, under X-1 the red depends on launchd reaping the orphaned zombie before `/bin/kill -0` runs. The check saw this 6 of 6. The seat runs it 3 times.
- D15, the READY tail follows the brief's Final (g) (the SHA alone on the line above READY), not the model's "Head: <sha>". The check parsed the SHA-alone form [V:201].
- The expected counts in the candidate (415 listed, 413 passed, 92 result lines, 228 rows, 418 passed in the final clean run) are [DR]. They assume main adds no daemon or mcp test (checked: main changes no path under crates/coagent-daemon; I did NOT check crates/coagent-mcp, but none appears in main's 59 paths).

## 3. Outcome tables (every rule, comparison or count threshold in the order). In each, exactly one sentence applies.
T1 Item 1 merge-in (M0-M4). The inputs are A1 checks, the conflict list, the A3/A4 figures.
| result | sentence |
|---|---|
| A1 main != 1d4f136d | A1 STOP Q13 (checked first; nothing else runs) |
| A1 branch/HEAD/name differs | A1 STOP Q14 |
| A1 porcelain line | A1 STOP Q13 |
| cat-file not commit after one fetch | A2 STOP Q13 |
| conflict list = exactly BACKLOG.md | M1, then A3; then M0 or M4 |
| no conflict | M2: proofs on the committed file; blob as named, then A4; otherwise STOP Q13 |
| any other path conflicted | M3 STOP Q13 |
| any A3/A4 figure differs | M4 STOP Q13 |
| all as named | M0 |
Note: the A1 sentences are tried in order. A worktree that is both off H and dirty gets the first label met. The order says "Every one as named: go on", so any failure stops. Q13 and Q14 could both apply, but the sentence order decides which one is written.

T2 (p2), per mutant run. Each run has one result: passes / fails at the named assertion / fails at a listed fixture line / fails elsewhere.
| result | sentence |
|---|---|
| fails at named assertion (x1: all 3 runs) | R1 |
| fails only at a listed fixture line | R2: one re-run, then R1 or STOP Q15 |
| passes (x1: any of 3), or fails elsewhere | R3 STOP Q15 |
For x1, one fixture fail among the three runs falls under R2 for that run. R1 needs all three runs to end at the named line after R2's re-run.

T3 (p1). A test is green (R0) or red (R4: one alone re-run, green then go on / red then STOP Q16). Build failure: R5.

T4 Closing (b), the --list set difference.
| added | removed | sentence |
|---|---|---|
| exactly the 4 | none | go on |
| anything else | any | STOP Q14 |
fmt/clippy: a line in the 7 paths that this round wrote → fix and rerun; a file in main's 59 that is unchanged since M → Note; anything else → STOP Q16.

T5 Closing (c), the daemon suite. All pass → go on. A failure → R4 (re-run alone: green then go on / red then STOP Q16 with the main line).

T6 Closing (d), the red script rows. Each row result is one of RED / STILL GREEN / BUILD OR HARNESS ERROR.
| state | sentence |
|---|---|
| all 228 RED | D0 |
| only F-F STILL GREEN, all else RED | D1, then the F-F rule |
| any non-F-F row not RED, or F-F build error | D2 STOP Q15 |
| row count != 228 | D3 STOP Q14 (checked first, by program) |
| final clean run not green | D4 (R4 per test) |
D4 is about the final run. It can hold together with D0 or D1. It is a separate check, not a competing sentence for the rows.

T7 the F-F alone runs (3).
| RED count | sentence |
|---|---|
| 1, 2, 3 | counted RED, go on |
| 0 | STOP Q15 |

T8 the F-F series (f), 10+10. Let g_N and g_D be the not-RED counts and p the one-sided Fisher value.
| condition | sentence |
|---|---|
| p <= 0.05 and g_N > g_D | STOP Q15 |
| otherwise (p > 0.05, or g_N <= g_D) | record, go on |
Void runs: one replacement per place; a second void → STOP Q14.

T9 the slot rule.
| df (either volume) | loads (two reads) | sentence |
|---|---|---|
| Available <= 5 | any | STOP Q14 disk (the df is read first) |
| >= 6 on both | both < 8.00 | start |
| >= 6 on both | either >= 8.00 | wait 5 min, then repeat the reads |
The mechanism's next action: after the 5-minute wait, take df and two uptime reads 20 s apart, and apply the same table. It loops with no limit and writes each wait to STATUS. I gave no cap. Friday may want one (for example STOP after 60 minutes of waiting).

T10 the whole red-script budget: run 1 always; run 2 only after a byte under crates/ or in the red script changed after run 1 started, or when a STOP answer orders it; run 3 → STOP Q14.

T11 the STOP labels: the first time a cause appears → STOP Q<n>; the same cause after an answer → STOP Q<n> AGAIN; a new cause under an answered label → a new STOP Q<n> naming it.

T12 the thresholds inside the new tests (H = new head, X = mutant) [DR]:
| test | H | mutant | margin |
|---|---|---|---|
| dlp3: slowest status < 2 s | about 0.04-0.5 s (one failed try plus a port-0 start inside the engine) | at least about 2.9 s (the 3 s retry while the port is held 5 s, less one poll gap of about 0.1 s) | about 1.5 s on the H side, about 0.9 s on the X side |
| dlp4: drop at 3.75 s after the first-failure line | the last try starts at most 3.0 s after failed_at, so the port is busy, giving a new port | tries go on until 4.5 s, so a try in (3.75, 4.5] gets the port | H fails only if a single try's bind takes more than about 0.7 s; X fails to go red only if tries are spaced more than 0.75 s apart |
| dlo5: suffix present | pid_alive true on a zombie (machine fact [V:719]) | reaped by launchd before kill -0 (6/6 [V:722]) | timing on the X side only, hence 3 runs |
| dlc2: lines == 2, texts == 2 | 2 / 2 [V:741] | 1 / 2 | deterministic (a per-process static) |

## 4. Mechanisms the order starts or keeps (read to their next action)
- The daemon's saved-port retry (engine.rs:1099-1110). After each 250 ms sleep: if more than 3 s have passed since failed_at, break and start on port 0 (`spawn_relay(0)`); otherwise try the saved port once more, and on success use it.
- on_relay_exited (engine.rs:3463-3506). The next actions are kill_pid(orphan), then wait_pid_gone (3 s), then ensure_own_relay(false): one try on the saved port, then port 0, then relay_moved set (:1133-1159).
- The guard (relay_child.rs:678-705). While the relay runs, after a SIGCONT, its select on relay.wait() returns. It prints "relay-guard: the relay exited by itself …" and exits, and the daemon's task then sends RelayExited (:408-416).
- The dlp4 holder thread polls the log every 10 ms. When the first new GUARD_SAW_EXIT line appears, it sleeps after_ms and drops the listener. After 15 s with no line, it panics and the join fails the test.
- The dlp3 poll loop: a status read every 50 ms for 5 s, then the assertions.
- The slot-rule wait loop and the F-F re-runs: see T9 and T7.

## 5. Verified at source, and how (all read verbs only)
- Commits: cat-file H, 00afbf1e, 1d4f136d = commit. merge-base H M = D. D..H = 6; D..1d4f136d = 32. 1d4f136d contains 00afbf1e and fc59c31c (merge-base --is-ancestor, rc 0).
- Shared paths: comm -12 of the sorted name-only lists gives BACKLOG.md only (control: it prints BACKLOG.md). Main has 59 paths: apps/desktop 40, crypto 7, cli 5, relay 3, proto 1, docs/CRYPTO-GLUE 1, scripts/red-controls-pair 1, BACKLOG 1. Protected paths among main's: 0 (control 1). Daemon, red script, DAEMON.md and root Cargo among main's: 0 (control: crypto 7 against 00afbf1e).
- BACKLOG figures (python over git show blobs): D 426922 B, H 440760, M 462494. D is a byte prefix of H and of M (control: a flipped byte is not). Result 476332 B / 2530 lines, blob 117922ce… (control: M's blob recomputed = git's 21cb1bdd…). Markers 0 in every file.
- Merge tree 2e3ca74c…, computed two ways. Controls: M tree b1b36a1c… recomputed equal to rev-parse; H tree 3377d570… recomputed; D + the lane's paths = H.
- Tree and blob ids from rev-parse: apps c7c8b601 (M), d23bcdee (D, H); crypto c7d539fd, proto 2169b4a3 (M); build.rs H 3d7da4f3; M0-OUTCOMES H 6c06659a, M = D 271313ec.
- Code at H (git show cf0e2bea:…): the relay_child stop arm :418-455 and its order :433-446; kill_pid doc :488-489; guard spawn and stderr copy :350-355; the guard's relay-exit line :679-693; engine ensure_own_relay :1063-1126 (the const at :1092); spawn_relay :1259-1276 (no log on failure); the relay_moved logic :1133-1159; Down arm :3079-3101; on_tick call :3450; on_relay_exited :3463-3506; the :2535 comment. Tests at H: dl_saved_port (holds from before run.start, :41-45), dl_orphan, dl_cert_line; common/mod.rs (tools_dir, ctl_raw spawns coagentd ctl, wait_until 50 ms, Run::start 15 s); rr_support helpers; the red script's rows (227, DL-1 end and shutdown only, no sigterm row: count 0 with control shutdown 1).
- Anchors [CNT] with Python str.count over the H blobs: every anchor the candidate names is 1, except `ensure_own_relay(false)` = 2. New test names and tags count 0 (controls: the existing dlp tags 2, dlo 1, dlc 1).
- Fisher p for 3/20 against 1/20 = 0.3025 (confirms [V:629]). (3/20)^3 = 0.0034.
- The mutant diffs exist in <ev>/M (x1, x7, x8, x9). x1's body matches the verdict's :336-360 (diff showed only the header and fence lines differ).
Could not verify: that the "relay| relay-guard: the relay exited by itself" line appears in a real busy-port failure (D4); every sketch compiling (nothing was built); git's MERGE_MSG behaviour with -m under a conflict (D11); runtimes; the expected counts (D12 values in section 2); main's changes to coagent-cli (args.rs, identity_file.rs) not changing the `coagent relay` behaviour the dl_ tests rely on (not read).

## 6. Findings against the verdict, the brief, earlier addenda, the coordinator
Against the verdict:
- :56 and (W) :604 say the comment's reason "(the installed app compares it)" is "not in the app source at H or M". The app's own real-daemon test does compare the whole reply: apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs:42-45 at H and :63-64 and :224-226 at 00afbf1e (read). Brief W-4 cites it. So the comment's wording ("installed app") is loose, but its reason exists, in the app's test. The Note is partly unproven at source.
- :57-58 names only the Down-arm comment as wider than the code. The Sess field doc at engine.rs:292-293 says "cleared by a successful attach" too. Its first clause ("the last failed attach found …") does cover other-cause Downs, so it is not false. I list it for completeness.
- :12 and :94-97: the merge readiness was tested against main 82617ae. Main is now 1d4f136d (LINK-UI, PAIR-HARDEN, RELAY-NOTES). I recomputed that the shared path is still BACKLOG.md only, but no run holds the new main.
- :22: the X-8 fix as written ("my listener taking its port 1 ms later") is a race. :28 accepts timing from the first failure "a log line, or a test hook" without naming that an existing copied guard line serves.
- X-1 (:31-36): the only moved outcome is log text (the verdict says so at :34). The new test pins that text in the case Note :55 calls loose. This is consistent but should be said, and the candidate says it.
Against the brief:
- Brief §4 lists `docs/DAEMON.md` and W-10's functions. The kill_pid doc fix is outside them, so it goes to BACKLOG.
- Brief §7 says scratch goes under coagent/tools/tmp/dl. The disk is short, so departure 7 moves it to /private/tmp.
Against the earlier addenda:
- ADDENDUM-5's BACKLOG text ("head green 5 times on record against base 0") is contradicted by the check's base count (1/20). Item 8 (a) appends a correction; it does not edit the entry. That corrects the record; it does not reverse ADDENDUM-5's ruling (the row stays a timing effect of an older test).
- ADDENDUM-2 (Item 8 withdrawn) still stands. The brief's sentence "if RELAY-NOTES lands first … the merge-in addendum re-runs your Item 8 test" is moot: there is no Item 8.
Against the coordinator:
- The commission's "no seat name in any commit message": the seat name equals the lane name and the branch name (daemon-leftovers). git's default merge message would carry it, hence the `-m` (D11). The lane's committed words at H already say "lane DAEMON-LEFTOVERS" throughout BACKLOG and DAEMON.md. My BACKLOG entry texts do the same, as a lane name. If Friday counts that as a seat name, every entry needs rewording.
- The tool's Co-Authored-By trailer contains a word equal to a folder name (verdict :312). It will appear again in this round's commit messages unless the seat's tool is told otherwise.
- The commission said "the merge-in of main 00afbf1e". It has been corrected to 1d4f136d by Friday's message; every figure has been recomputed.
