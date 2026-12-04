# COMMISSION B2623 (Tuesday s403, 2026-12-05, after X261's READY `46e3ec22c79de7b85b8a5956c108e2490cebb034` and PR 184's opening by s403): G1 gate of OXPd seat X261 (Entra lane: owed 302, 309, 295; kit B2620A), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`). Row G1 (security surface: when a device code's bytes are cleared, and which exception type leaves a read). The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2599_verify/VERDICT.md` (form only).

**Limits:** commission B2603's section Limits (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2603_G2-GATE-X249_COMMISSION.md`), token for token, with these changes: your copy folder is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s403/d2623/`; the tarballs are of the head `46e3ec22c79de7b85b8a5956c108e2490cebb034` and its parent main `48fc19ca5c7549f58f80d890b1457fcdcb98e5c5` (GitHub reads with `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config`, `gh api -X GET` only); the seat's lane `<project>/.tools/` folder for b2620a / x261 is READ-ONLY to you (find it with `ls -d <project>/.tools/*2620a*`). No dotnet. Never `cd` in Bash (a hook refuses it).

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2623_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2623-X261: <GO|GO WITH FINDINGS|NO GO>`. PR 184 exists (opened by Tuesday s403; the commit subject is 276 characters, over GitHub's title limit, so Tuesday wrote a SHORTER title and put the full subject first in the body; the body also holds a compare link and the seat's STATUS hosted line). GET `pulls/184`: grade any title or body claim the diff does not make true (the title must not say an item is closed).

## Read whole
- The kit, stamped: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2620A_SEAT-X261_oxpd2-entra-owed-302-309-295.md` (its FACTS, THE FILES, the frozen edits D1a to D4d, THE NEW CELLS, THE MUTANTS, S4's answers to Q-A1 and Q-A5 IN WORDS, FOR TUESDAY's G1 brief).
- STATUS `<project>/1_Project_Definition/Briefs/2026-12-05_B2620A_X261_STATUS.md` (COMPILE FIRST, RP-A, GREEN, THE MUTANTS, THE REQUIRED SECTION B1 to B4, OUTSIDE THE FRAME, HOSTED RUN, DEVIATIONS).
- The diff `48fc19ca..46e3ec22` (8 files, +108 -42) whole.
- The seat's mutant and red-proof logs in its lane (`logs/mb-*.log`, `mt-*.log`, `s4-rpa-entra.log`).
- The project's BACKLOG items 295, 302, 309 whole (READ ONLY; `awk '/^<n>\. - \[/,/^<n+1>\. - \[/'`).

## The ask (the kit's FOR TUESDAY G1 brief, verbatim in substance)
1. Is the buffer cleared on EVERY end of the read (normal end, a named exception, an exception of a type the code does not name, a cancel), and is the copy handed out made BEFORE the clear? Read `ReadBoundedAsync` and `SendAndReadAsync` at the head yourself.
2. Does any exception now leave as a different TYPE than at BASE? The `OperationCanceledException` catch is gone: trace a caller's cancel at start and at poll, and check DC12, DC16 and DC17 still pin the same behaviour. Is there any catch-all that maps an unnamed type to TransportFailed?
3. Can the `finally` clear a buffer a caller still holds (the returned array must be a copy, not the pooled or working buffer)?
4. Does every summary and README sentence say what the code does and no more? Gate B2609's m1 lesson: a summary and a sibling sentence in the SAME file that disagree. Above all "Nothing outside this module calls it yet": re-run the census over `src/` yourself (the Server's DeviceCode references).
5. Are the three mutants' red sets as predicted (mNoClearAtEnd DC16 DC18; mOtherTypeAsTransport DC18; mRefreshBaseOnly E23), and would each mutant be red for the reason its cell names?
6. E23: does the refresh really send the sign-in's scope text (base scopes then the extra scopes) at the head, read in `EntraTokenRefresher.cs`, with and without an extra scope?
7. The hosted run (STATUS HOSTED RUN) and PR 184's checks and CodeQL (GET; if still running, say so and give what you have).

Grade each finding Blocker / Major / Minor / Info with its evidence line. A NO GO says exactly what a fix round must change.
