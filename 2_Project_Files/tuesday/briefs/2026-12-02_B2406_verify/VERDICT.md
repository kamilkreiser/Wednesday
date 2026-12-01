GATE B2406: GO WITH FINDINGS @ 7fd155b on main 1a8940d

Gate G1, round 2 of 2 (the last round). Read-only, in-session Opus. Head `7fd155b9766b70ec2609453b3306b6ff6d37f92c`. Read by `gh api -X GET .../git/matching-refs/heads/b2384c` at 01:23:50 AEDT: exactly that one ref. Main is `1a8940d7225194ccde21e8acbaa08c8637453cdd`, and PR 284 (head `edbf05d1`) is still open, not merged. Nothing was written in NexusAI, its lanes or GitHub. No jest, no lock. I used only read git verbs on `.tools/b2405b/clone`. The probes ran as plain node (v24.22.2) on scratch copies under `fleet/state/s356/g2406/` (`r1/` = the 6953b983 erasure files, `head/` = the 7fd155b9 ones).

No finding blocks landing. Every round-1 finding was either closed as asked or left to its ticket as Tuesday ruled. Nothing in this diff can certify a false purge that round 1 did not. The findings below are a pre-existing class, wording problems in committed text, and one text that overstates permanence on the safe side.

## What was verified (instrument / control)
- **Chain.** K2 7fd155b9 has parent A2 9780dbcb, A2 has parent M 5389d438, and M has parents 6953b983 (^1) and 1a8940d7 (^2). The identity on all three is the repo noreply. `rev-list --left-right --count main...head` gives `0 5`. `diff --stat main head` lists 8 paths: `backend/dataErasure.js`, the six `__tests__/rd105[789]*` files and the counts file. The round-1 files and all 28 older neighbours do not appear in `diff 6953b983..7fd155b9`, so they are unchanged.
- **Merge M.** `diff --name-status 1a8940d7 5389d438` lists only the branch's 4 paths. So every path main owns is byte-equal to main in M, and nothing of main is lost or altered. The counts blob at M is `584c9bd1`, main's whole. `diff 6953b983 M` lists exactly main's 4 paths: HISTORY.md, rd1070 test, counts file and first-run-setup.js.
- **Frozen writer.** `apply2405b.py` (sha256 f26d0a5a.., the same in TUESDAY and in the lane copy) on a scratch copy of `6953b983:backend/dataErasure.js` printed `check BASE 5/0`. `apply` printed `blob-before de46775f.. blob-after a65e0aec..`. `cmp` against the head's file is EQUAL. Control: round 1 vs head differs at line 91. The blob is `a65e0aec` at both A2 and K2.
- **Probes reproduced independently.** I ran `measure2405b.sh` and `measure2384c.sh` on my own r1 and head copies. The PROBE lines `diff` empty against `expect2405b-base.txt`, `expect2405b-applied.txt` and `expect2384c-applied.txt` (both r1 and head for the round-1 set). Every PROBE-RC is 0 (9, 9, 12, 12).
- **Lane relayed and spot-checked at source.** In `.tools/b2405b/logs/b2405b-lane.out`, 9 `JUDGE red PASS` (3 red-first + 6 mutants) and 34 `JUDGE green PASS`. The only `FAIL` substring is in a suite name (control: grep found it). `a1-redfirst.json` gives numTotalTests 10 and failed 4: K5, K6, R6 and R7 failed, and K7, K8, R8, R9, A5 and A6 passed. The lane's `a0 test blob` values (14370326, d368bcf8, f86a57d6) equal the head's `ls-tree` blobs, so the tested files are the committed ones. Both `verify-*.log` read `VERDICT: PASS - 6856/6856 tests passed across 438 suites`. CodeQL rc 0 (NEW 0, KEPT 0) and gitleaks are relayed from STATUS.

## Answers to the questions
- **F1 (closed).** After a JS resolver success, `_linkTargetOrNull` now calls `realpathSync.native` itself. ENOENT/ENOTDIR throws `KERNEL_DISAGREES`, and every other error is `throw e`, the same as round 1's `_kernelTargetOrNull`; the diff confirms this. All four callers (lines 224, 575, 1389, 1490) catch the throw before `unlinkSync`, so the link is KEPT and named as a failure everywhere.
  - TESTED in the live store: K5/K6, my f1x REDRIVE-KEEP (run 2 is still incomplete and the link is present).
  - TESTED in the tree caller: my f1x TREE probe. At round 1 it gives `purged ok=true link=gone` (a false purge). At head it gives `purged_incomplete`, link present, canary intact.
  - The JS error branches are byte-identical. My lexical probes (`sd/../x.json` with nothing at the kernel target, and an ENOTDIR variant) read `js=ENOENT/ENOTDIR`, purged, equal at r1 and head. Node's JS realpath stats through every link, so a JS success followed by a kernel ENOENT happens only under a fault or a race. No round-1 purge that was correct now refuses, except a target removed between the two calls, which fails once and settles on the next run.
  - Can a later run certify without the target gone? Only when the kept link is removed outside the purge (finding G1).
- **F2 (closed).** The replaced text now ends `...an operator must confirm the other name is removed. A re-run of the purge carries this failure and cannot clear it, because the earlier file can no longer be read at this name`. `_settleRefusedNames` carries `prior.error` whole whenever it holds `REPLACED_MARK` (T1 runs 1-3 `replaced-says-permanent`; R6/R7/R8). A real refusal keeps its own template, byte-identical after `replacedText ||` (T2 run 2 `earlier-refusal`; R9). "Cannot clear" overstates slightly, on the safe side (G3).
- **Round-1 readings unchanged.** These are unchanged: the 14 round-1 probe lines (my reproduction), the 13 round-1 cells and 28 older neighbours (34/34 green judges), and the round-1 files (not in the diff).
- **Cells.** All 10 cells use `jest.resetModules()` + `require('../backend/dataErasure')` and drive the module through `requestErasure` then `purgeNow` (R7/R8 re-drive with `purgeNow`, and R7 reads `_readRawState()`). No helper copy. Injection is `jest.spyOn(fs.realpathSync,'native')` with a hit count and `mockRestore` in `finally`.
  - Red-first at M was exactly K5,K6 / none / R6,R7.
  - Each mutant was red on its own row only: N1 K5,K6; N2 A5,A6; N3 R7; N4 R6; N6 R1,R2; N7 R4.
  - Other single edits are also caught:
    - dropping ENOTDIR or ENOENT from the test (K6 / K5)
    - `throw e` to `return null` (K8)
    - carrying `prior.error` for every entry (R9)
    - REPLACED_MARK drift (R7)
  - Only unobservable edits stay green: the `KERNEL_DISAGREES` code string (no reader) and the R2T4 doc comment.
- **F4 (c).** The seat's "equivalent" reading is sound. The two snapshots are adjacent lines (1201, 1203) of pure `lstat` reads, with no write, hook or await between them. Order can only matter under a one-shot lstat fault on a name that is both a prior refused name and a multi-name store. Either order then still carries a failure: a prior name with `refusedInode` is carried by `_settleRefusedNames` unless the same inode is gone. The probe's N5 diffs are empty, V4 included.
- **F3 (not made worse; ticket accurate).** My f3 probe (D1 unlink, D2 dangling symlink, D3 folder by hook) reads `purged ok=true failed=[] canary=intact` at both r1 and head, so the outcome is identical. The ticket's mechanism sentences match the code: line 1446 `if (e.code === 'ENOENT') continue`; the symlink branch resolves only the new link; and `_replacedLinkedStore` returns null for a non-file.
- **Deploy.** `.github/workflows/deploy-demo.yml` has the same blob `597b3487` at the head and at main.
  - Lines 26-32: `on: push: branches: [main]`, paths-ignore `'**.md'`, `'docs/**'`, `'tests/**'`.
  - Line 53: build `if: ${{ vars.CI_DEPLOY_ENABLED == 'true' && ...`.
  - Line 91: deploy `if: ${{ always() && vars.CI_DEPLOY_ENABLED == 'true' && ...`.
  - The repo's Actions variables give total_count 0 (organisation and environment variables not read).
  - `deploy.yml` line 14-15 is `on: workflow_dispatch` only.
  - Nothing differs from the kit. The landing starts deploy-demo, and both jobs are expected to be skipped.

## Findings (ranked)
**G1. LOW (pre-existing class; not made worse). A kept link carries no target, so if it is removed outside the purge, the next run certifies purged.**
FOUND: A `KERNEL_DISAGREES` entry, like every `could not resolve symlink:` entry, has no `survivingTarget` and no `refusedInode`. The live loop skips an absent name (line 1446), and `_settleSurvivingTargets`/`_settleRefusedNames` carry nothing for it.
TESTED (f1x / f1x-eacces REDRIVE-RM): run 1 is `purged_incomplete` with the link present. Then the link is unlinked outside the purge. Run 2 gives `purged ok=true`, canary intact. The EACCES shape reads identically at r1 and head, and the KERNEL_DISAGREES shape reads the same at head. Round 1 certified that shape on run 1, so round 2 is strictly better.
HOW: a follow-up ticket. Carry a kept link's identity (the JS answer as an unverified target, or the link's own lstat key) so that a re-drive that finds the name absent stays a failure until the target is shown gone.

**G2. INFO (committed text). The A2 message and the code comment say "every caller ... records `could not resolve symlink: <message>`".**
FOUND: `_purgeTree` (line 241) and `_removeInterruptedWrite` (line 585) record the bare message. The behaviour is right in all four callers (the link is kept), but the claim is not literally true. The 10 cells cover only the live-store caller.
TESTED: my f1x TREE probe shows the bare text `the resolver reached a file ... so the link is kept` with the link present.
HOW: nothing to change before landing (history is not rewritten). Optionally add a tree-caller cell with the follow-up ticket.

**G3. INFO. "cannot clear it" is a little stronger than the code.**
FOUND (read from source, not run): `_settleRefusedNames` clears a replaced entry if the earlier inode is at the name again with nlink 1, or is removed by this run. That happens if an operator re-links the earlier file at the name and removes the outside name, or if the inode number is reused after every name was freed. In both cases the bytes really are gone or removed by the run, so the overstatement is fail-safe.
HOW: none needed; at most, the records can say "no ordinary re-run".

**G4. INFO (agrees with the seat's C-3).** The replaced-store class is read from a substring of the stored text. A record without the mark is still carried as a failure, just with the refusal text. A reason field would remove that dependence.

## Counts
K2's pair 6856/438 = main 6833/432 + 23/+6 (DERIVED and read from the counts blob `c0157803`). PR 284's counts at `edbf05d1` (read by gh GET) are 6853/436, and its test files are disjoint from this branch's. If PR 284 lands first, regenerating on the merged tree should give **6876 tests / 442 suites** (6853+23, 436+6, arithmetic only). My reading agrees with the commission's.

## FOR RECORDS
This is round 2 of the three erasure tickets, in one product file and three new test files with 10 cells. After the JavaScript resolver succeeds, a kernel answer of "no such file" or "not a directory" now keeps the link and records a failure instead of certifying it purged. A store replaced during a run is recorded, and carried on every re-drive, with a text that says a re-run cannot clear it; a real hard-link refusal keeps its own text. Two cells now hold the rule that a folder the kernel cannot resolve is never counted as one of our names. Main was brought in by a merge commit, which kept main's files byte for byte. Red-first, six mutants, 31 neighbouring suites and two whole-suite runs read as predicted, and the committed product file equals the frozen writer's output byte for byte. Open after landing:
- a kept link removed outside the purge is certified on the next run (pre-existing class);
- a hard-linked store deleted, or replaced by a symlink or a folder, during the run is still certified purged;
- no operator exit is defined for a replaced store;
- real Linux, musl and network-share data directories are unmeasured.
