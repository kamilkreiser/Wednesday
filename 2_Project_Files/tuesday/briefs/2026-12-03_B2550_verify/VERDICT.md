# GATE B2550: FULL-tier G1 review of seat N216 (RD-1079 and RD-1076, data erasure), round 1 of 2

Reviewer: independent, read-only. Written 2026-12-03 from 16:50 AEDT (`date`). Scratch:
`/private/tmp/claude-501/-Volumes-Datasec-DEV-TUESDAY/6091f476-acf5-4b19-8553-955225aef077/scratchpad/`
(`c` = a `git clone --no-hardlinks --no-checkout` of the seat's `.tools/b2535a2/clone`, `w` = `git archive` of A,
`de.<variant>.js` = the product file variants, `runv.sh` = the variant runner, `freeids.js` = the identifier checker).
Nothing was written in NexusAI, on GitHub or in Jira. I made no docker run and did not touch the lock. Jest ran only in `w`
(my own config file `jest.scratch.config.js`, with `NODE_PATH` set to the seat clone's `node_modules`, which was
only read).

## Heads (read by GET under the NexusAI GH_CONFIG_DIR)
- main `b16d08e00fce2dc8d1b6e55dc8b9d6796f9e43b4` (unmoved). `refs/heads/b2535a2/nl2-kept-link-identity` = `6aa451018cbf6b6f294660d72c2e6b042252036b` (K).
- compare BASE...K: `ahead 2 behind 0`, files exactly the four OWNS paths. K's parent is A `59cdd357...`, and A's parent is BASE (`git log --format='%H %P'`).
- A's product blob is `11c1f245...` (BASE `24a564b9...`), numstat `53 2`. The only two removed lines are `seen.set(...)` in `_snapshotKeptLinks` and `isLink = fs.lstatSync(copy.path).isSymbolicLink();`, both rewritten with the same meaning. My `git diff` of A equals the diff printed in STATUS `## READY`.
- `backend/server.js` and `.github/**`: `git diff --quiet BASE K` rc 0 for each, so neither changed.
- Committed text: the ticket keys in added lines and messages are RD-1073, RD-1076 and RD-1079 only. Non-ASCII in added lines: 0; the 2 non-ASCII diff lines are context lines that already existed. No seat, card, build or person id appears in either message.
- Open PRs: none (pulls?state=all: newest is 291, merged). Check runs on K: 1 (`audit-production-deps` success, the branch push). The pull request's own CodeQL and build have **not run yet**.

## Judged items

### 1. Red sets the seat declared again before the lane (STATUS :119-:121)
- **N3 and N4 green at BASE: true at the source.** `lifted()` in rd1079-a (lines 80-95) puts `function _confirmKeptLinksRemoved() {}` in place when the product file declares none. A run at BASE has no confirm step, so a no-op stand-in for it is faithful. BASE's `_keptLinkEntry` records no birth, so N3's prior is old-form at BASE and clears by the BASE rule. TESTED: in my scratch, BASE reads red exactly on N1, N2, N5, W1, W2 and W3 (N3 and N4 pass), and A reads green on all 29 cells of the five files.
- **MB {N1,N5} and MS {N1,N5}: both reasons true at the source.** Under MS, N1 asserts `keptLinkBorn` on the carried entry (line 156). The entry once[0] then has no birth, so N5's second pass takes the old-form rule and clears it. Under MB, N1 clears (n 0), and N5 reds through N1's first pass. TESTED: MB in my scratch is red on exactly ['N1','N5'].
- **Do the declarations hide a clause? They do not, but the family the stamp names does exist one step further: see F-1.** MB and MS cannot be told apart by cell name, because both red {N1,N5}. Each mutant is still caught. D-3 (MB) is caught only because `settleOnce` skips the confirm step. In the whole purge, D-4's birth comparison catches RD-1079 as well, so in the whole purge D-3 is defence in depth. The clauses that **no cell decides** are D-4's own two comparisons (F-1) and the note in the copy loop (F-2).

### 2. The lifted functions name nothing beyond `fs`, `path`, `KEPT_LINK_MARK`, `_inodeKey`: PROVEN
- HOW: `freeids.js` parses each lifted declaration with acorn and walks it for free identifiers. It ran on A's and on BASE's product file.
  - `_keptLinkEntry`: `_inodeKey`, `fs`
  - `_snapshotKeptLinks`: `_inodeKey`, `fs`, `path` (plus the builtins Array and Map)
  - `_settleKeptLinks`: `KEPT_LINK_MARK` (plus Array and Map)
  - `_confirmKeptLinksRemoved`: `path` (plus Array, Boolean, Map, undefined)
  - BASE's three functions read the same as A's.
  - `_noteRemovedLink` is not lifted. Its free names are `_inodeKey`, `fs` and `path`.
- Positive control: a planted `logger.x(...)` inside `_snapshotKeptLinks` is reported as `logger`.
- rd845-a (6 cells) and rd1073-b (4 cells) are green at A: my scratch run, the seat's lane a3 judges and both whole-suite verifies.
- The `instanceof Map` tests inside the vm work because both test files take their Maps from the lifted context: rd1079-a uses `newMap`, and rd1073-b uses the snapshot's own Map.

### 3. Old-form entries (D-2, Q-3): what stays open
- Measured by the seat on Linux (L-c `No`: on fix it reads `purged ok=true reused=yes`, as at BASE). I read the probe source (`lc2535a2.js` lines 73-79): it deletes `keptLinkBorn` from the state file between runs.
- **What stays open:** an entry without `keptLinkBorn` is judged by device:inode and file type. On ext4, a NEW link that takes its inode number between runs is still certified `purged`, and so is a swap for a new link during the run (W2 in old form: the confirm step's `born === null` branch accepts the matching key). Both are the RD-1079 class, kept for old-form entries.
- **No run ever converts an old-form entry in the case that matters.**
  - `_settleKeptLinks` copies `keptLinkBorn` only from the prior (the E3 spread). A carried old-form entry therefore stays old-form for every later run.
  - An entry gains a birth time only when a later run finds a link at the name and keeps it again. That writes a fresh `_keptLinkEntry`, and the settle then skips the prior because `failed` already names the file.
  - When the link is gone, which is the case the carry exists for, the entry never converts.
- Acceptable on Q-3's premise. I read the six newest deploy-demo runs again: of 293, the newest three are b16d08e0, 15e5c1c0 and f2981bd1, all `push skipped`. Repository variables: `total_count 0`.
- After any install runs PR 290's code without this change, an old-form entry can exist indefinitely. Records should carry that as an open item of RD-1079 (old-form entries); this branch has no follow-up for it.

### 4. No new unlink, no link followed, no new read; texts unchanged; `withholdOutsidePaths` untouched: CONFIRMED
- Occurrence counts, BASE to A: `unlinkSync` 5 to 5, `rmdirSync` 1 to 1, `realpathSync` 6 to 6, `readlinkSync` 1 to 1, `fs.statSync(` 2 to 2, `existsSync` 8 to 8, `readFileSync` 4 to 4, `writeFileSync` 1 to 1, `lstatSync` 15 to 18.
- The four added `fs.lstatSync` lines (one of them replaces an existing call) each lstat a name that is already being lstat'd at that point:
  - `p` in `_keptLinkEntry`
  - `path.resolve(dataDir, prior.file)` in the snapshot
  - `copy.path` and `full` just before the existing unlinks
- `lstat` never follows a link.
- Every existing string literal is unchanged: the diff removes only the two code lines named above.
- server.js is unchanged from BASE to K. `withholdOutsidePaths` (server.js 19349-) rewrites a string field only where an absolute path outside DATA_DIR occurs; its backstop regex matches only tokens that begin with `/`. `keptLinkBorn` is a decimal-digit string (a string, not a JSON number), so the filter never changes it.

### 5. Step L: the probe sources match the claims
- `linux2535a2.sh` (sha256 37dddc9b... as STATUS):
  - runs `docker run --rm --network none --cpus 2 --memory 2g`, with `--mount type=volume,dst=/scratch` (an anonymous docker volume: not a bind mount, not tmpfs);
  - takes `IMG` node:24-bookworm, pinned by the digest it printed.
- `linux2535a2-in.sh` prints `stat -f -c %T`. `ext2/ext3` is GNU stat's name for the EF53 magic that ext4 shares.
- `born2535a2.js` (L-a and L-b):
  - `reused` counts dev:ino equal AND the new entry a symbolic link. `tie` compares the bigint `birthtimeNs`.
  - In `lx/out/born-scratch.txt` I count 40 `L-ab` rounds. `reused yes` appears 42 times (40 rounds plus the 2 controls) and `tie yes` 2 times (the 2 controls only). born-tmp.txt reads the same.
  - The controls fired: same-link tie yes and reused yes; regular-after-unlink 20 of 20.
- `lc2535a2.js` (L-c):
  - BASE reads `purged ok=true reused=yes` on N, W1, W2 and W3. Fix reads `kept-carried kl=match carried-born=equal` on each. The W4 and W5 controls read the same on base, fix and mt.
  - MT is the one-line removal of `!st.isSymbolicLink()` in `_noteRemovedLink` (`diff` of `lx/in/fix` against `lx/in/mt`). It reads `purged ok=true` on W1o only, so on Linux `W1o` catches MT.
- The fix that Step L ran (`lx/in/fix`, blob 06ee1a43) differs from A's committed blob 11c1f245 by **one comment line** (`diff`: line 604, "as RD-744 notes a removed name" became "as the hard-link check notes a removed one"). Step L therefore measured the committed code.
- **The tie reading is valid for that kernel only: see F-3.**

### 6. Verify
- `logs/verify-linux-update.log` and `logs/verify-plain.log` each end `Test Suites: 448 passed, 448 total`, `Tests: 6911 passed, 6911 total`, `VERDICT: PASS - 6911/6911`. The counts diff (BASE to K) is `_updated`, `tests` 6901 to 6911 and `suites` 446 to 448 only. That is BASE plus 10 cells (5+5) and plus 2 suites.
- Local CodeQL: `cq/cq1/cq.rc` reads `cq rc=0`, and the table reads `KEPT total 0 high+ 0`, `NEW total 0 high+ 0`, `RESULT rc 0 PASS`. `verdict_6aa45101...json` holds `kept_high 0, new_high 0`.
- **The pull request's own CodeQL: NOT YET RUN (no PR exists).** It stays a landing precondition under HOLD 23.

## Findings

**F-1 (Minor): neither comparison in `_confirmKeptLinksRemoved` is decided by any cell. Dropping the birth comparison (MD) or the key comparison (MK) leaves all 29 cells green.**
- FOUND: the confirm test is `gone.key === prior.keptLink && (born === null || gone.born === born)`.
  - MD replaces `(born === null || gone.born === born)` with `(true)`. MK replaces `gone.key === prior.keptLink &&` with `true &&`.
  - On APFS, W2's new link gets a new inode, so the key comparison carries it. With MK, the birth comparison still carries it. W1 and W3 are never noted. N1 to N5 skip the confirm step, except N3 and N4, which are controls.
  - **On ext4 MD is the whole of RD-1076's W2 shape.** The snapshot is read before the hooks, so D-3 cannot see the swap; the new link takes the freed inode, so the key matches; only the birth comparison carries it. With MD, a run certifies `purged` there.
  - Step L ran fix and MT only, never MD. This is the stamp's 2026-11-18 family: a clause no cell decides alone.
- TESTED: scratch runs, macOS, node v26.13.0 (the seat used v24.22.2), over rd1079-a, rd1076-a, rd1073-a, rd1073-b, rd845-a and my scratch file `zz-gate-scratch` (G1, G2), 29 cells:

  | variant | red cells |
  |---|---|
  | A | none |
  | BASE (negative control) | G2, N1, N2, N5, W1, W2, W3 |
  | MD | G2 |
  | MK | none |

  NOT TESTED: MD on Linux (no docker run of mine); the full 448-suite run under any of my variants.
- HOW:
  - G2 is a lifted cell in N1's form. Its prior comes from the shipped `_keptLinkEntry`, the snapshot is taken, and a removed-note is forced with the kept key and birth+7 before the confirm step and the settle; it expects 1 carried. It is red under MD, green at A, and red at BASE (no function to lift).
  - Commands: `runv.sh A BASE MD MK MN7 MN8 MB`. Results are in `res.<variant>.json`.
- No product defect: the code as read is right. The gap is that nothing pins it. Fix (next round or a follow-on, the seat's choice under the kit): one lifted cell like G2 for the birth comparison, and one for the key comparison (forced note with another key, the same birth: carried). The hosted Linux build's W2 probably exercises the MD branch (inode reuse 20 of 20 in Step L); that is UNMEASURED.

**F-2 (Minor): dropping the note in the copy loop (E7) is caught by no cell. If it regresses, a kept recovery-copy link can never clear (fail-closed).**
- FOUND: the only control that clears a kept link on run 2 is at the store name (`feedback.json`: W4, P1, L5, K2). No cell clears a kept link in the copy loop. MN7 (E7's line removed) leaves all of the seat's cells green.
- The consequence is liveness only: the failure is carried forever, and no certificate is false. MN8 (the store-loop note removed) is caught by P1 and W4.
- TESTED (scratch, as in F-1):
  - G1 is the copy-loop form of W4 (`backups/settings.backup.json` kept by EACCES, the canary removed, the link left). It is green at A, so the copy-loop clear works as built, and it is red under MN7.
  - MN8 reads red on ['P1','W4'].
- HOW: `runv.sh` as in F-1. Fix: a copy-loop control cell like G1.

**F-3 (Minor): Step L's "ties 0 at 0 ms" was measured on a kernel (7.0.14-linuxkit) that stamped fine-grained birth times. On a kernel that stamps only coarse ticks, the gap-0 rounds would likely have tied.**
- FOUND: in `born-scratch.txt` all 20 gap-0 replacements were born less than 1 ms after the original. The smallest delta was 183 microseconds. Twenty `born-new` values share the residue `235001` mod 1 ms, so this kernel hands out both tick-aligned and fine stamps.
- The hosted runner's kernel and its timestamp granularity are UNMEASURED.
- Bound on the risk:
  - In both product shapes the replacement is born after a whole purge run has already read the kept link, so a tie needs the kept link's birth and its replacement's birth to fall within one tick.
  - A tie only puts that one shape back to BASE's behaviour; it is never worse than BASE.
  - Shape (v) is already listed as open in STATUS and the kit.
- TESTED: the seat's raw out files only (residue and delta arithmetic in python). NOT TESTED: any other kernel.
- HOW: `python3` over `lx/out/born-scratch.txt` (residue and delta counts). Positive control: the same script counts the residue `235001` twice in the `born-old` values.
- Action: none for landing. Watch the hosted build's rd1076-a W2, its first Linux run. A W2 red there that is not reproducible would be this tie.

**F-4 (Info): old-form entries never convert; see item 3.** For records: RD-1079 stays open for any `keptLink` entry written without a birth time. Q-3's premise is why that is accepted now.

**F-5 (Info): disclosures checked.**
- The comment-only gap between Step L's blob and the committed one (item 5) is confirmed by `diff`.
- The seat's three `cd` commands at Step 0 wrote nothing, per its own disclosure. I did not verify this beyond STATUS.
- I counted 5 of at most 7 lock acquisitions in STATUS. Each `.out` I read shows acquired and released, rc 0.

## Not tested by this gate
- Any docker or Linux run of my own: MD on ext4, and the jest cells on Linux.
- The full suite under my mutants.
- The hosted build and the PR's CodeQL (no PR yet).
- Jira texts.
- musl and x86_64.

GATE B2550: GO WITH FINDINGS @ 6aa4510
