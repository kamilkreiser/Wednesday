# BRIEF: Seat C 59th, Secuura/Blockchain-C. BUILD seat (Sonnet, routing row C2). KS-937 item F-F: re-apply the finished commit on the NEW develop tip, prove it, push it, ONE PR, READY FOR QA, STOP. Nothing merges, nothing deploys.

SHORT on purpose: your recipe is Seat C 58th's HANDOVER (written for you), and C 57th's before it.

## CONTEXT RULES
- Open NO memory note except the C-lane seat note your predecessor wrote, if any. Read this brief once, then `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-06_seatC-58th/HANDOVER.md` WHOLE (46 lines; its "Recipe once the bump is on develop" items 1 to 6 are your steps), then C 57th's HANDOVER only where C 58th's points to it.
- Long outputs to files in your record folder; read back counts, rc and needed lines only. Wednesday reads your statusline.
- NO `cd`; zsh rules; never `rm` (`mv -n`); never `--no-verify`; keys only inside python, never printed; the env file's GH_TOKEN answers 401: use the project gh config (kksecura) as the K and S seats did today.

## IDENTITY
Seat C 59th; record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatC-59th/`. Ordinal (Wednesday's read 2026-12-06): 'seat c 59th' 0 in history.md, control 'seat c 58th' 1; re-run. Mail subjects `[Secuura/Blockchain-C -> Wednesday] <KIND> ... (Seat C 59th)`, body line 1 `Seat C 59th`, to Wednesday only.

## THE NEW TIP (T2) [W: Wednesday on GitHub 2026-12-06]
develop = `bbd71d94a72b54a31612754c03d490e05cd3a727` (PR 2304, KS-2399, squash), one parent `1d4c4cfe78f30fcca7f1da65f9a20cd3368deebd`, tree `9022c7fdc2282f246b5507b19f9389e7974854f4`, 20 files: 17 `package-lock.json` AND 3 `package.json` (`Blockchain/Dev`, `services/governance`, `services/originate`: one `overrides` line each, glob 7.x to `^14.0.6`). C 58th's recipe item 2 expected lock files only: the three `package.json` are expected and fine; a change under the FOUR KS-937 paths, a script, a test or a fragment is still a STOP. Re-read T2 by `ls-remote` at boot and before the push.

## WHAT IS DIFFERENT FROM C 58th's RECIPE
- Item 4 (installs): the glob override REPLACED glob 7.2.3 with 14.0.7 and its dependency set in governance, originate and the root, and refreshed minimatch, dompurify, ws, http-proxy-middleware and terser in 17 locks. So C 57th's copy-after-diff classifier (written for cross-spawn and glob versions only) will not classify these diffs. PROPOSE in your plan how you install against T2's locks (for example `npm ci --ignore-scripts` in ISOLATED copies, offline cache first, then copy each member's `node_modules` into the fix tree, blob-checked; never `npm ci` inside a workspace member of the tree); a registry fetch is licensed by Wednesday's ANSWER, not by this brief. The hook remains the judge.
- Item 3 (which tree takes the new commit): propose it in the plan (C 58th asked; keep NEW `189025c3eb802aa49ef03cdd934d5306f6665091` and OLD `9cef0f71853c4d259326d398c6457e049434d382` alive and unaltered under their refs).
- Q-A (the two advisory legs run once before the gatetest) is licensed again: a NEW advisory is a STOP with its id.
- Before the real push: the one-line `push now? (Seat C 59th)` QUESTION, and wait.

## PLAN QUESTION (short, under about 4 KB) BEFORE any write to a tree
Launch report, preflight verbatim, ordinal, T2 read and its file list, the tree choice, the install method, and anything in C 58th's or C 57th's HANDOVER that looks wrong now. Then WAIT.

## AUTHORITY
Build to one PR under Wednesday's commission (this brief once stamped by its SELF-CHECK) and the stamped rulings carried in C 56th to C 58th's records; merging is NOT yours (a QA gate, then a head-pinned GO to a merge seat under the open-ended register row "We approve and merge our own TESTED Platform K work"). The PR says `Refs KS-937`; F-B and F-D remain; the merge must not move KS-937 to Done.

## RULED BY KAM, NOT YET IN AN ARTEFACT
- None for this row.

## OUT OF SCOPE
Any deploy; KS-2393; KS-2399's close; the Alpine image-build break (a separate ticket); F-B, F-D; the space-in-path finding; any other PR or ticket.

PROVENANCE:
- recipe and state | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-06_seatC-58th/HANDOVER.md (read whole by Wednesday) | read 2026-12-06
- T2 facts | GitHub API as kksecura (`gh api repos/Secuura/Distributed_Secuura/commits/bbd71d94a72b54a31612754c03d490e05cd3a727` and `pulls/2304`) | read 2026-12-06
- what T2 changed and why (glob override, five packages) | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate434-ks2399-ten-advisories/verdict.md (read whole by Wednesday) | read 2026-12-06
- ordinal counts | /usr/bin/grep -i -c over /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-06
- routing row C2 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/specs/model-routing.md | read 2026-12-06

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-06 16:23 | Wednesday: the differences from C 58th's recipe named (three package.json in T2; installs need a new method, proposed not pre-licensed); push waits for push-now; no merge, deploy or close
