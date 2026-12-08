# VERDICT X370 (B2841, G2 docs gate, round 1; re-launch) - measured 2026-12-08 23:26 to 23:30 AEDT

Head 4bcbc12f6448379a19ff898bee70382d0725ef09. STATUS last line is `READY B2830D-X370: 4bcbc12f...` (as expected).
Main re-read by GET 23:26: still 36cfa7e3cb2cbde91e35959dae5dc8c9e288d62f. Compare main...head: ahead 1, behind 0, 2 files modified (ScanRoutes.cs +4 -3, SharePointFiles.cs +2 -1); merge base = main. Head's one parent = main. No ANSWER-* file beside STATUS.

## FOUND
- Info, ScanRoutes.cs:167 (`/// a 5xx, a throttled,`) and SharePointFiles.cs:211 (`/// would not wait out, a 408 or`): short, ragged comment lines left by keeping the old line breaks (STATUS D2). Cosmetic, no meaning lost.
- Info, ScanRoutes.cs:164-166: "(a 416 on the status read has none)" and "whether or not retries were spent" - true. The "status thrown by a call other than the pieces" clause was dropped by the seat (D1), which narrows the claim to what was read; fine.
- No Blocker, no Major, no Minor.

## Answers
1. Comments only: YES. All 10 changed lines (6 added, 4 removed) are `///` lines inside summary blocks; no code, string or attribute line changed (read from the GET compare patch).
2. Words against code (read at head):
   - SharePointFiles.cs:210 "a session gone (404 on a piece or on the status read)": GraphClient.cs 239-243 tests `answer.Status == 404` after both the status-read GET and the piece PUT branch (answer.Failure null) -> UploadSessionGone; LeavesUnknown (SharePointFiles.cs:223-228) returns true for UploadSessionGone. Matches item 418; consistent with "(404, 408 and 429 apart)" of the status read below it.
   - ScanRoutes.cs:164-166 "every status answer of 408 or 416 is NotConfirmed, whether or not retries were spent": arm at :176 matches Kind HttpStatus, 408 or 416 with no retry condition, and sits before the `< 500 => Refused` arm. "a 416 on the status read has none": GraphClient.cs 276-287 retries a 416 only when `!readStatus`; on the status read it falls to the `not (408 or 429 or 500 ...)` throw at once. Matches item 405 ("text precision only"); claims nothing the code lacks.
3. Meaning lost: NO. The rest of both summaries is word for word as before (only the changed sentence differs; the later "any other status below 500 ... Refused" text still reads correctly).
4. Secrets / addresses / B-numbers / seat ids / names / non-ASCII: none in the added lines or the commit message (read; commit message is "Summaries only: ..."). Non-ASCII grep of both files at head: 0 hits. Author and committer email is the repo's configured @datasec.com.au identity (commit metadata, not repository text).
5. Hosted proof on head, by GET 23:26: check runs secret-scan, windows, linux, rules all completed / success. Job logs (GET, escape sequences allowed): linux `total: 5858` x2, `0 Warning(s)`, `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`; windows `total: 5858` x2, `0 Warning(s)`, GUARD clean 49 and 47; rules `Ran 162 tests`, `RULES: clean (1169 files)`. Equals the base 5858 / 1169 expected.

## TESTED
Patch read whole; every cited code line read at head (GraphClient.cs 145-310, ScanRoutes.cs 155-185, SharePointFiles.cs 200-245); both files grepped for non-ASCII; check runs and job-log totals by GET; main and compare re-read.
## NOT TESTED
No build, test, CodeQL or mutant run by this gate; the seat's local chain (STATUS Steps 2-5) relayed, not re-run; README wording (outside the frame); real Graph behaviour of a 416 on the status read (code path only).
## HOW
`gh api -X GET` only, GH_CONFIG_DIR passed as variable; local reads of the kit, drafter report, STATUS, BACKLOG 418. File contents fetched to the session scratchpad only. No push, comment, message or clone command.

GATE B2841-X370: GO
