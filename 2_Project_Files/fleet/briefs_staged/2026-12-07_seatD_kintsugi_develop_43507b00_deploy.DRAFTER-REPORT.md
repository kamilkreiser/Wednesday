# DRAFTER REPORT: Seat D 97th, Kintsugi round k48, develop 43507b009dfc (drafted 2026-12-07; no box, no server, no Linear, no GitHub, no git command, no mail; local files and the decision store's show verb only)

Brief: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatD_kintsugi_develop_43507b00_deploy.md`
**wc of the brief: 174 lines, 50,013 bytes.** First line starts `# BRIEF:`; its count of stop/hold/checkpoint (case-insensitive) = 0. Sections present: `## CONTEXT RULES`, `## RULED BY KAM, NOT YET IN AN ARTEFACT`, the plan QUESTION (section 4), `PROVENANCE:` (25 lines, each `- fact | /absolute/source | read 2026-12-07`, checked by a script: 0 malformed), last line `SELF-CHECK: re-read end-to-end for contradictions | @@SELFCHECK@@`.

## THE HEADLINE FOR THE COORDINATOR
1. **KS-2396 lives in the ANCHORING service.** This round rebuilds and recreates the wallet-signing service that every round since k37 has kept on the never-touch list (KS-535). The card names KS-2396 but not "anchoring"; the model's rule needs the GO to quote a lift. I made that a COORDINATOR TO FILL (H3, STAMP Q1).
2. **The card's literal scope cannot fit the disk.** k47 ended at 64,150 MB free against a 60,000 MB build gate. PR 2302 and 2304 change the lock files of about sixteen services, judging by the file names in the K 99th and K 100th records (names only, no diff read). The brief proposes {anchoring, security} (both named on the card) with disk and verdict conditions, falling back to {anchoring}. The coordinator must not tell Kam that 2302 and 2304 "went to Kintsugi" in full.
3. **KS-2400: from the files, I think the round can finish without PR 2308, provided the set leaves out originate and migrations.** Evidence: (a) gate 438's `_work/apk_dockerfiles.txt` and `_work/head/Blockchain/Dev/services/anchoring/Dockerfile` (PR 2308's head; its only parent is 43507b009dfc, and its eleven files do not include anchoring or security). Neither Dockerfile has an `apk add` line. Both use FROM `node:24-alpine` at lines 8, 15 and 35. (b) `REC96/tools/batch_build_d96.sh` line 107 builds with `docker compose ... build $line`, with no `--pull`. (c) `basecheck_d96b.sh` line 39 STOPS if a new image's Alpine release differs from its rollback's. Not established: what `node:24-alpine` the box holds, and any compose `pull_policy`. The brief has the seat measure these three things read-only before the plan question, and stop and mail, changing nothing, if any of them fails.

## READ WHOLE
- `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_seatD95_kintsugi_k47_deploy.md` (the model, 168 lines)
- `.../2026-11-30_seatD95_kintsugi_k47_deploy_DRAFTER-REPORT.md`
- `.../2026-12-01_seatD95_kintsugi_k47_ADDENDUM-1_recounts_mail_auth.md` (stamped version)
- `.../2026-12-01_seatD96_kintsugi_k47_ADDENDUM-2_phase1_auth_originate.md`
- `.../2026-12-07_seatU31_ks2400_continue_from_u30.md` (newest form)
- `.../2026-12-07_seat_ks2400_postgres_client_base_image.md`, `.../2026-12-07_seat_ks2396_singpass_actor_source.md`
- `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-01_seatD-96th/HANDOVER.md`, `mail/08_status_b.txt`, `mail/go_kintsugi.licence`
- history.md lines 165 to 182 (D 96th and D 95th entries) and the K 99th to K 103rd entries (lines 8 to 14, 30 to 37, 46 to 53, 68 to 74, 117 to 124)
- gate 437 verdict (whole); gate 438 verdict lines 1 to 50 (the whole file is 50 lines; line 50 is an unfilled `__NOTES__` placeholder, and its pins carry `__PIN1__`/`__PIN2__`/`__CMP__` placeholders: the verdict is uncommitted and maybe unfinished)
- the card itself by `decision_queue.sh show` (choice b, ruled_ts 2026-12-07T16:40:25+11:00; it confirms the coordinator's quoted text)

## READ IN PART
- EXPIRING-GRANTS.md: the first 12 table rows (lines 9 to 20; rows 10 and 14 whole, row 9 whole, the others' first 300 characters) and line 34 (the DEAD deploy row) in part. **The row relied on: line 10**, quoted in AUTHORITY. Line 14's auth bracket is quoted for what the seat leaves alone.
- D 96th's DECLARED.md (items 1 to 18, truncated lines), `tools/` (grep only: build, pull, alpine)
- D 94th's `m5_table.txt` (anchoring, security, nft-certificate, wallet-connector rows) and `m5_commits.txt` (lines 11 to 37)
- Gate verdicts, line 1 only: 433, 434, 435, 436, 318. I read the hits for deploy and migration in 433, 434 and 436 by `grep -o` with context.
- The U28 KS-2393 brief (paths by grep only: `services/security`)
- K 99th and K 100th record folders (grep of `package-lock.json` path names only)

## COULD NOT CONFIRM
- Anything on the box today. Develop's tip after 43507b009dfc.
- The exact file lists of PR 2302, 2304 and 2305. The lock-file names come from greps of the merge seats' records, so the "about sixteen services" figure is approximate.
- The full build-input delta of anchoring (base 6185f0f1ace8) and security (base caace2ef3d61) to the pin. Only D 94th's list at 013afdf5ed42 was read.
- The gate verdicts for anchoring's shared keys that are not in auth's set: KS-1081 `2ad55ceceb7c`, KS-1104 `96b87083d1f1`, KS-2032 `e348b0208894` and KS-2125 `6f5ac0ec59ad`. (KS-2316 `aff83df1b23d` was accepted by name as gate 414 for auth.)
- Whether the box's local `node:24-alpine` predates Alpine 3.25, and whether compose sets a `pull_policy`.
- The build cost of anchoring and security.
- Whether security uses `.env.local` as its env_file. ADDENDUM 1 lists four services at 013afdf5ed42, and security is not among them.
- The 60-vs-59 migration figure. Gate 436 applied 60 migration files to a scratch database; Kintsugi's tracker reads 59/058 by the record. Probably a counting difference, not established.
- KS-2396's Linear state (In Progress by the K 103rd record).
- The swap tool's HELD list contents (whether nft-certificate is on it).

## COORDINATOR TO FILL (4)
1. H3: confirm that the card is the lift for rebuilding and recreating `anchoring`, and quote it in the GO.
2. Section 2: the ship set the ANSWER licenses (drafter's default {anchoring, security} with conditions, falling back to {anchoring}).
3. STAMP: the rulings block (date, read-whole statement, answers to Q1 to Q8).
4. STAMP Q5: whether D 96th's stale-gauge usage-gate ruling (`USAGE_GATE_ALLOW_STALE=1` when the pane reads under 98) stands for D 97th.

## ORDINAL EVIDENCE
Over `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md` (39,634 lines):
- `/usr/bin/grep -a -i -c 'seat d 97th'` = **0**; heading regex `^## .*seat d 97th` = **0**. The same goes for 98th, 99th and 100th.
- Positive control: the heading regex for `seat d 96th` = 2 lines, 165 (D 96th's own heading) and 174 (D 95th's heading naming D 96th, the trap D 96th declared). Plain count = 4.
- Folders: the newest D folders are `2026-12-01_seatD-95th` and `2026-12-01_seatD-96th`; there is no `seatD-97th`.
- **Ordinal: D 97th.** Round stamp k48 follows D 96th's "Next stamp k48", priors 36.

## DEPARTURES FROM THE MODEL, AND WHY
- **One mail before any box change, not boot-plan then STATUS A.** The commission asks for a plan QUESTION that carries measured facts. The read-only ITEM 0 therefore runs before it (the card says "the seat measures the box first"), and the plan question replaces both the boot plan mail and STATUS A. Launcher warnings go in it verbatim.
- **KS-2400 section added, prominent and near the top**, with a three-condition rule and a STOP-and-mail. The commission requires this.
- **Anchoring moves from never-touch to the set (H3)**, with new controls. Its StartedAt is now expected to move. KS-535 must read equal after the recreate. Non-final must be 0 before the swap. No request goes to anchoring. A `singpass` image-content count on the built, running and rollback images serves as LC-A.
- **The ship table is reshaped** around the card's five PRs and the disk headroom (about 4 GB over the gate, against the model's about 10.6 GB). The model's shared-only measurement (k47 Q4) is left out, because option (i) stands.
- **Auth: the model's "auth HELD" is replaced** by the register line 14 bracket. Auth shipped at k47, so the seat leaves alone `.env.local`, its backup, the ACS settings, the Azure resources and every auth route. No `az` command is allowed.
- **Phase 2 is not expected** (STAMP Q7). The model allowed a separate GO LIVE-CHECK for LC-B; I kept that door but defaulted it to none.
- **STATUS B adds** a DRAFT FOR THE OWNER sentence for Stuart and a KS-2396 ticket comment drafted to a file (bytes, sha256, posted only on licence). Both were required by the commission.
- **Section 13 "stop-and-mail" list folded:** the STOP conditions sit at their sections (H2, H3, H6, H7, KS-2400, section 5). This keeps the brief at 50 KB against the model's 67 KB, but there is no single consolidated list. The coordinator may want one.
- **The model's sections 8 (consequences) and 9 (traps) are shortened.** The traps are carried by naming D 96th's DECLARED and HANDOVER item 7 and the key standing lines.
- **The STAMP sits before PROVENANCE**, because the required last line is the SELF-CHECK.

## MY THREE BIGGEST RISKS FOR THIS ROUND
1. **Recreating anchoring, the service that signs and submits Cardano transactions.** If the recreate changes its wallet environment, or happens during an in-flight submission, the damage is on a public ledger and cannot be undone. The mitigations are in H3: KS-535 equal before and after, non-final 0 before the swap, no request, and anchoring swapped last. A rollback is a second recreate of the same service.
2. **Disk and base drift together.** About 4 GB of headroom over the 60,000 MB gate is roughly one build. If the box's local `node:24-alpine` has been refreshed to Alpine 3.25 (cause unknown), `basecheck` stops the round after a build has already spent the disk. With no prune allowed, the box is left nearer the floor. The brief makes the seat measure the base and predict cost before the GO.
3. **Over-claiming what shipped.** The card tells Kam that 2302, 2304, 2305 and 2306 "go with it". Only the images actually rebuilt carry them. originate, auth and about a dozen other services stay on their earlier images, and originate cannot be rebuilt until KS-2400 is fixed. An answer to Stuart or a ticket comment that says "develop is on Kintsugi" would be false. The brief makes the seat state per-service running commits and a one-line reach/no-reach per PR.
