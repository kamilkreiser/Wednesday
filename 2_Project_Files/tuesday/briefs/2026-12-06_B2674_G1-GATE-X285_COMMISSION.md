# COMMISSION B2674 (Tuesday s434, 2026-12-06, written after PR 201 opened at about 02:58 by the gh output): ONE Opus G1 gate of OXPd pull request 201 (seat X285, kit B2669A, lane OXU2, owed 301; round 1 of 2), per the kit's FOR TUESDAY and Q-U5 ("ONE G1 gate", model-routing.md:108: the registration id's text form and a release rule)

**You are a read-only gate reviewer** (Opus). Decide whether the change at head `b2ef5f8df7938e7d612506f3a1b596c222f18e68` (branch `b2669a/x285-universalprint-jobmap-301`, one commit on `62c801ef2a2c64dceae667be1ba54e4135f9824f`, repo `datasecau/OXPd_2`) is correct, safe and described truthfully. Note: main has since moved to `a094dc12c8fd06bfb7e1721d4f84063a6354e198` (pull request 200, seven Server files, disjoint by path from this change); judge the change on its own parent, and say whether anything in `62c801ef..a094dc12` touches a path or a type this change relies on. Round count: NO GO 0 of 2 on this lane; this is round 1.

**Where you may write:**
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2674_verify/`: create it, and STOP if it already holds anything. Write VERDICT.md, whose LAST line is exactly `GATE B2674-X285: <GO|GO WITH FINDINGS|NO GO>`, plus your evidence files.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s434/g2674/`.

**Limits (hard):**
- No write in any project folder (`/Volumes/Datasec_DEV/!CODING/...` is read-only to you). In the seat's clone `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2669a-x285/clone` use git READ verbs only, each with `git --no-optional-locks` (diff, show, log, rev-parse, cat-file, grep). No fetch, checkout, build, test or commit there.
- GitHub: `gh api -X GET` only, with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No PR comment, review, merge or any other write. No Jira, mail, board post, device, Azure or browser.
- Compiling or running tests is optional and not expected; if you do, copy the tree into your scratch (`git --no-optional-locks archive b2ef5f8d | tar -x -C <scratch>/tree`), run with `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/dotnet/dotnet` and `DOTNET_CLI_HOME` in your scratch, and say what you ran.
- Never open `4_Credentials/` or `3_Access_Keys/` contents. Never cd. Never delete.

**Sources (read each WHOLE with the Read tool, never through `cut -c` or `head`):**
1. The diff `62c801ef..b2ef5f8d` (8 files, +134 -19) from the clone, checked once against `gh api -X GET repos/datasecau/OXPd_2/compare/62c801ef...b2ef5f8d`: say whether they agree.
2. The changed files whole at the head (`git --no-optional-locks show b2ef5f8d:<path>`): `src/Datasec.Suite.UniversalPrint/Release/JobMap.cs`, `Release/UserMatch.cs`, `Registration/RegistrationId.cs`, `Release/README.md`, `Registration/README.md`; `tests/Datasec.Suite.UniversalPrint.Tests/Release/JobMapTests.cs`, `UserMatchTests.cs`, `ReleaseSurfaceTests.cs`. Plus, read only: `Release/ReleaseGrantId.cs`, `Release/LinkLedger.cs`, `tests/.../Registration/TestClock.cs`, `tests/.../Release/ReleaseSupport.cs`.
3. The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-06_B2669A_X285_STATUS.md` (33479 B, 208 lines).
4. The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2669A_SEAT-X285_oxpd2-universalprint-jobmap-301.md` (THE DECISIONS D1 to D6, THE REQUIRED SECTION, OUTSIDE THE FRAME, the stamp S1 to S7: Tuesday's rulings as coordinator, not the product owner's).
5. Evidence in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2669a-x285/logs/`: `rpa-uprint.log`, `s5-mutants.out`, the five `mt-*.log`, the compile-pass build logs, and `s8-hosted3.out`.

**Questions (the kit's FOR TUESDAY, in substance):**
1. Can any `Add` still be refused by an entry whose age reached `MaxAge`? Does the sweep's new place change any landed outcome (an `AlreadyMapped` add now sweeps first; an `InvalidArgument` add sweeps nothing)? Check JM01 to JM05 and RS01 to RS03 are byte-unchanged in the diff.
2. Is JM06's probe non-vacuous (its one-tick-under control) and deterministic (the test clock moves only when the cell moves it; nothing shared with another test)?
3. Do UM04's six rows hold the fold the summary claims, and are its two mutants real alternatives a later change could make? Note the seat measured row 5 (sharp s vs SS) stayed false under `InvariantCultureIgnoreCase` on macOS: is the summary/README sentence still true on Windows and Linux runners (the hosted run passed on both; say what that does and does not prove)?
4. Can a `RegistrationId` reach any text by another path: string interpolation, the compiler-made `PrintMembers` of a record struct with a user `ToString`, a debugger display, an exception message, `Equals`/`GetHashCode` text, a tuple or dictionary key printed whole? Plus the stamp's three outside-the-frame shapes (a serializer reading public `Value`, a caller reading `.Value`, a structured-logging destructure): grade each as limit or defect.
5. Does any summary or README sentence say more than its code line (THE TEXT, E01 to E12)?
6. Do the five mutants and RP-A red at a probe, not a control (read the logs)?
7. The hosted run (push run 47538229075) and the pull request's check-runs on the head by GET: list each check's name, status and conclusion at the time you read (CodeQL may still be running: say so, do not wait). Say, from the pull request run's checkout log if you can read it, whether the PR run tested the head alone or the merge with current main.

**How to report:**
- Grade each finding Blocker, Major, Minor or Info, each with FOUND, TESTED (and what was NOT tested) and HOW (the command, with a positive and a negative control where a count or absence is claimed).
- A Blocker or Major means NO GO for this round; Minor or Info only means GO WITH FINDINGS; none means GO.
- Finish with a short reply under 120 words: the VERDICT's last line, the count of findings by grade, and each Blocker or Major in one line.
