# GATE B2455 (G1, round 1 of 2): NexusAI seat N215, RD-1073 round 2, `4180a03c..bb875114`

Reviewer: independent, read-only. Started 13:56 AEDT 2026-12-02; this file written about 14:05 AEDT. Load1 at the start was 35.08. At the one container run it was 13.18.
Every git verb ran in my own clone: `scratch/repo`, a `--no-hardlinks` clone of the seat's `.tools/b2449/clone`. gh calls were GETs under the NexusAI `GH_CONFIG_DIR`.
I wrote nothing in the project folder, with one exception that the commission allows: the docker lock's own acquire and release records (tag `b2455-gate-symreuse`).

## Heads re-read (gh GET, 13:56 AEDT)
- main `f2981bd177fa0fd341371fc9e13b05bb9283b105`. Unchanged since drafting.
- `b2449/rd1073-kept-link-is-a-link` = `bb8751146b0c84fbf9473a34dc165b15779d261c`. `~1` = `bfb4ca97` (A3), `~2` = `4180a03c` (BASE).
- `b2426/rd845-kept-link-target-filter` = `4180a03c...`. PR 289 is the only open PR (head `4180a03c`, mergeable_state `unstable`).
- `git merge-tree --write-tree f2981bd1 bb875114` (in my clone): rc 0, tree `1ca4e1b4`, no conflict. Main's six commits past merge base `768b7c1c` touch only `HISTORY.md`, `__tests__/audit-prod-dated-exception.test.js`, `package.json`, `package-lock.json` and `scripts/audit-prod.js`.

## 1. Diff: PASS
- `git diff --stat 4180a03c bb875114` shows exactly 3 paths: the new test file (209+), `backend/dataErasure.js` (4+ 1-) and `scripts/verify-expected-counts.json` (3+ 3-). `.github` has 0 lines of diff.
- The product hunk is the kit's frozen 4 lines, character for character, at the kit's line 576 inside `_snapshotKeptLinks`. `diff base.js head.js` prints exactly `576c576,579`.
- Sha256 (first 16 hex) of each function's brace-balanced text, BASE against head:
  - `_settleKeptLinks` `5650226182d2c8e2` = `5650226182d2c8e2` (byte for byte unchanged)
  - `_keptLinkEntry` `5d84929176c0922f` = same
  - `_inodeKey` `f242480f911792cf` = same
  - `_snapshotKeptLinks` `0a976bdc` -> `f49ac672` (the only change)
- The test file at head has git blob `f4b372a4aac9a6e912ab0eb5a6ededda8369b56e` and sha256 `0b6dd2ad...e5b4`. Both are equal to the drafter's frozen copy in `fleet/state/s360/d2449/frozen/`. I read all 209 lines:
  - K1, K2 and K3 lift the shipped functions into `vm` with the real `fs` and `path`.
  - P1 is in-process, with one injected `realpathSync.native` answer that is restored in a `finally`.
  - No network, no server. Temp folders are removed in `afterAll`.
  - Nothing is skipped or focused, and there is no name filter.
- The counts file changes only `_updated`, `tests` (6897 -> 6901) and `suites` (445 -> 446).
- Commit messages are plain ASCII and name RD-1073 and RD-1072 only, with no B-number, seat, card or person. A3's message states both named limits.
- Author and committer of both commits are the configured noreply identity.

## 2. The property, adversarially
Instrument: `scratch/shapes.js`. It lifts the four kept-link names from each erasure file (as rd1073-b does). For each shape at a kept link's name, it forces the prior `keptLink` to the key that lstat reads now (what a reused inode reads). Then it settles with the name in `purged`.
Results on macOS (node v24.22.2), head file first, BASE second:

| shape at the name | head (bb875114) | BASE (4180a03c) |
|---|---|---|
| regular file | CARRIED | CLEARED |
| directory | CARRIED | CLEARED |
| FIFO (`mkfifo`) | CARRIED | CLEARED |
| unix socket (server held open) | CARRIED | CLEARED |
| a hard link to a regular file | CARRIED | CLEARED |
| a NEW symlink (other target) whose key equals the kept key | **CLEARED** | CLEARED |
| control: the same symlink | CLEARED | CLEARED |
| control: absent | CARRIED | CARRIED |

Positive control: BASE clears every non-link shape, which is the defect. Negative controls: the same link clears and an absent name carries, on both files.
**So no regular file, folder, FIFO or socket can be taken for the kept link any more. Only a symlink with the same key can.**

### F-1 (Major; existing before this change, not introduced by it): shape (i) is as likely on ext4 as the bug being fixed, and it still certifies `purged`
- **FOUND.** A new symlink made at the name by unlink and then symlink takes the freed inode number on ext4 every time. My container probe:
  - `node:24-bookworm@sha256:cc20f01f...`, kernel `7.0.14-linuxkit aarch64`, `/scratch` an ext4 docker volume (`stat -f` reads `ext2/ext3`), under `nexusai-lock.sh docker b2455-gate-symreuse`. Load1 13.18 at the start; the lock was acquired after 0s and released with rc 0.
  - It printed `SYMREUSE rounds 20 newlink-after-unlink 20 rename-over 0 regular-after-unlink(control) 20`. The container's overlayfs `/tmp` read 5, 0 and 5 of 5.
  - The snapshot then holds the kept key. If the new link is dangling (or ENOENT or ELOOP), `_linkTargetOrNull` returns null, the store loop unlinks the link and pushes the name to `purged` (head `dataErasure.js` lines 1565-1599). `_settleKeptLinks` then reads `stillHere && purged` and carries nothing (line 592).
  - The result: a certificate of `purged` while the first link's `unverifiedTarget` was never shown to be gone. The lifted-function run above shows that last step (row "a NEW symlink", CLEARED).
  - The atomic replace (temp symlink, then rename over the name, as `ln -sf` does in modern coreutils) gets a NEW number in 0 of 20 rounds. That case is carried (fail-closed).
- **Judgement on "left open".**
  - It is acceptable for THIS landing. The change is a strict narrowing: no shape is newly cleared, and five shapes move from CLEARED to CARRIED. Shape (i) fails open at BASE too. The kit names the limit, the commit message names it and the STATUS names it, and Tuesday answered Q-3 with this choice.
  - It is NOT acceptable as the end state of an erasure certificate. The trigger needs no race and no attacker: an operator, a script or a deploy step that re-creates a store link by `rm` and then `ln -s` to a path that is not mounted yet. ext4 then hands over the number deterministically (20 of 20).
  - RD-1073 should not be recorded as closed while (i) has no ticket.
- **HOW to close it later (a suggestion, not measured).** Put the link's birth time from `lstat` (statx btime on ext4 and APFS; a number, not a path) into the key next to dev:ino. Then the RD-845 first-run filter has no new path field to withhold.
  - Cost: entries written before the change carry a key without it. A run must either read the old form as "not shown here", which makes those failures permanent but fail-closed, or accept the old form only for the old entries.
- **TESTED.** The container probe on ext4 (aarch64 linuxkit). The settle verdict via the lifted functions with the key forced, on macOS.
  - **NOT TESTED:** a whole purge run of shape (i) inside the container (I made no `npm ci` there), x86_64, or the hosted runner's kernel.
- **HOW.** `bash scratch/probe/run.sh` under the docker lock (output `scratch/probe/symreuse.out`). Positive control: the regular-file-after-unlink column reads 20 of 20, the L3 shape the seat measured. Negative control: the rename-over column reads 0 of 20. Then `node scratch/shapes.js scratch/head.js` (positive control: BASE clears the five non-link shapes; negative controls: the same link and the absent rows).

### F-2 (Minor; existing before this change, already filed as RD-1076): the race between lstat (the snapshot) and the purge
- **FOUND.** The snapshot runs at head line 1269, before the purge hooks. Settle compares only the snapshot's reading, never what the store loop met at the name.
  - Suppose a kept link is still in place at the snapshot and is then replaced (by a regular file, a folder or anything else) before the loop reaches the name. The loop removes what it finds and records `purged`, and settle clears.
  - This does not depend on inode reuse. The change neither widens nor narrows it: the snapshot side now carries more, and the loop side is untouched.
  - PR 289's body records it as RD-1076. Its fix (settle on the identity this run removed at the name, as RD-744 round 2 does) stays open.
- **TESTED.** By reading head lines 1264-1269, 1530-1599 and 1617-1619.
  - **NOT TESTED:** no concurrent writer was run.
- **HOW.** Read the two call sites and settle's line 591. Positive control: a regular file present at snapshot time is carried (K1 green at head). Negative control: none run, because this is a reading.

### The other shapes the commission names
- **Regular file:** closed. K1 is red at BASE and under M1 and green at head. On real Linux, L3 is red at BASE and under M1 and green at head.
- **Directory, FIFO, socket:** closed by the same `isSymbolicLink()` test (table above).
- **The kit's shape (iii)** (reuse at a refused name) and the seat's C-1 to C-4: I read them and agree with the seat's reading. Nothing new.
- **rd845-a's lifted cells:**
  - They still lift `_settleKeptLinks` and `_keptLinkEntry`, both byte-identical.
  - My macOS run at head: H1, H2, H3 and H4 green.
  - R1 and R2 failed in MY scratch only. They are boot cells, and my `npm ci --ignore-scripts` left `sqlite3` without its native binding; the log shows a server boot with "node_sqlite3.node" not found. That is my environment, not the change.
  - The seat's lane `a3-green.json` reads rd845-a H1-H4 and R1-R2 all `passed`, and rd839 W0-A1 passed.

## 3. Evidence: matches its claims
I re-judged by my own parser over the seat's saved jest JSON:

| run | rd1073-a failed | rd1073-b failed |
|---|---|---|
| L1 `lx-repro-base.json` (Linux, BASE) | [L3] of 7 | (not run) |
| L2 `lx-prove-base.json` | [L3] | [K1] |
| L2 `lx-prove-fix.json` | [] | [] |
| L2 `lx-prove-m1.json` | [L3] | [K1] |
| lane `a1-redfirst.json` (macOS BASE) | (not run) | [K1] of 4 |
| lane `b1-M1.json` | (not run) | [K1] |
| lane `b2-M2.json` | (not run) | [K2, P1] |

- `lane a3-green.json` reads 441 tests in 38 suites, 0 failed, 0 pending.
- The L1 log names L3 as `Expected: "purged_incomplete" Received: "purged"`.
- The inode probe reads `reused 20` of 20 in both containers. Its control reads `no-unlink ... reused yes`. Round 1 reads `link 65025:441077 (symlink) file 65025:441077 (regular)`.
- `linux2449.sh` and `linux2449-in.sh` (the frozen copies) run the cells with `TMPDIR=/scratch/tmp`, which is the ext4 volume, and copy `/src` read-only. The kit matches what ran.
- Both whole-suite verifies read `VERDICT: PASS - 6901/6901 tests passed across 446 suites` with `EADDRINUSE` 0.
- CodeQL: `results head 29 base 29`, NEW 0, GONE 0, rc 0.
- static: `STATIC A-A PASS` (14 OK) and `STATIC A-K PASS` (8 OK).
- gitleaks: staged and range scans read `no leaks found`. The planted control reads `leaks found: 3`.
- **My own runs on macOS** (a `git archive` of bb875114 in `scratch/headtree` with its own `npm ci`; no lock needed because the files boot no server, and no write in NexusAI):

| tree | rd1073-a | rd1073-b |
|---|---|---|
| head | 7 of 7 green | 4 of 4 green |
| BASE erasure file | 7 of 7 green (APFS: no reuse, as the kit says) | K1 red, K2, K3, P1 green |
| head + M1 (by the frozen `mut2354.py`, blob `1c77a254`) | (not run) | K1 red, the rest green |
| head + M2 (blob `46a110c3`) | (not run) | K2 and P1 red, K1 and K3 green |

  After each undo the blob is back at `24a564b9`.

## 4. Hosted CI on the head
- **Check runs on `bb875114`:** 1 in total. `audit-production-deps` (workflow `npm-audit`, event push) reads **failure**, at 02:54:03Z.
  - Job log: 13 blocking advisories in `tar` 7.5.22, `minimatch` 11.0.3 and `ws` 8.21.3, plus a NOTE that `GHSA-fc5q-39xc-vjpf` is no longer reported.
- **F-3 (Info; not caused by this diff).** The branch carries the merge-base lockfile.
  - Main `f2981bd1` has `tar` 8.0.4, `minimatch` 11.0.10 and `ws` 8.23.1, and its own audit was green at 00:41Z. PR 289's `pull_request` audit (on the merge ref) was green at 00:42Z.
  - A PR's audit runs on the merge ref, so it is expected to read green (PREDICTED).
  - The branch push audit stays red. That is expected, and it is not a landing input.
  - Dependabot alert #151 is `cross-spawn`, scope `development`, so it is outside this audit. It is Tuesday's, not this diff's.
- **What a PR runs** (workflow lines read at head):
  - `build.yml` lines 3-9: `pull_request` to main, and push to main. Lines 92-93 run the gate `npm run verify -- --maxWorkers=2`.
  - `npm-audit.yml` lines 8-12 and 19-20: `audit-production-deps` on every push and PR.
  - `gitleaks.yml` lines 31-37: `pull_request`.
  - `arm-ttk.yml` lines 23-27: `pull_request` only on `azure-marketplace/**` and its own files, so it does not run here.
  - CodeQL comes from GitHub's default setup (no workflow file; the `Analyze (...)` and `CodeQL` checks on PR 289). Main's ruleset carries a `code_scanning` rule (CodeQL, alerts `errors`, security `high_or_higher`) and an empty `required_status_checks` list.
- **Whether a merge deploys:**
  - `deploy-demo.yml` lines 26-33 start on a push to main that touches `backend/**`.
  - Both jobs are gated on `vars.CI_DEPLOY_ENABLED == 'true'` (lines 53 and 91). The deploy job also needs the `demo` environment's reviewer (line 95).
  - At `f2981bd1`, `Deploy demo` read `build skipped` and `deploy skipped`. The variable is not on, so the hold stands: **no deploy on merge** (PREDICTED from that skip).
  - `deploy.yml` lines 14-15 run on `workflow_dispatch` only.
- The hosted `build` has NOT read this tree yet, because build runs only on a PR to main. HOLD 23 needs it green on the PR, on x86_64 `ubuntu-latest` with ext4: the decisive reading of L3.

## 5. PR 289: supersede (recommended)
- This branch is 289's four commits plus A3 and K3. 289's own hosted `build` is red on L3, and it cannot turn green without A3.
- Landing 289 first would put a red main, and a fail-open certificate, on main. It would also need its own counts. Do not.
- Open ONE PR from `b2449/rd1073-kept-link-is-a-link` and land it with `--merge`; the commits go in as they are, 289's four included.
- When 289's head `4180a03c` becomes reachable from main, GitHub normally marks 289 as merged on its own (PREDICTED). If it does not, close 289 with a one-line pointer to the new PR.
- Merge nothing from 289 separately.

## Kit compliance
- **Anything the seat did that its kit did not allow:** none found.
  - The writes are under `.tools/b2449`, `b2449-nodot` and the two Briefs files: the kit copy and STATUS.
  - One push, read back to K3. No PR. No HISTORY change.
  - Containers ran with `--rm` (the anonymous volume goes with them), and `docker ps -a` shows none left.
  - Five lock acquisitions, each released.
- **Kit asks that were missing or only partly done** (Info; each disclosed in STATUS):
  - (a) Step 0 says to read kit B2426 "whole". The seat lists it under "read whole" but notes it read the PARTITION, HOLD 64 and Steps 1/6/8/9/PUSH lines.
  - (b) The push `rc=$?` read a pipeline's rc. The push itself is shown by git's `[new branch]` line and the gh read-back.
- Every READY item the kit names is present, including PRIOR WORK, NOT TESTED, DEFAULTS PENDING, LANDING and FOR RECORDS.

## NOT TESTED (by me)
- A whole purge of shape (i) or (ii) on Linux. x86_64. musl: inode numbers come from the kernel, not libc, so the risk is low but unmeasured.
- The whole suite. CodeQL re-run. The hosted PR build: it does not exist yet.
- rd845-a R1 and R2 in my scratch (no sqlite3 binding there; the seat's lane read them green).

## Findings by severity
- Blocker: none.
- Major: F-1. Shape (i), a new symlink by unlink then symlink, reuses the inode 20 of 20 on ext4 and still certifies `purged`. It existed before this change and is named in the kit, but has no ticket. File one before RD-1073 is recorded closed. It does not block this landing.
- Minor: F-2. The race between lstat and the purge (RD-1076) is unchanged.
- Info:
  - F-3: the branch-push npm-audit is red from the merge-base lockfile; the PR merge ref should be green.
  - Seat deviations (a) and (b) above, both disclosed.
  - Dependabot #151 is development scope.

LANDING: only after the PR's hosted `build` reads green (HOLD 23), and CodeQL and npm-audit on the PR read green. Use `gh pr merge <n> --merge --match-head-commit bb8751146b0c84fbf9473a34dc165b15779d261c`. Never squash, never rebase (CLARIFICATIONS.md:2067).

GATE B2455: GO WITH FINDINGS @ bb87511
