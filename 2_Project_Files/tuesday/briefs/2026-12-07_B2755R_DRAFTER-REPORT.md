STARTABLE: YES - after the stamp (S1 to S7; Q-1 to Q-5 default-answerable); no other seat needed first. Kit 12110 bytes; stamp_check 29 of 29 claims measured. S3: one live OXPd2 pane at drafting, %1761 Datasec/OXPd2-X328 (the stamp decides whether it may stand beside).

# B2755 drafter report: seat R434, OXPd records (switch, deploy, second button, 18:35 answer, PRs 217 and 218)

## Decisions
- Form of R433: frozen texts beside a small tool (b2755r.py, texts_b2755r.txt), 8 sha256-pinned sources, 34 quotes each checked in its source and in the texts.
- Four C entries: C-342 the switch (his 16:39:19 "Turn it on, test registration" and 17:48:01 "An agent uses my stored sign-in, this switch only", with the option detail; X327 null -> true at 17:54); C-343 X325's deploy (its READY line and the PAGES reads) and X326's second button fa3050bc with the QR finding (QrHosts at PhoneSignInPage.cs:65 at f25abc4c, re-read by GET); C-344 his 18:35:11 "Wait for the QR, test tomorrow" with its option detail; C-345 PRs 217 and 218. Card ids stay out (scanner).
- His words: quote source kam_rulings_today.sh (HH:MM); seconds from kam_msgs.sh. The 18:35 card is not found by `decision_queue.sh show` (MEASURED), so the tool's `cardhour` reads it read-only from the coordinator's card file.
- BACKLOG: new item 395 from X326's proposed text (URL scheme dropped for the scanner), left open; 366, 386, 387, 388 ticked with Closed lines naming lines read at the merge commits (21 lines checked by GET); a note under 367 (text half met, host half open) carrying 218's review Minors F1 and F2 (F2's sentence still at Release README line 70 at bd6f12b1).
- Item 5 prior check: "pull request 217/218", 4e0ea180, 0412658f, 0cf2a738 are on 0 lines of all three records; bd6f12b1 is on 1 line of CLARIFICATIONS (C-339, as 219's parent only). R433's STATUS and lane hold no record of either (its only hit is that same C-339 line in its CLAR.probe copy).

## Questions (defaults in the kit)
- Q-1: tick 366, 386, 387, 388; 367 a note. Q-2: F1/F2 in the 367 note, no new item. Q-3: four entries. Q-4: item 395 names the fix and its cell only. Q-5: 385 and PR 219's 313/384 halves (also routed to R434 by the B2752 sweep) are NOT in this kit.

## Never run
- write against the real records, and the seat's whole flow.
- Run: selftest 42 of 42 PASS (two planted STOP lines above it); gather (GET); cardhour; check, build, write CLAR/BACK/HIST, cmp (rc 0 each), manifest on COPIES in <d>dry/. The real records' sha256 are unchanged (c07c161e, 21af5065, 6ef80791).

## Files (scratch /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s466/d2755/)
- b2755r.py sha256 ed4aea375be1701f840e9f3bb2ad73709c248b2b2f9c1292c306745980cea2d2
- texts_b2755r.txt sha256 b67e97ada12f39391a2073734dfead374c1435ac107b0f4a6be479cfdba11d38
- Kit /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2755R_SEAT-R434_oxpd2-records-switch-deploy-phone-button.md, with .measured.
- Note: the 18:35 card's text says the hosts list "has microsoft.com and login.microsoftonline.com but not login.microsoft.com"; C-343 says the same, with "and three other hosts".
