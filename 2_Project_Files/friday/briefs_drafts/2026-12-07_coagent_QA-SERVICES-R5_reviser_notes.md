REVISER NOTES for Friday: QA-SERVICES-R5 finals, 2026-12-07. Not for the check seat.
Finals: `2026-12-07_coagent_QA-SERVICES-R5_check_brief.md` (10141 bytes by `wc -c`), `2026-12-07_coagent_QA-SERVICES-R5_AFTER-BLIND.md` (18838 bytes), in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/`. Drafts left unchanged.
Instruments: Read tool; `git --no-optional-locks -C '<repo>'` cat-file, rev-parse, ls-remote, log, rev-list, merge-base, diff (--stat, --numstat, -U0, --quiet), grep, show (saved to my scratchpad, then read); `ls -d`; `wc -c`; a python count of mutant anchors over `mod.rs` at the head. Nothing built or run in the project.

## 1. Facts read at source [RAN]
- `b7182a3…` is in the local store (`cat-file -t` = commit); `rev-parse origin/services services` = `b7182a39f572eaa80a2a6360bb192b9b0497ef25` both; `ls-remote origin services main` = `b7182a3…` / `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`.
- `log --oneline 21374a5..b7182a3`: two commits (`b7182a3` round 5, `a2260ed` round 4); `rev-list --count` printed `2`; `merge-base --is-ancestor a2260ed… b7182a3…` exit 0; `merge-base b7182a3 c2f59eb` = `6358137e…`; merges in `6358137..b7182a3`: `wc -l` printed `0`.
- `diff --stat 21374a5 b7182a3`: README.md, commands.rs, service/mod.rs, tray.rs, the test file (5 files, 356 insertions, 31 deletions). `diff --quiet … -- BACKLOG.md state.rs daemon.rs client.rs lib.rs` exit 0.
- The lane's STATUS ends `b7182a39f572eaa80a2a6360bb192b9b0497ef25` / `READY FOR QA SERVICES R5` (`tail -3`).
- Mutant anchors in `mod.rs` at the head, each counted once by python: m26 (`…nothing was sent to it");` + `self.found(st, s);` + `Err(END_NOT_OURS.into())`), mse (same with `return Err(…);`), mn7 (the guard followed by the `File away the log refused` log line), m27 (`if !Service::held(st, &s) {` followed by `if matches!(st.owner, Owner::Foreign) {`). The bare guard text alone occurs 2 times, so mn7's script needs the log-line context (the brief says so).

## 2. What I changed from the drafts
Brief:
- Filled every slot (section 4 below). Scope widened from round 4 alone to rounds 4 and 5, per ADDENDUM-12's last paragraph; `A11` added as a fixed name.
- Owner block: round 5's ruling and option b added verbatim (option b's last sentence cut to `…` for size).
- Ordered: round 5 added at the level of what was built (no item-level words; Friday barred her ADDENDUM-12 additions from the brief).
- Section 0: added the `A11` ancestry and `rev-list --count` = 2; dropped `rev-parse services` and `diff --numstat` (ls-remote and item S cover them).
- Section 1: MAY read now covers H4, A11, HEAD5 and `apps/desktop/ui/`; blind (a) greps `daemon::probe(\|\.call(\|\.ask(` (the draft's probe-only grep misses `page_ask`, which asks through `client.ask`, `mod.rs:328`); new (c) per command and `live`, new (d) per `page_ask` branch.
- **Section 3/4: the draft's must-fire on `Q/h4n` (H4 plus the head's test file) is DROPPED.** The head's test file calls `s.page_ask(…)` (test file `:716`, `:726`, `:764`), which does not exist at `H4`, so that copy cannot compile [READ the test file; REASONED compile]. A red-first copy would need a pass-through `page_ask` (the lane's `m12_1` shape): more code written by the check. Replaced by four mutants at the head, each red at its own row: `m26` (lane's, at `sfa`), `mse` (Friday's ruling, at `se`), `mn7` (Friday's ruling, NOTE 7), `m27` (the lane's `m12_2` shape, at `ps`). Q/h4 dropped.
- Items renamed S / R / M / W (the draft's item 1 "code (READ)" folded into W and blind (b)).
- Section 5: R5-C widened to `page_ask` and the commands; R5-W now "a sentence of section 4's words" (covers the lane's STATUS sentences through W).
- Section 6 NOT CHECKED: kept window, tray, a real Tauri command, PC, README "Build and test"; the rest ("…") left to the seat. Trimmed for size: the byte scan, logout, the R4 items, red controls not the check's.
- Section 7: trimmed for size; kept every never-item except `~/.claude*` named separately (now "the owner's real home"); `pgrep -fl coagentd`, `pgrep -fl 'coagent relay'`, `du -sh Q` dropped from Done. **Restore them if you want the R4 end checks whole.**
- New RULED BY THE COORDINATOR (process only): HEAD5 provenance, the two extra mutants, the Major grading, time, fifth NO GO.
AFTER-BLIND:
- Section 1 now names both orders, the three known ADDENDUM-11 faults (item 3's list, item 4's reason, 7(c)), and Friday's three unreviewed ADDENDUM-12 additions.
- B TABLE kept whole (its lines are at `H4`; told to re-read at the head).
- Attacks: A1-A3 kept (A1, A2 extended to the page's first refusal); the draft's A4 (optional mutant) is now RULED; new A4a-c (Friday's additions), A5 (N4), A6 (N6), A7 (`stop_ours`), A8 (C6), A9-A13.
- Section 4 (narrowing) extended to ADDENDUM-12 item 5.
- New section 5: nine readings of the lane's STATUS against the diff.
- RULED filled with Friday's four rulings.
The ADDENDUM-12 FOR-FRIDAY "exact additions" list, item by item: 1 moot (the owner ruled b, no "default" left); 2 carried; 3 carried as blind (c), (d); 4 carried; 5 carried (scratch names `Q/ia`-`Q/id`, two bytes like `it`); 6 carried in general form (the hunks mapped to each order's FILES; README 55-60 not named in the brief, as you barred); 7 carried (R); 8 partly (README and doc lines in W; the site grep moved to blind (a)); 9 carried; 10 partly (race window, lock stall, idle exit moved to the AFTER-BLIND as A10, A4c, A4b); 11 not carried: time is your R4 ruling (ninety, go on past 150), not eighty.

## 3. Section lists
- Brief draft: header / title / owner, Ordered, Out of scope / 0 / 1 BLIND / 2 After / 3 Where / 4 (S, 1, 2, 3, 4, Suite) / 5 NO GO / 6 Verdict / 7 Rules.
- Brief final: header (Fixed, Names, seat) / title / owner, Ordered, Out of scope / 0 / 1 BLIND / 2 After / 3 Where / 4 (S, R, M, W, Suite) / 5 NO GO / 6 Verdict / 7 Rules / RULED BY THE COORDINATOR.
- AFTER-BLIND draft: 1 the order / 2 B TABLE / 3 attacks A1-A4 / 4 narrowing / 5 not established / RULED (empty).
- AFTER-BLIND final: 1 the two orders (known faults, unreviewed additions) / 2 B TABLE / 3 attacks A1-A13 / 4 narrowing / 5 lane STATUS against the diff / 6 not established / RULED (filled).

## 4. Slots filled, and where
`<HEAD5>` = `b7182a39f572eaa80a2a6360bb192b9b0497ef25`: brief line 3 (`HEAD5=`), section 6 line 2 of the verdict; every other use is the shell variable `$HEAD5` / the name HEAD5. AFTER-BLIND header. The AFTER-BLIND's final path is named in the brief's line 1. `grep -c -E 'DRAFT|<HEAD5>|\{\{'` printed 0 for both finals and 11 for the brief draft (control).

## 5. Not read at source
`sv_support/mod.rs` at the head (the `others` counter is cited by the second reader's lines, not mine); `as_*` tests; `apps/desktop/ui/app.js`; `<ev4>/scripts/runin.py` and `T.sh` (the draft's reading: `/h/` → `/h5/` covers `runin.py`'s `env.sh` path); the R4 verdict; the lane brief and ADDENDA 1-10; the commit messages; `client.rs` beyond `:15-36`, `:132-135`, `:228-272`; `daemon.rs` beyond `:330-430`. No path in `/private/tmp` checked for an existing `qa-s5-*` (zsh `no matches found`, so none).

## 6. Faults in the lane's round Friday should know before launch (all readings; the check decides)
1. [REASONED] The lane's "longest wait of a service step behind a page check" (5 s per check) holds for the never-answering holder the order named; a page check that ADOPTS under `Between::Stopped` runs `stop_ours` under the lock (`mod.rs:634-637` → `:1053-1072`, `EXIT_WAIT` 10 s twice plus a signal). AFTER-BLIND A4c.
2. [READ] `stop_ours` still sends the stop request after a probe with no answer (`mod.rs:1021-1030`, `:1053`, `:1099`), reachable from Quit (`:1528`) and now from a page read's adoption (`:635`). You carried it out of ADDENDUM-12; under your Major ruling the check may rate it Major if it finds a program the app does not hold at the name. AFTER-BLIND A7.
3. [READ] README:72's "never sent anything" is literally false of the one status request every check sends (`mod.rs:328`); the lane raised it and did not STOP. Your ruling makes it not a Major; option b's words ("sent no request") may make the owner read it otherwise. AFTER-BLIND A8.
4. [READ] The quiet repeat (`mod.rs:335-343`) keys on `owner == Foreign` only; its "adoptable on a repeat" path has no row, and "line not rewritten" is unobservable by `ps`. AFTER-BLIND A4a.
5. [READ] Minor STATUS slips: `client.rs:255` for `:256`; the tray "answers" the NoFolders line, but `refresh_seal` discards it (`tray.rs:84`); `stop_ours` cited `:1014-1050`.
6. [REASONED] Cost: suite plus four mutant builds, each from an EMPTY target (as R4 and the lane do). If the machine is busy, ninety minutes is unlikely; the RULED cut is `m26` only. Sharing one target across the four mutants (each run still proved by its own `Compiling coagent-app (Q/<copy>/…)` line) would save registry-crate rebuilds; I did not make that change.
