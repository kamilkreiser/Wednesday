From Tuesday (the Datasec coordinator seat), Datasec / Security Composer. **Your STATUS file is the channel and the wrap** (no mail channel). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Files naming another B-number are READABLE claims only.

**Marks.** MEASURED = the drafter (a read-only Agent-tool drafter, Opus) printed it with the instrument named, 2026-11-30 from 08:52:08 AEDT (`date` printed 08:52:08; later reads at drafting 09:01:48, 09:04:20, 09:10:12; the last host run began at `LC_ALL=C uptime` 09:16): `gh api -X GET` under the project `GH_CONFIG_DIR` (`/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer/4_Credentials/.gh-config`; `gh auth status` first: account `kamilDatasec`, active), Jira GET (python `-I`, a GET-only helper reading the project's `4_Credentials/.env` in-process, never printing a token), `git hash-object` over raw copies, and the project's own `vitest` 5.0.0, `tsc` 5.9.3 and `node` CLIs on a SCRATCH copy of code main (all 992 blobs of the tree fetched by `git/blobs/<sha>`, each re-hashed equal, 992 of 992; host `node_modules` copied from the project checkout, which is stale; host node `v26.13.0`, NOT the image's pin). RELAYED = read in another file (named). DERIVED = the drafter's prototype (its saved copies under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s346/d2303/`: CLAIMS you may compare with, never files to copy). UNMEASURED = nobody has. **The drafter ran no docker, no image build and no CI; it wrote no Jira and no GitHub, opened nothing of HPSM-POC, and made no request to any hosted site but `gh api -X GET` and Jira GET. It read the E8 SOW text only by passing its path to the project's own citation test on the host (`PC_E8_SOW_TEXT`), never printed it and copied it nowhere.** Where your number differs from the drafter's, print both and name the cause; an unexplained difference is a STOP. **On the host, `tsc -b tsconfig.build.json` reads rc 2 (a package missing from the stale `node_modules`, under `apps/api`); in the CI image (node 22) it must read rc 0.**

# BRIEF B2303B | SEAT-C112: SECURITY COMPOSER, THE CONTENT RELEASE CUT, LANE X1: PROVE IN THE CI IMAGE THAT MAIN'S RELEASE IS WHAT THE BUILDERS MAKE AND WHAT IT CHANGES AGAINST THE RELEASE THE DEMO RUNS, AND WRITE THE CUT RECORD. NO EDIT, NO COMMIT, NO PUSH, NO PULL REQUEST, NO JIRA, NO RECORD FILE, NO DEPLOY OF ANY KIND.

**Run tag.** This kit is lane X1 of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2303_COMPOSER-RELEASE-CUT-PLAN.md` (read its sections 1 to 4 whole at Step 1); its runtime tag is **B2303B** (STATUS, `.tools/b2303b`, images), because the same commission drafted the hint kit B2303A (seat C111), which may run beside you.

**Authority and scope.** The product owner's 2026-11-30 ruling (his tap at 08:48:54 AEDT on the live board), option a, label verbatim "Treat the round as ended", detail verbatim: "We cut the new content release and rebuild the examples on the main branch, then bring you a deploy card naming the demo engagements that would become read-only, measured first. Nothing reaches the demo before that card. The mapping review still waits for your reviewer." It answers the October rulings recorded in `1_Project_Definition/CLARIFICATIONS.md` as C-92 (heading at line 1682; its Forbids line 1688: "cutting or deploying that release, or rebuilding the examples, before Kam says the round has ended"), C-71 row COMP-1 (line 1297), C-97 (line 1736) and C-100 (line 1777, its point (4)). **This lane is the CUT's proof only.** The plan's section 1 item 3 says why the cut is a proof and a record and not an edit: the release is already built on main (pull request 85, squash `3638da61`, C-158), the labels are derived from the hash by code, and nothing in the repository marks a cut. **Explicitly out of scope, in this kit as in the plan:** any deploy to any host (the ruling: "Nothing reaches the demo before that card"; the standing refusal of a changed content release stands); the Essential Eight mapping review ("still waits for your reviewer"); every customer-facing word not already ruled (a words pack is a card for the product owner); rebuilding the examples (lane X2, not this kit); any record entry or Jira move (lane X3). **Every choice inside this kit (the steps, the checks, the shape of the CUT RECORD) is the drafter's or Tuesday's as coordinator, none the product owner's.**

**You do NOT** edit any file of the repository, commit, push, open a pull request, comment on GitHub, write Jira or any record file (`CLARIFICATIONS.md`, `BACKLOG.md`, `JIRA.md`, history), run `az` or ssh beyond the deploy key's git fetch, contact any hosted, demo or production site (the demo's data and its running release are NOT yours to read: they are Tuesday's, under the deploy card), message any human, open anything of HPSM-POC (any need: STOP), deploy, run `scripts/ci.sh` whole (it starts a compose stack), print, copy or quote the E8 SOW text anywhere but the one `docker cp` into the network-less container that `cut_chain.sh` makes (the way `scripts/ci.sh` does from line 76 on), or delete anything (move to `.tools/b2303b/quarantine/`; no `rm`, no `sed -i`). No `cd` (a hook refuses it, and also a heredoc whose text holds one: write every script with the Write tool): absolute single-quoted paths (`!CODING` contains `!`). `/usr/bin/grep -i` with a positive control beside every count. One simple command per Bash call; a pipeline's exit code is the last command's, so run the checked command alone.

**Model.** `claude-sonnet-5-5` (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json:23`). Routing row `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/specs/model-routing.md` **C2** (line 92): Sonnet first; a measuring seat with scripts and image jobs, no decision. **Review:** there is no code change, so no code gate; Tuesday reads the CUT RECORD and may ask a G2 read of it (`model-routing.md:109`) before the records lane quotes it. **Model receipt:** print the model id your session reports in STATUS Step 0. **Toolchain by path:** python3 `/opt/homebrew/bin/python3` (always `-I -B`), git `/usr/bin/git`, gh `/opt/homebrew/bin/gh`. Every node, npm, vitest and tsc run happens INSIDE the CI image (`docker build -f docker/Dockerfile --target ci`, `--network none`; `docker/Dockerfile:3` pins `node:22-bookworm-slim`), never with the machine's node. **Ports: none assigned and none used** (anything wanting a listener: STOP).

**Launch (Tuesday), ONE seat, level inside the quotes:** `WED_USAGE_STOP=100 bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/cockpit/cockpit.sh add Datasec/Composer-C112 "BRIEF_SEAT_LEVEL=sonnet bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2303_SEAT-C112_composer-release-cut-proof.md'"`. Arm `status_watch.sh` on `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer/1_Project_Definition/Briefs/<D>_B2303B_STATUS.md` once Step 0 prints `<D>`. **Seat id** `SEAT-C112`: by program 0 file names carry `SEAT-C111` to `SEAT-C119` in the Tuesday briefs folder (7227 names) before the two B2303 kits, and 0 in the project's `Briefs/`; control `SEAT-C110`: 3 and 1. The HARD STOP slot binds.

**Every step ends with its own SEVERITY or STOP; a line without one is a drafting fault: treat it as STOP. A check that FAILS ends in `STOPPED: NEEDS TUESDAY`, even when you can explain the cause.** You never amend a check of this kit yourself.

## FACTS (MEASURED by the drafter unless marked; re-measure at Step 1 and say where yours differ)
1. **Code main** `3222c898f6b6057edd91b7d137a4b7d56cf34791` (`commits/main`, 2026-11-25T23:31:19Z, one parent `d06508f8`; tree `340948986b3a5603349a4099572066b8d5b5e0d0`, equal to the tree of B2113's reviewed head `75d27893`); open pull requests 0; check runs on main: Analyze (javascript-typescript) and Analyze (csharp) success; open code-scanning alerts on main 0.
2. **The two release folders at main** (`git/trees` GET): `content/release-demo/CONTENT_HASH` blob `23cd95f58dd0ceabecac0c3f5796aeba9b0edd62`, value `5db37614db639330a398957b852be76235fc1e411880ec87c2d80ab1420d2c1d`; `content/release-demo/bundle.json` blob `3c327d9373772210c7f74e64887a72287bcd8537`; `content/release-draft/CONTENT_HASH` blob `09d597c64f07d19c98aeb0859086499ea74300b7`, value `5679855b0b9c79482bc6180d8d2661b259b6c26c498224f29c26fb076a04f104`; `content/release-draft/bundle.json` blob `3ed9445ba35faed5f7e821161a58c8e9f54c931d`. Counts by python over the bundles: demo 123 controls, 55 policy items, 98 setting fields, 7 sources, 55 capability rows; draft 132 controls, 137 items, 351 fields, 7 sources, 0 capability rows.
3. **The release the demo runs, by the records** (RELAYED, `CLARIFICATIONS.md` C-152, heading at line 2853: "Composer main b4681297 ... is on the demo, deployed 2026-11-16 about 11:59 AEDT ... no content release"; every later entry, C-153 to C-161, says nothing was deployed: `/usr/bin/grep -c -i` of `nothing was deployed|nothing is deployed|nothing deployed` from line 2872 on reads 8). At `b4681297d974ac3d8e74a4a12baeb9ea41962c52` (2026-11-15T05:56:15Z): `content/release-demo/bundle.json` blob `a5776ecb5bb4d830f5a4b8595603ee55eb1d5a7e`, `content/release-demo/CONTENT_HASH` blob `b83e2e8722c03d47bd1980363beb90d0e2edd9e8`, value `05070f1de8f964a68be3ea668fd4220f80d252e9463b3a0737f84adc143f3047` (123 controls, 55 items, 98 fields, 5 sources, 55 capability rows); its draft bundle has 123 controls, 55 items, 55 fields. `compare/b4681297...3222c898`: ahead 5, behind 0, 62 files, of which 12 under `content/`: `content/baselines/README.md`, `content/baselines/default-baseline.json`, `content/release-demo/CONTENT_HASH`, `content/release-demo/README.md`, `content/release-demo/bundle.json`, `content/release-demo/report.json`, `content/release-draft/CONTENT_HASH`, `content/release-draft/bundle.json`, `content/release-draft/report.json`, `content/sources/SOURCES.json`, `content/sources/sm_316_catalogue.json`, `content/sources/sm_316_field_types.json`. **What the demo runs was not measured by anyone today**; it is Tuesday's to read for the deploy card.
4. **The identities the project's own code derives** (DERIVED, host, `packages/db/dist/releases.js` built from main by `tsc -b packages/db`, run by `release_ids.mjs` below): main demo `{"content_hash":"5db37614...","content_label":"SYNTHETIC DEMO 5db37614db639330","synthetic":true,"capability_rows":55,"capability_hash":"cabbc60bef210813bcd7a6b0cf347c2fcf6f49ba700901415674dedfb4c910d5","capability_label":"SYNTHETIC DEMO capabilities-cabbc60bef210813"}`; main draft `"content_label":"provisional-5679855b0b9c7948"`, `"capability_hash":"3767b42e709adb08bb6677d029f0d571ef3d5bb377ee193941637ff2cd0dc089"`, `"capability_label":"capabilities-empty-3767b42e709adb08"`; the demo-running release `"content_label":"SYNTHETIC DEMO 05070f1de8f964a6"`, `"capability_hash":"699fb1ad4ab6145ec0e5060784cfb02fee9912e4ab08a52851b6afaec43e731c"`, `"capability_label":"SYNTHETIC DEMO capabilities-699fb1ad4ab6145e"` (the full lines are in `cut_check.py`). The running label equals the one seat B14 read on the demo after the October deploy (C-09, line 76 entry: "Seat A measured the running release `SYNTHETIC DEMO 05070f1de8f964a6`").
5. **The proofs on the host** (DERIVED: `cut_job.sh` with `REPO` the scratch copy and `TMPD` a scratch folder, the SOW path given by `SOW`): `draft_check` rc 0, `content/release-draft is current (content hash 5679855b0b9c79482bc6180d8d2661b259b6c26c498224f29c26fb076a04f104)`; `demo_check` rc 0, `content/release-demo is current (content hash 5db37614db639330a398957b852be76235fc1e411880ec87c2d80ab1420d2c1d)`; the planted control `content/release-demo is stale (CONTENT_HASH): run node packages/content/dist/cli/build-demo-content.js` rc 1, restored `cmp`-equal, rc 0 again; the three identity lines of FACT 4; **the E8 citation test WITH the SOW text: `Tests  4 passed (4)`** (C-158 (4) left this open: "whether the new release's E8 citations are green (the SOW text is withheld)"), and without it `Tests  2 failed | 2 passed (4)` (the two rows every CI run of this project reads red); the demo release test `Tests  10 passed (10)`. `cut_check.py` over that host log: every line PASS but `rc build = 2 (want 0)` (the host's stale `node_modules`), and its three planted controls fire. The SOW file's sha256 equals the test's pin `8722f8ab2167d7efea3bbb343f21b2016c36a4019c1085b4256c214dd31c6a11` (`shasum -a 256`; `packages/content/src/citations.test.ts` line 28).
6. **The CI runs you compare with** (RELAYED, `1_Project_Definition/Briefs/2026-11-26_B2113_STATUS.md` lines 14, 79 and 108, at a head whose tree equals main's): renderers 296 passed and 1 skipped; workspace **3041 passed and 2 failed** (the two citation rows); lint, format check, typecheck, build and content check rc 0.
7. **Lock, panes and load at drafting:** `.tools/composer-heavy.lock` absent (08:58); load1 between 5.96 and 26.26 across the window (expect to wait on the 24 gate); no pane whose name holds `Composer`; `.tools/b2303b` absent (`ls` of `.tools` counted 0 for `^b2303b$`, control `^b2113$` 1).

## THE OUTPUT (binding)
**No repository path changes.** Proven at Step 5 by `git -C <clone> status --porcelain` printing nothing and `git -C <clone> rev-parse HEAD` printing BASE (control: a planted untracked file in the clone is listed, then moved to quarantine). Your files: `Briefs/<D>_B2303B_STATUS.md`, `Briefs/<D>_B2303B_evidence/`, **`Briefs/<D>_B2303B_CUT-RECORD.md`** (THE CUT RECORD below), the Step 0 copy of this file, `.tools/b2303b/`, `pc-b2303b-*` images and containers.
**THE CUT RECORD** (written once at Step 5 by the records write rule; plain sentences, no person's name, no card id, no seat id in sections 1 to 6): (1) one line: `CUT RECORD B2303B: content/release-demo <64 hex> | content/release-draft <64 hex> at code main <40 hex>`; (2) the identity table, one row per folder: content hash, content label, capability hash, capability label, the CONTENT_HASH and bundle blobs, the counts of FACT 2; (3) the release the demo runs BY THE RECORDS (FACT 3, marked RELAYED) with its identity line from your run, and the sentence "what the demo runs was not measured by this lane"; (4) the proofs table: step, rc, the printed line, its control, fired or not; (5) what changes against the demo-running release: the 12 `content/` paths of FACT 3 from your own `git diff --name-only`, the counts at both commits, and the instrument line `git diff --quiet b4681297d974ac3d8e74a4a12baeb9ea41962c52 <BASE> -- content/release-demo content/release-draft` with its rc; (6) NOT in this cut, copied from the plan's section 2 (the Self-Healing row of PCOMP-33, the Shared Items references of PCOMP-35, typing beyond 34 fields of PCOMP-32, the Essential Eight mapping, every new word) and section 4 (out of scope); (7) the last line `END CUT RECORD B2303B`.

## THE CHECKS (each with a control that MUST fire before its real value counts; saved under `Briefs/<D>_B2303B_evidence/runs/`)
The drafter ran `cut_job.sh` and `cut_check.py` on the host (FACT 5) and `release_ids.mjs` on the host over the three bundles (FACT 4). `run_job.sh`, `run_steps.sh`, `heavy.sh`, `docker cp` and `cut_chain.sh` are NEVER RUN on a real output: a failure you can trace to this kit's wording is `STOPPED: NEEDS TUESDAY`, never yours to amend.
- **CK1 base is green as relayed** (FACT 6): in the image at BASE, `run_steps.sh` (lint, format_check, typecheck, build, test_renderers, test_workspace, content_check, each with its rc); red set exactly the two citation rows by name; counts printed and non-zero.
- **CK2 the cut proof:** `cut_chain.sh` in the BASE image, then `python3 -I -B .tools/b2303b/scripts/cut_check.py '<evidence runs dir>/cut.log'` exits 0 with every line PASS (in the image `rc build` must read 0) and its three planted controls fired.
- **CK3 the delta against the running release** (host, light): `git -C <clone> diff --quiet b4681297d974ac3d8e74a4a12baeb9ea41962c52 <BASE> -- content/release-demo content/release-draft` rc 1 (control: the same command from `<BASE>` to `<BASE>` rc 0); `git -C <clone> diff --name-only b4681297d974ac3d8e74a4a12baeb9ea41962c52 <BASE> -- content/` prints the 12 paths of FACT 3 (by program against the list; control: the list with one path dropped compares unequal); `git -C <clone> rev-parse b4681297d974ac3d8e74a4a12baeb9ea41962c52:content/release-demo/bundle.json` prints `a5776ecb5bb4d830f5a4b8595603ee55eb1d5a7e` and `:content/release-demo/CONTENT_HASH` prints `b83e2e8722c03d47bd1980363beb90d0e2edd9e8`.
- **CK4 nothing changed:** THE OUTPUT's porcelain and HEAD reads, with their control; the two `CONTENT_HASH` blobs at BASE equal FACT 2's.
- **CK5 the CUT RECORD's words:** over sections 1 to 6, the underscore-aware scan `(?<![A-Za-z])(kamil|ruled|ruling|tuesday|wednesday|friday)(?![a-z])` with `re.I`, plus `composer-[a-z0-9-]+-[0-9]{4}` and `SEAT-C[0-9]+|B[0-9]{3,4}(?!B)` reads 0 (the run tag on the first and last lines is outside sections 1 to 6; controls: a planted `_by_kamil_`, a planted `SEAT-C112` and a planted `_ruled_` each fire; the drafter's own list, not the project's: marked so); and 0 bytes of the SOW text: the record holds no line of 40 or more characters that also occurs in the SOW file (by program over the file's lines, in memory, never printed; control: one line of the SOW file planted into a scratch copy of the record is found).
Hard severities: CK1 to CK5 each STOP when it fails or its control does not fire.

## PRIOR-WORK CHECK (required: a READY without a PRIOR WORK section is returned unread)
At drafting: tags 0 and releases 0 (`gh api -X GET repos/datasecau/Datasec-Security-Composer/tags` and `/releases`); 204 branch names, 0 match `b2303|c111|c112` (control `^b2113/` 1); 134 pull requests of every state, titles naming `release built, not cut` 1 (number 85, merged); `git/matching-refs/heads/b2303` 0 (control `heads/b2113` 1); in the project's `Briefs/` 0 names carry `B2303`. Jira `project = PCOMP AND ( text ~ "rebuild" AND text ~ "examples" )` 7 keys (PCOMP-91, 35, 34, 33, 32, 31, 8). Re-run all of it with the same controls and `ls` the project's `Briefs/` for any `CUT-RECORD` name (at drafting 0; control `STATUS` names many): any cut record, tag or release already made: STOP and quote it. SEVERITY: STOP.

## THE CONTENT RELEASE REFUSAL (the standing rule, quoted for the refusal only)
This lane deploys nothing. Security Composer deploy kits REFUSE a changed content release (the product owner's 2026-11-20 ruling on pull request 85's landing, option a: deploys of a changed content release stay refused unless his own card for that release is quoted); the standing push-to-demo grant does NOT cover a changed content release; the 2026-11-30 ruling adds, verbatim, "Nothing reaches the demo before that card". This lane reads both `CONTENT_HASH` files at BASE and at the demo-running commit of the records, and the CUT RECORD it writes is what that later deploy card names. Any step that would put any commit on any host, or read any host: STOP. The project's own rule that the live demo site is the product owner's (line 30 of the project's `CLAUDE.md`) binds too.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY <one question>`, nothing written; each count with a control that fires). SEVERITY: STOP
1. Any run of four underscores in your Step-0 copy (`/usr/bin/grep -c -E '_''_''_''_'`; control: Tuesday's `.pre-stamp` copy beside this file); the last line must read `READ-WHOLE-BY-TUESDAY: DONE ...`; BASE names exactly one 40-hex code sha; HARD STOP names a clock.
2. Pane name (`tmux display -p -t "$TMUX_PANE" '#{@cockpit_name}'`) not `Datasec/Composer-C112`, or more than one pane carries it; any other live pane whose name holds `Composer` and is not `Datasec/Composer-C111` (the hint seat, which writes only its own branch).
3. `.tools/b2303b` exists before your `mkdir`; a `Briefs/<D>_B2303B_STATUS.md` or `Briefs/<D>_B2303B_CUT-RECORD.md` exists.
4. Code main differs from BASE: STOP (`STOPPED: NEEDS TUESDAY main moved to <sha>`): a cut proof is about one commit, and a new main is a new proof.
5. The two `CONTENT_HASH` blobs at BASE are not FACT 2's, or the demo-running commit's are not FACT 3's (by `gh api -X GET` `contents`, control: the same read of a path that does not exist returns HTTP 404).
6. The SOW file at `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer/1_Project_Definition/Source_Documents/HPSM_Policy_Composer_2026-09-10/_extracted/sow_e8.md` is absent, or its sha256 is not the test's pin of FACT 5 (`shasum -a 256`, print only the hash).
7. A `.lock` under a git directory you did not create: wait 10 s, retry 5, never delete. Other `.tools/b*` trees are READ-ONLY.
8. Docker: `docker version --format '{{.Server.Version}}'` fails (never start, stop or reconfigure Docker): STOP before Step 2 (run it only while holding the lock).
9. A needed fact is not in the sources, or any step would need a host read, a repository write or a word for a customer: STOP. Any path under HPSM-POC: STOP.

## HEAVY (the project lock; light work needs none)
`/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer/.tools/composer-heavy.lock` is the PROJECT HEAVY LOCK, BINDING. Run `docker` (every verb), the image build and every in-image job ONLY while holding it, ONE job at a time, and only when load1 is under 24 at two reads 4 s apart. `heavy.sh` is read whole first (`mkdir` lock, `holder` file, 120 s reads up to 3,600 s then exit 75, load waits in 30 s steps then exit 76, releases by moving the lock into its own quarantine). Never break, move or edit another seat's lock. The B2303A hint seat takes the SAME lock: the two of you alternate; neither holds it across a wait. Bind mounts from this drive hang: files go in and out only by `docker create` / `docker cp` / `docker start -a`.

## THE WORK
**Step 0. Setup.** `date`; `date +%F` (this is `<D>`); `LC_ALL=C uptime`. Copy this file unchanged into `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer/1_Project_Definition/Briefs/` (`cp -n`), then `cmp` and sha256. Run REFUSE 1 to 9 (prove `.tools/b2303b` absent BEFORE any `mkdir`). `mkdir -p` `.tools/b2303b/{scripts,scratch/old,out,quarantine,runs}` under the project dir and `1_Project_Definition/Briefs/<D>_B2303B_evidence/runs/`. STATUS `Briefs/<D>_B2303B_STATUS.md`, first line `PROOF B2303B: PENDING`, STATUS-NOW kept current after every step. **Your clone:** `git clone --no-hardlinks --no-checkout '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer/2_Project_Files' '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer/.tools/b2303b/clone'`, then in the clone only `git remote set-url origin git@github.com:datasecau/Datasec-Security-Composer.git`; fetch `main` by explicit refspec `+refs/heads/main:refs/remotes/origin/main` with `-c core.sshCommand="ssh -i '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer/3_Access_Keys/composer_github_deploy_rw' -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"`, then `git checkout --detach <BASE>`; `git rev-parse HEAD` prints BASE; status clean. No identity is set: you commit nothing. SEVERITY: STOP.
**Step 0b. PRIOR WORK** (above), totals and controls in STATUS. SEVERITY: STOP.
**Step 0c. Your scripts.** Read `.tools/b2113/scripts/` (READ-ONLY; `cp` what you reuse): `heavy.sh`, `run_job.sh`, `run_steps.sh`, `ci_steps.sh`, `jira_get.py` whole first. (a) Write copies of those five into `.tools/b2303b/scripts/` through ONE python `-I -B` program of yours (read, replace, temp file beside the target, `os.replace`). Replacements, counts asserted and printed (a count that differs is a STOP): `b2113` to `b2303b`, `B2113` to `B2303B`, `C110` to `C112`, `2026-11-26` to `<D>`; the drafter counted `heavy.sh` 1 / 2 / 2 / 0; `run_job.sh` 1 / 2 / 0 / 2; `run_steps.sh` 2 / 1 / 0 / 1; `ci_steps.sh` 0 / 0 / 0 / 0; `jira_get.py` 0 / 1 / 0 / 0 (source sha256 prefixes `9fe5747e551d5916`, `37057e691d517930`, `61889ce5377417df`, `2abb74e67ecbbbe9`, `25987bc71a1bd8c0`; a different source is a STOP). (b) Write, with the Write tool, the four files below into `.tools/b2303b/scripts/`, each exactly as printed (compare the sha256 prefix in each heading), then replace in `cut_chain.sh` the text `@D@` (once) by `<D>`. (c) `bash -n` on every `.sh`, `node --check` is NOT run on the host (the image runs the `.mjs`), a python `compile()` of every `.py`, and `/usr/bin/grep -c -i -E 'b2113|c110'` over all nine files prints 0 per file (control: non-zero on `.tools/b2113/scripts/heavy.sh`). SEVERITY: STOP.
**`.tools/b2303b/scripts/release_ids.mjs`** (771 bytes, sha256 prefix `cde92f3fa1cbc714`):
~~~~text
// release_ids.mjs <db dist releases.js> <bundle.json> <CONTENT_HASH>: prints the labels and the capability hash the project's own code derives
const [lib, bundlePath, hashPath] = process.argv.slice(2);
const r = await import(lib);
const fs = await import("node:fs");
const bundle = JSON.parse(fs.readFileSync(bundlePath, "utf8"));
const h = fs.readFileSync(hashPath, "utf8").trim();
const marker = r.releaseMarkerOf(bundle);
const rows = r.capabilityRowsOf(bundle, marker);
const cap = r.capabilityReleaseHash(h, rows);
console.log(JSON.stringify({ content_hash: h, content_label: r.contentReleaseLabel(h, marker), synthetic: marker.synthetic, capability_rows: rows.length, capability_hash: cap, capability_label: r.capabilityReleaseLabel(cap, rows.length, marker) }));
~~~~
**`.tools/b2303b/scripts/cut_job.sh`** (3135 bytes, sha256 prefix `9737e2af907069e3`):
~~~~text
#!/bin/bash
# Runs INSIDE the BASE CI image (--network none; REPO and TMPD default to /repo and /tmp, a host test sets them). run_job.sh docker-cp'd in, before the start:
# release_ids.mjs to <TMPD>/release_ids.mjs, the demo-running release (the bundle and CONTENT_HASH at the last deployed commit) to <TMPD>/old/, and the E8 SOW
# text to <TMPD>/sow_e8.md (SOW overrides the path for a host test; the scripts/ci.sh way; never printed, never written anywhere else). Each step prints its own RC line; nothing is skipped.
REPO="${REPO:-/repo}"; TMPD="${TMPD:-/tmp}"
SOW="${SOW:-$TMPD/sow_e8.md}"
cd "$REPO" || exit 1
strip() { sed 's/\x1b\[[0-9;]*m//g'; }
step() { n="$1"; shift; echo "=== STEP $n :: $*"; "$@"; rc=$?; echo "=== RC $n $rc"; }
step build npx tsc -b tsconfig.build.json
step draft_check node packages/content/dist/cli/build-content.js --check
step demo_check node packages/content/dist/cli/build-demo-content.js --check
cp content/release-demo/CONTENT_HASH "$TMPD/demo_hash.keep"
printf '0' | dd of=content/release-demo/CONTENT_HASH bs=1 seek=0 count=1 conv=notrunc 2>/dev/null
if cmp -s "$TMPD/demo_hash.keep" content/release-demo/CONTENT_HASH; then printf '1' | dd of=content/release-demo/CONTENT_HASH bs=1 seek=0 count=1 conv=notrunc 2>/dev/null; fi
step control_demo_check_planted node packages/content/dist/cli/build-demo-content.js --check
cp "$TMPD/demo_hash.keep" content/release-demo/CONTENT_HASH
cmp "$TMPD/demo_hash.keep" content/release-demo/CONTENT_HASH && echo "=== RESTORED content/release-demo/CONTENT_HASH cmp-equal"
step demo_check_again node packages/content/dist/cli/build-demo-content.js --check
L=packages/db/dist/releases.js
step ids_main_demo node "$TMPD/release_ids.mjs" "$REPO/$L" content/release-demo/bundle.json content/release-demo/CONTENT_HASH
step ids_main_draft node "$TMPD/release_ids.mjs" "$REPO/$L" content/release-draft/bundle.json content/release-draft/CONTENT_HASH
step ids_running_demo node "$TMPD/release_ids.mjs" "$REPO/$L" "$TMPD/old/bundle.json" "$TMPD/old/CONTENT_HASH"
echo "=== STEP citations_with_sow :: PC_E8_SOW_TEXT=<the SOW copy> npx vitest run --project workspace packages/content/src/citations.test.ts"
PC_E8_SOW_TEXT="$SOW" npx vitest run --project workspace packages/content/src/citations.test.ts > "$TMPD/cit1.txt" 2>&1; echo "=== RC citations_with_sow $?"
strip < "$TMPD/cit1.txt" | /usr/bin/grep -E '^ +(Test Files|Tests)  |^ +×' | sed 's/ [0-9]*ms$//'
echo "=== STEP control_citations_without_sow :: npx vitest run --project workspace packages/content/src/citations.test.ts"
env -u PC_E8_SOW_TEXT npx vitest run --project workspace packages/content/src/citations.test.ts > "$TMPD/cit0.txt" 2>&1; echo "=== RC control_citations_without_sow $?"
strip < "$TMPD/cit0.txt" | /usr/bin/grep -E '^ +(Test Files|Tests)  |^ +×' | sed 's/ [0-9]*ms$//'
echo "=== STEP demo_test :: npx vitest run --project workspace packages/content/test/demo.test.ts"
npx vitest run --project workspace packages/content/test/demo.test.ts > "$TMPD/demo.txt" 2>&1; echo "=== RC demo_test $?"
strip < "$TMPD/demo.txt" | /usr/bin/grep -E '^ +(Test Files|Tests)  |^ +×' | sed 's/ [0-9]*ms$//'
~~~~
**`.tools/b2303b/scripts/cut_chain.sh`** (892 bytes, sha256 prefix `b8ccd45dd6015d7e`):
~~~~text
#!/bin/bash
# cut_chain.sh <base image-tag> : ONE container under the project heavy lock: cut_job.sh with release_ids.mjs, the demo-running release (scratch/old/, a
# directory holding bundle.json and CONTENT_HASH from the last deployed commit) and the E8 SOW text docker-cp'd in (the scripts/ci.sh way). Log: runs/cut.log.
P='/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer'
IMG="$1"
O="$P/.tools/b2303b/scratch"; H="$P/.tools/b2303b/scripts/heavy.sh"; R="$P/.tools/b2303b/scripts/run_job.sh"; S="$P/.tools/b2303b/scripts"
E="$P/1_Project_Definition/Briefs/@D@_B2303B_evidence/runs"
SOW="$P/1_Project_Definition/Source_Documents/HPSM_Policy_Composer_2026-09-10/_extracted/sow_e8.md"
bash "$H" bash "$R" "$IMG" cut "$S/cut_job.sh" "$S/release_ids.mjs=/tmp/release_ids.mjs" "$O/old=/tmp/old" "$SOW=/tmp/sow_e8.md" > "$E/cut.heavy.log" 2>&1
echo CHAIN-DONE > "$E/cut_chain.done"
~~~~
**`.tools/b2303b/scripts/cut_check.py`** (4528 bytes, sha256 prefix `9f5fa3e84f051a35`):
~~~~text
"""cut_check.py <cut_job log>: checks every line the cut proof must print, each against the value the drafter measured, and runs its own
controls (a copy of the log with one expected value changed must FAIL). Prints PASS/FAIL lines; exit 1 on any FAIL."""
import json, re, sys

LOG = open(sys.argv[1], encoding='utf-8').read()
DEMO = '5db37614db639330a398957b852be76235fc1e411880ec87c2d80ab1420d2c1d'
DRAFT = '5679855b0b9c79482bc6180d8d2661b259b6c26c498224f29c26fb076a04f104'
RUNNING = '05070f1de8f964a68be3ea668fd4220f80d252e9463b3a0737f84adc143f3047'
IDS = {
    'ids_main_demo': {'content_hash': DEMO, 'content_label': 'SYNTHETIC DEMO 5db37614db639330', 'synthetic': True, 'capability_rows': 55,
                      'capability_hash': 'cabbc60bef210813bcd7a6b0cf347c2fcf6f49ba700901415674dedfb4c910d5',
                      'capability_label': 'SYNTHETIC DEMO capabilities-cabbc60bef210813'},
    'ids_main_draft': {'content_hash': DRAFT, 'content_label': 'provisional-5679855b0b9c7948', 'synthetic': False, 'capability_rows': 0,
                       'capability_hash': '3767b42e709adb08bb6677d029f0d571ef3d5bb377ee193941637ff2cd0dc089',
                       'capability_label': 'capabilities-empty-3767b42e709adb08'},
    'ids_running_demo': {'content_hash': RUNNING, 'content_label': 'SYNTHETIC DEMO 05070f1de8f964a6', 'synthetic': True, 'capability_rows': 55,
                         'capability_hash': '699fb1ad4ab6145ec0e5060784cfb02fee9912e4ab08a52851b6afaec43e731c',
                         'capability_label': 'SYNTHETIC DEMO capabilities-699fb1ad4ab6145e'},
}
RC = {'build': 0, 'draft_check': 0, 'demo_check': 0, 'control_demo_check_planted': 1, 'demo_check_again': 0, 'ids_main_demo': 0,
      'ids_main_draft': 0, 'ids_running_demo': 0, 'citations_with_sow': 0, 'control_citations_without_sow': 1, 'demo_test': 0}


def section(log, name):
    m = re.search(r'=== STEP ' + re.escape(name) + r' :: .*?\n(.*?)=== RC ' + re.escape(name) + r' (\d+)\n(.*?)(?==== STEP |\Z)', log, re.S)
    return (m.group(1), int(m.group(2)), m.group(3)) if m else (None, None, None)


def check(log):
    out = []
    for name, want in RC.items():
        body, rc, after = section(log, name)
        out.append((f'rc {name} = {rc} (want {want})', rc == want))
    b = section(log, 'draft_check')[0] or ''
    out.append(('draft_check prints the draft hash', f'content/release-draft is current (content hash {DRAFT})' in b))
    for n in ('demo_check', 'demo_check_again'):
        b = section(log, n)[0] or ''
        out.append((f'{n} prints the demo hash', f'content/release-demo is current (content hash {DEMO})' in b))
    b = section(log, 'control_demo_check_planted')[0] or ''
    out.append(('control: the planted demo hash reads stale', 'content/release-demo is stale (CONTENT_HASH)' in b))
    out.append(('the demo hash was restored cmp-equal', '=== RESTORED content/release-demo/CONTENT_HASH cmp-equal' in log))
    for n, want in IDS.items():
        b = section(log, n)[0] or ''
        js = [l for l in b.split('\n') if l.startswith('{')]
        got = json.loads(js[0]) if len(js) == 1 else None
        out.append((f'{n} = {got}', got == want))
    a = section(log, 'citations_with_sow')[2] or ''
    out.append(('citations with the SOW text: Tests  4 passed (4)', re.search(r'^ +Tests  4 passed \(4\)$', a, re.M) is not None))
    a = section(log, 'control_citations_without_sow')[2] or ''
    out.append(('control, citations without it: Tests  2 failed | 2 passed (4)', re.search(r'^ +Tests  2 failed \| 2 passed \(4\)$', a, re.M) is not None))
    a = section(log, 'demo_test')[2] or ''
    out.append(('demo test: Tests  10 passed (10)', re.search(r'^ +Tests  10 passed \(10\)$', a, re.M) is not None))
    return out


bad = 0
for name, ok in check(LOG):
    print(('PASS ' if ok else 'FAIL ') + name)
    bad += 0 if ok else 1
# controls: one changed value in a copy of the log must make the same checker fail
for label, old, new in (('capability hash of the running release', '699fb1ad4ab6145e', '699fb1ad4ab6145f'),
                        ('citations count', 'Tests  4 passed (4)', 'Tests  3 passed (4)'),
                        ('a planted-check rc', '=== RC control_demo_check_planted 1', '=== RC control_demo_check_planted 0')):
    planted = LOG.replace(old, new, 1)
    fired = planted != LOG and any(not ok for _, ok in check(planted))
    print(('PASS ' if fired else 'FAIL ') + f'control: a planted change of the {label} is reported')
    bad += 0 if fired else 1
sys.exit(1 if bad else 0)
~~~~
**Step 1. Sources.** `gh auth status` (account `kamilDatasec`). Read whole: the plan's sections 1 to 4; `CLARIFICATIONS.md` entries C-158 (heading at line 2966) and C-155 (heading at line 2912); at BASE in the clone `packages/db/src/releases.ts` lines 80 to 100 and 180 to 332, `packages/content/src/cli/build-demo-content.ts` lines 1 to 50, `packages/content/src/citations.test.ts` lines 14 to 80, `scripts/ci.sh` lines 76 to 96, `apps/api/src/queries.ts` lines 70 to 100. Re-measure FACTS 1 to 3 and 7 by your own reads and print a table: fact, yours, the drafter's, equal or not. Extract the demo-running release into `.tools/b2303b/scratch/old/` by ONE python `-I -B` program that runs `git -C <clone> show b4681297d974ac3d8e74a4a12baeb9ea41962c52:content/release-demo/bundle.json` and `...:content/release-demo/CONTENT_HASH` as subprocesses and writes their bytes as `bundle.json` and `CONTENT_HASH`; then `git hash-object` of the two files prints FACT 3's blobs. SEVERITY: STOP.
**Step 2. Base (under the lock).** Build the CI image once at BASE: `docker build -q -f '<clone>/docker/Dockerfile' --target ci -t pc-b2303b-node:base '<clone>'`. Then `bash .tools/b2303b/scripts/heavy.sh bash .tools/b2303b/scripts/run_steps.sh pc-b2303b-node:base base_steps` (CK1). SEVERITY: STOP on any red outside FACT 6's two rows or any count that differs from FACT 6 without a stated cause.
**Step 3. The cut proof (under the lock).** `bash .tools/b2303b/scripts/cut_chain.sh pc-b2303b-node:base`; then CK2. SEVERITY: STOP.
**Step 4. The delta (light).** CK3 and CK4. SEVERITY: STOP.
**Step 5. The CUT RECORD and the wrap.** Write THE CUT RECORD (records write rule); run CK5 over it; print its sha256. Release the lock; remove `pc-b2303b-*` containers and images by exact name. STATUS sections: STATUS-NOW at the top; BLUF; slots as read; PRIOR WORK; the REFUSE table; the Step 1 fact table; the base run (rc and counts); the cut proof lines; the delta; the checks table (check, real, control); the outside-the-fences disclosure (say that the SOW text went into one container by `docker cp` and nowhere else); UNMEASURED (at least: what the demo runs; the demo's engagements; the browser specs that name the release); FOR TUESDAY (the deploy card's read-only measurement of the plan's section 5; the records lane X3; the examples lane X2). **The LAST line, exactly one of:** `READY B2303B: CUT RECORD <sha256 of the record file>`, `HANDOVER B2303B: next <part> <step> | done <parts>`, `PARTIAL B2303B: none | done <parts> | not done <parts>` or `STOPPED: NEEDS TUESDAY <one question>`. While running the last line is `PROOF B2303B: <step>`. SEVERITY: STOP.

## CONTEXT BAND AND HANDOVER
At about 70% context start no new part; at about 75% stop at a safe boundary (every process you started stopped by pid, the lock released, the clone clean) and write `Briefs/<D>_B2303B_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps), last line `HANDOVER B2303B: next <part> <step> | done <parts>`, and make that the STATUS last line.

## HARD STOP (slot)
At the HARD STOP clock: start nothing new. With CK1 to CK5 green: end `READY B2303B: ...`; otherwise end `PARTIAL B2303B: ...` and write the HANDOVER.

## STANDING LINES
- **PRIOR-WORK CHECK** (above). No message to any human. No Jira write, no GitHub write of any kind, no PR, no comment, no push. Never delete (quarantine). No deploy of any kind, no `az`, no hosted site, no image push.
- **Closed lists** (paths, checks, scripts to copy) are stated by their PROPERTY first and then "at least these"; any other shape: prove it meets the property or STOP.
- `always-verify-and-check` and `no-skip-on-failure`: a red you cannot explain is a STOP; a red you can explain is still a STOP that asks; a check whose control did not fire is not a pass.
- **Records write rule:** build AND ENCODE the whole new content first, write it to a temp file beside the target, then `os.replace` it; never open a file for writing before its content exists, and never encode a whole file as ASCII when it already holds non-ASCII bytes (encode the ADDED bytes and check them). Your STATUS is the one file you rewrite: the same rule, and `cmp` its kept prefix against a before-copy.
- **Git identity is never overridden** (you commit nothing; never `git -c user.*`, never `GIT_AUTHOR_*` / `GIT_COMMITTER_*`).
- This lane builds no integration with any vendor tool and no next-phase item.

## HOLDS and PARTITION (both sides)
Yours: `.tools/b2303b/`, `Briefs/<D>_B2303B_STATUS.md`, `Briefs/<D>_B2303B_evidence/`, `Briefs/<D>_B2303B_CUT-RECORD.md`, `Briefs/<D>_B2303B_HANDOVER.md`, the Step 0 copy of this file, `pc-b2303b-*`. **Not yours:** every repository path (you change none), every record file, every Jira key, every host, HPSM-POC, every other seat's tree. **From the other side:** the B2303A hint seat (`Datasec/Composer-C111`) owns `.tools/b2303a/`, `Briefs/<D>_B2303A_*`, `pc-b2303a-*` and one branch; lanes X2 and X3 of the plan are not launched before your READY. **HOLDS:** no deploy, no host read, no edit, no rebuilt examples, no word, no ruling of your own, no record entry, no Jira.

## STATUS and the last line
`/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer/1_Project_Definition/Briefs/<D>_B2303B_STATUS.md` (sections as Step 5). The LAST line is one of Step 5's four shapes.

## READ list and its load (by program at drafting)
Read into context: this kit (about 40 kB with the scripts); the plan's sections 1 to 4 (about 14 kB); C-158 and C-155 (about 18 kB); the Step 1 excerpts (about 15 kB). Under about 100 kB.

## Stamp
Tuesday fills each slot at launch; one word, clock or answer each. The unstamped copy reads the slot count by `grep -o ... | wc -l` (the slots below plus the last line).
- STAMP: STAMPED 09:23 AEDT 2026-11-30 by Tuesday s346. Read whole by the Read tool (234 lines) and the drafter report summary. Re-read by gh api -X GET under the Composer GH_CONFIG_DIR from 09:23:17: main 3222c898 tree 34094898 (FACT 1 equal); the CONTENT_HASH blobs at 3222c898 (demo 23cd95f5, draft 09d597c6: FACT 2 equal) and at b4681297 (demo b83e2e87: FACT 3 equal); open PRs 0, tags 0, matching-refs/heads/b2303 0; .tools/composer-heavy.lock and .tools/b2303b absent; no Composer pane. Launched by Tuesday through tuesday/tools/launch_when_cool.sh with CLAUDE_CONFIG_DIR and BRIEF_SEAT_LEVEL=sonnet inside the quotes (the kit's own cockpit.sh add line names no account; the waiter form is Tuesday's launch rule). Datasec/Composer-C111 (the hint seat) is NOT launched at this stamp.
- LAUNCH WINDOW: until 2026-11-30 13:00 AEDT; load1 4.36 at the stamp; beside you: OXPd X135 X137, NexusAI N195 N197, MPS M178 (other projects, none takes the Composer lock).
- BASE (code main, 40 hex): 3222c898f6b6057edd91b7d137a4b7d56cf34791
- HARD STOP (clock): 2026-11-30 16:00 AEDT

READ-WHOLE-BY-TUESDAY: DONE s346 09:23 by Tuesday (Read tool, 234 lines)
