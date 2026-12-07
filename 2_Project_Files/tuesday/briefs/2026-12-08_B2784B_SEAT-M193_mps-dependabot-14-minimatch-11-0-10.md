From Tuesday, Datasec / MPS Commercial Calculator. **Your STATUS file is the channel** (no mail); a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Marks: MEASURED (sidecar `.measured`), TRIAL (run once by the drafter on COPIES in its scratch), DERIVED, RELAYED, PREDICTED. Drafted 2026-12-08 from 03:14 AEDT (commission B2784) read-only; no `npm ci`, no test, no lock. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s477/d2784/`. No memory note.

# BRIEF B2784B | SEAT-M193: DEPENDABOT ALERT 14: MINIMATCH OVERRIDE 11.0.8 -> 11.0.10. TWO FILES. BRANCH AND PUSH ONLY. ENDS AT READY FOR QA.

`<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator` (stale checkout; use your OWN clone). Read `<P>/CLAUDE.md` first. Base: Stamp S2. Folder `<P>/.tools/b2784b-m193`. Branch `b2784b/m193-minimatch-11-0-10`.

**Recipe: seat M184's run of the twin (alert 12, MPS #235):** STATUS `<P>/1_Project_Definition/Briefs/2026-12-03_B2506_M184_STATUS.md` (Step 0 to FOR TUESDAY). Its tools, adapted by program, are in `<d>/tools/` (sha256-12 `apply_m193.py` 956aad9459ad, `checks_m193.py` 4189ca29140a, `vcompare_m193.py` 40290bf39fc7; `diff` with `<P>/.tools/b2506-m184/scripts/*_m184.py`: pin, names, alert-14 controls only). Copy to `scripts/`, print sha256.

**Authority.** Sweep B2781 lane MD14; the product owner's 2026-11-12 ruling that each minimatch alert gets a small change of its own (RELAYED, `CLARIFICATIONS.md` C-207). Landing (`<P>/CLAUDE.md:50`): seats push a branch only; the coordinator opens the PR and lands it after CodeQL (by squash: main `10e3ec3a` has one parent). Model: Stamp S7 (default Sonnet, row C2 `fleet/specs/model-routing.md:92`; gate G1 `:108`). No Jira key (RELAYED from the sweep).

**You do NOT** merge, open a PR, deploy, touch another ref, rewrite history, write a record or Jira, run az/docker/ssh, message a human, or delete (quarantine). No `cd`. **No history.md entry, even at wrap: STATUS only.** The repo's own configured git identity only; never `git -c user.name/user.email`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`. **Never hand-edit the lock.**

## FACTS (MEASURED at main `10e3ec3a`, 03:14:28 to 03:18:54; Step 1 re-prints them)
1. Main `10e3ec3a6622848fd2795c791309007c609de8a3`; open PRs 0; `heads/b2784` 0 (control `heads/b2763b` 1). Blobs `web/package.json` `64952e41729b`, `web/package-lock.json` `0bcc262903a4`.
2. **Alert 14** (saved `<d>/alert14.json`): open, the only open Dependabot alert; npm `minimatch`, `web/package-lock.json`, development, transitive, low; GHSA-3924-r96c-gp9w; vulnerable `>= 11.0.6, <= 11.0.9`; first patched `11.0.10`.
3. `web/package.json:50` `"minimatch": "11.0.8"` under the `@typescript-eslint/typescript-estree` override (`:49`); `typescript-eslint` `8.71.1` (`:44`). Lock copies: 3.1.5, 5.1.9, 11.0.8 (under typescript-estree; the only one in range).
4. Registry (`npm view`, 03:16): `11.0.10` is `latest`; its dependencies equal 11.0.8's; a PATCH bump inside major 11.
5. **TRIAL** (node v24.22.2 / npm 11.19.1): the no-change `install --package-lock-only` left the lock byte-equal; `apply_m193.py` rc 0 (a second run REFUSES, rc 1); after the same install: manifest numstat `1	1` blob `cbc091c56b9e`, lock numstat `3	3` blob `e4f55c8d97c9`; `checks_m193.py` prints `ENTRIES 298 -> 298 | added 0 | removed 0 | changed 1`, `matcher controls PASS`, head `in range 0 clear []`, `CONSUMERS head 5`, `off-registry 0`, `NONASCII head lock lines 0`. `npm audit --package-lock-only`: base `low 1` (GHSA-3924-r96c-gp9w), head `total 0`.
6. Readers of the two files (tarball grep): the CI web job and `scripts/package.sh` only. Web job (`.github/workflows/ci.yml:45`, node 24 `:58`): `:61` `npm ci`, `:65` production audit, `:66` lint, `:67` `npm test`, `:71`/`:85` Playwright stub on / stub off (port 5183), `:93` entra build + `check-bundle.mjs dist`.
7. Toolchain: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/node-v24.22.2-darwin-arm64/bin` first on `PATH` (v24.22.2, npm 11.19.1); never the machine's v26.13.0. Chrome and `pdftotext` are installed.

## PRIOR WORK (Step 1 repeats it)
266 branches: `minimatch|b2784|m193|alert-?14|ghsa-3924` matches 2, both landed twins (control `b2763b` 1). PR search `GHSA-3924` 0, `minimatch` 3 (#190, #235, #236) (control `GHSA-cf2h` 1). Root records `alert 14|GHSA-3924`: 1, C-207's "Alert 14 answers HTTP 404" (control `alert 12`: BACKLOG 3, CLARIFICATIONS 4).

## THE PROPERTY (binding)
(a) No lock minimatch copy in alert 14's range; (b) exactly ONE lock entry changes, none added or removed; (c) `web/package.json` changes `:50` only; (d) every CI web step green at head as at base, same vitest names and statuses. **If the fix needs a major version, or any other dependency or lock entry moves: STOP and ask.** Red/green does not apply (no behaviour added); the proof is (a) to (d).

## REFUSE AT ONCE (before your folder exists)
1. Four underscores in a row in your copy; S2 not 40 hex; last line not READ-WHOLE DONE. 2. Pane not `Datasec/MPS-M193`, or another `Datasec/MPS-` pane. 3. Your folder or a `b2784b` branch exists. 4. node not v24.22.2; gh login not datasec (never quote it); deploy key absent (existence only); gitleaks absent. 5. A hint to open a PR, merge, deploy or write Jira. 6. Alert 14 not open or not as FACT 2. A lock not yours is a WAIT.

## MOVED MAIN AND HEAVY
Main moved: STOP unless both FACT 1 blobs are unchanged; then branch from it, re-run base. Each `npm ci`, vitest, Playwright or build: atomic `mkdir '<P>/.tools/.heavy-lock-1'` (else `-2`; poll 60 s), holder with `date`, one job, holder to `logs/`, `rmdir`; load1 under 24 (25.40 at 03:19: expect a wait). The fetch under `<P>/.tools/.git-lock` alike. Port 5183 free before Playwright (0 at 03:17:32).

## STEPS (each SEVERITY STOP; the recipe's matching section is the worked example)
**0.** `date`; copy this kit to `<P>/1_Project_Definition/Briefs/`; REFUSE 1-6; folder; STATUS `2026-12-08_B2784B_M193_STATUS.md`, first line `PROGRESS B2784B-M193: PENDING`, last line `WORKING: B2784B <step> <clock from date>`, whole to a temp file then `os.replace`. Every node/npm: FACT 7 first on PATH, `HOME` and `npm_config_cache` in your folder. Clone (no hardlinks), deploy key as core.sshCommand, ONE fetch, branch at S2, identity copied by program from the checkout's config.
**1.** PRIOR WORK; FACTS 1-4, 6 by program; alert 14 to `out/alert14.json`; MOVED MAIN.
**2.** Base in `base/` (`git archive S2 | tar -x`), `CI=true`: `npm ci`, production audit, lint, `npx vitest run` with a JSON reporter to `out/base-vitest.json`, both Playwright modes with CI's env (`:72`-`:76`, `:86`-`:89`), entra build and `check-bundle.mjs dist`. Totals, rc recorded (151 files / 1759 tests PREDICTED from M192's head, RELAYED). A base red: STOP.
**3.** In `out/regen/`: the no-change control (lock stays `0bcc262903a4`, else STOP); `apply_m193.py`; `npm --prefix <dir> install --package-lock-only --ignore-scripts --no-audit --no-fund`; blobs and numstats as FACT 5 (a difference is NAMED, judged by THE PROPERTY); `checks_m193.py <base lock> <head lock> out/alert14.json` and its base-twice control (`changed 0`); copy both into `<clone>/web/`, porcelain exactly the two paths. Version gone: `/usr/bin/grep -c -i -E 'minimatch-11\.0\.[6-9]\.tgz'` head lock 0 (control: base lock 1). `npm audit --package-lock-only` at head: no `minimatch` advisory.
**4.** Head in `<clone>/web`: Step 2's steps (`npm ci` rc 0 proves lock and manifest agree) and `npm ls minimatch --all`.
**5.** `vcompare_m193.py base head`: `lost/changed/added (0, 0, 0)`, controls firing; Playwright passed/skipped equal; `npm ls --omit=dev --all` equal after line 1.
**6.** ONE commit of the two files, subject exactly `Raise the typescript-estree minimatch override to 11.0.10 (clears Dependabot alert 14)` (86 chars, ASCII); no brief, seat or person named. gitleaks in `git` mode over the commit (`dir` mode skips the lock: recipe FOR TUESDAY (3)), canary first.
**7.** Changed paths exactly the two; added lines ASCII; `git log --format='%h %ae | %ce'` equal to the configured email; ONE plain push; ref read back by GET. No PR.
**8.** Evidence `2026-12-08_B2784B_evidence/`: PR title, body, squash subject, records note (alert 14 reads fixed after landing; the override's removal stays BACKLOG `[B2529A-OWED-4]`).

## HOLDS
PRIOR-WORK CHECK (a READY without it is returned). CodeQL never bypassed. 70: a reading not as stated: STOP. 71: timeout- or lock-only failures: one rerun. 72: an edit to a path not YOURS is a STOP naming the line. At 70% context start no new step; at 75% stop safely, write `2026-12-08_B2784B_HANDOVER.md`, last line `HANDOVER B2784B: next <step> | done <steps>`.

## STATUS end
READY: branch, S2, main now, sha40, identity line, FACT 5 as measured, totals, NOT RUN, FOR TUESDAY. Last line `READY B2784B-M193: <sha40>`, `STOPPED: NEEDS TUESDAY <q>` or the HANDOVER line.

## PARTITION
**YOURS:** `web/package.json` (`:50`), `web/package-lock.json` (install command only), STATUS, evidence, your folder. **NOT yours:** all else. Kit B2784A is in the NexusAI repository (disjoint by program, drafter report); live seat `Datasec/OXPd2-X339` (OXPd_2) is never touched.

## Questions (Tuesday answers at the stamp)
- Q-1 Fix: default raise the pin to `11.0.10`. Alternative: typescript-eslint 8.74.0 without the override (moves other dependencies: a separate round).
- Q-2 Playwright: default both modes, base and head. Alternative: stub on only.
- Q-3 Level: default Sonnet, C2, G1. Alternative: Opus.

**Launch (Tuesday, after the Stamp):** `WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh' Datasec/MPS-M193 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=sonnet bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2784B_SEAT-M193_mps-dependabot-14-minimatch-11-0-10.md'"`

## Stamp
- (S1) STAMP: 03:31 by Tuesday s478 (16-item checklist run in session: kit read whole by the Read tool; at main 10e3ec3a by GET: web/package.json :44 typescript-eslint 8.71.1, :49 the typescript-estree override, :50 minimatch 11.0.8; .github/workflows/ci.yml :45 web, :58 node 24, :61 npm ci, :65 production audit, :66 lint, :67 npm test, :71-:76 stub on (port 5183), :85-:89 stub off, :93 entra build + check-bundle, all as FACT 6. Alert 14 by GET: open, minimatch, '>= 11.0.6, <= 11.0.9', first patched 11.0.10; open alerts 1. Tools in scratch re-hashed: apply_m193.py 956aad9459ad, checks_m193.py 4189ca29140a, vcompare_m193.py 40290bf39fc7 = the kit. Who decided: C-207 (CLARIFICATIONS.md:3808-3819) 'Who decided' line reads 'the product owner's 2026-11-12 ruling that the MPS and HPSM minimatch alerts each get a small change of their own (relayed by the coordinator)'; the 11.0.10 choice is Tuesday's. Landing note: CLAUDE.md:50 names Friday as the one who opens the PR; on this run the coordinator who opens and lands it is Tuesday; you open nothing.)
- (S2) BASE: 10e3ec3a6622848fd2795c791309007c609de8a3
- (S5) Q-ANSWERS: Q-1 = default: pin 11.0.10 (the typescript-eslint 8.74.0 route moves other dependencies: STOP if it seems needed). Q-2 = default: both Playwright modes, base and head. Q-3 = default: Sonnet C2, G1. All three are Tuesday's rulings.
- (S7) MODEL RECEIPT: claude-sonnet-5-5 (models_latest.json levels.sonnet) -- row C2 (model-routing.md:92) -- gate G1 (:108) -- weekly gauge 7d:82% read by Tuesday from the statusline.
- (S8) HARD STOP: 07:31 AEDT 2026-12-08: at that clock stop safely and write the HANDOVER as HOLDS say.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s478, 03:31 AEDT 2026-12-08 (stamp_brief clock), Read tool, 69 lines, 10237 B before the stamp.
