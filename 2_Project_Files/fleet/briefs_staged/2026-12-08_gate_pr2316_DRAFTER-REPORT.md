# DRAFTER REPORT, gate commission for PR 2316

Bytes: commission 25,845 by wc -c (cap 26,000); this report under 4,000. Left unfilled: __GATE_NAME__ (3 uses), __MODEL__, __STAMP__, __TIME_SELF__.

Mirrored from the PR 2314 commission: HOLDS, WHAT THIS GATE IS FOR, RULED BY KAM line, WHERE YOU WRITE, THE SUBJECT, THE RECORD, WHAT THE SEATS SAY, CLONE RECIPE, THE QUESTIONS (G1 to G8 in place of 1 to 10), BUDGET, VERDICT FORMAT, PROVENANCE. Dropped: the 2314 "facts for Wednesday" question and its mutant questions (replaced by G3's breaks); the Wednesday stamp block (now one STAMP token line). Merged "things prominent" into a short list. Kam's card read with decision_queue.sh show (verb accepted, rc 0).

Disagreements (sources against each other):
1. Check rows: your read and the mail say 19 (11 success, 4 skipped, 4 failure). The live API listing at the head reads 22 (14 success): three later rows (Linear ticket, two Pre-merge acknowledged). The commission asks the gate what made them.
2. Card text says the two workflows that run on each push are "pr" and "PR Security Gates"; the files and U 37th's brief put the jobs in security-scan.yml and pr-security-gates.yml, and security-scan.yml runs only on pull requests and dispatch.
3. U 37th's brief line 52 says the PR changes exactly two workflow files; the PR has three. Card option a speaks only of install and build steps; "the card covers the second commit" is your reading (no_gate_yet_wrap line 18).
4. The body lists ks1560 as expected red while its own first bullet says it did not fail; develop's saved FAILED list (6 suites) lacks ks1560 too, so its KS-2405 owner is unsupported there.
5. The body says Schemathesis, Akto, Playwright and k6 were NOT run; GitHub ran them on this PR (three red, Schemathesis green).
6. The body never says the hook ran 13 of 16 legs (word "hook" once, "legs" 0); only the mail does.
7. PR 2315's squash changed the root lock, originate package.json and lock, and packages/shared wallet.ts: files these new steps install and build, so "no overlap" holds by path only. Put to G6.
8. Your ruling time: the card says ruled a at 06:58:23 (ruled_ts); you wrote 06:57 (the newest ruling row at 06:57:49 per daily line 139). Not typed in the commission.

Coordinator's readings, not Kam's or the code's: no Prisma generate step (plan answer Q1, line 5 of the U37 plan_confirmed file); second commit in scope and covered by the card; no rebase; "tier 1" reason; ks1560 as a mystery; the follow-up candidates in G8; that the hold offer is unanswered.

Launch lines you named, quoted: line 47 is "01:09 — GATE 443 LAUNCHED (Opus 5.5, tier 1) ON PR 2313" (cockpit.sh add QA/gate443 with wed_build_seat.sh, rc 0, pane 408), not PR 2314. Line 78 is "02:42 — QA GATE 444 LAUNCHED (Opus, tier 1) ON PR 2314" (pane 420, lane gate444-ks1831-sign-refuses-a-revoked-document, commission 29784 bytes, committed before launch). Line 139 is "08:50 ... GATE 445 FOR PR 2315 IS RUNNING IN PANE 450" (lane gate445-ks1831-sign-counts-only-the-registered-wallet, commit d35be457c6 before launch, usage gate OK 55 percent). So no gate was launched for 2315 by line 78; 2314 is line 78, 2315 is line 139. Next gate number: 446. Note gate445's lane already holds a verdict.md.

Before launch, check: head still 1226e6197b1b and develop still 4525dd2183c5; body still 12,668 bytes; check rows still 22; the three tokens plus __GATE_NAME__ lane folder made with COMMISSION.md and an empty _work (the 2314 lane had both); no clock typed in the commission, so SELF-CHECK and STAMP come from date; whether Kam answered the hold offer; usage and load before launch (the gate runs the shell suites for about eight minutes plus installs). I did not read any job log, run any suite, or open the builders' clones; the first-head job id 147008148017 and run 47927915986 are from the API listing, head-2 job 147065575417 likewise.
