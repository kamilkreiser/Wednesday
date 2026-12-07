# VERDICT X344 (commission B2796 G2, round 1 of 2): head b07e86a8acbc17aab45ab019a4d3810c7983cd83

Security-shaped findings: none. No refusal path opens; nothing another party stored is adopted (the new text and cells keep the no-find, no-adoption side).

STATUS last line read at start: `READY B2795-X344: b07e86a8acbc17aab45ab019a4d3810c7983cd83` (as expected). Clone HEAD by `rev-parse` equals it.

## FOUND
- Info, `src/Datasec.Suite.SharePoint/README.md` (the reconciled-upload bullet, last line): the rewrap leaves `only.` alone on a line (STATUS D7 says so). Cosmetic, no word changed.
- Info, `SharePointFiles.cs` LeavesUnknown summary: the first sentence still says "a session gone (404 on a piece)" while a 404 on the status read also gives UploadSessionGone (GraphClient.cs:239-242). Pre-existing, not worsened; not an overstatement of the new text.
- Info, the new sentence says "after a piece whose result is unknown"; a status read after a 416 piece (GraphClient.cs:264-272, readStatus) is not after an unknown result, yet a 4xx there also ends with no find. The wording understates scope only; the safe side. No change needed.
- No Blocker, Major or Minor finding.

## Answers (from the code)
1. Comment-only: `git diff 2272b752 b07e86a8` for the two `src/*.cs` files (SharePointFiles.cs, Oxpd1CredentialedOnboarding.cs): every +/- content line is a `///` doc line (Oxpd1CredentialedOnboarding.cs lines 18-20, 140-143; SharePointFiles.cs 213-216). No code line. G2 premise HOLDS. Compare by GET: ahead 1, behind 0, 5 files; stat 80 added, 16 removed.
2. Truth of the sentences:
   - 4xx after an unknown piece: GraphClient.cs:285 (`Status is not (408 or 429 or 500 or 502 or 503 or 504)` -> `HttpStatus`, reached for a status read: 404 is caught first at :239-242, 2xx at :244+, the 416 branch needs `!readStatus`); SharePointFiles.cs LeavesUnknown (HttpStatus only for 5xx or 408) -> no find. TRUE. 404 -> UploadSessionGone -> find; 408 -> retries spent -> `HttpStatus` 408 -> find; 429 -> `Throttled` (RetriesSpentKind :314) -> find. "(404, 408 and 429 apart)" TRUE.
   - GR README sentence: statuses outside 2xx, 404, 408, 429, 500, 502, 503, 504 end as `HttpStatus` with that status (:285-288). TRUE (501, 4xx other, 3xx included). 408/429/5xx also end as HttpStatus/Throttled after the retry; the sentence does not claim otherwise.
   - NotHeld: Oxpd1CredentialedOnboarding.cs:159-162 gives it when AgentState is not Written or MayBeWritten, i.e. PresentBefore, WouldWrite, NotWritten, NotTried (OnboardingManifest.cs enum, 4 of 6). TRUE. "Only the undo gives this state": OnboardAsync returns only NotIssued, Forgotten, Kept (:105-135). TRUE. "Run's record, not the store" and "for PresentBefore the store may hold a hash from another run": hedged with "may"; the run does not Issue for PresentBefore (:107); the store content is not read here (not measurable by this gate). No overstatement.
3. UR11 asserts what its name and the kit say. Found rows (0, 408, 429): `Stored`, `(Posts, Finds)` = (1,1). Not-found rows (400, 401, 403, 409, 410): `GraphCallException`, kind HttpStatus, that status, `(1,1,0,1)`: the piece PUT stores (`_held` set before the throw), the status read is a GET so Puts stays 1, no find. Traced: Throw piece -> Transport attempt -> `pieceRetries` 0 < MaxPieceRetries 1 -> wait (NoWait) -> status read; status read failing below HTTP -> `Transport` -> RetriesSpentKind Transport -> LeavesUnknown; 408 -> HttpStatus 408 -> find; 429 -> Throttled -> find; 4xx -> `HttpStatus` at :285 at once. The rig change defaults (`statusRead` null, `statusThrows` false) keep the 404 path (`_statusRead ?? NotFound`) in every landed row. Both constructors pass the two new parameters through; positional order in the second constructor is consistent.
4. Each new row can fail: (0,true) reds if the `Transport` arm of LeavesUnknown goes; (429,true) if `Throttled` goes; (408,true) if the `RequestTimeout` term goes; the 4xx rows (400, 401, 403, 409, 410) red if LeavesUnknown finds for 4xx (`>= 400`); UR10 4xx rows red likewise. The four frozen mutants (mutants_x344_frozen.json): mTransportArm reds only (0,true) (the only UR cell whose last status read throws); mThrottledArm only (429,true) (no 503 row, so 429 alone); m408Term only (408,true); m4xxUnknown the UR10 400/403/409/413 rows and UR11 4xx rows (404 stays UploadSessionGone, a different kind; 501 and the found rows stay green). By the code's logic each matches the kit's named rows. NOT re-run (read-only gate); the seat's measured logs were not re-opened.
5. ReconcileTests.cs -4 are the four replaced lines of the two constructors' parameter lists and the `: this(...)` call, and the one `return Error(NotFound...)` line (modified in place). No test deleted, renamed or weakened; UR01-UR10 untouched.
6. No secret-shaped literal, key, token or real address in the added lines; the new test uses `Synthetic.*` and a synthetic exception text. No B-number, seat id or seat name in the diff. Commit message carries no B-number or seat id. READMEs agree with the code (see 2).
7. Hosted by GET on head b07e86a8: check runs rules, windows, linux, secret-scan all `completed` / `success`. Job logs re-read (GET with escape sequences stripped): linux 146905774504 `total: 5762` (twice), `succeeded: 5758`, `skipped: 4`, `failed: 0`, GUARD clean (48 files) and (46 files; edition oxpd1); windows 146905774661 `total: 5762`, `succeeded: 5741`, `skipped: 21`, `failed: 0`, GUARD clean (49) and (47 oxpd1); rules 146905775036 `RULES: clean (1165 files)`, `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`. Matches the seat's totals.

## TESTED (by reading and GET)
Diff whole; GraphClient.cs 196-320 and 590-660; SharePointFiles.cs 150-260; Oxpd1CredentialedOnboarding.cs 1-40, 96-205; OnboardingManifest.cs 1-30; ReconcileTests.cs 225-285 and 380-600; the kit, drafter report, STATUS, BACKLOG 306; check runs and three job logs.

## NOT TESTED
No build, no test run, no mutant run (read-only gate); the mutants' red sets are by the code's logic only. Onboarding.Tests cells (QC10) not re-read; the WouldWrite and PresentBefore NotHeld states stay uncelled (the kit's Q2 ruling). Whether Graph answers a status read with a 4xx is UNMEASURED (the text says so). Whether a store holds a hash for a PresentBefore device is not read.

## HOW
`git show`/`diff`/`grep` read-only in the seat's clone; `gh api -X GET` with the OXPd_2 GH_CONFIG_DIR; no file under 4_Credentials or 3_Access_Keys opened; nothing else written.

GATE B2796-X344: GO WITH FINDINGS
