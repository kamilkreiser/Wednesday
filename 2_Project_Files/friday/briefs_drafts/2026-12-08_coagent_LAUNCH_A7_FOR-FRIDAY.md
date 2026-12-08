# LAUNCH ADDENDUM-7 (landing) — drafter's notes for Friday, 2026-12-08 ~12:10

Order: `/private/tmp/claude-501/s/977563403228/scratchpad/a7/LAUNCH_A7_landing_order_DRAFT.md`, 54 lines.

## Read whole
- Model 1 (latest landing): `2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-2_landing-3f800cd.md` (57 lines).
- Model 2: `2026-12-07_coagent_SERVICES_ADDENDUM-17_landing-d0da59a.md` (52 lines).
- Lane's last order: `2026-12-08_coagent_LAUNCH_ADDENDUM-6_owner-sentence.md` (93 lines).
- Verdict `gate_LAUNCH_4_verdict.md` (152 lines).
- Project `coagent/CLAUDE.md` (51 lines).
- STATUS_LAUNCH.md lines 990-1125 (the ADDENDUM-6 section whole and the last lines); file is 1125 lines / 109955 bytes at 12:06.

## Read in part only (not whole)
- Lane brief `2026-12-06_coagent_LAUNCH_brief.md`: lines 200-244 read; the rest only by grep for push/landing/force.
- ADDENDUM-1 to ADDENDUM-5: grep only (push / landing / never main / do not merge). Line numbers cited from them (A2 290, 296; A3 104, 110; A4 57, 63; A5 55, 61) come from that grep, not a whole read.
- STATUS_PC_UNINSTALL_GUARD_2.md, STATUS_SERVICES.md: last lines only (both end `<sha>` / `MERGED <LANE>`; I copied that form as `MERGED LAUNCH`).
- STATUS_LAUNCH.md lines 1-989: only a grep for `STOP Q` (hits at 266 and 294, both Q6 → next free Q7; positive control is the hit itself).

## Verified by me (git read verbs, local objects, no fetch)
- `M` is an ancestor of `H` (exit 0); `rev-list --count M..H` = 13; `H` parent `e2ada19652c98a211c7d1cc2fc31ca589260fc99`, tree `b60bc50a97735ea932aeb46962ba3d86e3ef7b4c`; log M..H shows the lane's two merge-ins (`68cd610` of 3266ab9, `8349839` of 3f800cd).
- `diff --name-only M H`: 30 paths, all under `apps/desktop/` (0 outside, 30 inside as control).
- `crates`, `Cargo.lock`, `BACKLOG.md` ids equal at M and H; root `Cargo.toml:20` at H `exclude = ["spikes", "apps/desktop"]`.
- `refs/remotes/origin/launch` locally = H, `origin/main` = M (local tracking refs, stale by nature; NOT an ls-remote). Local `main` is `18005d63…` (stale, irrelevant: the push is SHA:refs/heads/main, not via a local main).
- No tags in the repo (for-each-ref refs/tags = 0) → neither model orders a tag; none ordered.
- Worktree path exists (`ls -d`).
- Commit messages M..H: author is the repo-local identity (the project CLAUDE.md line 10-11 sets it); the order mentions no name. Order names scan: no personal/account/machine names; control word `launch` found 34 times.

## NOT verified (kept from Friday or from models)
- [FRIDAY] origin's main = M and launch = H at 11:44:19 (I did not ls-remote: left as {{MAIN}}/{{HEAD}}/{{READ_TIME}}).
- The app check result ({{APP_CHECK}}).
- From models, unverified for this lane: that `git rev-parse --abbrev-ref HEAD` in the worktree prints `launch` (I did not enter the worktree); that the worktree is clean; that B = `/private/tmp/ln-be9202` (taken from ADDENDUM-6 line 5, not checked on disk).
- The STATUS line numbers are of a file outside git, so they carry a time (12:06), not a SHA; same for brief/addenda line numbers.

## Form chosen and where the models differ
- Fast-forward push `git -C '<wt>' push origin <H>:refs/heads/main`, no new commit: both models land exactly so (model 1 section 3 step 2, line 36; model 2 line 29). Here H is the lane head itself (no fresh merge commit L as in both models, whose L was a main-in merge); so the order defines M, H, P (H's parent), T (tree) instead of M, L, H.
- Differences between models: model 1 (later) splits step 1 into one bullet per read with its own STOP line, checks `--abbrev-ref`, `%T` tree, and reads back BOTH refs after the push with two STOP lines; model 2 lumps them and reads back main only. I followed model 1. Model 1 has a separate root check and app check; model 2 ruled no root check because only apps/desktop + BACKLOG differed. Here nothing outside apps/desktop differs, so I wrote "no root check, by the coordinator's ruling" (model 2's reasoning) — see Q2.
- Neither model orders a post-landing run, BACKLOG line or tag; none ordered.
- Project CLAUDE.md has NO rule on who lands or how. Nearest: line 45-46, safety rule 4: "Nothing is deployed, published, opened to the network beyond loopback, or paid for without Kam's word." (a landing on a private repo is none of these). What governs the lane's pushing is the lane brief line 205: "Push only `launch`; never main; if `origin/main` moves, do not merge it until an addendum says so." The order overtakes it by name, as the models do. I did not quote CLAUDE.md in the order (it holds a personal name).

## Placeholders (each exactly once in the order)
- `{{APP_CHECK}}` 1 (section 2, the app-check bullet; the sentence ends at the placeholder, so the fill should be a full sentence with its line-by-line output as model 1 line 22).
- `{{MAIN}}` 1, `{{HEAD}}` 1, `{{READ_TIME}}` 1 (section 2, last bullet; "at {{READ_TIME}} on 2026-12-08").
- Full SHAs written as fixed expectations elsewhere, per the models.

## QUESTIONS
1. ADDENDUM-5 line 61 ("does not land before one real launch is observed in a later check at the head that lands") is a stricter word than the check's finding (observed at 2f27833, stands for H by (G)). I treat ADDENDUM-6 line 87 as having already set the test and say so in section 1. Recommendation: keep; if you want it as an explicit ruling, change "ADDENDUM-6 line 87 set the test" to "by the coordinator's ruling".
2. No root check on H: recommendation keep (no path outside apps/desktop differs; model 2 precedent). If you prefer model 1's form, run coagent_merge_check.sh and add a bullet.
3. Brief line 230-231 ("At the landing, the coordinator tells the owner") says "It writes nothing into your Claude Code settings or sign-in folder" and "No real window has been opened yet": both are now stale (ADDENDUM-6 R1 sentence; the observed launch at 2f27833). That is Friday's message to the owner, not the seat's. Recommendation: rewrite it from the verdict's "For the owner" (lines 138-142) before telling the owner; nothing in this order.
4. Read-back in step 3 STOPs if origin's `launch` is not H after the push (model 1 form). Recommendation: keep.
5. STOP numbering "from Q7": ADDENDUM-6 already said from Q7 and its STATUS shows no Q7 used. Recommendation: keep; re-check STATUS's last line before sending.
