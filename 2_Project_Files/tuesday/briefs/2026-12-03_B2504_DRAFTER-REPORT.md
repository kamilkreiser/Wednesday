STARTABLE: YES

# B2504 DRAFTER REPORT: OXPd PR 141 re-scan by one empty commit (seat X203)

Drafter: a read-only Agent-tool drafter (Opus) for Tuesday s366. First `date` printed `Thu  3 Dec 2026 03:17:45 AEDT`; the last `date` before this report printed `Thu  3 Dec 2026 03:26:19 AEDT`.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2504_SEAT-X203_oxpd2-pr141-rescan.md` (115 lines, sha256 `d913aaf9...`), plus its `.measured` sidecar. `stamp_check.py <kit>` exits 0 with 115 claims, 115 measured.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s366/d2504/`, holding seat-tools/ (4 files), controls/ (B2104's `rescan_wait.py`), logs/, gl/, _quarantine/, dynamic-runs.tsv, ci-at-head.yml and fill_sidecar.py.

## BLUF
- **The kit is B2104's form, applied to PR 141.** The seat:
  1. clones with `clone.py seat`;
  2. checks that the branch is `78e7eeec` and main is `8221dd32`;
  3. makes ONE `--allow-empty` commit with the configured identity, message `Re-run code scanning (no change)` plus the attribution line;
  4. proves the tree is `c79fe344...` and the one parent is `78e7eeec`;
  5. pushes by sha once, as a fast-forward, and reads it back;
  6. runs `rescan_wait2.py <sha40> refs/pull/141/head push,pull_request --wait --minutes 60`;
  7. ends `READY B2504: <sha40>`.
- **B2104's `rescan_wait.py` does NOT fit this case.** It prints `RESCAN 78e7eeec...: READY` (rc 0) on today's stuck head, because it never reads the `CodeQL` check-run. `rescan_wait2.py` adds two things:
  - it reads every check-run of the head, and FAILs on any conclusion that is not `success`;
  - it requires exactly ONE `CodeQL` check-run that reads `success`. On a `CodeQL` failure it prints the output title and summary.

  Its controls fired:
  - FAIL at `78e7eeec` (`check-run 143602866287 (CodeQL) neutral`, rc 1);
  - READY at B2104's `29cacd9b` (rc 0);
  - FAIL at `1c7cdbbb` (rc 1);
  - NOT READY when a `workflow_dispatch` run is required (rc 3).
- **Your hypothesis is supported by two measured cases, but it is not proven.**
  - B2104's empty commit `29cacd9b` on PR 53 got its own `dynamic` run. Its `CodeQL` read `success`, and its parent `1c7cdbbb` had ALSO read `CodeQL` `neutral`.
  - PR 96's second head got a second `dynamic` run and `CodeQL` `success`.
- **The mechanism is UNMEASURED.** PRs 137 to 140 had the same order: their `CodeQL` completed about 5 minutes before their csharp analysis was created. They still read `success`. No field of the check-run (`output.text` is null) or of its suite separates them from 141. Census of the heads of PRs 100 to 141: 40 `success`, 1 `failure` (102), 1 `neutral` (141).
- **New measured fact: the runs listing omits a run.** `actions/runs?head_sha=78e7eeec` returned `total_count` 3 at 03:18:56 and again at 03:21:06. It omitted run 46923224489 (your reopen run, `ci` pull_request, `success`, completed 16:19:03Z), which `actions/runs?per_page=8` and its check suite do show. This is why `rescan_wait2.py` also reads check-runs.

## FACTS re-measured (instrument: `gh api -X GET` as kamilDatasec under the OXPd_2 GH_CONFIG_DIR, 03:17:58 to 03:22:42 AEDT)
1. Branch `78e7eeec` (1 row under heads/b25). Main `8221dd32`. PR 141 is open: mergeable true, `unstable`. Tree `c79fe344`, one parent `8221dd32`. Compare against main: ahead 1, behind 0, 6 files.
2. `CodeQL` 143602866287: `neutral`, 15:58:56Z to 15:59:07Z, title `1 configuration not found`, summary naming `/language:csharp`. Suite 126893051722: `rerequestable` false and `runs_rerequestable` false.
3. Analyses on refs/pull/141/head at 78e7eeec: actions 0 and python 0 (both 15:59:04Z), csharp 0 (16:09:28Z). Runs at the head: ci push, dynamic, ci pull_request ×2, all `success`.
4. Branch: 0 ruleset rules and not protected. Main has 4 rules, including `code_scanning` (CodeQL, alerts `errors`, security `high_or_higher`). Default setup is `configured` for actions, csharp and python.
5. ci.yml at the head is 260 lines and the only workflow. It triggers on push `main`/`'b[0-9]*/**'`, on `pull_request` and on `workflow_dispatch`.
6. Prototype in a session-scratchpad clone from `clone.py draft`: `c79fe344... | 78e7eeec... | Re-run code scanning (no change)`. Count 1. Diff 0 lines (6 against main). Without `--allow-empty`: rc 1.
7. Message: `WORDS: clean (1 files)` (control 13 of 13). B2xxx count 0 (control 7). gitleaks rc 0 (control rc 1).
8. Open alerts: 0 on the PR ref and 0 repo-wide. This is a suspect zero, because main's csharp analysis at `8221dd32` reads results 2.

## D-decisions (drafter's, each Tuesday's to keep)
- D1: `rescan_wait2.py` replaces `rescan_wait.py`. It adds the check-runs read and the exact-`success` CodeQL rule.
- D2: The message is the commission's suggestion plus the attribution line, which is how 78e7eeec's message ends. The squash drops it.
- D3: READY is due by Step 0 + 60, per the commission (B2104 allowed 75).
- D4: No build, no test, no lock, no port.

## Questions for Tuesday (each with its default)
- Q1 (STOP-class, S3 in words): the empty commit. Default a. Alternative b: wait for the weekly schedule; whether it would refresh the summary is UNMEASURED.
- Q2: the message. Default: the subject plus the attribution line.
- Q3: CodeQL reads `neutral` again. Default: STOP. A second commit is a new commission.
- Q4: the wait. Default: 60 minutes, and a STOP if no `dynamic` run appears within 15 minutes.
- Q5: Opus (`OXPd CLAUDE.md:7`), `BRIEF_SEAT_LEVEL=opus`, pane `Datasec/OXPd2-X203` (0 panes at drafting). Push by +20, READY by +60.

## FOR TUESDAY'S LANDING (the addendum)
`landing.txt` (sha256 `b6e8a1ad...`, 40 lines) pins `78e7eeec` in two places:
- line 3: `HEAD: b2502/x202-pagescan-origin 78e7eeec...`;
- line 40: `gh pr merge 141 --squash --match-head-commit 78e7eeec...`.

It has NO "if the branch moves, stop" line (`grep -c -i move` gives 0; control: `78e7eee` gives 2). Body line 22 says "CI on this head (run 46918099683...)". That is true of the tree; the wording names the old head's run.

Addendum, in order:
1. Read `commits/<sha40>` and check `.commit.tree.sha == c79fe3444feb29b15956bcbf8ac758b3106c31a1` with one parent `78e7eeec`. `compare/78e7eeec...<sha40>` should read ahead 1, files 0. This is why no re-gate is needed.
2. Run `pr_checks_wait.sh datasecau/OXPd_2 141 <sha40> --min-checks 8` and read the table WHOLE. Every gated row must read `success`.
   - The tool exits 8 on a CodeQL conclusion other than success (its header line 34).
   - Its header line 5 still counts `neutral` and `skipped` as green for the other rows, so a neutral on any row is NOT green for this landing.
3. Squash with `gh pr merge 141 --squash --match-head-commit <sha40>`, with title and body as `landing.txt` (optionally amend line 22 to "CI on the reviewed tree").
4. Read main back: the new main sha, one parent `8221dd32`, and its tree.
5. Run `main_checks_wait.sh datasecau/OXPd_2 <main sha> 7`. Main `8221dd32` carried 7 check-runs, with no CodeQL summary on main. That tool also counts neutral as green, so read its table whole.

## UNMEASURED / NEVER RUN
- `clone.py seat`, the commit with the configured identity, the push and its read-backs. The compare values after the push are DERIVED.
- The `--wait` loop on a new sha, and NOT READY on an in-progress check-run.
- Whether the new `CodeQL` reads `success`.
- Why 141 stuck while 137 to 140 did not.
- The docs quote is RELAYED from B2104; this drafter did not re-read it.
- githubstatus was not read.

## Outside-the-fences disclosure
- The drafter cloned with `clone.py draft` into the session scratchpad (`/private/tmp/claude-501/-Volumes-Datasec-DEV-TUESDAY/da575ab9-626d-49b1-bc0d-7c488d4f1645/scratchpad/proto`). The push URL there is invalid.
- The drafter made a prototype commit there with `-c user.name=draft-prototype -c user.email=draft-prototype@invalid`. Nothing was pushed. This was not a project repo.
- The drafter moved files and deleted none:
  - its copy of B2104's `rescan_wait.py`, moved to `d2504/controls/`;
  - the gitleaks control folder, moved to `d2504/_quarantine/gl-control`.
- No write to the project, GitHub, Jira or the card store. No `decision_queue.sh`. No message to anyone. No web fetch. No read of briefs_staged, the scoreboard, `_ledger.md` or a non-Datasec tree.
- The drafter read the X202, R391 and B2104 STATUS files in OXPd `Briefs/`, by last line or grep, for the partition and the precedent.
