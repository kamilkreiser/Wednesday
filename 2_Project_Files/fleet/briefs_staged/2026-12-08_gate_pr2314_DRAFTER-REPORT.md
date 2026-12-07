# DRAFTER REPORT, gate 444 commission (PR 2314)

## Read (paths)
- Form: `fleet/briefs_staged/2026-12-08_gate_pr2313_commission.md`; lane layout and verdict head of `qa-checks/gate443-ks1536-gdpr-asks-platform-role-directly/` (listing, STATUS.md, first lines of verdict.md; COMMISSION.md by listing only).
- Mails, whole: `/private/tmp/wed_newmail/batch_20261207T153752Z.txt`, `...T151506Z.txt` (first mail only relevant; second is Seat S), `...T151124Z.txt` (Seat C 65th part).
- Coordinator answers: `briefs_staged/2026-12-08_seatC65_ANSWER_plan_confirmed.md`, `_ANSWER_deleted_not_seen.md`, `_ANSWER_push_now.md`, `_WRAP_word.md`.
- Builder record `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-65th/`: listing, `HANDOVER.md`, `pr_body.md`, `evidence/table.md`, `tools/mt.py` (first ~170 lines), test-cell titles from `evidence/red_final_on_base.json`, `M1_drop_revoked_check.json`, `M3_drop_preserve.json`, `logs/pr_url.txt`.

## NOT read or checked
- The 4 files at head, the test file's cells, `documentRepo` SQL, the GitHub PR body and title (only the builder's `pr_body.md`), check runs, any log content, the builder's clone content, Linear, GitHub (no network use). The coordinator's GitHub read (head, base, +150 -1, file list and per-file counts) is relayed from the brief and the WRAP word, not verified.
- The stale shared checkout was not read at all.
- Model id `claude-opus-5-5` and row G1 are copied from the gate 443 form, not re-verified.
- The tail of `mt.py` (diff and table.md writing) not read.

## Sources versus brief, or each other
1. Brief says the refusal names 'revoked' by answer B: matches. Plan-confirmed answer said keep 'deleted'; answer B withdraws that line. Plan mail's refusal text said 'Document is <status>'; the final text per `pr_body.md` is "Document is revoked and cannot be signed" (the commission says so as the builder's account).
2. READY says "documents.ts +/-12"; brief's GitHub read is +11 -1. Same total (12), different label; draft uses the GitHub figure.
3. Brief says the builder claims "0 of 704" non-terminal; true, but `mt.py` shows the builder's mock db re-implements the UPDATE status CASE itself (preserving 'deleted' as well as 'revoked'). So the table does not test the real SQL. Not in the brief; the draft asks the gate to read the real SQL (question 2c).
4. Table roles are a fixed 8 read by program, narrower than the gate 443 style harness; draft tells the gate to build its own wider list.
5. `HANDOVER.md` is chronological: its early lines still say "no edit yet" and name the OLD branch `fix/originate-sign-refuses-revoked-or-deleted`; later lines are current. Draft carries it as a candidate for the gate to confirm.
6. PR body (builder's file) states residuals R1, R2 and the search frame, but R3 to R6 appear only in the READY mail; the draft asks the gate to say so. The brief puts all of them as "stated accurately in the PR body"; for R3 to R6 the body may not state them at all (drafter's read of `pr_body.md` only; GitHub body unread).
7. Nothing in the brief found wrong. Mutant counts agree between READY, the saved JSON titles and `HANDOVER.md`.
8. No clock time was typed by the drafter; times in the draft are copied from the brief or the mails. Placeholders left: Wednesday's PROVENANCE stamp and the SELF-CHECK line.

## Counts
See the final message (wc output of the DRAFT).
