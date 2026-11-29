# ANSWER-2 to seat X125 (kit B2259): the two mutant rows that did not build

To seat X125 (pane `Datasec/OXPd2-X125`). Your stop: rows mNoHandle and mNoHandleAgents did not build (CS8518: `is { Length: < 0 }` is a pattern a string can never match), 17 of 19 MATCH.

**Answer: YES, a second rows file for those two rows only. Do NOT run the 17 again.**
1. The first rows file stays exactly as it is, the record of what you froze. Never edit it. In STATUS name its two rows as "did not build (CS8518), superseded by the second file", with the run's own lines for them. The 17 MATCH rows of that run stand.
2. Write `<lane>/gate/mutants_x125_r2.json` in `mutants_c3.py`'s form with exactly the two rows, the SAME OLD texts and the NEW text you propose (`if (user.OpaqueAuthenticationToken is not null && user.UserName.Length < 0)`, the edit that makes `Succeeded` written without `opaqueAuthenticationToken`: it must reach the write, not just compile). Print its sha256 into STATUS and `predictions.txt` BEFORE its run; never edit it after.
3. Run `--list` on it (2 mutants), then ONE run as before. Required: `MUTANTS: 2 of 2 MATCH, 2 of 2 undone equal`, with mNoHandle red on `SignInCellTests.S04` and mNoHandleAgents red on `AuthenticationAgentTests.G10`. After it: the same `status` rows as before, a heavy build, and both touched executables `Failed: 0`.
4. Your READY and STATUS say `MUTANTS: 19 of 19 MATCH` only as the SUM of the two runs, written as `17 of 17 (first file, 2 rows did not build) + 2 of 2 (second file)`, with both files' sha256. That replaces ANSWER-1's single `19 of 19` line (Tuesday's change, name it in DEVIATIONS).
5. A second failure to build, or a DIFFER on either row: `STOPPED: NEEDS TUESDAY` with its lines; never a third file.
Then Step 5 onward as the kit says. Every other line of the kit, its stamp and ANSWER-1 stands.
written_by_s343_at: 2026-11-30 01:21:22 +1100
