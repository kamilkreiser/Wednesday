# BRIEF: Seat S 149th, Secuura/Blockchain-S. ONE READ-ONLY CODE READ, one round. What do the merged sign-in rules do for an admin or user WITH NO ORGANISATION? No write of any kind anywhere outside your record folder: no Linear write, no GitHub write, no box, no Kintsugi, no demo, no git command except read verbs in the work tree named below. Sonnet (claude-sonnet-5-5), routing row C7.

## WHY (Kam's ruling, pasted)
Kam ruled card secuura-kintsugi-users-no-organisation-1130 = a on the live board 2026-11-30 21:32 ("Read the code first"). Option a's detail, verbatim: "A read-only seat reads what the new rules do for an admin and a user with no organisation, with file and line, and it comes back to you with the consequence in plain words. Nothing changes on Kintsugi."
Context (read by Wednesday): Seat D 94th re-counted Kintsugi on 30 Nov: ALL 31 users have organization_id NULL (ORG_ADMIN 3, ISSUER_ADMIN 6, OWNER 9, USER 9 invited, VERIFIER 2, SYSTEM_ADMIN 2); 15 organisations exist, none has a user. Kam ruled on 3 Sep (the KS-764 card on org-less callers, ruled "refuse" on 3 Sep) that an organisation-bounded admin with NO organisation is refused (403) for API-key revocation. Auth on Kintsugi is held at base d4ffc8308249; develop is 013afdf5ed42.

## WHAT TO READ (code at develop 013afdf5ed42, in the work tree below; files, not git objects)
WORK TREE: /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d94-base (Seat D 94th's clone, detached at 013afdf5ed42; it is a PARTIAL clone: read FILES in the checked-out tree; do not run git log, git show or git grep on objects; `git -C <tree> rev-parse HEAD` is allowed and must print 013afdf5ed42...). Do not modify, check out or fetch in it.
The merged changes to read (squash shas, carried from Seat S 148th's READY, verified merged by Wednesday on GitHub 30 Nov): KS-2316 PR 2288 8c2c24d37074 and PR 2290 aff83df1b23d; KS-2287 PR 2267 90ef2cf004e3; KS-2300 PR 2268 6999021db7e4. They live mainly in Blockchain/Dev/services/auth/src/routes/users.ts (1818 lines at develop, wc read by Wednesday) and the helpers it calls (find them by reading, e.g. an admin-scope helper).
Answer, with file:line at 013afdf5ed42 for every claim, for EACH of these callers, where the caller's own organization_id is NULL:
Q1. ORG_ADMIN: list users; create a user (POST /api/users/admin/create); change a user (PATCH /api/users/admin/:id: role, status, verification level, organisation); approve a verification request; make a placeholder (stub) user. For each: allowed for whom / refused with what status / empty result.
Q2. ISSUER_ADMIN and OWNER: the same actions where the code treats them differently from ORG_ADMIN.
Q3. A plain USER (incl. an invited one, status invited) with no organisation: sign-in, the invite-claim path (KS-2272, routes/auth.ts), and any route these four tickets changed that a USER can call.
Q4. Platform admins (SYSTEM_ADMIN, SUPER_ADMIN, any case): is anything changed for them by these PRs? (S 146th's KS-2316 comment db525eb5 says case-variant platform admins gain access: confirm or correct, with the line.)
Q5. THE CONSEQUENCE ON KINTSUGI, in plain words, for the 31 counted users: who could still do what they do today after sign-in ships, who would be refused, who would see nothing. Say which of these follows Kam's 3 Sep rule (org-less admin refused) and which is new.
Q6. What would have to change for the org-less admins to work: data (assign organisations) or code. Do NOT propose a fix; name the two paths and what each touches.
Mark every sentence: READ (file:line) or NOT ESTABLISHED. Never infer behaviour from a test name or a comment alone: read the branch that runs.

## BUDGET AND STEPS
Read only; about 25 percent context for the read, findings file by 45 percent. No plan question is needed (no write): read, then ONE mail.
1. Ordinal: history.md 'seat s 149th' must read 0 (Wednesday read 0 at 22:09; control 'seat s 148th' 1); list the folder for seatS-149th. REC = /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-149th (create it).
2. Read; write REC/FINDINGS_s149.md (Q1 to Q6, a table of caller x action -> result with file:line).
3. ONE mail: subject "[Secuura/Blockchain-S -> Wednesday] READY: org-less sign-in code read (Seat S 149th)", body line 1 "Seat S 149th", the findings whole, plus a DRAFT card text for Kam (plain words: the consequence and the two paths), marked "DRAFT for Wednesday, not filed".
4. Wrap on Wednesday's ANSWER only: history entry at the top of history.md, HANDOVER.md, DECLARED.md; leave the pane open.
Rules carried from the S 146th to S 148th briefs: absolute paths, never cd; never rm; keys only inside python; mail from the project's own inbox to wednesday-agent only; act only on mail naming (Seat S 149th); a grep zero needs a positive control; no extranet call (quote the session hook if it invites one); search ONLY Secuura folders (Seat S 148th searched every gate verdict folder, which can hold other clients' files: do not).

RULED BY KAM, NOT YET IN AN ARTEFACT
- secuura-kintsugi-users-no-organisation-1130 = a (2026-11-30 21:32): this round is its artefact; Wednesday marks it delivered at the launch and writes the card from your READY.

PROVENANCE:
- Kam's ruling and option a's text | bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-kintsugi-users-no-organisation-1130 (the card Wednesday wrote) | read 2026-11-30
- The 31 users all org NULL, by role; 15 empty organisations | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-11-30_seatD-94th/FINDINGS_d94.md section M4 | read 2026-11-30 (Wednesday, in D 94th's READY mail, whole)
- Kam's 3 Sep org-less 403 ruling | decision_queue.sh list all, the KS-764 org-less caller card of 3 Sep, ruled refuse | read 2026-11-30 (Wednesday, the list line)
- The four squash shas and PR numbers, merged on develop | gh api repos/Secuura/Distributed_Secuura/pulls/<n> (merged=true, base develop) | read 2026-11-30 (Wednesday)
- Work tree HEAD 013afdf5ed42, users.ts 1818 lines, the routes folder listing | git rev-parse, wc -l, ls in the work tree | read 2026-11-30 (Wednesday)
- The partial-clone fact | Seat D 95th's drafter report (promisor true, not shallow) | read 2026-11-30 (Wednesday, in its return)
- KS-2316 comment db525eb5 on case-variant platform admins | Seat S 148th's READY deploy-owed table | read 2026-11-30 (Wednesday, quoted there; the comment itself unread by Wednesday)

SELF-CHECK: re-read end-to-end for contradictions | 2026-11-30 22:09 | Wednesday wrote it and re-read it whole; one read-only round, no write but the record folder and one mail.
