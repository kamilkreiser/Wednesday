STARTABLE: YES, after Tuesday fills S1 to S5 (S3 from the main waiter) and stamps. Kit: `2026-12-07_B2764_SEAT-RN2_nexusai-records-pr303.md` (10225 bytes; `.measured` sidecar beside it; `stamp_check.py` rc 0, 8 of 8 measured).

## BLUF
A records kit for seat RN2 that: (1) creates the created_by follow-up in the NexusAI board (or notes an existing ticket) after a duplicate search; (2) posts one BLUF / Recommendation / Detail comment on RD-1083 and moves it To Do, In Progress, Testing; (3) appends section 128 / entry C-367 to CLARIFICATIONS.md; (4) one history entry on `records/b2764-history`, no PR. All texts are frozen in the kit (19 labelled `@@` lines).

## What the seat writes where
- Jira: one POST create (or one comment) for created_by; one comment on RD-1083; transitions on RD-1083 only (id 21-type to In Progress, then Testing by `to.name`).
- `<P>/1_Project_Definition/CLARIFICATIONS.md`: one append (temp file + `os.replace`, prefix `cmp`).
- Branch `records/b2764-history` of `2_Project_Files` (B2616D Step 5 transport), one commit, one push.
- `<lane>`, STATUS, kit copy in Briefs.

## Facts re-measured (GitHub GET, NexusAI gh config, 20:4x)
PR 303 merged 09:41:40Z, merge `d4f74cd8` parents `a7c9ec48` + `9798e46a` (match the commission); 4 paths +253 -4; counts 7064 / 459; main = `d4f74cd8`; head check runs: 8 runs, 7 names, all success (audit-production-deps ran twice). Main's push checks at `d4f74cd8` were NOT finished at 20:43 (Analyze js-ts and one build in progress; deploy and one build skipped): slot S3. Source lines printed from raw GET at `d4f74cd8`: feedback.js 182, 198, 258; feedback-admin.js 86, 92, 138-141. Verdict read whole; its two quoted lines match the verdict file (count 1 each). Records: last section 127, last entry C-366; 303 and `d4f74cd8` in 0 lines of CLARIFICATIONS and HISTORY (control `pull request 301` 1 and 1); `records/b2764` 0 (control `records/b2741` 1); no NexusAI tmux pane.

## Duplicate search: NOT RUN by me
Jira needs the token under `4_Credentials`, which the commission forbids opening, so no Jira request was made. Offline only: CLARIFICATIONS and HISTORY have no created_by ticket line (HISTORY's 3 created_by lines are an old table and an AI-audit note). The kit orders the seat to run the search (`text ~ "created_by"`, `"createdBy"`, `"showDetail"`, both markers, controls `RD-99999999` and `docker`) and branch: 0 gives NEW, one open gives NOTE, two or a Done one stops.

## D-decisions
- D-1: no frozen tool (RN1's `b2741n.py` is pinned to PRs 300/301); the seat writes a small `rn2.py` and fills frozen texts by program. Scanner is the project's `scan1947.py` (prefix `3707dc37c4795fbf`); I ran it and RN1's scanner over all 19 texts with sample fills: 0 hits (one RN1-scanner `placeholder` hit on a quoted JSON object led me to drop that quote).
- D-2: the verdict path is not in any copied text (text rules ban coordinator paths and `tuesday`); STATUS only.
- D-3: size forced a terse kit; Jira mechanics are by reference to RN1's STATUS `## JIRA` (which exists in the project Briefs).

## Questions for Tuesday (defaults)
- Q-1: follow-up as Bug, Low (RD-1083's class). Alt Medium.
- Q-2: model: row C7 (`model-routing.md` line 97), Sonnet, `claude-sonnet-5-5`; RN1 ran Opus. Alt Opus.
- Q-3: PRs 298 and 299 stay unrecorded (named as owed).
- Q-4: the repo's configured email is `88359143+...@users.noreply.github.com`, but its last commit `cd2b543` carries `kreiser.org@me.com` as author and committer. The kit says each new commit must equal `git config user.email`; if hosted history already carries the personal address, expect a mismatch to be an existing condition, not the seat's fault. Also `2_Project_Files` has the stale `core.sshCommand` (Laptop-DEV path); the kit uses B2616D's one-command transport; no ref write was tried.

## UNMEASURED
Any Jira state (RD-1083's To Do and 0 comments are RELAYED from 13:51); S3 text; the filled texts' ADF read-back; that B2616D's Step 5 still works unchanged; local `rn2.py` (not written). Never run: every Jira write, records write, push.

## Chain inputs (step: inputs, each from BASE or an earlier step)
1 scanner: `.tools/b2529c/scan1947.py` (exists). 2 GETs: GitHub. 3 reads: jira-query.sh (exists), STATUS of RN1 (exists). 4 writes: `{CBREF}` from 4(a) feeds 4(b) texts; `{CMT1083}`, `{ST1083}` from 4(b), 4(c) feed step 5 texts. 5: CLARIFICATIONS and HISTORY as at step 2; needs steps 3-4 numbers. Every `{...}` has its producer earlier.

## Outside the fences
None. Read only: kit forms, verdict, project CLAUDE.md and CLARIFICATIONS excerpts, model-routing, models_latest, B2616D kit, RN1 lane files (read-only). No `4_Credentials` or `3_Access_Keys` file opened (the gh config dir was used as GH_CONFIG_DIR only). Scratch: `fleet/state/s469/d2764/` (HISTORY and source copies, `scantexts.py`, `kit.v2.md` an older longer draft).
