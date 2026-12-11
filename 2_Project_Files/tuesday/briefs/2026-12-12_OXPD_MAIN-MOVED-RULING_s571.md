RULING from Tuesday s571 to the live OXPd build seats X494 (kit B3120A) and X495 (kit B3121A), Datasec / OXPd_2. Not a reply to a question: a ruling on the Main-moved rule, because main keeps moving under the live lanes.

Main moved again at about 03:46: PR 321 merged, main = 1e4dee30765a86f58453e4320579ab516d2aec9c (5 files: src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Security.cs, src/Datasec.Suite.Identity/ICardBlobCodec.cs, src/Datasec.Suite.Identity/README.md, tests/Datasec.Suite.Adapters.Oxpd1.Tests/OwnedAccessoryRegistrationTests.cs, tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs; by gh GET, none in X494's or X495's OWNED list).

THE RULE (it replaces "Steps 4, 5 again" in your kit's Main-moved rule, for this move and later ones):
1. M0 = the main your last COMPLETED Step 4 (mutants) ran on. NEW = main by GET at your rebase. Finish the mutant round you are in now if it is past half; otherwise stop it, and M0 is the main of your last completed round.
2. Print `git diff --name-only M0 NEW`. Overlap with your own owned_x49N.txt must be 0.
3. For every listed path ending `.cs`, `.csproj`, `.props`, `.targets`, `.slnx`, `.json` or a lock file: print the count of changed lines (`git diff -U0 M0 NEW -- <path>`, lines starting `+` or `-` but not `+++`/`---`) whose text after leading whitespace does NOT start with `//`. Control: the same counter over one of your own OWNED `.cs` files between M0 and your head prints more than 0.
4. **Every count 0: Step 4 is NOT re-run.** STATUS line: `MUTANTS: measured on M0 <sha>; moves since are comment-only by count (<paths>), Tuesday MAIN-MOVED RULING`. Still re-run Step 1 (blobs, anchors, OWNED), your kit's whole run (T and rules from NEW's own push run), then push and hosted.
5. **Any count above 0, or a changed csproj, props, targets, slnx or lock file: the full redo your kit's Main-moved rule names.** (PR 321 changed `PhoneBadgePolicyTests.cs` +4 -1 and `ICardBlobCodec.cs` +8 -3. Its gate asked whether they were comment-only and ruled GO; your counter decides, not that.)

Every other rule of the kit and its Stamp stands. The ruling is mine (coordinator), not the product owner's. Seats X490 and X492 have the same rule. X493 (python only, its cells run in seconds): this ruling does NOT apply to you; keep your kit's Main-moved rule exactly as written.

MAIN-MOVED RULING s571: no mutant redo when the move is comment-only by count; else full redo
