# Drafter report: Seat K 111th brief, PR 2315 merge

DRAFT: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatK111_merge_pr2315_DRAFT.md
Measured size of the DRAFT: 19928 bytes by wc -c (cap 20000). At-sign count 0. Run of equals signs 0. SELF-CHECK carries the token STAMP.

## What I took from where
Opened whole:
- K 109th sent brief (seatK109_merge_pr2314.md), K 110th sent brief (seatK110_merge_pr2312.md)
- K 109th ANSWER_plan_confirmed, GO_pr2314, WRAP_word (all three, cat)
- gate 445 verdict.md (whole, 104 lines by wc -l)
- K 110th HANDOVER.md (whole; 56 lines by wc -l)
Opened partly:
- build seat's PR body, 5_Project_History/2026-12-08_seatC-68th/mail/pr_body.md: wc -c 8050; lines 26, 38, 58 and 3 to 31, 34 to 40, 55 to 72 read; scans for Kam/ruled/closing words ran on the whole file, but I did not read lines 41 to 54 in full.
- EXPIRING-GRANTS.md: grep -n only; lines 11, 61 (and an old dead row at 89) returned. Cited 61 and 11.
- merge_k110.py: grep -n of the `if PIN ==` / `if PIN in` lines only. Last `if PIN ==` is line 57 (pin b710068941da); the KS-1690 line is 62.
- history.md: grep -c / grep -n only ('seat k 111th' 0, 'seat k 110th' 1, heading line 69).
Listing only (never opened): K 110th and K 109th `tools/`, `evidence/`, `mail/` folders; K 109th HANDOVER.md (read only by grep of lines 10 to 47 earlier; cited as 57 lines by wc -l); K 110th DECLARED.md; worktrees/s-k108-base (ls -d only, exists); the other briefs in briefs_staged; STATE of the gate 445 folder (COMMISSION.md, STATUS.md listed, not read except one grep of COMMISSION line 33).
Squash line measured by printf: 87 bytes, sha256 starts 9a0e782e244a.

## Departures from the forms
- Body step is a CORRECTION (four replace edits) not an append: new tool pr_body_k111.py to derive from K 109th's pr_body_k109.py; diff goes in the plan QUESTION before any PATCH (per your instruction).
- No PR 2312 file-list compare and no off-tip proof; PR 2316 named as a do-not-touch PR instead of PR 2312.
- THE HOLD paragraph added as the first section.
- Kit assembled from two records (K 110th tools; K 109th on-tip evidence forms; body tool from K 109th). The two forms never ran together.
- GO form: kept K 109th's (no body lines); the READY carries the body sha256 and the PR body check at merge time. Wednesday may want a body line in the GO: your call.
- Gate-notes section added (N1 to N9 not conditions), short.
- Proposed NOT-run bullet wording is mine, built from the gate's Smallest-change words; placement (end of the existing NOT run list) is my reading of the build seat's file, not the live body.
- Trimmed to fit the cap: dropped K 109th trap lists items and some explanatory sentences.

## Carried unverified from the forms
- That K 109th's evidence files (boot, measure_tree, ready, verify_merged, go_form_k109.txt, pr_body_k109.py, derive files) exist and are the ON-TIP forms: seen in listings and K 110th's HANDOVER ("For an on-tip row use K 109th's") only.
- That K 110th's `merged` is free of the PR 2312 note read (K 110th brief says to drop it; I did not open it).
- That pr_k110 refuses a body PATCH (K 110th HANDOVER says so).
- K 109th trap numbers (1 body edit starts check runs; 2 fixed file names; 3 body pin must move; 4 protect clone name) from K 109th HANDOVER grep lines 23 to 26, not whole.
- Develop CI on the squash of 2312 unfinished at K 110th's wrap: from K 110th HANDOVER.
- mail subjects, ordinal guard form, budget percentages, KS-1831 read via ks_states tool: all copied from the forms.
- All GitHub facts (PR state, head, base, develop tip, PR 2316 head, title, KS-1148 lane, card secuura-ks1831-wallet-registration-not-proven-1208 open, ruling at 06:56, bf ids): from your message, marked "Wednesday's read", not re-read. No network call was made.

## Open doubts, look hardest here
1. The body quotes Kam's option a as "Made-up test signatures are refused outside test systems" under the heading "What Kam ruled", while body line 27 says made-up values are refused on EVERY system, which you say is Wednesday's decision. The body does not attribute line 27 to Kam, but a reader of the heading would. I made it a plan open doubt for the seat, not an edit; you may want to rule on it before sending.
2. The placement of the new NOT-run line and the exact place of the "(a short mock value; ...)" parenthesis were read in the build seat's file, not live; the brief makes any mismatch a QUESTION.
3. Line 25 of the body says "is ruled (c)" about card secuura-ks1831-who-may-sign-a-document-1207: a Kam ruling not in your list. I listed it as an expected scan hit; I did not verify that card.
4. Closing-word scan: my grep of the body used a broad regex (Kam, ruled, close/fix/resolve forms); the zero for closing keywords was not separately control-tested on the file by me. The brief has the seat run it with a control.
5. The brief says K 109th HANDOVER traps 1 to 4 apply; I did not read that file whole.
6. At-sign rule: the gate says the npm scope is noble, and the body line 26 as read in the build seat's file has no at-sign; if the live body differs, the seat asks.
