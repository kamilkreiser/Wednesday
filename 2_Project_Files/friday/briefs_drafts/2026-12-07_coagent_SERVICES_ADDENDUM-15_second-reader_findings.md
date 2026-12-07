BLOCKERS 1, FIXES 7, NOTES 6, PAIR-UPDATES 27

Second reader of ADDENDUM-15 (SERVICES, fix round 6) and of the matching update to the QA-SERVICES-R6 check pair. 2026-12-07. Every line number is at `f2c74c06a79b027ea6180d8626cdb569d8ce2c7f` (read with `git show f2c74c06…:<path>`) unless named otherwise. Nothing was built or run. No `cd`. Only this file was written.

# PART A

## A.1 Do paths (a) and (b) exist? Is there a third? (walk of every `start_daemon` caller)

`git grep -n 'start_daemon('` over `mod.rs`: 7 lines. The definition is `:763`; there are six calls. `start_daemon` spawns with no probe before it: `:763-780` (done, guard, arguments, environment, then `daemon::spawn` at `:780`). Its first probe comes after the spawn (`:815`).

| Call | Probe before it | Can it start while that probe gives no usable answer? |
|---|---|---|
| `classify` `:532` | `:513` | No. `NoAnswer` → `:551-557` (gen+1, `Silent`, log, line, `probe_silent`), no start. The start comes only after `NotRunning` (`:521`). |
| `died` `:951` | `:916` | No. `NoAnswer` → `:924-931`, return. `_ => {}` (`:932`) lets `NotRunning`/`NoDataDir` through to the bound and the start. |
| Start session 8g `:1237` | `held_now` `:1220` (only when the relay is started now, `:1216`); otherwise none since 8b `:1175` | **YES: path (a).** `held_now` → `Held::Nothing` on `NoAnswer` (`:699-708`); only `Held::Stranger` is refused (`:1220-1223`); `keep` false (`:1231`); with owner not `Ours` the `stop_ours` guard is skipped (`:1233`) and `:1237` starts. **The order's "no fresh probe" is wrong for (a): there IS a fresh probe (`:1220`). Its `NoAnswer` is simply not refused.** |
| 8g with owner `Ours` `:1233` then `:1237` | `stop_ours`'s probe `:1040` | No start on a `NoAnswer` (`:1051-1060` → `Err` → `:1234-1235` return). After `Ok` the start has **no probe between: the same race as (b), and the order does not name it.** |
| End's restart `:1460-1461` | `stop_ours` `:1040`, or NONE when the owner is not `Ours`: `stop_ours` returns `Ok(())` at `:1037` without a probe | **Path (b), a race only.** A `NoAnswer` at End's own probe returns at `:1409-1412`, so End cannot get here over a holder that was silent at `:1402`. With owner not `Ours`, the last probe was `:1402` (then all of `end_sequence`). |
| reload `:1506-1507` | `:1492` (`Up` held), then `stop_ours` `:1040` | **Path (b), a race only.** `NoAnswer` at `:1492` → `_ => {}` (`:1518`). |
| reload `:1514` | `:1492` `NotRunning` | No (`NotRunning` only). This is a race after a `NotRunning` probe, the same kind as `classify` `:532` and `died` `:951`. |

**Paths (a) and (b): both exist** (a at `:1216-1237`, b at `:1460-1461` and `:1506-1507`). There is **no third place that starts while a probe it made gives no usable answer.** There are, however, two more instances of (b)'s race that the order's wording leaves out. One is 8g's own start after `stop_ours` returned `Ok` (`:1233`→`:1237`). The other is End's restart when `stop_ours` returns `Ok` with no probe at all (owner not `Ours`, `:1037`). The class behind all of them: `start_daemon` never probes before it spawns, so every start races a holder that takes the name after the last probe. That includes the trivial windows after a `NotRunning` probe at `:532`, `:951` and `:1514`. **A sentence that lists "two paths" as if the list were complete is false again.** The proposed text (A.3) names the class ("no start probes first") instead of listing races one by one.

No other file calls `start_daemon` (`git grep` over `apps/desktop/src-tauri/src`: only `mod.rs`). `daemon::spawn` is called only at `:780`.

## A.2 The positive clauses the order wants

- **App start (`classify`): TRUE.** `:551-557`. `classify` is also reached from `probe_silent` (`:1022`) and from the PC's Start session (`:1157`). It starts nothing on `NoAnswer` on any of those routes.
- **The held daemon's death or third missed probe (`died`): TRUE**, with one precision. The third missed probe counts only for an ADOPTED daemon (`:997`; a started one's misses are not counted, `:998`). `died` is reached by a started child's unasked exit (`:806-809`) or an adopted daemon's third miss (`:1000-1003`). Its `NoAnswer` arm (`:924-931`) returns before the bound and the start. Its early returns (`:904-909`) start nothing.
- **A refused stop (`stop_ours`'s no-answer arm, then its callers): TRUE.** The arm `:1051-1060` returns `Err(())` before `send_shutdown` and any signal. The nine callers:
  - `:641`: `let _`, no start.
  - `:871`: returns `Err(Unchecked)`.
  - `:1233`: `stop_relay`, return.
  - `:1252`: ignored, `CouldNotStart`, return.
  - `:1453`: ignored, no start.
  - `:1460` and `:1506`: the start is gated on `is_ok()`.
  - `:1564` and `:1746`: no start.

  After the arm:
  - An ADOPTED daemon's renewed watcher (`:1058`) reaches only `died` after three misses, and `died` then probes and starts nothing on `NoAnswer`.
  - A STARTED daemon has `asked` set (`:1052-1054`), so its child's exit never calls `died` (`:806`). Its renewed watcher counts no misses (`:998`).

  So nothing starts after a refused stop.

## A.3 The proposed doc text, replacing `mod.rs:13` whole (one line becomes six)

Old line 13 (the only line that changes):

```
//!   (ADDENDUM-5, ADDENDUM-8); no answer → never started over it.
```

New lines (95, 92, 96, 93, 89 and 93 characters; `//!` plus three spaces, as lines 8-13 have, so each continues the `* App start` item; clippy's `doc_lazy_continuation` would warn on a continuation line indented any other way):

```
//!   (ADDENDUM-5, ADDENDUM-8); no usable answer → no daemon started over it here (`classify`),
//!   at the held daemon's death or an adopted one's third missed probe (`died`), or after a
//!   refused stop (`stop_ours`). Recorded in BACKLOG, not closed: Start session (8g) starts one
//!   when the app holds none even if the probe after the relay's start got no usable answer;
//!   and no start probes first, so a holder that takes the name after the last probe (as
//!   between a stop and the start in 8g, End's restart and reload) gets one started over it.
```

Each clause checked at source:
- "here (`classify`)": `:551-557`.
- "`died`": `:924-931`, reached `:806-809` and `:1000-1003`.
- "after a refused stop": A.2.
- "8g starts one when the app holds none even if the probe after the relay's start got no usable answer": `:1216-1224`, `:699-708`, `:1231-1237`.
- "no start probes first": `:763-780`.
- "between a stop and the start in 8g, End's restart and reload": `:1233`/`:1237`, `:1460`/`:1461`, `:1506`/`:1507`.

No other sentence of the header (`:1-19`) is made false. `:7-11` (app start's T1) and `:16-17` (Session start: the relay, then the daemon, "restarted only when they differ") agree with it.

The six lines contain none of these strings (`grep -c -F` = 0 each): `start_daemon(`, `set_line(`, `Probe::`, `stop_ours(`, `Listen::Fixed`, `Config {`, and no refused wire name (`send`, `wait`, `gate`, `inbox`). So the source tests and the check's anchor counts are untouched: `start_daemon(` 7, `Probe::NoAnswer => {` 4, `self.set_line(Line::NoAnswer);` 6, `if self.line() != Line::RunningOutsideUnchecked {` 2, `set_line(` 43, `self.stop_ours(st)` 9, `daemon::probe(` 18 at `f2c74c06`, all re-counted. **Line shift: every `mod.rs` line from `:14` on moves down by 5.**

## A.4 Other sentences the two paths make false as worded (STATUS at the lane's `f2c74c0` READY)

- **`:1703`** (`### ADDENDUM-14`, Item 3): "`mod.rs:11-13` …: true now on every path …". FALSE. The order's item 4 names it.
- **`:1576`** (ADDENDUM-13 section, Item 6): "`mod.rs:11-13` (…; no answer → never started over it): true; … [Corrected in fix round 6, ADDENDUM-14: untrue at `4a64674` for an adopted daemon; true after item 2] Unchanged." Its "true after item 2" is FALSE as worded at `f2c74c0` because of paths (a) and (b). **The order's item 4 does NOT make the seat find it.** FIX 4 adds it.
- `:1538` (Item 4(a): "so no daemon is started over the holder after the caller returns", with the ADDENDUM-14 mark "true after item 2"): TRUE as worded. It speaks of a refused stop's caller (A.2). No change.
- `:1542` (FOR THE OWNER, ADDENDUM-13): about leaving the app's own silent daemon running and refusing End. Paths (a) and (b) do not touch it. TRUE.
- `:1757` (FOR THE OWNER, ADDENDUM-14): "… the app no longer starts a second program over it …". TRUE as worded, by reading. While that holder stays silent, every later action refuses or does nothing at its own first probe: 8b `:1192`, End `:1409`, reload `:1518`, `classify` `:551`. Path (a) needs the name FREE at 8b (`NotRunning`) and then taken during the relay's start. Path (b) needs a fresh `Up` (reload `:1500-1507`) or End to go on (`:1402`). Neither happens over a holder that stays silent from the death on. The order's item 4 asks the seat to judge this; it should find it true (NOTE 1).
- `:1790` (R-N4: "nothing is started over it" / "no start") and `:1697`, `:1751` (C9), `:1810` (Fixed): each is scoped to `died`'s arm. TRUE.
- `:1585-1591` (ADDENDUM-13's R-N4 sweep): makes no start claim. TRUE.
- README: round 6 changed only `:49-50` (the "(a program this app does not hold is refused, with the line)" line). That makes no start claim. Not affected.
- Other doc comments the round changed:
  - The 3d comment `:1001`: "started again under 3b's bound, never over a holder that does not answer (`died`)". TRUE, scoped to `died`.
  - `stop_ours`'s doc `:1031-1032` and comment `:1049-1050`: TRUE.

## A.5 Item 5: is skipping the suite sound?

Yes, for these exact lines.
- `as_client_has_six_commands.rs` reads every file under `src-tauri/src/`, `mod.rs` included and comments included, for quoted refused names (`:75-83`; `REFUSED` `:24`). The new lines name none.
- `sv_seam_is_test_only.rs` reads `mod.rs` for `Listen::Fixed` and `Config {` (`:34-54`). The new lines hold neither.
- The round-5 source test with "seven controls" (`sv_page_commands_ask_through_the_check`, the stranger test `:870-897`) reads `commands.rs` and `tray.rs` only, not `mod.rs`.
- No test reads `BACKLOG.md`. `git grep -i backlog` over `apps/desktop/src-tauri/tests` and `src` returns 0.
- rustfmt has no config in the repository (0 files), so `wrap_comments` is off and fmt leaves comments alone.

fmt and clippy still matter for clippy's doc lints (FIX 7). The skip rests on the text being pinned (FIX 1). A seat that rewords the lines could add a refused name in quotes, so FIX 7 adds a cheap `grep` over the added lines.

## A.6 Findings on the order

**BLOCKER 1 (item 2).** Item 2 asks for a clause saying "two paths start without a fresh probe". That is false for path (a): `held_now` at `:1220` IS a fresh probe, and its `NoAnswer` is not refused. Item 2 also makes "every clause must be true at the code" a `STOP Q12` duty. A careful seat therefore STOPs, and a hasty one commits a false sentence, which the check grades R6-W. The fix is to pin the six lines of A.3 and keep the seat's duty to confirm each clause at source and to STOP.

**FIX 1 ("WHAT THIS RESTS ON")** repeats the same error: "two start paths that have no fresh probe before `start_daemon`".

**FIX 2 (rests on (b), item 1)** names End's restart and reload only. 8g's own start after `stop_ours` returned `Ok` is the same race, and so is End's restart when `stop_ours` returns `Ok` without a probe (`:1037`). Both come from `start_daemon` having no probe of its own.

**FIX 3 (item 3)**:
- The BACKLOG entries the lane wrote are titled `- [ ] SERVICES: …` (the last nine at `f2c74c0`).
- The "Where" should name the class (no probe in `start_daemon`), not only two call sites. Otherwise the entry and the sentence disagree.
- "Discovered … by the drafter of ADDENDUM-14" puts the coordinator's process in a committed file. The lane's own form is "during SERVICES fix round N" (the R3 check's entry names the check).

**FIX 4 (item 4)**: add STATUS `:1576` (A.4).

**FIX 5 (FILES).** ADDENDUM-13's FILES line puts `BACKLOG.md` among the files that are a `STOP Q12` ("Any other file or line (… `BACKLOG.md`, …): `STOP Q12`"). ADDENDUM-14's STILL BINDING keeps ADDENDUM-1 to 13 "where not superseded", and ADDENDUM-15's "this line adds it" does not use the word SUPERSEDES. Make it explicit.

Scope checks the lane or the QA runs:
- The lane brief's owned list holds "`BACKLOG.md` (appended only)" (brief `:254`), and its forbidden set (`:263`, `:266`) does not name it. So the lane's own scope check passes.
- Its byte-prefix check passes on an append: "`BACKLOG.md` at `6358137e…` a byte prefix of head" (`:267`).
- **The QA pair's item S does trip:** "`BACKLOG.md` … unchanged by `diff --quiet`" (check brief `:35`). That is fixed in PART B (P6).

**FIX 6 (SUPERSEDES).** The new words "governs the paths this round changes (`died`, `stop_ours`, End): on those, nothing is started while the probe gives no usable answer" are loose. End's restart (`:1460-1461`) IS on End's path and IS a start with no probe between. Tighten them to the refusals and say the recorded paths are not closed.

**FIX 7 (item 5).**
- "as ADDENDUM-13 item 7 words them" points nowhere: ADDENDUM-13 item 7 says "as ADDENDUM-12 item 5" and words no fmt or clippy command. Name the commands the lane already ran (STATUS `:1762-1763`).
- Add the `grep` over the added lines from A.5.

**NOTE 1.** The ADDENDUM-14 FOR THE OWNER sentence (`:1757`) is true as worded (A.4). If the seat agrees, item 4 changes nothing there.

**NOTE 2.** Is the commit rule consistent? Yes.
- ADDENDUM-14's STILL BINDING: "ONE more commit on top of `4a64674…`".
- ADDENDUM-15: "STILL BINDING: ADDENDUM-14's STILL BINDING line whole except its commit rule" + "ONE more commit on top of `f2c74c06…`".
- The end line is the same as ADDENDUM-13's and 14's.
- "DO NOT MERGE MAIN", 127.0.0.1, no `cd` and no removal are all repeated. The byte scan is in item 5.

**NOTE 3.** End's restart with owner not `Ours` (`:1460`, `stop_ours` → `Ok` at `:1037`) can start a daemon while an ADOPTABLE daemon answers (`ours()` at `:1403` accepts an adoptable one, `:618-620`). That is a start over a program that answers, not over a silent one. It lies outside the sentence and outside this round. If Friday wants it recorded, it is one more line in the BACKLOG entry. It is not added here.

**NOTE 4.** The order's "8d" for path (a) matches the code comment `:1215` ("8d-8f"). The probe is at `:1220`, the start at 8g `:1237`. Item 1 is fine as worded.

**NOTE 5.** The order is silent on the STATUS READY lines. At `f2c74c0` the lane kept ONE READY line, the last, having removed the `A13` one. The AFTER-BLIND counts on that (section 5). PART B no longer assumes a count of 1.

**NOTE 6.** Item 1's "if neither exists, change nothing and end with `STOP Q12`" is sound. Both exist, so the seat should not STOP there.

## A.7 Replacements for the order

FILE: order

OLD
```
It does not: ADDENDUM-14 closed `died`, and its own drafter listed two start paths that have no fresh probe before `start_daemon`, both there at `b7182a39` and neither in this round's files:
```
NEW
```
It does not: ADDENDUM-14 closed `died`, and its own drafter listed two start paths, both there at `b7182a39` and neither in this round's files, where a daemon can still be started over a holder of the name that gives no usable answer:
```

FILE: order

OLD
```
(b) End's restart and reload call `start_daemon` right after `stop_ours` returned `Ok`, with no probe between (a race).
```
NEW
```
(b) End's restart and reload call `start_daemon` right after `stop_ours` returned `Ok`, with no probe between (a race); the same race is in 8g's own start after `stop_ours` returned `Ok`, and in End's restart when the app holds no daemon (`stop_ours` then returns `Ok` without a probe), because `start_daemon` never probes before it spawns.
```

FILE: order

OLD
```
the refusal of `Held::Stranger` only; 8g's `start_daemon`; End's restart and reload after `stop_ours` is `Ok`).
```
NEW
```
the refusal of `Held::Stranger` only; 8g's `start_daemon`; `start_daemon`'s spawn with no probe before it; the starts right after `stop_ours` is `Ok` in 8g, End's restart and reload).
```

FILE: order

OLD
```
2. THE SENTENCE, `mod.rs:11-13`. The clause `no answer → never started over it.` becomes, in the same doc paragraph and the file's style, a clause that says exactly this and no more: on a probe with no usable answer the app does not start a daemon over the holder at app start (`classify`), at the held daemon's death or third missed probe (`died`), or at a refused stop; two paths start without a fresh probe and are recorded in BACKLOG: Start session's 8g after the relay's start, and the restart after End or reload. Quote before and after in STATUS. Every clause of the new sentence must be true at the code: one you cannot make true is `STOP Q12` with the lines.
```
NEW
```
2. THE SENTENCE, `mod.rs:11-13`. Line 13, `//!   (ADDENDUM-5, ADDENDUM-8); no answer → never started over it.`, is replaced whole by exactly these six lines (shown here indented by four spaces; in the file each starts at column 1 with `//!` and three spaces, as lines 8-13 do, so each continues the `* App start` item; no other line of the doc header changes):
    //!   (ADDENDUM-5, ADDENDUM-8); no usable answer → no daemon started over it here (`classify`),
    //!   at the held daemon's death or an adopted one's third missed probe (`died`), or after a
    //!   refused stop (`stop_ours`). Recorded in BACKLOG, not closed: Start session (8g) starts one
    //!   when the app holds none even if the probe after the relay's start got no usable answer;
    //!   and no start probes first, so a holder that takes the name after the last probe (as
    //!   between a stop and the start in 8g, End's restart and reload) gets one started over it.
Before you write them, confirm each clause at source at `f2c74c0`, with lines, in STATUS: (i) `classify`'s no-answer arm starts nothing; (ii) `died`'s no-answer arm starts nothing, and `died` is reached by a started child's unasked exit and by an adopted daemon's third missed probe; (iii) no caller of `stop_ours` starts a daemon after its `Err`, and its renewed watcher reaches only `died`; (iv) path (a) as item 1 describes it; (v) `start_daemon` spawns with no probe before it, and 8g, End's restart and reload call it right after `stop_ours` returned `Ok`. A clause you find untrue: do not write the lines and do not reword them; `STOP Q12` with the lines. Quote before and after in STATUS (`git diff -U0`, item 5).
```

FILE: order

OLD
```
3. BACKLOG.md, APPEND ONLY, one entry at the end in the file's own form (`- [ ] <title>` with its indented `- Where:`, `- Symptom:`, `- Why deferred:`, `- Discovered:` lines as the entries above it have them): the two paths of item 1 with their lines at your new head; symptom: a second CoAgent program can be started while something holds its connection without answering; why deferred: closing it needs a probe before every start, wider than fix round 6; discovered 2026-12-07 by the drafter of ADDENDUM-14. No other BACKLOG line changes.
```
NEW
```
3. BACKLOG.md, APPEND ONLY, one entry at the end in the file's own form (`- [ ] SERVICES: <title>` with its indented `- Where:`, `- Symptom:`, `- Why deferred:`, `- Discovered:` lines, as the SERVICES entries above it have them): title: a daemon can be started over a holder of its name that does not answer; where: `apps/desktop/src-tauri/src/service/mod.rs` `start_daemon` (no probe before the spawn), Start session 8d-8g (`held_now` gives `Held::Nothing` on a probe with no usable answer, only `Held::Stranger` is refused, and 8g starts when the app holds no daemon), and the starts right after `stop_ours` returned `Ok` (8g, `session_end`'s restart, `reload`), each with its lines at your new head; symptom: by reading: a second CoAgent program can be started while something holds its connection without answering; why deferred: closing it needs a probe inside `start_daemon` before every start, wider than fix round 6; discovered: 2026-12-07 during SERVICES fix round 6 (a reading of the start paths). No other BACKLOG line changes.
```

FILE: order

OLD
```
the ADDENDUM-14 sub-section's `mod.rs:11-13` bullet ("true now on every path …").
```
NEW
```
the ADDENDUM-14 sub-section's `mod.rs:11-13` bullet ("true now on every path …"), and the ADDENDUM-13 section's Item 6 `mod.rs:11-13` bullet, whose ADDENDUM-14 mark ends "true after item 2" (put the new mark after that one; remove nothing).
```

FILE: order

OLD
```
5. RUNS: `fmt` and `clippy` as ADDENDUM-13 item 7 words them, each exit quoted; the whole suite is NOT run again (a doc comment and BACKLOG only; the check runs the suite);
```
NEW
```
5. RUNS: `fmt --all --check` and `clippy --all-targets --locked -- -D warnings` as in your ADDENDUM-14 Item 7 run (target `B/app`), each exit quoted; the whole suite is NOT run again (a doc comment and BACKLOG only; the check runs the suite); over the added lines of `mod.rs` (`git diff -U0`), `grep -c -F` for each of `start_daemon(`, `set_line(`, `Probe::`, `stop_ours(`, `Listen::Fixed`, `Config {`, `send`, `wait`, `gate`, `inbox` gives 0, quoted (the source tests and the check's anchors count these);
```

FILE: order

OLD
```
become "governs the paths this round changes (`died`, `stop_ours`, End): on those, nothing is started while the probe gives no usable answer".
```
NEW
```
become "governs the refusals this round changes (`died`'s no-answer arm, `stop_ours`'s no-answer arm, End's no-answer arm): after those, nothing is started over the holder; the start paths ADDENDUM-15 records in BACKLOG are not closed".
```

FILE: order

OLD
```
ADDENDUM-13's and ADDENDUM-14's FILES lists did not hold BACKLOG: this line adds it for item 3 alone).
```
NEW
```
ADDENDUM-13's FILES line names `BACKLOG.md` among the files whose change is `STOP Q12`: this line SUPERSEDES that, for item 3 alone; your brief's owned list holds `BACKLOG.md` as "appended only", and its check that `BACKLOG.md` at `6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d` is a byte prefix of the head still binds). Your earlier "BACKLOG not touched" lines stay as they are.
```

# PART B

The pair after ADDENDUM-15. The head is renamed: `H6` = `{{H7}}` (the round's third commit). The old head `f2c74c06…` becomes the named intermediate `A14`, as `A13` is. "At H6" keeps meaning "the head" everywhere in both files. The AFTER-BLIND's `mod.rs` line numbers are restated as numbers at `A14`, and a new RULED 10 gives the shift (+5 from `:14` on, if the seat writes A.3's six lines) and orders a re-find at H6.

**Mutant anchors.** Every anchor in AFTER-BLIND section 6 is TEXT, asserted once in its file and taken from H6 by the check (brief §3). The six new lines hold none of the anchor strings (A.3). Every anchor line is below `:14`. So the doc change breaks no anchor rule; only their cited line numbers move by 5. The same goes for F1's `start_daemon(` count 7, A1's `set_line(` count 43, A5's `self.stop_ours(st)` 9 and `fn stop_ours` 1, and section 6's three counts. Test files, README and `tray.rs` do not change in `A14..H6`, so their line numbers stand. STATUS line numbers up to `:1813` stand only if the seat's in-place marks add no lines. P20 says to re-find them by their words.

## B.1 Check brief

FILE: brief

OLD
```
`H6=f2c74c06a79b027ea6180d8626cdb569d8ce2c7f`; `A13=4a64674e23c20348d7d5c287f5ea3fc0701e4d5c` (the round's first commit);
```
NEW
```
`H6={{H7}}` (the head: the round's third commit); `A14=f2c74c06a79b027ea6180d8626cdb569d8ce2c7f` (the round's second commit); `A13=4a64674e23c20348d7d5c287f5ea3fc0701e4d5c` (the round's first commit);
```

FILE: brief

OLD
```
Round 6's order is ADDENDUM-13 AS CORRECTED BY ADDENDUM-14 (both in `<bd>`, named in section 2); you read them only after your blind list. The round is TWO commits, `HEAD5..A13..H6`.
```
NEW
```
Round 6's order is ADDENDUM-13 AS CORRECTED BY ADDENDUM-14 AND ADDENDUM-15 (all three in `<bd>`, named in section 2); you read them only after your blind list. The round is THREE commits, `HEAD5..A13..A14..H6`.
```

FILE: brief

OLD
```
Your scope: that diff, what the two orders order,
```
NEW
```
Your scope: that diff, what the three orders order,
```

FILE: brief

OLD
```
`$HEAD5` an ancestor of `$A13`, `$A13` an ancestor of `$H6`; `rev-list --count $HEAD5..$H6` = 2;
```
NEW
```
`$HEAD5` an ancestor of `$A13`, `$A13` an ancestor of `$A14`, `$A14` an ancestor of `$H6`; `rev-list --count $HEAD5..$H6` = 3;
```

FILE: brief

OLD
```
`apps/desktop/src-tauri/src/` and `apps/desktop/README.md` at HEAD5, A13 and H6,
```
NEW
```
`apps/desktop/src-tauri/src/` and `apps/desktop/README.md` at HEAD5, A13, A14 and H6,
```

FILE: brief

OLD
```
`2026-12-07_coagent_SERVICES_ADDENDUM-14_second-reader_findings.md`; the lane's STATUS from `## ADDENDUM-13 (fix round 6)` to its end (the sub-section `### ADDENDUM-14` included; read the LAST READY block), and each line in it marked `[Corrected in fix round 6`; `git diff $HEAD5 $H6` whole (tests included) and `git diff $A13 $H6`; both commit messages.
```
NEW
```
`2026-12-07_coagent_SERVICES_ADDENDUM-14_second-reader_findings.md`, `2026-12-07_coagent_SERVICES_ADDENDUM-15_the-promise-as-far-as-it-holds.md`, `2026-12-07_coagent_SERVICES_ADDENDUM-15_second-reader_findings.md`; the lane's STATUS from `## ADDENDUM-13 (fix round 6)` to its end (the sub-sections `### ADDENDUM-14` and `### ADDENDUM-15` included; read the LAST READY block), and each line in it marked `[Corrected in fix round 6`; `git diff $HEAD5 $H6` whole (tests included), `git diff $A13 $A14` and `git diff $A14 $H6`; the three commit messages.
```

FILE: brief

OLD
```
`diff --name-only` for `$HEAD5 $A13` and `$A13 $H6`; each `diff -U0` hunk named and mapped to an order item (ADDENDUM-13 or ADDENDUM-14) and its FILES line as ADDENDUM-14 supersedes it;
```
NEW
```
`diff --name-only` for `$HEAD5 $A13`, `$A13 $A14` and `$A14 $H6`; each `diff -U0` hunk named and mapped to an order item (ADDENDUM-13, ADDENDUM-14 or ADDENDUM-15) and its FILES line as ADDENDUM-14 and ADDENDUM-15 supersede it;
```

FILE: brief

OLD
```
`session.rs`, `state.rs`, `daemon.rs`, `client.rs`, `lib.rs`, `commands.rs`, `BACKLOG.md`, `apps/desktop/ui/` unchanged by `diff --quiet` (control: `mod.rs`);
```
NEW
```
`session.rs`, `state.rs`, `daemon.rs`, `client.rs`, `lib.rs`, `commands.rs`, `apps/desktop/ui/` unchanged by `diff --quiet` (control: `mod.rs`); `BACKLOG.md` changed by ADDENDUM-15 item 3 only: unchanged in `$HEAD5 $A14` (`diff --quiet`), and in `$A14 $H6` one appended entry, insertions only (`diff -U0`; `$A14:BACKLOG.md` a byte prefix of `$H6:BACKLOG.md`); `$A14 $H6` changes `mod.rs` only in ADDENDUM-15 item 2's doc lines (one `diff -U0` hunk at its line 13) and no other file but `BACKLOG.md`;
```

FILE: brief

OLD
```
the sentences at HEAD5 `mod.rs:11-13`, `state.rs:17-20` (follow them to H6);
```
NEW
```
the sentences at HEAD5 `mod.rs:11-13`, `state.rs:17-20` (follow them to H6; at H6 the last clause of `mod.rs:11-13` is the sentence ADDENDUM-15 item 2 orders, graded as worded, every clause against the code, the start paths it records included); the entry ADDENDUM-15 item 3 appends to `BACKLOG.md`, against the code;
```

FILE: brief

OLD
```
the lane's ADDENDUM-13 section with its `### ADDENDUM-14` sub-section (case tables,
```
NEW
```
the lane's ADDENDUM-13 section with its `### ADDENDUM-14` and `### ADDENDUM-15` sub-sections (case tables,
```

FILE: brief

OLD
```
line 2 `head f2c74c06a79b027ea6180d8626cdb569d8ce2c7f`
```
NEW
```
line 2 `head {{H7}}`
```

FILE: brief

OLD
```
**against the coordinator** (the orders, ADDENDUM-13 and ADDENDUM-14, each item by name)
```
NEW
```
**against the coordinator** (the orders, ADDENDUM-13, ADDENDUM-14 and ADDENDUM-15, each item by name)
```

FILE: brief

OLD
```
1. H6 = the line above `READY FOR QA SERVICES R6` in the lane's STATUS = `ls-remote origin services`, read at READY.
```
NEW
```
1. H6 = `{{H7}}` = the line above the LAST `READY FOR QA SERVICES R6` in the lane's STATUS = `ls-remote origin services`, read at READY. `A14` = `f2c74c06a79b027ea6180d8626cdb569d8ce2c7f` is the round's second commit (the lane's READY before ADDENDUM-15), not the head.
```

## B.2 AFTER-BLIND

FILE: after-blind

OLD
```
**Line numbers are at H6 = `f2c74c06a79b027ea6180d8626cdb569d8ce2c7f` unless `HEAD5` (= `b7182a39f572eaa80a2a6360bb192b9b0497ef25`, the diff base) or `A13` (= `4a64674e23c20348d7d5c287f5ea3fc0701e4d5c`, the round's first commit) is named.**
```
NEW
```
**Line numbers are at `A14` = `f2c74c06a79b027ea6180d8626cdb569d8ce2c7f` (the round's second commit) unless `HEAD5` (= `b7182a39f572eaa80a2a6360bb192b9b0497ef25`, the diff base) or `A13` (= `4a64674e23c20348d7d5c287f5ea3fc0701e4d5c`, the round's first commit) is named. H6 = `{{H7}}` is the head, the round's THIRD commit (ADDENDUM-15: doc lines at `mod.rs:13` and one `BACKLOG.md` entry, no code); "at H6" below means the head; a `mod.rs` line number below is at `A14` and moves at H6 as RULED 10 says.**
```

FILE: after-blind

OLD
```
Round 6's order is **ADDENDUM-13 as corrected by ADDENDUM-14**: `<bd>/2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder.md` and `<bd>/2026-12-07_coagent_SERVICES_ADDENDUM-14_nothing-started-over-a-silent-holder.md`, with each one's second reader's file (`…_ADDENDUM-13_second-reader_findings.md`, `…_ADDENDUM-14_second-reader_findings.md`, brief section 2)
```
NEW
```
Round 6's order is **ADDENDUM-13 as corrected by ADDENDUM-14 and ADDENDUM-15**: `<bd>/2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder.md`, `<bd>/2026-12-07_coagent_SERVICES_ADDENDUM-14_nothing-started-over-a-silent-holder.md` and `<bd>/2026-12-07_coagent_SERVICES_ADDENDUM-15_the-promise-as-far-as-it-holds.md`, with each one's second reader's file (`…_ADDENDUM-13_second-reader_findings.md`, `…_ADDENDUM-14_second-reader_findings.md`, `…_ADDENDUM-15_second-reader_findings.md`, brief section 2)
```

FILE: after-blind

OLD
```
each numbered item of both, the case tables
```
NEW
```
each numbered item of all three, the case tables
```

FILE: after-blind

OLD
```
What the orders ask, in short (their own words bind, not this list):
```
NEW
```
ADDENDUM-15 (after the lane's READY at `A14`) changes no code: it supersedes by name ADDENDUM-14's "governs every path" (RULED 1), has `mod.rs:13` replaced by the doc lines it gives (the sentence over the start paths), has the two start paths of RULED 7 (ii) recorded as one appended `BACKLOG.md` entry, has two STATUS lines marked in place, and allows ONE more commit. What the orders ask, in short (their own words bind, not this list):
```

FILE: after-blind

OLD
```
8g and the two restarts are carried (RULED 7 (ii)).
```
NEW
```
8g and the two restarts are carried (RULED 7 (ii)) and recorded by ADDENDUM-15: check that the sentence at `mod.rs:11-13` (its lines at H6) and the BACKLOG entry name every route you find that is not closed.
```

FILE: after-blind

OLD
```
For each path of RULED 7 (i) and (ii): is `mod.rs:11-13` ("… never stopped or sent anything, and shown as not the app's from the probe that meets it …; no answer → never started over it") TRUE AS WORDED at H6,
```
NEW
```
For each path of RULED 7 (i) and (ii): is `mod.rs:11-13` at H6 ("… never stopped or sent anything, and shown as not the app's from the probe that meets it …", its last clause now the sentence ADDENDUM-15 item 2 orders in place of "no answer → never started over it") TRUE AS WORDED at H6,
```

FILE: after-blind

OLD
```
lay it against (ii) (a). Grading: RULED 5, carried or not.
```
NEW
```
lay it against (ii) (a), and check the marks ADDENDUM-15 item 4 puts on it and on STATUS `:1576`. Grading: RULED 5, carried or not.
```

FILE: after-blind

OLD
```
From `## ADDENDUM-13 (fix round 6)` (`:1516`) to its end (`:1815`); the sub-section `### ADDENDUM-14` starts at `:1682`. It holds ONE `READY FOR QA SERVICES R6` line (`grep -c`: 1; control `READY FOR QA SERVICES R5`: 1), the last line, under the H6 sha: the earlier READY at `A13` was not kept.
```
NEW
```
From `## ADDENDUM-13 (fix round 6)` (`:1516`) to its end; the sub-section `### ADDENDUM-14` starts at `:1682` and `### ADDENDUM-15` follows it. STATUS line numbers in this file are as read at `A14`'s READY (then the end was `:1815`); re-find each by its words at H6. Count the `READY FOR QA SERVICES R6` lines (`grep -c`; control `READY FOR QA SERVICES R5`: 1) and quote them: the one you judge is the last line, under the H6 sha (at `A14` the earlier READY at `A13` had not been kept).
```

FILE: after-blind

OLD
```
and `:1531`, `:1704`, which only describe the marks):
```
NEW
```
and `:1531`, `:1704`, which only describe the marks; at H6 also the marks ADDENDUM-15 item 4 orders, `[Corrected in fix round 6, ADDENDUM-15`, and the lines of `### ADDENDUM-15` that describe them, so the count is higher: list each):
```

FILE: after-blind

OLD
```
This round applies (2) to End only (item 4)." R6-C reads
```
NEW
```
This round applies (2) to End only (item 4)." ADDENDUM-15 SUPERSEDES ADDENDUM-14's (1) by name, from "governs every path" to the narrower words it gives (quote them from the issued ADDENDUM-15, which binds over any copy here); the start paths it records are RULED 7 (ii). R6-C reads
```

FILE: after-blind

OLD
```
among: the owner's sentence (README:73 at H6, `mod.rs:11-13`, `state.rs:17-20`;
```
NEW
```
among: the owner's sentence (README:73 at H6, `mod.rs:11-13` with the sentence ADDENDUM-15 puts in its last clause (its lines at H6), `state.rs:17-20`;
```

FILE: after-blind

OLD
```
A false sentence in the lane's STATUS other than the FOR THE OWNER sentences is a Minor, with its fix written in place in your verdict.
```
NEW
```
A false sentence in the lane's STATUS other than the FOR THE OWNER sentences, or in the `BACKLOG.md` entry ADDENDUM-15 appends, is a Minor, with its fix written in place in your verdict.
```

FILE: after-blind

OLD
```
(ii) The two narrow start paths ADDENDUM-14's drafter listed (its conflict 4):
```
NEW
```
(ii) The two narrow start paths ADDENDUM-14's drafter listed (its conflict 4), now RECORDED by ADDENDUM-15 in the sentence at `mod.rs:11-13` (its lines at H6) and in BACKLOG's last entry; you verify the sentence and the entry against the code, and a start over a holder with no usable answer that neither names is NOT carried (R6-C, and R6-W for the sentence):
```

FILE: after-blind

OLD
```
9. **A sixth NO GO goes to the owner.** No merge of main in this round; ADDENDUM-10's merge round comes after this check.
```
NEW
```
9. **A sixth NO GO goes to the owner.** No merge of main in this round; ADDENDUM-10's merge round comes after this check.
10. **Line numbers after ADDENDUM-15.** Every `mod.rs` line number in this file is at `A14`. ADDENDUM-15 replaces `mod.rs:13` (one line) by the doc lines it orders, so at H6 every `mod.rs` line from `:14` on is higher by (their count − 1): 5 if the seat wrote the six lines ADDENDUM-15 item 2 gives. Confirm with `git diff -U0 $A14 $H6 -- apps/desktop/src-tauri/src/service/mod.rs`, and re-find each line at H6 by its text before you cite it. Test files, README and `tray.rs` do not change in `A14..H6` (`diff --name-only $A14 $H6`: `mod.rs` and `BACKLOG.md` only), so their line numbers stand. The text anchors of section 6 and the counts of F1, A1, A5 and section 6 (`start_daemon(` 7, `set_line(` 43, `self.stop_ours(st)` 9, `fn stop_ours` 1, `Probe::NoAnswer => {` 4, `self.set_line(Line::NoAnswer);` 6, `if self.line() != Line::RunningOutsideUnchecked {` 2) are not changed by the ordered doc lines; re-count each at H6; one that differs is a finding (item S).
```

# FOR FRIDAY

- **Do the paths exist?** Yes, both. (a): Start session `:1216-1224` → `held_now` gives `Nothing` on no usable answer (`:699-708`), only `Stranger` is refused, and 8g starts at `:1237` when the app holds no daemon. (b): End's restart `:1460-1461` and reload `:1506-1507` start right after `stop_ours` returned `Ok`.
- **One correction to your description.** Path (a) is NOT "without a fresh probe": the probe at `:1220` is fresh, and its no-answer is just not refused. Your item 2 as worded would make the seat write a false clause or STOP (BLOCKER 1).
- **A third path?** No third place starts while a probe it made gives no usable answer. But the race in (b) is wider than End and reload. 8g's own start after `stop_ours` returned `Ok` is the same race. So is End's restart when the app holds no daemon (`stop_ours` returns `Ok` without probing, `:1037`). The root is that `start_daemon` never probes before it spawns (`:763-780`). The proposed six lines name that root ("no start probes first"), so the sentence stays true however many race sites there are.
- **Can the order go?** Yes, once the nine order replacements in A.7 are applied. They pin the sentence, widen the race wording to the true class, fix the BACKLOG entry's form, add STATUS `:1576` to the marks, make the BACKLOG exception an explicit SUPERSEDES, tighten the SUPERSEDES words, and fix item 5's pointer and add its cheap `grep`.
- **To decide.**
  1. Whether NOTE 3 (End's restart can start while an adoptable daemon answers) goes in the BACKLOG entry. As written, it does not.
  2. Whether you want the check to read this findings file. B.1's reading list adds it, as it does for the ADDENDUM-13/14 second readers. Drop that name if not.
  3. The pair renames the head: `H6` = `{{H7}}`, old head = `A14`. Fill `{{H7}}` in both files; after the replacements it appears 3 times in the brief (Fixed, verdict line 2, RULED 1) and 1 time in the AFTER-BLIND (the line-numbers header).

## What I read

Whole:
- ADDENDUM-15 (16 lines), ADDENDUM-14, ADDENDUM-13.
- The check brief and the AFTER-BLIND, as they stand now.
- `mod.rs` at `f2c74c06` `:1-45`, `:505-574`, `:680-1139`, `:1139-1528`: `classify`, `held_now`, `start_daemon`, `died`, `watch_held`, `probe_silent`, `stop_ours`, `session_start` 8a-8i, `start_relay*`, `watch_relay`, `session_end`, `reload`.
- The lane STATUS `:1682-1815` and `:1536-1545`, `:1574-1591`.

In part:
- The ADDENDUM-14 FOR-FRIDAY notes (slot 1, slot 2, CONFLICTS 1-4, UNVERIFIED, DEFECT 1 steps).
- The lane brief: grep for BACKLOG and forbidden, `:30`, `:230`, `:236`, `:254`, `:263`, `:266-267`.
- The STATUS round-6 sections, by grep for start claims.
- `as_client_has_six_commands.rs` `:1-38`, `:66-106`, the grep of its controls.
- `sv_seam_is_test_only.rs` (grep).
- The stranger test `:855-900`.
- `BACKLOG.md`'s last 40 lines (2166 lines).
- `mod.rs` `:618-630` (`ours`, `adopt`).
- `git grep` for `start_daemon(`, `stop_ours(`, `.classify(`, `daemon::spawn`, `include_str`, BACKLOG and source reads.
- `ls-tree` for rustfmt and clippy configs (none).

Not run: cargo, any test, any fetch. The six doc lines were measured by a script (characters per line) and grep-counted, not compiled.
