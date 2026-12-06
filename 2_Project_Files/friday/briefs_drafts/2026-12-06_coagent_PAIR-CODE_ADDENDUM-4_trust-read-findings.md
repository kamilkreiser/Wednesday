ADDENDUM-4 to the PAIR-CODE brief, from Friday, 2026-12-07. Seat PAIR-CODE only. If this pane has compacted since you last read your brief, re-read the brief, ADDENDA 1 to 3 and your STATUS whole first, and say so. Then read this and the two sections it names WHOLE, and answer in STATUS under "## ADDENDUM-4".

WHAT HAPPENED. The independent read of your trust step, made on Opus, finished with the first line `TRUST STEP: BROKEN — head c5aba93db422445af036387e7ad9a30c516a6482`. The verdict is `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PAIR_CODE_OPUS_TRUST_READ_verdict.md` (247 lines). Read its sections "Findings, rated by effect" and "For Friday" whole, and the rows of "One row per attack" that they cite (A-26 with probes P-5 and P-8 first). Friday read those two sections and the BLUF; she did not read the rest and re-ran no probe. Where the verdict contradicts the code at your head, follow the code and say so with the line.

What the read says HOLDS: no machine without the three words made a link, and no relay but the Mac's got its pin stored. What it says is BROKEN (BROKEN-1, A-26): one code admits more than one guess at its words. An impostor at the address the PC is given gets one guess each time the PC runs `join_code` with the same code, and the Mac's code stays live.

RULED BY THE OWNER (live board, 2026-12-07 10:18, card general-c2c-pair-code-trust-read-broken-1207, his tap, verbatim): "a — Fix the guess, amend the promise, re-check". Option a's text on the card: "The PC refuses a code after one failed try. The documents say one guess per machine per code. One short check of that point, then pairing lands. The three lesser findings go to the backlog, named."

WITHDRAWN BY FRIDAY, BY NAME. Lane RULING 3's premise, "A second `join_code` with the same code after a failure is refused by the relay (the mailbox is gone)", is false at an impostor relay (the read's P-8). Do not rely on it anywhere. The brief's FC-8 words "if linking fails twice, make a new code" are withdrawn too: they invite the retry that gives the impostor another guess. Both are replaced by the orders below.

THE ROUND, four items, nothing else.

1. THE FIX. The PC's daemon refuses a code whose PAKE has already run and failed, for that code's life. "Run" here is the read's definition: a peer answered with a pake message. The refusal is made before anything is sent on the network for that code. The case table below is the whole of it; build every row, and add any row the code shows that the table lacks, saying so.

   | what happened to the code on this PC | a later `join_code` with the same code |
   |---|---|
   | never tried | runs |
   | tried; no peer answered with a pake message (address unreachable, timeout before the pake message, relay refused the nameplate) | runs (nothing was guessed) |
   | tried; a peer answered with a pake message and the run failed at any later point | REFUSED, nothing sent, the owner told the code is dead |
   | tried and linked | as your code does today; say what that is |
   | the failed row above, then the daemon restarts within the code's life | REFUSED as well, if the daemon already keeps a state file that can hold it. If that needs a new storage mechanism, `STOP Q10` with the options and what each costs. |

   Whatever is kept to remember a dead code, in memory or on disk, must not let a reader of it recover the three words. Say what is kept, where, and when it is dropped.

2. TESTS, red first, written before the source edit, named so the check can find them. At least: the refused row (assert that NOTHING went to the network on the second call, counted at the socket or the test relay, with the count taken from a run), the two "runs" rows as must-succeed cases, and the restart row if built. Show each new test red on the head before the fix and green after.

3. WORDS AND DOCUMENTS inside your lane's scope. The owner's screens and `docs/DAEMON.md` (section 4 and line 282 by the read's citation; re-take the lines at your head) say: a code that fails is dead, make a new one on the Mac; and the promise reads "at most one guess per machine per code". Correct `pairing.rs:16-26` and `handshake.rs:1-7` wording where the read's finding m-2 and its table (b) show them false; list each sentence changed, old and new. The design notes in Friday's tree are Friday's to amend, not yours.

4. NAMED FOR THE BACKLOG, NOT BUILT NOW: M-1 (the Mac shows linked while the PC failed), M-2 (the PC's hello and the Mac's Noise static key readable before the words are proven), M-3 (nameplates taken to block codes), m-1, n-1, n-2, n-3. Write one line each under "## ADDENDUM-4" saying which file a later fix would touch. If your fix for item 1 happens to close one of them, say so; do not widen the round to do it.

LIMITS. Your brief's scope pattern stands. No new dependency. Do not merge main in this round. A change to the pairing messages on the wire is `STOP Q11` before any code. The read's own slip (the harness's `Run::finish` removes a probe's run folder) is noted; change nothing there.

AFTER THIS ROUND there is ONE short independent check of item 1 and the amended promise, then Friday's merge check. Nothing merges before both.

Your stop line: `READY FOR QA PAIR-CODE R2` with the head SHA on the line above it, or a `STOP Q<n>:` line.
