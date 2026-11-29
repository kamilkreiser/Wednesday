STARTABLE: YES (with Q1 and Q2 stamped at their defaults; the kit needs its Stamp slots filled and a port block in S7)

# B2311 DRAFTER REPORT: kit SEAT-M179, MPS Home e2e page-head alignment (the `flow-end` red on main's own spec)

Kit: `tuesday/briefs/2026-11-30_B2311_SEAT-M179_mps-home-e2e-align-keyword.md` (218 lines, 10 stamp slots of four underscores) and its sidecar `.measured` (99 claims, 99 recorded; `stamp_check.py <kit>` rc 0; 52 lines carry a specific measurement, 47 are the by-design "a command the seat writes or runs" line). Scratch: `fleet/state/s347/d2311/` (tarball of main, `work`, `work2`, five mutant trees `mut-m1..m5`, two geometry-only trees `mutg-m1`, `mutg-m2`, every log, the three kit scripts in `kitscripts/`, the two image release notes, the green-main job log, `build_kit.py`). Reads and runs from 10:12 to 10:24 AEDT on Mon 30 Nov 2026 (`date`).

## BLUF
- **Cause (MEASURED on a local Chrome, DERIVED for the hosted one).** The page is right and the spec is brittle. `web/e2e/b46-home.spec.ts:79` asserts the computed `align-items` equals the string `flex-end`. Chrome 158 computes a specified `flex-end` as `flow-end` (and `flex-start` as `flow-start`; `end`, `self-end`, `center`, `stretch`, `baseline` print as written; geometry is identical for `flex-end`, `end`, `self-end`, `flow-end`). I ran the unedited spec at main c295071b in this machine's Chrome 158.0.8127.38: all six rows red with the hosted text (`Expected "flex-end"`, `Received "flow-end"`). **So main itself is red today, not just PR 231's branch; the suspicion is confirmed.**
- **Why the hosted job turned red.** The web job uses the runner's own Chrome (`channel: 'chrome'`, `ci.yml:68` "no browser download", `runs-on: ubuntu-latest`). The logs print two runner image versions (`ubuntu-26.04` 20261116.202.1 green on 2026-11-25; 20261122.9.1 red on 2026-11-29). The image release note for 20261122.9 lists Google Chrome 157.0.8103.78 -> 158.0.8127.36. So the browser major moved 157 -> 158 between the green and red runs. The logs print no browser version, so "the hosted run used 158.0.8127.36" is DERIVED (image version plus release note), not read from the job. A Chrome 157 printing `flex-end` is the green hosted run's evidence only, not a run.
- **Fix chosen: (b), the spec asserts the layout.** One file, 8 lines added, 1 removed: the keyword in either spelling (`/^(flex|flow)-end$/`) plus, at 1440 only, the title block's and the buttons' bottom edges within 0.5 px (MEASURED 133.59375 and 133.59375; heights 47.6 and 31, so the check can discriminate). Not weakened: five planted wrong layouts (flex-start, center, stretch, baseline, end) each make all six rows red on the keyword line; with the keyword line removed, geometry alone fails flex-start and center on the three 1440 rows (16.59375 px and 8.296875 px). Stretch is caught only by the keyword (equal bottoms); `end` (equal layout) is refused by design (Q2).
- **Results (MEASURED, Chrome 158.0.8127.38, node 26.13 / Playwright 1.63.0).** Main: six rows red. After the edit: six rows green. The whole stub-mode run after the edit (278 tests): `17 skipped`, `261 passed`, 0 failed, the same figures as the last green hosted main (261/17). `eslint .` rc 0 on the edited copy.
- (a) a CSS change and (c) a browser pin were not built: (a) edits a product rule shared by every page head to suit a test; (c) needs a CI download or image pin the file says it avoids.

## Facts re-measured
- Main c295071b550133ef836710e7fc1865f6ea0c006b (gh api -X GET, 10:19 AEDT); `matching-refs/heads/b2311` 0 rows (control `b2106` 1); open PRs 1 (PR 231's head, touching none of the spec).
- The spec's blob at main `8afa3b74...` equals the `contents` sha at the base; after the edit `f4161823...`.
- Hosted: red job (run 46320642818): `17 skipped`, `255 passed`, six failures; last green main job (139581871307): `17 skipped`, `261 passed`. Both logs read from the job log by `gh api -X GET --allow-escape-sequences` (read-only).
- Only one `align-items` and one `flex-end` assertion exists anywhere in `web/e2e/`; no other spec reads a browser-serialised keyword.

## Model
Builder: `claude-sonnet-5-5` (`0_Brain/dashboard/data/models_latest.json:23`), launched with `BRIEF_SEAT_LEVEL=sonnet`. Row **C2** of `fleet/specs/model-routing.md:92` (a build that has to run the local predicate and a browser, not decision-shaped, not auth, not destroying); the lane is one spec file, so no lighter row (C1 is "raise a held PASS as a PR") fits better. Gate after: **G2** (`model-routing.md:109`, tests-only), a Sonnet gate on the one file. The project's own `CLAUDE.md` names no model (`/usr/bin/grep -c -i -E 'opus|sonnet|model'` prints 0; no positive control run), so the routing table decides.

## Q-questions (STOP-class first)
- **Q1 (STOP-CLASS: which fix).** Default (b) as built. Alternatives (a) css `align-items: end`, (c) pin Chrome in CI.
- **Q2 (STOP-CLASS: how strict the keyword).** Default exactly `flex-end` or `flow-end`; `end`/`self-end` stay red. Alternative a looser regex; the geometry still guards.
- **Q3 (who lands).** Default: the seat pushes by sha; Tuesday opens the PR, reads the hosted web job green, lands. PR 231 waits for main to carry this, then Tuesday updates or re-runs it (not the seat's).
- Q4 level (sonnet, C2, G2 gate). Q5 no geometry at 390 (two children on two lines). Q6 no CI change; an owed line proposes a step that prints the runner's Chrome version.

## UNMEASURED
- That the hosted job turns green: needs a pull request run of the branch (Tuesday's). The hosted Chrome version (read from the release note, not from the job). That Chrome 157 prints `flex-end` (evidence is the green hosted run). Whether hosted 158.0.8127.36 and the local 158.0.8127.38 print alike (same major, assumed). Node 24.22.2 (the seat's) versus 26.13 (mine): no dependence expected. The api-off step, `vitest`, the audit and the production build were not run by me (the edit touches none of them). Linux versus macOS rendering: the geometry check is relative (two edges of one flex line), not a pixel value.
- The kit's `gitleaks` step and the seat's heavy-lock handling are copied in form from the newest MPS kit and not run here.

## Outside-the-fences disclosure
- Writes: the kit, its sidecar, this report, and the scratch folder `fleet/state/s347/d2311/`. Runs: on scratch copies only (`npm ci --prefer-offline` from the cache; Playwright with the machine's Chrome; Vite servers on loopback ports 5193 to 5207, all stopped by the runs ending). Two probe specs were created in scratch copies and moved out (`zz-probe*.spec.ts.txt`), nothing deleted. No project folder written; `!CODING` was only read (the identity and the CLAUDE.md count).
- GitHub: `gh api -X GET` only (main, refs, pulls, runs, jobs, a job log, two release notes, a contents sha, a tarball). No re-run, PR, push, comment, Jira, Azure, hosted URL, mail or board post.
- Hooks: five Bash calls were refused or warned (a `cd`, an unquoted `=` word, advisory grep warnings) and re-issued.

READ-WHOLE-BY-TUESDAY: ____
