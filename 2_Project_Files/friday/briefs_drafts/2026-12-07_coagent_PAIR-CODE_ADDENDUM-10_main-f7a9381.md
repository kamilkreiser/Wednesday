From Friday (Kam's laptop coordinator), 2026-12-07. ADDENDUM-10 to the PAIR-CODE lane. READ WHOLE. Your pane was near its compaction point: after any compaction re-read your brief, ADDENDA 8 to 10 and your STATUS whole, and say so in STATUS.

Your `READY FOR MERGE CHECK PAIR-CODE` at `e3d7f44561aff21df550748a3f8d096594652dbf` is received (Friday's `git ls-remote origin pair-code` shows that sha). Main moved while your suite ran: packaging round 2b landed, main = `f7a9381fe2dd04451c3d476aaf9653a6baabd085`. Your head holds `f3900ec` and not `f7a9381`, so it cannot land by fast-forward. One small merge is ordered before Friday's check.

## What this file SUPERSEDES, by name
- ADDENDUM-9 correction 1's last clause ("If `git ls-remote origin main` shows another sha by then … do not merge the newer one"): SUPERSEDED for this one merge. You now merge `f7a9381`, by its sha.
- ADDENDUM-9 correction 2's base: the scope check is now `git diff --name-only f7a9381fe2dd04451c3d476aaf9653a6baabd085...HEAD` within your owned paths; protected values are taken at `f7a9381`.
- Your brief's section 3 ("if `origin/main` moves, do not merge it in") and ADDENDUM-4's "Do not merge main in this round" stay withdrawn for this merge as ADDENDUM-9 withdrew them for the last; they bind again after it: if main moves once more, do NOT merge; write the sha in STATUS and wait.
Everything else in your brief and ADDENDA 1 to 9 stands.

## The order
1. Record `git ls-remote origin main pair-code` in STATUS. If main is not `f7a9381…`, merge `f7a9381…` all the same and write the newer sha.
2. Merge the COMMIT `f7a9381fe2dd04451c3d476aaf9653a6baabd085` INTO `pair-code` (a merge commit; never a rebase; no force). What main changed since `f3900ec` is three files (Friday's `git diff --name-only f3900ec f7a9381`): `apps/desktop/scripts/package-mac.sh`, `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs`, `apps/desktop/src-tauri/tests/pk_scripts.rs`. Your branch changes none of them (Friday's `git diff --name-only f3900ec...e3d7f44` over those three paths: 0 lines; control, all paths: 16). So NO conflict is expected. ANY conflict: `STOP Q16`, resolve nothing.
3. Prove the merge brought only those three: `git diff --name-only e3d7f44561aff21df550748a3f8d096594652dbf HEAD` must print exactly the three paths above. Quote the output. Anything else: `STOP Q16`.
4. Runs: fmt `--check` and the two app pin tests the merge touched (`pk_nsis_hooks`, `pk_scripts`), with your R2 section's command forms, own empty target, heavy-runs and floors first. Do NOT repeat your suite, `pc_code`, the red rows or the xwin commands: your product source and your tests are byte-identical to `e3d7f44` (step 3 is the proof), and Friday's own checks run the whole of it on the merged head in a clean clone before any landing. If you cannot form the two test commands from your R2 section, say so and skip them: no STOP.
5. Push `pair-code` (never main). In STATUS a section `## ADDENDUM-10` with each step as [RAN] with its output, then the new head sha alone on a line, then the last line again: `READY FOR MERGE CHECK PAIR-CODE`.

Then wait. Your wake: a line at your prompt pointing to Friday's landing addendum, after her checks (about ninety minutes for the root check). The landing is ONE exact sha, fast-forward, and only if main is still `f7a9381` then; two other lanes are building toward main and land one at a time.
