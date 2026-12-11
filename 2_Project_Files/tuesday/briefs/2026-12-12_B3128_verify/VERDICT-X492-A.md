# VERDICT X492 (G1 gate B3128, reader A)

Subject: branch b3115a/x492-oxpd-c1-cells at f2a29d13443e45af980d3f452835b17434b0590f, one commit on main 1e4dee30765a86f58453e4320579ab516d2aec9c. Read-only; GitHub GET only.

## Inputs read
- Commission B3128 (whole); kit B3115A (77 lines, whole, SPEC, CELLS, mutant table, Stamp S1-S8); seat STATUS (39 lines, whole); Tuesday's main-moved ruling s571 (whole).
- By GET: compare 1e4dee30...f2a29d13 (ahead 1, behind 0, 3 files, +85 -2 as the commission says; full diff read); contents at f2a29d13 of Oxpd1ActionEndpoint.cs, Oxpd1CardTriggerHandler.cs, PhoneBadgePolicy.cs, CardTriggerHandlerTests.cs (rig); compare fc48e96c...1e4dee30 with patches.

## Findings

### Blocker
None.

### Major
None.

### Minor
- M1 (READ) ActionEndpointTests.cs N26 (the added Fact): the census counts raw text, comments included. A future doc comment in Oxpd1ActionEndpoint.cs that writes `Parse(`, `.Load(`, `XmlReader` or `XmlDocument` turns N26 red with no parse present. Today the file holds none (grep at head: only lines 102 and 115 match the census words). This is the kit's L1 form (K13's form) and is not a defect; noted only.
- M2 (READ) N26 last assertion is `Assert.True(IndexOf(...) < IndexOf(...))` with no message; a red shows no value. Kit form; not a defect.

### Info
- I1 (READ) Ask 1, cells. Diff is exactly the kit's SPEC: N26 after N25 with the two helpers `Root`, `Count`; summary line 11 now `(N01 to N26)`; CT20 after CT19 in CT19's form, summary `(CT01 to CT20)`; PPT two InlineData rows after the index-0 row. Assertions of N26: Parser(envelope) 1, Parser( 1, seam line 1, signature.IsDeviceClient( 1, Parse( 0, .Load( 0, LoadXml 0, XmlReader 0, XmlDocument 0, ordinal order; all as SPEC 1. CT20 steps (a) to (g) as SPEC 2 (sink empty, one operation, sink empty, one operation, sink empty, one taken with CardB). Rows: python at the reader's side: both 32 chars, non-hex only at index 16 and only at index 31. Removed lines: 2, both are the class-summary range numbers (+1 each); no assertion removed or loosened. Q4 (a): one Fact. 3 files, all in OWNED, no product file.
- I2 (READ, product at head) Ask 2, per cell.
  - N26: Oxpd1ActionEndpoint.cs:32 `internal Func<byte[], XDocument?> Parser { get; init; } = Oxpd1AuthenticationAgentEndpoint.Parse;`, :102 `&& signature.IsDeviceClient(device, clientId);`, :115 `XElement? root = Parser(envelope)?.Root;`. Head counts by grep: Parser( 1 (115), Parser(envelope) 1, IsDeviceClient( 1, Parse( 0, Load/LoadXml/XmlReader/XmlDocument 0; 102 precedes 115, so the cell is green. A direct parse added beside 115 (Parse(, XmlReader) raises a census count above 0, red; the bypass of the seam at :115 drops Parser( to 0, red; moving the parse above the signature check at :96-113 flips the ordinal order, red. Sees all that; does not see a parse in another file (L1).
  - CT20: Oxpd1CardTriggerHandler.cs: completion returns when no reserve (:157), expiry Clear (:162-165), ordinal id check (:168), card-report expiry Clear (:210-213), hold gate `session.Card is null && session.ReserveId is null` (:216), `session.ReserveId = trigger.OperationId` (:355). Traced by hand: tap A holds A; Hid() reserves `first` (distinct Guid per call, rig line 577); advance 11 s over the 10 s lifetime (:121); tap B: expiry Clear at :212 then B held; (d) ReserveId null so :157 returns, sink empty; (e) second reserve set; (f) first id fails :168; (g) second id matches, takes B. Green at head. mExpiryKeepsReserve (:212 Clear to Card = null): B is not held (:216 needs ReserveId null), (e) Single fails, red. mLateTakesNewCard (that plus :216 drop): B held with the old reserve, (d) matches and takes B, sink not empty, red. mAnyId (:168 removed): (f) matches any id, red. mReserveCheckGone (:216 clause alone): Clear at :212 already nulls ReserveId, so the clause is redundant and the cell stays green, as the kit says (L3).
  - BG18 rows: PhoneBadgePolicy.cs:106-122, loop at :113 `foreach (char c in badgeId)`, refusal at :115. Index-16 row: a first-char-only check passes it (red under mFirstCharOnly and mFirstAndLastOnly); index-31 row: a first-char-only check passes it (red under mFirstCharOnly), a first-and-last check refuses it (stays green under mFirstAndLastOnly). Matches the table.
- I3 Mutants, relayed vs checked. RELAYED (seat STATUS lines 12, 31, round 1 on fc48e96c): 9 of 9 MATCH, 0 compile errors, each anchor count 1, each undone byte-equal, no superset red. NOT re-run by this reader (read-only, no build). CHECKED by reading: the red or green of each of the 9 by the product lines in I2 above agrees with the relayed sets for every mutant; mAnyId's CT08, CT15 are X486's earlier measurement (relayed, not re-read).
- I4 (READ) Ask 4, main moved. GET compare fc48e96c...1e4dee30: 2 commits, 7 files: src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Security.cs, src/Datasec.Suite.Identity/ICardBlobCodec.cs, src/Datasec.Suite.Identity/README.md, tests/Datasec.Suite.Adapters.Oxpd1.Tests/OwnedAccessoryRegistrationTests.cs, tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs, tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs, tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs. None is Oxpd1ActionEndpoint.cs, Oxpd1CardTriggerHandler.cs or PhoneBadgePolicy.cs, none is a cell file of this lane. I read the patch of the six .cs files: every + and - line starts with `///` (doc comments) after whitespace, so the non-comment count is 0 in each (the seat's own count is 0 each; agrees). No csproj, props, targets, slnx, json or lock file in the list. The claim "mutants ran on an earlier main, the move was comment-only" holds, and the product files the cells drive are byte-equal M0 to NEW by this list.
- I5 (READ) Ask 3, hygiene. Added lines (85): non-ASCII 0 (grep -P); X4nn / B3nnn ids 0; no person name, real host, credential; values synthetic (card-a style ids, hex strings). The summaries are true at the head: N26's summary describes what the cell counts and its limit; CT20's summary matches steps (a) to (g); class summaries read N26 and CT20 as the last cells. The word "ASSUMPTION"/"UNMEASURED" form of the class is kept.
- I6 Hosted result relayed (STATUS line 26): run 48831388084 PASS at f2a29d13, total 6618, rules 1315. Not re-read by this reader.

## PR BODY
**Tests: the action route's parse through its seam, a late reserve completion, phone badge ids with a non-hex middle and end**

### What changed
Test files only, three of them, one commit; no product line, project file or lock file. Closes the test halves of three backlog items: the action endpoint's parse beside its seam, a late completion of an expired reserve after a new card, and phone badge ids that are non-hex only in the middle or at the end.

### Cells
- N26 (Oxpd1.Agents.Tests, ActionEndpointTests): reads the endpoint's source and counts: the seam is called once on the bytes read (`Parser(envelope)`), its default is the strict parse, the signing client's binding is checked once and before the seam's call, and no line parses or loads XML under the names Parse, Load, LoadXml, XmlReader, XmlDocument. Summary range now N01 to N26.
- CT20 (Oxpd1.Agents.Tests, CardTriggerHandlerTests): tap A and its reserve, the lifetime passes, tap B; a completion of A's reserve reaches no sink; the handler answers one Reserve for tap B; A's id again reaches no sink; B's completion hands the sink tap B's card. Summary range now CT01 to CT20.
- BG18 (SignIn.Tests, PhoneProximityLevelTests): two rows of 32 characters, one non-hex at index 16 only, one at index 31 only.
- New cases: 4 (Agents.Tests +2, SignIn.Tests +2). Each pins behaviour already in main.

### Measured (relayed)
From the author's lane, not re-run by the reviewer: Agents.Tests 412 to 414 and SignIn.Tests 118 to 120, failed 0, warnings 0; whole solution total 6618, failed 0, skipped 4; repo rules clean at 1315; hosted run 48831388084 passes (total 6618 on both legs, rules 1315). Nine product mutants, each compiled, run and undone byte-equal, on the main before the last two moves: a direct parse beside the seam, a direct reader beside the seam, a bypass of the seam (N26; the bypass also N25), an expiry that keeps the reserve and the same with the hold gate loosened (CT20), an id check removed (CT08, CT15, CT20), a first-character-only and a first-and-last-only badge check (BG18's rows: the first-character mutant turns both new rows red, the first-and-last mutant only the index-16 row); the redundant reserve check dropped on its own turns nothing red. The two later main moves changed comments only (all changed lines are doc comments, none in a file these cells drive).

### Limits from the kit
- L1 N26 is a census of one file's text: a parse through a helper in another file, or under a name the census does not list, is not seen.
- L2 CT20 is a fakes cell; how a device frames a late completion is unmeasured, as the class summary says.
- L3 The redundant `ReserveId` check in the card-report path stays; the dropped-check mutant stays green, which supports the claim that it is equivalent on these cells.
- L4 No product line changes, so no behaviour changes.

### What is NOT run
Any device, printer, tenant, Azure, HP or reader action. No mutant round on the final main (comment-only moves by count). No new mutant by the reviewer.

### BACKLOG items closed in part
- 506: the source cell for a parse beside the seam (N26); the item's "N01 to N24" summary is now N01 to N26.
- 515: the test half, BG18's two rows with a non-hex character at index 16 only and at index 31 only.
- 516: the test half, CT20 (an expired reserve, a new card held, then a late completion of the old id). The code half (the redundant `ReserveId` check) stays open.

VERDICT B3128A: GO
