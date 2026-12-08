DRAFTER REPORT: Seat C 73rd brief (PR 2318, build the confirmed plan)

DRAFT: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC73_ks2049_pr1_build_the_confirmed_plan_DRAFT.md

READ WHOLE: C 72nd HANDOVER.md; plan_mail.md; answer_plan.txt; wrap_mail.md; the C 71st brief (form); the C 72nd brief; tools/push.sh; tools/g.sh.
READ IN PART: tools/apply.py (docstring, the step keys, steps b and f, lines 155 to 198); send.py, watch.py, scan.py, make_body.py, vt_sum.py (by grep for the seat keying only); history.md (by count only); EXPIRING-GRANTS.md line 12 (first 300 characters); the C 72nd drafter report (first 12 lines); C 71st HANDOVER.md (section headings by grep). Card secuura-pr2318-ownership-check-through-gateway-two-effects-1208 by decision_queue.sh show (status open, choice None). The five KS-2049 and grant cards were NOT re-read by me.
LISTED BY NAME ONLY: C 72nd's folder and tools/ folder; 5_Project_History for seatC-7 folders (70th, 71st, 72nd; no 73rd).
NOT READ: the code in the clone; GitHub; origin; the other files in C 72nd's folder (brief_c72.txt, cards_c72.txt, callsites.txt, pr_body_*, runs/, gate448_defs/).

FIGURES (from command output):
- Draft bytes (wc -c): 9130. Over the 9,000 target by 130; the rulings block, copied verbatim, is 2225 of them.
- At-signs in the draft (/usr/bin/grep -c): 0. Positive control: the same grep on C 72nd's answer_plan.txt gives 2 (its FROM and TO lines).
- sha256 (shasum -a 256): HANDOVER.md 492ed2ea5e990b8ce9881b65792f456ada23aa75190b9a041da9b7b08883ce90 (equals the wrap mail's); plan_mail.md 3ba43459a2bc51d4ac3177ae698664905f2f31a3be556b24e91de19f44852e1a (equals the handover's); pr_body_proposed.md 7168756312d0051f7bd766a318c14e10dda2a10008eca3d00f8fc9b137d63a52 (equals the plan's).
- The RULED BY KAM block: lines 21 to 31 of the C 72nd brief, copied by program; a membership check against that file prints True. All six card ids are present; the two-effects card id is in the draft once.
- history.md, case-insensitive counts: "seat c 73rd" 0, "seat c 72nd" 0, "seat c 71st" 2 (control).
- No clock time in the draft (a grep for d:dd found nothing). The SELF-CHECK line is the placeholder.

OPEN QUESTIONS (not settled from the sources):
1. The fragment line's commit. The plan puts it in c3 (plan_mail.md line 135: "c3 B (... the fragment line)"). The handover (HANDOVER.md line 28: "The fragment line is in step f") and apply.py (step 'f', the FLOW entry near line 190) put it in c4. The draft makes a call you need to confirm or change: in KNOWN DIVERGENCE, the confirmed plan governs and the seat moves that edit to step b. Your other choice is to let the seat ask a QUESTION, which holds the build.
2. The base worktree's name. Q-BASE confirmed "worktrees/s-c72-base" (plan_mail.md line 138, answer_plan.txt line 15). Should a 73rd seat keep that name or use s-c73-base? The draft keeps the confirmed name without saying which to use.
3. Which mail is "first". This seat sends no plan mail (commission). Its first mail could be a QUESTION, the 60 STATUS or READY FOR GATE. The launcher warnings ride on whichever comes first. Do you want a boot mail instead, so the warnings reach you early?
4. The rulings block says "At the drafter's read all five were ruled as above [R]" (C 72nd brief line 31). That sentence is copied verbatim and was the C 72nd drafter's read, not mine; I did not re-read those five cards. Keep it verbatim, or add a note?
5. Context lines. The C 72nd brief, which governs, also has a STOP at 85 and its line 8. The C 71st brief has a step at 70. This brief's 60 STATUS and 78 HARD STOP replace them. The draft does not name the 85 line as superseded.
6. watch.py. HANDOVER.md line 23 says to re-key send.py (3 places) but says nothing about watch.py. watch.py line 22 filters on 'Seat C 72nd' OR 'Blockchain-C]', so it would still match without changes. The draft asks for both to be re-keyed.

LOOKED WRONG OR CONTRADICTORY:
- The fragment line, c3 against c4 (question 1).
- push.sh's R and G point at C 72nd's folder (push.sh lines 5 and 6), so it would write push_check.txt and push.out there. HANDOVER line 21 lets the builder re-point R. The draft orders both re-pointed and forbids writes in C 72nd's folder.
- The plan's statusline figure "39 percent at 02:09Z" (plan_mail.md line 184) was another pane's reading. The wrap mail corrects it to 74 at 02:14:41Z.
- The two-effects card's title reads "Inheritance handover fix, part 1 (PR 2318)", but PR 1 is the ordinary-opening rule, not inheritance. Its BLUF is accurate. This is a wording point for the owner card, not for the brief.
- C 72nd has no history.md entry ("seat c 72nd" count 0). That fits a plan-only seat, but its wrap may still owe one.
- The cancel 200 used by G8 is assumed, not read (HANDOVER line 37), and the plan confirms G8 as "Green at base and head" (plan_mail.md line 17). If cancel answers another status, the confirmed cell changes, and that is a QUESTION. The draft tells the seat to read it before c1.
