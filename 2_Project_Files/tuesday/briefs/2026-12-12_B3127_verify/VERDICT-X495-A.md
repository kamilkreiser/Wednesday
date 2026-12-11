# VERDICT X495 reader A (G1 gate B3127A), Datasec / OXPd_2, 2026-12-12

## Inputs read
- Commission B3127 (whole); kit B3121A (whole, SPEC 1-3, Stamp S4 rulings); seat STATUS B3121A_X495 (whole); MAIN-MOVED RULING s571 (whole).
- By GitHub GET at head 14e0edd0e97476de011ec52ef85523be5e118d7d: compare 1e4dee30...14e0edd0 (ahead 1, behind 0, 1 file: OnboardingBindingTests.cs +34 -3; patch read whole); the commit message; Oxpd1Onboarder.cs (whole), Oxpd1OnboardingDevice.cs (whole), Oxpd1Soap.cs (whole), OnboardingBindingTests.cs (whole), OnboardingFakes.cs (whole); OnboardingStubDevice.cs (AgentResultExtras line only); compare fc48e96c...1e4dee30 (file list and every .cs patch).
- Nothing was run (no build, no test, no mutant): this gate is READ.

## Findings

### Blocker
none.

### Major
none.

### Minor
- M1 (READ) Tests OnboardingBindingTests.cs:419-429 (QB15 white-space assertions): the summary at :399-401 says the text node is read from "the element the binding reads"; the cell reads `read.Answer` of a second client read, which is a separate request from the one `ListAgentsAsync` made. Same stub, same mask path, so the claim holds, but it is two reads, not the binding's own read. This is the kit's own SPEC 2 wording, so it is not a deviation. No action.

### Info
- I1 (READ) Diff versus the kit: the only changed cells are QB15, QB16 and the new QB21, as SPEC 1-3 say. QB16 refused row (:441) is the SPEC's line character for character; control row (:445) unchanged; the summary sentence "The two rows differ only in the id's parent." is added (:437). QB15: the extra read, `Answered`, `Assert.Single` of `XText`, `IsNotType<XCData>`, `Assert.Equal(" \t\n", ...)` for the white-space row only (:419-428), and the summary sentence added (:399-401). QB21 sits immediately before `NewClient` (:533-550), named as the kit says, body as the kit lists, no helper added or changed. QB12 and QB13 untouched. No assertion removed or loosened: the 3 deleted lines are the 3 rewritten summary/record lines, each only extended.
- I2 (READ) Cell by cell against the product at the head:
  - QB21: drives Oxpd1Onboarder.cs:132-135 (`if (cancellationToken.IsCancellationRequested) return ... Cancelled, removed, owed.GetRange(n, ...)`). The undo walks the manifest in reverse (:115-121: Button2, Button1, Agent); CancelAfterFirstWrite (OnboardingBindingTests.cs:637-651) cancels after the first write, a remove here, which answers Yes, so removed 1 and the check at n=1 returns Cancelled with {Button1, Agent}. With the check removed, the loop would call Remove(Button1Item) next, so `CallsAfter` has 2 entries and `Removed` is not 1 or the outcome is not Cancelled: the cell sees it by three assertions. It would also see `default => Cancelled` (:150) only if a remove threw, which this cell does not drive (U06 does).
  - QB16: drives Oxpd1OnboardingDevice.cs:131 `ids[0].Parent != record`. The refused row now has exactly one id, no child, inside syntheticPart, so only the parent clause refuses it; if the clause goes the record is read as answered and `AssertListing(false, ...)` fails. The control row differs from it only in where the id sits.
  - QB15 white space: drives :143-144 (`OnlyWhiteSpaceText`, the `XText` and `XCData` terms) and Oxpd1Soap.cs:141 with `ReaderSettings` :109-115 and the mask :393-420. mNoTextNode makes the row refused: the existing `AssertListing(true)` fails (already red at BASE per STATUS). mDropWhitespace (`IgnoreWhitespace = true`) removes the white-space-only node before the mask: `Assert.Single(...OfType<XText>())` fails on zero; only the new assertion sees this. A text node split in two (a mask that stops joining runs) fails `Single`; a CDATA node fails `IsNotType<XCData>`; a changed value fails the `Equal`. Sees all four.
  - QB12 (existing, :349) drives :74-78; QB13 (:363) drives :285: neither changed here.
- I3 (RELAYED, then checked by reading) The seat's mutant sets (STATUS lines 9-14 at BASE and 19-20 after): mNoCheckBeforeWrite {QB12}, mNoCheckBeforeRemove {} then {QB21}, mRemoveThrowEscapes {QB13}, mParentClauseGone {QB16 nested}, mNoTextNode {QB15 whitespace}, mDropWhitespace {} then {QB15 whitespace}. Relayed, NOT re-run. By reading I confirmed that each named red follows from the product line and the cell as in I2, and that mNoCheckBeforeRemove surviving at BASE is consistent with no cell cancelling between two removes (U06 cancels during a remove, QB13 throws in one remove with ONE call). Hosted run 48831502882 PASS at 14e0edd (total 6615, rules 1315) is relayed from STATUS line 35, not re-fetched.
- I4 (READ, by GET) Hygiene of the 34 added lines and the commit message: non-ASCII 0; `X4nn` or `B3nnnn` ids 0; no person name, host, address, credential or URL (the only literal is the synthetic text "synthetic" and the white space " \t\n"). Commit author and message use the repo's identity; message subject equals the kit's. Summaries are true at the head: QB21's "ONE remove and no read back" matches the code (an undo that stops reads nothing back, Oxpd1Onboarder.cs:132-135 returns before the read back); QB16's and QB15's sentences match the cells.
- I5 (READ, by GET) Main-moved ruling, ASK 4: `compare fc48e96c...1e4dee30` lists 7 files: src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Security.cs (+1 -1), src/Datasec.Suite.Identity/ICardBlobCodec.cs (+8 -3), src/Datasec.Suite.Identity/README.md (+15 -14), tests/Datasec.Suite.Adapters.Oxpd1.Tests/OwnedAccessoryRegistrationTests.cs (+2 -1), tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs (+2 -1), tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs (+1 -1), tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs (+4 -1). None is Oxpd1Onboarder.cs, Oxpd1OnboardingDevice.cs, Oxpd1Soap.cs or a file under tests/Datasec.Suite.Onboarding.Tests; no csproj, props, targets, slnx or lock file. I read every `.cs` patch whole: every changed line is inside a `///` doc comment (Oxpd1Security.cs, ICardBlobCodec.cs, the three test files), so the move is comment-only by reading, not only by the seat's count. The mutated files and the product the cells drive are therefore byte-identical at fc48e96c and 1e4dee30 (the seat also printed equal blobs QBT 16f7cee603, OB b10e1405de, OD c9d1332309, SOAP 9d7f46ff22). The seat's claim holds.
- I6 (RUN) none. (READ) the gate's own checks are by GET only.

## PR BODY

**Tests: onboarding undo cancelled between two removes, agent id control row one change away, white space read back as text**

### What changed
One test file, `tests/Datasec.Suite.Onboarding.Tests/OnboardingBindingTests.cs` (+34 -3). No product line, project file, lock file or solution file changes.

### Cells
- QB21 (new): an executed run of the agent and two buttons on the landed fake, then its undo through a port that cancels the caller's token right after the fake's first remove answered Yes. The undo ends Cancelled with one removed, the other button and the agent still owed, and the fake saw one remove and no read back. This drives the engine's check before an undo step.
- QB16: the refused row's record now holds its one id and a name inside the nested element, so the refused row and the control row differ only in the id's parent.
- QB15: the white-space row also reads the stub's agent listing through a new client and asserts the answer holds ONE text node, not CDATA, equal to white space. A reader that drops white space now turns this cell red.

### Measured (relayed)
Relayed from the seat's STATUS, measured on `Datasec.Suite.Onboarding.Tests` only (143 cells at base, 144 after), mutants run on main fc48e96c; main later moved to 1e4dee30 by 7 files, all comment-only (checked by listing the files and reading the patches):
- Before the cells: the check before a write removed: QB12 red alone; a remove that throws in the undo, the catch narrowed: QB13 red alone; the check before an undo step removed: 0 red; the reader ignoring white space: 0 red; the parent clause removed: QB16 nested row red; the text-node rule changed: QB15 white-space row red.
- After the cells: the check before an undo step removed: QB21 red; the reader ignoring white space: QB15 white-space row red; the others as before. No surplus red.
- Local whole run on the rebased head: total 6615, failed 0, skipped 4; repo rules clean (1315 files). Hosted run on 14e0edd0: PASS (total 6615 on Linux and Windows, rules 1315, secret scan success).

### Limits from the kit
L1 the cells run the landed fake and the loopback stub; how a device answers a cancelled or thrown call is unmeasured. L2 a stopped undo still does not read back its earlier rows (a product change, not in this change). L3 the mutants' red sets are measured on `Datasec.Suite.Onboarding.Tests` only; `Datasec.Suite.Server.Tests` is never run with a mutant. L4 no product line changes.

### What is NOT run
No device, tenant, Azure or HP action. `Datasec.Suite.Server.Tests` with a mutant. The BACKLOG file is not edited by this change.

### BACKLOG items it closes in part
- Item 229 (text: "the cancellation checks before a write and before an undo, and a remove that throws in the undo, are driven by no test"): the cell half. The check before a write (QB12) and a throwing remove (QB13) were already driven at main; the check before an undo step is now driven by QB21. The read back on a stopped undo stays owed (a product change).
- Item 259 points 1 and 2: the refused and control rows of QB16 now differ in one place; that QB15's white-space row reaches the binding as a text node is now proved by a run, not by reading. Points 3 and 4 are untouched.

VERDICT B3127A: GO
