STARTABLE: YES — lane C (OXR3, seat X280): owed 339 (LIMIT-Q) is open at 2e356dc0 and fully prototyped (red 8 rows at BASE, green 162, mutants 3 of 3 MATCH, CHECKS 10 of 10, stamp_check rc 0); owed 274's E08 part has no code left (records-class).

# B2659D drafter report (commission B2659, lane C; read-only drafter, Opus)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2659D_SEAT-X280_oxpd2-job-reader-refuses-what-the-rules-refuse.md` (58595 bytes, sha256 `2b20d0cc82fb85d4b2460e6b61af9cc9db339e41fae39becde3fed9777523eca` at 21:23:52), sidecar `.measured` beside it (103 claims, 103 measured; `stamp_check.py <kit>` rc 0; `--selftest` printed `selftest: OK`). Seat reading total about 120 KB with the kit (DERIVED from `wc -c`, itemised in the kit's READ WHOLE). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s423/d2659d/`. Seat id X280: `ls briefs | grep -c -i X280` 0, control X268 4. Form copied from the newest landed kit of the same kind and size: kit X268 (`2026-12-05_B2631C_SEAT-X268_...`, PR 188), read whole.

## Differences from the sweep, first
1. **274 (E08) is not code work in this lane.** The sweep's OXR3 ticket sentence asks to "tie E08's release guard to the uploaded folder". At 2e356dc0 that is already done by K05 (`test_release_followups.py:156`), and "E08 scans every source file of the Server outside its OXPd 2 folder" is done by K03 (`:129`, 25 `.cs` files by the same walk), not by E08 itself (`test_oxpd1_edition.py:435` still reads `ServerHost.cs` only). The 2026-12-05 records pass read E08 alone and kept 274 open; kit X268 reached the same reading. Only "one start of the edition's host" is left, and that needs a host and a heavy slot, which this lane does not hold. **To R420 or the next records pass** (Q-C1, Q-C5).
2. The sweep marks 339 CARRIED. I re-measured it: BACKLOG item 339 (BACKLOG sha256 `d056cada`, equal to the sweep's copy), and the hole by probe at BASE (`uploads []` for a guard line inside a quoted value).
3. Main's push run at BASE is `47499933652`: `total: 5099` on each leg, rules `Ran 161`, `RULES: clean (1128 files)`. Kit X268's numbers were 4985 / 160 / 1125. The kit carries the new numbers.

## BLUF
- **The rule (D1).** Two lines go into `plain_jobs`: `if repo_rules.check_spellings(lines): return set()`. The job reader then refuses EVERY workflow in which the rules job's own R6 spelling rule finds any line. It calls R6; it does not copy it, and it does not name the shapes it refuses. So it is conservative, not a recogniser. `jobs()`, the two consumers, `repo_rules.py` and `release_guard.py` are unchanged.
- **The cell (K29) has 8 forged rows.** These are the 6 shapes in verdict B2633 m1/m2 plus 2 escape forms (`''` and `\"`). Each is red at BASE and gives uploads and packaging `["linux"]` after the change. There are also 2 controls (an open quote inside a block scalar, a quote inside a plain scalar) and 2 pins on the real workflow.
- **Size:** 3 files, +48/-3 lines, FLOOR 161 -> 162, `REVIEWED_WORKFLOW` unchanged. No slot, no .NET. Builder Opus C2, one G1 gate, round 1 of 2.

## Facts re-measured (instrument; control)
- main `2e356dc0c4570c70170fd4663e94a055497db1f0`: `gh api -X GET commits/main` at 21:09:17. 7 check-runs success, open PRs 0, `matching-refs/heads/b2659d` 0 (control b2631c 1), branch list 197, `x280|b2659d` 0 (control x268 1).
- Tarball: 1128 files. `diff` against the sweep's `tree.txt` shows them equal. The three owned files' sha256 equal kit X268's PREDICTED head values.
- Census: 161 indented `def test_` (column-1 0) = FLOOR 161 (`ci.yml:253`). BASE unittest `Ran 161`, `OK`.
- Prototype (`drafter-tools/chain.sh`, run 3 times from BASE; the final run is run3):
  - red-first: `FAILED (failures=9)` (K29 8, floor 1);
  - after the edition edit: `FAILED (failures=1)`;
  - green: `Ran 162`, `OK`;
  - mutants: `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal`;
  - second green: `OK`.
- `repo_rules.py` (scratch git `git3`, index only, no commit): BASE and prototype both `RULES: clean (1128 files)`.
- `checks_x280.py` over `git3`, with BASE's tree id: `CHECKS: 10 of 10 PASS, 10 of 10 controls FIRED`.
- `words.py`: `WORDS: clean (2 files)`; its control printed `CONTROL FIRED: 13 of 13`.
- Probe: at BASE `uploads []` on both LIMIT-Q shapes; at the prototype `uploads ['linux']`; the block-scalar control is unchanged.
- Partition: `disjoint2657.py`, copied unchanged (`cmp` equal) and run over my own tree list, printed:
  - `pairs 136 overlapping 0`, with all of its controls True;
  - this lane's 3 files against PC, SRVT and R420: `D PAIRS 3 overlapping 0`, controls `PC True SRVT True R420 True`.
- The other lanes' kits:
  - X237's kit names `ci.yml:79` on lines 38 and 107, both as reads.
  - X238's and R420's kits name `build/` 0 times.
- Load during the drafter's unittest runs: load1 1.3 to 2.3. No OXPd lock was held, and this lane needs none.

## D-decisions (Tuesday's, as coordinator)
- **D1:** refuse whatever `check_spellings` refuses.
- **D2:** two docstrings.
- **D3:** a new cell K29 (K28 stays as it is).
- **D4 (found by prototype):** every forged row closes with `      - x"` or `      - x'`, so the OPENING line alone triggers the refusal. In my first prototype the closing line `      - "` was refused on its own, and that made mutant `mEscapeBlind` EQUIVALENT (`runs/mutants.out`, `1 of 3 MATCH`). I fixed this before the final run.
- **D5:** I replaced the first-draft mutant `mDoubleQuotesOnly` (single quotes stripped). It broke the real workflow's reading and turned 17 landed cells red: not a clean mutant. Its replacement, `mDoubledQuoteBlind`, kills only row 3.

## Q-questions for Tuesday (each with a default; none is STOP-class)
- Q-C1 (default: 339 only; 274's E08 part goes to records).
- Q-C2 (default: no YAML loader).
- **Q-C3 (the most important one):** the job reader uses R6's own quote and block model, so it is exactly as strong as the rules job, never stronger. The default keeps it that way. The alternative is a second, stricter rule.
- Q-C4 (default: keep the escape rows and mutants).
- Q-C5 (default: 274's host start is OUT).
- Q-C6 (default: K29 as a new cell).
- Q-C7 (default: no local .NET run).
- Q-C8 (default: C2, one G1).
- Q-C9 (default: the names and the time window).

That is **9 Qs, 0 STOP-class**.

## Chain inputs (each produced earlier or present at BASE)
| Step | Inputs | Produced by |
|---|---|---|
| 0 | kit, Stamp | Tuesday |
| 1 | seat-tools, origin, S2 numbers | drafter scratch, GitHub, stamp |
| 2 | files at BASE | Step 1 clone |
| 4 | clone, apply programs | Step 1 |
| 5 | green tree, mutants json, runner, probe | Steps 1, 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree, checks, words, message | Steps 6, 1, 6 |
| 8 | commit, origin/main, hosted3 | Steps 7, 1 |

## UNMEASURED
- How GitHub's YAML parser reads any K29 row.
- Whether R6 and YAML disagree on any block scalar's extent. This is the residual limit, in FOR RECORDS.
- The hosted run of the head.
- The last six CLARIFICATIONS entries (not read).
- `hosted3.py`, `clone.py` and `mutants_c3.py` apply/run modes: NEVER RUN, as in kit X268.

## Outside the fences, disclosed
- Writes:
  - the kit, its sidecar and this report;
  - in my scratch only: a tarball, the `base`/`run1`/`run2`/`run3` trees, `git3` (`git init`/`add`/`write-tree` in my scratch; no commit, no identity), tools, logs and copies of earlier runs moved into `tmp/` (nothing deleted).
- GitHub: `gh api -X GET` only (commits, check-runs, tarball, branches, runs, job logs).
- The project's `BACKLOG.md`, `.tools` names, `heavy-slots`, the `Briefs/` names and `CLAUDE.md` were read only.
- `decision_queue.sh` was not run (no card needed for this lane).
- No cd, no /tmp, no az, no Jira, no mail, no board.
- One background `grep -r` over `briefs/` was stopped by me before it finished. It was read-only.

LAST READ: Sat  5 Dec 2026 21:24:00 AEDT
