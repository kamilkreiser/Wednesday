STARTABLE: YES

# B2405B DRAFTER REPORT: lane B, seat N207, round 2 of N205's erasure branch (RD-1058, RD-1057, RD-1059)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2405B_SEAT-N207_nexusai-n205-round2.md` (205 lines, 0 non-ASCII bytes, 5 four-underscore lines: the 4 slots and the last line). Sidecar `.measured`: `stamp_check.py <kit>` exits 0 (147 claims, 147 measured). Frozen folder: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2405/b/frozen/` (21 files; sha256 table in the kit). I wrote no lane A file.

## BLUF
The kit builds round 2 on N205's pushed branch `b2384c/l2-erasure-1058-1057-1059` (`6953b983`). There are three new commits: **M** merges main `1a8940d7` in (a merge commit, never a rebase; the conflict is predicted in the counts file only); **A2** carries 5 frozen product blocks plus 10 new cells in three new test files; **K2** is the counts commit. The seat then pushes ONE fast-forward of the same branch. It opens no PR.
- Gate F1 becomes fail-closed. A kernel ENOENT or ENOTDIR after a JavaScript resolver success now throws `KERNEL_DISAGREES`, and the caller keeps the link as a failure.
- Gate F2 gets its text fix. The replaced-store text now says a re-run cannot clear it, and the re-drive carries that same text instead of the refusal text.
- Gate F4 gets cells for (a) the `_physicalName` lexical fallback and (b) the F1 variant. Lane mutants prove the gate's (d) and (e) claims.
- Gate F4 (c), the snapshot order, measured as an equivalent mutant. Gate F3 is written up as ticket text for you.

Everything is measured by plain-node probes on copies. No jest was run.

## Facts re-measured (instrument, control)
- **Heads (23:59:48 to 00:01:38).** Read with `gh api -X GET` under the NexusAI GH_CONFIG_DIR:
  - main `1a8940d7225194ccde21e8acbaa08c8637453cdd`; branch `6953b983724ff7d132b22d5afa831e0cc12e3d03`; open PRs 0; `heads/b2405` 0 (control `heads/records` 62).
  - `compare 6953b983...1a8940d7`: diverged, ahead 5, behind 2. The only path both sides changed is the counts file.
  - `git merge-file` over the three counts blobs: rc 1, 1 conflict marker.
  - The deploy-demo.yml blob is `597b3487` at main and is gated on line 53 and line 91. Actions variables total_count 0.
  - Last merged PR is 283 (head `bd4dfee7`): 8 check runs with 7 distinct names, so `--min-checks 7`.
- **The round-1 file.** `git show 6953b983:backend/dataErasure.js` hashes to `de46775f`, equal to the origin tree sha.
  - `apply2405b.py`: check BASE 5/0, apply gives `a65e0aec`, a second apply is REFUSED (rc 1), check APPLIED 0/5, `node --check` rc 0, numstat 23/5.
  - Added lines: 0 non-ASCII characters (control 1), 0 CodeQL-shaped hits (control fires).
- **Probes** (`measure2405b.sh`, 9 cases, all PROBE-RC 0):
  - F1/F2 (kernel null after a resolver success): round 1 reads `purged ok=true link=gone`; applied reads `purged_incomplete ... text=kernel-disagrees link=present`.
  - T1: the replaced-store text and its carry differ between round 1 and applied.
  - The controls F3, F4, P1, P2, T2 and V4 read equal at both.
  - Kit B2384C's 12 round-1 probes read identical on round 1 and on applied (diff empty). Round 2 changes no round-1 reading.
- **Mutants** (`mut2354.py` do/measure/undo, then `cmp` equal): N1 reverts F1/F2; N2 turns P1/P2 into a FALSE `purged ok=true`; N3 changes T1 runs 2-3; N4 changes T1 runs 1-3; N6 changes T1 and round-1 S1; N7 changes round-1 S4. **N5 (gate F4 c): both probe sets show an empty diff, including the V4 shape.**
- **F3 and C-1 on the applied file** (ad-hoc probe D1/D2/D3): all three read `purged ok=true failed=[] canary=intact`. This is a real false purge, and it is pre-existing.
- **static2405b.py** on a stand-in repo in my scratchpad: C-A gives 13 OK and PASS; planted text gives 4 FAIL and FAIL (rc 1); C-K gives 8 OK and PASS. `names2252 count 4`, stdout never printed.
- **Slots.** Formula by node; controls 7/9/15 equal earlier kits. `b2405b-nodot/run` 7, `check` 13. 0 listeners in 20000-32767 (control: 13 machine-wide). No lock dir, `slots-jest` holds `2\n`, `pgrep nexusai-lock.sh` finds nothing.

## D-decisions (the drafter's)
- D1. New cells go in NEW files (`rd105[789]-a-*`). `lane2354.sh` refuses a test path that already exists in LN, and the round-1 files exist at M.
- D2. Red-first runs against M (the round-1 product), so LN is detached at M.
- D3. rd1057-a (A5, A6) is green at round 1. Its `reds.tsv` line has an empty token set, so judge2139 requires every cell to pass. Those cells catch only N2.
- D4. N6 and N7 run against the round-1 rd1059 file (R1,R2 / R4). That proves the gate's own "R1 catches it" and "R4 catches it".
- D5. In all three new files, DATA_DIR is `realpathSync(mkdtemp)` so that injected-path comparisons match the probes.
- D6. msg-K is reused unchanged. msg-M is frozen with no ids.

## Q-questions for Tuesday (each with a default)
- Q-1. Opus builder (C4, line 94), G1 gate round 2 of 2? **Default yes.**
- Q-2. Merge main in as commit M on N205's branch and push a FAST-FORWARD of the same branch? The alternative is a new `b2405b/*` branch as in kit N202. **Default: same branch, as the commission's partition says.**
- Q-3. F2: reword only, and define no operator exit? **Default yes.** The replaced-store failure stays permanent by design and says so.
- Q-4. No cell and no lane mutant for gate F4 (c), because it measured as an equivalent mutant? **Default yes.** The gate's "V4 catches it" is contradicted by the probe; jest is unmeasured.
- Q-5. Accept A5/A6 as mutant-catchers that are green at round 1, with an empty red-first line? **Default yes.**
- Q-6. Run N6 and N7 against the round-1 rd1059 file? **Default yes.**
- Q-7. The F3 ticket text is in the kit for you or a records seat to file; the seat does not file it. **Default yes.**

## Chain inputs (each made by an earlier step or present at drafting)
| step | inputs |
|---|---|
| 0 | kit, frozen folder, this report, B2387 files, N205 kit and STATUS (exist) |
| 1 | project checkout, origin (exist) |
| 2 WT | clone at 6953b983 (1) |
| 3 M | WT (2), origin/main (1), msg-M.txt (0) |
| trees | M (3), node_modules (1) |
| 1b | LN (trees), apply2405b.py (0) |
| M | LN, WT, PR0 (trees); scripts, probes, mutant files, expect files (0) |
| A0 | WT applied (M2), probe2405b.js (0) |
| 5 lane | A0 files, WT, LN, reds.tsv (A0), frozen (0) |
| 6 A2 | lane green, static2405b.py, names2252.py (0), msg-A2 (6) |
| 7 | A2, VF, v2133.sh |
| 8 K2 | step 7's counts, fillk2252.py, msg-K.txt |
| 9 cq | K2, main at 1 |
| 10 | merge target (1) |
| push | 8, 9, 10 |

## UNMEASURED
- Every jest run, the real merge, `npm ci`, both verifies, CodeQL, gitleaks (relayed from N205), the push.
- The lane with six mutants and an empty red line.
- Lane A's tree names and slots: compare them against 7 and 13 at the stamp.
- Organisation and environment Actions variables.
- Real Linux, musl, network shares.

## Disclosure (outside the two files)
- Wrote scratch only: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2405/b/` (head/main copies, proto, probe roots, frozen) and my session scratchpad (stand-in git repo, ad-hoc probes).
- Read-only toward NexusAI: `gh api -X GET`; read git verbs on `.tools/b2384c/wt`; reads of N205's STATUS, CLAUDE.md and CLARIFICATIONS.md.
- No jest, no lock, no Jira, no mail.
- Two commands were refused by hooks before running: a `git init` via a variable path and an `rm`. Nothing was written or deleted by either.
- One ad-hoc print ran against a mutant-copy folder; its output was discarded.

Drafter's last date: Wed 02 Dec 2026 00:15:45 AEDT
