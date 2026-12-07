# Drafter report: Seat S 167th brief (read 2026-12-08)

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatS167_ks2017_comment_and_gate_followup_tickets_DRAFT.md (101 lines, 23393 bytes). No at-sign in it. SELF-CHECK time left as the token <<TIME FROM date>>; coordinator stamp left blank.

## Read WHOLE (wc lines / bytes)
- S 165th brief: 84 / 19192
- S 165th ANSWER (licence): 10 / 2273
- Gate 441 verdict: 144 / 16622
- Gate 442 verdict: 168 / 17043
- batch_20261207T121521Z.txt (U 35th): 66 / 4733
- batch_20261207T122333Z.txt (C 63rd): 38 / 3437
- batch_20261207T125846Z.txt (K 107th MERGED): 25 / 1660

## Read in part (bounded grep, not whole)
- EXPIRING-GRANTS.md: line 11 (renewed grant, EXPIRES "END OF SUNDAY 2026-12-13") and line 13 (close-on-merge, EXPIRES "END OF MONDAY 2026-12-14") by grep, text cut at about 2200 characters, so the tail of each row is not read. Line 89, 94 and 100 (the older DEAD rows) matched the grep and were not used.
- Daily note 2026-12-07.md: bounded grep -o only, for the tooling item.
- history.md: two counts only (165th = 1, 166th = 0).

## NOT read
- Any Linear or GitHub state; KS-2017's scope text; the U 35th comment draft file and probe files; push.out; C 63rd's folder; S 164th and S 165th record folders (named as kit, not opened); EXPIRING-GRANTS lines outside the greps.

## Departures from the S 165th form
- Parts are A (comment draft plus Done assessment), B (ticket drafts), C (later, KS-1890); S 165th had A (Done moves) and B (follow-ups after a merge word). Reason: the commission.
- Added a YOUR NUMBER paragraph near the top, and an ordinal check that expects 0 for 167th with the 165th as positive control. Reason: S 166th left no history entry.
- Dropped the move-tool section (no Done move is commissioned; the seat only assesses). Kit line says a licensed tool will be named later.
- Added a BOUNDARIES section (the S 165th form had them inside OUT OF SCOPE and CONTEXT RULES). Reason: the commission lists them.
- AUTHORITY cites two rows (lines 11 and 13); S 165th cited only line 13.
- Added a HOLD rule for the three G442 tickets (file only after PR 2312 merges and the coordinator's word).
- Added explicit mail forms 1 to 6 (plan, drafts, wait, licence by path and sha256, verify, wrap), folded from S 165th's steps and its ANSWER wording.
- The duplicate search is required "shown in the mail (query and result)", per the commission; S 165th asked for it less explicitly.

## Items whose source was not found
- None missing. Tooling item: found in U 35th's mail (both parts) and the daily note (generate step and ServerAliveInterval=30 ruling). The ssh-drop cause is NOT established by any source (mail says only that the second push with ServerAliveInterval=30 landed).
- Not found anywhere: the file names/services for the two TS2835 tests (ks1544, ks497) and which service holds them; the brief tells the seat to read them from GitHub.

## Contradictions and gaps against the prompt
1. Prompt says "index.ts 11 unused imports". Sources say index.ts LINE 11 (C 63rd: "index.ts:11 unused imports"; gate 442: line 11 `createHash`, `randomBytes`, 2 eslint warnings). The brief follows the sources and says so.
2. Prompt calls the logger hole "now with gate 441's measurements behind it". Gate 441 measured the logger only through the issue handler at head (32/32 answered, logger threw 0 times at head; 23 of 32 no answer at base). That is not the same as the logger itself still throwing on direct input (U 35th's probe). The brief tells the seat to state both and not merge them.
3. Gate 442 grades G442-2312-2 Medium (prompt gave no grade); G442-2312-1 Medium; -3 and -4 Low. Brief carries the gate's grades.
4. Prompt says the "ssh drop in the push hook" is a tooling item; U 35th's mail gives it as a drop DURING the hook, not at a measured time, and cause unestablished. Brief says so.
5. The close-on-merge condition "gate passed at the merged head": gate 441 head acddf534... and K 107th's mail says the PR head branch stayed at that head, so it holds by the mails; the seat must confirm on GitHub (marked [C]).
6. KS-2017 state: K 107th read In Progress, 2 comments; U 35th's old comment draft (1042 bytes) may already be one of them. Brief asks the seat to check.
7. The old U 35th draft's line 1 says nothing is merged (gate 441 item 12b), so it must not be licensed as written; the brief commissions a fresh draft.
