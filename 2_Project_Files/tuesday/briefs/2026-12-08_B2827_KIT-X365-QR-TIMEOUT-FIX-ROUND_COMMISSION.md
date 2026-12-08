# COMMISSION B2827 (Tuesday s486, Tue 2026-12-08, written after the 20:41:41 clock read): ONE drafter, ONE OXPd build-seat kit (seat **X365**): the round-1 FIX of X358 (QR page 5-minute time-out) after gate B2826 = NO GO. Drafter only.

Commission B2753 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2753_THREE-KITS-QR-NH-ML4A_COMMISSION.md`, read it whole) binds you for every rule in its first paragraph (DRAFTER_RULES.md, read verbs only, no `cd`, no credentials folders, Datasec only, kits 6 to 10 KB and standalone, claim marks, stamp_check --init and one measured line per claim, blank Stamp section ending `READ-WHOLE-BY-TUESDAY: ` plus four underscores, branch only, READY line, PRIOR WORK check, the project's own CLAUDE.md). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s486/d2827/`.

## Read whole first
- The X358 kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2820_SEAT-X358_oxpd2-qr-page-5min-timeout.md` (+ `.measured`) and its drafter report `2026-12-08_B2820_DRAFTER-REPORT.md`.
- The gate verdict `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2826_verify/VERDICT-X358.md` (144 lines; M-1 Major, m-1, m-2, i-1).
- X358's STATUS `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-08_B2820_X358_STATUS.md'` (and its HANDOVER if any).

## The fix ruling (Tuesday's, s485; a design change inside Kam's 19:10:56 words "there should be a 5 min time out" and card `datasec-oxpd-qr-ended-return-to-start-1208` = a "Yes, back to start after 10 seconds"; write it in the kit as TUESDAY'S ruling, not Kam's)
1. The page script's poll budget OUTLIVES the host's end by a margin: `MaxPolls * PollInterval >= WaitLife + 15 s` (derived from the named constants, no literal). Re-pin the T01 cell (today `PhoneSignInPageTests.cs:165`, `PollInterval * MaxPolls == WaitLife`) and the mutant mCapLiteral to that relation.
2. When the poll budget is spent WITHOUT the script having seen the ended state, the script loads the START page itself (the same target as the ended page's 10-second return; name the constant/route by reading the head), so no path leaves an ended code on screen. A new cell and a new mutant (the cap branch that does nothing) killed by it.
3. Restore the one removed space at `PhoneSignInPage.cs:189` (m-2). README lines the verdict's i-1 names: state the real span (budget past the host's end) and keep the refresh-line sentence true to the code.
4. STATUS records a `WORKING:` line with a `date` clock for EVERY step (m-1): the kit says the STATUS is appended per step (or its publish tool keeps each step's line), never overwritten down to one line.
Anything beyond these four is a STOP question to Tuesday, never built (2026-11-18 rule: a ruling that names places to fix is a closed list).

## Base, branch and partition
- Base = X358's head `5d68856f6563d9d5bf8bfd4f391ed6044c38cbdb` (branch `b2820/x358-qr-page-timeout`, one commit on f0daf636) RE-BASED onto main by GET (Tuesday's read: `082de15adaea164801b04425f006cf392159ede9` = PR 243 landed; the verdict measured 243 shares no path or symbol with X358). New branch for X365 (name it); X358's branch is not force-pushed. Owned files = X358's six (list them by GET of the compare); any other path = STOP.
- Held PR 242 (`b2814/x354-phone-link-screens`) also touches `PhoneSignInPage.cs`: carry X358's measured merge order (this lands FIRST; 242 re-bases after, seat X362).
- Seats beside: X364 (%1896, device re-test with Kam until 22:15, uses the DEPLOYED server, touches no repo path) and X363 (az reads). Neither shares a path. The OXPd wave lock rule of the X358 kit applies to heavy runs.
- The test-server redeploy is NOT in this kit.

## Form and report
- Form: the X358 kit itself (keep its steps, cells, mutant suite and hosted proof; change only what the four rulings need). Size the read list in bytes (stamp refuses above about 250 KB unless ranges are named; ledger w=3 row, 2026-12-08).
- Final line `READY B2827-X365: <sha40>`; check it against `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/status_watch.sh` line 56 by reading that line. Gate tier: G1 code-only round 2.
- Kit `2026-12-08_B2827A_SEAT-X365_oxpd2-qr-timeout-fix-round.md` (+ `.measured`), report `2026-12-08_B2827_DRAFTER-REPORT.md` in `tuesday/briefs/`: `STARTABLE:` yes/no with reason; kit bytes, read-list bytes; owned paths by GET; the re-base plan (conflict prediction from GitHub compare, instrument named); the start-page target and its source line; what was never run. Last line `READY B2827: <kit path>`. Reply under 80 words.
- Model: claude-opus-5-5 (drafter row).
