# B3107 drafter report: HPSM-POC layout lane A, Minors follow-up kit B3107A (seat X488)

Drafter B3107 for Tuesday, Sat 2026-12-12. First `date` 00:41:07 AEDT, last 00:47:12 AEDT. I built, compiled and ran nothing in the repo. I wrote nothing under `!CODING`, pushed nothing, opened no PR, touched no Azure or hosted host and sent no message. My reads of the X467 clone were `git --no-optional-locks` show/grep/rev-parse only; its `status --porcelain` printed 0 lines afterwards.

## BLUF
- **Kit:** `2026-12-12_B3107A_SEAT-X488_hpsmpoc-layout-lane-a-minors.md` (17,114 B, ASCII only). Six Stamp slots are left `____`, and the last line is `READ-WHOLE-BY-TUESDAY: ____`.
- **Sidecar:** `.measured` holds 15 claims, all 15 filled. `stamp_check.py` gives rc 0 in launch mode. With `STAMP_CHECK_REPO` set to the X467 clone (at HEAD0, not BASE) it also gives rc 0. The read list is 94,876 B against a 153,600 B cap.
- **The work:** one commit on top of `a624d15c` on `b3053a/x467-hpsmpoc-layout-lane-a`, which is a fast-forward push with no force. Its OWNED set is exactly six files. Before and after screenshots are re-taken with X467's harness, copied unchanged. The seat ends at READY.
- **Seven Minors go in the commit (M1-M7). Four are confirmed and need no code.** Details below.
- **Merging to main does not deploy.** See the merge section.

## Minors, confirmed at source (`git show a624d15c:<path>`)
| # | Reader | file:line | Confirmed text | In the kit |
|---|---|---|---|---|
| M1 | A | `web/src/styles/brand.css:24-25` | "the Kam-supplied HP font files ... supersedes AD-06's system-stack-only rule, Q1" | New wording, no person name, drop Q1 |
| M2 | A | `web/src/styles/fonts.ts:2` | "the Kam-supplied HP fonts" | New wording |
| M3 | A (stale) | `brand.css:2-4` | "Branding is UNDECIDED ... a neutral, professional placeholder theme" | Reworded; keeps the QA-027 pointer (QA-027 is still OPEN at `00_MASTER_QA.md:107`) |
| M4 | A (stale) | `DesignSystemScreen.tsx:57` | lede "Neutral, professional placeholder theme." | Reworded; the tag "Branding undecided" at :56 stays (Q2) |
| M5 | A (stale) | `web/src/components/shell/Sidebar.tsx:78` | "blue against that teal rule is 1.23:1" | Comment only. It becomes "#067cbb against #087cbe, 1.01:1", which I measured (Q1) |
| M6 | B-2 | `PageHeader.test.tsx:69` | `not.toContain("text-[11px]")` | A guard over every arbitrary size class (px or rem must be at least 12; other forms fail). The `it` title is unchanged |
| M7 | B-3 | `src/design/contrast.ts` (after :185) | `--ds-accent` on `--ds-primary-subtle` is not a row | Adds one non-text row, 4.119 against a 3.0 floor. The stripe is used at 7 sites (listed in the kit) |

**Confirmed, no code:**
- `DesignSystemScreen.tsx:39` "15 body" matches `tokens.css:93`. Reader A accepts it.
- `layout.tsx:6` dropped its pointer, but brand.css:3 keeps it.
- B-1, the HP font licence, is a RECORD (see below).
- B-4, target size, is MEASURED by a seat-local axe `target-size` sweep over the AFTER routes. It is not a gate; any hit goes to records (Q3).

**Dropped:** none of the commission's Minors. The "stale comments" item covers M3, M4 and M5. A word-boundary `teal|0f766e` grep over `web/` finds only `Sidebar.tsx:78`.

## Predictions (none of these were run)
- **Unit tests by id vs HEAD0:** lost 0, added 1 (the M7 row's `it.each` id), changed 0. That takes the count from 4369 to 4370.
  - `restyle.contrast.test.ts` keeps its ids: its USES list (lines 17-31) has no `--ds-accent` row. Last lane, that file is where an unpredicted rename came from (ANSWER-1).
- **CONTRAST_REPORT:** 116 PASS, 0 FAIL.
- **Mutants:**
  - MU1 adds `text-[10px]`. MU2 adds `text-[0.6875rem]`. Under the new guard each gives exactly 1 red id. Under HEAD0's guard each gives 0, which is the blind spot M6 closes.
  - MU3 swaps `text-xs` for `text-[11px]`: 1 red under both guards (the control).
  - MU4 sets `--brand-accent: #4a96d4`. I measured it at 3.18 on white, so row :75 holds, and 2.89 on the tint, so it fails. Prediction: exactly the M7 id is red over the four unit files that read brand.css. With the row removed, 0 red.

## What a merge to HPSM-POC main triggers (read by `gh api -X GET` at 00:43:26)
- **Triggers:** `ci.yml:14-18` runs on `push` to main, on `pull_request` and on `workflow_dispatch`.
- **CI header (:1-3):** "Build + test only. No deploy job, no cloud credentials".
- **What CI keeps:** on main only, CI keeps `deploy-api-<sha>` and `deploy-web-<sha>` for 7 days (:136-141, :568-573). CodeQL (dynamic setup) also runs.
- **No automatic deploy.** Deploying is a manual runbook step: `infra/README.md:140`, "Deploy only through `scripts/deploy-from-ci.sh`".
- **Consequence:** a merge produces a deployable package that contains the HP font files. The next manual deploy to the hosted UAT would serve them publicly.
- **So the merge is safe as CI, but it is the licence gate.** I recommend that Kam's merge card names that hold.
- **Branch push:** pushing this branch triggers nothing.

## Re-measured facts
- **main:** `3422c69befe54847bb46d155812a963bc96d3c4e`. Its 30 check-runs are 29 success and 1 skipped.
- **Branch:** listed over all pages (355 branches; line 354 is `b3053a/x467-hpsmpoc-layout-lane-a`), ref `a624d15c...`.
- **compare main...a624d15c:** ahead 2, behind 0, 28 files.
- **Refs and PRs:** open PRs 0; PRs with this head 0; `matching-refs/heads/b3107a` 0.
- **Blob prefixes at HEAD0:** nine are written into REFUSE AT ONCE. brand.css matches the contents API sha (`fef8a71ceb`, the control).
- **Harness sha256 prefixes:**
  - shots.config.ts `9a0e5e5806f51487`
  - shots.spec.ts `b9871a799ed329a9`
  - routes.mjs `ecd43c55085f2458`
  - env.sh `97e34a1bbead8fbb`
  - byid_vitest.py `04e48c0c28dc9dae`
- **Ports:** 9950-9954 were free (`lsof`) at 00:43:55 and appear in no HPSM-POC `env.sh`. I proposed them for S3, but did not stamp them.

## FOR RECORDS (Tuesday routes; I ruled nothing)
1. **HP font licence (B-1).** The name table says "Licensed by TypeNetwork to HP". No terms are recorded anywhere. Before any merge, two records are owed: a CLARIFICATIONS entry superseding AD-06, and a deploy-runbook line saying "do not deploy main to the hosted UAT until the HP font licence is confirmed". Git history keeps the files even if they are removed later. This item is in the kit's LIMITS.
2. **HP style guide.** It is still not on disk, so the weights stay provisional.
3. **Target-size hits** from the Step 5 sweep, if any, go to lane B/E.

## New findings (reported, not ruled)
- **N1. Vitest id separator.** `byid_vitest.py:7` keys ids as `<file> > <fullName>`, and vitest's `fullName` joins describe and test with a SPACE (read in X467's `unit-c2f.json`). I wrote the kit's ids in that exact form. A kit that writes `describe > it` would not string-match.
- **N2. STAMP mode used the wrong tree.** I ran the read-list stamp check against the X467 clone at HEAD0, not a BASE checkout. Only `web/AGENTS.md` (678 B) resolved there. Tuesday's stamp should use BASE or HEAD0, whichever it means; the kit's BASE for its own work is HEAD0.
- **N3. Q5 trade-off.** If main moves before the seat runs, the kit STOPs rather than rebasing (Q5 a). A rebase would rewrite X467's pushed branch, which reader-verified sha a624d15c identifies.

## Questions with defaults (in the kit)
- **Q1:** fix the Sidebar.tsx:78 comment here, comment lines only. Default: (a) yes.
- **Q2:** the "Branding undecided" tag. Default: (a) keep it, because QA-027 is OPEN.
- **Q3:** the target-size sweep. Default: (a) run it seat-local, measure only.
- **Q4:** the screens PDF. Default: (a) Tuesday renders it from the PNGs.
- **Q5:** if main has moved. Default: (a) STOP q, no rebase.
- **Q6:** an unpredicted red. Default: (a) STOP q.

## Outputs
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3107A_SEAT-X488_hpsmpoc-layout-lane-a-minors.md`
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3107A_SEAT-X488_hpsmpoc-layout-lane-a-minors.md.measured`
- this report

DRAFT B3107: DONE
