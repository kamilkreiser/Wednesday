VERDICT: GO WITH NOTES — head 3ab8f12bb5a02d92c0e2ef4db0650fd3b64b67de

# QA-GATE-BIND-B-R3 — third check of branch `gate-bind-b`, the second fix round only

Seat QA-GATE-BIND-B-R3, 2026-11-30 from 21:45, name `a09759`. Brief: `FRIDAY/2_Project_Files/friday/briefs_drafts/2026-11-30_coagent_QA-GATE-BIND-B-R3_check_brief.md`. STATUS: `coagent/5_Project_History/STATUS_QA_GATE_BIND_B_R3.md`. Evidence: `gate_gate_bind_b_r3_tests/` beside the verdict.

Short paths: `<W>` = `coagent/tools/tmp/qgbbr3/a09759`, `<T>` = `coagent/tools/target/qgbbr3-a09759`, `<C2C>` = `0_Brain/reference/2026-11-16_claude-to-claude` in FRIDAY.

## BLUF
- **GO WITH NOTES.** All four re-corrected sentences are true read as written, against my runs and the record I searched. 0 of the 11 possible NO GO findings.
- **The round is words only:** two files (`BACKLOG.md` 3 lines appended, `docs/DAEMON.md` the one sentence). No code file touched. fmt and 12 tests pass; 350 tests before and after.
- **Behaviour:** main vs head, 12,041 calls per run, two runs: no decision, exit code or error text differs; the only change is that "requested by peer key …" is gone from the questions.
- **Left for a later lane (not written this round):** two older sentences are still untrue for a window whose read came back empty (N-1).

## Section 0 — what was judged
Confirmed at start (21:47) and again at 22:25: `ls-remote` gate-bind-b `3ab8f12bb5a02d92c0e2ef4db0650fd3b64b67de`, main `945087df630682d89bba4751ab79371842472471`; head's one parent `d37f2d1bda28884a4d9f9b1d5f91bc01e70eafe7`; merge-base = main; one commit; numstat `d37f2d1..3ab8f12` = BACKLOG.md 3/0, docs/DAEMON.md 3/3. Fetched into my own new bare repository `<T>/gho`. Main not merged, not judged. No STOP.

## R1 to R6
| id | result | control (reported) |
|---|---|---|
| R1 scope | PASS: exactly `BACKLOG.md`, `docs/DAEMON.md`; modes unchanged | `55f64a1 d37f2d1` reports four paths |
| R2 DAEMON.md | PASS: one hunk, lines 821-823, inside §8 "Decisions"; old sentence 1→0, the second verdict's F-1 text 0→1 (read from its file by program); rest equal after whitespace runs are made one space | one byte changed at three other places, and in the neighbouring sentence: each reported |
| R3 BACKLOG | PASS: `d37f2d1` a byte prefix; 1975→1978 lines, +1449 bytes | flipped byte at offset 0, 183364 and the last old byte: prefix False |
| R4 tests | PASS: `cargo fmt --all --check` rc 0; `--test gbb_gate` 2 passed; `--test la_wrap` 10 passed; `--list` of `coagent-daemon` 350 = 350, same (binary, name) entries | one name edited in a copy: reported both ways |
| R5 words | PASS: W-1, W-2, W-3, W-4 TRUE (below) | per row |
| R6 pointers | PASS: lines 1976/1977/1978: quoted entry names found once each as an entry's first words outside the correction lines (1962, 1967, 1967); each field is in its entry; exactly one first-round line each names the same entry and field (1973, 1974, 1975) | one byte changed in each quote (3 positions): 0; another field name: no line |

## R5 — the four sentences
Cells (`<W>/scratch/r3h.py`, evidence `harness/`): real `coagent-hook`, real `coagentd`, release builds of `945087d` and `3ab8f12`, host and guest both gated, loopback. Host sessions: N never reads; X approved read then refused reads (`gate_missing`); V approved `wait`, read never made; E empty `wait` only; B empty `inbox_read` only; R named read of a message; Q named `wait` with a message; guest session G never reads. 51 tool shapes, 6 modes and none, ConfigChange, unreadable and non-`PreToolUse` input, IPC `gate`; phases: no session, active, active after a host restart, ended, ended after restart, a second pairing, 256 further tainted sessions, daemon stopped. Seeds 3991809881 and 1700049065, 12,041 cells per run; base run twice on the first seed: 12,041 equal.

| W | verdict | what shows it (per seed, both seeds alike) | wrong-reading control |
|---|---|---|---|
| W-1 DAEMON.md | **TRUE** | N, X, V, E, B, G and also R, Q: decision, exit code, stderr equal base vs head in every cell; 0 differences besides one removed clause (4,913 cells). Head "requested by" in reason, stdout, stderr: 0 of 12,041 (base reasons: 4,913). Stopped daemon: exit 2, no output, base and head (154 cells per host session, 54 for G). E and B are also allowed 30 times each, the same at base | in copies: N `ask`→`allow` 1 reported; stopped exit 2→0 1 reported; one byte added to a reason 1 reported |
| W-3 BACKLOG "Symptom" | **TRUE** | base asks while a session was on file as active: 4,913, each holds the clause once. Held as tainted at the call (E, B, R, Q): 2,080, all directly before the peer-text clause. Not held (N, X, V, G; E, B, R, Q before their read, and after the 256 evicted them): 2,833, all at the end. 0 against. No-session and ended asks: no clause | clause moved mid-reason in copies (N, E, R): "other", flagged |
| W-2 BACKLOG "Discovered" (refusal text) | **TRUE** | earliest record of the gap that I found: `STATUS_GATE_BIND.md:101` (and :201), the build seat's "Part A built" section, above its "22:04" line, beside commit `8bd1591` (11-29 22:03). First check verdict W-3 "CONFIRMED … the first text is now untrue" (run 11-30 00:30-02:15); second verdict N-6 carries the round-1 Notes, W-3 among them | `takes no argumentz`: git 0 and 0 |
| W-4 BACKLOG "Discovered" (clause) | **TRUE** | earliest record of the fault that I found: `<C2C>/p1p_review/live_demo_report.md:56`, surprise 5 (session 11-19 22:05-22:15, commit `741fa7aa5b` 22:16:23); note 13 :34 LD-2 (`7152054e55`, 11-20 09:49); row G44 in note 25 from its first commit `b9e2161f45` (11-24 19:23), still there | `requested by peer kez`: only the second check's own control lines (11-30), none earlier |

A size probe, for W-1: the longest ask I could make at base was 330,255 bytes (384,257 as JSON), against a reply bound of 2,074,720 (`limits.rs`), so I found no input where the shorter head reason changes a decision (13 probe calls, of which 4 were answered with an ask, `logs/size.log`; the general bound is reasoned from `text.rs` and `MAX_EXEC_BYTES`).

### The whole-record search (done before I opened the seat's "ADDENDUM 3" section; see C-1)
| scope | W-2 phrasings | W-4 phrasings |
|---|---|---|
| files, by program: 121 `STATUS_*.md` (the seat's own file only to line 239), 6,610 files under `<C2C>` (PDFs through pdftotext), 421 coagent files of `briefs_drafts`, CLARIFICATIONS, DESIGN_POINTER, history.md; 0 unread; each file with its adding commit, else its mtime | "takes no arguments", "literally true", "no arguments", refusal near `call_id`, untrue/stale near `inbox_read`/refusal, optional argument near refusal, refusal stays, "two texts for one" | "requested by peer key", "requested by(_peer)", "requester", origin = Member(peer), own window/calls near peer, attributed/labelled near peer, every call near origin, who asked |
| `git log --all -S` and `--grep`, project and FRIDAY (full history; a second FRIDAY pass dated 11-16 onward to list CoAgent commits) | project -S "takes no arguments": 11-17 (original text) … `8bd1591`; FRIDAY CoAgent: 11-29 17:36 (T sheet, `audit_seal`), 21:04 (GATE-BIND brief). "literally true": 11-18 (three other matters). --grep: no hit on this gap | project -S: `ab40460` 11-19 17:12 (code), `8839ec5` 17:26 (replay output); FRIDAY CoAgent: `7c03ea4c83` 22:02 (replay logs), `741fa7aa5b` 22:16, `b6d0d0357e` 22:16:57 (daily note: "a real labelling defect"), `7152054e55` 11-20. --grep: nothing earlier on this. Earlier hits for "requested by"/"requester" (11-16 to 11-18) that I looked at are about audit accounting, grants and policy code, not this fault |

Earlier records I read and judged NOT to contradict (a reader who counts them as the discovery would rule otherwise):
- W-2: the GATE-BIND brief (11-29 21:04 draft, 21:05 final), W-17, quotes the refusal and says the commands will get a new argument; its RULING 7 keeps every M1 answer. It does not say the text will be untrue.
- W-4: design 03 (11-16, :152) says every call in a tainted session is treated as possibly peer-influenced, the owner's own included; the phase 1 brief (11-19 16:58, :80) orders origin = Member while a session exists; the code (17:12) and replay output (17:26, 22:02) print the clause. None says the question's words are wrong for the owner's calls; the 22:02 batched check's verdict had no hit for my words.

## Findings against the lane
**None.** NO GO kinds (a) to (e): 0 of 11.

## Notes (outside the NO GO list)
- **N-1 (Minor, pre-existing, the seat's listed sibling and the second check's N-2).** `docs/DAEMON.md:810-811` and `BACKLOG.md:1969` ("still names the peer whose text was released into / is in that session") are untrue for a session whose read came back empty: my E and B asks hold the peer-text clause with nothing released. It covers an empty `inbox_read` too (B), not only an empty `wait`.
- **N-2 (Note, carried from the second check's N-1, not re-run).** The activity view cuts a reason over 256 KiB; W-3 is true of the question's reason, which is what its entry is about. Reasons over that size exist (my probe, 330,255 bytes); I did not read their activity lines.
- **N-3 (Note).** The commit message says "when the requester clause was first written down"; the clause was in code at 17:12 that day (`ab40460`). The committed BACKLOG sentence says "Discovered …", which holds.

## Findings against the coordinator (apart; none changes the verdict)
- **C-1.** Section 1 asks for the second verdict and the lane's ADDENDUM-3 whole first, and both name the answers to W-2 and W-4; section 1 also lists the seat's "ADDENDUM 3" section as read-first while R5 wants my search before it. I held the seat's section back; my search was not blind to the other two.
- **C-2.** W-1 says "before the ruling" and the brief compares with `945087d`. When C-33 was given (11-29 22:49) main was `4aa9104`. By `git diff`, policy and hook crates are unchanged from there to `945087d`, and the `gate.rs` code lines I saw changed concern the read witness, not the verdict. So the sentence should hold against that point too (REASONED, not run).

## For the owner, in plain words
1. In my two runs, a window that was never given the PC's text was answered the same as before (asked, refused, or blocked while CoAgent is stopped; 12,041 calls per run, no decision or exit code different), and the change on screen is that questions no longer say "requested by peer key …".
2. The four rewritten sentences check out against those runs and the project's records, and this round changed words only, so I found nothing that stops the merge (still held behind your test session).

## What was NOT checked
A real Claude Code session or any model run; Windows; tools outside my 51 shapes; other daemon flags; session ids over 256 bytes; a grant or owner mode; a pairing with a different second peer (my re-pairing kept the same peer key); the activity view's lines. The whole test suite, clippy, the red script, any red or mutant build. `4aa9104` was not built. Records outside the scopes above (Claude session transcripts, the live board's own store, `coagent/tools` and worktrees, untracked files elsewhere), except as `git log` of the two repositories reaches them; wordings my phrasings do not match; dates rest on commit times, file placement and mtimes, and `STATUS_*.md` files are not versioned. The earlier checks' harnesses were copied and read, not run. No checksum of Claude settings files was taken (no Claude Code run, nothing installed).

## Rules, my slips, folders
No push, merge, fix, deploy or model run; nothing written to the repository or any branch; the write-capable deploy key used for `ls-remote` and fetch only; network otherwise `cargo fetch --locked`; I removed no file. Heavy-run count read before each cargo step: 0 each time. Slips: (1) three of my shell commands held a `cd /tmp` or `cd /private/tmp`, against "never `cd`" (none of them wrote anything there); (2) one `git status` in FRIDAY without `--no-optional-locks`, which may have refreshed that index; (3) STATUS lines during waits were mine by hand, not a 15-minute loop, with one gap of about 16 minutes (22:09-22:25); (4) my first harness run failed in my own step (waiting for a reconnect that does not happen after a host restart), and one wait command of mine never matched; both stopped by me and kept or noted. The Claude harness saved its own tool outputs outside my folders (under `coagent/4_Credentials/.claude/` and `/private/tmp/claude-501/`). No process of mine left (`pgrep -fl qgbbr3-a09759`: none). `<T>` 2.2G; `<W>` 38M; `/private/tmp/qgbbr3-a09759/` 202M; evidence about 500K.
