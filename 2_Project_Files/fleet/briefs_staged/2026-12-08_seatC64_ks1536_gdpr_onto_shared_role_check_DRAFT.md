# BRIEF: Seat C 64th, Secuura/Blockchain-C. BUILD seat (Sonnet, a security surface). KS-1536: in originate's `gdpr.ts`, move the platform-role check onto the shared platform-role check, with the GDPR tests that pin the old behaviour moving with it. Plan QUESTION, WAIT, red then green, ONE PR against develop, ONE mail READY FOR GATE, STOP. No merge, no deploy, nothing posted on Linear.

Marks: [C] carried from the coordinator (her GitHub read of 2026-12-07T13:03:50Z). [S166] reported by read-only Seat S 166th (mail lines and record lines given), not re-read by the drafter against code: you re-verify each at your base. [N] not established by the drafter: you establish it at your base and put it in your plan QUESTION. [D] a doubt: two sources differ; both are shown.

## CONTEXT RULES
- Read your statusline gauge at boot and after each gate run. At 70 percent write HANDOVER.md. At 75 percent mail ONE line and wrap. Send the plan QUESTION well before 70.
- Open NO memory note. Long outputs go to files in your record folder; read back counts and rc only.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); never `--no-verify`, no force push, no `--admin`; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control; never pass a count through `head` or `cut`.
- Work in your OWN full clone from ORIGIN's develop, never in the shared checkout `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files`. Prove it full: `git rev-parse --is-shallow-repository` prints false, `git config --get remote.origin.promisor` prints nothing. List `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees` at boot; touch no tree that is not yours. State `git branch --show-current` before the first commit. No git in the shared checkout.

## model: claude-sonnet-5-5
If your pane's model differs, say so first.

## IDENTITY
Seat C 64th (lane C, pane `Secuura/Blockchain-C`). Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatC-64th/`. Ordinal [N]: the drafter did not count history.md. Count 'seat c 63rd' and 'seat c 64th' in `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md`; if 'seat c 64th' is not 0, take the next free ordinal and say so. Mail to Wednesday only: `[Secuura/Blockchain-C -> Wednesday] <KIND> ... (Seat C 64th)`, body line 1 `Seat C 64th`, no at-sign. Save the boot preflight; every warning goes verbatim into the plan mail.

## AUTHORITY
Owner's live-board words, 2026-12-07 17:48: "thanks. Keep working through the secuura tickets" [C].
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 11 (card `secuura-grants-reask-after-stop-1206` = b, renewed 2026-12-07). EXPIRES words: "END OF SUNDAY 2026-12-13". Scope words about build lanes: "build lanes on tickets with real work left, each behind its QA gate". The same row says the DEPLOY grant is NOT renewed: no deploy starts without its own card.
YOU DO NOT MERGE AND YOU DO NOT DEPLOY. Demo, production, money, messages to people, irreversible steps: Kam's. The repo is Secuura/Distributed_Secuura on GitHub; use the remote the clone already has. Push only after the push-now step.

## THE TICKET
KS-1536: In Progress, priority 3 [S166, mail line 24]. Saved copies are in the PROVENANCE paths below. Title, description line 1: "One role vocabulary, seven divergent lists: platform_admin is a super-role to the gateway and an ordinary tenant user to the key policy". The ticket is NOT yours to move, assign, close or comment on. The key in a branch or PR title can move it through the Linear integration: read its state after the PR opens, report any move, do not undo it.

What S 166th reported [S166, mail lines 24-31], to re-verify:
- "At the tip: the headline fault is fixed where I looked. The gateway's platform gates ask the shared check (platform.ts 65-70, 99). Leftover: originate gdpr.ts 191 still builds its own one-name list and checks through originate's own helper (196, 201). I did not recount every list." (mail line 27). At develop a884cf7f3765, not the tip below.
- The service is originate. The file, from the 22 November ticket comment (comments file line 179): `Blockchain/Dev/services/originate/src/routes/gdpr.ts`.
- What the check is today, from the 22 November ticket comment (comments file lines 156-162): PR 2275 made `GDPR_PLATFORM_ROLES = GDPR_ADMIN_ROLES.filter(isPlatformRole)`, with the shared `isPlatformRole` imported. The value is still `['SYSTEM_ADMIN']`, and originate's `hasAnyRole` keeps folding `SUPER_ADMIN` and `super_admin` into it. The file's own two-role list is `['SYSTEM_ADMIN','ORG_ADMIN']` (comments file line 177). gdpr.ts compares role letter case exactly; the router has no role gate in front (comments file lines 162, 169).
- The shared check: `isPlatformRole`, in `packages/shared/src/security/keyRevokePolicy.ts` (description lines 17, 36; comments file lines 6-10). It upper-cases the claim, so it folds letter case; its set is `{SYSTEM_ADMIN, SUPER_ADMIN}` (comments file line 10). adminConfig.ts and certifications.ts already ask it (comments file line 160).
- The tests: "the 22 November comment says the direct swap turned 45 GDPR tests red, so tests move with it" (mail line 31). The comment itself (comments file line 162): the shared predicate asked directly "also turned 45 existing GDPR cells red", because it would also make `system_admin`, `System_Admin`, `Super_Admin`, `sUPER_ADMIN` and `SYSTEM_admin` platform roles in gdpr.ts, measured over 21 spellings.
- Rulings [S166, mail lines 28-30]: `secuura-ks-1536-platform-admin-role-one-list-1106` = a; `secuura-ks1536-bare-admin-loses-all-tenants-1107` = a; `secuura-platform-role-spellings-ks1701-1123` = a ("Every site uses the one shared check: SYSTEM_ADMIN and SUPER_ADMIN in any capitalisation count as platform admin", card file `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-166th/evidence/cards/secuura-platform-role-spellings-ks1701-1123.txt`, ruled 2026-11-23, delivered by PR 2289). Every option on that card keeps platform_admin refused.
- CAVEAT [S166, mail line 28]: "the part of that card I read names documents and certifications, not GDPR." The drafter read the card whole: its text names documents and certifications and does not name GDPR. The 22 November comment (comments file line 169) calls lower-case `system_admin` in GDPR "a decision for Kam". Whether the ks1701 card settles it for GDPR is therefore S 166th's reading, not a card naming GDPR.
- [D] Doubt on "45 tests move with it". The mail says 45 GDPR tests turn red under a direct swap. The comment says 45 existing cells go red under the swap, and PR 2275 added one new file of 34 pin cells that pass on both sides. Which cells are the 45, which of them pin the old behaviour and must move, and whether the 34 pins also move: [N]. Establish by running at your base (see the build steps).
- [N] Mail line 31 also lists "the look-alike admin spellings (a code defect)" as build work, and "Demo's role count is still owed". Whether look-alike spellings (KS-1591: dotless-i, long-s, array role) are inside your job: NOT established. Do not fix them; say in the plan how the shared check treats them in gdpr.ts, and ask.

## STATE OF THE WORLD [C]
- Develop's tip is `9e21b3b3c20d9a9930c75f7c107ed61fab68e5e2` (the squash of PR 2311), read 2026-12-07T13:03:50Z. You pin develop yourself at boot with `git ls-remote origin refs/heads/develop` and say the sha; re-run before push.
- PR 2312 (KS-1890, tenant-provisioning, head `b710068941daaaa32804e548ec27337f3e62e4d2`) is open, gated and NOT merged. It is expected to merge on 8 Dec. Read its file list on GitHub, read only. List the files you will touch and say whether any is also in PR 2312. You do not touch PR 2312.
- S 166th read gdpr.ts at a884cf7f3765. Develop has moved. Re-read gdpr.ts at your pin and say whether lines 191, 196 and 201 are still where S 166th put them. If the file changed since, say what changed.

## TASK
In originate's `gdpr.ts` ONLY: the platform-role check asks the ONE shared platform-role check (`isPlatformRole`), with no list or look-alike of its own. The GDPR tests that pin the old behaviour move with it. No new role list, no new spelling.

1. FIND at your base: every place in gdpr.ts that decides who is a platform role or an admin (S 166th named 191, 196, 201). State what each does today. Census by program, not by eye: save the list.
2. LIST EVERY CALL SITE of every GDPR route (every service, the gateway, tests, scripts, frontends). Show in the plan QUESTION, per caller, the role it presents and that it is not newly refused. A caller that would be refused is a STOP and a question, not a decision. The router has no role gate in front today, so check what role claims real callers carry.
3. SHOW THE ADMISSION CHANGE per spelling, by running the real functions over the 21 spellings the 22 November comment used (or your own list, stated). The expected change: lower-case and mixed-case system_admin and super-admin spellings that the file refuses today become admitted. State exactly who gains and who loses. If anyone who is admitted today is refused after, STOP and ask. If lower-case `system_admin` gains, say that the ks1701 card names documents and certifications and not GDPR, and ask the coordinator to confirm it covers this before you build.
4. The refusal's status and body stay as the file has them today. Report them.
5. Tests: the cells that pin the old behaviour move with the change (state which, and why each moves). Each ruled platform role is admitted; a non-admin is refused; platform_admin stays refused. Whole originate suite BEFORE and AFTER with counts and the failing set each time. The packages/shared guard `ks1536-one-role-vocabulary` (G2, its frozen count of inline role lists in gdpr.ts, baseline 6) must still pass; run it before and after and say what it does. Lint and typecheck over the touched files and their tests, commands named in the plan. Build `packages/shared` before the first test.

## STEPS
1. Boot: preflight saved; ordinal; identity; `git ls-remote origin refs/heads/develop` pinned and said; own clone proven full; worktree list; PR 2312 file list read.
2. Run `npm --prefix services/originate run generate` from `Blockchain/Dev` in the fresh clone before the first push (the pre-push hook's leg 14 fails without the generated Prisma client).
3. PLAN mail (QUESTION, topic `plan confirmation`), then WAIT for the ANSWER; re-check the inbox about every 3 minutes. The plan carries: the pin sha; whether gdpr.ts moved since a884cf7f3765; the census; every call site and the proof that no real caller is newly refused; the admission change per spelling; the [D] and [N] items above, settled or still open; the files you will touch and whether any is in PR 2312; the exact edit; the branch name (default: no ticket key in it); PREDICTIONS written before the first run (which cells go red at base, which go green at head, with names and counts); the lint and typecheck commands; launcher warnings; the statusline figure.
4. Build: write predictions first, then run. Tests first and RED for the stated reason, then the change, then GREEN. ONE commit, message `Refs KS-1536: ...`.
5. Ask `push now? (Seat C 64th)` and WAIT. Then push through the hook, no bypass. Put ServerAliveInterval=30 on the ssh command of every push. Quote the hook's verdict verbatim and the legs run. A hook REFUSAL is mailed, never retried; if a push drops, mail the verdict and ask; a second push uses the same commit. Before writing that it landed, `git ls-remote origin <branch>` in the same action. PR into develop, title starting `Refs KS-1536:`, body with a Test Evidence block (touched / ran / NOT run), no closing word. The body names the three ruled cards in the AUTHORITY section above. If the repo's fragment check asks for a fragment pair, write it and run `scripts/docs-fragments.mjs check`.
6. THE ONE MAIL, `[Secuura/Blockchain-C -> Wednesday] READY FOR GATE: KS-1536 gdpr.ts onto the shared platform-role check (Seat C 64th)`: PR number; the head's full 40-hex hash read from origin in the same action; the diff stat; the red-proof table (cell, base, head, assertion tripped); suite counts before and after; the guard G2 result before and after; EXACTLY who is admitted and refused now versus before, per spelling; the call-site list and how no real caller is newly refused; what was NOT measured. This is a tier 1 security surface: an independent QA gate reads the PR before any merge. You do not ask for a merge.
7. A ticket comment is NOT yours: draft ONE (BLUF first), mail its path, bytes and sha256, post only on a licence naming that sha256. WAIT; wrap on Wednesday's word.

## ORDER
Boot; pin; find the check; list call sites; admission change; plan QUESTION; WAIT; predictions; red; green; gates; push now?; WAIT; PR; READY FOR GATE; WAIT; wrap.

## OUT OF SCOPE
Merging; the QA gate; any deploy; any live box; any container or stack unless the coordinator says Docker is open; closing, moving, assigning, prioritising or commenting on KS-1536 without a licence; changing the shared check or any file other than gdpr.ts and its tests; any new role list; the look-alike spelling fix (KS-1591) unless the coordinator says so; auth's lists; documents and certifications sites; PR 2312 and tenant-provisioning; any other service, ticket or file; any message to a person; any Datasec project.

RULED BY KAM, NOT YET IN AN ARTEFACT
None of the owner's ruled cards lands in this brief (S 166th found KS-1536 needs no new rule); the coordinator carries every other undelivered card herself.

NOT read by the drafter: gdpr.ts itself, develop, PR 2312, PR 2275, the gate verdicts, and the S 166th record files other than the KS-1536 tickets and the ks1701 card.

PROVENANCE:
- Pin and finding on gdpr.ts 191, 196, 201; rulings; 45 tests; caveat | /private/tmp/wed_newmail/batch_20261207T113029Z.txt | read 2026-12-08
- Ticket text, 22 November comments on PR 2275, guard G2, the 21 spellings | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-166th/tickets/KS-1536_comments.md | read 2026-12-08
- Ticket title and the seven-list table | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-166th/tickets/KS-1536_description.md | read 2026-12-08
- The ks1701 card text and its ruling | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-166th/evidence/cards/secuura-platform-role-spellings-ks1701-1123.txt | read 2026-12-08
- Grant row line 11, expiry and scope words | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-08
- Develop tip, PR 2312 state, the owner's 17:48 words | the coordinator's GitHub read of 2026-12-07T13:03:50Z and live-board read | read 2026-12-07
- Form, lessons on generate, ServerAliveInterval and hook verdict | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatC63_ks1890_tenant_provisioning_role_check.md , /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatC63_NOTE_generate_before_leg14.md and /private/tmp/wed_newmail/batch_20261207T122333Z.txt | read 2026-12-08

Coordinator stamp: <<COORDINATOR STAMP: one line, hers to fill>>

SELF-CHECK: re-read end-to-end for contradictions | <<TIME FROM date>>
