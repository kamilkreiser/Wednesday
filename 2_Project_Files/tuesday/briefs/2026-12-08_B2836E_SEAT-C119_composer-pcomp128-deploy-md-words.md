From Tuesday, Datasec / Security Composer. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat C119 (kit B2836E): PCOMP-128 item 5 only, the grammar of the 0020 roll-forward line of `DEPLOY.md`.** DOCUMENT ONLY: one line of one file, one commit, one branch. **No deploy of any kind, no content release, no `content/release-*` path, no CONTENT_HASH written, no restore run, no Jira write.** Gate **G2** (docs). Model `claude-sonnet-5-5` (row C2, `fleet/specs/model-routing.md:92`; `0_Brain/dashboard/data/models_latest.json:23`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **The new line is frozen; the drafter ran nothing in this project.**

## STARTS ONLY ON A WORD (read first)
The project's records forbid both open items as a docs-only edit today (MEASURED by `grep -n` over `<project>/1_Project_Definition/CLARIFICATIONS.md`):
- **Item 2, the 0022 section (`DEPLOY.md:354`-`:360`): OUT of this kit.** C-151 (`:2838`), the product owner's ruling of 2026-11-16: a corrected command is to be found and tested, its wording coming back to him before the guide changes; its Forbids line (`:2846`): "any edit of the 0022 section's words before a corrected command is measured and its wording approved". The 11-16 measurement (PCOMP-128 comment 41275) found the section's own form refuses (exit 3, nothing restored).
- **Item 5, line 169: needs approved wording.** C-144 Forbids (`:2733`): "reading the ruling as approving the wording of the F1 line (it needs approved wording)"; the ticket's item (5): "A one-word fix, such as Roll forward is as above, needs approved wording."
So this kit runs only when slot **WORDS-169** quotes an approval of THE LINE below byte for byte: the product owner's own card (id, option, his words, printed by Tuesday with `decision_queue.sh show`), or Tuesday's written ruling that a grammar line is the coordinator's to approve (the precedent: PR 129's measurement prose was "the coordinator approved at the build's stamp", C-149 `:2810`). WORDS-169 `HOLD` or empty: REFUSE, nothing written.

## FACTS (MEASURED at code main 132e461f by GET unless marked)
- `DEPLOY.md` blob `01832905`, 764 lines. `:169` is THE LINE below with `- **roll forward** are as` in place of `- **Roll forward** is as`; the phrase `**roll forward** are as above` occurs once. Every other bullet of its kind starts `- **Roll forward**` (7 lines, the first `:252`, `:361`).
- `packages/db/test/b778-route-b-script-complete.db.test.ts:1943` holds the stale text `**Route B** and **roll forward** are as above` and reports a section that still says it (`:2094`-`:2095`); the new line does not contain it (DERIVED). Other readers of `DEPLOY.md` at least: `b616-deploy-commands.db.test.ts` (`:11`), `b61-0020-down.db.test.ts` (`:17`); the seat lists every reader by program.
- `content/release-demo/CONTENT_HASH` blob `23cd95f5`, value begins `5db37614db639330`; `content/release-draft/CONTENT_HASH` blob `09d597c6`, value begins `5679855b0b9c7948`. 0 open PRs. CodeQL only: the push run `47021421590` of 132e461f reads success, and no other workflow runs on push.
- Recipe: seat B1569 (PR 129, the same file), STATUS `<briefs>/2026-11-15_B1569_STATUS.md` (its checks table, lines 56-66) and `.tools/b1569/scripts/heavy.sh` (READ-ONLY; `cp` and rename `b1569` by program). No memory note.

## THE LINE (FROZEN; the one line inside the fence below replaces line 169 whole; line 170 unchanged; the old line 169 is the same but that it starts `- **roll forward** are as`)
```text
- **Roll forward** is as above (`0020_generate_issues_kept.sql; already applied: 19`). After a roll
```

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer`; `<lane>` = `<project>/.tools/b2836e`; `<clone>` = `<lane>/clone`; `<briefs>` = `<project>/1_Project_Definition/Briefs`. BASE = slot BASE. Branch `b2836e/deploy-md-roll-forward-line`, cut from BASE, pushed once; Tuesday opens the PR and squash-lands it pinned to the reviewed head (C-101 and C-161, as `<project>` records), through CodeQL, never bypassed. Clone as B1569 did: `git clone --no-hardlinks --no-checkout '<project>/2_Project_Files' '<clone>'`, origin `git@github.com:datasecau/Datasec-Security-Composer.git`, every network verb with `-c core.sshCommand="ssh -i '<project>/3_Access_Keys/composer_github_deploy_rw' -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"`; fetch `+refs/heads/main:refs/remotes/origin/main`. Never `cd`.

## OWNED PATHS
`git diff --name-status --no-renames <BASE>` lists exactly `DEPLOY.md`, `M`; `git diff --numstat` reads `1 1 DEPLOY.md`. Any other path: STOP.

## REFUSE AT ONCE (Step 0; nothing written)
A run of four underscores in your Step-0 copy, or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; WORDS-169 not an approval as above; `<lane>` exists; `matching-refs/heads/b2836e` by GET not 0 (control `heads/b2529b` 1); a `<briefs>/*_B2836E_STATUS.md` exists; any other pane whose name holds `Composer`; code main not BASE (then: the new commits touch neither `DEPLOY.md` nor `content/`, else STOP); either CONTENT_HASH blob at BASE not as FACTS (control: a missing path answers 404); `DEPLOY.md:169` not the line FACTS quotes.

## THE WORK
0. `date`; FIRST line of `<briefs>/2026-12-08_B2836E_STATUS.md` `BUILD B2836E: PENDING`; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step APPENDS `WORKING: Step <n> <what> <clock>` (`date`, same command).
1. **Setup, PRIOR WORK.** `<lane>/{scripts,logs,scratch,quarantine,runs}`; heavy.sh copied and renamed; the clone; `checkout -b` at BASE; identity ONCE by `git config --local` to slot IDENTITY; `scripts/install-hooks.sh` once. PRIOR WORK: `git grep -c -F '**Roll forward** is as above' BASE -- DEPLOY.md` prints nothing (control `git grep -c -F '**roll forward** are as above' BASE -- DEPLOY.md` prints 1); no branch or PR of any state holding the new line (GET `pulls?state=all`, titles and heads matching `pcomp-?128|roll forward|b2836e` case-blind, 0 at drafting over 137 PRs; control `deploy guide` 12, PR 129 among them). List every file that names `DEPLOY.md` by `git grep -l -F` at BASE.
2. **BASE checks (HEAVY, B1569's table):** `npx prettier --check DEPLOY.md`, `npm run lint`, `npm run format:check`, `scripts/secret-scan.sh --tree`, `scripts/test-db.sh` in an image that holds BASE's tree; each rc and the db and api test counts.
3. **The line.** One edit by a `python3 -I -B` program: read bytes, assert line 169 equals FACTS' line and the old phrase occurs once, replace that line only, write to a temp file beside it, `os.replace`; `cmp` every other line against a before-copy (0 differences but line 169).
4. **HEAD checks (HEAVY):** Step 2's list in an image built from the EDITED tree (B1569's deviation, its STATUS line 56: an image baked from BASE does not see the edit); every rc and count equal Step 2's; each `DEPLOY.md` reader green.
5. **CHECKS:** OWNED PATHS by program (plant `README.md`: fires; quarantine); both CONTENT_HASH blobs equal BASE's; bytes above 126 ADDED 0 (planted `\xc3\xbc` counts 1); `UNMEASURED` count in `DEPLOY.md` unchanged; CodeQL NOT RUN.
6. **Commit, push.** ONE commit (inside the heavy lock: the pre-commit hook runs docker), subject `DEPLOY.md: the 0020 roll-forward line reads Roll forward is as above (PCOMP-128 item 5)`; the configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main again: moved and touching `DEPLOY.md` or `content/`: STOP. Push the branch by sha, no force.
7. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2836E_HANDOVER.md`, last line `HANDOVER B2836E: next <step> | done <steps>`.
8. STATUS: a section per step, PRIOR WORK, DEVIATIONS, NOT RUN, FOR RECORDS (item 5 landed on merge; item 2 stays open under C-151; PCOMP-128 not moved). **LAST LINE:** `READY B2836E: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## HEAVY, PARTITION, HOLDS
`<project>/.tools/composer-heavy.lock` is the project heavy lock: every `docker` verb, prettier, lint, `test-db.sh` and the commit run only while holding it, one job at a time, load1 under 24. Never break another seat's lock. Bind mounts from this drive hang: `docker create`/`cp`/`start -a` only.
**Partition** (drafter's `partition2836.py`: 0 shared; the four OXPd kits of B2836 and every live OXPd and NexusAI kit own no Composer path; 0 open Composer PRs). **HOLDS:** no word but THE LINE; no edit of `:354`-`:360` (C-151); no restore, no throwaway database, no deploy, no host, no content release, no record file, no Jira; never delete (quarantine). A READY without `## PRIOR WORK` is returned. No message to a human. **No history.md entry, even at wrap: STATUS only.** STATUS built whole to a temp file, then `os.replace`d.

## Questions with defaults
Q1 WORDS-169: (a) HOLD until the product owner approves THE LINE (a card); (b) Tuesday rules it a coordinator-approved grammar line. Q2 also the review's one-fixture Minor (row #485): (a) no; (b) yes, with its own approved words.

## Stamp
- STAMP: ____
- WORDS-169 (the approval quoted byte for byte, or HOLD): ____
- BASE (code main, 40 hex): ____
- IDENTITY (the code clone's `user.name` and `user.email`): ____
- LAUNCH WINDOW: ____
- HARD STOP (clock): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/Composer-C119 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=sonnet WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2836E_SEAT-C119_composer-pcomp128-deploy-md-words.md'"`

READ-WHOLE-BY-TUESDAY: ____
