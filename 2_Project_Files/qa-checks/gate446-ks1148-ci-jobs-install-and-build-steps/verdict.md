PR 2316: GO WITH NOTES (at head 1226e6197b1b9cef92908a479fdd59071414b876; tier 1)

Gate 446 (tier 1, Opus), 2026-12-08. Findings only: nothing fixed, pushed, posted, commented, mailed, merged, deployed, or written to Linear or GitHub. GitHub by GET only (as `kksecura`), plus a full clone into this lane. The head and develop did NOT move between my two reads.

Host: macOS 27.2.1 arm64, `/bin/bash` 3.2.57 (the only bash), Node v26.8.1, npm 11.19.0; no Node 24 on the host (only `node@26` under Homebrew). Runner (from the logs): image ubuntu-26.04 (20261129.15.1), Node v26.13.1, npm 11.20.0, bash at `/usr/bin/bash`. Everything that depends on the runner's file layout is MODELLED or read from logs, not run.

**Pins** (`date -u`): `Tue  8 Dec 2026 00:02:33 UTC` (start) and `Tue  8 Dec 2026 00:44:35 UTC` (before this verdict). PR 2316 open, not draft, mergeable true, `unstable`; 2 commits, 3 files, +27 -3; head 1226e619…; develop 4525dd21…; compare diverged, ahead 2, behind 1, merge base 45e0ad4b…. Body 12,668 bytes, sha256 d65594df…8c7d, read twice from raw `body` (`cmp` rc 0) and byte-identical to U 38th's `pr_body_v2.md` (`cmp` rc 0). Clone: full; not shallow; `remote.origin.promisor` unset (rc 1; the local key list was printed and holds no promisor key). `refs/pull/2316/merge` = 6a03a20b, parents 4525dd21 and 1226e619. `numstat` equals `pulls/2316/files` (perturbed copy: not equal).

## BLUF
- The PR does what option a says: it only ADDS three steps; nothing is switched off, softened, reordered or made non-blocking. On the runner the two jobs read what the seats say: 421/0 for `restore_local_secrets`, shell suites 132 passed, 2 failed, 1 skipped (of 135), Dependency Audit 75 of 75.
- After a merge, Code Security Gates stays red for two causes that are red on develop too: `ks2366` (now at its Prisma precondition instead of the missing tsx) and the `package_format_gate` SIGTERM cell (the same failing line on develop). This PR turns nothing red and hides nothing. It turns four develop reds green and makes `restore_local_secrets` actually run (it was SKIPPED on develop).
- Notes, none blocking: the body omits the hook's 13 of 16; ks1560 is flaky (a SIGPIPE race), not "expected red"; three of the four docker-absent cells miss my break 1; the suite never checks its clean-up; the 127 cause is inferred, not shown.

**Why GO WITH NOTES, not NO GO:** no Major finding. F1, F2, F4 and F5 are body wording: fix them before merge if wanted, without a code re-gate. F3 and F6 are gaps in the suite's cells that predate this PR; they do not weaken what it asserted before. F7 to F9 are observations. This verdict is about 18 KB, over the ~14 KB cap, because the breaks needed their evidence.

## ANYTHING SWITCHED OFF OR SOFTENED (G1)
None. Commit 1 (b13df8c3): 2 files, +17 -0. Commit 2 (1226e619): 1 file, +10 -3, all inside `path_without` (head lines 373 to 385). Counts in both workflow files are the same at the merge base, head, develop and the merge result, with positive controls in the same file (`security-scan.yml`: `continue-on-error` 10, `if:` 13, `needs:` 1, `permissions:` 1, `paths-ignore` 1). `pr-security-gates.yml` has 0 of each of those at base and at head; the nonsense-token control was 0 everywhere. Every job's `if`, `needs` and `permissions` is identical at base and at the merge result (ruby Psych parse; diff rc 0). Step order: `code-security-gates` goes from 12 steps to 14, with the two new steps at positions 10 and 11, between `Pin tsx` (position 9, untouched; head lines 97 and 98) and `All shell test suites`. `dependency-audit` goes from 6 steps to 7, with the new step at position 5, before `Audit-contract suites`. Commit 2 changes no `expect` line, no control and not the script under test. Only the meaning of `$ND` changes: the docker-less PATH now lacks only docker, not the whole directory docker sits in. The diff has three files, and the card names only steps; the third file is a test. Scope is for others to rule on.

## THE MERGE RESULT (G6)
`git merge-tree --write-tree 4525dd21 1226e619`: rc 0, tree ff1fff92…, the SAME as GitHub's `refs/pull/2316/merge`. I committed it in my clone only, as bd65997c. The runner built that merge ref: the log's checkout line is `HEAD is now at 6a03a20 Merge 1226e619… into 4525dd21…`. PR 2315's squash (re-read, 10 files) changes nothing the new steps depend on:
- The root lock's +1 is a dependency declaration (`@noble/hashes` 1.8.0 for originate); 1.8.0 is already the hoisted copy at the base and at the merge result.
- `wallet.ts` gains one `export`, and the shared build compiles it (`dist/cardano/wallet.d.ts` names it).
- `ks2366` still needs the Prisma client.

Locks (sha256 prefixes): root 122ed3d4… at the base and at the head, 0340591c… at develop and at the merge result; `scripts/audit` 84ba271f… at all four. Route: `npm ci --ignore-scripts --offline` against the user's existing npm cache. Results at the merge result:
- root install rc 0 (1,788 packages; the runner added 1,787);
- `npm run build -w packages/shared` rc 0;
- `scripts/audit` install rc 0 (1 package);
- `restore_local_secrets` alone: `Results: 421 passed, 0 failed`;
- `run-shell-suites.sh`: `shell suites: 134 passed, 1 failed, 0 skipped (of 135)`, FAILED only ks2366 at the same Prisma line (Mac postgres 15.19). Against the runner's 132 / 2 / 1: `package_format_gate` passes on the Mac (its SIGTERM cell fails on Linux only, and is red on develop's runner too); `docs_fragments` runs on the Mac but skips on the runner, because the checkout is shallow (`--depth=1`: "REFUSED — shallow clone"). Neither difference comes from this PR; tsx came from the lock (4.23.1), with no stale npx cache involved.

## WHAT STAYS RED AFTER MERGE (G8)
- **Code Security Gates / `ks2366_legacy_cert_anchor_repair`:** red because the job never generates originate's Prisma client, and the suite dies at its precondition (test line 107: "originate's Prisma client is not generated"). On develop it dies one line earlier, on the missing tsx. Not generating the client is the coordinator's choice, not Kam's. Ticket: KS-1148.
- **Code Security Gates / `package_format_gate`:** red on one cell, "...SIGTERM still ends the (ungrouped) check by its pid" (want `nonzero/0/0`, got `nonzero/1/0`). The cell fails identically at this head, on develop 4525dd21 and on PR 1965. Ticket: KS-2405 (seats' account).
- **Workflow `pr`, Akto suite (PR):** the harness refuses its stale pin ("config.aktoImageVersion 2.46.5 is behind the latest Akto pair 2.50.8 (KS-2266, mandatory)"), identically on all three runs. Owner KS-2405 by the seats; the log itself names KS-2266.
- **Workflow `pr`, Performance suite (k6 smoke):** k6 is never started because the run accounts get HTTP 401 (not seeded), identically on all three runs. Ticket: KS-969.
- **Workflow `pr`, Playwright suite:** the lint step stops on "systemTest/oxlint is not installed … (cd ../oxlint && npm ci)", identically on all three runs. Ticket: KS-1076. This is another missing install step, the same class as KS-1148.
- **Code Security Gates / `ks1560_private_path_suites_link_jq`:** intermittent, not a stable red (see F2). Expect it to go red on some runs.

Follow-ups that should be tickets (the coordinator's candidates):
- **CONFIRM** the self-loop link. My merge-result run wrote `Blockchain/Dev/node_modules/node_modules`, a link into the real `node_modules` (`new_clone`'s second `ln -s`); the runner log has "Already exists" 6 times. It pollutes a developer's real tree.
- **CONFIRM** the ks1560 SIGPIPE race (F2). It makes a required check flaky.
- **CONFIRM** the tsx pin: 4.23.12 is outside `^4.23.15` in akto, performance and playwright. The note at head lines 93 to 96 still names `^4.23.1` and `^4.23.12`.
- **CONFIRM** the stale comments (head lines 78 to 81 and 85). Low priority.
- Wrong refusal code on a PATH with no coreutils: not tested by me. Keep it as a candidate.
- A push to develop after a merge: nobody has established it (see NOT RUN BY ANYONE).

## THE HOOK
The pre-push hook read "PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED … legs 3 4 8 — local stack not up". That is NOT a pass. The READY mail says so; the PR body does not (F1).

## ANY RED CHECK
At the head there are 22 check rows, the same at both reads: 14 success, 4 skipped, 4 failure. The failures are Code Security Gates, Akto, k6 and Playwright, all accounted for above. The skipped rows are Container Security Scan, SAST, Regenerate drifted standalone locks and a second `Code Security Gates` row (job 147065577193 in run 47944294857, the dispatch-only job in `security-scan.yml`). The three rows with later ids (Linear ticket present and the two Pre-merge acknowledged) come from run 47946940531 (`pr-premerge-ack.yml`, `pull_request`, created 23:42:25Z). That workflow fires on `edited`, and the PR body was edited at 23:42:21Z.

## NOT RUN BY ANYONE
- A push to develop after a merge. `pr-security-gates.yml` runs on that push; `security-scan.yml` does not.
- Hook legs 3, 4 and 8.
- A fork PR. By GitHub's rules its token would be read-only, but no log shows one; the logs show only same-repo tokens: gates job Contents, Metadata and Packages read; Dependency Audit Contents and Metadata read plus PullRequests and SecurityEvents write.
- The runner layout behind the 127 (F4).

## WHAT A DOCKER DAEMON WOULD HAVE ADDED
`docker info` returned rc 0 at the start (first line `Client:`, server up) and rc 0 again (first line `Client:`) at the end. I started no container. In the suite's runs, `docker compose config` used my lane's HOME, which has no daemon context. With a daemon and the real Docker context, the cells would have exercised the real compose reader. A live stack would also have allowed hook legs 3, 4 and 8. All of that stays NOT TESTED.

## FOUND
**G446-2316-1 (Medium).** PR body: no mention of the hook result. "hook" appears once (line 86, about generate), and "legs", "preflight" and "13/16" appear 0 times each; the control term "Mac" appears 9 times. A reader cannot tell that 3 of the 16 legs were skipped. Evidence: READ ONLY. Smallest change: add one bullet under "NOT run": "Pre-push hook: PREFLIGHT INCOMPLETE, 13 of 16 legs; legs 3, 4 and 8 skipped (local stack not up). Not a pass."

**G446-2316-2 (Medium).** PR body lines 60 and 64 contradict each other: line 60 says ks1560 did not fail, and line 64 lists it as expected red under KS-2405. The logs give the cause. ks1560 failed at the first head (job 147008148017) and on PR 1965 (job 146942955003), and each of those runs prints `sed: couldn't flush stdout: Broken pipe` on the line right after the suite header. It passed at this head and on develop 4525dd21, and each of those logs has 0 broken-pipe lines. The suite runs under `set -uo pipefail` (its line 17). `links_jq` pipes `awk | sed | grep -q`, and `grep -q` exits at the first match. sed then dies of SIGPIPE, `pipefail` fails the pipeline, and the file is wrongly judged "no link" (`container_trivy_exit_code_env_keeps_findings.test.sh` does carry the link, at its line 78). Not reproduced on the Mac: 0 wrong of 300 with pipefail on, 0 of 300 off. ks1560 alone at the merge result, twice: 15 passed, 0 failed both times, with no broken-pipe line. The cause is not caused by this PR. Evidence: READ ONLY (logs and code), plus PROBED (Mac, no reproduction). Smallest change: body line 64 → "ks1560: flaky, not stable red; it fails when `links_jq`'s `sed` is cut by SIGPIPE under pipefail; red at the first head and on PR 1965, green at this head and on develop."

**G446-2316-3 (Medium; three of the four cells miss break 1).** Break b1: I neutralised the docker guard of `restore-local-secrets.sh` (line 261, `command -v docker … || cannot`). Result: 420 passed, 1 failed, so the break is caught, but ONLY by the message cell (head line 393). Cells 392, 658 and 659 stayed green: the script still exits 3 through a later refusal, and that refusal still prints "cannot check safely". So the docker guard itself is pinned by one wording cell. Evidence: MEASURED AT RUNTIME. This predates the PR; the PR's cells assert what they asserted before. Smallest change (follow-up, not this PR): a cell asserting the refusal names docker in the G173 arm too.

**G446-2316-4 (Medium; claim stronger than its evidence).** Body line 26 and commit 2's message state as fact that docker is at `/usr/bin/docker` and that `/bin` links to `usr/bin`. The first-head log SHOWS only the four cells getting 127 instead of 3 (two exit-code cells and their two message cells). It shows no PATH and no docker location: 0 hits each for `/usr/bin/docker`, `bin -> usr/bin` and `env: 'bash': No such file`, against a positive control of 37 hits for `usr/bin/git`. The cause is a reasonable inference: 127 means "command not found", and the cells went green once the fix landed. But it is inferred. Evidence: READ ONLY. Smallest change: "…exited 127 (inferred: docker shares a directory with bash on the runner)".

**G446-2316-5 (Low).** Body line 99, "NOT run: The Schemathesis, Akto, Playwright and k6 platform suites", while lines 68 to 71 and the check rows show all four ran on GitHub at this head. Smallest change: "not run locally".

**G446-2316-6 (Low).** The suite never checks its own clean-up. Breaks b3a (EXIT trap made a no-op) and b3b (`path-without` directories made outside `SCRATCH_ROOT`) both read 421 passed, 0 failed. My listing found the leftovers: 1 `ks915r.*` holding 4 `path-without-*` directories, then 4 `g446b3b-path-without-*`. Before each break the listing showed the earlier entries, and `comm` showed only the new ones. The body's "removed by its EXIT trap" is true by reading the code, not by any cell. Evidence: MEASURED AT RUNTIME.

**G446-2316-7 (Note).** Breaks b2 (`path_without` keeps docker) and b4 (keeps PROGRAM) each give 413 passed, 8 failed. Red: controls 389, 390-node and 661, cells 392, 393 and 659, and the node-absent pair. Cell 658 stays green in both, because with docker present compose's own reader refuses that `hostaddr` credential with exit 3. All five breaks were restored and their sha256 checked; `git status` is clean.

**G446-2316-8 (Note, G2).**
- `scripts/audit` is a standalone project. It is not in the `workspaces` list (`packages/*`, `services/*`, `frontend/*`), and its own `package.json` says so.
- Both new installs use `npm ci`, which installs exactly from the lock: the root lock in `Blockchain/Dev`, and `scripts/audit/package-lock.json` (2 entries, 0 install scripts).
- The root lock has 12 `hasInstallScript` entries; my control count, `dev: true`, is 598. One of the 12 is the root project itself, whose `postinstall` would build every workspace; `--ignore-scripts` stops that too.
- `Blockchain/Dev/.npmrc` already sets `ignore-scripts=true`. In `scripts/audit` the flag guards against packages added in future; today nothing there has an install script.
- Checkout uses `persist-credentials: true` (log line 41), so the token sits in `.git/config` for later steps. PR-controlled code already runs in both jobs (the gates, the suites, `audit-gate.mjs`), so no token or secret is newly exposed. Neither job references `secrets.`.
- Run time:
  - Code Security Gates: 6m59s on the develop push, 12m43s at the first head, 14m49s at this head. Install 68s, build 7s, and `restore_local_secrets` now runs for about 7m53s where it used to be skipped.
  - Dependency Audit: 31s and 37s; the new step takes 0.27s.
- **Dependency Audit red control.** The commission named the first head's log, but that log is green, because commit 1 is already in it. I used PR 1965's job 146942952994 instead: 75 tests, 68 pass, 7 fail, `Cannot find package 'semver'`.
- **Saved copies.** The saved job logs `cmp` equal to GitHub's.

**G446-2316-9 (Note).** The body's figures reproduce against the logs: 417/4; 130/4/1; 421/0; 132/2/1; FAILED exactly ks2366 and `package_format_gate`. The four suites expected to go green are absent from the FAILED and SKIPPED lists. The tsx figures hold: lock 4.23.1; 24 package files declare `^4.23.1` (the root plus 23); 9 systemTest suites call tsx; `^4.23.15` in akto, performance and playwright. "11 Blockchain/Dev suites call tsx" was not reproduced: my coarse count is 16 files that mention tsx. No closing keyword followed by a ticket id appears in the title, the body or either commit message; the planted control "Fixes KS-1 and closes #2" gives 2 hits. The body's one hit is inside the card id. The title does not mention the test change.

## TESTED / HOW (instrument; rc)
- G1: `git show` and `diff`; python regex counts and ruby Psych parse; rc 0.
- G2: python lock reads, the `.npmrc` files, log token blocks; rc 0.
- G3: 5 breaks plus a baseline, `g446_breaks.sh`; rc 0 each, RESTORE OK each.
- G4: `gh api …/jobs/<id>/logs --allow-escape-sequences`, 16 logs; rc 0.
- G5: logs at this head, develop 4525dd21 and PR 1965 (head 9570f8ea, touches none of the three files), plus the probe.
- G6: merge-tree rc 0, offline install and build rc 0, suites as above.
- G7: python scan of the body and commits.

## NOT TESTED
- The runner itself (only its logs).
- The 127 mechanism on Linux: not modelled by me.
- A fork PR's token.
- Hook legs.
- Wrong-code refusal on a PATH with no coreutils.
- A develop push after the merge.

## HARNESS FAULTS (first attempt)
- `commit-tree` had no author identity (rc 128); re-run with `-c user.name=g446`.
- `gh api` refused logs with escape sequences (rc 1); re-run with `--allow-escape-sequences` and stripped.
- No PyYAML; used ruby.
- Three calls were refused by hooks before they ran (`$C` read as outside the lane; a word starting with `=`; zsh word-splitting) and were re-issued.

## WRITES OUTSIDE THE LANE
`npm ci --offline` with `npm_config_cache=/Users/kamil/.npm`: 3,875 files under `~/.npm/_cacache/index-v5` were newer than my marker afterwards (index entries only, no content files). Most likely mine. Nothing else; nothing under `!CODING`.

## PROVENANCE
- Pins, body, 22 rows | `gh api` GET as kksecura | read 2026-12-08 00:02:33 UTC and Tue  8 Dec 2026 00:44:35 UTC
- Job logs 147065575417, 147065576017, 147008148017, 147008147368, 147044353070, 146942955003, 146942952994, the Akto, k6 and Playwright jobs ×3 | `actions/jobs/<id>/logs` → `_work/g446_logs/` | read 2026-12-08 00:05 to 00:25 UTC
- Breaks and suite runs | `_work/g446_breaks/`, `_work/g446_shellsuites.log` | run 2026-12-08 00:12 to 00:44 UTC
