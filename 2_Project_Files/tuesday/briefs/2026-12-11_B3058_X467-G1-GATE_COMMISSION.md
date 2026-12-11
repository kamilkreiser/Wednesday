# COMMISSION B3058 (Tuesday s553, Fri 2026-12-11): G1 round 1, TWO readers, HPSM-POC X467 (layout lane A foundation, kit B3053A: HP blue tokens, HP Forma fonts, 15 px body, PageHeader and ui primitives). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3058_verify/VERDICT-X467-<A|B>.md` (create the folder). Its last line is exactly `VERDICT B3058<A|B>: GO` or `VERDICT B3058<A|B>: NO GO <one line>`. Write a first line early and keep the file current. Reply to Tuesday in under 60 words.

## Subject
- Repo datasecau/HPSM-POC. Main `3422c69befe54847bb46d155812a963bc96d3c4e`. Branch `b3053a/x467-hpsmpoc-layout-lane-a` at `a624d15ceb3c17d120e3d9bf186c12b052f6bddd`: ahead 2, behind 0, 28 files (Tuesday s553, compare GET). Re-read by GET and print the file list; compare it with the kit's owned paths as amended by the ANSWERs.
- Lane `/Volumes/Datasec_DEV/!CODING/Datasec/HPSM-POC/.tools/b3053a-x467/` (clone at `head/`). `git --no-optional-locks` read verbs only; never fetch, checkout, commit or worktree. Read `logs/`, `scratch/`, `shots/` only. No test or build runs: relay the seat's runs from STATUS and say so. GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/HPSM-POC/4_Credentials/.gh-config'`.
- Read whole: the stamped kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3053A_SEAT-X467_hpsmpoc-layout-lane-a-foundation.md`; its drafter report `.../2026-12-11_B3053A_DRAFTER-REPORT.md`; ANSWER-1 to ANSWER-4 `.../2026-12-11_B3053A_X467_ANSWER-<1..4>.md` (they amend the kit; ANSWER-3 withdrew ANSWER-2 item 2 by name); the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/HPSM-POC/1_Project_Definition/Briefs/2026-12-11_B3053A_X467_STATUS.md`; `/Volumes/Datasec_DEV/!CODING/Datasec/HPSM-POC/CLAUDE.md`. The product owner's instruction (2026-12-11 15:24:49, verbatim): "dont make anything live but 1) analyse the site structure of this very carefully 2)make our site fit this new structure 3)adopt everything you can from a style, design, positioning etc from this site to our project." His card datasec-hpsmpoc-web-plan-1211 = a ("Go on the drafter's defaults"). The choice of #0872af over #087cbe as primary is Tuesday's, on measured contrast.

## Reader A (whole lane)
1. Diff main..a624d15c against the kit and ANSWERs: any change none of them names is a finding. The fonts.ready wait line must be ABSENT (ANSWER-3); the shell-sidebar signIn scrollTo line present and non-pin (ANSWER-4).
2. Every comment and both commit messages TRUE at the head (file:line). No HP-facing claim, no seat ids, B-numbers or person names, ASCII only.
3. Relay the gates from STATUS (unit, a11y, e2e, contrast TOKEN_PAIRS 114 fails 0, the R4 proof 10/10 with and 6/10 failing without) against the kit's predictions.
4. **PR BODY draft** under `## PR BODY`: what changed, why, measured results (relayed), NOT RUN, the FINDING (signed-in Home can open part-scrolled at 390x844, SignInScreen.tsx :52/:66/:139, for a later lane), and 'not deployed'.

## Reader B (adversarial)
1. Fonts: served from our own origin only (no external host at runtime, no CDN), the font files' licence terms as recorded in the repo or `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-12-04_hp-fonts/` (cite), and that they cannot reach a non-HP project.
2. Contrast and accessibility: any text/background pair or focus ring in the changed CSS not covered by TOKEN_PAIRS; target sizes after the 15 px body (ErrorSummary.tsx:20 fix and anywhere else a link shrank).
3. Anything that changes behaviour beyond look (routes, data, auth, a test weakened: every changed expected value and every removed assertion, named).
4. The branch's check-runs by GET (CI may run only on a PR: say what you found).

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine). Never `cd`. Never type a clock (print `date`). No GitHub writes. No writes anywhere under `!CODING`. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
