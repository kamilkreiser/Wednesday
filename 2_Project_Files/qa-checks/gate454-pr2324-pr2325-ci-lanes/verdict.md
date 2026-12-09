PR 2324: GO WITH NOTES (at head 5e7b2ec2af2a45450dd8e35874ebd6d34bf221fd; tier 1)
PR 2325: GO WITH NOTES (at head 714add3f782b8faf5fb01c4760d3593ebcab4c0d; tier 1)

Gate 454 (claude-opus-5-5, G1): first and full gate on each PR, merge base 22134757 to each head, judged separately. **SCOPE.** GO on PR 2324 means the generate step makes ks2366 pass on the runner (212/212), adds no permission, and its engine fetch is stated as far as the code shows. GO on PR 2325 means the k6 logins and the lint install work, the seed flags reach only CI's throwaway stack, and the new failures are shown to come from outside the change. Neither GO covers a push to develop after merge, any deploy, or Linear. Each merge waits on Wednesday's word. The gate never merges, pushes, or writes to Linear, a board or GitHub; GitHub was read by GET only, as `kksecura`.

**Pins.** First read `Tue  8 Dec 2026 23:53:41 UTC`; before this verdict `Wed  9 Dec 2026 00:03:03 UTC`. Both reads, both PRs: open, not draft, not merged, mergeable true, unstable, base develop 22134757e9233fba802a531337a2f93b86106732 (develop did not move). Bodies: 2324 is 3990 bytes, sha256 f8380a86…2122; 2325 is 4386 bytes, sha256 9b7ab334…a2ac. Each equals its pin (two reads, `cmp` rc 0; pin 2 against pin 1, rc 0) and the seat's `pr_body.md` (`cmp` rc 0, `diff` empty). No head moved.

**BLUF, PR 2324.**
- Exactly 7 added lines: one step after the shared build runs the repo's own `prisma-generate.cjs` against the locked prisma 7.8.0, with no `npx`. ks2366 is 212/212 on the runner, where develop's log shows it refused (L1746).
- No permission change: the token is read-only and the job has no `secrets.`. The code shows `generate` downloads `schema-engine` from binaries.prisma.sh, checked only against a sha256 from the same host. Whether the runner actually fetched it is NOT TESTED. Graded Note.
- Both remaining reds are pre-existing. ks1560 shows the exact got-value on 2026-12-07 (job 146942819254 L1421), and is also red on PR 2325's run, which has no generate step.

**BLUF, PR 2325.**
- Exactly 9 added lines: two flags in the `performance` job's `env:`, and `npm ci --ignore-scripts` in `systemTest/oxlint`. The oxlint lock has 0 install scripts and 117 of 117 entries with integrity, all from npmjs.
- The flags reach only the throwaway stack: job scope, then compose runtime interpolation. No Dockerfile, build-arg, caller workflow or artifact carries them. The k6 logins work (precondition line 0, develop 1; checks 118/0).
- EACCES and slot-required come from outside the change; the causes are shown in C5.

**FOUND:** no Major, no Medium. One Low (G454-2324-2) and eight Notes.

## U1. The diff is the ask
Sorted `git diff --numstat 22134757 5e7b2ec2` equals GET `pulls/2324/files` (`cmp` rc 0; a perturbed copy gives rc 1). One commit, parent 22134757.

The new lines are L107-113: a 3-line KS-2449 comment, then `- name: Generate originate's Prisma client (KS-2449)`, `run: npm --prefix services/originate run generate`, `env:` and `CHECKPOINT_DISABLE: '1'`. The step sits after `Build packages/shared` (L105) and before `All shell test suites` (L114): step 13 of 15. It runs in the job default `Blockchain/Dev` (L45-47).

`generate` is `node ../../scripts/prisma-generate.cjs`. It resolves `prisma/package.json` from originate with `require.resolve` (L53) and spawns that CLI (L126). The head's lock is unchanged from develop's and pins originate's `prisma` and `@prisma/engines` to 7.8.0, with engines-version `7.8.0-6.3c6e1927…`. No `npx`, no unpinned fetch of the CLI.

## U2. The fix works on the runner
GET `actions/jobs/147904973062/logs` (rc 0, 4650 lines) is byte-equal to the seat's saved log (`cmp` rc 0), so the seat's line numbers hold:
- L22-26: token read-only.
- L257-274: the new step, with env `CHECKPOINT_DISABLE: 1`, `Generated Prisma Client (v7.8.0)` and `generate: OK`.
- L2020: 212/212, under the ks2366 header at L1804.
- L4173: package_format_gate 431/1.
- L1671-1686: ks1560 14/1.
- L4612: 133/2/1 of 136.

Develop's 147871545481 (rc 0, 4377 lines): L1746 `FAIL — originate's Prisma client is not generated`; L4339 the same totals; L4342 ks2366 FAILED. The suite refuses at its line 107.

## U3. The two remaining reds are pre-existing
**package_format_gate.** The same cell fails on both logs: `SIGTERM still ends the (ungrouped) check by its pid` (PR L4043, develop L3770), 431/1 each.

**ks1560.** The suite only reads sibling `*.test.sh` files (L53). Suites run one at a time (`run-shell-suites.sh` L413-420). `node_modules/.prisma` is outside its census, and the step writes no PATH.
- The exact got-value `"tenant_isolation_stderr_own_file.test.sh"` is at GET 146942819254 L1421 (2026-12-07T20:19Z, commit 45e0ad4bbd), before this PR.
- The offender set varies from run to run: three files at 147124228217 L1615; two trivy files at PR 2325's CSG 147907006622 L1626.
- That PR 2325 run has no generate step: `[group]Run npm --prefix services/originate run generate` counts 0 there (control: 1 in 147904973062).

Verdict: a pre-existing flake.

## U4. Token
The diff is empty outside the 7 lines. The workflow has no `permissions:` key, at the head or on develop, so the repo default applies. The token is read-only in both logs (PR L22-26, develop L22-26).

## U5. The named limit: the engine fetch
Read in place at gate 453's `g453-head/…/originate/node_modules/prisma/build/index.js`, version 7.8.0, the version the head's lock pins (U1).

**Established from code:**
- (a) The CLI's ensure list (L4773) is `["version","init","migrate","db","generate","validate","format","telemetry"]`. For those commands, `parse` awaits `ensureNeededBinariesExist` before running the command (L4363).
- (b) `@prisma/engines/dist/index.js` L47-60 asks only for `SchemaEngineBinary` at `enginesVersion`.
- (c) URL (L168, `Rwe`): `${PRISMA_BINARIES_MIRROR||PRISMA_ENGINES_MIRROR||"https://binaries.prisma.sh"}/all_commits/<hash>/<target>/schema-engine.gz`.
- (d) Verification fetches `<url>.sha256` and the unzipped `.sha256` from the **same host** (`u1e`/`d1e`, L174-178). Not independent: it catches corruption, not substitution. No hash is pinned in the package.
- (e) The download runs only when the target is missing (`fEt`, L178). An existing file is run with `--version`; a fresh download is never run.
- (f) The progress bar renders only `if(this.stream.isTTY)` (L45), so the log cannot show a fetch either way. This confirms the seat's [H].
- (g) `PRISMA_SCHEMA_ENGINE_BINARY`, naming an existing file, skips the download (`Ry`/`fEt`).
- (h) The workflow sets only `CHECKPOINT_DISABLE`: no mirror, no checksum flag, no job env, no `secrets.`.
- (i) `CZe`, L4341: `if(process.env.CHECKPOINT_DISABLE)return oE("runCheckpointClientCheck() is disabled by the CHECKPOINT_DISABLE env var."),0;`. It returns before `AZe.check`, so no telemetry child is forked. `spawn` inherits the env.
- (j) Whether v7 generate itself needs the engine: NOT ESTABLISHED. The download runs first regardless.

**Context:** originate's Dockerfile L38 already runs `RUN npx prisma generate`, the same fetch, in the image build.

**NOT TESTED:** whether the runner fetched.

**Grade: Note.** The token is read-only, the job has no secret, a fresh download is never executed, and the path already exists in CI. The only cheap way to skip the fetch, (g), is unverified, because generate was not run with it.

## U6. Check rows
GET check-runs at start and end were identical (`cmp` rc 0): 19 rows on one page (no Link header) — 4 failure, 4 skipped, 11 success. Develop's tip has 7 rows: 4 failure, 3 success. The failures carry the same four names on both:
- CSG: package_format_gate and the ks1560 flake.
- Akto: KS-2450.
- k6 and Playwright: KS-2451. These run in a workflow this PR does not touch.

6 runs by head_sha. No new red that this diff can cause.

## C1. The diff is the ask
Numstat equals `pulls/2325/files` (`cmp` rc 0; perturbed rc 1). One commit, parent 22134757.
- **`playwright` job, L273-277:** a 2-line comment; `- name: Install shared lint rules (systemTest/oxlint)`; `working-directory: systemTest/oxlint`; `run: npm ci --ignore-scripts`. It sits after `npm ci` in `systemTest/playwright` and before `quality:static`.
- **`performance` job `env:`, L360-363:** a 2-line comment; `ALLOW_DEFAULT_SEED_PASSWORDS: "true"`; `ENABLE_DEMO_SEED: "true"`.

Every line is explained by the ask.

## C2. Can the seed flags reach anything but the CI stack? No
**Scope.** The flags are in the job-level `env:` (L347), not the workflow-level one. Triggers: pull_request, push to develop, dispatch. No `workflow_call`.

**Path to the containers.** The only composite action is `boot-platform-stack`. Its steps inherit the job env and run `docker compose -f docker-compose.local.yml -f docker-compose.isolation.yml up --no-build` (L125). The local file includes `Blockchain/Dev/docker-compose.yml`, which passes `ENABLE_DEMO_SEED=${…:-}` (L626) and `ALLOW_DEFAULT_SEED_PASSWORDS=${…:-}` (L633) to originate, and `ALLOW_…` to auth (L791). This is runtime interpolation into containers on the runner, removed by `down -v`.

**Everywhere else.** `git grep -i` of both names at the head: 184 lines (positive control: pps:362-363).
- The only other workflow hit is a comment, `extranet-test-run.yml:19`.
- Dockerfiles: 0 hits (control: `prisma`, 10 hits in originate's).
- `_build-images.yml`, the only `workflow_call` file, called by the PR and nightly workflows: no build-args, no flag.
- No `download-artifact` of `performance-smoke-*` in any workflow.
- The job pushes no image.

**Readers.**
- auth `userRepo.ts:1379-1388` needs ALLOW=true, and outside dev/test also ENABLE=true.
- originate `demoSeedGate.ts:41-60` needs both, as exact `'true'`.
- `docker-compose.production.yml:84,148` sets `ENABLE_DEMO_SEED=false`.
- `services.bicep:919,925` sets both on its own. That is pre-existing and not reachable from this change.

## C3. Does `--ignore-scripts` hold? Yes
`systemTest/oxlint` package.json and a v3 lock exist at the head; `npm ci` installs from the lock only.
- `hasInstallScript` true: 0 of 117 (control: false on 117 of 117). The Playwright lock has 2, `esbuild` and `fsevents`, as the body says.
- Integrity 117 of 117; non-npmjs `resolved`: 0.
- oxlint 1.97.0 and tsgolint 7.0.2009 ship their binaries in optional platform packages (`@oxlint/binding-linux-x64-gnu`, `@oxlint-tsgolint/linux-x64`).
- Log: `oxlint is not installed` 0 times in 147909366429; control 1, develop 147874213594 L257. `added 33 packages` at L233. The static gate passed (L269).

## C4. The k6 logins work
GET 147909366377 (rc 0, 6384 lines) is byte-equal to the seat's copy.
- L6107: `checks 100.00% ✓ 118 ✗ 0`.
- L6117: `http_req_failed 0.00%`.
- L6207: `Performance gate passed`.
- `KS-955 precondition`: 0 here; develop 1 (147874213454 L9867).
- `cannot log in`: 0 here; develop 1.
- DEGRADED: L5890 here; develop L9863.

All figures reproduce.

## C5. Are the new failures outside the change?
**(a) EACCES, L6238: OUTSIDE.** A latent defect, reached now that k6 runs. k6 writes its log from the container through `--log-output=file=` into the bind mount (`k6_docker.ts:260,362,388`); the workflow comment gives the container uid as 12345. upload-artifact cannot open it. On develop the upload step ran but found no files (L9917), because k6 never started. File owner and mode: NOT TESTED.

**(b) The limiter cells: OUTSIDE.** Their inputs, `proxy.ts:680` (`rateLimit({`) and `limiter-catalogue.ts:92,105` (`sourceLine: 575`), are identical on develop: the tree differs only in the workflow. Develop's CI never reached test:unit (L257, L260). The seat's local run shows both red (`pw_unit_local.txt` L6-7).

**(b) slot-required.test.ts:51: OUTSIDE, cause from code.**
- The first `it` runs before `afterEach` (L42) deletes `CI`.
- `assertSlotNamedForLocalTarget` returns when `isCi(process.env.CI)` (`slotRequired.ts:86-87`).
- Runners set `CI=true`, so slot 1 never throws on CI, while the Mac passes.
- oxlint touches neither the file nor that variable.

Not run.

**(c) :167: OUTSIDE by inference.** The child reports `{"pass":443,"fail":2}`, and 2 is the limiter pair. Which two cells fail in the child: NOT TESTED.

## C6. Check rows
Start and end identical (`cmp` rc 0): 19 rows — 4 failure, 4 skipped, 11 success; 6 runs. The four reds carry develop's names:
- CSG 147907006622 (L4357-4359): ks2366 (not touched by this PR), package_format_gate, and the ks1560 flake.
- Akto: KS-2450.
- k6: C5a.
- Playwright: C5b.

No red caused by the diff.

## B1. The bodies, live
Pins are above.
- **2324:** these were checked and are true:
  - L19: develop log L1746 and suite line 107.
  - L33: the step is 13 of 15.
  - L38: PostgreSQL 18.7 (develop log L1459).
  - L43: the URL, the ensure list, the same-host sha256, and no run of a freshly downloaded engine.

  L34, the promised comment, is unposted: not in scope.
- **2325:**
  - L6, L15, L35 and L47 were checked and are true.
  - L34, the compose cases, is not reproduced (no docker); it fits C4, so it is not named.
  - L53 is now known: Note G454-2325-3.

## B2. Closing words
I grepped the 12 keywords next to `KS-n`, `#n`, `owner/repo#n` or a GitHub/Linear URL, in each body, title and commit message: 0 hits. Planted control (`Resolves KS-9999` on a copy): 1 per PR.

Every bare keyword I found in context is harmless: `--prefix`, the word `completes.` (2324 L34), or the card id `…-ci-jobs-fix-1208` (2324 L1, 2325 L4). The card id has no ticket after "fix": confirmed.

At-signs: 0 in bodies and titles. 1 per commit message, the `Co-Authored-By` noreply email, which is not a mention (Note).

The repo squash setting is COMMIT_OR_PR_TITLE plus COMMIT_MESSAGES. **Squash messages to use:**
- `Refs KS-2449: generate originate's Prisma client in Code Security Gates (#2324)`, body `Refs KS-2449`.
- `Refs KS-2451: seed the k6 run accounts and install the shared lint rules in CI (#2325)`, body `Refs KS-2451`.

## B3. The two together
`git merge-tree --write-tree --merge-base develop` with both heads: rc 0, no conflicts, the same tree ec3175cc in both orders.
- Against develop, the tree differs by exactly +9 in pps and +7 in psg.
- Against each single merge, it differs only by the other PR's file.

Order changes neither effect.

## THE HOOKS
Both seats say the pre-push hook printed nothing. That is not a pass. The gate ran no hook.

## NOT TESTED
- Whether the runner fetched schema-engine.
- generate with `PRISMA_SCHEMA_ENGINE_BINARY` set.
- The owner and mode of `smoke-k6.log`.
- slot-required and the child's two failures, by execution.
- C 78th's compose cases A-D.
- The Linear owners: KS-2405, KS-2211, KS-2450.
- Any push to develop.

## FINDINGS
- **G454-2324-1 (Note).** Same-host engine fetch, unverified: `pr-security-gates.yml:110-113`, via prisma 7.8.0. It does not block because the token is read-only, the job has no secrets, a fresh download is never executed, and the image build already uses this path. Follow-up: measure generate with `PRISMA_SCHEMA_ENGINE_BINARY` set, or pin the engine's sha256 in the repo. Evidence: code read.
- **G454-2324-2 (Low).** U 42nd's READY mail cites `job_147198382587.log` as holding the ks1560 got-value, but that log shows 15/0 (L1654). The value is real at 146942819254 L1421. Low because the pointer is stale while the claim stands. No PR change. Evidence: log read.
- **G454-2324-3 (Note, for KS-2405).** Hypothesis, NOT TESTED: `links_jq` pipes into `grep -q` under `set -o pipefail` (ks1560 L17, L45-48). An early grep exit can SIGPIPE `sed`, failing a file that really links. That fits the offender set changing from run to run.
- **G454-2324-4 (Note).** `pr-security-gates.yml` has no `permissions:` block and relies on the repo default. Pre-existing.
- **G454-2324-5 (Note).** The lock entries for `prisma` and `@prisma/engines` have no `integrity` (380 of 1949 entries carry one). Pre-existing.
- **G454-2325-1 (Note).** Ticket to file: the k6 upload EACCES (C5a).
- **G454-2325-2 (Note).** Ticket to file: slot-required. Smallest fix: clear `CI` before the first cell (`beforeEach`).
- **G454-2325-3 (Note).** Body L53 is stale. Body edits are not in scope.
- **Both (Note).** The `Co-Authored-By` email's at-sign goes into the default squash text. Use B2's squash messages.

## NOT IN SCOPE
- Fixing anything.
- The EACCES and slot-required tickets (Wednesday routes them).
- KS-2450, KS-2405, KS-2211.
- PR body edits, including U 42nd's unposted comment.
- Linear state.

## PROVENANCE
- Heads, bodies, files, commits | GET `pulls/2324`, `pulls/2325` and their `/files` and `/commits` | read Tue  8 Dec 2026 23:53:41 UTC and Wed  9 Dec 2026 00:03:03 UTC
- Develop 22134757 | GET `git/ref/heads/develop`, plus a fetch | the same two reads
- Job logs 147904973062, 147871545481, 147909366377, 147909366429, 147874213594, 147874213454, 147124228217, 146942819254, 147907006622 | GET `actions/jobs/<id>/logs` | read Tue  8 Dec 2026 23:57:04 UTC to Wed  9 Dec 2026 00:03:11 UTC
- Workflows, compose files, locks, tests | `git show` in `_work/g454-clone` (copied from gate 453, then fetched) | read from Tue  8 Dec 2026 23:54:21 UTC
- Prisma 7.8.0 code | gate 453's `_work/g453-head`, read in place | read from Tue  8 Dec 2026 23:55 UTC
- Job list behind the earlier got-values | U 41st `evidence/csg_scan.json` | read Tue  8 Dec 2026 23:58 UTC

## FIRST-ATTEMPT HARNESS FAULTS
1. The zsh hook refused an `=====` separator; I used `-----` instead.
2. The no-cd hook refused `git -C "$C"` fetch and merge-tree, reading the variable as outside the lane; I reran them with the literal lane path.
3. `gh api …/logs` refused terminal escapes (rc 1, 0 lines); I reran with `--allow-escape-sequences`, writing to files.
4. ugrep hit its complexity limit on the minified bundle; I switched to `/usr/bin/grep`.
5. An inline jq filter failed with zsh "bad substitution"; I moved it to `_work/g454_ox.jq`.
6. A first `grep -c 'Generate originate'` gave 0/0, a failed control (the log shows the run line, not the step name); I redid it with a positive control.

## WRITES OUTSIDE THE LANE
One: `/private/tmp/claude-501/s/045315558774/scratchpad/g454_grep1.txt`, in the session scratchpad, holding an empty grep error. Nothing under `!CODING`. The fetch and merge-tree wrote only inside `_work/g454-clone`.
