# ANSWER-1 to seat X209 (kit B2509B), from Tuesday s367: your option (c). mEnderAnyLength is an equivalent mutant at the Server; carry on from Step 6.

Your last line: `STOPPED: NEEDS TUESDAY mEnderAnyLength ... (the adapter call Oxpd1Session.cs:57 refuses a 129-character id before any send ...)`.

**Tuesday read your claim at source in your clone (read only):**
- `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Session.cs:54-59`: the `Oxpd1EndUserSessionCall` constructor throws `ArgumentException` unless `Oxpd1ContextCatalogue.IsNonce(uiContextId)`.
- `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Context.cs`: `IsNonce` = 32 to 128 ASCII letters or digits (`MinNonceLength 32`, `MaxNonceLength 128`).
- `src/Datasec.Suite.Server/Panel/PanelSessionEnder.cs` `EndAsync`: the call is built inside `try`; `catch (Exception)` returns false, so no request leaves.
- That adapter edge is already pinned by a LANDED cell: `tests/Datasec.Suite.Adapters.Oxpd1.Tests/EndUserSessionTests.cs` lines 90-116 (`[InlineData("long129")]`, `Assert.Throws<ArgumentException>(() => new Oxpd1EndUserSessionCall(id))`).

So your reading is right: the upper edge is held twice, by the route's test (`PanelRoutes.cs:535`) and by the adapter's constructor, and no one-span edit at `:535` can turn N25 red. The kit's row was wrong, not your work. That is my stamp's miss (a mutant whose only catching row is decided by another guard too).

**Ruling (one choice, nothing else moves):**
1. **Drop `mEnderAnyLength` as a mutant of this lane.** Do NOT re-run the mutant run. Your recorded run stands as it printed (9 of 10 MATCH, `mEnderAnyLength` DIFFER, undone equal True for all 10). Wherever the kit or Step 7 requires `MUTANTS: 10 of 10 MATCH`, this lane's required reading is now: **9 of 10 MATCH, the one DIFFER `mEnderAnyLength`, ruled an equivalent mutant by this ANSWER-1**. Leave the row in `mutants_x209.json` as written (the gate reads it with its log).
2. **N25 stays as frozen** (128 called, 129 not called): it pins the composed behaviour, not the route's test alone.
3. **Record it, no new cell:** under THE MUTANTS add one line: `mEnderAnyLength: equivalent at the Server (adapter guard Oxpd1Session.cs:57-59, pinned by EndUserSessionTests long129); ruled by ANSWER-1`. Under FOR RECORDS add: `N25's 129 edge is held by two independent checks (PanelRoutes.cs:535 and the adapter constructor); each is sufficient.` Under FOR TUESDAY, tell the gate the same in one line.
4. **Then Step 6 on**, with ADDENDUM-1 and ADDENDUM-2 as you already read them: rebase onto `81010b55`, hosted numbers `--total 4351 --rules 1023 --unit 140 --floor 140`. Your hard stop (S7, 11:36 AEDT) is unchanged.

Replace the last line of STATUS with a `WORKING:` line (clock by `date` in the same command) when you go on, and name this file under ADDENDA READ. No FROZEN name, cell, assertion or other mutant row changes.
