STARTABLE: YES (both kits), each with one design Question Tuesday should read first (B3069A Q1/Q2, B3069B Q2).
# B3069 DRAFTER REPORT (kits B3069A seat X479 lane F1-C, B3069B seat X480 lane F1-D). Started 2026-12-11 18:16 AEDT (`date`); finished 18:37:12 AEDT (`date`).

## BLUF
- Two kits drafted, both against FAKES, every new thing OFF or unreachable by default, each disjoint by directory from every lane named in the commission (program check, planted control fired):
  - `2026-12-11_B3069A_SEAT-X479_oxpd-flow1-card-trigger-handler.md` 18339 B, sha256 0f22117b81ba6f2c...; `.measured` 29 lines; `stamp_check.py` rc 0 (launch mode) and rc 0 with `STAMP_CHECK_REPO` = the drafter's tarball tree at 111a6156 (stamp mode; read list 127489 B, under the cap).
  - `2026-12-11_B3069B_SEAT-X480_oxpd-flow1-device-registration.md` 18432 B (exactly 18 KiB), sha256 0d6e95163b93d680...; `.measured` 23 lines; `stamp_check.py` rc 0 (launch) and rc 0 (stamp mode; read list 159725 B over the cap, PASSES on rule (a): every file >= 15360 B is ranged; kit + whole-read files 30598 B).
- **Design finding that changes lane F1-C as B3063 wrote it (MEASURED in HP's committed contract):** the OXPd 1.9 `HidReportEventTrigger` payload carries NO report bytes (`contracts/oxpd1/hp/..._domain_action_2025_01_29/actiondomain.xsd:344-368`, extending `:271-316`: serverContextId, vendorId, productId, serialNumber, timestamp, eventOrdinal). The bytes come back only in `HidReadReportActionResultPayload` (`:1201-1225`) in the ActionCompleted call after the agent answers `HidReadReportAction` (`:929-960`), which needs an `accessoryContextId`; no action-domain trigger payload carries one (HP gives it in the accessories service's `OwnedAccessoryEvent`, `..._service_accessories_2010_04_14/accessories.xsd:907-920`, the callback path the 2026-12-09 ruling, C-375, leaves unbuilt). So "decode the trigger payload" is not possible; kit B3069A has the handler answer `HidReadReportAction` + `ReserveAuthenticationContextAction`, decode from the COMPLETION, and take the context id from a host SEAM (Q1). Whether a device fires the HID trigger at all without `HidStartReading` to a callback is UNMEASURED (accessories.wsdl:524-536 says HidStartReading sends reports "as HidReportEvents to the callback").
- words.py on both frozen subjects: rc 0 each (`WORDS: clean (1 files)`); `--control`: `CONTROL FIRED: 13 of 13`. The two commission regexes in python `re` on both subjects: 0 and 0; controls `_X479_`, `b3069a/x479`, `B3069A`, `_X480_`, `b3069b/x480`, `B3069B` fired (1, 2, 1, 1, 2, 1); negatives `0x401`, `0xB3065` 0.

## Facts re-measured (instrument; frame)
- main = `111a61569bf4e4625b97947ef26a22d304795754` (`gh api -X GET repos/datasecau/OXPd_2/commits/main`, project GH_CONFIG_DIR, 18:16:21). Tarball of that sha into the drafter scratch: 1229 files (`find -type f | wc -l`), equal to B3063's count. Open PRs 0; newest merged PR 306. No branch `b3069*` (branch list filtered; control `b3050a/x466` listed).
- B3063's "owed to the first Action handler" items: BACKLOG 455, 480, 481 are all `[x]` ticked at main (records file lines 3645, 3871, 3880; closed by PRs 288/290). B3063 section 2 row 1.2 is stale on that point. Items 456 and 506 (Action cells) stay open and are not these lanes'.
- Every `file:line` in both kits was printed by `awk NR==` / `grep -n` over the tarball at 111a6156 just before writing; four pointers were corrected that way (Action README `:49-50`, xsd ends `:849`, `:1225`, action.xsd `:384`, `:504`).
- Census (frame `src/` + `tests/`, `/usr/bin/grep -r -i -l -E`): `CardTrigger|IOxpd1DeviceClients|SecurityActionSignature|RegisterActionAgent|RegisterSecurityAgent|RegisterCardReader` 0 files (control `IOxpd1ActionHandler` 7); the same names in `src/Datasec.Suite.Adapters.Oxpd1` + `src/Datasec.Suite.Server/Oxpd1` 0 (control `IOxpd1SecurityKeyStore` 5 files in src); cell prefixes CT, SG, GA, KS 0 files each (controls N 14, EK 1). All 11 new paths absent at main; `Oxpd1Client.cs`, both READMEs present.

## PRIOR WORK (what exists, why, kept)
- Action route PR 279 + hardening 287, 288, 290, 295, 302: landed with an empty dispatch and the seam off (`src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs:32-36`); KEPT, read only to both kits.
- Security core PR 280 (`AG/Security/`): library, "Nothing in the suite calls it yet" (`README.md:5`); KEPT; kit A adds the seam adapter beside it, kit B the host key store and the device registration.
- Accessories slices PRs 80, 113, 120 (`AG/Accessories/`): decoder + handler for the callback path, unwired since C-375; KEPT; kit A REUSES `Oxpd1CardDecoder` and `IOxpd1CardSink`.
- OXPd 1.x writer: closed list of 8 writes pinned at `tests/Datasec.Suite.Adapters.Oxpd1.Tests/WriteTests.cs:46` and read by a Lab undo family; kit B does NOT extend it (would ripple into a pin, the Lab and three soapAction lists) and adds a registrar beside it, plus a one-parameter optional addition to `SendAdminReadAsync` for secret scrubbing.
- Verb list: dispatch is `src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs:70-72` (read by lane A X468, which owns `Program.cs`): kit B does NOT wire its verb (Q1).
- Nothing is removed by either kit.

## Partition (both kits; program + control)
- Instrument: `<scratch>/b3069/tools/partition.py`, fnmatch globs transcribed from the OWNED/STOP lists of kits B3057A (X468), B3057B (X469), B3057C (X470), B3057D (X471), B3035A (X455), B3065A (X474), and B3063's F1-A/F1-E plus records. Result: X479 owned 7 paths, 0 hits; X480 owned 8 paths, 0 hits; X479 vs X480: 0 shared paths, 0 shared directories. CONTROL: the X480 list plus planted `src/Datasec.Suite.Server/ServerHost.cs` and `src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs`: 2 hits (lane C, PH). FIRED.
- Against the other drafter's actual kits (B3068A X477: `src/Datasec.Suite.Identity/{README.md,WorkpathCardBlobCodec.cs,ICardKeySource.cs}`, `tests/.../Identity.Tests/CardBlobCodecTests.cs`; B3068B X478: `src/Datasec.Suite.Panel/CardSignIn/{CardSignInPage,CardSignInStrings}.cs`, `.../CardSignIn/README.md`, `tests/Datasec.Suite.Panel.Tests/CardSignInPageTests.cs`, `src/Datasec.Suite.Panel/States/README.md`): exact overlap 0 and 0, shared directories 0 and 0; control (one of their paths planted) 1. Both B3068 kits' STOP lists name `Adapters.Oxpd1.Agents/**` and `Adapters.Oxpd1/**` for these two lanes (read with `grep -o -i -E`).
- Name scan of the six named kits (`grep -o -i -c`): `Adapters.Oxpd1.Agents` 0 in all but B3035A (1, its STOP list naming the merged A2 lane X457, PR 302); `Adapters.Oxpd1/` the same (B3035A 1, `src/Datasec.Suite.Adapters.Oxpd1/README.md` in the same STOP list, a finished lane: kit B owns that README, said so in its PARTITION); `RegisterCardReader` 0; `SecurityKeyStore` 0; controls: each kit's own seat id 7 to 9 hits.
- Shared files: NONE for either kit. Lane A's `Program.cs` and the verb list file are avoided (kit B Q1).

## D-decisions (drafter's, each open to Tuesday)
- D1 kit A: handler answers read + reserve together on a HID trigger from an ON reader row with a known context, seam on only (B3069A Q2). D2 kit A: one pending read per device key, 10 s default lifetime, at most 1024 devices. D3 kit A: the seam-on adapter lives in `AG/Security/` with a device-to-client seam; nothing is registered on the route (C-376: no switch before Fri 18 Dec). D4 kit B: registrar beside the writer, not in its closed list. D5 kit B: verb exit codes 16 (end unknown, as the enrol verb's) and 17 (refused); UNDO lines printed before any write; agent GUIDs printed (needed to undo), no secret, client id, token, serial or target. D6 kit B: `pollingEnabled` false, interval 60.

## Questions for Tuesday (each with a default)
- B3069A Q1 source of the reader's accessoryContextId: default (a) a host seam, filled once a device run shows the source. Q2 read AND reserve in one answer: default (a) yes. Q3 element names other than HP's schema: default refuse. Q4 seam stays off the route until after Fri 18 Dec: default yes. Q5 unpredicted red: STOP q.
- B3069B Q1 wire the verb into the verb list: default not now (wiring lane, after lane A). Q2 `RegisterOwnedAccessory`: default not in this lane; the device run decides. Q3 trigger filter: default `Unfiltered`, empty value. Q4 security agent `accessoryIds`: default none. Q5 runtime token: default random, not kept. Q6 unpredicted red: STOP q.
- For Tuesday beyond the kits: F1-F (wiring) now needs a source for the context id; if the device only fires the HID trigger after `HidStartReading` with a callback, the 1.9-only reading of C-375 does not hold for card bytes and the product owner should be asked (a card with options), not decided by a seat.

## Chain inputs (MEASURED LITERALS rule 4)
Every step's inputs exist at BASE or come from an earlier step: Step 1 clone/census/pointers (BASE + S2/S6) -> Step 2 code (BASE files read in Step 1) -> Step 3 stubs (Step 2's file list) -> Step 4 green + mutants (Steps 2-3) -> Step 5 chain (Step 4's files; S2 rules count) -> Step 6 checks (Step 5's staged diff + Step 7's message file, which Step 6 reads before commit) -> Step 7 push/hosted (S2 values). The CT06 and SG01 source vectors are printed in Step 1 from BASE before Step 2 copies them.

## UNMEASURED / NOT RUN
- No build, no test run, no mutant run: the drafter compiled nothing (both kits say so; every count of new cases, 21 and 21, is PREDICTED, computed from the CELLS lists).
- No device frame: how an M577 frames the HID trigger, whether it fires without a callback, the completion's result shape, the action and security registration answers, the `Guest:` authorization form.
- Whether `XmlSchemaSet` loads action.xsd/security.xsd with their relative imports as `ContractTests.Schemas()` loads the 2010/2013 files (imports read at `action.xsd:5-6`, `security.xsd:5`; kit B makes a load error a STOP q).
- The cards library's own 3111/15354 vector that CT06 copies: named, not printed (Step 1 prints it).
- Liveness of lanes (tmux panes, STATUS tails): not read by the drafter; Tuesday's S3.
- Model row and level (S5), hosted totals (S2), tool shas beyond words.py (S6): Tuesday's stamp slots, left `____`.

## Outside the fences (disclosure)
- Read only. Writes: the two kits, their two `.measured` sidecars, this report; scratch files under the session scratchpad (`b3069/`: main tarball, partition tool, subject files, stamp_check logs). Two of my own sidecars were moved to scratch and regenerated after kit edits (my own outputs; nothing of anyone else moved).
- Git: none in any project checkout. GitHub: `gh api -X GET` only (commits/main, pulls, branches, tarball), project GH_CONFIG_DIR. No device, tenant, Azure, HP, Jira or human contact. Read `CLARIFICATIONS.md` C-372..C-378 region (lines 4340-4372), BACKLOG items 455/456/480/481 and the open-item list, design section 12 (lines 1477-1560), the 1.9 focus plan read. Did not read `decision_queue.sh`, the ledger, any WEDNESDAY/FRIDAY tree, or the NAS library.

## Progress log (`date` in each write)
- 18:16 started; inputs read; main 111a6156 measured at 18:16:21.
- 18:20:14 contracts read; key finding drafted.
- 18:22:52 partition program run (0 hits, control fired 2).
- 18:27:52 kit B3069A written; 18:29:12 its sidecar filled, stamp_check rc 0 both modes.
- 18:34:19 kit B3069B written; then sized, sidecar filled, stamp_check rc 0 both modes; 18:36:10 cross-check with B3068's kits (0 overlap, control 1).
- 18:37:12 report completed.

DRAFT B3069: DONE
