# COMMISSION B2662 (Tuesday s426, 2026-12-05, written after a `date` that printed 22:03:39, after PR 196's opening by s426): ONE Opus G1 gate, round 1 of 2, on OXPd PR 196 (kit B2659D, seat X280, owed 339 LIMIT-Q: the release guards' job reader refuses every workflow the rules job's spelling rule refuses), NOT LANDED

**You are a read-only gate reviewer** (Opus). Follow the form of the previous gate on this repository: read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2651_G1-GATE-X271_COMMISSION.md` and `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2651_verify/VERDICT.md`, and use that method, its read-only limits and its VERDICT shape.

**Where you may write:**
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2662_verify/`: create it, and STOP if it already holds anything. Write VERDICT.md, whose LAST line is exactly `GATE B2662-X280: <GO|GO WITH FINDINGS|NO GO> @ 0bb1e16`, plus your evidence files.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s426/g2662/`.

**Limits:**
- No write in any project folder, no GitHub or Jira write, no mail, no board post.
- In another project's checkout, use git read verbs only. For runs, fetch trees by `gh api -X GET .../tarball/<sha>` into your scratch (`python3 -I -B`, TMPDIR in scratch).
- Never open `4_Credentials/` or `3_Access_Keys/` beyond pointing `GH_CONFIG_DIR` at the path below. Never cd. Never delete.
- This lane changes Python tests and `ci.yml` only. No .NET run is needed; if you run one anyway, follow B2651's dotnet and load rules exactly.
- No device, printer or tenant call of any kind.

**Facts (Tuesday s426's reads after X280's READY, each from the tool named):**
- Repo `datasecau/OXPd_2`. Use gh under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`, GET only.
- PR 196, https://github.com/datasecau/OXPd_2/pull/196:
  - head `0bb1e160ba727b57b8a945359b078f6b36a82974` on `b2659d/x280-job-reader-refuses-what-the-rules-refuse`;
  - base = main `2e356dc0c4570c70170fd4663e94a055497db1f0` (`gh api pulls/196`, open).
- `compare main...0bb1e160`: ahead 1, behind 0, 3 files modified:
  - `.github/workflows/ci.yml` +1 -1;
  - `build/tests/test_oxpd1_edition.py` +7 -2;
  - `build/tests/test_release_followups.py` +40 -0.
- `build/release_guard.py` and `build/repo_rules.py` are byte-equal at base and head (sha256 prefixes `a0cf1db23f460e51` and `9b5c3999d154e9f7`).
- The three changed files at head hash to the STATUS's PREDICTED values (prefixes `d4c5435334932616`, `7fb9f0f89dd46266`, `f9d2dcaf0f915379`).
- Push run 47511738026 is `completed success` on head (event push). Head check-runs: rules, windows, secret-scan and linux, each success.
- The PR's own checks (CodeQL included) were NOT yet read. Read them by GET and report their state and the mergeable state.
- The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2659D_SEAT-X280_oxpd2-job-reader-refuses-what-the-rules-refuse.md`.
  - Its `## FOR TUESDAY` section holds THE G1 BRIEF. Answer every question in it.
  - Its Q-answers are Tuesday's (s425's stamp), not the product owner's.
- The STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-05_B2659D_X280_STATUS.md`.
  - READY; read whole by Tuesday s426; 133 lines.
  - Read its RED FIRST, THE MUTANTS, CHECKS, HOSTED RUN, DEVIATIONS D-1 to D-5 and FOR TUESDAY 1 and 2.
  - The logs are under the lane folder the STATUS names.
- The PR body is Tuesday's. Grade any claim in it that the diff or the STATUS does not make true.

**Your questions, beside THE G1 BRIEF's:**
1. **FOR TUESDAY 1 (the five landed rows: K08, K14, K24 and two in K25).** The seat MEASURED, with its own wrapper `r6_reach.py`, that each row now also reaches its finding through D1.
   - Confirm or refute this at head with a method of your own.
   - Say for each row which mutant of its OWN rule would now survive. If you can, run one of them at head and at base as a paired mutation.
   - Grade whether this is a defect of this PR (it weakens landed proofs) or an owed item for a later lane. **Tuesday's default is an owed item**, with the five rows re-planted in a later lane; grade against that default and say why.
2. **FOR TUESDAY 2 (the `"a":"b` edge).** Is any shape that GitHub Actions' YAML parser would read as a quoted value in a `run:` or a job key one that R6 does not refuse? Mark any claim about GitHub's parser UNMEASURED unless you can cite a measurement.
3. **DEVIATIONS D-2 (the seat's own reading aid) and D-5 (load 10.76 at Step 0).** Confirm neither could have changed what was committed.
4. **`REVIEWED_WORKFLOW`.** Confirm it holds the committed `ci.yml` exactly (its sha256 against the file at head), with `FLOOR=162` at the line the STATUS names.

**How to report findings:**
- Grade each finding Blocker, Major, Minor or Info, with FOUND, TESTED (and what was NOT tested) and HOW (the command, with positive and negative controls).
- This is round 1 of 2.
- Finish with a short reply under 120 words: the VERDICT's last line, the count of findings by grade, each Blocker or Major in one line, and the PR 196 check and mergeable state you read.
