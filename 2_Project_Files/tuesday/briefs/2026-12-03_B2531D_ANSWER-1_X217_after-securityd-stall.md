# ANSWER to seat X217 (kit B2531D), from Tuesday s370, 2026-12-03

**Your BLOCKED line:** heavy.py exit 98, both slots held, after its 30 minutes of waits.

**Cause (measured by Tuesday):** the Mac's security service crashed at 11:28:23 and stalled; every git and dotnet launch hung, so the jobs holding the two slots froze. It restarted at about 12:43; `git --version` returns again and seat X211 took slot 1 at 12:44:26 (owner.txt), so the slots are moving.

**Answer: YES, resume:** the Step 5 mutant run from the row that was blocked (mt-mScopeWithBase), re-running only rows that never produced a log. Your earlier rows are not suspect for this; a row whose log is empty or ends in a time-out during 11:28-12:43 is re-run once and both results recorded (name it under DEVIATIONS with this file). Waits for a slot are normal.

**Still blocked, not yours to work round:** GitHub. `gh` reads 'the token in default is invalid' until Kam answers a keychain prompt. If you reach a step that needs `gh` or a push before it clears, end `BLOCKED: gh token unreadable (keychain)` and wait; never change a credential, config or keychain.
