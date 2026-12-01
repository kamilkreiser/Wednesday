GATE B2397: GO WITH FINDINGS @ 61a1027 on main 074cd37

Reviewed (read-only, gate G2, round 1 of 2): `2e0041d5..61a10278` (3 files, all M), judged from the diff, the rows file, the mutant logs and the hosted job logs. No build or test run here.

## Answers
1. Check on the posted text only: YES. `TeamsMessages.cs:220-223` cuts, then `IsPrintableAscii(cleaned)`; `cleaned` is what `MessageBody` sends (`:107-108`, `:124`). The cut tail is unchecked, pinned by M07 row 5 and mutant `mCheckBeforeCut`. Printable ASCII 0x21-0x7E reaching the post: the address goes only into a JSON string (`JsonObject`, `:124`), never into the html body (that holds only the GUID-validated attachment id, `:123`), so quotes, backslash, `<`, `>` are escaped by the serializer. Nothing mishandled in the post. Whether the platform's parse takes a backslash or `{` is unchanged and posted as written (named limit).
2. Red-first, row by row: `mAsciiCheckOff` log `mt-mAsciiCheckOff.log` has exactly 8 `[FAIL]`, one per new M05 shape (weblead, webtrail, webtab, weblf, webcrlf, webnbsp, webbidi, webaccent), Teams total 179, failed 8. So each shape was taken by base code; none is green for the wrong reason. Other mutants: mSpaceTaken 2, mBeyondLatin1Taken 2, mTildeRefused 1, mBangRefused 1. `mCheckBeforeCut` fails 1 cell; its display is cut at 50 characters ("...?web=1&a"), shared by M07 rows 1 and 5. Row 1's whole text is printable ASCII so it cannot fail; elimination is sound. Not a finding.
3. README says only what is measured: the space/tab/line break/no-break space/bidi acceptance is marked relayed, macOS arm64, against the tests' fake; raw non-ASCII from Graph is marked UNMEASURED and "fails closed". Honest.
4. No landed cell changed its answer: test diff adds 8 M05 rows, 2 M07 rows, 8 switch cases, 2 summaries; edits no existing assertion.

## Fail-closed choice
From code: a user hitting a real address with a raw accented letter gets `TeamsBrowseException` Kind `MalformedFileItem`, page 0, item 0, message "Teams call failed: MalformedFileItem, page 0, item 0." (`TeamsBrowseException.cs:35`). The re-read request has gone out (Seen count 1); no message posted; the file stays uploaded. Nothing says which character or that the address was the cause.

## Hosted run (read myself, run 46633542231, attempt 1, head 61a10278)
linux: total 3836, succeeded 3832, skipped 4, failed 0, 0 warnings/errors, GUARD clean (34). windows: total 3836, succeeded 3815, skipped 21, failed 0, GUARD clean (35). rules: RULES clean (956 files), UNIT-TEST FLOOR ran 121 floor 121. secret-scan success (the two leaks-found lines are the planted controls; real scans "no leaks found"). CELL-WATCH lines: 0 in all four logs. Four branch checks success. Main read as 074cd373; one open PR (111, Mailflow), disjoint paths.

## Findings (ranked)
F1 Minor. FOUND: a refused address leaves no trace of its form; the exception cannot tell the first tenant run what Graph sent. TESTED: read `TeamsBrowseException.cs:35` and `TeamsMessages.cs:218-232` (null return carries no reason). HOW: the README's "the first tenant run must read the form of the web address" is enough only if that run reads the Graph answer for the item directly (README item 215 already lists the form); say so, or a later slice could add a reason-free diagnostic such as a count of refused characters. Not blocking: nothing posts to a tenant yet.
F2 Info. DEL (0x7F) and C1 controls are refused by the bound but have no cell (named survivor of a `0x7F` upper-bound mutant). Same-pattern readers (`TeamsFiles` session address, OneDrive, SharePoint) unchanged by design.
F3 Info. Row-level fact: `ContentUrlOf` still counts length in UTF-16 units before the check; unchanged.

## FOR RECORDS
Teams module, channel message: the attachment's web address is checked as the text posted. It is refused (`MalformedFileItem`, no message) when the cut text holds any character outside 0x21 to 0x7E. The read-again request has gone out by then and the file stays uploaded. Item 214's requested refusal and M05 rows are met by ten new theory rows (8 M05, 2 M07), red-first proven (8 of 8 under the check-off mutant; 6 of 6 mutants match); hosted linux 3836 and windows 3836, failed 0, rules 956, no CELL-WATCH. Still open: whether Graph ever answers a raw non-ASCII web address (first tenant run); the failure carries no reason text; DEL and C1 controls have no cell; the same raw-text pattern in the upload session, OneDrive and SharePoint address readers.
