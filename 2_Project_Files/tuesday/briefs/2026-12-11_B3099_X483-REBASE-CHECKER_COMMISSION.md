# B3099 — re-base checker for kit B3088B (seat X483, OXPd Android app scaffold), Datasec / OXPd_2

From Tuesday s564. You are a READ-ONLY checker. You write exactly ONE file: the receipt
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3088B_SEAT-X483_oxpd-android-app-scaffold.REBASE-RECEIPT.md`,
whose LAST line is `CHECK B3099: CORRECTIONS <n>` (n = number of numbered corrections) or `CHECK B3099: BLOCKED <why>`.
Scratch work goes in your own session scratchpad only. You never write into `/Volumes/Datasec_DEV/!CODING/` (read only),
never edit the kit, never run a git write verb in any project checkout, never open/merge/comment on a PR, never launch a seat.

## Why
Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3088B_SEAT-X483_oxpd-android-app-scaffold.md`
(63 lines; sidecar `.measured` beside it) was drafted while seat X482 (kit B3080A, the iOS twin) was LIVE. X482 has since
LANDED: PR 313, squash, main `3192d24621bd9a7d5d2374b55628522080c082fb` (one parent `4d170877da41d66be265dd9cec59d6dc1908be72`,
16 added files, all under `apps/`, among them `apps/README.md` and `apps/ios/DatasecBadge/**`). The kit's text was written
against an older main. Tuesday will stamp it from your receipt.
Also known since drafting: Gradle now exists for this seat. Read the staging report
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3095_GRADLE-STAGED.md` WHOLE (last line
`STAGE B3095: DONE`): its `S9 TEXT` paragraph is the S9 slot value. Tuesday s563 ruled for S1: SPEC 1's
`AA/badge-core/build.gradle.kts` ALSO declares `repositories { mavenCentral() }` (so the module builds on CI and other
machines without Tuesday's init script, which stays as a harmless second source; B3095 proved that form offline too).

## Instruments
- GitHub reads: `export GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` then
  `gh api -X GET ...` on `datasecau/OXPd_2`. Check `gh auth status` prints account kamilDatasec first; another account: BLOCKED.
- A tree at main: `gh api repos/datasecau/OXPd_2/tarball/3192d24621bd9a7d5d2374b55628522080c082fb > <scratch>/m.tgz`,
  extract in your scratchpad. Read files from there (never from the project checkout).
- Clocks: print them with `date` in the same command; never type an estimated time (a hook refuses `HH:Mx`).
- Every zero or absence you report gets a positive control from the same source, printed beside it.
- The Bash tool runs zsh: never `cd`; quote paths holding `!` in single quotes; no `====` words.

## What to check (one numbered section each in the receipt; each item FOUND / TESTED (and NOT tested) / HOW)
1. **Read the kit WHOLE** with the Read tool (all 63 lines; print the tail of any line a display cut). List every frozen
   sentence that states a fact about main, X482, `apps/`, `apps/README.md`, open PRs, live lanes, rules counts, totals or
   "not landed / live / in flight". For each: TRUE at 3192d246, or FALSE with the corrected wording (wording only; never a
   new behaviour; a change that needs a new behaviour = an OPEN QUESTION with a default for Tuesday).
2. **Owned paths vs main 3192d246**: the kit's OWNED list against the tree. Any owned path that now EXISTS at main (above
   all `apps/README.md`) where the kit says create/add: print the file at main (cat -n) and state what the seat must do
   instead (modify, append a section, or leave it) as a correction or an OPEN QUESTION with a default. Check the kit's
   partition/STOP lists name X482's 16 files as a LANDED read-only fence, not a live lane.
3. **REFUSE AT ONCE / Step 0 conditions** read as the seat will act on them on a correctly stamped kit at main 3192d246:
   any that a correct state trips (e.g. "apps/ exists", "X482 live", "main not S2's main") gets its corrected wording.
4. **S2 BASE values**: main sha40 3192d246...; its own push run's hosted values. Read the run with
   `gh api -X GET repos/datasecau/OXPd_2/actions/runs?head_sha=3192d24621bd9a7d5d2374b55628522080c082fb&event=push` and the
   job logs (`gh run view <id> --log -R datasecau/OXPd_2`): total per leg (lines `total: N`), skipped linux/windows, unit
   ran/floor, GUARD file counts linux/windows, RULES clean (N files). If the run is not complete yet, say so with its status
   and the time, and give X482's gate-measured values as RELAYED (`VERDICT-X482-A.md` section 4/5 under
   `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3098_verify/`: hosted total 6493, RULES 1278).
   Then the kit's predicted Step 7 values (total, rules) recomputed from those numbers and the kit's own +N; show the sum.
5. **S3 PANES AND SLOT**: `tmux list-panes -a | wc -l`; pane titles naming x483 or b3088b (count, control x486);
   `sysctl -n vm.loadavg`; `matching-refs/heads/b3088b` (control `heads/b3050a`); `<project>/.tools/b3088b-x483` absent
   or not; x483 names in `<project>/1_Project_Definition/Briefs` (control x486). `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.
6. **S6 TOOLS-SHA**: `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a`;
   `shasum -a 256` first 16 hex of clone.py, heavy.py, hosted3.py, words.py (expected 6dc8394528ea9f94, df9add82469efad0,
   969fe376db2f8823, 1863886bb7e2a421; a difference is a finding).
7. **S8 SHARED FILES**: `apps/README.md` at main (exists: print its line count and blob sha); live lanes' owned paths
   (X481 kit B3079B, X484 kit B3084A, X485 kit B3088A, X486 kit B3097A, all under
   `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`) against this kit's OWNED list, by a small program with a
   planted hit that must fire.
8. **S9**: the B3095 report's S9 TEXT, verbatim, plus `ls` of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/gradle/`
   and `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/gradle-home-x483/` (exist, non-empty). Do NOT run Gradle.
9. **Frozen rules against each other** (stamp checklist 13/14 in
   `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md`, read whole): every REQUIRED
   ban (no file outside OWNED, words.py, X4nn/B3nnn regexes, no person names) against the kit's own SPEC lines and commit
   text; a SPEC line that needs a banned shape = a correction.

## Output
The receipt file (path above): sections 1-9, then `## PROPOSED SLOT VALUES` with one line per slot S2, S3, S6, S8, S9
(measured values only, each with its instrument), then `## CORRECTIONS` numbered (wording only, each citing the kit line
and the source line that falsifies it), then `## OPEN QUESTIONS` (each with a default), then the last line.
Size: under 20 KB. Facts only; anything you could not measure says UNMEASURED and why.
