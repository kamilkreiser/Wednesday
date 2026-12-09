# VERDICT B2942 on seats X409 + X410 (kits B2936A and B2940A, OXPd design docs 02 and 03, documents tier), round 2 of 2

Gate: read-only, Opus. Reads 20:25 to 20:31 AEDT 2026-12-09 (`date` 20:25:57 at the first hash, 20:31:01 before this write). `<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`, `<D>` = `<P>/1_Project_Definition/Design`, `AG` = `src/Datasec.Suite.Adapters.Oxpd1.Agents`. GitHub: GET only, `GH_CONFIG_DIR` set, repo named in every call. Main by GET at 20:27:21 = `3ab03792a5910d6c2497f4a7fd18379ebf4e8b90` (not moved; judged against it alone). Scratch (GET copies, extracted text, scripts): `/private/tmp/claude-501/s/220868367051/scratchpad/g/`.

This is not a NO GO, so it is not the second NO GO on this class.

## FOUND

1. **MINOR: the false sentences are superseded by citation, not in place.** 02 lines 502, 881, 1466 and 1474 still say, unscoped, "not built" and "no card handler exists" (`<D>/02_architecture.md:502`, `:881`, `:1466`, `:1474`; instrument: `/usr/bin/grep -n -i -o` with the not-built/absent/no-handler pattern set, positive control `not built` 36 lines in 02). The correction entry `02:1541` names each of them by line number and scopes them to the Action route. It is correct (see TESTED 3), so round 1's Major is fixed by the document's own supersede-by-line convention. That is the form the gate accepted for the 14 table rows in round 1, and it matches Tuesday's ruling Q1 = a (no line changed). The cost is that a reader at 502 or 881 gets no pointer forward: 881 points to "section 12.2", which does not carry the accessories slices, and 502 points to "section 12". Read literally, commission question (3) ("no sentence ... says") is met only through the supersession. If Tuesday wants 502 and 881 to carry an in-place pointer to 12.6, a later documents pass can add one; both lines are paragraphs and list items and take inline passages (X409 did this). Not a blocker.
2. **MINOR (same class, older text, outside both seats' passages): 02:366 (row C3) still says "The agent side (CoreWCF, spike S2) is not built; SOAP 1.2 agent endpoints for Authentication Agent, Accessories callbacks, ...".** At 3ab03792 the accessories callback endpoint is on main (`AG/Accessories/Oxpd1CheckedAccessoriesEndpoint.cs:90`), and so is the authentication agent route (`src/Datasec.Suite.Server/ServerHost.cs:202`, `MapPost(Oxpd1AgentRoute.Path, ...)`, path `/oxpd1/agents/authentication` at `Oxpd1/AgentRoute.cs:26`). X409's passage for row 366 (`02:1473`) adds only "The agent side now holds the OXPd 1.9 action agent route". X410's correction (`02:1541`) names lines 502, 881, 66 and 408, not 366. The text predates X409: it is present in `02_architecture.pre-1209.md` (count 1) and absent from `pre-1124` (count 0). Neither seat's FOR RECORDS names it. 12.6 does describe the endpoint, so the document as a whole no longer hides it. Owed to the next documents or records pass (item 451's family).
3. **INFO: the block's "`Oxpd1ContextCaller` ... can make `HidOpen` and `HidStartReading`" is true in one reading.** At `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Context.cs`, `:147` and `:152` are static factories of the record `Oxpd1ContextCall` (declared at `:95`). `:269` is `class Oxpd1ContextCaller`, which sends such a call through `CallAsync(Oxpd1ContextCall call, ...)` at `:286`, and its undo map names both (`:342-348`). `:133` ("False (the default): a dry run. True: the request is sent.") is on `Oxpd1ContextCall`. The sentence is true in that reading, and the seat disclosed it in LIMITS (STATUS X410 `:286`).
4. **INFO: the withdrawn sentence is confirmed false.** Round 1's line "no `HidOpen`/`HidStartReading` client exists" (VERDICT-X409.md:7) was wrong: `Oxpd1Context.cs:147`, `:152`, `:269` and `:133` hold at 3ab03792. X410's text carries the true sentence (`02:1538`, the paragraph after the list): the client's calls exist and nothing in the host wires or calls them. Kit defect, handled by the seat: the kit said "12 non-empty block lines" (B2940A:30), but the block has 9. X410 measured 9, quarantined its first proof log and probed all 9 (STATUS X410 `:230`).

## TESTED (with result)

- **(1) Hashes.**
  - X410's STATUS `## WRITES`: live `02_architecture.{md,docx,pdf}` = fe98e3c8..c814 / 7051fc60..6128 / a78f5ecb..3ef1 (the "after" values). `02_architecture.pre-1209b.*` and `.tools/b2940a-x410/before/*` = 735345c9..00e5 / 03562fc2..136a / 66a501d4..2eae7a (the "before" values = Stamp S2).
  - X410's "before" of 02 = X409's "after" of 02, 3 of 3 (X409 STATUS `:159-161`). Live 03 = X409's "after" (2ab4d57a / a954647d / 2dc17432): untouched.
  - Lane `render/` and `work/` hashes = the live files.
  - `find <D> -type f -newer .tools/b2936a-x409/gate/owned_x409.txt` gives exactly 15 files: X409's 12 (02 and 03 live, plus their pre-1209 copies) and X410's 3 `pre-1209b` copies. The X410 lives are among X409's 12 names. No other Design file changed since X409's Step 0.
  - Outside the lanes, newer than `owned_x410.txt`: only `Briefs/..._X410_STATUS.md`, the 6 Design files, and other seats' files (`B2910A_X402_STATUS.md`, `B2930A_X407_STATUS.md`, `.tools/b2730a-x314/tmp/...`). The BRIEF copy `cmp`-equals the stamped kit.
  - S6 tool shas: equal in both lanes. `diff render_x409.py render_x410.py` shows only the two changes the kit allows.
- **(2) Diffs** (`q2.py`).
  - pre-1209 to live 02: changed lines [15, 243, 502, 881]. Every old line is a prefix of its new line. 1461 to 1541 lines.
  - pre-1209 to live 03: changed lines [93, 499], prefix True, 928 to 934 lines.
  - The 14 table rows (02: 50 66 245 251 252 253 265 266 366 408 657; 03: 293 387 542) are byte-equal. Negative control: a mutated row 66 compares unequal.
  - X409's "after" to live 02: changed lines among 1..1527 = [] (none). `pre-1209b` is an exact prefix of live 02. The 2955 added bytes = kit block lines 37-50 with `<WRITE-DATE>` = 2026-12-09, byte-equal (control: one C-375 changed to C-376 compares unequal). 14 added lines.
- **(3) The Major is fixed, and 12.6 and the correction are true at source.** Every cited file was opened by GET at 3ab03792: the 82 files of `src/Datasec.Suite.Server/*.cs` (46), `src/Datasec.Suite.Adapters.Oxpd1/` and `AG/`.
  - Tree: 1186 blobs, truncated False. `AG/Accessories/` holds the 5 named files, plus 4 test files under `tests/.../Accessories/`.
  - `AG/Accessories/README.md`: `:3` "the first two slices of the card path on an OXPd 1.x device"; `:9-10` "one reader of one device at a time"; `:11-13` "the host's wiring of this endpoint, the registration of the owned reader"; `:19` the callback credential FIRST; `## Limits` at `:67`.
  - `Oxpd1CheckedAccessoriesEndpoint.cs`: `:90` the class; the HidReportEvent and OwnedAccessoryEvent actions at `:31`, `:34`; `TryVerify` at `:123`.
  - `Oxpd1CardDecoder.cs`: `:17` the class; `using Datasec.Suite.Cards` at `:1`.
  - `Oxpd1CardReportHandler.cs`: `:13-18` "each HidReportEvent is decoded, and each read it finished goes to the sink"; class at `:18`.
  - `Oxpd1AccessoriesEvents.cs`: `:75` `class Oxpd1HidReportEvent`, `:171` `interface IOxpd1AccessoriesCallbackHandler`.
  - `Oxpd1Context.cs`: `:133`, `:147`, `:152`, `:269` (Finding 3).
  - `AG/Action/README.md:9-10`: "0 operations ... No card, accessory or sign-in is handled here."
  - PRs by `commits?path=`: Accessories oldest `b893a4cc` (#80, merged 2026-11-29) and `c1c65984` (#113); `Oxpd1Context.cs` oldest `e078e6f6` (#69, "the six context calls"). True.
  - Host wiring, "not wired into the host": correct. In the 46 Server `.cs` files, these counts are 0: `Oxpd1CheckedAccessoriesEndpoint|Oxpd1CardReportHandler|Oxpd1CardDecoder|IOxpd1CardSink|IOxpd1AccessoriesCallbackHandler|Agents.Accessories`; `Oxpd1ContextCaller`; `Oxpd1ContextCall`; `HidOpen|HidStartReading`; `RegisterOwnedAccessory`. Controls: `Agents.Action` 1, `Oxpd1Client` 15, `Oxpd1ActionRoute` 2.
  - `ServerHost.cs:197-226` endpoint registrations: the OXPd 1.x routes are `Oxpd1AgentRoute` (`:202`), `Oxpd1ActionRoute` (`:203`) and the sign-in routes (`:204-205`); no accessories route.
  - GitHub code search (GET), repo-wide: `Oxpd1CheckedAccessoriesEndpoint` and `Oxpd1CardReportHandler` occur only in `AG/Accessories/` and its tests. `Oxpd1ContextCaller` occurs only in `src/Datasec.Suite.Adapters.Oxpd1/` and its tests: no Server or Lab file. `RegisterOwnedAccessory` occurs only in the 3 HP contract files under `contracts/oxpd1/hp/` (no call). Control: `Oxpd1ActionRoute` 3 incl. ServerHost.cs.
  - C-375 (`CLARIFICATIONS.md:4354`) and BACKLOG 451 (`BACKLOG.md:3552`) say what the block says of them.
  - Wording grep of live 02 and 03 (not built / not on main / does not exist / no card handler / no handler / absent / not implemented ..., filtered to card/accessor/hid/reader/handler/decoder/endpoint): 02 hits on 231, 366, 373, 502, 792, 878, 881, 1466, 1474 and 1541. 231, 373 and 792 concern the Recent card (a UI card, not this path); 878 is "not built-in". 502, 881, 1466 and 1474 are Finding 1, 366 is Finding 2, and 1541 is the correction itself. 03: hits on 3 and 572, the Recent card only. Positive controls: `not built` 36 and 22 lines; `HidReportEvent` 6 and 1.
- **(4) Renders.** `pdfinfo`: live 02 141 pages (pre-1209b 140) = STATUS; 03 83 = X409 STATUS.
  - `pdftotext -layout` and the `word/document.xml` text, alnum-normalised, 3 probes (start, middle, end) of each of the block's 9 non-empty lines: 27 of 27 found in both.
  - The 12.6 heading and the correction lead-in are found in both. Negative control (an absent sentence): False in both. Positive control (the 12.2 heading): True in both.
  - docx02.py's 4th argument is in `docProps/core.xml` (the title), not in the body (0 in body text), as designed.
- **(5) Scan of each seat's added text** (`q5.py`; X409-02 16294 B, X409-03 2837 B, X410-02 2955 B):
  - non-ASCII 0/0/0.
  - Stale words (`not landed|in build|pending|in progress|will land|branch|open PR|to follow|TODO|TBD`) 0/0/0.
  - Seat or brief ids (`[XRT]nnn`, `B2nnn`, `b2nnn`) 0/0/0. Negative control: planted "X410 B2940" gives 2.
  - Names and roles (Kam, Kamil, Kreiser, weekday seat names, drafter, coordinator, seat) 0/0/0.
  - Positive control "section 12": 9/1/2.
  - The rendered 02 text (PDF and Word) holds 0 of `B2940|X410|X409|B2936`.
- **(6) FOR RECORDS.**
  - X409's FOR RECORDS (STATUS `:176-182`): every listed item was correct (round 1). It omitted the accessories slices; X410's FOR RECORDS (`:277-282`) supplies them.
  - X410's FOR RECORDS is correct and complete for its change: the slices and the client's HID calls are unwired, their fate goes to item 451, X409's omission is named, the gate's "no client" line is wrong, there is no Jira attach, and the old lines are unchanged by rule.
  - Missing from both: row 366's agent-side "not built" (Finding 2).
- **Stamp of kit B2940A** (Tuesday's), judged:
  - S1: the withdrawal holds (Finding 4).
  - S2: hashes and main hold.
  - S4: Q1-Q3 = a, as applied.
  - S6: shas hold.
  - S7: the seat started 20:19:05, before the 21:18 latest start.
  - The kit's WHY censuses were re-measured equal by the seat.
  - The kit's "12 non-empty lines" was wrong (Finding 4). Its Q1 = a is the root of Finding 1.

## NOT TESTED

- S3 panes at 20:18 (past state; only the seat's own record).
- Docx and PDF visual layout beyond text presence.
- The contents of the test files under `tests/.../Accessories/`.
- Code-search coverage is GitHub's index of the default branch, used as a cross-check; the primary census is the 82 GET copies.
- Whether a device ever sends the accessories callbacks (UNMEASURED by the module itself).

## HOW

- Hashing and files: `shasum -a 256`; `ls -laT`; `find -newer` on both seats' `gate/owned_*.txt`; `cmp`; `diff`.
- Scripts in scratch, each run by `python3 -I` with a negative or positive control: `q2.py` (prefix, changed-line set, rows, block equality), `q4.py` (render probes), `q5.py` (added-text scans).
- Render text: `pdfinfo`; `pdftotext -layout`; `unzip -p word/document.xml` and `docProps/core.xml`.
- GitHub (GET only): `gh api -X GET repos/datasecau/OXPd_2/{commits/main, git/trees/3ab03792...?recursive=1, contents/<path>?ref=3ab03792... (raw, 82 files), commits?path=..., pulls/{80,113,69}, pulls/80/files, search/code?q=<name> repo:datasecau/OXPd_2}`.
- Text search: `/usr/bin/grep -n/-c/-o -i -E` with controls; `sed -n` on CLARIFICATIONS, BACKLOG, 02 and 03.
- No write outside this file; no build, push, Jira, GitHub comment or message; nothing under `4_Credentials` or `3_Access_Keys` opened (the gh config dir was used by `gh` only).

GATE B2942-X409-X410: GO WITH FINDINGS
