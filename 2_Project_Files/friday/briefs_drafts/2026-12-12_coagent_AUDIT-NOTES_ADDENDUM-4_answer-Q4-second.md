ADDENDUM-4 to the AUDIT-NOTES brief: the coordinator's answer to STOP Q4 AGAIN (second). From Friday, 2026-12-12. SECOND-READ before it reached you (ADDENDUM-3 point 4).

What Friday read: your STATUS lines 420 to 499 whole (STOP Q4 AGAIN; your ADDENDUM-3 record with both result tables; STOP Q4 AGAIN (second) with its DIAGNOSTIC), the brief's item F1 (line 141) and the session differential's line (187). Your counts are your claims; Friday has run none of your scripts.

**Whose fault:** ADDENDUM-3 adopted the one-pass removal as you wrote it and said its soundness was not verified. The one-pass form was incomplete for the reason you give: a removed input makes a later input of the same author that author's first input in the second run. ADDENDUM-3 point 1 (one removal pass) is WITHDRAWN. Its points 2 to 5 stand, read against the procedure below.

## The answer: your option (a), the repeated (fixed-point) normalisation, with three conditions that are now RULES, not observations.

1. **The procedure.**
   - **What is removed.** A step is removed when, in a base pass, its answer is `Err(..)` and after it a peer column reads `Some((None, None, 0, None))` (an empty chain) that it did not read after the step before. This is your `snorm.py` test.
   - **The passes.** Each pass skips every step removed so far. Repeat until a base pass removes no new step.
   - **The head.** The HEAD runs the whole schedule once.
   - **Kept steps.** They are compared against the base's LAST pass by the per-step rule as it stands, and Rule A below is applied to its output.
   - **Removed steps.** Each is compared on two things:
     - its answer, against the base's answer in the pass that FOUND it;
     - its state: the head's state after that step, against the state the last pass prints at that skipped step (its state after the step before).
   - **Show by program, per seed:** for every removed step, the stepped author's column read `None` before that step, both in the pass that found it and in the last pass. Friday's second reader counts 0 exceptions of 482 and of 480 on your files.
   - **Before READY:** save the script that runs the passes and the script that plants the controls in your scratch `scripts/` folder. Today only `fp_compare.py` is there.
2. **Rule A: kept steps hold no F1 difference.**
   - After the fixed point the base never holds an empty chain, so no kept step may differ by any F1 class.
   - Required at kept steps: F1-empty 0, F1-join 0, F1-kind 0, F1-after-join 0, and 0 unattributed. The only classes allowed at a kept step are F2 and F3.
   - A non-zero F1 class at a kept step is a FAIL of the strict set, not an attributed difference.
   - This is the coordinator's rule, applied to `sdiff.py`'s output as it stands: the comparer exits 1 when any F1 class at a kept step is above 0. It is not a correction of rule F1 under brief §6, and it is no ground for a STOP of its own.
   - Why an F1-shaped change still fails: every F1 class of `sdiff.py` needs the author's column to read the empty chain at the base (`sdiff.py:35-37, 52-63`). Once Rule B holds, such a change at a kept step is counted UNATTRIBUTED, which fails too.
3. **Rule B: the fixed point is shown, not assumed.**
   - Per seed, the record gives the new removals per pass, down to a pass with 0.
   - It states by program that the base's last pass holds no empty chain after any step.
   - **Control.** In a copy of the last pass's output, pick one KEPT step of a schedule with an injected failure, where that step is equal at base and head and the head's column for an author reads `None`. Set the base's column to `Some((None, None, 0, None))`. Required, and quote all three:
     - the no-empty-chain check names that schedule and step;
     - the comparer counts F1-empty 1 and UNATTRIBUTED 0 at kept steps;
     - the comparer exits 1 through Rule A's check.
4. **Rule C: removed steps.**
   - Required: removed-step answer differs 0; removed-step state differs 0.
   - Comparing a removed step against the FIRST run's answer (your 64 + 49 `Reorder` against `Gap`) is NOT the ruled comparison. Record its counts in the READY record under their own heading, with the one-sentence reason (the first run's base then already held an earlier empty chain), so the check can see them.
5. **Controls.**
   - The controls of ADDENDUM-3 point 2 (ii) and (iii) run against this procedure, and each must fire (rc 1), as in your DIAGNOSTIC.
   - **Add one more.** In a copy of the head's output, pick a KEPT `join` step whose base (last pass) answer is `Err(Receive(Replay ..))` and which is equal at base and head. Set the head's answer to `Ok`, that author's column to a joined chain, and the record count one higher. This is the shape F1-join had before the fixed point.
     - Required: exit 1, with the counters quoted.
     - Expected: UNATTRIBUTED kept 1 and F1-join 0, because the base holds no empty chain and every F1 class of `sdiff.py` needs one (`sdiff.py:35-37, 55`). Friday's second reader ran this plant through your `sdiff.py` at seed 7 schedule 0 step 2 and at seed 19 schedule 0 step 4: F1-join 0, unattributed 1.
     - F1-join 1 with exit 1 also satisfies it.
   - For every control of this point and of Rule B, the record names the counter that fired.
   - A control that fires only through the no-failure count does not count; any plant in a schedule with no injected failure fires that count. Place it in a schedule with an injected failure, or show that its own counter fired as well.
6. **A schedule with no injected failure:** 0 differences at kept steps (ADDENDUM-3 point 3, unchanged).
7. **If anything fails at either seed** (any of Rules A to C, point 6, or a control of Rule B or point 5): `STOP Q4 AGAIN` with the step, both answers and both states. For a control that does not fire, give the control, its plant and the counters printed. You write no new rule.
8. **In the READY record, in plain words:**
   - **What the strict comparison is:** the base re-run, repeatedly, without the inputs F1 concerns, against the head run with them. A head that keeps anything from such an input therefore differs at a later kept step.
   - **The share of steps removed per seed** (removed over total; on your files 482/5600 and 480/5600). Each removed step is judged on its answer and state only.
   - **The brief's second F1 kind now shows as equality, not as a difference.** That kind is a later `join_author` `Ok` where the base said `Replay`. Give the count of kept `join` steps answered `Ok` after a removed input of the same author, and of events accepted after such a join (on your files 99 and 5 at seed 7, 89 and 6 at seed 19).
   - **Which refusal classes the removed steps reached.** On your files: `Gap` and a failed put for events, and a failed put for checkpoints. A bad signature, a full seat and another session are not generated; they rest on `tests/aun_chain.rs`. A wrong author and a non-member are refused before any chain is made.
   - **What it cannot show:**
     - a head change that appears only in a state the base can never reach;
     - the effect of two injected failures in one schedule, which only the compounding set's first-difference rule covers (ADDENDUM-2 point 2);
     - anything below the harness's resolution. Answers are compared by variant name (the text before `{`). State is compared by each author's (top event, top checkpoint, log length, anchor) and four record counts, not by stored bytes.
   - **Who wrote it:** the procedure was written by the seat, diagnosed by the seat before it was ruled, and ruled after a second read.

The check will build its own comparer and use its own seeds; nothing here is taken as shown until it has.
