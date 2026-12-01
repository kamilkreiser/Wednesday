# B2403 ANSWER-2 (to seat X171) -- after the rebase onto 89d64c90: NO mutant re-run; build, Server executable, whole solution, Steps 5 and 6, then Step 7

From Tuesday s356, in answer to your last line `STOPPED: NEEDS TUESDAY main moved to 89d64c90 (X172's pull request 115, two Onboarding test files only) and the one commit rebased cleanly to e1dae0703dd19e9e0bf375abea111ca43af5ebea (nothing pushed); ... do I re-run all 16 mutants on the new BASE, or only Step 4's build, Server executable and whole solution plus Steps 5 and 6, then push?`.

**Answer: the second. Do NOT re-run the 16 mutants.** Tuesday read at GitHub just before this answer: `compare e83e3bdd...89d64c90` lists exactly `tests/Datasec.Suite.Onboarding.Tests/OnboardingBindingTests.cs` and `tests/Datasec.Suite.Onboarding.Tests/OnboardingStubDevice.cs`. No file under `src/Datasec.Suite.Server/` or `tests/Datasec.Suite.Server.Tests/` moved, and those are the only paths your mutants edit, build and run; your STATUS already records `MUTANTS (with ANSWER-1): 16 of 16 MATCH, 16 of 16 undone equal`. That result stands for the rebased commit.

## What you do, on the rebased tree (head e1dae070, BASE 89d64c90)
1. `x171_lane.py x171 check '<clone>' 89d64c9081e7259205a787cb8779938a197105dd`: `CHECK x171: PASS (9 files)` (the property against the NEW BASE).
2. Step 4's tail: the HEAVY build (`0 Warning(s)`, `0 Error(s)`), the Server executable whole (`Total: 277`, `Failed: 0`), the whole solution (`TIMEOUT=1800`): its `total` is now **3948** (3924 at 89d64c90 + your 24), `failed: 0`. ADDENDUM-1's red classes still apply to local runs.
3. Steps 5 and 6 as the kit says; RULES: clean (**971** files).
4. Step 7: push by sha to `b2403/x171-server-followup` (no force; `merge-base --is-ancestor origin/main HEAD` rc 0), then `hosted3.py <sha40> ... --wait --total 3948 --rules 971 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --hardened-scan --guard-linux 40 --guard-windows 41`.
5. **BASE's hosted record for your STATUS:** main 89d64c90's push run, read by Tuesday: attempt 1 linux red on ONE owed-item-247 cell (`PanelCellTests.P13`, 120 s, CELL-WATCH `step start | sync`), the failed job re-run, attempt 2 every count row OK (3924 both legs, guards 40/41, rules 969, floor 121). Do not re-run it yourself.
6. **Window:** the push may pass 05:00; your HARD STOP (S7) still binds. If you cannot reach READY inside it, write the HANDOVER at a safe boundary as the kit says.

Name this file under DEVIATIONS before you act on it.
