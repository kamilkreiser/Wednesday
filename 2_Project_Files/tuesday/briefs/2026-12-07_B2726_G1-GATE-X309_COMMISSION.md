# COMMISSION B2726 (Tuesday s458, written by a program whose clock printed 2026-12-07 07:21:24): ONE Opus G1 gate of OXPd_2 branch b2721a/x309-signin-start-page (lane SIGN2), round 1 of 2

**You are a read-only, adversarial gate reviewer** (Opus 5.5, class G1: a sign-in surface). Head `ec5d62a66f566dce750dca1924cb7d30bf3130e3`, ONE commit on main `4e0ea1800986f5d3d95365d1e0824f6043361d3b`, repo `datasecau/OXPd_2`. Read by Tuesday with GET just before this file: ahead 1, behind 0, TEN files (`Hub/HubPaths.cs`, `Hub/HubStrings.cs`, `Hub/README.md`, `Hub/SignInPromptPage.cs`, `Oxpd1/SignInRoutes.cs`, `Panel/PanelRoutes.cs`, the Server README, `HubPageTests.cs`, `PanelEntryPageCellTests.cs`, `SignInCellTests.cs`); windows, linux, secret-scan, rules success. No pull request yet: Tuesday opens it on GO, and CodeQL runs there. Re-measure each.

**Your brief is the kit's own "THE G1 BRIEF (round 1 of 2)"** (line 185): kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2721A_SEAT-X309_oxpd2-signin-honest-start-page.md`, read whole, its Stamp included. Read `4e0ea180..ec5d62a6` whole. Answer each question of it:
1. Is each sentence of the two pages true of main for each person in the kit's WHAT MAIN DOES TODAY (someone at the printer, someone in a plain browser)?
2. Does any served page still link to a step that starts nothing? FOLLOW the links as a person would: from the first page, take the link the page shows. On 2026-12-06 a test at the printer failed because a button led to a placeholder nobody had followed.
3. Does any value the caller chooses reach a page, a cookie, a session, a sign-in start or a log line (cell E07)? Who else can call these routes with a value they choose?
4. Does the refused setting still log one key and never a value?
5. Are `EntryAsync` and `PanelSignIn.cs` byte-equal to the base, and are there exactly two new public members?
Then: the mutant lines and their failing assertions (a time-out is not a kill), the hosted run's totals, and the rebase onto `4e0ea180` (what was re-run after it, and what was not).

STATUS, read whole: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-07_B2721A_X309_STATUS.md`; lane folder `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2721a-x309/` (read only). Tuesday's rulings in the Stamp: the second page (a refused sign-in setting) is in scope; the list of places is closed. Attack them if the code says otherwise.

**Where you may write:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2726_verify/` (create it; STOP if it already holds anything): VERDICT.md, whose LAST line is exactly `GATE B2726-X309: <GO|GO WITH FINDINGS|NO GO>`, plus evidence files. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s458/g2726/`. No .NET build or test run (a heavy seat is live): review by reading, and say NOT RUN.

**Limits (hard):** no write in any project folder. GitHub by `gh api -X GET` only, `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No Jira, mail, board, device, printer, Azure or browser. Never open the contents of `4_Credentials/` or `3_Access_Keys/`. Never cd, never delete, never /tmp. Quote every heredoc. `/usr/bin/grep -i` with a positive control per count. No other agents.

**How to report:** each finding Blocker, Major, Minor or Info with FOUND, TESTED (and NOT tested) and HOW. Blocker or Major = NO GO; Minor or Info only = GO WITH FINDINGS; none = GO. Reply under 100 words: the verdict line, counts by grade, each Blocker, Major or Minor in one line.
