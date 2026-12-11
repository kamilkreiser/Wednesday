SEND WITH THESE CHANGES

Second reader on AN_A4_candidate.md (ADDENDUM-4, answer to STOP Q4 AGAIN (second)). 2026-12-12.
Code read: base 82617ae and head e34e9b6 (the local branch tip; origin/audit-notes = 4863124; `git diff --stat 4863124 e34e9b6` touches only BACKLOG.md and tests/fix_notes_pinned.rs, so session.rs is the same at both heads). Files extracted read-only to scratchpad an/base_session.rs and an/head_session.rs. No cargo, no build, nothing of the seat's changed. RAN = small Python (scratchpad an/chk1.py to chk6.py) over the seat's existing outputs in tools/tmp/aun/29b406/diffs/.

## Answers to the seven questions (short)

Q1. TRUE where the procedure needs it: on every refusal path the head changes the same stored and in-memory state as the base, apart from F1's empty chain. Literally, "F2 and F3 leave the stored state as it was" is loose: in `receive_heads_seen` with two evidences found and the failure at write 2, the first evidence is stored, and the same happens at base and head. See F-6.
Q2. No legitimate F1 difference can remain at a kept step once Rule B holds. Every F1 class of sdiff.py needs the base column to read the empty chain. So any F1-shaped change after the fixed point is counted UNATTRIBUTED, not F1, and Rule A cannot cause a fourth STOP that "0 unattributed" would not cause anyway. Two real risks of a fourth stop come from the wording: candidate point 5 (F-1) and Rule A's exit code (F-2).
Q3. The comparison point is right and well defined. The last pass is one run, and its printed state at a skipped step is its state after the step before. RAN: for all 482 + 480 removed steps, the stepped author's column read `None` before the step both in the pass that found it and in the last pass, so the two passes judged that input from the same start. Worth requiring by program (F-5).
Q4. Yes. sess_src/src/main.rs:181-197 draws op, author, variant, seq and failure before the skip test at :198; no branch draws again (:204-229); `fail_at` is drawn per schedule at :180; time is `t(100 + k)` at :203. A skipped step prints op "skipped" (:199), and fp_compare compares kept steps only, so that does no harm.
Q5. Nothing of F1's own property is left uncovered by the removal: Rule C judges each removed step by the whole printed state, which is stronger than `peer(author)` before = after. The brief's second F1 kind (join `Ok` after a refused `Gap`) is still exercised, now as equality. RAN: 99 / 89 kept `join` steps answered `Ok` after a removed input of the same author, and 5 / 6 events accepted after such a join. Candidate point 8 misstates what is not covered and leaves out the real limits (F-3).
Q6. Rules A, B, C and point 6 are jointly met by the DIAGNOSTIC figures. RAN Rule B on the seat's files: 0 empty-chain columns in pass6-7 and pass5-19 (control: 2,091 in each pass 1); skip set of the last pass = union of found files (482, 480); no step found twice. Two faults remain: point 7 gives no answer for a control that does not fire or for point 6 failing (F-4), and point 1's "no new rule" sits against Rule A (F-2).
Q7. As worded, not implementable. A head-only plant cannot be "of class F1-join" after the fixed point (RAN, F-1). Also, a plant placed in a no-failure schedule is satisfied by the no-failure counter alone (RAN, F-1/F-2).

## Findings

**F-1. HIGH. Point 5's new control cannot happen as worded.** RAN + READ.
Rests on scripts/sdiff.py:35-37 (`diverged` only when the base column == EMPTY and the head's is None), :55 (F1-join needs `X in diverged`) and :64 (F1-after-join needs `joined`, which only F1-join sets). After the fixed point the base has no EMPTY, so no head plant can be counted F1-join. RAN (an/chk5.py): head plant `join` Replay -> `Ok` + joined column + 1 record at seed 7 schedule 0 step 2 and at seed 19 schedule 0 step 4 gives F1-join 0, UNATTRIBUTED 1. A seat reading "of class F1-join ... reported as a FAIL under Rule A" literally gets an unattributed FAIL, not a Rule A FAIL. It either records a control "not as ruled" or stops a fourth time. Also, schedule 0 has no injected failure (every fifth, main.rs:180), so there any plant also fires the no-failure counter. A control can then pass without its own check firing.
REPLACE BLOCK
OLD:
add one more: a planted head change of class F1-join at a KEPT step must now be reported as a FAIL under Rule A.
NEW:
add one more: in a copy of the head's output, at a KEPT `join` step whose base (last pass) answer is `Err(Receive(Replay ..))` and which is equal at base and head, set the head's answer to `Ok`, that author's column to a joined chain and the record count one higher (the shape F1-join had before the fixed point). Required: exit 1, with the counters quoted. Expected: UNATTRIBUTED kept 1 and F1-join 0, because the base holds no empty chain and every F1 class of `sdiff.py` needs one (`sdiff.py:35-37, 55`; Friday's second reader ran this plant through your `sdiff.py` at seed 7 schedule 0 step 2 and seed 19 schedule 0 step 4: F1-join 0, unattributed 1). F1-join 1 with exit 1 also satisfies it. For every control of this point and of Rule B, the record names the counter that fired. A control that fires only through the no-failure count (any plant in a schedule with no injected failure does that) does not count: place it in a schedule with an injected failure, or show its own counter fired as well.

**F-2. HIGH. Rule A is not in the comparer's exit code, and the seat may read adding it as a second correction of rule F1 (brief §6, which forces a STOP).** READ + RAN.
Rests on scripts/fp_compare.py:31-32 (exit 1 only for unattributed kept, removed answer, removed state, no-failure differences; F1 counts are printed, not tested) and brief line 176 ("a rule found wrong after a run may be corrected ONCE ... a second fault in the same rule is STOP"). Rule F1 has already been corrected once (STATUS line 252). RAN (an/chk6.py): an EMPTY planted in the base at a kept step where the head column is None gives F1-empty 1, UNATTRIBUTED 0. Today that exits 0 unless the plant happens to sit in a no-failure schedule. Candidate point 1 also says "(no new rule)" while Rule A changes what an F1 count means.
REPLACE BLOCK
OLD:
Kept steps are compared against the base's LAST pass by the per-step rule as it stands (no new rule).
NEW:
Kept steps are compared against the base's LAST pass by the per-step rule as it stands, and Rule A below is applied to its output.
REPLACE BLOCK
OLD:
A non-zero F1 class at a kept step is a FAIL of the strict set, not an attributed difference.
NEW:
A non-zero F1 class at a kept step is a FAIL of the strict set, not an attributed difference. This is the coordinator's rule, applied to `sdiff.py`'s output as it stands: the comparer exits 1 when any F1 class at a kept step is above 0. It is not a correction of rule F1 under brief §6 and is no ground for a STOP of its own. (Every F1 class of `sdiff.py` needs the author's column to read the empty chain at the base, `sdiff.py:35-37, 52-63`. So once Rule B holds, an F1-shaped change at a kept step is counted UNATTRIBUTED, which fails too.)
REPLACE BLOCK (Rule B's control, so that it also proves Rule A's exit code)
OLD:
(a control: one planted empty chain in a copy of the last pass's output is reported).
NEW:
(a control: in a copy of the last pass's output, at one KEPT step of a schedule with an injected failure, where that step is equal at base and head and the head's column for an author reads `None`, set the base's column to `Some((None, None, 0, None))`. Required: the no-empty-chain check names that schedule and step; the comparer counts F1-empty 1 and UNATTRIBUTED 0 at kept steps, and exits 1 through Rule A's check; quote all three).

**F-3. MEDIUM. Point 8 would make the seat write an untrue sentence, and it leaves out the real limits.** READ + RAN.
"what it cannot show ... a head change in how a refused first input affects LATER steps" is false for this procedure. The head runs WITH the input, the base WITHOUT it, and every later kept step must be equal. A head that keeps anything from a refused input differs at a later kept step; that is exactly what the procedure shows (fp_compare.py:17-27). What it really cannot show:
- two injected failures in one schedule (strict mode allows at most one, main.rs:180-197; only the compounding set's first-difference rule covers that);
- refusal classes the generator never reaches;
- anything below the harness's resolution. Answers are compared by variant name only, the Debug text cut at `{` and to three levels (main.rs:79-90). State is a projection: per author (top event, top checkpoint, log length, anchor seq), plus record, evidence, conflict and heads-seen counts (main.rs:92-115), not stored bytes.
RAN (an/chk2.py) on the removed steps: head answers only `Gap` (452 / 459) and `Store(Unavailable)` for events (12 / 8), and `Store(Unavailable)` for checkpoints (18 / 13). The F1 classes "bad signature, a full seat, another session" (brief line 141) are never generated. Wrong author and non-member are refused in `chain_for` before any insert (base session.rs:1721-1726), so they leave no chain at either. Those classes rest on `tests/aun_chain.rs` only. Also, the brief's second F1 kind ("a later join_author Ok where the base said Replay", line 187) now appears as equality, not as a difference. Without that sentence the check may read "F1-join 0" as "never exercised". RAN: 99 / 89 kept joins `Ok` after a removed input of the same author, and 5 / 6 events accepted after such a join.
REPLACE BLOCK
OLD:
8. **In the READY record, in plain words:** what the strict comparison is (the base re-run, repeatedly, without the inputs F1 concerns); the share of steps removed per seed (removed over total), since every removed step is compared for its answer and state only and its later effect at the base is not exercised; what it cannot show (a head change that appears only in a state the base can never reach; a head change in how a refused first input affects LATER steps, which the compounding set's first-difference table is the cover for, ADDENDUM-2 point 2); and that the procedure was written by the seat, diagnosed by the seat before it was ruled, and ruled after a second read.
NEW:
8. **In the READY record, in plain words:**
   - What the strict comparison is: the base re-run, repeatedly, without the inputs F1 concerns, against the head run with them. A head that keeps anything from such an input therefore differs at a later kept step.
   - The share of steps removed per seed (removed over total; on your files 482/5600 and 480/5600). Each removed step is judged for its answer and state only.
   - The brief's second F1 kind (a later `join_author` `Ok` where the base said `Replay`) now shows as equality, not as a difference. Give the count of kept `join` steps answered `Ok` after a removed input of the same author, and of events accepted after such a join (on your files 99 and 5 at seed 7, 89 and 6 at seed 19).
   - Which refusal classes the removed steps reached (on your files: `Gap` and a failed put for events, a failed put for checkpoints). A bad signature, a full seat and another session are not generated, and rest on `tests/aun_chain.rs`. A wrong author and a non-member are refused before any chain is made.
   - What it cannot show: a head change that appears only in a state the base can never reach; the effect of two injected failures in one schedule, which only the compounding set's first-difference rule covers (ADDENDUM-2 point 2); anything below the harness's resolution. Answers are compared by variant name (the text before `{`), and state by each author's (top event, top checkpoint, log length, anchor) and four record counts, not by stored bytes.
   - That the procedure was written by the seat, diagnosed by the seat before it was ruled, and ruled after a second read.

**F-4. MEDIUM. Point 7 gives no answer for two outcomes.** READ.
A control of point 5 (or Rule B) that does not fire, and a no-failure schedule that differs at a kept step (point 6), are both FAILs with no ruled reaction. Tonight a ruling with a gap of this kind stopped another seat.
REPLACE BLOCK
OLD:
7. If any of Rules A to C fails at either seed: `STOP Q4 AGAIN` with the step, both answers, both states. You write no new rule.
NEW:
7. If any of Rules A to C, point 6, or a control of Rule B or point 5 fails at either seed: `STOP Q4 AGAIN` with the step, both answers and both states (for a control that does not fire: the control, its plant and the counters printed). You write no new rule.

**F-5. LOW. Point 1 does not define "empty chain" or "new removal", does not pin the comparison point by program, and the fixed-point driver is not saved.** READ + RAN.
The definition the DIAGNOSTIC used is snorm.py:12-22 (answer `Err(` and a column newly reading `Some((None, None, 0, None))`). That matches the code's own test for an unused chain (head session.rs:1782-1796), since `top_head` includes the slot head (received.rs:290-293). RAN (an/chk3.py): stepped author's column `None` before every removed step in both the finding pass and the last pass: 0 exceptions of 482 / 480 (control: 164 / 169 later-found steps had a non-None column before them in pass 1). Searched the 29b406 folder (*.py, *.sh, *.log, *.txt) for `ctl-kept`, `found1`, `pass1-`: only diffs/fixpoint/fp_summary.txt holds them. The script that ran the passes and planted the controls is not on disk (positive control: the same search pattern style finds `fp_compare` in fp_compare.py).
REPLACE BLOCK
OLD:
1. **The procedure.** The removal is repeated until a base pass leaves no new empty chain.
NEW:
1. **The procedure.** A step is removed when, in a base pass, its answer is `Err(..)` and after it a peer column reads `Some((None, None, 0, None))` (an empty chain) that it did not read after the step before (your `snorm.py` test). The removal is repeated, each pass skipping every step removed so far, until a base pass removes no new step.
REPLACE BLOCK
OLD:
and (state) the head's state after refusing against the base's last-pass state at that point.
NEW:
and (state) the head's state after that step against the state the last pass prints at that skipped step (its state after the step before). Show by program, per seed, that for every removed step the stepped author's column read `None` before that step both in the pass that found it and in the last pass (Friday's second reader counts 0 exceptions of 482 and of 480 on your files). Before READY, save the script that runs the passes and the script that plants the controls in your scratch `scripts/` folder; today only `fp_compare.py` is there.

**F-6. LOW (no change to the ruling's rules; recorded so the check can attack it). Q1 in the code.** READ.
- Base `receive`: chain_for inserts at :1727-1730 before `prepare` (:1758), `seat_room` (:1767) and `write` (:1790); any `Err` after :1757 leaves the empty chain. Head: `receive` / `receive_head` wrap the old bodies and call `drop_unused_chain` (head :1765-1797, :1904-1913). It removes only the `peers` entry, only when the chain was fresh, the call refused, and the chain unused.
- F2: the base's `self.write(..)?` (base :1510-1517) and the head's `match w` (head :1525-1545) both leave `self.conflict` None on a failed write.
- F3 receive / receive_head: `keep_evidence` (head :1200-1209) only changes the answer; `store_evidence` pushes into `self.evidence` only after a successful write (base :1184-1192).
- F3 heads_seen: base `?` at :1992-1994 and :2034, head `refuse` at head :2072-2083 and :2116-2122. Both stop at the same failing write and keep what earlier writes stored. `write` accounts only after `put` succeeds (base :1018-1027).
- `join_author` is unchanged (base :1815-1838, head :1873-).
- The outsider (identity 5) is not printed (main.rs:93, ids 2..5), but chain_for refuses it at :1724-1726 before any insert, so nothing hidden accrues.
So no state besides the per-author chain differs after a refused input. Note: "F2 and F3 leave the stored state as it was" is loose (an earlier evidence write in the same heads_seen call persists), but it persists at both, which is all the procedure needs.

**F-7. LOW (no change).** Rule A's F1 = 0 requirement is implied by Rule B plus the classifier (F-2's reason). Keep it as a stated check; it costs nothing once the exit code carries it.

## What I read
- Whole: the candidate; STATUS lines 244-499; ADDENDUM-2; ADDENDUM-3; scripts fp_compare.py, snorm.py, sdiff.py, sdiff_controls.py, session_controls.py, sstrict.py; sess_src/src/main.rs; diffs/fixpoint/fp_summary.txt, ctl-kept-7.txt, norm-fix-7.txt.
- In part: brief lines 130-219 (F1-F3, §5-§7 incl. line 187); session.rs base 1000-1210 and 1700-2070; the head's diff against base for session.rs; received.rs 280-300 and 530-545; diffs/norm-7/19 via STATUS only; acc-7.txt (first lines).
- Not read: sdiff_controls' outputs on disk, norm-19.txt, the ctl-*.jsonl contents (used only through the seat's summaries), chain.rs, tests/aun_chain.rs, the redactor material.
