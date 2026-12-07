STARTABLE: kit A (R436 records) YES | kit B (M192 names half) YES, after Q-1 to Q-4 are answered at the stamp (defaults given)

# B2763 DRAFTER REPORT (two MPS kits), drafted 2026-12-07 20:39:19 to 20:51:05 AEDT (`date`)

## BLUF
- **Kit A** `2026-12-07_B2763A_SEAT-R436_mps-records-scaleplus-ruling-pr243.md` (10108 bytes; sidecar 20 of 20 measured, `stamp_check` rc 0). It makes ONE commit in the MPS root records repo, `records/b2763a`, landed ff-only. The commit adds **C-220** (the product owner's ScalePlus ruling, quoted), **C-221** (the landing of MPS #243 with its review), one BACKLOG row `[B2763A-OWED-1]` (review findings F1 to F3 together) and one history entry. **C-number pattern:** the tool takes the next two free numbers. At drafting that is C-220 for the ruling and C-221 for the landing (C-219 is the last heading). If another pass writes first, the tool prints `NOTE numbers moved` and the seat's READY line names the real pair. The card can be marked delivered to `1_Project_Definition/CLARIFICATIONS.md C-<CA>`. No Jira: MPSCALC-442 stays open for the names half (C-79 needs every clause met).
- **Kit B** `2026-12-07_B2763B_SEAT-M192_mps-442-names-scaleplus.md` (10531 bytes, about 0.5 KB over the 10 KB target; sidecar 9 of 9, rc 0). It covers the names half of MPSCALC-442: `ScalePlus` goes into the contract's applied tier enums, cost by tier gains a `scalePlus` member, inventory and option availability read the source's tiers, and the screens show "Scale Plus". The seat pushes a branch only and stops at READY FOR QA. **Key finding:** the engine enum `Tier` already has `ScalePlus` (`Records.cs:27`), and the API DTOs serialise it by member name. So the wire value already exists; only the contract, the three reads and the display lack it.
- **Main moved since the M191 kit:** `7d2b54da044aaf37576f41ce439357f546930bde` (MPS #243, one parent 4494f2d9). PR 243 was merged at 2026-12-07T08:34:55Z, which is 19:34:55 AEDT. Main had not moved again at 20:39:38.

## FACTS RE-MEASURED (instrument; scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s469/d2763/`)
- `gh api -X GET` (MPS GH_CONFIG_DIR) at 20:39:
  - main as above. `git ls-remote` over ssh failed ("Repository not found"): the drafter has no deploy key, so GET is the instrument.
  - pulls/243: closed, merged, 1 commit, 2 files, +147 -0.
  - The squash and head `6ef17168` share tree `57057082`. Check-runs: head 9 of 9 success, squash 8 of 8 success.
  - Open code-scanning alerts on main: 0. Open PRs: 0.
  - `heads/b2763b`: 0 (control `heads/b2753c`: 1).
  - Issue search `ScalePlus`: 1 hit, PR 243.
- Card read by `decision_queue.sh show datasec-mps-442-wire-name-scaleplus-1207` into `card_442.txt`: status ruled, choice a.
  - Option a detail, verbatim: "The API sends ScalePlus for the new top tier; Scale keeps its value. The screens show Scale Plus."
  - **ruled_ts 2026-12-07T18:48:45.902640+11:00.** The commission says 18:48:27 (the live board), which differs by 18 s. The texts therefore say "18:48 AEDT" (Q-A1).
- Gate verdict `VERDICT-M191.md`: 125 lines, sha256 `bb0d90d4f993...`, GO WITH FINDINGS. F1 to F3 are LOW (governed start and adoption have no cell; the operator words do not name the cause; unknown-enum and disagreeing-sources cases have no cell). F4 is INFO.
- Root records repo at 20:41 and again at 20:50: HEAD = main = `621c8f4`, clean, no locks, no `records/b2763a`. In CLARIFICATIONS, `### C-219` reads 1 and `C-22x` reads 0. `MPS #243`, `7d2b54da`, `ScalePlus` and `B2763A` read 0 in all three files (control `MPSCALC-442` fires in each).
- Names census at the main tarball (sha256 `861d775984768838`): `pointers_b.tsv` gave 33 rows, `evid_b.py` read `ROWS 33 PASS 33 DIFF 0`. The planted control fires (DIFF 1). The first run caught my own off-by-one (E31, line 20 should be 21); I fixed it from `grep -n`.
- `ScalePlus` per directory: `src/MpsCalc.Api` 0, `docs/api` 0, `web/src` 0. Control `src/MpsCalc.Engine`: 17.
- Web lines that switch on a tier name: 0 (control: 371 `case '`/`=== '` lines).

## D-DECISIONS (the drafter's)
- D1: Kit A uses the short R435 shape (tool plus frozen texts, sha-pinned) instead of B2727B's 69 KB inline form, to fit the 6 to 10 KB lesson. It keeps B2727B's MPS mechanics: one root commit on a worktree branch, ff-only under `.tools/.git-lock`, the identity check, and the scanner `.tools/b2529a/scan.py` (sha `d21a053d...`).
- D2: Kit A writes CLARIFICATIONS, BACKLOG and history only, as the commission lists; it does not touch JIRA.md.
- D3: Kit B's mutants and cells are PREDICTED red or green. The seat proves them.

## Q-QUESTIONS FOR TUESDAY (defaults)
- Kit A:
  - Q-A1: the ruling clock is written as 18:48 (card 18:48:45, commission 18:48:27). Default: as frozen.
  - Q-A2: the verdict is cited by its sha256 prefix, not by its path, because the project scanner refuses `tuesday` and B-numbers. Default: as frozen.
  - Q-A3: one BACKLOG row for F1 to F3. Default: one row.
  - Q-A4: no Jira line; 442 stays open. Default: yes.
  - Q-A5: Opus, like R432 and R435. Default: Opus.
- Kit B:
  - Q-1: keep the PR 243 refusal; the cells use `FixedActiveSources`. Default: keep. Lifting it needs a card.
  - Q-2: the tier override input stays Auto, Core, Growth, Scale (MPSCALC-258 overlaps). Default: stays.
  - Q-3: `openapi.json:1271` `tierIgnoringOverrides` stays a plain string. Default: stays.
  - Q-4: Sonnet, row C2 (`model-routing.md:92`), gate G1 (`:108`). Default: as stated.

## LOCKS AND DISJOINTNESS
- Kit A takes no build lock. Its seat-held `.tools/.git-lock` wraps only the worktree add, commit and ff merge.
- Kit B takes `.tools/.heavy-lock-1` or `-2` for builds and tests, and `.tools/.git-lock` for its one fetch. That git lock is the one shared lock: either seat may WAIT on the other, never a STOP.
- `disjoint.py`, reading each kit's own lines: kit A has 7 paths and kit B has 14. Overlap: [].
  - Control: kit B plus `BACKLOG.md` fires `['BACKLOG.md']`. Kit B plus `.tools/b2763a-r436/x` fires.
  - The parse over-includes `JIRA.md` on side A (named only as not touched) and reads kit B's "its `.test.tsx`" as `web/.test.tsx`. Both are harmless to the result.
- The two kits also sit in different git repos: kit A in the root records repo, kit B in the code clone.
- Ports: none.
- MPS panes at 20:51: 0.

## NEVER RUN / UNMEASURED
- Kit A's git writes: worktree, commit and ff-merge. The build ran only on copies of the three files, in scratch repo `dry/root`. There, numstat read 19 for CLARIFICATIONS, 6 for BACKLOG and 6 for history, removed 0, and the tool selftest read 12 of 12.
- Jira was not read; the commission bars `4_Credentials`. MPSCALC-442's state and comments are UNMEASURED by me.
- Kit B: no dotnet, no npm, no compile. The kit says the seat compiles each new file and each mutant first.
- Whether the contract test helper validates enums: DERIVED from `Contract.cs:10`.
- The node version differs: CI uses 24 and the machine has v26.13.0, with no drive-local node.

## OUTSIDE THE FENCES
I wrote the two kits, their sidecars and this report, and the files under `fleet/state/s469/d2763/` (tool, texts, scanner copy, pointer tables, tarball, dry-run repo). I made no project write and no GitHub write. I ran no `decision_queue.sh list`. I touched no OXPd files and nothing under `d2762/`.
