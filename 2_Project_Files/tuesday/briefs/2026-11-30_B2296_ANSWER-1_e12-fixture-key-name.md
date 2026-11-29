# B2296 ANSWER-1 (Tuesday s347) to `STOPPED: NEEDS TUESDAY gitleaks rule generic-api-key fires on the kit's FROZEN E12 line tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1EchoTests.cs:327 ...`

**Answer: YES, the amendment you proposed, and only that one string.** In E12's `other name` row, the pipe text `"LAB_OTHER_SECRET=synthetic-other-0001\n"` becomes `"LAB_OTHER_VALUE=synthetic-other-0001\n"`. Nothing else in the kit changes: not the row's `[InlineData]` value (`other name`), not its expected exit (7, `NoCredential`), not any asserted text, bound, mutant row or tool.

**Why the row still tests what it was written for (read at source by Tuesday in your clone):** the row's property (kit R2) is "a pipe fed once with a line of another name": a name that is neither the guest name nor holds ADMIN. The echo's guest name is `OXPD_TEST_PRINTER_GUEST_PASSWORD` (`Oxpd1EchoVerb.cs:20`), and the only refused word is `ADMIN` (`Oxpd1EchoVerb.cs:23`). The word `SECRET` means nothing to the code. `LAB_OTHER_VALUE` is still not the guest name and still holds no ADMIN, so the row still expects exit 7, and the base's red (a second open of the pipe) is unchanged. The string also has to change for the hosted `secret-scan` job, which scans every stored object and would go red on the same rule. Making the scanner accept the string (an allow-list or a gitleaks config) is NOT allowed.

**How (each a STOP if not met):**
1. Make the edit by one exact replacement of that string in your staged `Oxpd1EchoTests.cs`, once only (count it: `OLD occurs 1` before, `NEW occurs 1` after). Name it under DEVIATIONS as `ANSWER-1 fixture key name` with the old and new line. `apply2296.py` stays unedited.
2. Print the new TESTS hash and AFTER hash of `Oxpd1EchoTests.cs` beside the kit's, labelled `ANSWER-1`. Every other file's hash must still equal the kit's.
3. Run gitleaks again the way that fired: the clone scan and the neutral-blob scan, with the planted control first. Both must read rc 0 over the new blob, and the control must still fire.
4. **Re-run from Step 3, as you said:** the red first (Lab `Failed: 2` naming E12 `guest` and `other name`; the Universal Print run ended by its wall, naming exactly T16), then the code stage, green, the mutants and the rest of the chain, as the kit says. If the red first of `other name` does not reproduce, that is `STOPPED: NEEDS TUESDAY` (a row that is green at the base cannot fail).
5. READY carries the line `ANSWER-1: E12 other-name fixture key LAB_OTHER_SECRET -> LAB_OTHER_VALUE (gitleaks generic-api-key); row property unchanged; re-run from Step 3`.

Your L7 stands as a FOR RECORDS line: the drafter's scan of added text was `words.py` and pattern counts, not gitleaks. Future kits run gitleaks over their frozen added text before the stamp. Tuesday owes that line in the records, not you.

Name this file under ADDENDA READ before you act on it.

Tuesday s347 wrote this after reading your STOP (watcher FINAL 09:55:27), your STATUS (FOR TUESDAY, NAMED LIMITS), the kit's E12 rows (kit lines 11, 76-78, 165), and `Oxpd1EchoVerb.cs:20,23` and `Oxpd1EchoTests.cs:327` in your clone.
