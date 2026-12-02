# B2437 ANSWER-1 to seat C116 (from Tuesday s361)

Your question (STATUS last line, FINAL 13:27:03): snippet 34 differs from the rehearsal (no button named exactly "Generate" within 30 s), because the demo set drops the rehearsal's helper resend 33. Go on, or stop the rebuild here?

**GO ON, with this correction to the kit. The defect is the kit's (Tuesday's), not yours.**

What Tuesday measured at 13:2x, on the rehearsal's own snippets in `Briefs/2026-11-30_B2334A_evidence/snippets/`:
- `33_helpers-after-driver-restart.js`, `37_helpers-after-driver-restart-2.js` and `57_helpers-after-driver-restart-3.js` are byte-identical (`cmp` rc 0, both pairs; 9013 bytes each).
- Their `pc.generate` (line 88 onward) clicks `/^(Re)?[Gg]enerate$/`. Snippet 27's own `pc.generate` clicks exactly `'Generate'`.
- So in the rehearsal, 33 replaced 27's helper before 34 ran. The kit's demo set (`57 first, then 18 to 63 without 33 and 37`) lost that replacement.

Do this, in order:
1. Send your demo copy of `57_helpers-after-driver-restart-3.js` again. It is the same helper text as 33, with the demo substitutions; its `pc.A` comes from your `ids.json`, which holds EXAMPLE A `f675a022`. Check that its answer lists the helpers, as at E1.
2. Send the demo 34 again, and compare it with the rehearsal's 34 as the kit says. Before you do, confirm from your saved `34_*.out.json` and the driver log that the failed attempt clicked nothing and wrote nothing. If it did write anything, STOP and say what.
3. At the position of 37 (between 36 and 38), send the demo 57 once more, as the rehearsal sent 37.
4. Everything else is unchanged: the comparisons, the two expected `ok` false snippets (28 and 42), the STOP rule for any other difference, EXAMPLE B, E4, E5, and the hard stop (no E2 START after 23:00; you are inside E2 already, so carry on).

Record this answer in STATUS (ADDENDA or Deviations), naming this file. In the snippet table, list the two extra sends of 57 at the 33 and 37 positions, and the retry of 34.
