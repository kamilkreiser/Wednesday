# Drafter notes: SCANNER-WIRE ADDENDUM-4 (landing step), 2026-12-12

In-session drafter for Friday. Nothing built, run in the project, or written outside these two files. R = the project repo; B = briefs_drafts; REV = m1_review.

## 1. Reads, with outputs

### 1a. Remote refs (14:29, one command with `date` before and after)
```
Sat 12 Dec 2026 14:29:44 AEDT
1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac	refs/heads/main
7034b233cfd781eec5802c97550e67fd95d0bacb	refs/heads/scanner-wire
Sat 12 Dec 2026 14:29:46 AEDT
```
Same as Friday's boot read: main = N = 1d4f136d, scanner-wire = Z = 7034b233. A second read just before the order was written is in 1g.

### 1b. Ancestor test
`git -C R merge-base --is-ancestor 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac 7034b233cfd781eec5802c97550e67fd95d0bacb; echo "rc=$?"` printed `rc=0`. Main is an ancestor of the head: a fast-forward landing is possible. No merge-in round is needed.

### 1c. The head's chain (`git -C R log -4 --first-parent --format='%H %P %T %s' 7034b233…`)
- `7034b233…` parent `87e2094b…`, tree `fb83ab908a7a0a7d992499c3d12c38e4a4877891`, "BACKLOG: the deep-text rows held by a hand-applied mutant; rr_refused shard 1 recorded beside shard 2" (Z)
- `87e2094b…` parent `5a9d2524…`, tree `125caa62…`, "scanner tests: the deep-text rows put the shape at the start and in the middle of a long text" (T)
- `5a9d2524…` parents `a02ebe77…` `1d4f136d…`, tree `4e67d759fba256d9c284547e5a5d5d5874242fa7`, "Take main 1d4f136 in; …" (X; the tree is the one ADDENDUM-3 computed ahead)
- `a02ebe77…` (H)

Worktree `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire'` exists (ls -d).

### 1d. Friday's clean-clone check
`mc_sw_rerun_result.txt` (421 bytes), whole:
```
armed 2026-12-12 12:39:48
tools folder /private/tmp/mcsw7034/tools
clone head 7034b233cfd781eec5802c97550e67fd95d0bacb
A start 2026-12-12 12:49:49 load1=5.67 waited_minutes=10
A acceptance alone exit 0 2026-12-12 12:50:03
B start 2026-12-12 12:50:03 load1=6.02 waited_minutes=0
B check.sh whole exit 0 2026-12-12 14:28:18
RERUN CHECK OK scanner-wire 7034b233cfd781eec5802c97550e67fd95d0bacb
EXIT rc=0 2026-12-12 14:28:18
```
What it ran (`mc_sw_rerun.sh`, 2215 B, read whole):
- Tree: the clone made by the first run, `<scratch 655639381251>/mc_scanner_wire_1212/clone` (made by `coagent_merge_check.sh`: `git clone --branch scanner-wire` from the project's local repo path, head asserted = 7034b233), target `mc_scanner_wire_1212/target`, a SHORT tools folder `/private/tmp/mcsw7034/tools` (links to the clone's cargo and the project's rustup) so the test daemon socket path stays under 104 bytes.
- Step A: `cargo test --locked -p coagent-daemon --test acceptance` alone, after load1 < 7: exit 0.
- Step B: `bash scripts/check.sh` whole, same clone and target: exit 0.
- Why a re-run: the first run (`mc_sw_run.sh` -> `coagent_merge_check.sh`, result `mc_sw_result.txt`) ended `EXIT rc=5` at 12:38:16 (check.sh exit 1). The re-run script's header says `tests/acceptance.rs` 2 of 2 failed "timed out after 15s waiting for: daemon IPC ready" at load about 10, and the first tools folder made the socket path too long (`tests/common/mod.rs:131`). (I did not read `check.log` or `rerun_acceptance.log`: unread.)
- **No trial merge with main was part of it**, and none is needed: Z descends from N (1b), so the tree that lands on a fast-forward IS the tree checked. No red-controls runner was passed to the merge check (its optional args), so the red script was not re-run by Friday; the seat's C2 ran it whole on Z's tree (226/226 RED, final clean run 417/0/2, STATUS tail).
- ADDENDUM-3 :264 suggested Friday also re-make (p2) (Y-T red, 40 entries) and (p1) in her copy. Nothing in the result file shows (p2) was re-made. See Q2.

### 1e. Verdicts in REV (`ls REV | grep -i scanner`)
`gate_SCANNER_WIRE_verdict.md` (NO GO at d6ffb56) and `gate_SCANNER_WIRE_2_verdict.md` (272 lines, 25 071 B; line 1 `VERDICT: GO WITH NOTES — head a02ebe771486410f5ae92ca9618909863bc4e232`). No third verdict: 7034b233 had Friday's clean-clone check, not a third independent check, which ADDENDUM-3 :18 makes the step before the landing.
Latest verdict read: BLUF :7-19, (G) :178-184, weigh items :198-211, findings :213-235, merge readiness :237-238, owner part :240-244, not checked :246-254.
- Merge readiness [:237-238] was measured against MN `00afbf1e` (old main). Overtaken: the seat merged N in (X), and 1b shows N is in Z.
- The Major [:214-217] closed by ADDENDUM-3's rows (STATUS: Y1, 40 of 40 entries red under Y-T; G0 green).
- Note Y2 [:218-221]: not built, recorded in Z's BACKLOG entry 1.
- Note rr_refused shard 1 [:222-224]: recorded in Z's BACKLOG entry 2.

### 1f. STATUS_SCANNER_WIRE.md (481 lines, 92 404 B): last 60 read
Ends `Head: 7034b233cfd781eec5802c97550e67fd95d0bacb` then `READY FOR QA SCANNER-WIRE`. C1 K0, C2 K0 (226 rows RED; final clean run 89 binaries, 417/0/2), step 7 as named, step 8: push of `scanner-wire` "a02ebe7..7034b23  scanner-wire -> scanner-wire" at 12:07:33, read back. No STOP. NOT DONE: "no push of `main`". Open (1): `diff -r` loop lines on committed symlinks (for whoever writes the next such proof).

### 1g. Second ref read (before writing the order) — see section 6.

## 2. ADDENDUM-3, quoted (read whole: 266 lines, 47 231 B)
Line 1 form: `From Friday, Sat 2026-12-12 10:27 AEDT. Seat SCANNER-WIRE only. ADDENDUM-3 to your brief … READ WHOLE.` It holds a filled time, no `<HH:MM>` and no `@@LSREMOTE-LINE@@` (`grep -c -F '@@'` 0, `-F '<HH:MM>'` 0; control `-F 'READ WHOLE'` 1). The handover says a FINAL's tokens are `<HH:MM>` (line 1) and `@@LSREMOTE-LINE@@`; ADDENDUM-3 carries no ls-remote token, so ADDENDUM-4 carries the time token only.

Who moves main, and when:
- :18 "You do NOT push `main`. Your part ends at step 8's READY; then Friday runs her own clean-clone check of your branch and only then rules the landing on `main` (last section; nothing of it is yours)."
- :255 "Main not `N`: write it down and go on (no second merge in this order; Friday rules it)."
- :265 "The landing [DR]: `Z` descends from `N` through `X`, so if `main` is still `N` when she rules, `main` moves by a FAST-FORWARD `N` → `Z` (the RELAY-NOTES form); a `--no-ff` merge of `Z` into `N` would also be conflict-free (merge-base `N`) and its tree would be `Z`'s. If `main` has moved past `N`, neither figure holds: a new merge-in (BACKLOG again, the same by-program form)."
- :264 (Friday's check): "Re-make (p2) in her own copy … and (p1) green. The suites of step 6 if she wants the tree that lands re-run by a second pair of hands".
- :266 "Not done by anyone: the rows have not been compiled; the 40-entry red is reasoned; the relay-cli and others counts on `Z`'s tree are carried from runs on other trees." (Since overtaken by the seat's runs: p1, p2, C1, C2 RAN.)

ADDENDUM-3 does NOT say who runs the push command, nor what the lane writes after. Those come from the RELAY-NOTES model ("the RELAY-NOTES form", :265):
- RELAY-NOTES ADDENDUM-3 :5 "Authority: the owner's standing go of 2026-12-11 for this round (line 10 of the coordinator's `0_Brain/tasks/EXPIRING-GRANTS.md`). You push `main` only by this order, once, in step 6."
- :207 "## 6. The landing (you push; the LINK-UI form)"
- :208 "`main` moves by a FAST-FORWARD from `N` to `Y` …; you make no other merge commit, rebase or squash; never force; not via a local `main`."
- :212 "Immediately before the main push read main again: `git -C '<wt>' ls-remote origin main`. Not `N`: `STOP Q14: main is <sha>, not 00afbf1; take in which?`, no push. `N`: `git -C '…/worktrees/relay-notes' push origin <Y>:refs/heads/main`. … Refused or rejected: git's lines whole, `STOP Q14: push refused: <git's reason>; what now?`; do not push again, fetch, pull, rebase, merge, reset or force."
- :213 "Read back: … both `Y`." :214 "write `Y` in full alone on a line, then the last line exactly `MERGED RELAY-NOTES`, and stop."
- Real outputs: STATUS_RELAY_NOTES.md:481 `00afbf1..1d4f136  1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac -> main` (rc 0); STATUS_LINK_UI.md:802 `fc59c31..00afbf1  00afbf1e… -> main`. Both STATUS files end `<sha>` alone on a line, then `MERGED <LANE>` (tail read).

The grant today: EXPIRING-GRANTS.md line 10 is now a SPENT disk-clean row; the 12-11 go row is now **line 12** ("FRIDAY: start the wizard fix round, then do as much as possible of the remaining-work list…", Kam, 2026-12-11 about 14:00, "No end stated: standing until he withdraws it"; Friday's reading: "every build lane of the list …, each behind its independent check and Friday's merge check"; NOT covered includes "any deploy, publication or repository visibility, history rewrite"). A fast-forward of main after the check and Friday's merge check is inside it, by that reading. The handover's GRANTS IN PLAY: "The 12-11 go row and the 11-24 row".

What stays owed (handover STATE-friday.md, OWED):
- "each landing's owner part" (:30 of the block, OWED first item).
- "The list: a LINK-UI test lane; SCANNER-WIRE's Note 4 and R1 gaps; the rr_refused wait; …" (STATE-friday.md:35).
- Sources: first verdict `gate_SCANNER_WIRE_verdict.md:140` (Note 4: "the flagged halves cannot see an inverted flag … Fix: one flagged row whose only string is the flagged text") and `:147` (Minor against the coordinator, R1's own gaps: a flagged string as a KEY; a token split 13 + 11 across `text` and `re`; duplicate `text` keys, last clean). ADDENDUM-2 :180: "Not in this round, by the coordinator's ruling O-2: the verdict's Notes 4, 5, 6, 8 and the rest of Note 7, and the coordinator's own R1 gaps [V:147]. No `BACKLOG.md` entry is added for them". So they are in NO BACKLOG entry: Friday's list is their only record.
- rr_refused wait: second verdict :222-224; recorded at Z in BACKLOG entry 2 (ADDENDUM-3 :216-221), fix for the owner of `tests/common/mod.rs`; shard 2 entry `BACKLOG.md:815-822` (at H) left as written.
- Note Y2 row: second verdict :218-221; recorded in Z's BACKLOG entry 1 (ADDENDUM-3 :214).
- "a test-only round that closed a Major": the ADDENDUM-3 round itself (T = 87e2094b, test-only, S2 = 0 lines under src).

## 3. Questions for Friday (numbered, my recommendation each)
- **Q1. Who runs the push.** ADDENDUM-3 :18 says only that Friday "rules" the landing and that the seat does NOT push main in that order. Recommendation: the seat pushes, by this order (the LINK-UI / RELAY-NOTES form "you push"), because Friday's own shell rules forbid any git write verb in the project repo. The draft is written so.
- **Q2. (p2) not re-made by Friday.** ADDENDUM-3 :264 asked her clean-clone check to re-make (p2) and (p1); the rerun ran the acceptance test and check.sh only. The seat's (p2) Y1 is RAN, logged, and the second verdict's mutant is the same edit. Recommendation: land on the check as run (check.sh green on the exact tree that lands, plus the seat's RAN p1/p2/C1/C2); write the gap in the note entry, not in the order. If you want (p2) by a second pair of hands first, hold the pointer.
- **Q3. The grant line.** RELAY-NOTES' order cited "line 10" of EXPIRING-GRANTS; that row is now line 12 (line 10 is a SPENT disk row). The draft cites the row by its title, not a line number. Recommendation: keep it so.
- **Q4. STOP label.** ADDENDUM-3 used Q10-Q14 and Q-DISK; the draft adds Q15 alone. Recommendation: keep.
- **Q5. The local `main` ref in R is stale** (handover). The order never touches a local `main` and pushes the SHA by name, as RELAY-NOTES did. No question unless you want the seat to read it.

## 4. Unread
- `check.log`, `check_rerun.log`, `rerun_acceptance.log` of Friday's check (only the result file and scripts read).
- The full second verdict (read BLUF, G, weigh items, findings, merge readiness, owner part, not checked); the first verdict beyond :8-12, :136-148.
- STATUS_SCANNER_WIRE.md lines 1-421; ADDENDUM-1, ADDENDUM-2 beyond :180; the brief.
- RELAY-NOTES ADDENDUM-3 beyond :1-6 and :207-232.
- `scripts/check.sh` at Z (what "whole" covers).

## 5. Friday owes after the landing (not in the order)
1. The new main SHA (7034b233cfd781eec5802c97550e67fd95d0bacb, once read back) told to every running seat and drafter in the same action (handover rule "WHEN MAIN MOVES"): OWNER-PIPE-D, APP-NOTES, ROSTER-NOTES, KNOWN-TOOLS, DAEMON-LEFTOVERS, QA-DAEMON-LEFTOVERS-2, AUDIT-NOTES (and its pending QA pair: their briefs carry main SHAs / @@LSREMOTE-LINE@@), MEASURE-3, and in-session drafters. Every pending order that names `1d4f136d` as main is stale.
2. The handover FLOOR "MAIN =" line, and "In main:" adds SCANNER-WIRE.
3. Owner part for the board line (verdict 2 :240-244), see section 7.
4. The later list, each with its source: SCANNER-WIRE Note 4 (`gate_SCANNER_WIRE_verdict.md:140`; deferred by ADDENDUM-2 :180, no BACKLOG entry); the R1 gaps (`gate_SCANNER_WIRE_verdict.md:147`; deferred by ADDENDUM-2 :180, no BACKLOG entry); also deferred by that same line and in no BACKLOG entry: Notes 5, 6, 8 and the rest of Note 7 (`:141-144`); the rr_refused `finish()` wait (`gate_SCANNER_WIRE_2_verdict.md:222-224`; BACKLOG entry 2 at Z, ADDENDUM-3 :216-221; the owner of `tests/common/mod.rs`); the Note Y2 row (`gate_SCANNER_WIRE_2_verdict.md:218-221`; BACKLOG entry 1 at Z); the "not a red-control row" gap for the new rows (BACKLOG entry 1 at Z, ADDENDUM-3 :211-215); the `diff -r` symlink loop (STATUS open (1)) for whoever writes the next by-program proof.
5. Note entry and the ledger: a landing was done on Friday's check without (p2) re-made, if Q2 is ruled so.

## 6. Order counts and the second ref read
Second read, 14:32:51 AEDT: main `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`, scanner-wire `7034b233cfd781eec5802c97550e67fd95d0bacb` (unchanged).
Order as written: 43 lines, 6 017 B (`wc -l -c`). Tokens: `<HH:MM>` 1 (line 1), `@@` 0 (ADDENDUM-3 carries no ls-remote token), control `READ WHOLE` 1. File name checked by program against merge|push|start|deploy|continue|resume|archive|begin|proceed: 0 (control `control-push`: 1). The authority sentence quotes the grant row's title, which holds "start"; only the file name is gated.
The order has not been read by a second reader.

## 7. Owner part (for Friday's board line; NOT in the order)
`gate_SCANNER_WIRE_2_verdict.md:240-244`, verbatim:
- "**The two blind spots the first check found are closed.** A scanner crash on one text is no longer read as clean, and a secret deep inside a long message is now tested; both have tests that fail when the fix is undone."
- "**One gap remains in the tests, not the product.** A broken scanner that read only the end of each message would still pass every test. The code today reads the whole message, so nothing leaks now; a test should be added so it stays that way."
- "**The one red test is most likely the test helper, not your code.** It did not fail in 10 tries here. …"
- "I would sign the merge. I would not sign that the scanner tests catch every way of scanning only part of a message (the Y-T gap)."
Since that verdict, the ADDENDUM-3 round added the test for the second bullet (the rows at the start and the middle, red under the end-only mutant, green at the head). In plain words for the board: "Scanner wiring lands: CoAgent now scans every outgoing message whole before it is shared, and the tests catch a scanner that reads only the start or only the end. Nothing for you to do at the machine. One flaky test helper (waiting on process numbers) is written down for later."
