STARTABLE: YES (the real-Linux leg rests on Docker Desktop, which was running at drafting but which the drafter did not drive: the image pull, the `/Volumes` file sharing and the inode reuse inside the container are UNMEASURED, and Step L1 is a STOP point if they fail)

# B2449 DRAFTER REPORT: kit for seat N215, NexusAI RD-1073 round 2 (inode reuse at a kept link's name)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2449_SEAT-N215_nexusai-rd1073-inode-reuse.md` (191 lines). Sidecar: `<kit>.measured` (136 claims, 136 measured; `stamp_check.py <kit>` rc 0 at 12:36). Frozen folder: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s360/d2449/frozen/` (15 files). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s360/d2449/`.

## BLUF
- **The cause, as I read it, matches Tuesday's hypothesis.** `_snapshotKeptLinks` stores only the device:inode of whatever sits at the kept link's name (`backend/dataErasure.js` line 576 at `4180a03c`). `_settleKeptLinks` reads an equal key as "the same link" and clears the carry when this run also purged the name (lines 588 and 589). rd1073-a L3 unlinks the link and at once writes a regular file at that name. On ext4 that file can take the freed inode number, so the run certifies `purged`.
- **What is measured and what is not.** On this Mac the number is never reused: `ino2449.js` read 0 of 40 rounds, and its control fired. That fits L3 being green on macOS and red on the hosted `ubuntu-26.04` runner. Reuse on Linux is NOT measured: Step L1 measures it first, in a container.
- **The fix is one frozen edit.** Line 576 becomes 4 lines: the snapshot keeps a key only when `lstat` reads a symbolic link at the name; anything else at the name gets `null`. `_settleKeptLinks` is untouched, because the landed rd845-a test lifts it by its braces into a context that holds only `fs` and `path`.
- **The new test file has 4 cells and is frozen.** K1 is red at BASE on every OS: it builds the reused-key shape directly, a regular file whose own key is the kept key. K2, K3 and P1 are controls. P1 is gate B2425's F3 CANARYGONE shape, and it is also what rules out comparing the resolver's target.
- **The mutants.** M1 drops the type part and turns K1 red. M2 reads the name with `stat`, which follows the link, and turns K2 and P1 red. My prototype runner read BASE `FAILED K1`, applied `FAILED -`, M1 `FAILED K1`, M2 `FAILED K2`. P1 needs jest and was not run.
- **The kit's order.** Reproduce on real Linux first (Step L1: `node:24-bookworm` container, the cells' folders on an ext4 docker volume, `TMPDIR=/scratch/tmp`, a probe printing the link's inode and then the new file's, rd1073-a judged `red L3`). STOP if it does not reproduce. Then the macOS lane, then commit A3, then the Linux proof (Step L2: base, fix and M1 variants of both files), then the counts commit K3, the plain verify, CodeQL, and one push of the NEW branch `b2449/rd1073-kept-link-is-a-link`.

## Facts re-measured with instruments (12:19:22 to the clock on the last line, Wed 2 Dec 2026 AEDT)
- **GitHub GETs, under the NexusAI `GH_CONFIG_DIR`, login check `grep -c -i datasec` 1:**
  - main is `f2981bd1...`. Pull request 289 is open, head `4180a03c...`, mergeable, merge commit `f34ddbd2...`.
  - The b2426 ref reads `4180a03c` (re-read at 12:34). `heads/b2449`: 0. `heads/records`: 63.
  - Checks on `4180a03c`: `build` failure. Every other check succeeded, apart from one earlier `audit-production-deps` failure.
  - compare `f2981bd1...4180a03c`: ahead 4, behind 6, merge base `768b7c1c`. Main's six commits touch only HISTORY.md, the audit test, `package*.json` and `audit-prod.js`.
- **The job log, sha256 `22153d2f...`, 28737 lines:**
  - Runner `ubuntu-26.04`, node `v24.22.3`.
  - One failure: rd1073-a L3, line 172, `Expected: "purged_incomplete"` and `Received: "purged"`.
  - `Tests:       1 failed, 6896 passed, 6897 total` and `Test Suites: 1 failed, 444 passed, 445 total`.
  - The merged tree's 6897 tests equal BASE's counts file (6897/445, blob `d345cd7d`), so main adds no test to the merge (DERIVED).
- **Blobs, each by `git hash-object` equal to the contents `.sha`:**
  - `dataErasure.js` at BASE: `73583ad4...`, 1924 lines (the same as `9fc6b39f`).
  - Applied: `24a564b9...`, 1927 lines.
  - M1: `1c77a254...`. M2: `46a110c3...`.
  - rd1073-a at BASE: `5aecd79c...`, 7 cells.
  - Counts file at main: 6876/442. Main's `dataErasure.js`: `a65e0aec`.
- **The writer and the mutants:** `apply2449.py` check/apply/double-apply refusal/check, M1 and M2 do and undo, `node --check` rc 0 on every variant. M2's OLD text needed the comment line above it, because the bare `const st = fs.lstatSync(...)` line also sits in `_snapshotRefusedNames` (the first spec was REFUSED with old count 2; fixed before freezing).
- **The landed rd845-a lifted cells** (N213's runner) read `CELLS 6 RUN 4 FAILED -` on both BASE's and the applied erasure file, beside BASE's `server.js` `8f88ac88`.
- **Static checks:** `static2449.py` on a stand-in repo printed 14 OK and `STATIC A-A PASS`. A planted bad message printed 3 FAIL and `STATIC A-A FAIL`. The K3 run printed 8 OK and `STATIC A-K PASS`. `names2252 count 4`. The kit itself: 0 name hits on the underscore-aware scan (the control `_by_<name>_` fired), 0 non-ASCII characters. The test file is plain ASCII.
- **Neighbours:** 37 (`git grep -l -i dataErasure` over `__tests__` at `4180a03c`: 39, less 2 helpers). Each is in the tree's 445 test files.
- **Lock, slots and listeners:**
  - Lock sha `46ee8841...`, 572 lines; it supports a `docker` kind with one slot.
  - `slots-jest` holds `2\n`. `queue-jest` holds 0. No lock is held. `pgrep jest|nexusai-lock`: nothing.
  - Slots: `b2449-nodot/lane` is 12 (27680-28319) and `suite` is 5 (23200-23839). The controls `b2426` lane 8 and suite 7 match kit B2426.
  - 0 listeners in 20000-32767.
- **Band-edge hits in the 67 SEAT kits of 12-01 and 12-02:** N206, N207, N209, N211 and N212 only. No NexusAI pane was live at 12:24 (`tuesday`, `Datasec/MPS-M182`, `Datasec/OXPd2-X182`).
- **Model routing:** `model-routing.md` line 94 is row C4 (data-destroying path) and line 108 is G1. `models_latest.json` line 17 is `claude-opus-5-5`.
- **Docker:** Docker Desktop was running (`pgrep`: `com.docker.backend`), and `/usr/local/bin/docker` exists.

## D-decisions (the drafter's)
- **D1. The BASE is pull request 289's head `4180a03c`, not main.** The defect lives in lane NL2's code, which is only on that stack. REFUSE 4 stops the seat if the b2426 ref moves.
- **D2. The red-first cell K1 does not depend on the OS.** It hands the shipped snapshot and settle a regular file whose own device:inode is the kept key, which is exactly what Linux reuse produces. The macOS lane can therefore show red then green. rd1073-a L3 stays the real-Linux witness, in Steps L1 and L2.
- **D3. The fix stays inside `_snapshotKeptLinks`.** A helper or a change in `_settleKeptLinks` would make rd845-a's lifted cells throw, because the lift context holds only `fs` and `path`.
- **D4. The snapshot returns `null` for a non-link.** `null` already means "not shown to be here", so settle needs no change and the record shape is unchanged.
- **D5. Real Linux runs in a container, not in the macOS "Linux shape".** The cells' folders go on an anonymous docker volume (ext4 in the Docker VM) and never on tmpfs, because tmpfs does not reuse inode numbers. `/w` is a copy of WT, and `npm ci` runs inside the container, so the macOS `node_modules` are never mounted.
- **D6. The commission's "print the inode before and after".** The probe `ino2449.js` repeats L3's two file calls 20 times in the same file system, with a control. The cell itself cannot print anything, because the kit does not let the seat edit rd1073-a.
- **D7. M2 is not run on Linux.** K2 and P1 do not depend on inode reuse.

## Q-questions for Tuesday (each with the default the kit carries)
- **Q-1.** Builder on Opus, row C4 (line 94), with gate G1 (line 108), round 1 of 2 for `4180a03c..K3`? **Default yes.**
- **Q-2.** A NEW branch `b2449/rd1073-kept-link-is-a-link` stacked on `4180a03c`, with Tuesday opening a new pull request and deciding what happens to 289? The alternative is that the seat fast-forwards `b2426/rd845-kept-link-target-filter` by a plain push of A3 and K3, which is two commits because the new cell file changes the counts, so PR 289 updates in place. **Default: the NEW branch.** It never writes another seat's branch, and PR 289 stays as gate B2440's record. If Tuesday prefers the in-place push, an ADDENDUM changes OWNS, REFUSE 4 and the PUSH line.
- **Q-3.** Is the file type alone the identity, with no comparison of the link's target? The record holds only `unverifiedTarget`, which is the resolver's answer. Comparing that at run 2 would turn P1's correct clear (target removed, link left, dangling link purged) into a permanent false failure with no operator exit. The link's own text would need a new record field, which the RD-845 first-run filter in `server.js` (another seat's file) would then have to withhold. **Default yes:** the type part only. A new link that reuses the inode is named as shape (i), left for others.
- **Q-4.** A new cell file (4 cells, so the counts become 6901/446 DERIVED from 6897/445), with rd1073-a left untouched? **Default yes.**
- **Q-5.** Real Linux in `node:24-bookworm` (glibc, the runner's family) under Docker Desktop, with the image pulled and `npm ci` online? musl (`node:24-alpine`, the product's base image) is not run. **Default yes.** An alpine run is a later lane: its `npm ci` may need build tools, UNMEASURED.
- **Q-6.** The containers run under `nexusai-lock.sh docker` only, not also under the jest lock, with each container capped at `--cpus 2`? **Default yes.**
- **Q-7.** Two mutants, M1 (type part) and M2 (lstat to stat)? **Default yes.**
- **Q-8.** The 37 neighbours, meaning every test file that names dataErasure? **Default yes.**
- **Q-9.** RD-1073 is named in committed text (RD-1072 and RD-845 are also allowed), with no Jira write and records later? **Default yes.**
- **Q-10.** HOLD 72's one recorded rerun for the live red classes? **Default yes.**
- **Q-11.** Leave open gate B2425 F1 (a link replaced during a run), shape (i) (a new link reusing the inode) and musl? **Default yes.** They go in LEFT FOR OTHERS and FOR RECORDS.

## The chain's inputs (MEASURED LITERALS rule 4)
Each step's inputs are made by an earlier step or exist at BASE or at drafting:
- 0 read: everything exists at drafting.
- 1: clone, fetch, `npm ci`.
- 2: WT from Step 1.
- trees: from Step 1.
- 1b: LN, and `apply2449.py` from Step 0.
- 1c: BASE and the frozen files from Step 0.
- L1: WT at BASE (Step 2), the linux scripts (Step 0, syntax-checked at 1c), the daemon (checked at Step 1).
- A0: WT and the frozen test file.
- 5: A0, LN, reds.tsv.
- 6: Step 5 and the message.
- L2: A3 (Step 6), and lx/in written in L2's own first lines from WT and `mut2449.tsv`.
- 7: A3 and VF.
- 8: Step 7's counts file.
- 9: K3.
- 10: origin.
- push: L2, 8, 9 and 10.

## UNMEASURED
- Inode reuse on Linux, and so the whole cause on Linux. CI shows the symptom only.
- Any docker command: the image, the pull, `/Volumes` file sharing in Docker Desktop, the volume's file system, `npm ci` inside the container.
- jest itself: the lane, P1, the 37 neighbours, the whole suite and both verifies.
- CodeQL and gitleaks.
- The R380 / N211 / NL3 states beyond what the pane list shows.
- Jira. RD-1073's status is RELAYED from kit B2426's drafter scratch; I made no Jira read.
- RD-744 refused-name reuse: I judged it safe by reading only.

## Outside-the-fences disclosure
- **What I wrote:** the kit, its sidecar, this report, and scratch under `fleet/state/s360/d2449/`. The scratch holds copies, `proto/` trees, `gen/`, `frozen/`, and a stand-in git repo `standin/` (git init and commit with the identity `standin@example.invalid`, inside TUESDAY).
- **One hook refusal:** a `git -C "$SI" init` written with a shell variable was refused by the no-cd hook. I re-ran it with the literal scratch path, and no write outside TUESDAY happened.
- **The prototype's temp folders** stay in `proto/tmp` (its `afterAll` is not run).
- **What I read, read-only, in NexusAI:**
  - `.tools/b2426/clone`, git read verbs only: show, grep, ls-tree, cat-file.
  - `.tools/b2384a/clone/node_modules/expect`, required by the prototype.
  - `session-tools/nexusai-lock.sh` and `locks-laptop-1017` (by `ls` and `od`).
  - `session-tools/b1375/scanlib1114.py`, through `names2252.py`; the names were never printed.
  - `CLARIFICATIONS.md` line 2067 and `CLAUDE.md` line 273.
- **Credentials:** the gh config was used in-process only, and I printed no token.
- **What I did not touch:** `Source_Documents/`, `3_Access_Keys/`, `.env`.
- **Other commands:** `command -v docker` and `pgrep` for Docker, but no docker command. `tmux list-panes`, `lsof`, `uptime`. No jest, npm, lock or server.
- **Load:** the load average was 46.65 at 12:24. Every run of mine was a single short node or python process.

DRAFTER END (printed by date in the writing command): Wed 02 Dec 2026 12:37:24 AEDT
