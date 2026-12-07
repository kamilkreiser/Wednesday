# BRIEF: Seat C 63rd, Secuura/Blockchain-C. BUILD seat (Sonnet, a security surface). KS-1890: in `services/tenant-provisioning`, every `/api` route must refuse a caller who is not a platform admin. Plan QUESTION, WAIT, red then green, ONE PR, ONE mail READY FOR GATE, STOP. No merge, no deploy, nothing posted on Linear.

Marks: [C] read by the coordinator tonight. [S166] reported by read-only Seat S 166th, not re-read: you re-verify each at your base.

## CONTEXT RULES
- Read your statusline gauge at boot and after each gate run. At 60 percent write HANDOVER.md. Send the plan QUESTION by 70 percent. Start nothing at 75.
- Open NO memory note. Long outputs go to files in your record folder; read back counts, rc and needed lines only.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); never `--no-verify`, no force push, no `--admin`; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control.
- Work in your OWN full clone or worktree from ORIGIN's develop, never in the shared checkout `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files`. Prove it full: `git rev-parse --is-shallow-repository` prints false, `git config --get remote.origin.promisor` prints nothing. List `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees` at boot; touch no tree that is not yours. State `git branch --show-current` before the first commit.

## model: claude-sonnet-5-5
If your pane's model differs, say so first.

## IDENTITY
Seat C 63rd (lane C, pane `Secuura/Blockchain-C`; lane U is busy). Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatC-63rd/`. Ordinal: the drafter counted in history.md (2026-12-07) 'seat c 62nd' 1 and 'seat c 63rd' 0. Re-run both; if 'seat c 63rd' is no longer 0, take the next free one and say so. Mail to Wednesday only: `[Secuura/Blockchain-C -> Wednesday] <KIND> ... (Seat C 63rd)`, body line 1 `Seat C 63rd`, no at-sign. Save the boot preflight; every warning goes verbatim into the plan mail.

## AUTHORITY
Kam, live board 2026-12-07: "thanks. Keep working through the secuura tickets" [C, `kam_rulings_today.sh`]. Grants in play, by the coordinator's reading of the grants register: build lanes on tickets with real work left, each behind its QA gate, to the end of Sunday 2026-12-13; merge of gated work under the open-ended TESTED row. YOU DO NOT MERGE AND YOU DO NOT DEPLOY. Demo, production, money, messages to people, irreversible steps: Kam's. Repo `git@github.com:Secuura/Distributed_Secuura.git`; `gh api user --jq .login` prints `kksecura` under the project gh config. Push only after the push-now step.

## THE TICKET
KS-1890: Backlog, priority 2 [S166]. Its saved copies are in `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-166th/tickets/`. Scope sentence, verbatim from the description file, line 5: "services/tenant-provisioning verifies the bearer token on every /api route (index.ts:182) but checks no role on any of them." The ticket is NOT yours to move, assign, close or comment on. The key in a branch or PR title can move it through the Linear integration: read its state after the PR opens, report any move, do not undo it.

Reported, to re-verify [S166]:
- The service checks the sign-in token and no caller role on its seven routes. The gateway's seven proxies (gateway `platform.ts`, about lines 331 to 471) already require a platform admin, so the front door is closed. The only caller found is the gateway. The fault is a caller who reaches the service directly.
- The shared platform-role check is what the gateway's platform gates use (`platform.ts` about 65 to 70 and 99). Which roles count is ruled by the ks1536 and ks1701 cards (`secuura-platform-role-spellings-ks1701-1123` = a: "every site uses the one shared check"; not opened by the coordinator).
- WARNING: the ticket's own description (written at an older base) says the gateway's gate was an exact-match list of four spellings that differs from the shared helper. That conflicts with the report above. Read the gateway at your base; say which is true in the plan.
- The ticket's comment of 15 November takes the audit-log READ out of scope under Kam's 16 November rule and keeps the write routes' role question. S 166th's reading: the audit-log route returns every column, Kam ruled public audit records have personal fields removed (card `secuura-public-audit-personal-fields-1116` = a, not opened by the coordinator), so the route stays platform-only and the public view belongs to KS-2229.

## THE CODE [C]
Develop's tip `a884cf7f3765ab0c7f8b65b558c19591844a1e52` (`gh api`, 2026-12-07). Re-run `git ls-remote origin refs/heads/develop` at boot and before push. At that commit `Blockchain/Dev/services/tenant-provisioning/src/index.ts` is 744 lines, 32,487 bytes (her contents API fetch). Line 189: `app.use('/api', jwtAuthenticate());`. Seven routes follow: line 226 `app.post('/api/tenants'`, 384 `app.get('/api/tenants'`, 422 `app.get('/api/tenants/:id'`, 473 `app.patch('/api/tenants/:id/status'`, 534 `app.patch('/api/tenants/:id'`, 600 `app.delete('/api/tenants/:id'`, 698 `app.get('/api/audit-log'`. Her filtered print (route lines plus role, isPlatform, requirePlatform, super_admin, system_admin lines) shows NO role check on any of the seven; a comment at line 148 speaks of a platform-level role. She did NOT read the file whole.

## TASK
In tenant-provisioning ONLY: every one of the seven routes refuses a caller who is not a platform admin, using the ONE shared platform-role check the gateway uses. No new role list, no new spelling.

1. FIND the shared check: where it lives, and whether tenant-provisioning can import it across the package boundaries. If it cannot be imported cleanly, STOP and say so in the plan mail with options. Do NOT copy the list.
2. PROVE HOW THE GATEWAY CALLS THIS SERVICE before choosing the check. Read the gateway proxy code: is it the user's own token forwarded, or a service token, and what role does the service see? Prove it with a test or a local run, not by reading alone. This is the main risk: a change that locks out the real front door. If a proxied call from a real platform admin would be refused by the new check, that is a STOP and a QUESTION, not a workaround.
3. The refusal's status and body follow the service's existing error shape. Report it. If the service has none, use the same shape the gateway's platform gate returns for a non-admin.
4. Audit-log route: platform-only like the other six. If the ticket's 15 November comment reads otherwise at your base, say so in the plan mail.
5. CENSUS by program, not by eye: every route registered in the service at your base (an eighth route must not be missed). Save list and method; report the count in the plan.
6. Tests: for each of the seven routes, a non-admin token is refused and each ruled platform role is admitted. Red on base, green with the change; outputs saved. Whole service suite BEFORE and AFTER with counts and the failing set each time. Lint and typecheck over the service and its tests, commands named in the plan. Build `packages/shared` before the first test.

## STEPS
1. Boot: preflight saved; ordinal; identity; ls-remote develop equals the pin (moved: say so in the plan; if the file changed since the pin, STOP and mail); own clone proven full; worktree list.
2. PLAN mail (QUESTION, topic `plan confirmation`), then WAIT for the ANSWER; re-check the inbox about every 3 minutes. The plan carries: where the shared check lives and the import answer, how the gateway calls the service (read, not yet proven), which of the two gateway-list readings is true, the census, the exact edit, the branch name (default: no ticket key in it), the cells with the RED set written before the first run, the lint and typecheck commands, launcher warnings, the statusline figure.
3. Build: tests first and RED for the stated reason, then the change, then GREEN. ONE commit, message `Refs KS-1890: ...`.
4. Ask `push now? (Seat C 63rd)` and WAIT. Then push through the hook, no bypass; quote its verdict verbatim and the legs run. A hook REFUSAL is mailed, never retried. Before writing that it landed, `git ls-remote origin <branch>` in the same action. PR into develop, title starting `Refs KS-1890:`, body with a Test Evidence block (touched / ran / NOT run), no closing word. The body names the two ks1536 cards (see the ruled section). If the repo's fragment check asks for a fragment pair, write it and run `scripts/docs-fragments.mjs check`.
5. THE ONE MAIL, `[Secuura/Blockchain-C -> Wednesday] READY FOR GATE: KS-1890 tenant-provisioning role check (Seat C 63rd)`: PR number; the head's full 40-hex hash read from origin in the same action; the diff stat; the red-proof table (cell, base, head, assertion tripped); suite counts before and after; EXACTLY which roles are admitted, where the list comes from, and how the gateway's own call was proven to still pass; what was NOT measured (no live box is touched). The gate will be tier 1.
6. A ticket comment is NOT yours: draft ONE (BLUF first), mail its path, bytes and sha256, post only on a licence naming that sha256. WAIT; wrap on Wednesday's word.

## ORDER
Boot; find the check; prove the gateway call; census; plan QUESTION; WAIT; red; green; gates; push now?; WAIT; PR; READY FOR GATE; WAIT; wrap.

## OUT OF SCOPE
Merging; the QA gate; any deploy; any live box; closing, moving, assigning, prioritising or commenting on KS-1890 without a licence; changing the gateway or the shared check; any new role list; the public audit view (KS-2229); any other service, ticket or file; any message to a person; any Datasec project.

RULED BY KAM, NOT YET IN AN ARTEFACT
Two cards land in this build as the definition of who counts as a platform admin, each read whole by the coordinator tonight: `secuura-ks-1536-platform-admin-role-one-list-1106` = a ("One shared list without platform_admin, after a check") and `secuura-ks1536-bare-admin-loses-all-tenants-1107` = a. Name both in the PR body. The coordinator carries the delivered mark herself after the merge.

PROVENANCE:
- Ticket scope sentence and the reported facts | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-166th/tickets/KS-1890_description.md and /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-166th/tickets/KS-1890_comments.md | read 2026-12-07
- Develop's tip a884cf7f3765 (full hash above), file size and route lines | the coordinator's gh api and contents API fetch | read 2026-12-07
- The two ks1536 cards | the coordinator's `decision_queue.sh show`, each whole | read 2026-12-07
- Kam's words | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/kam_rulings_today.sh (live-board row) | read 2026-12-07
- Grants in play | the coordinator's reading of /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-07
- Lane C and build form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatC62_ks1691_ks1690_push_pr_ready_from_c61.md and /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatU35_ks2017_outer_catch_reads.md | read 2026-12-07
- Ordinal counts | /usr/bin/grep -i -c over /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-07

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 22:36
