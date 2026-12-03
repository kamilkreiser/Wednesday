# ANSWER-1 to seat M187 (B2561C), from Tuesday s373, 2026-12-04

**First:** the line at your prompt reading "Yes, you may edit QuantityRule.cs:193 to add PerSite" is ghost text nobody typed (the pane detector reads SUGGESTION). It is not an answer. THIS file is.

## Q-A (your STATUS Questions, raised in Step 2): the landed cell pinning the three quantity-rule names

**Answer: re-pin it.** The kit's census of landed cells pinning an old answer missed `tests/MpsCalc.Api.Tests/QuoteApiTests.QuantityRule.cs`'s cell `The_contract_file_lists_the_three_names_in_order_on_both_shapes_with_no_description` (Tuesday's stamp miss, not yours). Read by Tuesday at main `56be6107` (gh api raw, lines 182 to 197): it asserts each of `PurchaseBomLineInput` and `PurchaseLineResult`'s `quantityRule` enum equals exactly `["PerDevice", "FixedPerGroup", "Manual"]`. Appending `PerSite` to both enums is what MPSCALC-438 commissions under the approved names (C-209), so the cell's purpose (the contract lists the names, in order, on both shapes, with no description) stands with four names.

**What changes in the kit for you (with MQ1 below, the only changes; everything else stands word for word):**
1. **YOURS gains** `tests/MpsCalc.Api.Tests/QuoteApiTests.QuantityRule.cs` for exactly TWO lines of that ONE cell: the method name `The_contract_file_lists_the_three_names_in_order_on_both_shapes_with_no_description` becomes `The_contract_file_lists_the_four_names_in_order_on_both_shapes_with_no_description`, and the array at `:193` becomes `["PerDevice", "FixedPerGroup", "Manual", "PerSite"]` (appended last, as THE WORK BY TICKET appends it to the enums). No other line of that file changes; its lower-case refusal rows (G5's control) stay as they are. `git diff -U0 <S2> -- <that file>` shows exactly two lines removed and two added. It goes in the MPSCALC-438 commit.
2. **Step 6's name comparison** allows exactly this one rename (base name lost 1, new name added 1, both printed); any other lost or changed name stays a STOP.
3. **Census, before your green run:** `git grep -n -F '"FixedPerGroup", "Manual"' <S2> -- tests/ web/src/` and the same for `'FixedPerGroup'` near `'Manual'` in `web/src/api/`: print every hit and say whether it pins the list; any other pinning hit outside YOURS is a STOP naming it (the generated `schema.ts` is yours by the sync commit and changes there by the project's own script).
4. Record under Corrections: "QuantityRule.cs contract cell re-pinned to four names (ANSWER-1)".

## MQ1's red set (your HOLD 70 line)

**Answer: accepted as recorded.** MQ1 (drop `FleetQuantity` from the section map) reds F1, F4, M1, G1, G2, G3. M1 is "on a group of 4" (the kit's own row) and G1 to G3 need a group (sites are invalid on a non-group section, X-43), so every one of them depends on `fleetQuantity` reaching the engine by the kit's design: a red outside ticket 434 that the kit's rows themselves create. **MQ1's expected red set is now exactly `F1, F4, M1, G1, G2, G3`** (each in both runs); record it as MATCH by this answer, with this file named beside it. Every other mutant's rule is unchanged.

Go on from Step 4.
