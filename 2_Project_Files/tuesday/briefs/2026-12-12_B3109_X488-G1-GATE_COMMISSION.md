# COMMISSION B3109 (Tuesday s567, Sat 2026-12-12): G1 round 1, TWO readers, HPSM-POC X488 (kit B3107A: the X467 layout lane A Minors as one follow-up commit + fresh screens). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3109_verify/VERDICT-X488-<A|B>.md` (create the folder). Its last line is exactly `VERDICT B3109<A|B>: GO` or `VERDICT B3109<A|B>: NO GO <one line>`. Write a first line early and keep the file current. Reply to Tuesday in under 60 words.

## Subject
- Repo datasecau/HPSM-POC. Main `3422c69befe54847bb46d155812a963bc96d3c4e`. Branch `b3053a/x467-hpsmpoc-layout-lane-a` at `a8839552b84fa4fa90bffe25af61d9b08d6302b1`: ahead 3, behind 0, 29 files (Tuesday s567, compare GET at about 01:08). Its parent commits a624d15c (X467) were gated GO x2 by B3058 (verdicts in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3058_verify/`). THIS gate covers the NEW commit a624d15c..a8839552 and whether it closes the B3058 Minors it claims to; read the B3058 verdicts for those Minors.
- Lane `/Volumes/Datasec_DEV/!CODING/Datasec/HPSM-POC/.tools/b3107a-x488/` (clone at `head/`). `git --no-optional-locks` read verbs only; never fetch, checkout, commit or worktree. Read `logs/`, `scratch/`, `shots/` only. No test or build runs: relay the seat's runs from STATUS and say so. GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/HPSM-POC/4_Credentials/.gh-config'` (pass by path; never open files there).
- Read whole: the stamped kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3107A_SEAT-X488_hpsmpoc-layout-lane-a-minors.md`; the drafter report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3107_DRAFTER-REPORT.md` if present; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/HPSM-POC/1_Project_Definition/Briefs/2026-12-12_B3107A_X488_STATUS.md` (127 lines). Evidence folder `.../Briefs/2026-12-12_B3107A_X488_evidence/` (63 MB: sample, do not read every PNG).

## Reader A (whole commit)
1. Diff a624d15c..a8839552 against the kit: any change the kit does not name is a finding. Each B3058 Minor the kit routes here: closed or not, with file:line.
2. Every comment and the commit message TRUE at the head (file:line). No HP-facing claim, no seat ids, B-numbers or person names in lines this commit adds, ASCII only.
3. Relay the gates from STATUS (lint, typecheck, unit by id, contrast, build, e2e, mutants, AFTER shots count, target-size sweep) against the kit's predictions; say which you relayed and which you checked in the lane's logs.
4. **PR BODY draft** under `## PR BODY` for the whole branch (all three commits): what changed, why, measured results (relayed), NOT RUN, LIMITS (the HP Forma licence terms recorded nowhere, the HP style-guide weights provisional), 'not deployed', and that a merge to main runs CI only (cite `.github/workflows/ci.yml` lines you read).

## Reader B (adversarial)
1. Fonts: still served from our own origin only; the licence position as recorded in `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-12-04_hp-fonts/` (cite) and in the repo; whether anything in this commit widens where the font files can reach.
2. Contrast and accessibility: any new text/background pair or focus ring not covered by the contrast report; the target-size sweep's own limits (opened menus, drawers, dialogs not swept): name one changed control that falls in that gap, if any.
3. Anything that changes behaviour beyond look (routes, data, auth, a test weakened: every changed expected value and every removed assertion, named).
4. The mutant table: does each mutant red the cell it is named for, and could any cell pass with the product's fix reverted? The branch's check-runs by GET (CI may run only on a PR: say what you found).

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine). Never `cd` (a hook refuses it; absolute paths). The Bash tool is zsh: quote separators, use /usr/bin/grep -i with a positive control for any zero. Never type a clock (print `date`). No GitHub writes. No writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
