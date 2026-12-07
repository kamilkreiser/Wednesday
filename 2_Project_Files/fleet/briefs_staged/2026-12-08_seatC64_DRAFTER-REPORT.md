# Drafter report: Seat C 64th, KS-1536 brief

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC64_ks1536_gdpr_onto_shared_role_check_DRAFT.md (81 lines, 15470 bytes; about 1.4 KB over the 14 KB aim; no at-sign).

## Read whole (lines / bytes)
- C 63rd brief 2026-12-07_seatC63_ks1890_...role_check.md: 68 / 11493
- C 63rd READY mail /private/tmp/wed_newmail/batch_20261207T122333Z.txt: 38 / 3437
- Coordinator NOTE seatC63_NOTE_generate_before_leg14.md: 5 / 815
- S 166th findings mail batch_20261207T113029Z.txt: 124 / 13088
- S 166th record: tickets/KS-1536_description.md 80 / 7039; tickets/KS-1536_comments.md 183 / 28678; HANDOVER.md; evidence/cards/secuura-platform-role-spellings-ks1701-1123.txt 15 / 2078
- EXPIRING-GRANTS.md: row at line 11 only (found by grep; line 11 is 1512 chars in the matched view, build-lane words confirmed by exact-phrase match; the EXPIRES words "END OF SUNDAY 2026-12-13" read from the grep output).

## NOT read
gdpr.ts, develop, PR 2312, PR 2275, any gate verdict (gate 399), KS-1536.json (48 KB, the raw copy of the ticket), the other cards, tools/ and DECLARED.md of the S 166th folder, history.md (no ordinal count made).

## Departures from the C 63rd form
- Context rules: 70 percent HANDOVER.md, 75 percent one line and wrap (your standing addition), replacing 60/70/75.
- Repo line: C 63rd's git remote string and the gh login name dropped (the remote string holds an at-sign; the login was not in my sources).
- Ordinal: marked [N], seat counts; I did not count history.md.
- Added a [D] mark in the marks line, and steps for generate, ServerAliveInterval, call-site census, admission-change-per-spelling, and predictions before the first run.
- "NOT read" sentence and coordinator stamp sit above the PROVENANCE block; the C 63rd form had the stamp and the sentence inside the lines.
- RULED BY KAM section holds the required one-line "none lands" text (C 63rd carried two cards).
- Out of scope adds: look-alike spelling fix (KS-1591), documents/certifications sites, auth lists.

## [N] gaps (all go to the seat's plan QUESTION)
- Whether gdpr.ts lines 191/196/201 are unchanged at the new pin; what changed since a884cf7f3765.
- Which are the 45 GDPR cells, which pin old behaviour, and whether the 34 pin cells of PR 2275 also move.
- Every call site of the GDPR routes (S 166th did not list them; the router has no role gate in front).
- Whether look-alike spellings are in the job (mail line 31 lists them as build work).
- Whether PR 2312 touches any file the seat will touch.
- Ordinal; refusal status and body shape.

## Contradictions and doubts
1. KS-1536 is real and buildable (In Progress, priority 3, per mail line 24; "Build now: yes", "Open rule: none"). But it is NOT a simple move of a list: gdpr.ts already imports the shared isPlatformRole since PR 2275 (merged 22 Nov): GDPR_PLATFORM_ROLES = GDPR_ADMIN_ROLES.filter(isPlatformRole) (comments file line 160). What is left is gdpr.ts's own two-role list and exact-case compare via originate's hasAnyRole. The mail ("builds its own one-name list") and the comment agree on this; the prompt's "what check it uses today" is not just a hand-written list.
2. "45 tests move with it": the mail says 45 tests go red under a direct swap and so tests move; the comment says 45 existing cells go red, and also records a 34-cell pin file that passes on both sides by design. Marked [D] in the brief.
3. Ruling caveat: the 22 Nov comment says whether lower-case system_admin counts in GDPR is "a decision for Kam". S 166th reads the ks1701 card = a as settling it. I read the card whole: it names documents and certifications, and not GDPR (grep count for gdpr: 0). The change WILL widen who is admitted in GDPR (system_admin, Super_Admin and similar gain). The brief makes the seat ask the coordinator to confirm before building. You may want to decide that before sending, as an approval-class item.
4. Mail line 31 also folds "the look-alike admin spellings (a code defect)" into build work; the prompt names only gdpr.ts. The brief keeps it out of scope and has the seat ask.
5. Not a contradiction but note: the 22 Nov comment says guard G2 (gdpr.ts baseline 6) is the frozen count; the brief makes the seat run it before and after.
6. PR 2275 was merged against develop 7312e64dcf23; the gdpr.ts line numbers from S 166th (a884cf7f3765) postdate that, so they should hold, but nothing was re-read.
