STARTABLE: YES (after Tuesday's stamp; the unstamped kit holds 11 lines of four underscores (ten slots and the last line); `stamp_check.py` exits 0 with 215 claims and 215 measured)

# B2350 DRAFTER REPORT (Opus, lane M) - MPS records kit R364: MPS #232, MPS #231 and MPS #233 (MPSCALC-233, -316, -297) and the product owner's 2026-11-30 ruling; supersedes B2333
Clock: first read Mon 30 Nov 2026 20:15:18 AEDT, last build 20:27:58 AEDT, sidecar filled 20:29:04, `stamp_check` rc=0 at 20:29:46 (`date`). Written: `2026-11-30_B2350_SEAT-R364_mps-records-231-233.md` (154602 bytes, 432 lines, ASCII), its `.measured` sidecar (215 lines, 47969 bytes) and this report, under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2350/` (texts2350.py, records2350.py, maps2350.py, gen_sources2350.py, edit2350.py, build_kit2350.py, fill2350.py, kit_template.md, jira_get.py, jsearch.py, jfull.py, rows.py, scan.py (copy), raw files at main in `src/`, MPS #233 job logs in `logs/`, GitHub JSON in `gh/`, card_1130.txt, rulings_today.txt, ticket_233.txt, rows.txt, marker_searches.txt, `_quarantine/` with the first sidecar).

## BLUF
- **Recorded through MPS #230 / C-194 / BACKLOG row [B2119-CLOSE-1]** (by program: root main ba5ae05d, newest heading `### C-194` at 3678, `### C-195` 0; BACKLOG ends at 6410, that row at 6405; JIRA.md last section B2119 at 939 of 945; history top entry B2119). BACKLOG rows carry B-number ids, not item numbers. Root records are byte-unchanged since B2333's read (CLARIFICATIONS sha256 b38506e4..., `cmp` main = working tree).
- **Unrecorded landings (closed PRs, newest 50 by update, merged_at not null): exactly three above 230: MPS #232 (00:37:46Z, 37e43b95), MPS #231 (01:12:19Z, 1cf29eae), MPS #233 (08:47:01Z, 10b7bbdc = code main).** Open PRs 0. Positive control: MPS #230 reads 6 times in CLARIFICATIONS. The commission's pointers (231, 232, 233) matched the frame.
- **B2333 (R361) was never launched**: no `.pre-stamp` (0), no B2333/R361 STATUS in the project Briefs, no `.tools/b2333`, no `records/b2333`. The kit says it is superseded and must not be launched; I did not touch B2333's files.
- **The kit writes:** ONE entry C-195 (three landings, one ruling, readings, six owed lines, Corrections); THREE comments (MPSCALC-233, -316, -297); at most TWO moves (slot MOVE `NONE` / `233` / `316` / `233+316`, default NONE; 297 never); BACKLOG rows [B2350-DONE-1] and [B2350-OWED-1] to [B2350-OWED-6]; one JIRA.md section; one history entry. No create, no ticket filed.
- **Change from B2333:** MPS #233 built the ruling's second part, so MPSCALC-233 moves from COMMENT ONLY to MOVE candidate (every line reads met, with three limits recorded and none ruled). The 316 and 297 texts are B2333's, with every file:line re-read at 10b7bbdc (QuoteEndpoints :1472/:1476/:1458 became :1489/:1493/:1475; docs/API.md :436-437/:444 became :442-443/:450).
- **Gate B2345's two Lows, checked at source:** L1 (lock throughput): QuoteEndpoints.cs:151 `lock (store.RefLock)` then :152 `lock (q.Lock)`, `store.Save(q)` at :233, written as [B2350-OWED-4]. L2: `rules/branches/main` = ONE org ruleset (Security scan rule, 24139430, active) with deletion, non_fast_forward, code_scanning and `required_status_checks: []`; `branches/main/protection` 404. Written as [B2350-OWED-5]. Also measured: the head 1a484125 read 9 of 9 check runs success, the last at 19:46:08 AEDT, before the 19:47:01 merge.

## Facts re-measured (instrument, control)
- PR 233: 28 files, +323 -46 (files list = squash stats); squash 10b7bbdc has one parent 1cf29eae, and its tree 46581c24 equals the head 1a484125's tree. Check runs 8/8 success; workflow runs ci 46384660790 and Push on main 46384660787 both success; 4 analyses with 0 results (23/63/103/50 rules); open alerts 0.
- Web log 141731855855 (1563 lines): 149 files, 1750 tests, stub 261/17, api-off 162/1, 0 vulnerabilities, markers 0/57, the six b46-home rows pass at lines 667-672, image 20261122.9.1. Dotnet log 141731856047: 0 warnings, 0 errors, Engine 743, Import 198, Api 3713. That is 3695 + 18, the 9 new cells × 2 hosts. The RefUnique file holds 9 `public async Task` (control: 9 [Fact]/[Theory]) and reads 404 at 1cf29eae.
- compare: 1cf29eae...main 1/0/28 files; c295071b...main 3/0/30; debb5e28...main 11/0/47 (B2333's 26 ∪ PR 233's 28 = 47 by program, 7 overlap).
- Pointers: P01-P31 each found on exactly one line, control 0. Dtos.cs:72's member line is on 4 lines, so it has no pointer id and the kit says so. Review map: 61 rows (RV1-16, RF1-7, SV1-9, SF1-3, GV1-18, GF1-9), each found on one line, control 0. 16 blobs at 10b7bbdc each equal their tree entry (build asserts). SOURCE.txt:2 names 7518a58b; contents of the contract at 7518a58b = f9cf30a6 = main's; compare 10b7bbdc...7518a58b diverged 1/1. schema.ts holds 7518a58b on 1 line.
- Jira (GET; token in-process, never printed): 433 issues / 268 Done / 165 not Done; MPSCALC-434 404. 233: 6 comments (41502). 316: 6 (41503). 297: 7 (41507). All Backlog. The hashes equal B2333's table, and the reader reproduces B2119's 426 and 433 figures. Markers *-30NOV 0; *-26NOV controls each find their key alone; zzqxnonexist 0.
- Scans (the project's scanner copy, sha256 d21a053d... = .tools/b2119/scan.py): 5 filled comments, 2 outcome sentences and 4 record texts give 0 hits; its 14 controls fire. My extra list (adds test-cell names `RefB_`/`V0_C`) has 8 controls, all fire.

## D-decisions (drafter's, for Tuesday to overturn)
- D1 No create; owed lines are six BACKLOG rows and Corrections lines.
- D2 MPS #232 recorded on MPSCALC-297 (as B2333).
- D3 Corrections: [B2108-OWED-2] fully met on the server (derived by #231, create/edit by #233; the legacy pairs and the restart stand); [B2108-OWED-4] now false for derived, create and edit, with its cost line continuing as [B2350-OWED-4]; [B2108-OWED-5] target 10b7bbdc and must name #231's and #233's answer changes; [B1703-OWED-4] stands with 7518a58b.
- D4 FOR-RECORDS (g), the existence answer, is recorded in the entry as not a defect, with no row. Gate I3 (a fixture) is in the entry only.
- D5 The 233 comment covers both #231 and #233 (both CHECKS fills); the 316 comment adds one sentence saying #233 changed no length message.

## Questions for Tuesday (each with a default)
- Q-1 Model: Sonnet (C7 line 97, G3 line 110, models_latest line 23 `claude-sonnet-5-5`; brief_seat.sh:31 defaults to opus, so the level goes in the quotes). Default Sonnet.
- Q-2 **Slot MOVE.** Default **NONE**. My reading: **`233`** is supportable under C-79: it is merged, all five lines read met, both reviews are GO, CI is green on both squashes, and B2345 FOR-RECORDS line 8 hands the call to the records pass. The three limits (spaces-only is blank; legacy shared refs still save; the dev stub does not refuse) sit outside the ticket's server acceptance and are rows. The Low L1 is a cost and does not stand against a clause. **316: leave open** (B2333's reading: the schema-places reach is unruled, the needs-ruling label stands, and the customer clause has no unit word).
- Q-3 The ruling's last sentence: the scanner bans `deployed`. Default: quote the first three clauses verbatim and describe the last (as B2333).
- Q-4 Time: the board says 07:32 and the store says 07:33:04. Default: 07:32 as relayed.
- Q-5 Count conflict (as B2333): B2306 RF4 "three messages DONE" counts the reference message; the card names account manager, delivery site and notes (two strings). Default: follow the card.
- Q-6 Whether the product owner was told of the two-change split: UNMEASURED. Default: written as the coordinator's call only.
- Q-7 [B2350-OWED-5] (org ruleset, required checks empty): default a row only. Whether to raise it with the org owner is yours.
- Q-8 Kit B2333's disposition: default you quarantine or mark it. I did not touch it.

## Conflicts found
- B2306 FOR-RECORDS (RF2/RF3: "233 STAYS OPEN, Part B NOT BUILT") is superseded by MPS #233. The kit says so (review readings, item 5).
- B2345 FOR-RECORDS line 3 "PR number: fill at open; most likely 233": confirmed #233.
- The commission says "B2306, B2317 and B2345 gates": matched. The B2333 report said "178 claims"; this kit has 215 (more scope).

## UNMEASURED
- Rulings entered from his words rather than taps: `decision_queue.sh list` is forbidden by DRAFTER_RULES fence 1, so I ran `show` of the one known id. Today's rulings list shows one MPS line (07:32, this card).
- The stub lines of create and save (relayed from GF3, with no pointer); what the web screens show for a refusal; the runner image release notes and the 11-26 image version (relayed from B2333, not re-run); why the 11:43 PR run used the stale merge.
- The seat's helpers and dry run (no seat output exists). READ LOAD: the kit plus the sidecar plus the WHOLE sources come to about 280 kB, close to the 300 kB a Sonnet seat reads.

## Chain inputs
| Step | Inputs | Made by |
|---|---|---|
| 0 | kit, sidecar, root files, tmux, df | BASE |
| 1 | `.tools/b2119/*.py` shape, scan.py copy | BASE |
| 2 | sources, GitHub (incl. rules of main), Jira, Step-0 copies | BASE, Step 0 |
| 3 | kit texts, Step-2 facts, `.tools/b2350/scan.py` | kit, Steps 1-2 |
| 4 | Step-3 payloads, snap_before | Steps 2-3 |
| 5 | comment ids, move results, before-copies | Steps 0, 4 |
| 6 | records branch, refs-before, lock | Steps 0, 5 |
| 7 | logs | Steps 0-6 |

## Outside the fences (disclosure)
- I copied jira_get.py, jsearch.py and scan.py, plus jfull.py and rows.py (path-rewritten), from `fleet/state/s349/d2333/` into my scratch. I read B2333's scratch scripts, template and job logs read-only and reused its 231/232 logs by path.
- `decision_queue.sh show datasec-mps-clone-ref-and-length-words-1130` ran once into card_1130.txt. `kam_rulings_today.sh` ran once (37 lines) into rulings_today.txt, read through an MPS filter.
- Git on the project root: read verbs only (rev-parse, status, show, log). `gh api -X GET` only, including rules/branches/main, rulesets and branches/main/protection (the last answered 404). Jira GETs only.
- I moved my own first sidecar into scratch `_quarantine/` with `mv` before re-running `--init`.
- No az, ssh, docker, hosted request, Jira or GitHub write, mail or message; nothing deleted. I did not read the `%20` folder, briefs_staged, the scoreboard, `_ledger.md` or any NexusAI/OXPd lane file.
