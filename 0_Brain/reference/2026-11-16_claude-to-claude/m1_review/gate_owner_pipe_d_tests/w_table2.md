
## (W) The words, sentence by sentence (line numbers at H; "P" = my probe on H, "L" = my stall loop, "S" = my suite run)

### docs/DAEMON.md section 7a
| # | sentence (opening words) | every mode and input it covers | evidence | mark |
|---|---|---|---|---|
| 1 | "Nothing uses the channel yet, and it carries NO owner control: no mode switch, no session answer, no frame that changes a gate decision." | all inbound frames | check_ack owner.rs:234-267 takes `hello_ack` alone; `channel()`/`socket_taken()` named outside owner.rs by nothing in `src/` | true |
| 2 | "Without the flag nothing is read from standard input or written to standard output." | the daemon's run | main.rs:204, :283; (F) | true of a running daemon; `--help` and the subcommands print without the flag (W-5): WIDER as a bare sentence, its context is the running daemon. Minor |
| 3 | "On Windows the flag is refused with one sentence and exit 2, before anything starts (type-checked for Windows, not run there)." | Windows | main.rs flag place, refusal owner.rs:54; not run here | true by reading; says itself that it was not run |
| 4 | "The flag is not in `--help`." | - | `--owner-pipe` is in no line of USAGE | true |
| 5 | "`n` is 1 to 4096 towards the daemon and 1 to 65536 towards the starter" | 0, 1, 4096, 4097, u32::MAX | read_frame :274-289, frame :300-308; P length cases | true |
| 6 | table, `hello`: "once, the first frame, when the socket file is confirmed" | gated, ungated, stale file, other listener | clock :687 is the one sender; P hello cases | true |
| 7 | table, `state`: "one per valid `hello_ack`" | acks 1, 2; an ack and end of input together | reader :523-524, writer :546; P: no `state` in 20 of 20 when the input ends right behind the ack | FALSE IN ANOTHER WAY: a valid ack whose channel closes before the writer gets to it has no `state` (the behaviour is as ordered, the sentence is not). Minor |
| 8 | table, `socket_taken`: "at most once in the daemon's life" | every reason | `watching = false` :719; P watch cases, no second frame | true |
| 9 | table, `hello_ack`: "`proto` (at least 1)"; "any time after the `hello`" | 0, 1, u64::MAX | :256; P | true |
| 10 | "Each side's `seq` starts at 1 and grows by 1." | first, next, repeated, skipped, 0 | :259, :548; P | true |
| 11 | "The daemon is strict: an unknown type, a missing or extra key, or a wrong value type closes the channel." | each key absent, extra, mistyped | P, 24 such cases | true |
| 12 | "The daemon does not see a duplicated key (its parser keeps the last one)" | duplicated `seq` | P: answered `state 1` | true |
| 13 | "Before the `hello` the daemon reads ... it goes on when that process is itself and the two reads agree. A stale socket file, or another daemon's socket, is therefore not reported." | stale; second daemon; plain listener | confirm :616-645; P hello cases | true |
| 14 | "Known limit: ..." (four sentences) | the start race | by reading; P racer 60 of 60 named the daemon's own | true, the ruled limit said plainly |
| 15 | "What closes the channel: ..." (the list) | every CloseReason | P covers every one but `read error`; unit test `op_frame_read_error` for that one | true; three causes are not in the list: a thread that cannot start, no nonce, an outbound body over the bound (:553, :456, :490). Narrower. Note |
| 16 | "The checks on a frame run in this order, and the first that fails names the reason: length, JSON object, `v`, `type`, keys and value types, `seq`, nonce." | a frame before the `hello` with a wrong nonce | :262 sits between `seq` and nonce and is not named (W-2) | FALSE IN ANOTHER WAY, small: the before-the-`hello` check is left out of a list said to be the order. Minor |
| 17 | "Closed is final ... It is one value in memory that nothing but the tests reads yet: the daemon goes on gating." | every reason | State :166-212; P: "alive; gates" in every closed case | true |
| 18 | "The daemon cannot close its own standard output ... so a starter sees end of file when the daemon exits, not when the channel closes." | - | P | true |
| 19 | "After a close the daemon reads nothing more, so a starter's write may block once the pipe is full." | close by the reader; close by the writer or the clock | reader :500-515: after a close made by ANOTHER thread it is already inside `read_frame` and takes one more frame, then ends (W-3) | WIDER by one frame. Minor |
| 20 | "About once a second the daemon compares ... On a difference it sends one `socket_taken`, logs one line and stops watching." | gone, replaced, file, link, folder; `ipc` gone, replaced by a folder; `ipc` replaced by a FILE; `ipc` without search permission; channel closed | :697-719; P: eight reported as said; with `ipc` replaced by a file or made unsearchable nothing is sent or logged (`Unreadable`, :703) | WIDER in two inputs (the behaviour is what Item 4 orders, "any other stat error: no report"): no look succeeds, so nothing is said, for as long as it lasts. No program can take the name over unseen that way (a socket at a readable name is `replaced`). Minor |
| 21 | "It does not exit and does not stop gating." | every watch case | P | true |
| 22 | "A missing file is reported after it has been missing for 2 s and the daemon is not stopping" | gone; away 1.2 s once and twice; three orderly stops | P: 3.1 s; nothing; nothing | true (but the re-arm after a short absence is held by no test: see AB-3) |
| 23 | "A watch is detection, not prevention ... otherwise the log line is all there is." | channel closed | P `closed`: line, no frame | true |
| 24 | "The reads, the writes and the clock run on three OS threads of the channel's own, so a starter that stops reading holds up the writer thread and no gate answer (`tests/op_stall.rs`)." | stall at the `hello`; stall at a later `state` | L; P `a stalled state`: slowest 31 ms | true; the named test covers the first frame only (W-4), my probe the later one |
| 25 | "Three source rules ..." | the word lists | op_source_rules.rs; S | true as word lists (W-6); the property "stays off the runtime" is wider than the words: see AB-4 |
| 26 | "It does not stop a program of the same user ..." | - | - | true |
| 27 | "A program that already holds the socket name makes this daemon's bind fail; the starter sees that as end of file with no `hello`." | a second daemon; a plain listener at the name; a file; a link | P: a second daemon, a file, a link: exit and no `hello`; a PLAIN LISTENER at the name: it is replaced and the `hello` comes (also the lane's own op_hello.rs:54-64) | FALSE for a plain listener (W-1): only a holder of the daemon's lock files makes the bind fail. It understates what works, so it claims no protection. Minor; the orders' Item 11 asked for the sentence |
| 28 | "nine rows `OP-1` to `OP-9`" | - | the script, 217 to 226 | true |
| 29 | flags table row | - | main.rs | true |

### BACKLOG.md, docs/M0-OUTCOMES.md, messages
| # | sentence | evidence | mark |
|---|---|---|---|
| 30 | entry 1 (the identity is a report) | confirm; the named file and getter exist as said | true |
| 31 | entry 2 (1), (2), (4) | rows 18, 20, 23; the static state | true |
| 32 | entry 2 (3), "a program that already holds the socket name before the start makes this daemon's bind fail" | row 27 | false the same way; counted once with row 27 |
| 33 | the Note under SERVICES | the app half is not built | true |
| 34 | M0-OUTCOMES: the kernel names the listener before the accept | the lane's measurement; its folder was looked at by name only; my racer and stub cases agree with it | not shown false |
| 35 | M0-OUTCOMES: 65,536 bytes, then the write blocked | P: 65536 | true |
| 36 | M0-OUTCOMES: `BrokenPipe` (os error 32) | P: BrokenPipe, 32 | true |
| 37 | M0-OUTCOMES: macOS 27.2.1 | `sw_vers` on this machine today: 27.2.1 | true |
| 38 | message 1: "Any fault closes the channel for the daemon's life and changes nothing else." | P | true |
| 39 | message 3: "Dropping the second look at the socket file was a change no test saw (it needs a race to show)." | AB-1 | true; the STATUS's "Fixed" is wider (W-7) |

### Comments in owner.rs and the tests that say what the code does
| # | place | mark |
|---|---|---|
| 40 | :5 "one `state` per valid `hello_ack`" | row 7 |
| 41 | :8 "Three OS threads, none of them the engine's or the runtime's" | true (:443-485, :487) |
| 42 | :11 "a starter that stops reading holds up this thread alone" | true (L, P) |
| 43 | :15 "The fault is named in the log and nowhere else." | the state value holds it too (:159): narrower wording. Note (W-9) |
| 44 | :49 "`false` in every other build (a constant: nothing of this file runs for it)" | true |
| 45 | :53 "exit 2, nothing started" | true by reading |
| 46 | :70 "`v` is not 1, or `type` is not one the daemon takes" | true, absent ones included (R-1) |
| 47 | :199, :203 "so one caller alone closes it", "never the other way round" | true (compare-and-swap :169-212; unit test `op_racing_closes_keep_one_reason`) |
| 48 | :228-232 the check order, with "(no `hello` yet)" | true; the doc's list (row 16) drops what this one says |
| 49 | :272 "judged before any byte of the body is read" | true; P `length 4097 alone` |
| 50 | :311-312 OwnerGuard: "nothing more is logged by it" | true; P orderly stops |
| 51 | :331-335 start: "does not wait for any of them" | true |
| 52 | :374 "an orderly stop removes the file just before `run` returns" | P: exit 40 to 128 ms after the order |
| 53 | :436 "a full queue means the starter does not read" | or that it sent acks faster than the writer wrote; the close is the ordered one. FALSE IN ANOTHER WAY, small: Minor |
| 54 | :494-495 "nothing reads standard input after it" | true of "after it ends" |
| 55 | :536-537 "the one place that writes to standard output while the daemon runs" | true by rule (a) |
| 56 | :613-615, :620, :641, :647, :659 | true by reading; the second look's CALL is held by no test (AB-1) |
| 57 | op_stall.rs:1 "A starter that stops reading, or is gone, never holds up a gate answer." | true (L, P); the file itself stalls the first frame only |
| 58 | op_source_rules.rs:6 "(c) the owner channel never runs on the runtime" | WIDER than its words (:7 says so itself): Minor, counted with AB-4 |
| 59 | other comments of the new tests (op_frames, op_hello, op_off, op_watch, op_windows_refusal, op_support) | read against their code: true |


### Rows added by the second seat
| # | place | evidence | mark |
|---|---|---|---|
| 60 | op_windows_refusal.rs:1 "refused on Windows by one pure rule, tested on every system" | the file has no `cfg`, so it is built wherever the suite is; nobody ran it on Windows (DAEMON.md 7a says so plainly) | WIDER than any run; the docs give the true state. Minor |
| 61 | op_off.rs:1-2 "reads nothing from standard input", and the test's name "stdin_untouched" | true of the code (main.rs:204, :283); the test itself checks no byte count on standard input; my differential measures it ((F), `stdin_taken`) | true; the test shows less than its name. Note |
| 62 | owner.rs:5-6 "changes no decision and no answer: outside this file only the tests read its state" | `git grep` at H over `src/` for `owner::`: main.rs alone, `refusal`, `ALWAYS_ON`, `start` | true |
| 63 | owner.rs:392 "Nothing depends on it at proto 1" | `starter_proto` is written at :518 and read nowhere | true |
| 64 | owner.rs:793-794 (the clock's unit test) | its body :796-833 | true |
| 65 | DAEMON.md:872 "a private, framed line to the program that started it" | private as a pipe between parent and child; limits said at :928-930 | true with its limits |

**The absolute words** (`never`, `every`, `only`, `always`, `nothing`, `all`, `no`, `none`, `nowhere`) in added docs, comments and messages, found by `bin/absolutes.py` (controls at column 0 and indented fired): 85 lines, `absolutes.log`. Each was read against the orders' words rule. Those that say what the code does fall under the rows above (DAEMON.md:868-873, :908-911, :918-930; owner.rs:5-15, :49-53, :203, :312, :373, :392, :436, :456, :495, :517, :537, :614, :659; op_stall.rs:1; op_off.rs:1; op_source_rules.rs:2-7; op_windows_refusal.rs:1). The rest name a test's step, a value (`None`, "Nothing is there") or a red variant: no claim about the product.

**Weighed for N5:** row 20 is the one sentence about detection that does not hold for every input. I do not read it as more PROTECTION than the code gives: while `ipc` is a file or is shut no client reaches any socket there, so no other program can answer in the daemon's name; the moment a socket stands at the name again it is compared. Row 27 understates what works.
No sentence claims more PROTECTION, or more measured, than the code and my runs give: no N5.

### What the starter's half will need, points 1 to 9, daemon side as built
1 flag: holds (the refusal precedes any start; any position). 2 spawn: holds; end of input closes (P). 3 frames: holds (P). 4 hello fields: holds (P). 5 bounds: holds (15.06 s; 2.2 s; no closing frame; queue 4); "never reads stdin again" differs by one frame (row 19). 6 `socket_taken`: holds, with row 20's two silent inputs to be known by the app. 7, 8, 9: the app's own duties; the daemon does nothing against them.
