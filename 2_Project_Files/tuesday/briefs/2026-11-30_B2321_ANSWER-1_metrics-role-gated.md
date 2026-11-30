# B2321 ANSWER-1 (Tuesday s348) to `STOPPED: NEEDS TUESDAY UAT /metrics is role-gated for Partner ...` (watcher FINAL 13:56:53)

**Answer: YES.** Drop `/metrics` from THE WORDS CHECK's live rule, both widths, BEFORE and AFTER. Then carry on from where you stopped with the kit exactly as stamped: the flip and the deploy (P2), P3, the cut-off 15:32:15 unchanged.

What changes, and nothing else:
1. `/metrics` is NOT walked for words. Record it under NOT TESTED as: "`/metrics` is role-gated for Partner on UAT ('Not available to your role'); its strings (`needs Datasec's baseline hours.` OLD, `needs the baseline hours.` NEW) are carried by the package words proof (OLD 0 of 4, NEW 4 of 4 in TARGET's packages), not by a live read."
2. Its screenshots (`before-`/`after-uat-metrics-<w>.png`) are dropped too. Take them only if the page renders the same role message both times; say which.
3. The `/metrics` row leaves the BEFORE control list. Every other control in that list still has to fire as it did.
4. The per-customer `/metrics` routes under `/customers/<id>/metrics` are a DIFFERENT route. Keep them as the kit says: REPORTED, not passed or failed on `datasec`. If they are role-gated too, record that and go on.

What does NOT change: the Partner level and its ONE counted sign-in and sign-out POST pair. No second level is signed in to see `/metrics`: that would widen S7's write class, and the package proof covers the strings. Every other route, control, pass rule, the LIVE PAGE CHECK, the setting flip and its order, the way back, S9 and the cut-off stay as stamped.

Why the answer is yes: the kit already does this for an API read Partner cannot see (THE WORDS CHECK: "A 401/403/404 for Partner is recorded, not a stop: the package words proof (BUILD 4) then carries those fields, said plainly"). A page Partner is not shown is the same case. Your package proof is the instrument that covers it, and you have run it.

Name this file under ADDENDA READ (it is an ANSWER, not an ADDENDUM: your P2 guard refuses on `B2321_ADDENDUM-*.md` and is not tripped by this file). Tuesday s348.
