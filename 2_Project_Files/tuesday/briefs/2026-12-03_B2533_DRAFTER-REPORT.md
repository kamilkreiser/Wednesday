STARTABLE: YES (build kit M185, lock-only cross-spawn 7.0.6 -> 7.1.2 for MPS Dependabot alert 13; stamp_check rc 0, 166 of 166 claims measured; the whole change and the CI web steps run on scratch copies: lockcheck PASS, full audit 1 -> 0, Vitest 1755 = 1755, COMPARE PASS; safe defaults: Q-3 sonnet, Q-6 G1, Q-7 JIRA NONE)

# B2533 DRAFTER REPORT: MPS cross-spawn lock change (Dependabot alert 13, critical, development)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2533_SEAT-M185_mps-cross-spawn-alert13.md` (374 lines, 75129 bytes, ASCII only, sha256 `be2f4b47...`). Sidecar: the same path plus `.measured` (166 lines, 0 TODO). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2533/`. Drafter clocks by `date`: first 10:31:33 AEDT, last read 10:46:12 AEDT, Thu 3 Dec 2026.
**Seat number:** M185. The commission's own command (`ls | grep -o -i 'SEAT-M[0-9]*' | sort -u | tail`) sorts as text, so its last line is M99. A numeric sort (`sort -t M -k2 -n -u | tail -3`) prints M182, M183, M184. `SEAT-M185` is in 0 file names. A scan of the 612 briefs dated 12-02 and 12-03 found 0 files holding `M185\b` or `b2533` (control: `M184\b` appears 8 times in kit B2506).
**Form taken from:** kit B2506 (`2026-12-03_B2506_SEAT-M184_mps-minimatch-override.md`). It is the newest MPS build kit by `ls -t`, and it landed as MPS #235; its STATUS ends `READY B2506-M184: 3c1cb86b...`. The change itself is copied from NexusAI kit B2509C (N215, PR 291). I did not read NexusAI (RELAYED).

## BLUF
1. **The change is lock-only and has been run.**
   - Command: `npm update cross-spawn --package-lock-only`, with Node v24.22.2 and npm 11.19.1, on a copy of main `beef60e8`.
   - It changes ONE path, `web/package-lock.json`, with 3 lines added and 3 removed. ONE entry changes: `node_modules/cross-spawn` 7.0.6 -> 7.1.2.
   - `web/package.json` stays byte-equal, so there is no override and no audit exception. The new lock blob is `0bcc262903a4403c3a540b5c81e44321fbc7ed2f`.
   - It works because the only consumer, eslint 9.39.5, declares `^7.0.6`, which admits 7.1.2.
   - The registry today: `7x` points to 7.1.2 and `latest` to 8.0.0.
2. **Proof, run on whole-tree scratch copies.**
   - Full audit: red at base (critical 1, total 1, GHSA-ghv9-86vm-4v8m alone) and 0 at head.
   - Production audit: `found 0 vulnerabilities` at both.
   - CI job `web`, every step except Playwright, at base and head: `npm ci`, lint, Vitest (`150 passed (150)` / `1755 passed (1755)` at both), the entra build and `check-bundle`. `dist/` is byte-equal. The production tree is equal and holds 0 cross-spawn.
   - `vcompare_m185.py`: `(0, 0, 0)`, controls fire, `COMPARE PASS`.
   - Exercise: `npx eslint --env-info` really spawns through cross-spawn, and it prints the same output at both.
3. **What a merge to main triggers.**
   - `ci.yml` is the only workflow. A merge runs dotnet, web, python and package, plus CodeQL default setup.
   - On main, `package` keeps the artifact `deploy-mpscalc-<sha>` for 7 days. `ci.yml:1` says "NO deploy job"; deploying is the product owner's laptop runbook (`ci.yml:2` to `:3`).
   - So a landing deploys nothing. Control: main's push run kept exactly `deploy-mpscalc-beef60e8...`.
   - A push of the branch alone starts no run, because CI triggers only on a push to main and on pull requests.
4. **Jira.** There is no MPSCALC ticket for alert 13: `cross-spawn` and `GHSA-ghv9-86vm-4v8m` each return TOTAL=0, and the control `minimatch` returns 3.
   - Slot S9 is JIRA `CREATE|NONE`, default NONE.
   - The ticket text is frozen inside `jira_m185.py`, in the MPSCALC-384 form. The project's own scanner copy (`.tools/b2496/scan.py`, sha256 `d21a053d...`) finds 0 hits in its 7 texts, and its 14 controls fire.
   - The helper's fence self-test passes 21 of 21. Run with `NONE`, its create path refused before sending any request.

## Facts re-measured (instrument; control)
- **Main:** `gh api -X GET commits/main` printed `beef60e86bb9d1edee0bc73f9d0c10772d57147e` at 10:34:05, and again at 10:46:12. Parent `7df6352c`. Its 8 check runs all succeeded. Open PRs: 0 (control: state=all lists #236, #235, #234). `matching-refs/heads/b2533`: 0 (control: `heads/b2506` is 1).
- **Blobs at main:** web/package.json `64952e41`; lock `7f1f9996`. These are the blobs MPS #235 wrote. The contents API matches `git hash-object` of the tarball.
- **Alert 13, read whole:**
  - State open. Created 2026-12-02T20:35:51Z. Critical, CVE-2026-137199.
  - Package cross-spawn, manifest `web/package-lock.json`, scope development, relationship transitive.
  - Vulnerable range `>= 7.0.0, < 7.1.0`; first patched version 7.1.0; withdrawn null.
  - The open list holds ONLY alert 13; state=fixed lists 10. It was still open at 10:46:12.
- **Lock at beef60e8:** 298 entries. ONE copy, at line 2043, version 7.0.6, dev. ONE consumer, eslint `^7.0.6`, at `:2231`. The manifest names cross-spawn 0 times. Only the lock names cross-spawn in the whole tree (grep -r -l: 1 file).
- **No-change control:** `npm install --package-lock-only` leaves the lock byte-equal (`cmp` rc 0), so the pinned npm reproduces main's lock.
- **Lock check:** `lockcheck_m185.py` printed `LOCKCHECK PASS`. Its built-in controls are base against itself and a planted second change, and both FAIL. Run separately, base against base returns rc 1.
- **Registry:** 7.1.0, 7.1.1 and 7.1.2 were published 2026-11-28/29. The integrity of 7.1.2 equals `npm view`.
- **Prior work:**
  - PR search `cross-spawn`: 1 hit, #235, which names it ONLY as out of scope (body line 24). `GHSA-ghv9`: the same #235. `execa`: 0. Control `undici`: 2.
  - Root records: `cross-spawn` and `GHSA-ghv9` each appear 0 times in BACKLOG, JIRA.md and CLARIFICATIONS. Control `MPSCALC`: 1796, 494 and 1288 lines.
- **Commit form, prototyped in a scratch git repo of the tarball** (in my scratch only; never a project repo):
  - Porcelain: ` M web/package-lock.json`. The name list is exactly the one path.
  - rev-list: 1. Numstat: `3 3 web/package-lock.json`. The manifest blob is unchanged.
  - The committed lock passes lockcheck.
  - `scan_m185.py` over the message and the added lines: names 12 quiet 12 control fired 12, refs 0 (control 1), non-ASCII 0 (control 1).
  - gitleaks 8.30.1: canary rc 1, range rc 0, `no leaks found`.
  - Subject: 75 characters.
- **Lanes:**
  - No `Datasec/MPS` pane at 10:35, 10:39 or 10:46 (control: `tuesday` 1).
  - No `.heavy-lock-*` or `.git-lock`. `.tools/b2533-m185` is absent.
  - load1 8.18 at 10:35. 708 GiB free.
- **Frozen blocks:** all 5 were extracted from the built kit by its own rule (a bold backticked file name followed by a fence). Each is byte-EQUAL to the file I ran:

| File | sha256 |
|---|---|
| `lockcheck_m185.py` | `801fbd37...` |
| `vcompare_m185.py` | `d4a87088...` |
| `scan_m185.py` | `113ee036...` |
| `jira_m185.py` | `b2c04b00...` |
| `msg-A.txt` | `e9797d73...` |

## D-decisions (drafter's)
- **D1: 7.1.2 by `npm update`, lock only.** An exact 7.1.0 would need an override, which is a manifest change. 8.0.0 is outside `^7.0.6`.
- **D2: builder Sonnet (row C2, `model-routing.md:92`).** The drafter rules say Sonnet comes first unless the table says Opus, and every byte the seat writes is npm's or frozen. B2506 and B2509C ran on Opus because their commissions set the level from the project CLAUDE.md. This commission does not, so the choice is put to you as Q-3.
- **D3: gate G1, code only (line 108).** This follows the precedent of both sibling kits. G2 (line 109) is the alternative, in Q-6.
- **D4: the Jira create runs at Step 1b, before Step 2,** so the ticket's sentence "before its change was pushed" is true even if a later step stops. The helper refuses a create unless it is given the slot word CREATE, both searches read 0, no create is in the log, and the payload sha256 equals `f1d68d2c...`.
- **D5: the test frame is the WHOLE tree.** Kit B2506 said `base/web` from `git archive` of the whole tree, and I kept that explicit. My first web-only copy failed 2 Vitest files on a missing `../docs/api/openapi.json`. That was my own frame error, and the kit says so.
- **D6: the zsh `$VAR:path` trap is a standing line.** My own unbraced `"$B:web/package.json"` turned into `b/package.json` and failed.
- **D7: dotnet and python suites are not re-run.** Neither job reads either package file (the grep of FACT 8), and the merge's hosted run covers them. The kit lists them under NOT RUN.

## Q-questions for Tuesday (each with a default; all are the coordinator's choices)
- **Q-1 (stop-class):** cross-spawn 7.1.2 by `npm update`, lock only (default). The alternatives are 7.1.0, which needs an override, or 8.x, which needs an eslint change; both are refused by this kit.
- **Q-2:** no override and no exception (default; no alternative within this kit).
- **Q-3:** level `sonnet` (default) or `opus`. If you choose `opus`, change `BRIEF_SEAT_LEVEL` in the launch line.
- **Q-4:** no Playwright (default). cross-spawn is reached only through eslint, and both e2e modes run on the PR's hosted job.
- **Q-5:** the seat pushes only; Tuesday opens the PR and lands it with a head-pinned squash (default).
- **Q-6:** G1 code only (default), or G2.
- **Q-7 (slot S9):** JIRA `NONE` (default) or `CREATE`, which creates ONE MPSCALC Task with the frozen text.

## Chain inputs (each produced by an earlier step or existing at BASE)
| Step | Inputs | Source |
|---|---|---|
| 0 | the kit, the frozen blocks inside it, the project checkout, the deploy key, origin | BASE |
| 1 | clone at S2; GitHub; npm registry | Step 0, BASE |
| 1b | `jira_m185.py` (Step 0); `.tools/b2496/scan.py` | Step 0, BASE |
| 2 | clone at S2 (archive); heavy slots | Step 0 |
| 3 | clone at S2 files; `out/alert13.json` (Step 1); base tree lock (Step 2); `lockcheck_m185.py` (Step 0) | Steps 0 to 2 |
| 4 | clone with the new lock (Step 3b); base outputs (Step 2) | Steps 2, 3 |
| 5 | `out/base-vitest.json` (Step 2), `out/head-vitest.json` (Step 4), `vcompare_m185.py` (Step 0) | Steps 0, 2, 4 |
| 6 | staged lock (Step 3b), `msg-A.txt` (Step 0) | Steps 0, 3 |
| 7 | the commit (Step 6); base lock (Step 2); `scan_m185.py` (Step 0) | Steps 0, 2, 6 |
| 8 | the pushed sha (Step 7) | Step 7 |
| 9 | every STATUS number (Steps 1 to 8) | Steps 1 to 8 |

## UNMEASURED
- The Jira create path itself; the helper never sent it.
- Hosted CI and CodeQL on the PR.
- Both Playwright modes.
- Any Windows run through cross-spawn.
- What 7.1.1 and 7.1.2 change over 7.1.0 (RELAYED from B2509C; I read only the `isWin` line).
- NexusAI PR 291's landing (RELAYED from the commission).
- The `alerts/99999` scope-error control (RELAYED from B2529A).
- The post-landing state of alert 13.
- Whether the registry publishes a newer 7.x before the seat runs. The kit makes that a STOP question.

## Outside-the-fences disclosure
- **Written (all mine):** the kit, its sidecar, this report, and the scratch under `fleet/state/s368/d2533/`. The scratch holds:
  - the main tarball and two whole-tree copies with their own `npm ci`;
  - the lock-only trial folders;
  - the frozen files, `runci.sh`, `build.py`, `fill.py` and `scanrun.py`;
  - a copy of `jget.py` from B2529A's scratch (unused after the copy), and `scan_copy.py` (a `cat` of `.tools/b2496/scan.py`);
  - a scratch git repo `proto/` (`git init`, commit and switch, inside my scratch only);
  - a gitleaks canary file;
  - `_old/`, which holds superseded sidecar skeletons and the failed web-only CI copy (moved, not deleted).
- **Edits to my own files:** I rewrote my own `lockcheck_m185.py` and `scan_m185.py` once, replacing a literal U+200B that my heredoc had produced with the escape text `​`, then re-ran both. I edited `kit_src.md` and rebuilt the kit 3 times.
- **Network:**
  - GitHub: GET only, under the MPS `GH_CONFIG_DIR`.
  - Jira: GET only (searches and one issue read). The create was invoked once with `NONE` and refused before any request; no log file was created.
  - npm registry: view, install, update and audit with `--package-lock-only`, and `npm ci` in scratch copies.
  - gitleaks: local only.
- **Hooks:** four of my commands were refused or advised by hooks: a `======` separator, a `git -C $G` write verb whose variable path the hook could not resolve (re-run with the literal scratch path), and advisories on case-sensitive greps and on reading `$?` after a pipe. I did not proceed past any refusal without re-running in the allowed form.
- **Background task:** one `grep -r` over the whole briefs folder overran 120 s and was stopped by TaskStop. It only read.
- **Not used:** no project write, no git write verb in any project repo, no `cd`, no Azure, browser, device, board, card store or mail. No MPS lock taken (none was held).
- **Read beyond the commission's list:**
  - the M184 STATUS tail and its grep lines, read-only;
  - MPSCALC-384 by GET, for the ticket form;
  - `launch_when_cool.sh:43` and `brief_seat.sh` lines 29 to 31, by `awk` and grep.
  - None of the forbidden files.
