ADDENDUM-2 to the AUDIT-NOTES brief: the coordinator's answer to STOP Q4. From Friday, 2026-12-12. NOT second-read. A fault you find in it is a `STOP Q4 AGAIN` with the fault named.

What Friday read: your STATUS section "STOP Q4" (lines 292 to 298) and the brief's line 187 ("Session differential ... allowed differences F1 ..., F2/F3 ... 0 unattributed"). Your counts (541 schedules with a difference, 322 + 335 later steps) are your claims; `diffs/sdiff_breakdown.txt` was NOT read by Friday.

## The answer: (c) AND (a) together. No third version of the per-step rule.

Why: the brief's "0 unattributed" was written for differences that do not compound; with several injected failures in one schedule they do, and that is the coordinator's gap, not yours. (a) alone would stop comparing every step after the first difference, so a change that shows only late in a schedule could pass unseen. (c) keeps a set where the strict per-step rule can hold. So both:

1. **The strict set (c).** Generate schedules with AT MOST ONE injected put failure each (same generators, seeds printed; at least as many schedules as today's set, and every step kind that can fail gets the failure in some schedule: say by program which kinds were covered and how often). Per-step rule as it stands after your one correction, unchanged. **Required: 0 unattributed.** A schedule with no injected failure must show 0 differences of any kind. If the strict set still has an unattributed step, that is `STOP Q4 AGAIN` with the step, the two answers and the two states; you write no new rule.
2. **The compounding set (a).** Today's multi-failure schedules stay in the record, judged per schedule: the FIRST differing step must be attributed by the existing rules (required: 0 schedules whose first difference is unattributed); the later steps are reported "after an attributed divergence", as a table by class (step kind, base answer to head answer, count), not graded step by step. In your READY record say in plain words that these later steps were NOT compared by rule, and give the three classes you named with their counts.
3. **Controls, each must fire:** in the strict set, a planted change at the head side of one answer that is none of F1, F2, F3 is reported unattributed; in the compounding set, a schedule whose first difference is not F1, F2 or F3 fails. Quote both.
4. **Words.** Nowhere write "0 unattributed" of the session differential without the set it is true of. One BACKLOG line (append only) if you think a later lane should build a comparer that carries state forward.
5. Everything else of the brief and of ADDENDUM-1 stands. Nothing under `crates/` changes for this.

The check brief for this lane will be told of this addendum and will make the strict set again with its own seeds.
