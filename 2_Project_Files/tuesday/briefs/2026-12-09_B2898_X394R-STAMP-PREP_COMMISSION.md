# B2898: STAMP prep for kit X394R (B2890A), Datasec / OXPd_2 only

Commissioned by Tuesday s510, 2026-12-09. Read-only. Output: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2898_X394R-STAMP-PREP.md`, last line `B2898 DONE: <n> findings, <m> STOP-class`.

## Job
Kit to check: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2890A_SEAT-X394R_oxpd2-contracts-b11-refresh.md` (read it WHOLE with the Read tool). Its drafter report: `..._B2890_DRAFTER-REPORT.md`. The kit it re-runs: `..._B2882B_SEAT-X394_oxpd2-contracts-b11-refresh.md` (stopped 11:40 on a generator NotSupportedException for one-arm anyOf wrappers); the generator fix that unblocks it is X397 (kit `..._B2886A_SEAT-X397_oxpd2-generator-b11-shapes.md`, gate `..._B2894_verify/VERDICT-X397.md`, landed as PR 272). Stamp checklist: `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md` (16 items; read whole).

**Main moved since the kit was drafted.** OXPd main is now `b17d6619474eef5b3a782f92af78e9b5eacb094c`: PR 272 (X397 generator, +8 tests by its kit), PR 273 (X389, PrintStub.cs, 0 tests), PR 274 (X395 phone link, -3 tests by its kit). Re-derive at b17d6619.

Do, at b17d6619 unless stated, each with MEASURED / DERIVED / RELAYED marks and the instrument inline:
1. Item 3: every kit sentence about what code, the generator or tests DO, source line printed beside it.
2. Item 2: who decided. The kit relies on Kam's card `hp-spec-files-in-repo-1121` = b and his 2026-12-09 07:25 Beta 11 post; Tuesday's reading that card b covers Beta 11 was told to him at 10:49 (s508). Run `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/decision_queue.sh show hp-spec-files-in-repo-1121` (header first) and say whether the kit states that reading as Tuesday's, not Kam's.
3. The generator, as landed: run the generator logic read-only in YOUR scratchpad over the Beta 11 inputs the kit names (source: the path the kit gives, e.g. under `/Volumes/DEV-Working/Datasec/WIP/OXPd2-SDK-Beta-11`; copy into the scratchpad, never write there) ONLY if it needs no build of the OXPd solution; otherwise read the generator code at b17d6619 and say, input by input, whether any shape X397's rule table did not cover remains (census across ALL 36 inputs, positive control: the one-arm anyOf count that was 33).
4. Items 5, 6, 13 (mutants, if the kit has any): OLD occurs once, NEW compiles in principle, red list vs CENSUS.
5. Item 14: each REFUSE AT ONCE line against today's tree (branch prefix by `gh api .../git/matching-refs/heads/<prefix>` with a positive control; `<project>/.tools/b2890a-x394r` absent by `ls -d` with a control; the OLD lane `.tools/` of X394 still holding uncommitted work: report what `ls` shows, do not touch it). Say which fire today.
6. Item 16: state words (`not landed`, `in build`, `live`, `owed`, `stopped`) and lane/PR names (X389, X394, X395, X397, X398, PR 272, 273, 274) that b17d6619 falsifies, with corrected wording.
7. S2 numbers: hosted total and rules count at b17d6619 (STATUS files under `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-09_*_STATUS.md` for X395 (B2887A), X389 (B2867D), X397 (B2886A) carry measured totals), and the kit's own delta and rules after (a new tracked file is +1 rule: `repo_rules.py` judges `git ls-files`).
8. Partition: kit X398 (`..._B2891A_SEAT-X398_oxpd2-phone-link-routes.md`) will run at the same time in `SV/`, `ST/` and `HB/`. Confirm by the two kits' owned-path lists that they are disjoint, and that both cannot collide on a shared generated file or test project.
9. S6: sha256 of the tool files the kit names, by `shasum -a 256`.

## How
- Code read ONLY by `gh api repos/datasecau/OXPd_2/contents/<path>?ref=<sha>` with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`, into your own scratchpad. In the OXPd_2 checkout: git read verbs only, never fetch/checkout/worktree; prefer GET.
- Every zero gets a positive control from the same file. Clocks from `date` in the same command. Never `cd` (a hook refuses it). Never discard stderr.
- Section 4 of your output: a ready sidecar block, one line per claim id (`<id> | <what was run> -> <what it printed>`) for the ids `python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py <kit>` lists (run read-only, WITHOUT --init).

## Do not
Edit the kit, write a `.measured` file, write anything in any project folder or in the SDK folder, run a git write verb, launch, message, post or mail anyone. You do not stamp: Tuesday stamps.
