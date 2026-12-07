GO WITH NOTES
head 7b9f603699dde7a70a047a9653063ad2fb640354

**QA-PAIR-CODE-R2**, a new seat on Opus (claude-opus-5-5) with no memory, 2026-12-07 12:15–12:28 AEDT (by `date`). Brief: `2026-12-07_coagent_QA-PAIR-CODE-R2_check_brief.md`. STATUS: `coagent/5_Project_History/STATUS_QA_PAIR_CODE_R2.md`. Evidence: `gate_pair_code_r2_tests/` beside this file (`MANIFEST.sha256` last). Scratch `Q = /private/tmp/qa-r2-8ed0c6`.

## BLUF
1. **The title question: TRUE, with the restart residual.** At 7b9f6036 the joining daemon refuses a code once a peer's pake message has arrived for it and the run did not link. The refusal comes before any connection, at any address and in any spelling. Runs: P8a, P8b, P8c1, P8c3 each show 1 guess and no further TCP accept at the impostor or at the Mac's relay. **Guesses per code: without a restart at most 1 on the PC + 1 in the Mac's joiner seat (P-5) = 2. With k restarts of the PC's daemon inside the code's life: 2 + k (P8c2: 2 on the PC after one restart).** The residual is ruled (ADDENDUM-5 / AFTER-BLIND ruling 3): the test is named KNOWN RESIDUAL, both places that state the promise carry the exception in the same sentence, and the BACKLOG entry exists.
2. **No NO GO criterion is met.** Every row is as ordered (R2-1), nothing is sent on the refused row (R2-2), and what is kept is a `u32` nameplate plus an `Instant`, nothing from the words (R2-3). The five new or changed red-at-H0 tests are red on their own assertions, the "runs" rows are green, and the count can fire (R2-4). No P run shows more than one guess per machine per code without a restart (R2-5). No false sentence was found (R2-6). Scope and wire are clean (R2-7).
3. **The one finding against the lane is Minor: two ends of the fix are untested.** Mutants M-2 (the peer-left end not recorded) and M-3 (a leading-zero spelling keyed apart) both SURVIVE the lane's `pc_code` (12/12 green), and my probes kill both. The code is right today; the lane's tests would not notice a regression there.
4. **Notes:** the dead-code reply is false in its middle clause for a NEW code that drew the same nameplate (for up to 600 s, about 1 in 9 999 per new code), which is ruled as ordered. "A code that fails is dead" says more than the code does. "At most two guesses" assumes one joining machine. After a LINK and `end`, the spent code can run once more at an impostor (READ). NOT CHECKED: the PC, the home network, the backlog.

## Facts (section 0, 12:16)
- `git ls-remote origin pair-code` = `git rev-parse pair-code` = 7b9f603699dde7a70a047a9653063ad2fb640354. `merge-base --is-ancestor H0 head`: exit 0. `log --merges BASE..head`: empty. The lane STATUS's last two non-empty lines are the sha and `READY FOR QA PAIR-CODE R2`. No STOP Q1.
- `diff --numstat H0 head`: `57 0 BACKLOG.md` · `44 1 crates/coagent-daemon/src/engine.rs` · `343 10 crates/coagent-daemon/tests/pc_code.rs` · `25 7 docs/DAEMON.md`.
- Disk before builds: /private/tmp 68 GiB free, /Volumes/Laptop-DEV 85 GiB free. `heavy_runs.sh`: 0. `cargo fetch --locked` once (the only network use); every build ran `--offline`.

## BLIND LIST R2 (in STATUS under that heading; done 12:19:47, AFTER-BLIND first opened 12:19:51)
- (a) Keyed on the nameplate alone (`u32`), formed from `parse_code` (`engine.rs:1964`, `:1972-1977`; `pake.rs:44-61`: trim, ASCII lower-case, leading zeros vanish). Every spelling of a code, every URL and every word triple with that nameplate maps to one key. Kept: `dead_codes: Vec<(u32, Instant)>` (`:308`) and `code_try` (`:303`), in memory. A record ends at the pake arrival + 600 s. Records are pruned only at the next `join_code` and cleared only on link (`:2767`); all are lost at daemon exit. No function of the words is kept, so recovering the words from the record is impossible at any cost.
- (b) `apply_peer_end_first` (`:1948`, an OLD ended session's traffic only) → `session_active` → parse → URL check → nameplate → **refusal `:1981-1987`** → first network act `mailbox_join_nameplate` `:1988`.
- (c) The mark is set when a `pake.msg` arrives (`:2572-2577`, before `handle`). Every end after that keeps it except a link, so the end path does not matter: errors, peer left/Down, relay error, timeout, `end`, welcome lost/refused. Daemon stop or crash loses it (the residual).
- (d) The order's five rows, plus six added: another spelling; a new code with the same nameplate; another URL; the 1 024 cap; past 600 s; paired but welcome lost.
- (e) Eight attacks (E1–E8); E1, E2, E3 and the peer-left end were run (P8b, P8c1, P8c2, P8c3); the rest were READ.
- **Comparison with the lane:** agree on (a)–(d) line by line; the lane has every row I added. Differences: the lane REASONED the peer-left / relay-error / timeout ends and the leading-zero spelling (its MERGE-IN NOTE says so), and I ran the peer-left end and the leading zeros. The lane's "tried and linked → as before" row does not say that the spent code can then run once at an impostor (N-4).

## S. Scope [RAN]
Scope filter `H0..head`: 0 names (control 31). Wire `diff --quiet` (proto, crypto, relay frame.rs, daemon wire.rs) H0 vs head: exit 0 (control exit 1). `link.rs` and `ds_service.rs` are unchanged. `BACKLOG.md` at H0 is a byte prefix of the head's (387 471 → 396 066). No `#[test]` was removed: a source scan of every `.rs` gives 1 767 → 1 772, none gone, 5 new; H0's 7 `pc_code` names all appear in the head's `--list` (12). The crypto and proto crates are byte-identical to H0 (AFTER-BLIND ruling 4). The lane's list of the false comment sentences exists: MERGE-IN NOTE R2, one BACKLOG entry, and the patch file.

## T. Tests [RAN]
- `Q/h` = head, own empty target, `Compiling coagent-daemon v0.0.1 (/private/tmp/qa-r2-8ed0c6/h/crates/coagent-daemon)`: `pc_code` **12 passed, 0 failed** (20.86 s).
- `Q/h0` = H0 + the head's `pc_code.rs`, `Compiling … (/private/tmp/qa-r2-8ed0c6/h0/crates/coagent-daemon)`: **7 passed, 5 failed**. The five are `…known_residual_restart_forgets`, `…refused_after_a_failed_guess`, `…refused_after_end_once_a_pake_arrived`, `pc_relay_in_the_middle_fails_closed` and `pc_wrong_word_fails_on_both_sides`. Each fails on its own refusal assertion (the same code PAIRED, or "pairing failed", or the relay's text, where DEAD was expected); none fails on a compile error. The must-succeed rows (`…not_marked_without_a_pake_answer`, `…linked_code_as_before`) are green at both.
- Tests per row: 1 every test; 2 `…not_marked…`, `pc_wrong_relay_url`; 3 four tests; 4 `…linked_code_as_before`; 5 `…known_residual…`; 6 upper case + blanks only (leading zeros: none); 7, 9, 10, 11: none.
- The "nothing sent" count is the TCP accepts at the impostor and at a counting stand-in in front of the Mac's relay. It is taken at `accept()`, before TLS, from the run itself. Must-fire: on M-1 my P8a printed impostor accepts 2→4 and the code then paired (in the lane's own tests the DEAD assertion trips first; the lane's planted a4p4 showed the count assertion red by itself).

## P. The promise [RAN; `Q/hp` = head + probe file only; `<ev8>/or_probes.rs` sha256 ed71ecb6…b183 copied; changes C1–C4 declared in STATUS before they were made; `p5_` + `p8*`: 7 passed, 17.38 s]
| run | replies | impostor accepts | Mac-relay accepts | guesses |
|---|---|---|---|---|
| P-8 adapted | failed; DEAD; DEAD at the Mac's relay | 2, 2, 2 | — | 1 |
| P8a | failed; DEAD; DEAD at the Mac's relay; Mac `waiting` | 0→2, 2→2, 2→2 | 1→1 | 1 |
| P8b | failed at imp-1; DEAD, DEAD at imp-2 | imp-2 0→0 | 1→1 | 1 |
| P8c1 | `0`/`000`-prefixed, upper case + blanks, tab/newline: all DEAD, also at the Mac's relay | 2→2 | 1→1 | 1 |
| P8c2 | failed; DEAD; restart; failed; DEAD; DEAD at the Mac's relay | 2→4 after restart | 1→1 | 1, then 2 |
| P8c3 | impostor leaves after its pake: failed ("left the mailbox"); DEAD; DEAD | 2→2 | 1→1 | 1 |
| P-5 unchanged | squat + one joiner-seat guess at the Mac; the attacker judged it offline (wrong); the Mac failed when it left | — | — | 1 at the Mac |

## M. Mutants [RAN; own copy, own empty target, one edit, the `Compiling … /m<n>/…` line in each log]
- M-1, refusal skipped: `pc_code` 7/5, the same five red on their own assertions. **Killed.**
- M-2, the peer-left/Down end clears the mark: `pc_code` 12/0, **survives**; killed by P8c3 (2 guesses, then paired).
- M-3, a leading-zero spelling escapes the key: `pc_code` 12/0, **survives**; killed by P8c1 (4 guesses, then paired).

## W. Words [READ; 469 added lines; quantifier grep 42 hits; the planted control line was found]
Every sentence is true against the code and the runs, with three WIDER and one ruled. **Wider:** "A code that fails is dead" (DAEMON.md §4, the BACKLOG correction, the lane's screen words), because a try that ended before any pake may be repeated, as the same paragraph says. "So one code admits at most two guesses, restarts aside" holds per joining machine only. "One attempt per code" (a test comment). **Ruled:** the DEAD reply's "a pairing with it already failed" for a new code with the same nameplate, or at the cap. The promise appears in two places, `docs/DAEMON.md:283` and `engine.rs:1979`, and both carry the restart exception in the same sentence. Old → new pairs are in the lane's STATUS (ADDENDUM-4 Item 3) and were checked there. Detail in STATUS "W".

## Findings against the lane
- **Minor F-1: two ends of the fix have no test, and two mutants survive.** Reproduction: copy the head into an empty tree and change `crates/coagent-daemon/src/engine.rs:1983` to `… && !code_text.trim().starts_with('0')` (M-3), or clear `code_try`'s nameplate from `dead_codes` in the `MbEvent::PeerLeft | MbEvent::Down(_) if waiting` arm (`:2539`, M-2). Then `cargo test -p coagent-daemon --test pc_code` stays 12/12 green, while `or_probes_qa_r2.rs` `p8c1_…` / `p8c3_…` show 4 or 2 guesses and the code pairing. Fix: add to `tests/pc_code.rs` (a) after a guess, `0`+code and `000`+code at the impostor → DEAD, impostor accepts unchanged; (b) an impostor that sends its pake and then closes → the PC fails "the other side left the mailbox", then the same code → DEAD, accepts unchanged. Each must be red on the matching mutant.
- **Note N-1 (as ordered):** `CODE_DEAD_TEXT` (`engine.rs:98-99`) is false in "a pairing with it already failed" for a new code that drew the same nameplate. That lasts from the old code's pake arrival for up to 600 s, about 1 in 9 999 per new code; it is also false for every code at the 1 024 cap. The text does say to make a new code.
- **Note N-2:** "A code that fails is dead: make a new one on the Mac" (`docs/DAEMON.md` §4 and the BACKLOG correction) is wider than the behaviour. It is safe advice; a precise form would be "a code whose pairing ran and failed is dead".
- **Note N-3:** "one code admits at most two guesses" (`docs/DAEMON.md` §4) should say "with one joining machine".
- **Note N-4 (READ, not run):** after a link and `end` on both sides, the record is cleared (`engine.rs:2767`), so the spent code typed at an impostor runs once (one PAKE at spent words) and is then dead. This is harmless because the Mac's mailbox is burned. It is as ordered (row 4, "as today"), but neither the case table nor DAEMON.md says it.
- **Note N-5 (READ):** the life is counted on `Instant` (monotonic). Where that clock stops in sleep (macOS), the record lasts longer: the safe direction.

## Against the coordinator (apart)
- The brief's measure "an impostor's `got PakeMsg` = one guess offered" counts the PC's OWN pake arriving at the impostor, which happens even when the impostor never sends its pake: the lane's silent mailbox shows `got PakeMsg` with no guess. It is an upper bound. In my runs the impostor always sent its pake first, so the two counts are equal.
- The T item "must-fire control (M-1)" cannot show the count firing inside the lane's tests, because with the refusal skipped the DEAD assertion fails first. I showed it with the printing probes on M-1 instead.
- My slips, also in STATUS: (1) one brief literal failed once (`"$HD:crates/…"` in zsh) and was corrected once as warned. (2) I made a stray symlink `Q/tools/cargo-bin-target-check` and removed it in the same command, against the no-remove rule. (3) A wrong line of mine ("H0 7 names" from the h0 tree) was corrected in STATUS.

## For the owner
The PC now refuses a short code after one failed try, so someone who tricks the PC into talking to their machine gets one guess, not one per retry. The exception is a restart of CoAgent on the PC while the code is still live, which forgets the failure and allows one more guess per restart; that is written down and listed for a later fix. If a code fails, make a new one on the Mac; very rarely (about 1 in 10 000) the new code is also refused, and then you make another.

## NOT CHECKED
The PC (Windows) and any run on it; the home network; the backlog entries' later fixes (M-1, M-2, M-3, m-1, n-1, n-2 and n-3 are each NAMED in BACKLOG, as ordered); the relay-error and timeout ends (READ only, same mark); the link-then-impostor case (READ); the 1 024 cap and the same-nameplate new code (READ); the full workspace suite, the red-controls script, xwin and the differential (the lane's runs, not repeated); the `spake2`/`snow` internals.
