STARTABLE: YES (after Tuesday's stamp; the unstamped kit holds 11 lines of four underscores (ten slots and the last line); `stamp_check.py` exits 0 with 178 claims and 178 measured)

# B2333 DRAFTER REPORT (Opus, lane M) - MPS records kit R361: MPS #232 and MPS #231 (MPSCALC-233, -316, -297) and the product owner's 2026-11-30 ruling
Clock: first read Mon 30 Nov 2026 16:20:44 AEDT, last build 16:41:27 AEDT (`date`). Written: `2026-11-30_B2333_SEAT-R361_mps-records-231-232.md` (129998 bytes, 367 lines, ASCII), its `.measured` sidecar (178 lines) and this report, under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s349/d2333/` (texts2333.py, records2333.py, maps.py, gen_sources.py, build_kit.py, kit_template.md, fill2333.py, jira_get.py, jsearch.py, jfull.py, rows.py, scan.py (copy), raw files in `src/`, job logs in `logs/`, GitHub JSON in `gh/`, `card_1130.txt`, `rulings_today.txt`, `_quarantine/` with the two earlier sidecar versions).

## BLUF
- **Recorded through MPS #230 / C-194 / BACKLOG row [B2119-CLOSE-1]** (by program: root main ba5ae05d, newest heading `### C-194` at 3678, `### C-195` 0; BACKLOG ends at 6410 with that row; JIRA.md last section B2119 at 939; history top entry B2119). BACKLOG rows carry B-number ids, not item numbers, so "item NNN" is the row id.
- **Unrecorded landings (closed PRs, newest 50 by update, merged_at not null): exactly two above 230, MPS #232 (00:37:46Z, squash 37e43b95) then MPS #231 (01:12:19Z, squash 1cf29eae).** Open PRs 0. Positive control: MPS #230 reads 6 times in CLARIFICATIONS. The commission's pointers (231, 232) matched the frame.
- **The kit records:** ONE entry C-195; THREE comments (MPSCALC-233 stays open, MPSCALC-316 move candidate, MPSCALC-297 stays open); at most ONE move (slot MOVE `NONE` or `316`, default NONE); BACKLOG rows [B2333-DONE-1], [B2333-OWED-1] (words outside the ruling), [B2333-OWED-2] (dev stub derived copy name), [B2333-OWED-3] (browser drift in the hosted web job); one JIRA.md section; one history entry. No create, no ticket filed.
- **Form = B2119's** (STATUS channel, marks, REFUSE AT ONCE, THE WORK 0 to 7, HOLD R, Stamp slots, last line `READ-WHOLE-BY-TUESDAY: ____`); CARD-195 replaced by **CARD-1130** (exactly `A-BOTH`); B2119's STATUS Deviations 1 to 9 folded in (Deviation 1, the wrong code sentences, becomes a Step-3 check of every "what changed" sentence against THE POINTERS before any write).
- **Scans:** the project's scanner copy (`.tools/b2119/scan.py`, sha256 d21a053d...2514, equal to b2108's), 14 controls fire, over 4 comment texts (316 in both forms), 2 outcome sentences, 4 record texts (line by line, exemptions removed): 0 hits. The drafter's own extra list (double quote, URL, newline, branch, card id, placeholder, non-ASCII): 7 controls fire, 0 hits. It caught one real hit on my first draft (`S4.json` reads as finding id S4); reworded.

## Facts re-measured (instrument, control)
- PR 232: 1 file web/e2e/b46-home.spec.ts +8 -1, blob f4161823; squash 37e43b95, one parent c295071b, tree 12a0f779 = head 2851a3d1's tree. PR 231: 8 files +178 -29, squash 1cf29eae, one parent 37e43b95; main's tree differs from head 084724d4's tree only on web/e2e/b46-home.spec.ts (and its two parent trees), so the 8 paths carry the reviewed blobs; compare 37e43b95...084724d4 diverged 2/1.
- CI: both squashes 8 of 8 check runs success, 4 analyses 0 results each, open alerts 0. Web logs: 149 files, 1750 tests, stub 261/17, api-off 162/1, 0 vulnerabilities, markers 0/57, six b46-home rows pass (lines 686-691 and 735-740). Dotnet: 0 warnings, Engine 743, Import 198, Api 3681 (232) and 3695 (231; +14 = 7 new cells x 2 hosts; the V0_C grep reads 7 at main and 0 at c295071b, control V0_ 17).
- **The red, measured:** PR 231 runs at 09:57 and 11:43 AEDT both checked out merge 3162bf6 onto c295071b: 6 failed / 255 passed / 17 skipped (Expected flex-end, Received flow-end). The 11:43 run started six minutes after PR 232 merged yet used the old merge (why: UNMEASURED). The 11:54 run merged onto 37e43b95: 261/17. Runner image 20261122.9.1 (red and green runs of 11-30) vs 20261116.202.1 (green main run of 11-26); release notes: Chrome 157.0.8103.78 to 158.0.8127.36 in 20261122.9. The logs print no browser version: a version-shaped Chrome reads 0 lines; the bare word reads 2, both inside "Monochrome". I first misread a count here and fixed the kit.
- Every code sentence in the texts was checked against the raw file at 1cf29eae (23 pointers P01-P23, each 1 line, control 0). The review map has 34 rows (RV1-16, RF1-7, SV1-9, SF1-3), each 1 line, control 0. 15 blobs equal their tree entries.
- Jira (GET; token in-process): 433 issues / 268 Done / 165 not Done; MPSCALC-434 404. 233: 6 comments (41502). 316: 6 (41503), label needs-ruling. 297: 7 (41507). All Backlog. The acceptance hashes are in the kit; the reader reproduced B2119's 426, 433 and 297 figures. Markers *-30NOV: 0. Their controls (*-26NOV) find their key alone. zzqxnonexist: 0.
- Hosted: C-188 debb5e28 (no later deploy entry, C-189 to C-194); compare debb5e28...main 10/0, 26 files (25 + b46-home; union by program equal).

## D-decisions (drafter's, for Tuesday to overturn)
- D1 No create; owed lines are three BACKLOG rows, Corrections lines, and MPSCALC-233 (for the ruling's second part).
- D2 MPS #232 is recorded on MPSCALC-297 (its line-1 spec is b46-home.spec.ts, by the ticket's own comment 41507/40946 numbering), although the builder kit B2311 named no ticket. The comment says no ruling rests on it.
- D3 Corrections: [B2108-OWED-2] (derived half met; create/edit half is the ruling's second part), [B2108-OWED-4] (derived clones now take the lock), [B2108-OWED-5] (deploy target 1cf29eae plus MPS #231's two answer changes), [B1703-OWED-4] (stands, now e260149d).
- D4 Markers `REC-LAND-<key>-30NOV`.

## Questions for Tuesday (each with a default)
- Q-1 Model: Sonnet (C7 line 97, G3 line 110; models_latest line 23). Default Sonnet.
- Q-2 **Slot MOVE.** Default **NONE**. My reading: leave 316 open. Comment 41503 held it for a product-owner question (whether the agreed sentence reaches the two schema places), and the 11-30 ruling does not speak of that. The label needs-ruling stands, and the review notes that the reference message's "customer at most 200" has no unit word. Moving it means you read the reach yourself under C-79: that is supportable, but it is your reading, not his.
- Q-3 **The ruling's last sentence** ("One change with its own review; nothing deployed."): the scanner bans `deployed`. Default: the texts quote the first three clauses verbatim and describe the last sentence. Alternative: quote it whole in the entry only, with an exact-string exemption (a kit change).
- Q-4 Time: the board says 07:32 (kam_rulings_today) and the store says 07:33:04. Default: the texts say 07:32 as relayed, with no store time.
- Q-5 **Count conflict:** B2306 FOR-RECORDS says "the three messages DONE" (the reference message plus two edited ones). The card's words name the three as account manager, delivery site and opportunity notes, held in two strings. Default: the texts follow the card.
- Q-6 The 297 comment (D2). Default: write it. To drop it, the kit loses one key (a kit change).
- Q-7 Whether the product owner was told of the two-change split (FOR-RECORDS line 10 says you would tell him on the board): UNMEASURED by me. Default: the texts call it the coordinator's call and claim nothing more.
- Q-8 A ticket for any owed row. Default none.

## UNMEASURED
- Other rulings entered from his words rather than taps: DRAFTER_RULES fence 1 forbids `decision_queue.sh list`, which is stricter than the commission's "show, list", so I ran `show` of the one known id only. kam_rulings_today for 11-26 to 11-30 shows MPS taps only on 11-26 (195) and 11-30 (1130).
- Why the 11:43 PR run used the stale merge. The hosted site (relayed). The seat's helpers and dry run (not run: no seat output exists).

## Chain inputs
| Step | Inputs | Made by |
|---|---|---|
| 0 | kit, sidecar, root files, tmux, df | BASE |
| 1 | `.tools/b2119/*.py` shape, scan.py copy | BASE |
| 2 | sources, GitHub, Jira, Step-0 copies | BASE, Step 0 |
| 3 | kit texts, Step-2 facts, `.tools/b2333/scan.py` | kit, Steps 1-2 |
| 4 | Step-3 payloads, snap_before | Steps 2-3 |
| 5 | comment ids, move result, before-copies | Steps 0, 4 |
| 6 | records branch, refs-before, lock | Steps 0, 5 |
| 7 | logs | Steps 0-6 |

## Outside the fences (disclosure)
- I copied `jira_get.py`, `jsearch.py`, `rows.py`, `texts.py` and `fill_sidecar.py` from `fleet/state/s329/d2119/` into my scratch, and edited my copy of rows.py with `sed -i ''` (scratch only).
- `decision_queue.sh show datasec-mps-clone-ref-and-length-words-1130` ran once into `card_1130.txt` and was printed whole (15 lines). `kam_rulings_today.sh` for today went whole into `rulings_today.txt` (29 lines; it may hold non-MPS messages), and I read it only through an MPS filter. For 11-26 to 11-29 it ran piped through an MPS filter.
- Git on the project root, read verbs only: rev-parse, status, show, diff --cached, for-each-ref, remote -v, config user.email, log. Two commands were refused by the hook before they ran (`stash list`, `symbolic-ref`).
- `gh api -X GET` on the MPS repo and on `actions/runner-images` release tags. Jira GETs only.
- Twice I moved my own sidecar from the briefs folder into scratch `_quarantine/` with `mv` before re-running `--init`.
- No az, ssh, docker, hosted request, Jira or GitHub write, mail or message. Nothing deleted. I did not read any OXPd or NexusAI lane file, the `%20` folder, `briefs_staged/`, the scoreboard or `_ledger.md`.
