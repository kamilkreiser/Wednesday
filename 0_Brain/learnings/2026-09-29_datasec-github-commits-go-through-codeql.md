---
date: 2026-09-29
type: preference
source: Kam, Friday's terminal, 2026-09-29 ~13:2x AEST
status: live
tier: W
---

# Datasec GitHub: a commit reaches main only after CodeQL has scanned THAT commit on a PR. Never bypass, never dismiss an alert

**His words, verbatim:** *"there has been a change to the datasec github account.  this is an organisational policy recently implemented.   we need to adhere to it so adjust accordingly - commits need to go through codeQL"*

**The operative case, so the headline matches it:** a seat (or Friday) is about to land work on `main` of ANY `datasecau` repo: code, records or docs (HPSM-POC, HPSM-POC-analysis, HPSM-analysis, HPSM-light, …). **Every commit that lands on main is one CodeQL scanned on a PR:** branch → PR → CodeQL green → then EITHER a head-pinned squash merge (Friday's route) OR a fast-forward push of that SAME scanned commit (NexusAI's route, C-190, PR #32, 2026-09-29; the ruleset accepts it and marks the PR merged). **What is forbidden is a commit on main that CodeQL never scanned on a PR**, not the push verb. It was first measured 2026-09-29 ~06:14 AEST, as a GH013 refusal: "Code scanning is waiting for results from CodeQL".

**How to apply:**
1. **Every Datasec brief carries the standing line:** *"Push your branch only. Friday opens the PR and lands it once CodeQL and the checks are green (the org ruleset requires CodeQL results; never push an unscanned commit to main)."* Records go on a `records/<round>` branch from the seat's own worktree.
2. **Friday's merge sequence:** `friday_as.sh datasec gh pr create` → wait for the check-runs (CodeQL + the Analyze jobs + the repo's CI) → `gh pr merge --squash --match-head-commit <sha>` → compare the merge's tree (or its delta blobs) with the head.
3. **A CodeQL alert is FIXED in the code, never dismissed by a seat or by Friday**, even in a test file where it is harmless in practice. Dismissing an alert is Kam's call. Precedent: 2026-09-29, alert #21 (`js/incomplete-multi-character-sanitization`) in a test helper on HPSM-light #10 was fixed by the builder, not dismissed.
4. **Never ask for, add or use a ruleset bypass.** Changing the org policy is Kam's (and Datasec IT's).
5. **Scope:** the Datasec GitHub organisation. Other clients' repos follow their own rules. Do not generalise this to them without Kam's word.

**Family:** [[2026-08-07_protocol-v1.3-signed-delegation]] (merges are Friday's; the policy decides HOW) · [[2026-09-09_my-authority-and-the-targets-rules-are-two-checks]] (my authority AND the target's rules; this is the target's rule) · [[2026-08-09_an-enforcement-you-must-arm-is-not-one]] (the ruleset is in-path enforcement: work with it, never around it).

**NARROWED 2026-09-29 13:3x, the same hour, by Tuesday** (mail `[Tuesday -> Friday] Re: Datasec GitHub CodeQL`): the first headline said "never a direct push", which is wider than the ruleset and would have contradicted NexusAI's recorded C-190 procedure. Her formulation was adopted: *"never push a commit to main that CodeQL has not scanned on a PR; never bypass; never dismiss"*. This is [[2026-09-08_a-new-rule-is-most-dangerous-just-after-adoption]] caught within the hour.

## 2026-11-18 — rule line added from the Tuesday seat's ledger

Before a head-pinned merge: read the printed check TABLE and confirm it names every job that repo expects (tuesday/tools/pr_checks_wait.sh --min-checks N, N from the last merged PR); never merge on the ALL GREEN line. A finished set of 1 is not the set.

Source: the Tuesday seat's ledger rows named in 0_Brain/reference/2026-11-18_rules-card-tuesday/PROPOSED-ROW-FIXES.tsv (reason column).

## 2026-12-12 — rule 3: a new CodeQL language on main blocks every older PR (Tuesday s565 measurement, filed by s566)

**Case.** 2026-12-11 about 23:5x AEDT, OXPd_2 PR 315 at 76bcd833: all 8 named checks green, open alerts 0, yet `mergeStateStatus` BLOCKED. Measured cause: main's code-scanning analyses from 12:53Z carried `/language:swift` (X482's `apps/` had landed), while PR 315's analyses (made 12:42-12:46Z) had only actions/python/csharp; the ruleset's code_scanning rule (CodeQL, errors / high_or_higher) then could not be met. `gh pr update-branch 315 --rebase` re-ran the scans (head 18b27713, Analyze (swift) present), the 8 files' status + blob sha were IDENTICAL to the gated head (two compares), state went CLEAN, and it landed. PRs 316-318 needed the same check.

**Rule 3.** When a PR with an all-green table reads BLOCKED: compare the languages of the code-scanning analyses on `refs/pull/<n>/head` with main's newest. A language on main that the PR lacks is the block. Fix: `gh pr update-branch <n> --rebase`, then prove the gated content unchanged (status + blob sha of every file, compare old base...old head against new base...new head: diff empty), then the normal table read (with the new Analyze row) and alerts 0 before the head-pinned merge. A blob that differs means a new gate, not a merge.
