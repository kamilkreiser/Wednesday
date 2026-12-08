# DRAFTER REPORT: gate 447 commission (PR 2317)

## Checks on the draft (COMMISSION_DRAFT.md)
- Bytes: 21,965 (cap 22,000; I had to trim from 24,324, so the margin is thin: any edit by you needs a cut elsewhere).
- At-sign count 0; control string count 1.
- Head 2430a17f... appears twice and equals your head (assert).
- Every Kam label and detail quoted is a byte-substring of its card file (12 asserts, 5 cards). Status from files: signature-check ruled a; who-may-sign ruled c; registration ruled a; sign-in ruled c; wallet-fix-newly-refuses OPEN (choice None).
- PROVENANCE: 16 lines, all match the form, all paths exist.
- Tool and path check: node 24 dir (seatC-66th) exists yes; gate438 verdict.md yes; gate446 lane yes; Blockchain worktrees dir yes (named only as a no-go zone); decision_queue.sh yes; briefs_staged yes. The 446 commission names no tool script for the gate to run; its scripts/run-shell-suites.sh was dropped (workflow-only). Gate447 lane folder was empty, now holds only the draft.
- GitHub read as kksecura (user check printed kksecura), GET only.

## Disagreements
1. Check rows: builder's mail (00:40:36Z) lists 14 rows, most in progress. My read: 15 rows, one page; Dependency Audit now FAILURE (check id 147105502381, no output text), Infrastructure Security Scan, Schemathesis success; two rows named Code Security Gates (one skipped, one in progress); build still in progress. Mail vs checks_head.txt.
2. Builder's mail says Dependency Audit in progress; it is red, and develop's push run has no Dependency Audit row. Possible link to PR 2316 (not rebased here); unproven, handed to gate G9.
3. Mixed-case rule: coordinator ANSWER_plan_confirmation asks "ONE named step"; the diff has an inline `if` in verifyCIP8Signature, no named function. Answer vs diff.
4. PR body NOT run list omits hook legs 3, 4, 8 (13/16 legs, not a pass) that the mail states. Mail vs body.
5. Board times in body (10:14:04, 10:40:03) vs store ruled_ts (10:14:30, 10:40:30): the known 26 s difference; both appear in the commission.
6. Brief's sign-in card reading: card text says link route "does not check that the challenge was issued for the address nor that it is unused"; the diff adds a third check, expiry (consume then 400), not named in the card. Card vs diff (an addition, gate G1/G8).
7. HANDOVER first STATE block says two local commits, not pushed; later blocks and GitHub say pushed. Stale line in HANDOVER.
8. HANDOVER closing scan: body 3 hits (card id included); final body 2 hits (mail). Consistent in time, not a conflict; gate controls it.
9. Wallet-fix card says four refusals; body lists five bullets (one is link-route 400s; script and Byron share a bullet). Not a conflict, but the gate's table may add a fifth.
10. Your facts (head, base, 2 commits, 4 files, +503 -2, per-file counts, develop tip) all agree with pr.json and files.json.

## Could not do
- I did not run anything (no tests, tsc, clone); every claim about behaviour is from the diff text and the builder's figures. I did not read the two new test files' bodies, the full cip8.ts at head, or any job log. The gate's census frame (G2) is my design, unchecked against the repo tree.
- The commission keeps the 446 rule against running anything from the builder's folder; the node 24 binary there is run only as a copy in _work (my decision; strike it if you prefer).
