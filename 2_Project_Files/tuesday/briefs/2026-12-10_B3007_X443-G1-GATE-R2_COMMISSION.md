# COMMISSION B3007 (Tuesday s537, Thu 2026-12-10): G1 round 2, ONE reader, OXPd_2 X437 + its words-only fix round. Read only except your verdict file.

You are the QA gate for a words-only fix round. ONE reader suffices (Tuesday's ruling: no code, test or reply changed; round 1 had two GO readers). Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B3007_verify/VERDICT-X443.md` (create the folder), last line exactly `VERDICT B3007: GO` or `VERDICT B3007: NO GO <one line>`. Reply to Tuesday under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `087be3f3ba9b8251d806ed97f546a18bd657afbf`. Branch `b2994a/x437-oxpd-phone-sign-in-server` at `277a23b9c9400d49e0138bd7c553a33b01114848` = X437's `a76762cd833206c7e8e7a7d1845348774310b921` (round 1, GO/GO) + ONE fix commit.
- Clone (read only; `git --no-optional-locks` read verbs only, never fetch/checkout/commit): `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3005a-x443/clone`. If it lacks a commit, use `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Round 1 verdicts (read WHOLE): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B3003_verify/VERDICT-X437-A.md` and `-B.md`. The fix kit (read whole): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B3005A_SEAT-X443_oxpd-x437-readme-fix-round.md`. The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-10_B3005A_X443_STATUS.md`.

## Questions you must answer (each with the instrument and the lines you read)
1. Is `git diff a76762cd 277a23b9` exactly the four OLD->NEW swaps of the kit's Rule 1 (2 files, words only; no code token, test or reply changed)? Print the diff.
2. Is verdict A Minor-1 met: are README 364 and 895-896 now TRUE for both panel-session paths? Check against the code at 277a23b9: `PanelSignIn.cs` ~391, `PanelPhoneSignIn.cs` ~798, `Panel/PanelSessions.cs` ~30, `Panel/PanelRoutes.cs` ~115-126, `Oxpd1/AgentHandlers.cs` ~86 and ~138. Attack it: is any new sentence false on some path (e.g. does the agent broker session's idle reset or end differently from what the README now says; does anything else forget the scan first)?
3. Is verdict A Info-1 met (`PhoneLinkRoutes.cs` summary says "racing", true by lines ~150-160)?
4. Did the fix introduce any new false or stale sentence elsewhere in the README (grep the README for "three minutes", "330", "idle")?
5. Hosted: the seat's `.tools/b3005a-x443/logs/hosted3-277a23b9.out` ends `HOSTED 277a23b9...: PASS`; check-runs on 277a23b9 (GET). Read, do not re-run.
6. **PR body draft** for the squash of both commits: take verdict A's round-1 PR body draft from VERDICT-X437-A.md, amend it for the fix (README idle sentences name both paths; "racing" callback), and put the final body in the verdict under `## PR BODY` (no seat ids, B-numbers or names of people; ASCII).

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); no GitHub writes, no comments, no PR. Severity scale as round 1 (Blocker/Major/Minor/Info). GO = no Blocker or Major.
