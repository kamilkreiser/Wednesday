# DRAFTER REPORT: Seat C 68th brief (KS-1831 PR 1, table, probe, push and raise)

## 1. Contradictions with the premises or the clone
None found. HANDOVER.md sha256 by my shasum: 5d67f9f761e4946032cde189a5f30ea459ab067b3ac8b4d1532510e57aaf52f6, equal to the coordinator's. Clone worktrees/s-c67-a: HEAD b11297a4125491f5d556ba5052a365aed7f2a072, parent 45e0ad4bbd5d92b739b74ff514c898815a56052b, subject "Refs KS-1831: sign counts only a genuine signature by the signer's registered wallet", branch fix/originate-sign-counts-only-the-registered-wallet, `status --short` empty, show --stat 10 files +535 -18. Two side notes, not contradictions: (a) originate's node_modules/.prisma/client already exists in the clone, so the generate step will likely be a no-op; the brief keeps it as decided. (b) The CSL package is not in auth's own node_modules but is hoisted in the clone's root node_modules; the brief says so.

## 2. Reads
Read whole: C 67th HANDOVER.md; the C 67th brief (staged); the C 66th brief (staged); C66 ANSWER_plan; C66 ANSWER_blake2b_and_wrap; C67 ANSWER_plan_confirmed; C67 WRAP_word; C65 ANSWER_push_now.
Read in part or by grep/ls: history.md (counts 'seat c 68th' 0, 'seat c 67th' 1 at line 1, 'seat c 66th' 1; first 3 lines); EXPIRING-GRANTS.md line 11; auth package.json (CSL line 16); listings of the C 67th record folder, its tools/, evidence/, logs/; the C 66th tools/ listing; node24 bin listing plus `node --version` (v24.23.0); existence of evidence/brief_c66.txt (28374 bytes); ks1831_comment_draft.md byte count (1411, content not read).
NOT read: KS-1831 on the board; the decision card's live state (decision_queue.sh not run); any C 67th log, evidence file or tool content; c65_push.py's content; ANSWER_plan.txt and ANSWER_wrap.txt in the C 67th folder (listed only); any source file in the clone.

## 3. Where load-bearing facts came from
- Step list, 18 cells, suite figures, NOT ESTABLISHED wording, ks860, image question: C 67th HANDOVER.md.
- Table and control dimensions: C 66th brief, THE BEFORE-AND-AFTER TABLE, copied without change.
- Mail shapes, context and shell rules, AUTHORITY wording, RULED BY KAM quotation, PR body list: C 67th brief.
- Message change (document id and nonce), sign-wallet untouched, no mock path, script/Byron limit, probe as probe only: C66 ANSWER_plan.
- Exact 1.8.0, new direct dependency, node 24: C66 ANSWER_blake2b_and_wrap.
- typeof short check, non-string 500 to 400: C67 ANSWER_plan_confirmed.
- Clone left for C 68th, KS-2433, KS-2434, NOT ESTABLISHED going to this brief: C67 WRAP_word.
- KS-2432 for sign-wallet, "tier 1", the 15-minute hook, the 70-percent push line: the coordinator's task message only (no file I read names KS-2432; the C 67th brief said about 16 minutes).
- Push-now question contents: shaped to what C65 ANSWER_push_now checks (commit, branch, develop equal to base, branch not on origin, table summary with non-terminal differing count and control differing).

## 4. Wording choices the sources did not settle
- Table at base: "each side's genuine cell signs the message THAT side's /sign/request answers", because base issues the older message without nonce or document id. The C 66th text does not say.
- Base and control runs placed in copies or a scratch worktree under the record folder, with the clone ending byte-equal to b11297a4; the sources do not say where.
- The non-string signature is NOT added as a table dimension (the table is kept exactly as the C 66th brief defines it); it is covered by the test cell.
- Gate base figures: taken from the C 67th's n24base_summary.txt, the seat to say which it re-ran. The coordinator may want base re-run.
- The second NOT ESTABLISHED line is quoted from the HANDOVER's NOT MINE section ("whether the originate image installs noble from its own lock is NOT run."), the closest verbatim text; the HANDOVER's READY line names only the mock-prefix one.
- PR body: the /sign/request line glosses the change as "now carries the document id and nonce" (from C66 ANSWER_plan Q3).
- "never git commit --amend" added to the shell rules line to carry D.
- Read order points the seat at the C 67th folder's evidence/brief_c67.txt (exists) for the ruling to copy into the PR body.
CUT for the cap: the C 66th call-site floor and line pointers; the C 67th brief's NOT-read prose shortened; the ORDER line compressed.

## 5. Counts
wc -c: brief 16983 bytes (under the 17,000 cap); this report about 4.6 KB (exact figure in the final message). Brief at-sign count by grep -c: 0; control grep -ic provenance: 1. Provenance lines: 14, each with exactly three cells.
