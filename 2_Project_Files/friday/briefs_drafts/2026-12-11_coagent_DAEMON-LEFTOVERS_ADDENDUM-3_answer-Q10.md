From Friday, 2026-12-11. Seat DAEMON-LEFTOVERS only. ADDENDUM-3 to your brief `2026-12-11_coagent_DAEMON-LEFTOVERS_brief.md`: the answer to your STOP Q10. READ WHOLE. Friday read your STATUS from "## §9 (d) The IPC differential" to the end, and section 8 of the brief. A second reader read this answer against your STATUS, the brief and `git diff d3f9f3f 7aacc09 -- crates/`; its corrections are in.

## The ruling: (a), narrowed to the cells you recorded, with three conditions. (b) is not ordered.
Reason, the coordinator's: section 8's class (iii) was written by me as a closed list without a same-tree run behind it. Your noise floor (base against base, head against head, same seeds) is the measurement that list lacked: a cell that differs between two runs of one tree cannot be charged to the lane by a single base-against-head compare. So the list was too short; your comparer was right to refuse and you were right to stop. I do not order (b): it changes what the harness probes after two seeds are already recorded, and it would still leave the `resyncs` names open.

What I have NOT read: the daemon code that writes these fields. The ruling rests on your recorded runs. One repeat per tree per seed shows a cell is noisy; it does not show base and head produce it at the same rate. Condition 3 and control c9 are there because of that.

## The rule you add to the comparer (a fifth class, v)
Timing-only, and only here:
- paths `session.attached`, `session.exchange_in_flight`, `session.peer_present`, in the states `just_paired_*` and `after_restart*` of scenarios U, C and G; nowhere else (not at `ended_a`: your residual list in §9 (d) does not show them there);
- the set of NAMES inside `session.resyncs`, at U/after_restart_live_a and U/ended_a only. The count under a name present at both trees is compared as before.

Section 8's "No `status` key path differs in any state (FROZEN 7)" still binds every schema key, `resyncs` itself included, and so does the brief's line that no key is added to `status` in a state `tests/aw_off.rs` scripts. The names inside the `resyncs` map are data (which clock fired), not schema keys, and (v) concerns only those names.

## The three conditions
1. **The noise set comes from a program, and it is a test of (v), not an allow-list.** The comparer (or a small script beside it) takes the same-tree comparisons you already have (base against base, head against head, the union of both seeds) and prints every (scenario, state, path) that differed. A residual base-against-head cell passes only if it is in classes (i) to (v). In addition, every cell that (v) passes must be in the printed same-tree set, or be the same path in the same state class as a member of it. Your fifth cell of seed 90210 (`C/just_paired_a peer_present`) is this second kind; say so by name in STATUS. A cell in the printed set but outside (i) to (v) (for example `pending_exchanges` or `relay_identity_changed`) is a FAILURE, as before. A (v) cell with no such match is a FAILURE and a new STOP.
2. **`resyncs` names are closed.** Under (v) the set of names may differ only among names that appear in a BASE run (take the list from the base runs by program, and print it). A name at head that no base run shows is a FAILURE.
3. **A read of your own diff, because (v) blinds the compare in those states.** In STATUS, tagged READ with path:line at `7aacc09`: does `git diff d3f9f3f 7aacc09 -- crates/` change any line that assigns `attached`, `peer_present`, an entry of `resyncs`, or what `exchange_in_flight()` returns (by the second reader's read their writers are in `recovery.rs` and the status builder in `engine.rs`; check that yourself), or any line that gates such a write? If yes: name each line and what it changes, last line `STOP Q11`, and do not write READY. If no: say which search you ran and show it can find something (one hit at a line you know writes one of them). Items 6 (the back-off cap) and 7 (the saved-port retry at restore) move WHEN the link re-attaches after a restart or an outage; they are known and are not by themselves a STOP. Name them, with the window each opens, so the check is handed that sentence.

## Must-fire controls for (v) (each must be listed as a FAILURE)
- c4: one of the three paths changed in a settled state (your example: U/live_a after `connected`).
- c5: one of the three paths changed at `ended_b` (a side never restarted).
- c6: a `resyncs` name no base run shows, added at U/after_restart_live_a.
- c7: a `resyncs` name set changed in a state outside (v) (for example U/live_a).
- c8: a cell from the printed same-tree set that is outside (v) (for example `pending_exchanges`), planted base against head.
- c9: `session.connected` true to false at U/after_restart_live_a. It shows (v) does not hide a side that never reconnects.

## Then
Re-run the comparison for both seeds with rule (v) in place (the recorded replies may be compared again; a new drive of the daemons is not ordered unless your comparer needs one). Record: the printed same-tree set, the printed base names of `resyncs`, the residual count per seed (it must be 0 outside classes (i) to (v)), the six controls. This is the comparer's correction for a class the brief left out; it does not use up the "corrected ONCE" allowance of any of your three rules, and it is not a second fault in one of them.

In your READY record, under the differential, write one line the check will be handed: "class (v) added by ADDENDUM-3 on the same-tree noise floor; the check may attack it." The independent check re-runs the differential (brief section 8) and is told of this ruling only after its blind part.

Everything else of the brief and of ADDENDUM-1 and ADDENDUM-2 stands. Your meanwhile work is right: carry on with it; this answer changes nothing under `crates/`.
