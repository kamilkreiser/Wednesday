# COMMISSION B2733 (Tuesday s462, written 2026-12-07 08:35:27): ONE Opus G1 gate over TWO OXPd_2 branches, X313 and X316, round 1 of 2 for each

**You are a read-only, adversarial gate reviewer** (Opus 5.5, class G1: a sign-in page, and the server's calls to the printer). Repository `datasecau/OXPd_2`. The two heads are in your launch prompt; the BASE of each is the main it was rebased on (expected `6a7842c6aacf5f40a8ca59aac02dbda56c366f1d`; re-measure). One gate covers both because they share no file. **They get two separate verdicts: a fault in one never holds the other.** Do X313 first and write its verdict as soon as it is done.

**Read whole first:** each kit with its Stamp, and each seat's STATUS and any ANSWER. The STATUS is what you test, not evidence.
- X313: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2727A_SEAT-X313_oxpd2-signin-again-page-no-loop.md`; `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-07_B2727A_X313_STATUS.md`
- X316: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md`; `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-07_B2730C_X316_STATUS.md`

**X313, the "sign in again" page. Answer each:**
1. For every row of the kit's WHO GETS THIS PAGE: is each of the four sentences true, and does one of them give a step that works for that person? A person will follow these words at a printer. Pull request 219 changed the neighbouring sign-in page: do the two pages agree?
2. Does any link of the page lead back to it? Does cell SA01 follow the links before it counts them?
3. Are the other four kinds of error page byte-equal, and is everything under `src/Datasec.Suite.Server` byte-equal?
4. Read the eight `MUTANT` lines and their raw logs: which assertion failed in each? A time-out or a compile error is not a kill.

**X316, the addressing version of the sign-out and scan calls. Answer each:**
5. Does any place in the server still build the client options without naming a version? Run your own census; do not reuse the seat's.
6. Do cells N30 and N31 read the request as the device received it, through the product's own callers? Were they the only reds on BASE? Read both `MUTANT` lines as in 4.
7. Is each call still sent once?
8. Does any sentence, comment or README line claim more than one read on one printer? How the M577 answers these two calls is UNMEASURED.

**Both:**
9. Does either diff hold anything that its kit or an ANSWER does not order? Attack that first. Are the paths exactly the kit's (5 for X313, 7 for X316)?
10. After both land, in either order: does any text or test of one make the other false?
11. The hosted run on each head: totals and failures on each leg, guards, unit, rules, secret scan. If one is still running, finish the rest and then read it. CodeQL runs on the pull request, which Tuesday opens: write NOT YET RUN.

**Limits (hard):** no write in any project folder. GitHub by `gh api -X GET` only, with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No .NET build or test run: write NOT RUN. No Jira, mail, board, device, printer, Azure or browser. Never open the contents of `4_Credentials/` or `3_Access_Keys/`. Never cd, never delete, never /tmp. Scripts in files; one plain command per call; quote every heredoc. `/usr/bin/grep -i` with a positive control per count. No other agents.

**Where you may write:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2733_verify/` (create it; STOP if it already holds anything): `VERDICT-X313.md` and `VERDICT-X316.md`, plus evidence. Scratch: a new folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/g2733/`.

**How to report:** each finding Blocker, Major, Minor or Info with FOUND, TESTED (and NOT tested) and HOW. Blocker or Major = NO GO; Minor or Info only = GO WITH FINDINGS; none = GO. The LAST line of each file is exactly `GATE B2733-X313: <GO|GO WITH FINDINGS|NO GO>` or `GATE B2733-X316: <GO|GO WITH FINDINGS|NO GO>`. Reply under 150 words: both verdict lines, counts by grade, and each Blocker, Major or Minor in one line.
