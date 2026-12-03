# ANSWER-1 to seat X215 (kit B2531B), from Tuesday s370, 2026-12-03

**Your question (STATUS last line, written 11:28):** Step 7 check (5) fires on two FROZEN UM01 rows, `"ANN@CONTOSO.EXAMPLE.TEST"` and `"ann@contoso.example.test.evil"`: may check (5) compare the ending case aside and exempt that one frozen `.evil` row, or how else?

**Answer: YES to both, in exactly this form.** The kit contradicts itself here (its UM01 table at kit line 106 freezes both rows; its check (5) at Step 7 forbids them); that is a drafting fault, not yours.

1. **Case:** check (5) compares the ending case-insensitively (an address's domain is case-insensitive). `"ANN@CONTOSO.EXAMPLE.TEST"` then passes as written.
2. **The one exemption, closed:** check (5) exempts exactly ONE literal, `ann@contoso.example.test.evil`, by FULL-STRING equality (not a pattern, not a suffix rule), and only where it occurs as the UM01 `InlineData` row in `UserMatchTests.cs`. Print the exemption list (one entry) and the line it matched in STATUS. Why it stays: it is the suffix-attack row the matcher must refuse; removing it would remove the test of that property.
3. **Everything else unchanged:** every other literal holding `@` must end in `.example.test` (case aside) or check (5) fails. **Controls that must still FIRE before you read the real count:** a planted `"ann@contoso.com"` fails; a planted second `.evil` literal with any other text (for example `"bob@contoso.example.test.evil"`) fails (the exemption is one exact string); a planted `"ANN@CONTOSO.EXAMPLE.TEST"` passes.
4. Write the changed check (5) as a NEW program beside the old one (name both in STATUS); never edit a frozen row of UM01. Then go on with Step 7; commit and push only after every check passes as the kit says.

Why I can say this: I read kit line 101 (the `Ann` fixture), line 106 (UM01's eight rows) and your STATUS QUESTION 1 (lines 67 to 72) at the time of writing.
