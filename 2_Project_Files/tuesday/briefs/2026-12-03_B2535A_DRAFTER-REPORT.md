STARTABLE: YES (A1+A2 kit B2535A1 / M186: yes, frozen product text not compiled by the drafter, Step 3 compiles it first) | YES WITH A DEVIATION (A3 kit B2535A2 / N216: the product edit is NOT frozen; an Opus seat writes it under a binding design; its real-Linux Step L can STOP the default design)

# B2535 lane A drafter report (read-only drafter, Tuesday s370 commission B2535, lane A)

Clocks by `date`: first 11:23:16 AEDT, last before this report 11:50:18 AEDT, Thu 3 Dec 2026. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s370/d2535A/` (`mps/` tarball of MPS main and raw files, `rd/` NexusAI raw files, tickets, neighbour list, `card_carepacks.txt`, `probe/` the one birth-time trial).

## Kits (paths)
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2535A1_SEAT-M186_mps-carepack-zero-and-unreadable-file.md` (+ `.measured`): A1 (MPSCALC-440) and A2 (MPSCALC-121) as ONE kit, two commits. Seat **M186** (highest M seat in briefs before it: 185).
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2535A2_SEAT-N216_nexusai-kept-link-identity-rd1079-rd1076.md` (+ `.measured`): A3 (RD-1079, RD-1076). Seat **N216** (highest N seat before it: 215).
- `stamp_check.py` on each: A1 **60 claims, 60 measured, 0 not measured, rc 0**; A2 **37 claims, 37 measured, 0 not measured, rc 0**. Many sidecar lines classify a backticked name or command as "not a matched literal"; Tuesday should spot-measure the measured ones (e.g. A1 `f1ce5911`, `81b24216`, `84ef515c`; A2 `bd70acd1`, `00422e03`).

## BLUF
1. **A1, MPSCALC-440 (Care Pack zero).** MEASURED open at MPS main `beef60e8`: `PriceBookImporter.cs:611`/`:613` take an agreed zero as the cost; `:618` warns only without a number. Frozen fix E1 (zero goes to the missing branch, cost stored as `SourcePrice.Blank`, existing warning text byte for byte) and E2 (the `docs/IMPORTER.md:15` sentence). Four cells (Z1, Z2 red; Z3, Z4 controls), two mutants. No test at main pins `CARE PACK PRICE MISSING` (grep: only the source line and the doc). Card `datasec-mps-care-packs-unpriced-1202` (shown by `decision_queue.sh show`, ruled a 2026-12-02T13:58): option a "Unavailable until priced; keep Q4_26 in use", detail "Care Packs from Q1 27 are shown as 'price missing' and cannot be quoted; Q4_26 stays the active book until the two-tier import and the zero guard land; then a deploy card comes to you."; its bluf names the zero guard "a safety fix, no ruling needed".
2. **A2, MPSCALC-121.** The approved sentence is in `CLARIFICATIONS.md:3765` (C-201, also C-206 at `:3801`) and the ticket comment of 2026-12-02 21:53: "This file could not be read. Check that you can open it, then attach it again." Main still shows the type sentence for an unreadable file (`attachments.ts:73` pushes `'type'`). Frozen E3/E4 add `REFUSED_UNREADABLE` and a `'unreadable'` refusal; the existing Vitest file is extended (U1 red, U2, U3 green); a NEW stub-mode Playwright spec (E1) runs in the CI stub step automatically (not in `LEFT_OUT`/`STUB_OFF_ONLY`/`BOTH_MODES`).
3. **A1+A2 as one kit**: paths disjoint (A1 `src/MpsCalc.Import`, its tests, `docs/IMPORTER.md`; A2 `web/src/feedback`, one new `web/e2e` spec); size S-M. No lockfile or manifest; M185 (live, `web/package-lock.json` only) does not intersect. A merge deploys nothing (`ci.yml:1-3`).
4. **A3, RD-1079 + RD-1076.** Both open at NexusAI main `b16d08e0` (dataErasure.js blob `24a564b9`; lines re-pointed by grep: snapshot 571/579, settle 587/591/592, call sites 1269 and 1619, unlinks 1470 and 1585, `listedNames.removed` 1382). Design default: a new `keptLinkBorn` field (bigint birth time), snapshot keeps the key only if birth matches, a NEW removed-link map filled at the store and copy loops' unlink of a link plus a confirm step before the settle (RD-1076), and the settle carries the birth field forward. **Binding constraint found:** rd845-a and rd1073-b lift `_keptLinkEntry`, `_snapshotKeptLinks`, `_settleKeptLinks` into a vm context holding only `fs`/`path` plus `KEPT_LINK_MARK`/`_inodeKey`; and rd1073-b K2 builds a prior with no birth field and expects a clear, so the default accepts old-form entries by the old rule (Q-3). **What closes RD-1073:** its hold was "until F-1 = RD-1079 is fixed"; this branch fixes it; the move is left to the records pass (kit says so).

## Facts re-measured (instrument; control)
- MPS main `beef60e86bb9d1edee0bc73f9d0c10772d57147e` (gh GET 11:23:44); open PRs 0; tarball blobs equal tree blobs (`PriceBookImporter.cs` 9a9e01dd both).
- NexusAI main `b16d08e00fce2dc8d1b6e55dc8b9d6796f9e43b4` (gh GET 11:26:20); open PRs none; `contents .sha` = `git hash-object` = 24a564b9; neighbours 38 (git grep at 097b2de5 whose `__tests__` tree 01aed60e equals main's; nonsense control 0); counts 6901/446 (blob b3a69d85).
- MPSCALC-440, -121 Backlog; RD-1079, RD-1076, RD-1073 To Do (Jira GET through the sweep's `jq.py` copy, token read in-process, not printed).
- Birth time TRIAL on APFS (plain node 24.22.2): two successive dangling links at one name: birthtimeNs differ, inodes differ (APFS did not reuse).
- Root records counts (grep -o -i -c): MPSCALC-440 BACKLOG 1, JIRA 2, CLARIFICATIONS 1; MPSCALC-121 4, 3, 9 (controls MPSCALC 1802, 497, 1302 lines).
- Port 5193: no listener in 5180-5199; in 0 SEAT kits of 12-02/12-03 (5183 in 1, B2506, landed).

## D-decisions (drafter's, Tuesday may overrule)
- D-1 One MPS kit for A1+A2 (commission allows; disjoint).
- D-2 A1 builder Sonnet C2 (`model-routing.md:92`) because every product byte is frozen; gate G1 (`:108`) because it changes what price may be quoted.
- D-3 A2 browser step by an in-page `File.prototype.arrayBuffer` override (Playwright cannot script a real folder drop or a mode-000 file).
- D-4 A3 not frozen: the drafter had no safe way to write, compile and prove a multi-site erasure change without jest, the lock or docker; the C4 Opus seat writes it under binding constraints, with its own applier, mutants, static checker (from `static2449.py`) and probes, judged against property-stated red sets. This departs from the B2419B/B2449 form (frozen product blocks).
- D-5 A3's Step L runs FIRST in a `node:24-bookworm` container on an ext4 volume and measures reuse and birth-time ties; a tie at 0 ms is a STOP (ext4 timestamps may be tick-granular: the drafter's concern, UNMEASURED).

## Q-questions for Tuesday (each with a default)
- A1 kit Q-1..Q-7 (in the kit): one kit (yes); zero stored as Blank (yes); sonnet/G1 (yes); browser step by injection (yes); Q4_26 clause left to records, books never read (yes); edit `docs/IMPORTER.md:15` (yes, a path the commission did not name: Tuesday confirms); Tuesday lands by head-pinned squash (yes).
- A3 kit Q-1..Q-9 (listed in its READY line): Opus C4 + G1 round 1 of 2; new branch `b2535a2/nl2-kept-link-identity`; old-form entries by the old rule; birth time as discriminator with Step L's tie count; removed-link map + confirm before the settle; settle carries `keptLinkBorn`; copy loop included; records decide RD-1073/1079/1076; live red classes rerun once.
- Q-X (for both): GitHub API stopped answering from about 11:34 (three GETs timed out at 30-40 s); main heads and `matching-refs/heads/b2535*` were NOT re-read just before writing. Default: Tuesday re-reads both mains at the stamp (the kits' REFUSE and A MOVED MAIN / HOLD 20 rules cover a move).

## Product-owner rulings or new words
None needed. A1's warning is existing text; A2's only new text is the sentence the product owner approved (C-201/C-206). Note for Tuesday: the existing warning reads "has no numeric price" also for a zero; changing it would be a new word (not done).

## UNMEASURED
Every dotnet, Vitest, Playwright, jest, verify, container and CodeQL result; base test totals; whether E1-E4 compile (not compiled); the Z3 marker premise; ext4 birth-time support and tie rate; the NexusAI worktree slots for `b2535a2-nodot`; the repo identity strings (a local `git config` read timed out); NexusAI repository variables for the demo deploy; whether `.tools/b2535*` appear before launch.

## Outside the fences (disclosure)
- Read only. Wrote: the two kits, their sidecars, this report, and scratch under `fleet/state/s370/d2535A/`. One plain-node probe in that scratch (no project file). No jest, npm, dotnet, docker, lock, Jira write, mail, board or browser.
- `gh api -X GET .../tarball/<sha>` used for MPS (as kit B2533 did); for NexusAI it answered 404, so the drafter read the finished clone `.tools/b2509c/clone` with read-only git verbs (cat-file, rev-parse, grep) instead.
- One accidental launch of the local Chrome binary with `--version` hung and was stopped (TaskStop); earlier the same call printed `Google Chrome 158.0.8127.107`. One `git grep` in the b2509c clone and two gh calls were stopped the same way after hanging.
- The card was read only by `decision_queue.sh show datasec-mps-care-packs-unpriced-1202` into scratch (13 lines, id 1 hit); no `list`.
- Last clock: Thu 3 Dec 2026 11:50:18 AEDT
