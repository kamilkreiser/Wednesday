# COMMISSION B2621 (Tuesday s401, 2026-12-05, after X260's READY `b2554c949e662ca522bd8bdf98f47bbd6b3baad5` and PR 183's opening by s401): G2 gate of OXPd seat X260 (text lane: owed 322, 327, 328, 329; kit B2617A), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`). Row G2 (docs: READMEs, doc comments, comments, and ONE string literal under Q-A1 `include`; no rendered byte, no behaviour). The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2599_verify/VERDICT.md` (form only).

**Limits:** commission B2603's section Limits (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2603_G2-GATE-X249_COMMISSION.md`), token for token, with these changes: your copy folder is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s401/d2621/`; the tarballs are of the head `b2554c949e662ca522bd8bdf98f47bbd6b3baad5` and its parent main `589f8a12871e5c27be3de77cfe63af3d2067d8e4` (GitHub reads with `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config`, `gh api -X GET` only); the seat's lane `<project>/.tools/b2617a-x260/` is READ-ONLY to you. No dotnet. Never `cd` in Bash (a hook refuses it).

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2621_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2621-X260: <GO|GO WITH FINDINGS|NO GO>`. PR 183 exists (opened by Tuesday s401; title = the seat's commit subject; body = the commit body, a compare link and the seat's STATUS hosted line). GET `pulls/183`: grade any title or body claim the diff does not make true.

## Read whole
- The kit, stamped: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2617A_SEAT-X260_oxpd2-text-owed-322-327-328-329.md` (THE DECISIONS D1 to D4, THE TEXTS with the line each new sentence rests on, S1's OUTSIDE THE FRAME line on `HubPaths.Microsoft`, S4's answers, FOR TUESDAY's G2 brief).
- STATUS `<project>/1_Project_Definition/Briefs/2026-12-05_B2617A_X260_STATUS.md` (THE READING, CHECKS, HOSTED RUN, DEVIATIONS D-1..D-7).
- The diff `589f8a12..b2554c94` (11 files) whole.
- The project's BACKLOG items 322, 327, 328, 329 whole (READ ONLY; `awk '/^<n>\. - \[/,/^<n+1>\. - \[/'`).

## The ask (the kit's FOR TUESDAY G2 brief)
1. Does every new sentence say what the code at BASE does and no more? Read each against its source line at BASE yourself (THE TEXTS' last column), not against the kit's summary. Above all: E10 and E11 (which pages the host serves, against `ServerHost.cs:194-215`, including `HubPaths.Microsoft` mapped to a 503 General error page at `PanelRoutes.cs:792`), E17 (the last find, against `PrintJobSender.cs`), E18 (no other project under `src/` calls the four members: re-run the census), E1 and E2 (against `IsReason` at `IppRequestBuilder.cs:290-293`).
2. Is any old false clause left in a rewritten sentence, or a sibling sentence in the SAME owned file that still says the opposite (the finding class of gates B2609 and B2615)?
3. Is every `.cs` change a comment line, but the one literal at `IppRequestBuilder.cs:168`? Does any test read that exception's `.Message` (grep the whole tests tree at the head)?
4. Do the four panel `PageScan.cs` copies stay byte-equal, and are the four app copies untouched?
5. Does each owed item's own closing condition (BACKLOG text: "with a census that the old sentence is gone", "either line 5 drops its pointer or the Limits add ...") hold at the head?
6. Is PR 183's title and body true of the diff (the title must not say an item is closed)? The pull request's checks and CodeQL (GET; if running, say so and give what you have).

Grade each finding Blocker / Major / Minor / Info with its evidence line. A NO GO says exactly what a fix round must change.
