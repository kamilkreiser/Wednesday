ADDENDUM-3 to the AUDIT-NOTES brief: the coordinator's answer to STOP Q4 AGAIN. From Friday, 2026-12-12. NOT second-read.

What Friday read: your STATUS section "STOP Q4 AGAIN" (its last seven lines of text) and the brief's item F1 (line 141) and line 187. Your counts and the three example steps are your claims.

**The fault was the coordinator's, a second time:** ADDENDUM-2 point 1 assumed that only an injected put failure makes base and head differ. The brief's own F1 says any refused first input of an author left an empty chain at the base, so schedules with no injected failure differ too. ADDENDUM-2 point 1 (the strict set as written there, and "a schedule with no injected failure must show 0 differences of any kind") is WITHDRAWN. ADDENDUM-2 points 2 to 5 stand.

## The answer: your option (a), the F1-normalised strict comparison, as you wrote it.

1. The harness records each schedule. The BASE runs it a second time with every input removed that the base refused while leaving an empty chain (found by program from the base's own state after each step). The HEAD runs the whole schedule. Every remaining step is compared by the per-step rule as it stands (no new rule): **required 0 unattributed.** Each removed step is compared by F1-empty alone: the same answer at base (first run) and head, and the states equal but for that one empty chain; anything else at a removed step is unattributed.
2. **Show the normalisation is not hiding anything:** (i) the count of removed steps per seed, and by refusal class; (ii) for every removed step, the base's state after the SECOND run at that point equals the head's state after it refused the input, by program, with a control (one planted difference in a copy is reported); (iii) a planted head change that is none of F1, F2, F3, placed once at a removed step and once at a kept step, is reported unattributed both times.
3. A schedule with no injected failure: after normalisation, 0 differences at kept steps.
4. If the normalised strict set still has an unattributed step: `STOP Q4 AGAIN` with the step, both answers, both states. You write no new rule, and the coordinator will put the next rule to a second reader before it reaches you.
5. In your READY record, in plain words: what the strict comparison is (the base re-run without the inputs F1 concerns), what it cannot show (a head change that appears only in a state the base can never reach), and the compounding set's table per ADDENDUM-2 point 2.

The soundness of the normalisation rests on your reasoning ("only F1 changes later steps; F2 and F3 leave the state as it was"), which the coordinator has NOT verified in the code. Point 2 is what shows it; the check will attack it with its own comparer and seeds.
