GATE B2425: GO WITH FINDINGS @ 9fc6b39 on base 768b7c1

# Gate B2425 (tier G1, round 1 of 2, read-only): NexusAI branch b2419b/nl2-erasure-1072-1073

Head `9fc6b39fb2ca7c07d771083f548cbca01b4c56e4`, base `768b7c1cea0a8e1675edac51d02522263df94f48`.

## What was checked
- **The diff.** Read by `gh api -X GET` (raw contents at both refs) under the NexusAI `GH_CONFIG_DIR`. The ref `heads/b2419b/nl2-erasure-1072-1073` = `9fc6b39f`. Main = `26ade811`.
  - compare: ahead 2, behind 0; exactly four files: `backend/dataErasure.js` +84 -8, the two new test files (+285, +240), and the counts file +3 -3.
  - `git hash-object` gives base `a65e0aec...` and head `73583ad4...`, equal to the kit's frozen apply line.
  - The two test files at head hash to the lane's `a0 test blob` lines (`b43ae0b4...`, `5aecd79c...`), so the lane ran the committed cells.
- **Counts.** 6876/442 became 6891/444, which is +15 tests and +2 suites; the `_updated` field also changed. Both verify logs read `VERDICT: PASS - 6891/6891 tests passed across 444 suites`, with EADDRINUSE 0 in each (`grep -c -i`; control: the VERDICT line matched).
- **The lane log, read whole.**
  - The red-first judges read exactly `G1..G6` and `L1,L2,L3,L4,L6,L7`. All 12 failures are assertion failures (`expect(...).toBe` and similar), none a crash. `numTotalTests` is 15.
  - 36 green judges PASS: the 2 new files plus the 34 neighbours.
  - Each of M1 to M10 reads `JUDGE red PASS` with exactly its row. I read every red judge log against `mut2419b.tsv`, and each mutant's old and new text is a real behaviour change.
  - The lane ends with the base blob restored and porcelain 0.
- **CodeQL** (STATUS): rc 0; NEW 0; KEPT 0.

## The data-destruction surface: no new delete, follow or certification found
- **No unlink site changed.** The folder branch still calls `_purgeTree`, the link branch still unlinks only the link, and the file branch still refuses on `_hardLinkRefusal` before any unlink.
- **Moving `replacedEntry` above the shape branch changes nothing that is removed.** `_replacedLinkedStore` is a pure function of the snapshot and `liveStat`, with no fs call. For a regular file it is still pushed only on the same path as at base (after the refusal check, at the unlink).
- **The new reads are read-only, and none can turn a failure into a purge:**
  - `lstat` of the kept name;
  - JS `fs.realpathSync` of a link that `_linkTargetOrNull` resolved with the same call a moment before;
  - in `_snapshotKeptLinks`, `lstat(path.resolve(dataDir, prior.file))`. This is the form `_snapshotRefusedNames` already uses. `forAudit` records an outside copy by its absolute path, so the resolve is exact.
- **The new settle only adds failures.** It never pushes to `purged` and never splices `failed`.
- **RD-1072:**
  - All three shapes (absent, link, folder) carry the earlier inode, and later runs carry it through `_settleRefusedNames` with `REPLACED_MARK`. Measured by G1 to G6 and the seat's probes.
  - G7, a store with one name, still reads purged.
  - The file-case text is byte for byte at base. Diff read: `now` defaults to `'the new file was removed'`, and G8 is green at both.
- **RD-1073:**
  - The carry is keyed on `keptLink` and never consults `unverifiedTarget`. No `lstat`, `exists` or `realpath` of the target appears in `_settleKeptLinks` (read).
  - A carried text is kept verbatim (L4, M9).

## Findings (ranked)

**F1 (medium; the RD-1073 fix is incomplete, not a regression): a kept link replaced DURING the run is still certified purged.**
- FOUND: `_snapshotKeptLinks` runs before the purge hooks. `_settleKeptLinks` clears the carry when that early snapshot equals `keptLink` and the name is in `purged`. It never checks which inode the loop actually removed. So a link swapped for a regular file after the snapshot (by a hook or a concurrent writer) is unlinked, recorded purged, and the carry is cleared. RD-1072 treats exactly this window (snapshot, then hooks, then loop) as its threat model. The kit's "shapes outside" list does not name it (its item iv is lstat-to-unlink only).
- TESTED: a plain-node probe on copies of the base and head erasure files, in gate scratch `fleet/state/s358/g2425/`.
  - Case HOOKSWAP: run 1 keeps `feedback.json` (native ENOENT injected, hits 1, `keptLink` set). On run 2 an onPurge hook swaps the link for a regular file.
  - Head: `run2 purged ok=true failed=[] purged-has=true canary=present`.
  - Base: the same row.
  - Control: the same replacement made BEFORE run 2 (the L3 shape) reads `purged_incomplete ok=false failed=["feedback.json"]` at head.
- HOW to close (a follow-on, not this branch): settle only on the inode this run removed at that name. RD-744 round 2 does this with `listedNames.removed`: record the link's key at its unlink in the live-store and copy loops, and require it to equal `keptLink`. Add a cell of the HOOKSWAP shape.

**F2 (low to medium; NEW with this change): `unverifiedTarget` can leak part of an outside path through the first-run withholding filter.**
- FOUND: `withholdOutsidePaths` in `backend/server.js` (lines 19349-19379 at head) replaces whole only `file`, `survivingTarget` and the error's last `: ` tail. Any other string field gets only the backstop regex, which stops at whitespace, a comma, a quote or a parenthesis. The new `unverifiedTarget` field, and the carried text's `(the resolver named <target>, unverified)`, are not in that whole-path set.
- TESTED: the function was extracted verbatim from head into scratch and run with DATA_DIR `/srv/data`.
  - Target `/Users/x/My Data/secret.json`: both the kept entry and the carried entry return `[path ... withheld ...] Data/secret.json`, so the tail leaks.
  - Control: the same path as `survivingTarget` is replaced whole.
  - A target with no spaces is withheld whole in every field.
- Exposure: only the admin route `/api/admin/erasure-status`, and only in the window before setup is complete with no admin signed in (RD-839). Signed-in admins are meant to see full paths.
- HOW to close (a follow-on; `server.js` is outside this branch's file list): add `copy.unverifiedTarget` to the `known` set, and add a cell of the rd839 form with a spaced target.

**F3 (low; a test gap, fail-closed direction): the "same link, removed by this run's own checks" clear has no cell and no mutant.**
- FOUND: L5 ("decided by its own checks") passes through the earlier `failed.some(...)` skip. It never reaches `if (stillHere && purged.includes(prior.file)) continue;`.
- TESTED:
  - No cell in the rd1073 file removes the canary: `grep -c` for `unlinkSync(t.canary` gives 0 (control: `unlinkSync(t.link` gives 5).
  - Probe CANARYGONE (kept on run 1, canary removed, link left in place): head reads run 2 `purged ok=true canary=gone` (correct).
  - A gate mutant with that line deleted reads `purged_incomplete failed=["feedback.json"]`.
  - So deleting the line, which turns into a permanent false failure, would survive all 15 cells.
- HOW to close: one cell of the CANARYGONE shape, and one mutant.

**F4 (info, by reading): one kept-link detail is lost when a replaced carry shares the name.**
- When a replaced-store carry and a kept-link carry share a name (the G4 shape), the run-2 kept settle skips on `failed.some(f.file === prior.file)`. The name stays a permanent failure through `refusedInode`, but the record loses `keptLink` and `unverifiedTarget` for it.
- No false purge results.

**Candidates C-1 to C-4:**
- C-1 (a kept link in a tree), C-2 (a kept link at a sibling) and C-4 are left exactly as at base. Those sites still push the raw error, the same as before.
- C-3 is the only one this change widens. A hard-linked store whose other names are all our own, and which is deleted, linked over or made a folder mid-run, now reads a permanent failure with no operator exit. This is fail-closed (liveness, not a false purge) and is accepted under the default with no operator exit. It belongs in the records next to F1.

**Seat-process notes (not product):**
- The STATUS file's first line still reads the placeholder header.
- The seat disclosed one typed `cd` before reading the kit. It only changed the shell's directory to the project folder itself.

## NOT TESTED by this gate
- No jest run: the lane, judge and verify logs were read.
- Real Linux, musl and network shares.
- Inode reuse at a kept-link name. On ext4 a freed inode number can come back, so a new link at the same name could read as "the same link". This is the same limit the base `refusedInode` identity has.

## FOR-RECORDS
The erasure change makes a hard-linked live store that is absent, a link or a folder when the purge reaches it a permanent failure carrying its earlier inode. A store with one name is still purged, and the file-replacement text is unchanged. It also gives every live store or recovery copy kept as an unresolvable link its own identity (`keptLink`) and a lexical `unverifiedTarget`, so the failure is carried when that link is later removed or replaced between runs. Neither change adds an unlink, follows a link, or reads beyond a name the purge already visits; the 34 neighbouring suites and the whole suite (6891 tests in 444 suites) stay green. Three gaps remain:
- (1) a kept link replaced inside a run, after the pre-hook snapshot, is still certified purged, as it was at base;
- (2) the first-run path filter on the erasure status route does not withhold `unverifiedTarget` whole, so a target path with a space leaks its tail;
- (3) the "same link removed by this run" clear has no test.

Kept links inside a directory store or at an interrupted-write sibling remain uncarried. Neither failure kind has an operator exit.
