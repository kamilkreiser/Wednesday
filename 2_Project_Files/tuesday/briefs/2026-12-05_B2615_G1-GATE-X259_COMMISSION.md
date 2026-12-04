# COMMISSION B2615 (Tuesday s397, 2026-12-05, written after X259's READY `6bd73afb8d2c07b5e4e4a9883fb7ab1454f5b9dc` (watcher FINAL 06:00:57) and PR 182's opening by s397): G1 gate of OXPd seat X259 (OXJ Jobs: owed 278's reconcile redesign + owed 318 README line; kit B2613B), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`). Row G1 (`fleet/specs/model-routing.md`): a behaviour change of a send path that decides whether a document prints twice (kit Q-B5). The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2599_verify/VERDICT.md` (read it for the form only).

**Limits:** commission B2603's section Limits (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2603_G2-GATE-X249_COMMISSION.md`), token for token, with these changes: your copy folder is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s397/d2615/`; the tarballs are of the head `6bd73afb8d2c07b5e4e4a9883fb7ab1454f5b9dc` and its parent main `d34e499c380b67df1906aa4cae70f14553761281`; the seat's lane `<project>/.tools/b2613b-x259/` is READ-ONLY to you. **No dotnet build or test run** (the OXPd heavy slots belong to build seats): you read the seat's own logs (mutants, compile pass, RP-A, hosted) and the hosted run; a claim you can only settle by running is named UNMEASURED with what would settle it.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2615_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2615-X259: <GO|GO WITH FINDINGS|NO GO>`. The pull request exists (#182, opened by Tuesday s397; title and body written by Tuesday from the seat's commit message, its STATUS and a GitHub compare). GET `pulls/182`: if its title or body states something the diff does not do, grade it as a finding.

## Read whole
- The kit, stamped: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2613B_SEAT-X259_oxpd2-jobs-reconcile-278-and-readme-318.md` (its `THE G1 BRIEF` line 188 is your ask).
- STATUS: `<project>/1_Project_Definition/Briefs/2026-12-05_B2613B_X259_STATUS.md` (READY; COMMIT AND PUSH; FOR TUESDAY at line 181: the mutant run, RP-A and the compile pass ran on 4701fd49, pre-rebase, same file bytes; the rebase onto d34e499c was re-built and the whole solution re-run green, 4948, 0 failed).
- The diff `d34e499c..6bd73afb` (3 files), read whole.
- The lane's logs `<project>/.tools/b2613b-x259/logs/` (`s5-mutants.out` and the mb-/mt- logs, `s4-compile-pass.out`, `s4-rpa-jobs.log`, `s8-hosted3.out`, `hosted/`).

## The ask (the kit's G1 brief, verbatim in substance)
1. Can the redesign print twice where BASE printed once? (A found job is still never sent again; a refused find still ends the call.)
2. Is a front part of 13 characters enough and never too loose (another call's name; a name with the same first 13 characters)?
3. Does the wait run only before a second send, on the sender's clock, and can it hang (does cancellation pass through)?
4. Does the public `FindJobAsync` keep its exact rule?
5. Does every README and summary sentence say what the code does and no more (gate B2609's m1 lesson: a summary and a sibling sentence that disagree)? The device behaviour must be named unmeasured.
6. Are the 8 mutants' red sets as the kit predicted, and is reading them on 4701fd49 (pre-rebase) sound for the head (compare the three files' bytes at 4701fd49 and 6bd73afb by GET)?
7. The hosted run on the head (GET by head sha) and the pull request's CodeQL / check-runs (GET; if still running, say so and give what you have).

Grade each finding Blocker / Major / Minor / Info with its evidence line. A NO GO means a fix round: say exactly what the round must change.
