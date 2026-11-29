STARTABLE: YES

# B2244 DRAFTER REPORT - kit SEAT-N189 (NexusAI: create GitHub environment `demo` with one required reviewer)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2244_SEAT-N189_nexusai-demo-reviewer-gate.md` (23462 bytes, `wc -c`), sidecar `.measured` (59 claims, 59 measured; `stamp_check.py <kit>` rc 0 at 18:16:48). Frozen inputs and scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s340/d2244/`.

## BLUF
Card `datasec-nexusai-demo-env-reviewer-1127` reads ruled `a` ("Add the reviewer gate"), ruled_ts 2026-11-29T17:08:42 (read by `decision_queue.sh show` into `card.txt`; id grep count 1). Everything the card says re-measured true at 18:09-18:16: repo `datasecau/Reporting_Dashboard_Au`; environments = `dev` only (no rules, null branch policy); `environments/demo` 404 (control `dev` 200); `deploy-demo.yml` line 95 `environment: demo` is the ONLY `environment:` line in all 6 workflows; `CI_DEPLOY_ENABLED` absent from repo variables (0), org variables visible to the repo (0) and dev env variables (0); last 5 Deploy demo runs `skipped`, both jobs skipped. The kit is one frozen PUT body (89 bytes) plus a read-only checker with fired controls. The seat makes one write, then reads it back.

## Facts re-measured (instrument, control)
- Identity: `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/4_Credentials/.gh-config` (launcher line 159). `gh api -X GET user` -> login `kamilDatasec`, id 88359143, User. Scopes `gist read:org repo workflow`. Token never printed (`gh auth status` filtered with `grep -v -i token`).
- Reviewer = the product owner: id 88359143 is (a) the authenticated account of the NexusAI config, (b) org membership `admin`/`active`, (c) one of 5 repo admins (the other 4 are other staff accounts, not named in the kit), (d) the account whose noreply address is the NexusAI checkout's `user.email` and is on the commits in NexusAI STATUS files (B2143 line 100), (e) the actor of the last 5 Deploy demo runs. One candidate only, so no STOP.
- Org plan `enterprise` (`gh api -X GET orgs/datasecau --jq .plan.name`): required reviewers on a private repo are available.
- `orgs/datasecau/actions/variables` -> HTTP 403 (needs `admin:org`). The repo-visible `actions/organization-variables` returned 200 with total 0, which is the read the kit uses.
- `check2244.py` (sha256 `ea21f5a5...`, 4651 bytes) ran on the real reads: `before` PASS, `vars` PASS, `runs` PASS. Its controls fired on planted fixtures: demo present, var set, demo absent, self-review true, two reviewers, wrong id, wait 5, branch policy, new run (9 of 9 FAIL as intended).

## D-decisions (the drafter's)
- D-1 The body leaves out `deployment_branch_policy` and `can_admins_bypass`. The commission says "no branch policy change", and leaving both out keeps GitHub's create defaults (null policy; bypass true).
- D-2 No rollback in the kit. A red read-back is a STOP, because a DELETE would break the never-delete rule and a second PUT is a second write. Tuesday decides.
- D-3 The kit text never names the reviewer: it says "the product owner's own user 88359143". The seat prints the login from the read for the READY line `reviewer <login>`. No card id appears in the kit (rule 7; the python name scan over the kit found 0 hits, with an underscore control that fired, 1).
- D-4 If `runs` FAILs after the write, the seat records it when the new run's event is `push` (somebody merged) and STOPs when it is `workflow_dispatch`. Creating an environment starts no run (PREDICTED).
- D-5 Model routing has no row for a settings change. C5 (line 95, apply an approved decision with frozen inputs) is the closest, so the kit routes Sonnet.

## Q-questions for Tuesday (each with a default)
- Q-1 Seat model: **Sonnet** (default; row C5, model id `claude-sonnet-5-5`, models_latest.json line 23) vs Opus. The case for Opus is that this is a gate on a deploy path (G1/C6 flavour), but nothing deploys.
- Q-2 Reviewer: **the product owner's own GitHub user 88359143** (default) vs a team. The org has no team requested, and a team is a wider grant.
- Q-3 `prevent_self_review`: **false** (default). Every merge to main is made by that same account (actor of the last 5 runs), so `true` would leave the only reviewer unable to approve any run: a permanent block.
- Q-4 Wait timer **0** (default). `can_admins_bypass` stays at GitHub's default (true; 5 repo admins could bypass) vs sending `false`, a second setting the ruling did not name.

## Chain inputs (each made earlier or present at BASE)
| step | inputs |
|---|---|
| 0 | kit, frozen folder, this report (exist) |
| 1 | Step 0 frozen copies; gh config (exists) |
| 2 | Step 0 `body-b2244.json` |
| 3 | steps 1, 2 green; body |
| 4 | step 3; Step 1 `runs-before.json`; `check2244.py` |

## UNMEASURED
- The PUT itself and the real response shape. `check2244.py after` ran only on a fixture built from the documented shape, never on a real response; the kit says so and makes a shape surprise a STOP.
- Whether GitHub lists a `wait_timer` rule when the timer is 0. The checker accepts either.
- That a job bound to a missing environment would auto-create it unprotected. This is GitHub's documented behaviour and is not observed here.
- A real paused deploy. None can happen until `CI_DEPLOY_ENABLED` is set.

## Outside-the-fences disclosure
- Writes: the kit, its `.measured` sidecar (written by `stamp_check.py --init`, then filled), this report, and scratch under `fleet/state/s340/d2244/`: `card.txt`, `ghauth.txt` (token line filtered), `envs.json`, `wf/*.yml`, `fix/*`, `frozen/*`, `stampcheck.txt`.
- The commission names three outputs (kit, `.measured`, report), while DRAFTER_RULES names two. I followed the commission.
- GitHub calls: `-X GET` only. One of them was refused (org variables, 403), and nothing was written.
- I made no az, Jira or mail call, used no `cd`, deleted nothing, and printed no token.
- One background `grep -r` over NexusAI `1_Project_Definition/` for the login ran past its 120 s timeout. It finished without being used (read-only).
- I read no WEDNESDAY or FRIDAY tree, no ledger and no scoreboard.

Last clock of drafting: 2026-11-29 18:16:48 +1100 (`date`).
