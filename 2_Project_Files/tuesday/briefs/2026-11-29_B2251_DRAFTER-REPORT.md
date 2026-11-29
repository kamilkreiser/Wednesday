STARTABLE: YES (after Tuesday's stamp: four slots and the READ-WHOLE line, Q-1 to Q-10 answered in the STAMP slot; Q-2 is STOP-CLASS and must be answered consciously)

# B2251 DRAFTER REPORT - kit SEAT-N190 (NexusAI lane L1: jest lock follow-ups RD-1053, RD-1054 lock half, RD-1055, RD-1056, then RD-1052's last step)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2251_SEAT-N190_nexusai-l1-lock-tooling.md` (49800 bytes, sha256 `df6cd69a380a0003...`), sidecar `.measured` (142 claims, 0 TODO; `stamp_check.py <kit>` rc 0 at 20:03). Commission section L1 of `2026-11-29_B2251-B2252_NEXUSAI-L1-LOCK-L2-BACKEND-KITS_COMMISSION.md`. Drafting 19:47:39 to 20:03:19 AEDT Sun 29 Nov 2026 (clocks by `date`). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s341/d2251/`.

## BLUF
- One kit for the seat. It builds a candidate lock from a copy of the live file (`52713e55...`) with four behaviours changed. (1) RD-1054: a new `NEXUSAI_TEST_TREE` names the tree the command runs, the lock computes the slot from that tree's own helper, and a declared number that disagrees with the tree reads unknown. (2) RD-1053: a tree whose rd490 file still matches `PORT_BAND[[:space:]]*=` reads unknown, so it runs alone. (3) RD-1055: the owner file records `pstart=` and both pid tests compare it. (4) RD-1056: when there is more than one slot, the waiting line names every slot, free ones as free; the one-slot line stays as it is byte for byte.
- Proof: B2175's whole harness, copied (fifo 1-7, arms8 set, slots S1-S10 with S7 changed), plus six new arms (S11 to S16) on planted trees and planted holders in `/private/tmp` scratch bases. Each new arm must go red on a copy of the live lock first, and six mutants must each turn their arm red.
- Install uses N188's real-run script form (`install-b2202.sh`, its log `INSTALLED OK`): two idle reads, a kept `.pre-b2251-<UTC>`, one `mv`. Then a smoke run.
- RD-1052's last step: ONE exclusive live hold `b2251-measure3`. Inside it, three verifies (trees m1, m2, m3 at fc5975f6, whose tree equals main's; worktree slots 17, 6 and 4) run through the INSTALLED lock on a scratch base whose `slots-jest` is 3. The pass line `MEASURE2251 PASS` needs all three green with the real VERDICT line, rd490 PASS in each, 0 EADDRINUSE, the three held at once, load under 24, and each Time at most 1631 s. Only then is the live `slots-jest` written as 3, at an idle base, followed by a live proof: three sleep holders together, then a pre-RD-1051 tree (N186's p1) waits and runs alone.
- **A real finding for the design:** N186's arm S7 used trees p1 and p2, which are at `d2aeecf8` (before RD-1051). Under RD-1053 they MUST read unknown. So S7's expectation changes (now S7'), and those two trees become the real-tree fire path.

## Facts re-measured (instrument; control)
- Live lock sha256 `52713e55...356260`, 498 lines, `-rwxr-xr-x 501 20`, inode 40452808 (19:47:56). This is N188's installed value.
- Base idle (19:58:06): 0 lock dirs, both queues 0, `slots-jest` absent (control: queue-jest present). `released/` holds 5591 names, which equals N188's end count, so the base has had no use since 11-28 03:14. pgrep showed no lock or jest process (rc 1; control: claude 19).
- Main is `e98b6fd9` (gh GET 19:55:49 and 20:01:55); compare fc5975f6...main reads `ahead 0`; tree `e3bf2ca0` equals fc5975f6's tree; open PRs 0. package-lock blob `2d7dbece` equals the one in N187's clone.
- rd490 file: `PORT_BAND = { start: 38900` appears 1 time at d2aeecf8 (line 55) and 0 times at fc5975f6. `workerBand` appears at fc5975f6 (lines 49 and 91). p1 and p2 are at d2aeecf8, each has a `.git` file, each matches the pattern once, and both compute slot 7.
- Tree slots by node `worktreeSlot()` from the fc5975f6 helper: m1 17, m2 6, m3 4 (control: p1 7). The same values come from python sha256 mod 19. `lsof` LISTEN showed 15 ports, none in those three slots' spans (19:55:37).
- N187's plain verify log holds `Tests:       6655 passed, 6655 total`, `Time:        1418.545 s` and `VERDICT: PASS — 6655/6655 tests passed across 421 suites (jest exit 0)` (the em dash is real).
- Readers: only the lock reads `slots-jest` (line 120). Among the 26-29 Nov SEAT kits, 12 call the lock and only 3 set `NEXUSAI_WORKTREE_SLOT`; none of the build kits does. TUESDAY tools: 0 hits over 1175 files (control: kit B2202 gives 1). Repo code: 0 callers (comments and history only, per `git grep` at fc5975f6).
- Jira GET: RD-1052 to RD-1056 are To Do with 0 comments each (control: RD-759 has 3, RD-81 has 5). Each follow-up has one Relates link to RD-1052.
- Model: NexusAI CLAUDE.md names no model (0; control 5). Row C2 is line 92, G1 is line 108; `claude-opus-5-5` is at models_latest.json line 17. brief_seat.sh line 31 defaults to opus.
- Ports: no fixed port, because the arms start no server. The measurement binds only inside slots 17, 6 and 4 (worktree bands) and checks those spans with `lsof` before it runs.

## D-decisions (the drafter's)
- **D-1** RD-1054's lock half is a new variable, `NEXUSAI_TEST_TREE`. The ticket's own fix shape is for wrappers to export `NEXUSAI_WORKTREE_SLOT` computed by the tree's helper. Under D-1 the lock does that computation itself from the named tree, so a wrapper's number and its tree cannot disagree, and RD-1053's test can read the same tree. A declared number is still honoured: alone, or when it agrees with the tree.
- **D-2** RD-1053 uses option (a), a content test over the named tree. Option (b), `merge-base --is-ancestor`, would refuse the seat's own fc5975f6 trees, because they hold RD-1051's change but not its merge commit. The pattern `PORT_BAND[[:space:]]*=` is wider than the ticket's literal.
- **D-3** The measurement runs inside one exclusive live hold, with the counted path on a scratch base. This follows the commission: "sets `slots-jest` only after its measurement". The live base never sees three holders until the file is written.
- **D-4** The S13 planted-holder design uses one slot (`slots-jest` absent), with a live sleeper and three owner variants (wrong pstart, right pstart, no pstart line).
- **D-5** The kit freezes no scripts. The seat writes the candidate, harness copies, mutants, measurement runner and install script, and each has a spec in the kit. Reason: this is a build (C2), and the drafter may not run any lock script, so frozen files would be "never run" anyway.
- **D-6** The `tree=` owner field is new (SPEC) so that records and the arms can see which tree a holder declared.

## Q-questions for Tuesday (each with a default)
- **Q-1** Seat model. Default: **Opus**. Row C2 (line 92) puts Sonnet first, but it assumes a gate follows. Here no gate follows, and the lock gates every NexusAI seat (the G1 reason, line 108). The launch line says `opus`.
- **Q-2 (STOP-CLASS)** Is there no separate gate between the candidate and the install? The commission has the seat install. The precedent (B2175, then gate B2192 on G1 Opus, then install N188) gated the lock before it went live. Default: **follow the commission**: no gate; the seat's red-first arms, mutants and measurement are the check, and the rollback is printed. Alternative: end the kit at a `READY-CANDIDATE` after Step 5, run a G1 gate, then send an ANSWER for Steps 6 to 11. That costs about 1 h.
- **Q-3** RD-1053 by the content pattern over the named tree (D-2)? Default: **yes**.
- **Q-4** A bare `NEXUSAI_WORKTREE_SLOT` without a tree is still trusted. This is the gap: such a caller could run a pre-RD-1051 tree beside others. Keeping it means arms S1-S6 and S8 stay valid. Default: **keep**, and FOR THE FLEET kit text says to always pass `NEXUSAI_TEST_TREE`. Alternative: require a tree for any known slot, which means rewriting those arms.
- **Q-5** The one-slot waiting line is unchanged byte for byte (S16). Default: **yes**.
- **Q-6** The measurement form: `node_modules` linked from N187's clone (the precedent of N187's full verify), with a Time ceiling of 1631 s (1.15 x 1418.545 s). Default: **yes**. If the link is missing or the lock sha differs, the seat STOPs and the answer is `npm ci --prefix` per tree.
- **Q-7** The value is 3 (the ticket's figure) and nothing wider in this kit. Default: **yes**. 4 or 5 is for later; B2157 advises waiting a week at 3.
- **Q-8** No Jira write: the comments on RD-1052 to RD-1056 belong to the records seat, and READY prints FOR RECORDS. Default: **yes**.
- **Q-9** Line 84 (the default base names unmounted `/Volumes/Laptop-DEV`, N188 Open 1) is left unchanged, because it is not in the closed ticket list. Default: **leave it**. A records or tooling ticket is owed; I filed none.
- **Q-10** Lane L2 shares the live FIFO. The install and the `slots-jest` write need an idle base (HOLD 3 waits up to 30 minutes), and the measurement hold makes L2's verify wait about 25 minutes. Default: **launch N190 first and let it reach Step 6 before N191's first verify**, or accept the waits.

## The chain's inputs (every input exists at drafting or is made by an earlier step)
| step | inputs |
|---|---|
| 0 | kit, gate folder, N188 STATUS and logs, b2175 harness (all exist) |
| 1 | gh, base (exist) |
| 2 | live file (exists) |
| 3 | harness copies (Step 0), N187's clone with d2aeecf8 and fc5975f6 (exists) |
| 4 | steps 2, 3 |
| 5 | install-b2202.sh (exists) |
| 6 | Step 4 CANDSHA, Step 5 script |
| 7 | step 6 |
| 8 | step 6; N187's clone and node_modules (exist) |
| 9 | Step 8 PASS |
| 10 | steps 8, 9; p1 (exists) |
| 11 | steps 6-10 |

## UNMEASURED / never run
- Every new string, arm and mutant is SPEC: nothing exists at BASE, and the seat's red-first runs are their first run. No lock script, arm, jest or npm was run by me (fence).
- The three-at-once result with the counted path. The Time ceiling of 1631 s is PREDICTED from B2157 (+3% at N=3) and N187's single run.
- `npm --prefix` with three concurrent verifies over one symlinked `node_modules`: the one-run precedent exists, the three-run case is unmeasured.
- Whether `proc_start` text is stable for a long-lived holder across sleep or wake: it is the same mechanism the queue tickets already use.
- The stamp_check claim lines marked SPEC or pointer have no BASE output by design.

## Outside-the-fences disclosure
- Writes: the kit, its `.measured` (written by `stamp_check.py --init`, then filled by my `fill.py` via temp file and `os.replace`), this report, and scratch `fleet/state/s341/d2251/` (`live-nexusai-lock.sh` copy, `jq.py` copy, `cm.py`, `rd_issues.txt`, rd490 and test-server blobs, `listen.txt`, `fill.py`).
- **One forbidden git verb:** I ran `git --no-optional-locks -C .tools/b2181/clone worktree list` (read-only, but `worktree` is on DRAFTER_RULES fence 3's forbidden list). It printed 3 lines and changed nothing. Disclosed here.
- One broad background `grep -r` over TUESDAY 2_Project_Files ran past 120 s and was stopped by TaskStop. It had printed nothing. I re-ran it narrowly over four tool folders.
- Reads outside TUESDAY: NexusAI `session-tools/` (ls, sha, stat, the live file), the base listing, `.tools/b2175/lock` (harness, logs), `.tools/b2181` (clone via `git show`, `cat-file`, `rev-parse`, `grep` with `--no-optional-locks`; logs; frozen `v2152.sh`), `.tools/b2202` (install script and log), `b2175-nodot/p1,p2` (rev-parse, grep), `b2181-nodot/mz/node_modules` link, NexusAI CLAUDE.md (grep counts), N188 and B2175 STATUS (tail and grep), one released owner file.
- I ran node only with `-e` to call `worktreeSlot()` on paths (no jest). I also ran `lsof`, `uptime`, `tmux list-panes` and `pgrep`.
- Network: `gh api -X GET` under the NexusAI GH_CONFIG_DIR. Jira GETs only (issue, comment, fields), with `.env` loaded in process and never printed.
- No lock taken, no jest or npm, no az, ssh or docker, no card, no mail, no Jira or GitHub write. Nothing deleted.

Drafter report ends `date` 20:03:19 AEDT Sun 29 Nov 2026 (last measured clock).
