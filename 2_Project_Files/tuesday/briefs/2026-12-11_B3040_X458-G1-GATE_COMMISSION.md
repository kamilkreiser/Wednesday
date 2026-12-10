# COMMISSION B3040 (Tuesday s545, Fri 2026-12-11): G1 round 1, TWO readers, OXPd_2 X458 (Lane F: BACKLOG 498, the release guard reads one file's ZIP members up to 64 MiB in all; BACKLOG 130's wording point). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3040_verify/VERDICT-X458-<A|B>.md` (create the folder), last line exactly `VERDICT B3040<A|B>: GO` or `VERDICT B3040<A|B>: NO GO <one line>`. Write a first line early and keep the file current. Reply to Tuesday under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `bb19c12c819a55b1ef045375f0ac84c43f59e1eb`. Branch `b3035d/x458-oxpd-release-guard-zip-budget` at `991c881b4c69a47cd900e5cb83b19044498c8b4d` (one commit, ahead 1 behind 0; files `.github/workflows/ci.yml`, `build/release_guard.py`, `build/tests/test_release_guard.py`), read by Tuesday by gh GET compare. Re-read both by GET and print them.
- Clone (read only; `git --no-optional-locks` read verbs only, never fetch/checkout/commit/worktree): under `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3035d-x458/` (print its HEAD, expect 991c881b). Its `logs/` are read only. You MAY copy the three files at both commits into your OWN scratchpad and run `python3 -I -m unittest discover -s build/tests -v` there on a scratch copy of the whole `build/` tree (python only; no dotnet). GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Kit (read whole, it is stamped): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3035D_SEAT-X458_oxpd-release-guard-zip-budget.md`; drafter report `.../2026-12-11_B3035D_DRAFTER-REPORT.md`; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3035D_X458_STATUS.md` (whole); BACKLOG items 498 and 130 in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (whole); `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`.

## Reader A (whole lane)
1. The diff `bb19c12c..991c881b` against the kit's Rules 1-3 and frozen texts L1-L6, T1-T5, C, M1-M6. Any change the kit did not name is a finding.
2. Every changed comment and Limits sentence is TRUE at 991c881b (cite file:line), including 130's "65536 bytes" and the "about 18 minutes" (arithmetic, say so).
3. The two ZipReadBudget cells call the product, go red without what they pin (mutants in STATUS, relayed; re-run one yourself on a scratch copy if you can), and their expected lines are right.
4. BACKLOG 498 met or open, quoting its words; 130's wording point met, its other points still open.
5. **PR body draft** under `## PR BODY` (what changed, cells, mutants as measured by the seat (relayed), hosted numbers from STATUS (relayed), NOT RUN, records line). No seat ids, B-numbers or person names; ASCII only; no code fences.

## Reader B (adversarial, a security surface)
1. Can a crafted artefact still cost unbounded time or memory? Consider: members whose declared file_size understates the stream (zipfile truncation), ZIP64, many members of size just under the budget, deep nesting, a ZIP inside a non-ZIP container, many ZIP files on disk (per-file reset at the caller), a member exactly at the budget (off-by-one in `>`), and whether `zip_read` is reset per file on disk and never per member or per depth.
2. Does a skipped member (G3) ever let a forbidden certificate or key through as CLEAN? The guard must FAIL (G3) on a skipped member, never pass silently.
3. Thread or re-entrancy: is `zip_read` instance state used safely (one guard, sequential)?
4. Hosted: check-runs on 991c881b by GET and STATUS's hosted line (total 6285, unit/floor 168, rules 1217, skipped 4/21, guards 48/49). Any seat id, B-number, person name or non-ASCII in the commit message or files.

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); no GitHub writes; no writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
