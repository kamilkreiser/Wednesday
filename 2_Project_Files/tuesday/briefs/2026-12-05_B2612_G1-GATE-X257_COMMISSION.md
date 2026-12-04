# COMMISSION B2612 (Tuesday s395, 2026-12-05, written after X257 pushed `39eae5220c8a017a35db7d064eb08fec5cbc0d84` and Tuesday edited PR 178's title and body): G1 gate of OXPd PR 178 (release checks, lanes X255 + X257; kits B2605C and B2610), **ROUND 2 of 2, THE LAST**

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`). Row G1 (the release pipeline's own checks). The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2599_verify/VERDICT.md` (form only). **There is no round 3: a NO GO here goes to the product owner as a card**, so grade carefully: a Major must be a real fail-open or a false claim, with its evidence.

**Limits:** commission B2603's section Limits (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2603_G2-GATE-X249_COMMISSION.md`), token for token, with these changes: your copy folder is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s395/d2612/`; the tarballs are of the head `39eae5220c8a017a35db7d064eb08fec5cbc0d84`, FIRST `d09dc8465f83b3cb94a05b236d16c0f87cb1cf27` and BASE `e5faf6b545c7094df66a2e5995013003da4c9124`; the seat's lane `<project>/.tools/b2610-x257/` is READ-ONLY to you. You MAY run the Python unittest suite (`python3 -I -B -m unittest discover -s <tree>/build/tests`) on your own tarball copies in your copy folder, and your own probes there; no dotnet. Never `cd` in Bash (a hook refuses it).

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2612_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2612-X257: <GO|GO WITH FINDINGS|NO GO>`. GET `pulls/178`: its title and body were rewritten by Tuesday after the push; if they state something the diff does not do, grade it.

## Read whole
- Round 1's verdict: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2608_verify/VERDICT.md` (M1, M2, m3: the things this round must close).
- The round-2 kit, stamped: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2610_SEAT-X257_oxpd2-x255-round2-plain-jobs-fix.md` (THE DECISIONS, the S4 answers, FOR TUESDAY's G1 brief), and Tuesday's answers `2026-12-05_B2610_ANSWER-1_X257_unrelated-windows-red.md` in the same folder.
- STATUS `<project>/1_Project_Definition/Briefs/2026-12-05_B2610_X257_STATUS.md`.
- The diff `d09dc846..39eae522` (2 files) whole, and `e5faf6b5..39eae522` (3 files).
- The lane's logs `<project>/.tools/b2610-x257/logs/` (red-first, green, the 25 MUTANT lines and logs, checks).

## The ask (the kit's FOR TUESDAY G1 brief)
1. Can any job key, in any position of a job's body (before, among or after its steps), leave the job in the plain set?
2. Can any line under `jobs:` that `jobs()` reads as part of another job leave the set non-empty (a comment or a quote on a key, a tab, a line of 1, 3 or 5 spaces, a flow-style job `  x: {}`, a job named twice, a line before the first job key, a document marker `---`)? Probe each yourself.
3. Is the new plain set a subset of FIRST's for every workflow (the drafter's argument and its fuzz)?
4. Does any new branch make a plain job of today's `ci.yml` non-plain (K06, E10, K24 to K26 green)?
5. Does K23 accept any swallow of a `RuntimeError`, `ValueError` or `OSError` that ends clean?
6. Are `ci.yml` and `release_guard.py` byte-equal to FIRST, and `REVIEWED_WORKFLOW` held? Still 0 new `def test_` (FLOOR 159)?
7. Checks on the head: the push run `47386969565` windows went red on `PanelRouteCellTests.R08` (a .NET Server cell, connection reset); the pull-request run `47386981121` is green on every job. Tuesday ruled the red unrelated (ANSWER-1): confirm or refute from the logs (`gh run view --log-failed` by GET is allowed) and that no file of this PR can reach R08. CodeQL on the PR.
8. Are M1, M2 and m3 of round 1 closed?

Grade each finding Blocker / Major / Minor / Info with its evidence line. A NO GO must say exactly what is wrong and what a fix would change.
