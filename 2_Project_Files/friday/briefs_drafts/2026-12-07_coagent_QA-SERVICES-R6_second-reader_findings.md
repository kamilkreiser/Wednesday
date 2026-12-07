BLOCKERS 0, FIXES 12, NOTES 9

# QA-SERVICES-R6 pair: second reader's findings (for Friday; not for the check seat)

Code read at H6 = `f2c74c06a79b027ea6180d8626cdb569d8ce2c7f` and HEAD5 = `b7182a39f572eaa80a2a6360bb192b9b0497ef25` by `git show <sha>:<path>` into the session scratchpad. Nothing built, run, fetched or pushed; no `cd`. Every line number below is at H6 unless HEAD5 is named. "mod.rs" = `apps/desktop/src-tauri/src/service/mod.rs`.

## Verdict on the pair
With the 12 replacements below applied, the pair can go. None is a blocker. Four fix wrong `died` line ranges, and one of those four would otherwise make mutant `m6d` fail to compile. Two make the pair say what Friday ruled on open points 4 and 5. The other six are consistency or anchor fixes.

## 1. Blindness (brief)
No answer, reading, finding, expected red row, mutant name or ruling about the code is in the brief. The mutant names, the rows and the carried list appear only in the AFTER-BLIND. The brief leaks no answer, and in one place it says the opposite: "Take the real diff yourself; this brief gives no reading of it" (brief :11).
Hints that go no further than R5's precedent are listed under NOTE N4.

## 2. Can a cold seat run it
- Every path exists: `<rev>/gate_SERVICES_R5_verdict.md`; `<ev5>/scripts/{runin.py,T.sh,mutate.py,strip_named.py}`; `<ev5>/logs/list5.txt` (60 tests); `heavy_runs.sh`; `<proj>/tools/{cargo,rustup}`; both orders; both second readers' files and both FOR-FRIDAY notes (AFTER-BLIND §1); lane brief `:272`.
- The shas agree between the two files and with the lane STATUS (`:1801-1806`, `:1814-1815`).
- STATUS name `STATUS_QA_SERVICES_R6.md`, verdict `<rev>/gate_SERVICES_R6_verdict.md`, evidence `gate_services_r6_tests/`, and the last-line forms `IN PROGRESS: …` / `STOP Q<n>` / `VERDICT WRITTEN: <line 1>`: all are R5's, with only the number changed.
- The standing rules are R5's word for word except `<ev4>` → `<ev5>`:
  - folders (§7 Never)
  - disk floors and `heavy_runs.sh` 0-2 (§3)
  - network 127.0.0.1 or `Q`
  - no edit, commit, push, merge or removal
  - no app, Claude session or model
  - no change to the repository
  
  One thing was added: "then `pgrep` empty" after SIGTERM. Nothing was dropped and nothing was invented.
- `T.sh` holds `qa-s5-184b8b` and the deny loop already. `runin.py` holds `/h5/` (`Q + '/h5/scripts/env.sh'`), so the brief's two substitutions find something to change.
- Counts with control. Finals: `{{` 0 and 0; `slot` (case-insensitive) 0 and 0; `_DRAFT` 0 and 0. Positive controls on the drafts: `{{` 2 and 2; `slot` 3 and 3. On `_DRAFT`, R6's FOR-FRIDAY gives 1.
- The full H6 sha appears in the brief twice and in the AFTER-BLIND once.

## 3. Code claims in the AFTER-BLIND, each opened at H6
Wrong, with the right line (FIX 1-6 and 12 below):
- `died` is `mod.rs:901-959` (doc `:901`, `fn` `:902`, closing brace `:959`), not `:901-962`. Lines `:961-966` are `watch_held`'s doc.
- `died`'s new arm with its comment is `:923-931`, not `:923-932`. `:932` is `_ => {}`, and `:933` is the `match`'s closing `}`. This is wrong in §1, §2 DEFECT 1, F1 ("`_ => {}` (`:933`)") and `m6d`. As written, `m6d` deletes `_ => {}` as well, the `match` then has no arm for `NoAnswer`, and the copy does not compile.
- `Probe::NoAnswer => {` occurs 4 times in mod.rs, not 3. The missed one is `:551`, in `classify`.
- Two other anchors are not unique, and the AFTER-BLIND does not say so:
  - `self.set_line(Line::NoAnswer);` occurs 6 times (`:555`, `:928`, `:1057`, `:1118`, `:1410`, `:1685`): this concerns `m6el`.
  - `if self.line() != Line::RunningOutsideUnchecked {` occurs 2 times (`:342`, `:502`): this concerns `m6r` and `m6a`.
- §5: `grep -n 'Corrected in fix round 6'` gives 8 lines, not 6. The extra two, `:1531` and `:1704`, only describe the marks.
- §7 leaves open whether `strip_named.py` handles mod.rs. By reading, it does not. Its pattern is `(?m)^(?:pub )?(?:async )?fn <name>\(`, it walks back over lines that start with `///`, and it cuts at `\n}\n`. mod.rs's functions are methods indented four spaces (`:321`, `:477`, `:902`, `:1033`, `:1393`).

Confirmed: every other line number in the AFTER-BLIND. This includes:
- `page_ask` `:312-320`, `:325-357`, `:330`, `:332-334`, `:336-346`, `:342-344`
- `start` `:477-507`, `:495`, `:498`, `:501`, `:502-504`
- `classify` `:513`, `:532`
- `found` `:660-665`
- `held_now` `:699-708`
- `start_daemon` `:763`, `:780`
- `died` `:904-909`, `:915`, `:916`, `:924-931`, `:927`, `:928`, `:949-951`
- `watch_held` `:961-966`, `:978`, `:983`, `:997`, `:998`, `:1000-1003`, `:1001`
- `probe_silent` `:1009-1027`
- `stop_ours` `:1031-1033`, `:1039`, `:1040`, `:1049-1060`, `:1052-1054`, `:1055`, `:1056`, `:1057`, `:1058`, `:1061`
- `session_start` `:1166`, `:1180`, `:1186`, `:1189`, `:1192`, `:1204`, `:1220-1223`, `:1222`, `:1233`, `:1235`, `:1237`, `:1248`, `:1252`
- `RelayStoppedItself` `:1382`
- `session_end` `:1392`, `:1399`, `:1409-1412`, `:1410`, `:1453`, `:1460-1461`
- `reload` `:1506-1507`, `:1514`, `:1518`
- `quit` `:1537-1538`, `:1564`
- uninstall `:1746`, `:1748`
- `silent_probe` `:157`, `:379`
- `line()` `:419-421`; `daemon_pid` `:452-456`
- 2b `:869-870`
- tray `:164-175`, `:168-173`, `:171`, `:172`
- `state.rs:17-20`, `:83`, `:99-100`
- README `:49-50` (the added line is `:50`), `:51-52`, `:72` at HEAD5 = `:73` at H6, `:103-116`
- the stranger test `:147`, `:748-764`, `:899-938`, `:904`, `:908`, `:919-923`, `:924`, `:925`, `:941`, `:943`, `:945-979`, `:948`, `:963-967`, `:968`, `:970-972`, `:981-1021`, `:984`, `:1002-1006`
- the stop test `:291-326`, `:316-319`, `:320-325`, `:329-334`
- `sv_support/mod.rs:141`, `:268`, `:480-482`, `:493-495`
- `sv_relay_reaped.rs:62`
- `client.rs:192`
- `daemon.rs:390-391`, `:415-424`

Counts:
- `set_line(` 43 at H6 and 39 at HEAD5.
- `start_daemon(` 7 (the definition `:763` and six calls).
- `stop_ours(` 9 calls plus the `fn` at `:1033`.
- `reload` and `stop_for_uninstall` have no caller in `src/` other than `uninstall.rs:127`.

STATUS lines confirmed: `:1516`, `:1542`, `:1552`, `:1554-1572`, `:1575`, `:1585-1591`, `:1593-1618`, `:1620-1631`, `:1646-1663`, `:1661`, `:1682`, `:1702`, `:1703`, `:1721-1738`, `:1740-1753`, `:1755`, `:1757`, `:1764`, `:1772-1787`, `:1789-1796`, `:1812`, `:1815`. There is one R6 READY line (control: one R5 READY line).

## 4. Mutants
Each mutant is a single edit a seat can make from its description once FIX 4-5 are in. Each predicted red is right by my reading:
- **m6r**: `pl` → `:763` → `:147`, left `SessionNotStarted`. The refusal assert at `:758-762` still passes.
- **m6s**: `Probe::NoAnswer if false => {`. Row `m` sends one stop through the front. `:312` and `:313` still pass, because 8h sets `CouldNotStart` after `stop_ours`. Red at `:316-319`, 1 against 0.
- **m6e**: `_ => 0` leads to `end_sequence`. The Mac's probe gives `NoAnswer`, which gives `Seal` with session 0. Red at "pe: End" with the seal-failed words, the same text as the lane's `m13_1` (STATUS `:1564`).
- **m6pc**: on the PC, `end` is sent. The front drops it and the client reads EOF, so `recv_json_line` gives `Ok(None)` → `Unreadable` (`client.rs:251-252`). Then `session.rs:126` → `EndFailed::End`. Red at "pep: End" with "CoAgent's program answered nothing readable". The reviser's correction stands.
- **m6el**: red at "pe: the line", left `Running`.
- **m6d** (with FIX 4): `hs` and `ha` both red at "a start over the holder". They are separate `#[test]`s (alphabetical: `ha` runs first).
- **m6a**: red at `sv_relay_reaped.rs:62`, left `Running` (the adopt line).

No pass or red proves nothing, except `m6g`, which is rightly not run. `m6a` re-proves only the old branch (B5), as the AFTER-BLIND says.

The rule "a mutant not red as ruled is a finding" is stated four times. In three places it reads the same: R6-C (brief §5), AFTER-BLIND §6's last line, and RULED 4. The brief's §4 M says "Pass, or red elsewhere only: a finding". That narrower form excuses a mutant that is red at its row AND elsewhere. FIX 10 aligns it.

## 5. Grading
- NO GO (brief §5) is a closed list a seat can apply.
- RULED 5 says exactly Friday's rulings (1)-(3). It grades:
  - README:73, `mod.rs:11-13` and `state.rs:17-20`, with the one-status-request exception for README:73, `mod.rs:11` and `state.rs:19`
  - both FOR THE OWNER sentences
  - every doc, comment and README line round 6 changes (README:49-50 included)
  - every sentence the orders name
  
  `mod.rs:869-870` is report only.
- The instruction "Carried paths do not soften this" is intact.
- RULED 7 (i)-(v) matches Friday's carried list:
  - the five places
  - the two narrow start paths
  - the known cost
  - README "never sent anything"
  - 7(c)
- `state.rs:99-100` is report only (ruling 4). However, the pair does NOT order the plain sentence under "For the owner": FIX 7.
- Ruling 5 (the `pep` gap goes in NOT CHECKED) is not in the pair: FIX 8.
- One inconsistency: the brief's W names `state.rs:19-20`, while RULED 5 names `:17-20`: FIX 11.
- Nothing graded is code the lane was forbidden to touch, apart from the sentences Friday chose to grade. Nothing the lane wrote this round is left ungraded: its STATUS lines are Minor, and its test docs fall under "every doc, comment … round 6 changes". See N3 for one consequence Friday should see before launch.

## 6. The two new attacks: see FOR FRIDAY.

## 7. Time
R5 ran 4 mutants (33.5-81.7 s each) and the suite (206.8 s), in about 26 minutes in all (R5 verdict `:5`, `runs.md`). R6 has 7 mutants, each running the whole binary. The stranger binary now has 3 more `#[test]`s, a few seconds each; `ha` waits for three misses at 500 ms. That is about 10-15 minutes of mutant runs, plus about 4 for the suite and one root build. The reading is heavier than R5's: two orders, two second readers, two FOR-FRIDAY notes, 300 STATUS lines and F1-F4. The 60-minute aim is tight but compatible, and the 100-minute cap is ample. Cutting `m6a` is the right single cut.

---

## FIXES (exact replacements; each OLD checked `grep -c -F` = 1 in its file; the pairs do not overlap)

FIX 1: `died`'s range in §1.
FILE: after-blind
OLD
```
item 2: `died` (`mod.rs:901-962`), its probe is one `match` (`:916`) with a new `NoAnswer` arm `:923-932`;
```
NEW
```
item 2: `died` (`mod.rs:901-959`), its probe is one `match` (`:916`) with a new `NoAnswer` arm `:923-931` (its comment `:923`, the arm `:924-931`; `:932` is the `match`'s `_ => {}`);
```

FIX 2: §2 DEFECT 1.
FILE: after-blind
OLD
```
return (H6 `mod.rs:923-932`).
```
NEW
```
return (H6 `mod.rs:923-931`).
```

FIX 3: F1.
FILE: after-blind
OLD
```
`died`'s `_ => {}` (`:933`) also lets
```
NEW
```
`died`'s `_ => {}` (`:932`) also lets
```

FIX 4: `m6d`. As written it removes `_ => {}`, and the copy does not compile.
FILE: after-blind
OLD
```
with its comment (`mod.rs:923-932`) removed, so `NoAnswer` falls to `_ => {}` (`:933`)
```
NEW
```
with its comment (`mod.rs:923-931`) removed, `:932`'s `_ => {}` kept (without it the `match` has no arm for `NoAnswer` and the copy does not compile), so `NoAnswer` falls to `_ => {}` (`:932`)
```

FIX 5: the anchor note in §6.
FILE: after-blind
OLD
```
occurs 3 times in `mod.rs` at H6 (`:924`, `:1051`, `:1409`; `grep -c` it as the control): every anchor on those arms must include lines that make it unique.
```
NEW
```
occurs 4 times in `mod.rs` at H6 (`:551` in `classify`, `:924`, `:1051`, `:1409`; `grep -c` it as the control); `self.set_line(Line::NoAnswer);` occurs 6 times (`:555`, `:928`, `:1057`, `:1118`, `:1410`, `:1685`: `m6el`) and `if self.line() != Line::RunningOutsideUnchecked {` twice (`:342`, `:502`: `m6r`, `m6a`). Every anchor on those lines must include lines that make it unique.
```

FIX 6: the in-place corrections grep in §5.
FILE: after-blind
OLD
```
(`grep -n 'Corrected in fix round 6'`: `:1384`, `:1439`, `:1440`, `:1461` by ADDENDUM-13; `:1538`, `:1576` by ADDENDUM-14)
```
NEW
```
(`grep -n 'Corrected in fix round 6'` gives 8 lines: the six corrected, `:1384`, `:1439`, `:1440`, `:1461` by ADDENDUM-13 and `:1538`, `:1576` by ADDENDUM-14; and `:1531`, `:1704`, which only describe the marks)
```

FIX 7: Friday's ruling on open point 4 (the For-the-owner sentence the pair did not order).
FILE: after-blind
OLD
```
say whether it is false at H6 and on which paths.
```
NEW
```
say whether it is false at H6 and on which paths. Report only; AND under "For the owner" state in plain words whether, at H6, a running line ("running" or "session on") can stand over a program that does not answer, and by which path.
```

FIX 8: Friday's ruling on open point 5 (the `pep` gap goes in NOT CHECKED).
FILE: after-blind
OLD
```
`pep` is not reached: the same `#[test]` loops `pe` first (`:908`); say so.
```
NEW
```
`pep` is not reached: the same `#[test]` loops `pe` first (`:908`). No mutant proves `pep`'s line, and none is added (Friday's ruling): list that gap in the verdict's NOT CHECKED.
```

FIX 9: the brief's sentence count for "For the owner". It cannot hold RULED 2, RULED 3 and FIX 7's sentence in 2-3 sentences.
FILE: brief
OLD
```
**For the owner** (2-3 plain sentences)
```
NEW
```
**For the owner** (plain sentences, at least those the AFTER-BLIND's RULED orders there)
```

FIX 10: one mutant rule, the same in both files.
FILE: brief
OLD
```
Quote each panic. Pass, or red elsewhere only: a finding.
```
NEW
```
Quote each panic. A mutant not red at the row the AFTER-BLIND names, or red at any other row: a finding.
```

FIX 11: the brief names `state.rs:17-20`, as RULED 5 and Friday's ruling 1 do.
FILE: brief
OLD
```
`state.rs:19-20` (follow them to H6)
```
NEW
```
`state.rs:17-20` (follow them to H6)
```

FIX 12: `strip_named.py` is established, by reading.
FILE: after-blind
OLD
```
Whether `strip_named.py` (written for `commands.rs` and `tray.rs` in the fifth check) handles `mod.rs`'s functions: adapt it, with its control.
```
NEW
```
`strip_named.py` (written for `commands.rs` and `tray.rs` in the fifth check) does not handle `mod.rs`'s functions as it stands, by reading: it finds `fn <name>(` only at the start of a line, walks back only over lines starting `///`, and cuts at the next `\n}\n`, while `mod.rs`'s functions are methods indented four spaces inside `impl Service` (`:321`, `:477`, `:902`, `:1033`, `:1393`). Adapt it (the indent, and `\n    }\n` as the end), with its control.
```

---

## NOTES (no change to the pair)
- **N1. Attack A2 (the tray over `NoAnswer`): pre-existing, not of this round.** See FOR FRIDAY.
- **N2. Attack F4 (`NoAnswer` standing over the own daemon after End): introduced this round, by ADDENDUM-14 item 4's own words.** See FOR FRIDAY.
- **N3. Grading risk Friday should see before launch: `mod.rs:13` against carried path (ii)(a).** RULED 5 grades `mod.rs:11-13` as NO GO if false, "carried paths do not soften this". Here is the path, on the Mac with `Between::Stopped` (owner `None`, no daemon until a session):
  1. Start session: 8b's probe gives `NotRunning` (`:1194`).
  2. 8d starts the relay. If a silent holder takes the name during the relay's start, `held_now` gives `NoAnswer` → `Held::Nothing` (`:699-708`), and only `Stranger` is refused (`:1220`).
  3. 8g: the owner is not `Ours`, so `start_daemon` runs (`:1237`): a start right after a probe with no usable answer.
  
  "no answer → never started over it" is then false as worded, on a narrow race that was already there at HEAD5. The lane could not edit 8g (not in FILES); its only route was `STOP Q12`, and it instead wrote "true now on every path" (STATUS `:1703`). (ii)(b) has no probe between `stop_ours` and the start, so it is arguable rather than literal. The pair as written lets the check grade (ii)(a) as R6-W NO GO. That is consistent with ruling 1; if Friday did not intend it, RULED 5 needs a sentence excepting (ii) for `mod.rs:13`, as ruling 4 did for `state.rs:99-100`. No replacement is given, because this is Friday's call.
- **N4. Blindness hints, within R5's precedent.**
  - The brief's blind item (c) ("whether it can start while that probe gives no usable answer") and R6-C ("a daemon is started while the probe gives no usable answer") show that a ruling exists on starts over a silent holder.
  - R6-C's tray and app-start clause shows that the order touched those two places.
  
  These are criteria, not readings. R5's brief named its ordered places more openly. Acceptable.
- **N5. `m6pc`'s left text, established by reading** (the reviser's U1): "CoAgent's program answered nothing readable" (`client.rs:192`), through `client.rs:251-252` and `session.rs:126`.
- **N6. The reviser's U5, confirmed.** After End's `NoAnswer` arm, nothing sets `Running` back:
  - `page_ask` over the held daemon sets no line (`:335-357`).
  - `held_now` sets a line only on `Nothing` (`:699-708`).
  - `watch_held` on `Up(pid)` only resets `fails` (`:983`).
  
  Only an owner action changes it.
- **N7. The reviser's U2 and U4.** U2 (a missing `real` gives `NoAnswer`) is confirmed by reading `sv_support/mod.rs:493-495` with `client.rs:251-252` and `daemon.rs:423`. U4: R5's list has 60 tests and R5 counted 61 passed; the lane's 64 passed is +3, which matches the three new names.
- **N8. `m6d`'s leftovers.** The restart spawns a `coagentd` at a name the front holds (U1, the ADDENDUM-14 drafter's). The brief's SIGTERM-then-`pgrep` rule covers it.
- **N9. Point 6 attacks are already in the AFTER-BLIND as "judge" items** (A2's last sentences, F4). With N1/N2's facts the seat should grade neither as R6-C. A2's tray case is not "a line the order says must stay" (only `RunningOutsideUnchecked` is). F4's case is not a running-kind line. Ruling (2) applies to End's line only, and End's line is what F4 describes.

## FOR FRIDAY
Point 6, in plain words.

1. **The tray setting `SessionNotStarted` over a "does not answer" line.** This is real at H6 but pre-existing, not a defect of this round.
   - At H6: 8g's `stop_ours` takes the new arm, sets `NoAnswer` and returns `Err` (`:1051-1060`). Start session returns `self.line().text()`, which is `NoAnswer`'s words (`:1235`). The tray's `Err(_)` arm (`tray.rs:172`) then sets `SessionNotStarted`.
   - At HEAD5 the tray set `SessionNotStarted` on EVERY `Err` (HEAD5 `tray.rs:168-172`), including 8b's `NoAnswer` refusal (HEAD5 `mod.rs:1160`, H6 `:1192`) and the old 4b tail's `NoAnswer` at 8g.
   - Round 6 only exempted the not-ours words, as ordered. It widened how often 8g returns `NoAnswer`'s words, because a silent probe there no longer stops anything.
   - `SessionNotStarted` is not a running-kind line, it is true ("could not start"), and ADDENDUM-14's rule (2) was applied to End only. No fix is needed before the check; the check reports it.
2. **"Does not answer" standing after End's refusal once the app's own daemon answers again.** This is real at H6 and new this round, but it is the coordinator's order, not a lane defect.
   - ADDENDUM-14 item 4 ordered End's arm to set `Line::NoAnswer` "always" (H6 `:1410`).
   - Nothing sets the line back when the held daemon answers again: the watcher only resets `fails` (`:983`); `page_ask` and `held_now` set nothing over the held daemon. So the line stays "does not answer" over a working daemon until the owner's next action.
   - The same staleness already existed after the 4b tail (`:1118`).
   - It is not a running-kind line. At most it is a Minor or Note against the coordinator.
   - No fix is needed before the check, unless Friday wants End's arm to start `probe_silent` or re-probe. That would be a new order, so it is not proposed here.

**BLOCKERS 0.** The thing to see before launch is N3: as written, the pair lets `mod.rs:13` be graded NO GO through carried path (ii)(a).

## What I read
**Whole:**
- the R6 brief, the R6 AFTER-BLIND, the R6 reviser's notes
- the R5 brief and the R5 AFTER-BLIND
- ADDENDUM-13 and ADDENDUM-14 (issued)
- STATUS_SERVICES.md `:1516-1815`
- `git diff b7182a39 f2c74c06` for README and `src/`
- `<ev5>/scripts/T.sh`, the head of `strip_named.py`, `<ev5>/runs.md` (suite and mutant sections)

**In part:**
- mod.rs at H6: 1-20, 155-160, 300-362, 376-382, 415-460, 475-565, 625-720, 755-1125, 1137-1260, 1376-1580, 1720-1760, plus greps (`start_daemon(`, `stop_ours(`, `set_line(` at H6 and HEAD5, `Probe::NoAnswer`, `self.set_line(Line::NoAnswer);`, `if self.line() != Line::RunningOutsideUnchecked {`, the `fn` lines)
- `tray.rs` 50-105 and 155-180 (H6), 160-175 (HEAD5)
- `state.rs` 10-25, 75-115
- `daemon.rs` 386-426
- `client.rs` 230-270 and its error texts
- `session.rs` 80-126 (the scratchpad copy; `session.rs` is unchanged by the round)
- the stranger test 1-60, 140-150, 740-770, 880-1021
- the stop test 280-334
- `sv_support/mod.rs` 135-145, 260-275, 369-371, 400-510
- `sv_relay_reaped.rs` 40-70
- README at H6 47-53, 70-75, 98-120, and the "never sent anything" grep at both shas
- the R5 verdict (grep for times and F1-F5)
- `runin.py` (grep)
- lane brief `:272`
- STATUS `:1463`, `:1511` (grep)

**Not read:** the two second readers' files and the two FOR-FRIDAY notes of ADDENDUM-13 and ADDENDUM-14 (I checked only that they exist).
