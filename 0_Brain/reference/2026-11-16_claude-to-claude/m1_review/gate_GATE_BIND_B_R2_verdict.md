VERDICT: NO GO — head d37f2d1bda28884a4d9f9b1d5f91bc01e70eafe7

# QA-GATE-BIND-B-R2 — second check of branch `gate-bind-b`, the fix round only

Seat QA-GATE-BIND-B-R2, 2026-11-30 20:08 to 20:34, name `b4af4a`. Brief: `FRIDAY/2_Project_Files/friday/briefs_drafts/2026-11-30_coagent_QA-GATE-BIND-B-R2_check_brief.md`. Head `d37f2d1bda28884a4d9f9b1d5f91bc01e70eafe7` (parent `55f64a1`), main `945087df630682d89bba4751ab79371842472471`, fetched into my own new repository. STATUS: `coagent/5_Project_History/STATUS_QA_GATE_BIND_B_R2.md`. Evidence: `gate_gate_bind_b_r2_tests/` beside this file.

Short paths below: `<W>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgbbr2/b4af4a`, `<T>` = `…/coagent/tools/target/qgbbr2-b4af4a`, `<C2C>` = `0_Brain/reference/2026-11-16_claude-to-claude` in FRIDAY.

## BLUF
- **NO GO on words only: 4 of the 9 corrected sentences are not true as written** (W-1, W-6, W-7, W-8). No code change is asked. All four are the first check's own replacement words, copied by the lane as ordered.
- **Two of them are dates/finders, and are plainly wrong:** the refusal-text gap was written down on 2026-11-29 by the build seat, before the first check began (W-6); "requested by peer key" on the owner's own calls was written down on 2026-11-19, not 11-20 (W-8).
- **Two are edges:** a window whose only `wait` came back empty is asked with "peer text in this session from: …" although it had none (W-7); a window that never reads is never answered `allow`, yet W-1 lists it (W-1 rests on the brief's counting rule, see "against the rulings").
- **The rest holds:** four files, no code byte, BACKLOG append-only, fmt and the two test binaries pass, 350 tests before and after, pointers resolve, W-2, W-3, W-4, W-5, W-9 true; in my runs no decision or exit code changed.

## Section 0 — what was judged
Confirmed at start and again at 20:32: `ls-remote` gives gate-bind-b `d37f2d1…`, main `945087d…`; one parent `55f64a1…`; merge-base = main; numstat `55f64a1..d37f2d1` = BACKLOG.md 5/0, gbb_gate.rs 4/2, docs/DAEMON.md 6/3, red-controls-daemon.sh 3/1. No STOP.

## Proofs R1 to R6
| id | result | control (reported) |
|---|---|---|
| R1 scope | PASS: exactly the four paths | `945087d 55f64a1` reports seven |
| R2 no code byte | PASS: gbb_gate.rs 6 changed `-U0` lines, script 4; all whole comment lines; comment-stripped files byte-equal (6991 and 26866 bytes) | one code byte changed: reported (stripped unequal, 2 bad lines) in each; one comment marker removed: reported (1 bad line) in each |
| R3 BACKLOG | PASS: `55f64a1` is a byte prefix; +5 lines, +1808 bytes (1970 to 1975) | one flipped byte at offset 183364: prefix False |
| R4 tests | PASS: `cargo fmt --all --check` 0; `--test gbb_gate` 2 passed; `--test la_wrap` 10 passed (target compiled from `head/`); `--list` of `coagent-daemon` 350 = 350, same (binary, name) set | one name edited in a copy: reported both ways |
| R5 words | **FAIL: W-1, W-6, W-7, W-8** (table) | per row |
| R6 pointers | PASS: 6 quoted entry names in the 5 lines (line 1 holds two), each exactly once as an entry's first words outside the correction lines; each quoted field once in its entry; `docs/DAEMON.md §8 "Decisions"` heading once; "STATUS Item 0" 0 at `d37f2d1` | one byte changed in each quote: 0; "STATUS Item 0" at `55f64a1`: 2 |

## The nine sentences (each read as written, alone)
Runs used. **D1** = the first check's harness and comparer (copied, sha256 in STATUS), release builds of `945087d` and `d37f2d1`, fresh targets, seeds 80436312 and 529620435: 281 cells per run; base = a second base run (one seed) 281 equal; base vs head 82 differences, all the requester clause (allowed 37 hook, 41 activity, 4 IPC), 0 others; its 7 controls fire. **D2** = my own cells, same builds and seeds: 3045 per run (host and guest both gated; a never-reading session N, an empty-`wait` session E, a named-read session R; 42 tool shapes, 6 modes, ConfigChange; no session, active, ended, restarted, stopped): base vs head 2038 equal, 1007 clause removed, 0 other; a planted N `ask`→`allow` is reported. **M** = plants on copies of `d37f2d1`, own targets, each log showing `coagent-daemon` compiled from its own path; the unplanted head: 4 of 4 tests in the two guard files pass.

| W | where | what decides it (counts are per seed where D1/D2) | inputs / against | wrong-reading control | verdict |
|---|---|---|---|---|---|
| W-1 | DAEMON.md:820-823 | S2 (never reads), D1: 135 cells, 0 decision or exit differences, 40 text changes all exactly the clause; "requested by" at head 0. Bracket, S2 hook cells: ask 36, deny 16, block 4, stopped block (exit 2) 14, **allow 0**. D2 session N: 1518 hook cells: ask 1000, deny 260, block 5, stopped 253, **allow 0**. Code: `gate.rs:387` calls `decide()` with no mode and the daemon adds no approval, memory or grant, so the one allow is `PostSessionRead`, which needs a tainted session | S2 135 + N 1522; **1 listed decision never occurs** | S2 `ask`→`allow` planted in a copy: 1 reported | **UNTRUE** (by the brief's rule) |
| W-2 | DAEMON.md:823-826 | M-8 (the copied diff; +/- lines identical): `p1p_taint_persists` red `:82:5` allow/ask, `la_every_decision` red `:93:5` "the excluded write". M-9: both green. The words carry "while another session is tainted" and "Bash calls alone" | 2 plants / 0 | M-9 stays green; head green | TRUE |
| W-3 | BACKLOG.md:1971 | M-8 red; my M-8u (every call of a never-tainted session, no condition) red (`:34`, `:87`); M-9 and M-9u (Bash only, no condition): both named tests green | 4 plants / 0 | M-9 stays green | TRUE (Note N-4) |
| W-4 | gbb_gate.rs:14-17 | same four plants; pointer once | 4 / 0 | M-9 stays green | TRUE (Note N-5) |
| W-5 | BACKLOG.md:1972 | refusal text equal base = head: 9 request shapes (D2) and the `{call_id, x}` cell (D1). IPC `gate` `reason`: 10 asks while active lost the clause (6 D2 + 4 D1); denies and the 4 no-session/ended cells unchanged | 10 refusals + 10 asks (6 other cells unchanged) / 0 | refusal +1 byte in a copy: 8 of 9 equal; base reason planted as head: 0 of 6 lost it | TRUE |
| W-6 | BACKLOG.md:1973 | `STATUS_GATE_BIND.md:101` (the build of 11-29; the line sits above that seat's "22:04" line) and `:201`: "that text is now not literally true". The first check's brief line 15, written before the check began (00:30), lists it as "the seat's own Note [S :201]"; its verdict row says "CONFIRMED". "carried by its second check (N-6)" is true | 5 records / **1** | one byte changed in the searched phrase: 0 hits | **UNTRUE** |
| W-7 | BACKLOG.md:1974 | D1: 82 base asks while active, each once, at the end or before: 0 against. D2: 1007 base asks: N 403 and guest 200 at the end, R 203 before: fit. **E 201: clause before "peer text in this session from" in a session that had no peer text** (its one `wait` answered `messages: []`, `timed_out: true`, nothing had been sent) | 1089 / **201** | clause moved to mid-reason in a copy: neither position, flagged | **UNTRUE** |
| W-8 | BACKLOG.md:1975 | `<C2C>/p1p_review/live_demo_report.md` (session 2026-11-19 22:05-22:15; only commit `741fa7aa5b`, 11-19 22:16:23) line 56, "Surprises" 5, already says it. Note 13 `:34` (11-20 09:49) cites that report as "(Surprise 5)". "in the plan's gap list since 2026-11-24" is true (`b9e2161f45`) | 3 records / **1** | `git log -S'\| G4X \|'`: empty; altered phrase: 0 | **UNTRUE** |
| W-9 | red script :302-304 | M-8 red on both; my M-all (literally every call of every session) red on both (`:34`, `:87`); M-9 green; pointer once | 3 plants / 0 | M-9 stays green | TRUE (Note N-3) |

## Findings against the lane — NO GO, CLOSED fix list (kind (d), 4 of at most 9; kinds (a), (b), (c), (e): 0)
BACKLOG is append-only: fixes 2 to 4 are new dated correction lines naming the entry by its first words, as the five before them.

**F-1 (W-1), `docs/DAEMON.md:820-823`.**
Reproduce: `python3 -B -I "<W>/scratch/an_copied.py" | grep '"allow" for S2'` → `base 0, head 0`.
Fix in words: "A session that never had peer text released to it gets the same decisions as before the ruling, a stopped daemon's block included; like every session's, its questions no longer name a requester (CLARIFICATIONS C-34)." (the bracketed list goes).
Checked against: D1 S2 (135 cells) and D2 N (1518 hook + 4 IPC) and E (760), two seeds, base vs head: decisions and exit codes equal. NOT checked: a real Claude Code session; Windows; tools outside my 42 shapes; other daemon flags.

**F-2 (W-6), `BACKLOG.md:1973`.**
Reproduce: `grep -n 'literally true' "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_GATE_BIND.md"` → lines 101, 201.
Fix in words: "Discovered: 2026-11-29 by GATE-BIND's build seat, while building that lane; confirmed by GATE-BIND's first check (W-3, 2026-11-30); carried by its second check (N-6)."
Checked against: those two lines (the date is read from their place in that file; it has no per-line time), the first check's brief, both verdicts. NOT checked: an earlier record in other words (I searched the phrase "takes no arguments" in `briefs_drafts` coagent files and `coagent/5_Project_History` only).

**F-3 (W-7), `BACKLOG.md:1974`.**
Reproduce: `python3 -B -I "<W>/scratch/w7_repro.py" "<T>/t-rel-base/release" /private/tmp/qgbbr2-b4af4a/r` (any short existing folder will do) → empty `wait`, then an ask holding both clauses.
Fix in words: "while a session was active every ask's reason held "; requested by peer key <the peer's key>": at the end, or, in a Claude Code session the gate held as tainted at that call (after a witnessed read or `wait`, an empty `wait` included), before "; peer text in this session from: …"."
Checked against: D2's 1007 base asks per seed (never-reading, empty-wait, named-read, gated guest; 6 modes) and D1's 82. NOT checked: a taint by an empty `inbox_read`; the 256-id eviction (reasoned only); the activity view's copy of a very long reason (Note N-1: if the sentence is meant to cover the view, it needs "; the activity view cuts a reason over 256 KiB, and its copy need not hold the clause").

**F-4 (W-8), `BACKLOG.md:1975`.**
Reproduce: `git -C /Volumes/Laptop-DEV/FRIDAY log --format='%h %ad' --date=iso -- 0_Brain/reference/2026-11-16_claude-to-claude/p1p_review/live_demo_report.md` → `741fa7aa5b 2026-11-19 22:16:23`; line 56 of that file.
Fix in words: "Discovered: 2026-11-19 in the phase 1 preview's live demo (its report, surprise 5); in the next-round plan 2026-11-20; in the plan's gap list since 2026-11-24."
Checked against: that report and commit, note 13 line 34, `git log -S'| G44 |'`. NOT checked: a record before that report in other words (the 22:02 batched check's verdict has no match for "request|peer key|label").

## Notes (outside the NO GO list; for a later lane)
- **N-1 (Note).** The activity view cuts a reason over 256 KiB (`activity.rs`, documented). At base, a Bash command of 60,000 newlines (and one of about 50,000 bytes of DEL words) was asked with the clause at the end, while the activity line's cut reason held it 0 times. I read "every ask's reason" as the answer's.
- **N-2 (Minor, pre-existing behaviour).** An empty-`wait` session's question says "peer text in this session from: <key>" at head too, though nothing was released. `docs/DAEMON.md:810-811` and `BACKLOG.md:1969` ("still names the peer whose text was released into / is in that session") are untrue for it; neither was written this round. DAEMON.md:858 itself says an empty `wait` taints.
- **N-3 (Note).** The red-script comment says "every call" without "of a session never given peer text, while another is tainted". No plant of mine shows it false. The block's older words "No GBB-2: the ruling's guard…" sit under the C-34 heading; the guard is C-33's.
- **N-4 (Note).** W-3's line drops "while another session is tainted", which the entry it corrects had (M-8u shows the words hold without it); it also reads "in the entry … the guard named in the entry", and lines 3 and 5 read `"Discovered": Discovered:`.
- **N-5 (Note).** "`la_every_decision`" is true of the test function. Its file also holds `la_reason_is_the_gates`, which an unconditional Bash pass-through turns red (M-9u, `:160`).
- **N-6 (Minor).** Neither named guard test calls a never-tainted session while a CoAgent session is active: my plant M-8a (pass it through only then, another tainted) leaves both green. `gbb_over_bound_event_keeps_the_live_witness` goes red on it (`gbb_gate.rs:177`). No sentence judged here says otherwise, but it is the situation the owner's ruling is about.
- The seat's listed sibling `gbb_gate.rs:13` "keeps being decided as before": not judged.

## Findings against the coordinator's rulings (apart; none is a NO GO reason by itself)
- **This brief, W-1:** "count each for S2" decides W-1. Under the sentence's own subject ("never had peer text released to it") the empty-`wait` session also qualifies, and it IS allowed after the link closes (36 cells per seed: Read, LS, NotebookRead), so each listed decision then occurs and every one equals base. A reader who rules on the subject would score W-1 true. I applied the written rule; F-2, F-3 and F-4 stand either way.
- **Lane ADDENDUM-2, section 2:** it ordered the words "in the verdict's wording". F-1 to F-4 are those words verbatim (first verdict lines 113, 117, 118, 119). The seat tested them as ordered, against the same records the check had read; for W-6 and W-8 the earlier record lay outside that scope.
- **This brief, W-9:** "(your M-8)" calls M-8 a pass-through of every call; M-8 passes only a never-tainted session's calls while another is tainted. I added M-all.
- **This brief, W-7:** it lists activity lines among an ask's cells; on a very long command the view's copy fails that test (N-1).

## For the owner, in plain words
1. In my runs your other Claude Code windows were answered as before (asked, refused, or blocked when CoAgent is stopped; a window that never reads the PC's messages was never let through unasked), and the only thing that changed on screen is that questions no longer say "requested by peer key …" (0 other differences in 281 copied and 3045 own cells per run).
2. I still say NO GO because four of the nine rewritten sentences are not exactly right (two name the wrong day or finder, one overlooks a window whose wait came back empty, one lists "allow" for windows that never get it): it takes a few words to fix and no code.

## What was NOT checked
The red script (`scripts/red-controls-daemon.sh`), not run. The whole suite on M-9 or on any plant (only the named tests; `gbb_gate` also on M-8a). The whole test suite and clippy at the head. A real Claude Code session (no model run). Windows. The 256-id taint eviction; an empty `inbox_read`; a live grant or owner mode. The first verdict's other proofs (its PL plants, P9, P12, P13). The lane seat's probes and logs (not opened). `p10.py` was copied and not run. CLARIFICATIONS was not re-read for the new "C-34" pointer.

## Rules and folders
No push, merge, fix, deploy or model run; nothing written to the repository or a branch; I removed no file (the project's tests remove their own passing run folders; six failing plant runs' folders remain under the short folder's `tools/tmp/pg/`). Heavy-run count read before every cargo build and test: 0 each time. I wrote nothing of my own outside my three folders, STATUS, this verdict and its evidence folder; the Claude harness saved its own tool outputs outside them (one is the output of a FRIDAY `git log` that ran past the time limit and finished in the background), and the shell made and cleared its own heredoc temp files. No process of mine left (`pgrep -fl qgbbr2-b4af4a`: none). `<T>` 4.3G; `<W>` 4.2M; `/private/tmp/qgbbr2-b4af4a/` 202M; evidence about 900K.
