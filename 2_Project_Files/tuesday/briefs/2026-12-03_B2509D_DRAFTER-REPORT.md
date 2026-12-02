STARTABLE: YES

# B2509D drafter report: lane CD1 minimatch, seat C117, Datasec Security Composer (Dependabot alert 29)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2509D_SEAT-C117_composer-minimatch-alert29.md` (320 lines by `wc -l`). Sidecar: the same path plus `.measured` (147 claims, 147 measured; `stamp_check.py <kit>` exit 0). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s366/d2509D/`. Clocks by `date`: first 05:21:26 AEDT, last read 05:41:18 AEDT, 2026-12-03.

## BLUF
- Alert 29 is real and open at main `58ccf134` (GHSA-cf2h-pxjq-68xw, high, development, `>= 11.0.0, <= 11.0.6`, patched 11.0.7). The lock holds **three** minimatch 11.0.1 copies, not two: `:238` (`@eslint/config-array`), `:1692` (typescript-estree) and `:2322` (`eslint`). The sweep named only the first two. They are pinned by Composer #127's root `overrides` block (`package.json:41`, two entries).
- **The M184 mirror (moving the pins) does not work here, and the kit does not use it (D-1, Q-1).** With both pins moved to 11.0.8, npm 11.19.1 writes a lock that leaves the typescript-estree copy at 11.0.1. `npm ls` then reports `ELSPROBLEMS` / `invalid: "11.0.8"`, and the alert matcher still reads VULN. The same happens with a second pass, `npm update minimatch`, `npm dedupe`, a full `npm install`, npm 11.21.3, a `^11.0.8` pin, an 11.0.10 pin, and moving the pins one at a time. Every pin-move shape would need a hand edit of the lock, which is forbidden.
- **The kit's shape (B):** remove the whole `overrides` block (8 lines; the manifest becomes byte-equal to its pre-#127 blob `7e6304c1`), then run `npm update eslint typescript-eslint --package-lock-only`. The lock changes 18 entries, all dev-only: eslint 10.16.0, config-array 0.23.7, eleven typescript-eslint packages at 8.74.0, and ignore 7.0.17. The three nested copies become one hoisted minimatch 11.0.10. The result is audit-clear for minimatch.
  - The override's own recorded removal condition (BACKLOG row 481 item (4)) is met today: eslint 10.16.0 and config-array 0.23.7 declare `^11.0.5`, and typescript-estree 8.74.0 declares `^11.0.1`, all inside the root ranges.
  - Under npm 10.9.8 the base lock shows the row-481 item (5) `ELSPROBLEMS`; Shape B clears it.
- Host trial (Node 24, not the image) gave identical results at base and head:
  - lint, format, typecheck, build: identical.
  - Whole vitest: 326 files, 3345 tests, the same two withheld-SOW citation reds; compare (0, 0, 0).
  - All 11 workspace `dist` folders byte-equal.
  - `content:check` and the demo check printed the same `5679855b...` and `5db37614...`, with a planted-stale control.
  - npm 10.9.8 `ci` accepted the head lock.
- Content release: lock-only, `content/**` untouched, both `CONTENT_HASH` blobs unchanged. The kit names three instruments (git blobs, the project's two `--check` checkers in the image, the raw values). It deploys nothing.

## Facts re-measured (instrument)
| fact | value | instrument |
|---|---|---|
| main | `58ccf1343afd7550cbf320c4c02862276575c6bd` (#135), check runs 2/2 success | `gh api -X GET commits/main`, `git/ref/heads/main` 05:41:18 |
| open PRs | 0 | `pulls?state=open` 05:21:40, 05:41:18 (control `state=all` lists #135 to #131) |
| alert 29 | open, fields as above; all-states 29 rows, only 29 not fixed; 28 fixed 2026-11-12 | `dependabot/alerts/29`, `alerts?state=...` paginated |
| blobs at main | package.json `ccfb0bf0`, lock `4364f164`, release-demo `23cd95f5`, release-draft `09d597c6` | contents `.sha` = `git hash-object` of tarball copies |
| hosted CI | none but CodeQL (workflows: Dependabot Updates, CodeQL; no `.github`) | `actions/workflows`, tarball listing |
| registry | eslint `^10.10.0` resolves to 10.16.0, typescript-eslint `^8.70.0` to 8.74.0, minimatch latest 11.0.10 | `npm view` 05:22:58 and 05:41:12 |
| no-change control | `npm install --package-lock-only` over main's 13 files leaves the lock byte-equal (`4364f164`) | `cmp`, `git hash-object` |
| Shape B lock | `d1b88edf6de573150aba844dc5d26647e67fd411`, numstat 97/125, idempotent; the two-name and four-name update give the same blob | `git hash-object`, `cmp` |
| audits | base: minimatch (cf2h high, c859 moderate) + cross-spawn critical; Shape B: cross-spawn only | `npm audit --package-lock-only --json` 05:26:31 |
| overlap | 6 branches touch a manifest or the lock; all 9 to 120 behind; none live | 204 `compare` GETs, `overlap.tsv` |
| panes / lock | 0 Composer panes (control tuesday 1); `.tools/composer-heavy.lock` absent; `.tools/b2509d` absent | `tmux list-panes`, `ls` |
| Jira | minimatch 0, dependabot 0, GHSA 0 (control deploy 88) | copy of the B2508 `jq.py` (GET, in-process token) |
| model | `<P>/CLAUDE.md` names no model (grep -c -i model 0, control composer 7), so Opus | grep |

## D-decisions
- **D-1** Shape B (remove the override, update the two parents) instead of the M184 pin move: the pin move is not producible by npm (BLUF). The commission said "override or a parent bump, whichever is the smallest measured change". The pin move is smaller in bytes but fails the property; B is the smallest measured change that passes it.
- **D-2** Use `npm update eslint typescript-eslint` (two names). It gives the same blob as the four-name form and is simpler.
- **D-3** Content-release instruments: git blobs, plus `npm run content:check`, plus `build-demo-content.js --check` in the head image (a host trial with a planted-stale control fired rc 1).
- **D-4** Seat harness: the newest Composer harness `heavy.sh` (from `.tools/b2303a/scripts/`), made by a program with a sha256 check. Seven frozen scripts are embedded in the kit, extracted by program and sha-checked (the drafter re-extracted them and every sha256 matched).
- **D-5** The commit body is frozen with only registry-stable facts. Suite counts go in `pr-body.txt` from the seat's own STATUS, because the image (Node 22) may count differently from the host.
- **D-6** Every `git commit` runs under `heavy.sh`, because the clone's pre-commit hook is a docker secret scan. This matches the B2303A kit's practice.

## Q-questions for Tuesday (defaults assumed in the kit)
- Q-1 (STOP-class) shape: default B. Alternatives: (b) move only the estree pin and bump typescript-eslint (not trialled); (c) hold until npm is fixed.
- Q-2 (STOP-class) registry moved before the seat runs (e.g. eslint 10.17): default STOP NEEDS TUESDAY, push nothing. Alternative: allow newer in-range versions on the same 18 keys if every check passes.
- Q-3 (STOP-class) deploys: default none. The kit proves the content release unchanged; any deploy stays on the product owner's card (`composer-pr85-land-held-deploys-1120` stands).
- Q-4 level: default opus (no model line in the project's CLAUDE.md). Alternative: sonnet (C2 row).
- Q-5 landing: default: the seat pushes only, and Tuesday opens the PR and lands it by head-pinned squash.
- Q-6 gate: default G1 code only (as M184). Alternative: G2 (as #127's gate B1547 was).
- Slots Tuesday fills: S7 DOCKER (`docker version` server at the stamp) and S9 IDENTITY. The default for S9 is `kamilDatasec` / `88359143+kamilDatasec@users.noreply.github.com` (main's author; the local checkout has no `user.email`).

## Chain inputs (MEASURED LITERALS rule 4)
| step | inputs | produced by |
|---|---|---|
| 0 | kit; `.tools/b2303a/scripts/heavy.sh`; `2_Project_Files`; deploy key | exist at BASE (measured) |
| 1 | clone; `GH_CONFIG_DIR` | Step 0; exists |
| 2 | clone at S2; heavy.sh; ci_steps/run_steps/exercise; Docker | Step 0; S7 |
| 3 | clone at S2; `out/alert29.json`; edit/checks scripts | Step 0; Step 1 |
| 4 | clone working tree with the two files; heavy.sh | Step 3b; Step 0 |
| 5 | `runs/base_whole.json`, `runs/head_whole.json` | Step 2; Step 4 |
| 6 | frozen subject and body; hook | kit; Step 0 |
| 7 | commit; `out/commit-msg.txt`; `out/regen/ctl` lock; `out/alert29.json` | Steps 6, 3a, 1 |
| 8 | pushed sha | Step 7 |
| 9 | STATUS numbers | Steps 1 to 8 |

## RAN (by the drafter, where)
- Host, scratch copies only, Node v24.22.2 / npm 11.19.1, `CI=true`:
  - `npm ci`, lint, format:check, typecheck, build and the whole vitest at base and Shape B, twice (via `runci_trial.sh` and via the frozen `ci_steps_c117.sh` with R/O/X set).
  - The planted-lint control and the planted-stale-hash control.
  - `diff -r -q` of every `dist`.
  - `npx npm@10.9.8 ci` and `ls`, and `npx npm@11.21.3 install --package-lock-only`.
  - Load1 1.8 to 6.1.
- Scans named in the kit are the drafter's list (`scan_c117.py`), not a project scanner. The project's own secret scan is `scripts/secret-scan.sh`, and the seat runs it.
- STOP-severity checks never run on a real output, because they need docker: `run_steps_c117.sh`, `docker build --target ci|web`, `scripts/test-db.sh`, `secret-scan.sh`, and the hook. The kit marks `run_steps_c117.sh` as never run: a failure traceable to its wording is STOPPED: NEEDS TUESDAY.

## UNMEASURED
- Anything inside the Node 22 image:
  - versions (RELAYED v22.23.2 / 10.9.8);
  - vitest counts in the image;
  - the database suite counts today (RELAYED 674 / 1563 from 11-12);
  - the web image build.
- Hosted CodeQL on the PR.
- Whether a newer eslint or typescript-eslint is published before launch (Q-2 handles it).
- The first eslint version that declared `^11` (only latest was read).

## FOR TUESDAY
- `cross-spawn` GHSA-ghv9-86vm-4v8m (critical, dev, `>=7.0.0 <7.1.0`) is in Composer's lock too. It is NOT a Dependabot alert there today. It has the same shape as NexusAI's alert 151 (lane NL5) and is a candidate for a later Composer lane.
- The sweep's CD1 line said "`:239` and `:1693`". There is a third copy at `:2322` (eslint). The kit corrects this.
- Once this lands, BACKLOG row 481 items (4) and (5) are for the records pass.
- The project's `CLAUDE.md` still says "Coordinator seat: Friday". Noted only.

## Outside the fences (disclosure)
- `npm audit --package-lock-only` POSTs package names to registry.npmjs.org (allowed by the commission for C and D).
- `npx -y npm@10.9.8`, `npx -y npm@11.21.3` and `npm ci` downloads into the scratch npm cache (registry only).
- One `gh api` call ran with a scratch `HOME`, answered 401, and was re-run without it. The kit now warns the seat about this.
- Four Jira GETs through a copy of the B2508 `jq.py`. It reads the project `.env` in-process, and no token was printed.
- No write in any project folder, repository, tracker or mail. No docker, az or ssh. No decision_queue read.
- Scratch files moved, never deleted (`d2509D/_quarantine/`). The first sidecar init was moved there before the re-init.
