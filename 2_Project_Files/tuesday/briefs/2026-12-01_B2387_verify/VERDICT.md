GATE B2387: GO WITH FINDINGS @ 6953b98 on main 1a8940d

Gate G1, round 1 of 2. Read-only, in-session Opus. Head `6953b983724ff7d132b22d5afa831e0cc12e3d03` (origin ref read by `gh api -X GET .../git/ref/heads/b2384c/l2-erasure-1058-1057-1059`, the same sha); main `1a8940d7225194ccde21e8acbaa08c8637453cdd` (same instrument). Nothing was written in NexusAI, its lanes or GitHub. No jest or lock was used. Probes ran as plain node on copies under this session's scratchpad.

## What was verified (instrument / control)
- **The diff 96636801..6953b983:** 5 paths: `backend/dataErasure.js` +58/-2, three new test files (137, 152, 189 lines), and the counts file +3/-3. The commit parents are A=f54ace0 -> BASE and K -> A, and the identity is the repo noreply on both. Instrument: `git log`, `git diff --stat` in the lane worktree, read verbs only.
- **The product file matches the frozen writer.** `apply2384c.py` (sha256 bb9baf5f.., the same in TUESDAY and in the lane copy) was run with `apply` on a scratch copy of BASE's `dataErasure.js` and printed `blob-before 9fdb3851.. blob-after de46775f..`. `cmp` against the head's file reads EQUAL. Control: BASE vs head differs. The head's blob in `ls-tree` is `de46775f..`.
- **The tested test files are the committed ones.** The lane-2 `a0 test blob` values (01f2e187, 72d29eb6, 272b38d3) are equal to the head's `ls-tree` blobs.
- **Main moved since BASE (`compare` 96636801...1a8940d, ahead 5).** The changed paths are `HISTORY.md`, `__tests__/rd1070-first-run-server-values-are-text.test.js`, `scripts/verify-expected-counts.json` and `static/js/first-run-setup.js`. HOLD 20 allows all of them, and none of them is an erasure file, helper, neighbour or workflow.
- **The cells use the real module.** Each cell calls `jest.resetModules()` + `require('../backend/dataErasure')` and drives it through `requestErasure` then `purgeNow` (the K2/R2 re-drives call `purgeNow` directly). There are no helper copies. Red-first on BASE is K1,K2 / A1 / R1,R2 exactly (lane-2 judge logs, want==got). M1 turns K1,K2 red, M2 turns A1 red and M3 turns R1,R2 red. 31/31 green judges. Whole suite 6835/6835 in 434 suites twice.
- **Step M:** at BASE, the applied change and the mutants, the readings equal the kit's FOUND 5/6 (STATUS logs read whole).

## Answers to the questions
- **E1 (RD-1058):** the JS resolver's error branches are byte-identical: ENOENT/ENOTDIR go to the kernel, ELOOP goes to the chain walk, and anything else is thrown. The kernel call after a JS success sits outside the try. ENOENT/ENOTDIR from it return null, and anything else (ELOOP, EACCES) is thrown, so the caller records a failure and keeps the link. JS success means Node's JS realpath already `stat`ed the link through the kernel, so the null outcome is reachable only through a resolver fault or a race (finding F1).
- **E2 (RD-1057):** `_physicalName` returning null drops that name from the set, and `ours` can only shrink: when no name is counted it defaults to 1, which equals the old minimum. So a null can only refuse more; it cannot hide an outside link. The inside test stays lexical (RD-745). The A3 two-own-names control and rd745 K13 stay green.
- **E3 (RD-1059):** `purgeNow` is the only path into the purge, and the hooks loop occurs once. The snapshot is taken after `_snapshotRefusedNames` and before the marker write and the hooks. The earlier inode is carried through `refusedInode`, and `_settleRefusedNames` keeps it on the re-drive (R2, and my O1 run 2/3).
- **Ordinary shapes covered by the 28 neighbours, all unchanged (31 green judges):** a dangling link and a loop or long chain (rd640, rd838); a link through a file (rd824 N10/N11); a lexical null confirmed by the kernel (rd824-a W11); a live store that is a symlink (rd639); a surviving target carried (rd684); a hard-linked refusal (rd685); a refusal carried by inode, including V1 and V4 (rd744 x2); a symlinked or non-normalised DATA_DIR (rd745 K13); a file named once (rd750); tmp siblings (rd627a); attachment trees, backups and every read location; N8-1 partial purge (the snapshot never calls `recoveryCopiesFor`); ledger writers (no new `_writeState` call or raw write). The change adds one refusal-direction change toward never finishing, in a shape none of these cover: F2.
- **Named limits:** honest for live stores only, the inode named instead of the outside canary, and real Linux, musl and network shares unmeasured. They are incomplete on F1 (musl is not only unmeasured; the success path now trusts it) and on F2 (permanence).
- **Deploy:** `.github/workflows/deploy-demo.yml` has the same blob `597b3487` at the head and at main. Lines 26-32: `on: push: branches: [main]`, with `paths-ignore` `'**.md'`, `'docs/**'`, `'tests/**'`. Line 53: the build job is gated on `if: ${{ vars.CI_DEPLOY_ENABLED == 'true' && ...`. Line 91: the deploy job is gated on `if: ${{ always() && vars.CI_DEPLOY_ENABLED == 'true' && ...`. The repository's Actions variables have `total_count` 0 (organisation and environment variables were not read). Nothing differs from the kit.

## Findings (ranked)
**F1. MEDIUM-LOW (hardening; not reachable on macOS or glibc without a fault). After a JS success, a kernel null now certifies the link purged.**
FOUND: in `_linkTargetOrNull`, after a JS success the function returns `_kernelTargetOrNull(p)`. When `realpathSync.native` answers ENOENT/ENOTDIR, that is null, so the link is removed and recorded `purged`. At BASE, the JS answer was returned and a surviving target was a failure. Safety on this path now rests entirely on the native resolver. That resolver is the production image's musl, which the change does not measure. A procfs-based `realpath` with no /proc answers ENOENT.
TESTED: plain node on scratch copies, case N1. `feedback.json` is a symlink to an outside canary, and `realpathSync.native` is stubbed to throw ENOENT for that link. BASE: `purged_incomplete ok=false failed=[feedback.json: symlink removed but its target still holds the data]`. HEAD: `purged ok=true purged=[feedback.json]`, with the canary intact.
HOW to fix: treat ENOENT/ENOTDIR from the kernel after a JS success as inconsistent, so it throws and the link is kept. A target removed between the two calls then reads as a failure that the next run settles. No cell changes, because K4 takes the JS ENOENT branch. Suggest a follow-up ticket; it does not block this landing.

**F2. LOW. An RD-1059 failure has no exit, and its operator text promises one.**
FOUND: `_settleRefusedNames` resolves a carried entry only when the snapshot's key equals `refusedInode`. A replaced name can never hold the earlier inode again. `requestErasure` refuses on `purged_incomplete`, so every RD-1059 entry is permanent. The text "an operator must confirm the other name is removed, then re-run the purge" names an exit that re-running never gives. On the re-drive the carried text says "an earlier run refused this name because another name still held its data", which is not what happened.
TESTED: case O1. `settings.json` and `backups/settings.backup.json` are two of our own names on one inode, and a hook replaces the live store once. BASE: run 1 `purged ok=true`, which is correct because both names are gone. HEAD: runs 1, 2 and 3 all `purged_incomplete`, with no file left but the record. This is limit (ii) ("reads as a failure"), but its permanence is not stated.
Reachability is very low: `purgeNow` is synchronous; the only production hook (server.js 425) writes no file; and `git grep linkSync` in `backend/`, excluding unlink, readlink and symlink, gives 0, so the product never makes hard links (control: `unlinkSync` gives 7 hits in `dataErasure.js`).
HOW to fix: state the permanence in the records, and either define an operator exit or reword the text.

**F3. LOW (pre-existing, same family; candidate). A hard-linked store deleted mid-run is certified purged.**
TESTED: case D1. `settings.json` is hard-linked outside, and a hook unlinks it. BASE and HEAD both read `purged ok=true`, with the canary intact. The new snapshot holds the evidence, but the live loop's ENOENT `continue` ignores it. Add this to the seat's C-1 (replacement by a symlink or a folder).

**F4. INFO. Mutants beyond M1-M3 that would stay green.**
- E2's null branch replaced by a lexical fallback: no cell resolves a dirname to an error.
- F1's fail-closed variant: no cell distinguishes it.
- E3's snapshot moved before `_snapshotRefusedNames`: only neighbour rd744 V4 catches this, not the new cells.
- E3's snapshot moved after the hooks: R1 catches it.
- Snapshot widened to nlink >= 1: R4 catches it.

**F5. INFO (landing). Pinning the head conflicts with regenerating the counts.**
Regenerating the counts file on the merged tree adds a commit, so the pinned `--match-head-commit 6953b98...` no longer matches. The pin must name the new head, and that counts-only commit needs its own read.

## FOR RECORDS
Three erasure tickets were built in one product file with 13 new cells in three new test files. A link's target is now the path the kernel reaches. The hard-link census counts each physical name once. A live store that had several names and is replaced during the run is recorded as a failure that carries its earlier inode. Red-first, three mutants, 28 neighbouring suites and two whole-suite runs read as predicted. The committed product file equals the frozen writer's output byte for byte. Open after landing:
- a kernel null after a resolver success should fail closed (F1);
- a replaced-store failure has no exit, and its text should say so (F2);
- a hard-linked store deleted, or replaced by a link or a folder, during the run is still certified purged (F3 and the seat's C-1);
- real Linux, musl and network-share data directories are unmeasured.
