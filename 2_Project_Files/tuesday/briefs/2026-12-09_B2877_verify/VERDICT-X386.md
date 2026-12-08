# VERDICT B2877 / X386 (G1 gate, round 1 of 2, read-only), 2026-12-09 ~08:30 AEDT

Head eab200b5e4fe64f4af6c168103fa44bb05792601, branch b2867a/x386-secret-put-held-file-bound, main ebfddddbb59211f76aa3a82f510be23cbcb1ec4b.
`VB` = src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs at head; `OV` = tests/Datasec.Suite.Server.Tests/Oxpd1OnboardAgentVerbTests.cs at head.

## FOUND

F1 | Minor | commit message of eab200b5 ("a file that passes the length check cannot grow before the read through this verb"), STATUS FOR RECORDS, kit WHY "Reachability" | instrument: reading VB:160-188.
The claim is true only as a statement about TEST seams. By reading it is false for production: VB:161/VB:168 read the file's state once (FileInfo cache), and VB:176 opens the path again later. Any other process with write access to the file or its folder can append to it, or rename a larger file over the path, between VB:168 and VB:176. VB:185's byte bound is then the ONLY thing stopping an over-1024 value from reaching `store.Put` (VB:190). The same window applies to VB:162-163's link/device refusals (a symlink or FIFO swapped in after the check; File.ReadAllBytesAsync follows links, and a FIFO would block the read). So VB:185 matters, and no row protects it. mBytesBoundDropped survives (Failed 0, MEASURED by the seat, s4-tserver.log:118; the 0-failure run is consistent with that). The commit text that would land on main says the bound cannot be reached. A reader could take that as permission to delete VB:185 as dead code, and every row would stay green. That is the commission's "a product change that would weaken either bound while every row stays green" case: it was already known and ruled a named limit (S4 Q1(a)), but the repository text now gives the wrong reason for it. Fix at squash: reword to "no test seam lets a file grow between the length read and the read; in production a concurrent writer can, and VB:185 is the bound that holds then; it has no row of its own." Not a blocker: the code is unchanged and VB:185 is still there.

F2 | Info | VB:160-176 (pre-existing, product, out of this lane's scope) | instrument: reading.
The time-of-check/time-of-use window between the stat at VB:161-168 and the open at VB:176 belongs to the product. Who can supply a value: only an operator running the server executable locally (VB:14-15, "no route reaches them"), with a path they choose, plus anyone who can write to that path or its folder while the verb runs. The impact is limited: the value still has to pass VB:185 and IsValueShape. A FIFO or a huge file could hang the run or use a lot of memory. Record it on BACKLOG 425 next to the named limit; no change is owed by this kit.

F3 | Info | kit WHY, "PREDICTED on macOS, Linux and Windows" | instrument: hosted job logs + reading.
The 1024 control is MEASURED green on macOS (s2-sel, Total 2 Failed 0). On linux and windows it is DERIVED: the hosted totals are 5938 with failed 0, but the hosted logs print no per-test lines, so no OV12 row is seen by name. The derivation is sound (see TESTED Q2). The mutants were run on macOS only, so the 1025 row's dependence on VB:168 is measured there and derived elsewhere.

No Blocker. No Major.

## TESTED

- Q1 (callers, bounds): SecretPutAsync's callers are RunAsync (VB:117, an operator verb, no route) and the tests (OV, SecretPutEntraTests). OV12 1025 proves VB:168 runs before the read. Under mFileBoundDropped the read is reached, the hold refuses it, and the answer is `file` (mt-mFileBoundDropped.log:5-12: OV12 `(length: 1025, word: "value shape") [FAIL]`, Expected `...value shape\n`, Actual `...file\n`, OV:387). That is an assertion failure, not a time-out. VB:185 cannot be killed alone: TRUE only for deterministic tests. FALSE as a statement about production (F1).
- Q2 (the hold as a control): the 1024 row expects `file`. If the hold failed to block the read, 1024 'A's pass VB:185 and IsValueShape, the exit is 0, and the row goes red (OV:383). So a green 1024 row means the read was refused. Its `file` cannot come from VB:165: the 1025 row reaches VB:168 (`value shape`) on the same kind of held file, so VB:161-163 pass for held files and the 1024 `file` comes from VB:178-180. The 1025 row cannot pass because of a different refusal word: the exact output string is asserted (OV:387). If VB:168 were missing and the hold failed, the 1025 row would still go green through VB:185; the 1024 control rules that out wherever it runs. Hosted linux and windows are green with +2 tests (job logs below), and no DOTNET_SYSTEM_IO_DISABLEFILELOCKING appears in the repository (git grep at head: none). The same hold pattern is already used and hosted-green in tests/Datasec.Suite.Secrets.Tests/InventoryTests.cs:426.
- Q3 (mutant logs): mutants.out: mFileBoundDropped Total 1186 Failed 1, red OV12 only, MATCH, undone equal True. mHighBytesTaken Total 1186 Failed 1, red OV08 `nonascii` only (mt-mHighBytesTaken.log:5-10, Assert.Equal Expected 2 Actual 0 at OV:295), MATCH, undone equal True. Both are assertion kills; neither is a time-out or load error. Survivor mBytesBoundDropped: s4-tserver.log:118 `Total: 1186, Errors: 0, Failed: 0`.
- Q4 (existing cells): the compare GET shows 1 file, +29 -0. The diff is a pure insertion at OV:365-393 after OV11's `}` (OV:364), so no line of OV07, OV08, OV10, OV11 or EV01-EV04 changed. OV12 uses its own GUID temp path and a new MemorySecretStore, and shares no state with them. The mutant runs show every OV08 and EV row green apart from the one expected red.
- Q5 (hosted, by GET at 08:29-08:30): compare main...head: ahead 1, behind 0, merge base ebfddddb. Run 48163606990: push, head eab200b5, attempt 1, completed success. Jobs and check runs rules, linux, windows and secret-scan are all success. Job logs (`gh api -X GET --allow-escape-sequences .../actions/jobs/<id>/logs`): linux 147822393714 `total: 5938` x2, `failed: 0`, `skipped: 4`, `0 Warning(s)`, GUARD clean 48 / 46 (oxpd1). Windows 147822393777 `total: 5938` x2, `failed: 0`, `skipped: 21`, GUARD clean 49 / 47 (oxpd1). Rules 147822393315 `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1172 files)`. main is still ebfddddb; open PRs 0.
- Q6 (secrets and names): the added lines and the commit message hold 0 non-ASCII bytes (grep -P over the `+` lines and over the message). They hold no B-number, seat id, Tuesday/Wednesday, personal name, address, URL or key pattern. The only hit was the standard Co-Authored-By trailer (noreply address). "BACKLOG.md item 425" is a backlog item number, not a B-number. The values are synthetic ('A' bytes, the existing `AdminSecret` constant at OV:26).
- Q7 (PRIOR WORK): at the base, git grep finds no OV12_ in the Server tests and no FileShare.None in OV, which is consistent with the head diff being the only addition. Open PRs 0 (GET). The two named branches show as landed in the seat's record; their PR states were not re-GET by me (NOT TESTED). There is no other OV12 in this class.
- Kit Stamp rulings: Q1(a) (record VB:185 as a named limit and go on to READY) is acceptable for a tests-only lane, provided the landed wording is corrected (F1). Q2(a) (nonascii mutant only, no new row) is adequate: mHighBytesTaken is killed only by the nonascii row. Q3(a) did not arise.

## NOT TESTED

- No build, test or mutant run by this gate (read-only). The macOS numbers are the seat's logs, read by me.
- Per-row hosted output for OV12 (the hosted logs carry totals only).
- PR states of b2836c/x373 and b2552s/x230 (the seat's claim, not re-GET).
- CodeQL (Tuesday's, on the PR).

## HOW

The commission and the kit were read whole. The STATUS was read whole, as claims. The diff came from the clone (`git diff` base..head, `git show head:OV`, `git show head:VB`) and from the compare GET. Mutant and survivor logs were grepped under .tools/b2867a-x386/logs. GitHub reads were GET only, with GH_CONFIG_DIR as named. Nothing was opened under 4_Credentials or 3_Access_Keys, and this file is the only write.

GATE B2877-X386: GO WITH FINDINGS
