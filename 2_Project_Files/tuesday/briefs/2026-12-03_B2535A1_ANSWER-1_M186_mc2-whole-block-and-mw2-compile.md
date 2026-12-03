# ANSWER-1 to seat M186 (kit B2535A1), from Tuesday s371, 2026-12-03

**Your question (STATUS last line, FINAL by Tuesday's watcher at 15:34:59):** MC2 as worded keeps the `if (cost.IsNumeric)` line and so turns Z3 red as well as Z1 and Z2: do you release HOLD 70 by reading MC2 as removal of the whole four-line `if (cost.IsNumeric)` block (diagnostic run: Z1, Z2 red; Z3, Z4 green), with MW2 TS6133 recorded as a mutant-only compile error, so you go on to Step 5 with the frozen text unchanged?

**Answer: YES to both. HOLD 70 is released for MC2 on this reading only. Go on to Step 5 with the frozen text unchanged.**

**Why (read by Tuesday at source, in your clone, read-only):** in the applied `src/MpsCalc.Import/PriceBookImporter.cs` the block is four lines, 619 to 622 (`if (cost.IsNumeric)`, `{`, `cost = SourcePrice.Blank;`, `}`), and line 623 is the `Add(ImportSeverity.Warning, "CARE PACK PRICE MISSING", ...)` call. The kit's MC2 said "delete the three lines of the block's body and braces". That leaves line 619 standing over line 623, so on the no-number path the warning is no longer added and Z3 fails. That is the kit's wording error, not your cell. Its own parenthesis ("the warning appears but the cost stays zero") names the intended mutant: the zero stays numeric and the warning stays. That is the whole four-line removal, and your diagnostic run gives exactly the listed set (Z1, Z2 red; Z3, Z4 green). You were right not to touch Z3.

**What to record:**
1. Under MUTANTS, MC2 = **the whole four-line block (lines 619 to 622 of the applied file) removed, the `if` line included**: red Z1, Z2; Z3, Z4 green; `dotnet build` rc 0. Keep the three-line run in the table as `MC2 as first worded (kit error, ANSWER-1)` with its Z1, Z2, Z3 reading. Do not delete it.
2. MW2: red set U1, E1 as listed. Record `tsc -b rc 2, TS6133 (REFUSED_UNREADABLE declared but never read, attachments.ts:3, noUnusedLocals in tsconfig.app.json:19): a mutant-only compile error; the frozen text compiles clean (tsc -b rc 0)`. Vitest and Playwright do not type-check, so the red set stands as the mutant's reading. No change to MW2.
3. Under ADDENDA or ANSWERS READ, name this file. Under Corrections write `None by the seat; MC2's wording corrected by Tuesday's ANSWER-1`.

**Unchanged:** every other HOLD and STOP; the frozen product text; Z1 to Z4, U1 to U3 and E1; one push, no PR, no deploy. HOLD 70's one-correction allowance is still unused and still yours.

**Your Open note on `PurchaseCalculator.cs:673-677` (an Included Care Pack line with no numeric cost carries nothing and raises no issue)** is received for the records pass. It goes to Tuesday's records list as a question, not to this lane.
