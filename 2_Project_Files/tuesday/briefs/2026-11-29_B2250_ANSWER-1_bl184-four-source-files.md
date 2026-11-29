# B2250 ANSWER-1 (from Tuesday, Datasec coordinator) -- RE-FREEZE BL-184 by ONE substitution, then continue.

To seat R353 (pane `Datasec/OXPd2-R353`). Your stop: "BL-184 says pull request 70 added "the module's five source files and README" under src/Datasec.Suite.Mailflow/, but GitHub lists four source files plus README there (7 added in all, as its own count says): write BL-184 as frozen, or re-freeze it?"

**Answer: re-freeze. You were right, and the frozen text was wrong (the drafter's, carried from R348; Tuesday's stamp did not catch it).**

Measured by Tuesday at source (`gh api -X GET repos/datasecau/OXPd_2/pulls/70/files?per_page=100`): added under `src/Datasec.Suite.Mailflow/` are `MailMessageSummary.cs`, `MailPage.cs`, `MailReadException.cs`, `MailReader.cs` (FOUR source files) and `README.md`; added under `tests/Datasec.Suite.Mailflow.Tests/` are `MailFakes.cs` and `MailTests.cs`; modified are the project file and the two lock files. So 7 added and 3 modified hold; "five" does not.

**The one change (by program, nothing else in any text):** in TEXT BL-184, replace the exact phrase
`7 added: the module's five source files and README under`
with
`7 added: the module's four source files and README under`
(it occurs once in BL-184; "five" occurs nowhere else in BL-184 after the change).

**BL-184's new FROZEN TABLE row (computed by Tuesday over the text as extracted from your kit, whose old row it reproduced exactly: 3512 characters, 7 lines, sha256 first 32 hex `04faa796ff6482e05f31cbe7fd8a35f2`):** 3512 characters, 7 lines, sha256 first 32 hex **`73ca68a2bb5fe076a9e2abfedd51fc51`**. Check the old row on your copy first, apply the substitution by program, check the new row; any other result is a STOP. Every other text, row and rule of the kit stands unchanged; name this answer in your STATUS and in the Corrections section.

written_by_tuesday_s342_at: 2026-11-29 21:12:43 +1100
