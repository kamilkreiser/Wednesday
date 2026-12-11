# VERDICT X490 Reader A (commission B3123, G1 round 1): OXPd_2 branch b3105a/x487-oxpd-flow1-serverhost-wiring at b68f029c

Reader A, model claude-opus-5-5. Read verbs only. Clocks by `date`: started Sat 12 Dec 2026 02:44:25 AEDT; GETs 02:44:41; written after 02:46:33.

## Inputs read whole
Commission B3123; commission B3075 (shape); kit B3105A (69 lines); kit B3111A (75 lines); ANSWER-1 B3105A-X487 (the only ANSWER file: `ls` of the briefs folder shows no B3111A ANSWER); B3105A X487 HANDOVER; B3111A X490 STATUS (whole); the 13-path diff 16066f1a..b68f029c read whole (920 added lines, 32 removed), incl. CardTapWiring.cs (218 lines) and Oxpd1CardTapWiringCellTests.cs (558 lines); commit message. Drafter reports B3105 and B3111 read whole after the first draft of this file: nothing in them changes a finding (D1-D6 and the B3111 D-lines are what the diff implements; F1/F2, the action route's Basic credential and whether the device signs, stay UNMEASURED follow-ons and are in the PR body's NOT wired list). OXPd_2 `CLAUDE.md` was not re-opened: a gap, not a finding.

## Subject by GET (GH_CONFIG_DIR = OXPd_2's, 02:44:41)
- main = fc48e96ccb54ed68b75d74865a403fe4208135c8 (PR 319 merged 2026-12-11T15:31:42Z, base 16066f1a).
- refs/heads/b3105a/x487-oxpd-flow1-serverhost-wiring = b68f029c7fcb18d90e807b08773550674e6fd880.
- compare main...b68f029c: ahead 1, behind 1, 13 files, merge base 16066f1a.
- check-runs on b68f029c: secret-scan, windows, rules, linux: all completed success.
- Open PRs: 0.
- File list (sorted), `diff` against `<lane>/gate/owned_x487.txt`: EMPTY (owned list sha256 eafc074a...ce651f, = kit B3111A R0):
  - M src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SecurityActionSignature.cs
  - M src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/README.md
  - M src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs
  - A src/Datasec.Suite.Server/Oxpd1/CardTapWiring.cs
  - M src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs
  - M src/Datasec.Suite.Server/Oxpd1/Oxpd1RegisterCardReaderVerb.cs
  - M src/Datasec.Suite.Server/Oxpd1/Oxpd1RegisterOwnedReaderVerb.cs
  - M src/Datasec.Suite.Server/README.md
  - M src/Datasec.Suite.Server/ServerHost.cs
  - M tests/Datasec.Suite.Server.Tests/AgentRouteCellTests.cs
  - A tests/Datasec.Suite.Server.Tests/Oxpd1CardTapWiringCellTests.cs
  - M tests/Datasec.Suite.Server.Tests/Oxpd1RegisterCardReaderVerbTests.cs
  - M tests/Datasec.Suite.Server.Tests/Oxpd1RegisterOwnedReaderVerbTests.cs

## PR 319 vs this lane
- PR 319's 12 files (7 added, 5 modified) are all under `src/Datasec.Suite.UniversalPrint.Cloud/`, `src/Datasec.Suite.UniversalPrint/` and `tests/Datasec.Suite.UniversalPrint.Tests/`. Intersection with this lane's 13: 0. DISJOINT.
- Dependence: none found. No csproj, slnx, packages.lock.json or `build/` file changed 16066f1a..fc48e96c; `git grep -w` at fc48e96c for each of PR 319's type names (IppAnswerReader, IppListedJob, CloudIppClient, CloudJobService, CloudIppException, CloudReleaseOutcome, ICloudJobDelivery, CloudJobServiceOptions) in `src/Datasec.Suite.Server` and `tests/Datasec.Suite.Server.Tests`: 0 each; `UniversalPrint` in this lane's added lines: 0. CardTapWiring.cs:11-12 names "the Universal Print sign-in switch" = `Panel/PanelSignInPull.cs` (Suite:UniversalPrint:SignInRelease), which PR 319 does not touch.
- After the rebase the hosted values change: rules count rises by PR 319's 7 added files (1310 -> 1317 predicted, DERIVED, to be taken from fc48e96c's own push run as the kit says) and T by PR 319's new cells.

## 1. Diff against the kits, ANSWER-1 and S4 rulings
- SPEC 1 (CTW): Oxpd1CardTapOptions keys `Suite:Oxpd1:CardTap` (:21), `Suite:Oxpd1:CardTapAgentId` (:24), ArrivalWait 2 s (:34, Q1 a); Read in PSP's form (:52-73): absent/empty/`off` Off, Ordinal `on` + HostName + non-empty GUID On, else SuiteHostException naming the key (Q6 a). Oxpd1CardTap Off (:97-103) = the former ACR statics + CardReportHost.Off + OwnedAccessoryHost.Off. On (:166-182) composes exactly SPEC 1(b): one contexts store, owned host over SecretStoreAccessoryHashStore, seam = Oxpd1SecurityActionSignature(HmacVerifier, ResponseSigner, DeviceClients), handler args in kit order, dispatch {HidTrigger, OwnedTrigger}, CardReport over handler.CallbackCredentials. Internal ctor with seam (:106). Dispose disposes the signer (:185). Three adapters with type-only ToString; lab sink one fixed line (:212, Q5 a). Contexts member (:158-160, :139) exactly as ANSWER-1: internal, read-only, set only On, null Off, doc line says it is for the cells. MATCHES.
- SPEC 2 (SH): SH:103 Off singleton removed; options + tap + the two hosts resolved from the tap after SH:132; owned route MapPost with the Category logger; action lambda adds the tap; eager resolve in the dispose-then-throw form refusing by SwitchKey; no second Oxpd1CallbackCredentials (WR02 asserts 1). MATCHES.
- SPEC 3 (ACR): only the statics removed and HandleAsync takes the tap. MATCHES ("No other line" holds).
- SPEC 4 (OAV/RCV/ROV): IsVerb + RunAsync add both verbs with ProductionPorts(store, owned); RCV host check after the path check in EPK's form, refusals `host name` / `action target`; ROV `credentialIssued` set after Issue, OWED line before `failed`, exit 8, hash kept (Q4 a). MATCHES.
- SPEC 5 (docs): SAS:19, SRM:5-11 and its table row, SRD Routes rows x3, Settings rows x2, verbs heading/section names five, Limits L1-L7 (L7 per B3111A S4 Q1). AR not edited. MATCHES.
- Cells: WR01 (10 rows) to WR09 = 18, KS04 +otherhost, RO11, A03 list += owned-event = 20 new cases as predicted. RCT also gains `Suite:HostName` in Configuration() (named by the kit).
- Changes not literally named by any kit (each judged by the kit, none a finding above Info):
  - I1: RCV:42-43 adds "; an action target on another host than `Suite:HostName` is refused." to the kit's sentence. True of the head (RCV:131-135). Info.
  - I2: OAV summary gains two sentences naming the two register verbs and "Each of the first three verbs prints one line"; SRD verbs section gains one paragraph on the two verbs (plan only without --execute, the host check, the OWED line, "Neither verb is run against a device by any cell"). Within SPEC 5's "the section names five verbs"; each sentence true at the head. Info.
  - I3: SRM drops "Later slices bring the route that runs the check before a body is parsed and binds the client id to its device" now that the seam is wired On. Consistent with the change; true at the head with the switch on. Info.
- Choices where the spec was silent, by the kit:
  - WR05 and WR06 send the card report straight to the handler the dispatch names (ReportDirectAsync, WRT:347-348), not through the card-report route. The kit's WR05 says "a card report" without a route; this keeps mCardReportHostCreds red only on WR04 as predicted (HANDOVER rationale). Accepted.
  - The eager check (SH:198-221) maps ANY exception of the tap's composition to SwitchKey, not only the missing response key. SPEC 2's form; message never carries a store value (S1 (3)(b)). Accepted.
  - The DI container owns the static `Oxpd1CardTap.Off` (factory registration) and will call its no-op Dispose at shutdown. Harmless. Info.

## 2. Comments, READMEs, commit message true at the head; hygiene
- Every new comment/README line checked against the code at b68f029c; cell references exist (HC01 in HostCensusTests.cs:78; WR01-WR09, KS04, RO11 in this diff). CardDecodeTests.cs:29 and :33 at 16066f1a hold exactly the CardA and TapAUsages WRT copies (WRT:55-59 true).
- Over the 920 added lines and the commit message: `X4nn`/`B3nnn` 0; non-ASCII 0; person names 0; `PhoneBadgePolicy|NfcRead` 0 (L7); `\.Contexts\b` under src/ at b68f029c 0 (ANSWER-1 condition 1). Commit identity kamil.kreiser@datasec.com.au both sides (repo identity).
- WHO DECIDED: grep of added lines and commit message for `product owner|kam|ruling|ruled|decid|owner`: 0 hits. No ruling is attributed to the product owner or to Kam anywhere in the diff. Nothing to print beside a CLARIFICATIONS line.
- M1 (Minor): commit body "Off, every route is served as it shipped: ... both accessories routes answer 404". The owned-event route did NOT ship mapped (BASE: no MapPost; A03's list at BASE lacks it); at the head, off, it is mapped and answers 404 with one `off 404` line. The 404 is true; "as it shipped" is not, for that one route. SRD's Routes row states it correctly. Wording only; if Tuesday rewords at the rebase/PR: "Off, the action route answers 0 operations with the seam off, and both accessories routes answer 404 (the owned-event route is now mapped and logs one `off 404` line)".

## 3. Relayed gates (from STATUS B3111A-X490 and the lane logs; NOT re-run by this reader)
| Gate | Predicted (kits) | Relayed | |
|---|---|---|---|
| S0 Server.Tests at BASE | > 0 | 1358 / failed 0 (logs/base-server.log:5-6) | OK |
| Red-first | S0+20 = 1378, failed 21 | 1378 / 21 (logs/red.log:316-317) | MATCH |
| Step 3 build / green | 0 warnings; 1378 / 0 | 0 Warning(s) 0 Error(s); 1378 / 0 (logs/x490-green.log:5-6) | MATCH |
| Mutants (10) | sets per kit B3105A Step 4 | 10 of 10 MATCH per STATUS table | MATCH (relayed; see M2) |
| Whole run | failed 0 | 6611 / 0, 6607 + 4 skipped; class 247 0, class 204 0 (logs/x490-whole.log:115-118) | OK |
| repo_rules | 1310 | 1308 before commit, 1310 after | MATCH |
| Hosted | T 6611, rules 1310, skipped 4/21, unit/floor 168/168, guard 50/51 | PASS run 48814123671: 6611 x2 each leg, skipped 4/21, GUARD 50 (linux) / 51 (windows), RULES 1310, ran 168 floor 168, secret-scan no leaks x3, controls fired (logs/x490-hosted.txt) | MATCH |
| Censuses | per kit Step 5 + S1 (3)(c) + ANSWER-1 | all clear per STATUS CENSUS | relayed |

- M2 (Minor, process): STATUS is NOT in the state commission B3123 describes. Its FIRST line reads `PROGRESS B3111A-X490: PENDING (main moved; redo per Step 7)`, the READY line was WITHDRAWN at 02:43 (WORKING line), and the file has no `READY B3111A-X490: b68f029c...` last line. The seat is re-running Steps 1/4/5 on a rebase: the clone HEAD is a560194 on fc48e96c, CardTapWiring.cs is modified in the worktree (a mutant applied), and `logs/x490-mutants-run.txt` is now 0 bytes, so the b68f029c mutant run is attested by STATUS only. This verdict gates the CONTENT of b68f029c. Before merge Tuesday should confirm the rebased sha: 13 paths `git diff b68f029c <new> -- <owned 13>` empty, a fresh READY, and hosted PASS with fc48e96c's own T and rules.

## Findings
- Blocker: none.
- Major: none.
- Minor M1: commit body "every route is served as it shipped" is false for owned-event (now mapped off with an `off 404` line).
- Minor M2: STATUS has READY withdrawn and the seat is mid-rebase re-run; the merge candidate will be a new sha, not b68f029c.
- Info I1-I3 and the silent-spec choices above: accepted by the kit.

## PR BODY

**Server: OXPd 1.x card tap wiring behind one lab switch, off by default**

What changed
- New `src/Datasec.Suite.Server/Oxpd1/CardTapWiring.cs`: `Oxpd1CardTapOptions` (the switch) and `Oxpd1CardTap` (what the three card tap routes serve).
- `ServerHost.cs` reads the switch at build, registers one tap (Off, or On over the host's secret store), resolves the card-report and owned accessory hosts from it, passes it to the action route, and maps `POST /oxpd1/accessories/owned-event`.
- `Oxpd1/ActionRoute.cs`: its two private statics (empty dispatch, seam off) move to `Oxpd1CardTap.Off`; the route builds its endpoint from the tap.
- The operator verbs `oxpd1-register-card-reader` and `oxpd1-register-owned-reader` are now in the server executable's verb list (lab). The card reader verb refuses an `--action-target` on another host than `Suite:HostName` (`action target`, exit 2) and no host name (`host name`, exit 2). The owned reader verb, failing after it issued its credential, prints `OWED unregister-accessory <pair>` before its `failed` line (exit 8; the issued hash is kept).
- Docs: Server README Routes rows (action, card-report, owned-event), Settings rows for both keys, the operator verbs section names five verbs, Limits L1-L7; the security core README and `Oxpd1SecurityActionSignature` summary say it is registered only when the lab switch is on.

The switch and its keys
- `Suite:Oxpd1:CardTap`: absent, empty or exactly `off` = off (the default). Exactly `on` (ordinal; other case, spaces, tab or newline are refused) = on, and requires `Suite:HostName`. Any other value refuses the build by the key, never its value.
- `Suite:Oxpd1:CardTapAgentId`: read only when on; the authentication agent's id, a GUID that is not empty; anything else refuses the build by this key.
- On, a secret store without the OXPd 1.9 response key refuses the build by `Suite:Oxpd1:CardTap` (the host is disposed first).
- Off: the action route answers every trigger with 0 operations with the signature seam off; card-report answers 404; owned-event is mapped and answers 404 with one `off 404` log line.
- On: one owned context store (2 s arrival wait); the owned route over its own credential set; the action route's signature seam on (OXPd HMAC check of the request, signed replies); one card trigger handler for both reader triggers with callback `https://<Suite:HostName>/oxpd1/accessories/card-report`; card-report over the handler's own credential set. A reserved card goes to a lab sink only: one fixed log line, nobody signed in.

Cells (20 new): WR01-WR09 (switch rows x10, the shipped host, owned and card-report credential sets, the whole on path through the action route, the arrival wait outside the handler's lock, the verb list, the eager refusal, the production seam 401), KS04 row `otherhost`, RO11, A03 with the owned-event route; an internal read-only `Contexts` member exists for the cells.

Measured (relayed from the lane, at b68f029c on 16066f1a): Server.Tests 1378 / failed 0 (= 1358 + 20); red-first 1378 / 21 as predicted; 10 wiring mutants each red exactly their named cells; local whole run 6611 / failed 0 (4 skipped); repo rules clean 1310 files; hosted PASS (linux and windows 6611, skipped 4 / 21, guard clean, rules 1310, unit floor 168 / 168, secret-scan no leaks). [After the rebase onto main fc48e96c: replace with the rebased run's own numbers.]

Limits
- L1 replay: card-report and owned-event take a static Basic credential per device, with no freshness; the action route's signature has a 300 s window and no nonce.
- L2: no handler time bound on the two accessories routes; the 2 s arrival wait sits outside the action route's handler bound.
- L3: one 64-entry context cap shared by every device.
- L4: the owned callback password lives in the printer's non-volatile memory; a shared record of the pair is replaced unseen.
- L5: the callback is `https://<Suite:HostName>` on port 443.
- L6: a reserved card signs nobody in.
- L7: no read channel is mapped to a proximity evidence kind of the sign-in; a card the owned HID reader yields goes only to the lab sink.

What is NOT wired / NOT run
- No sign-in: a reserved card goes only to the lab sink. The printer's sign-in is not switched.
- No flow-2 (phone badge) route; no proximity evidence mapping.
- The action route keeps its Basic credential (no runtime token); no per-device caps.
- Nothing run on a device, reader, card or frame; no deploy; no tenant. The card tap on is proved against fakes and an in-memory store only (UNMEASURED on a device). Neither register verb is run against a device by any cell.
- Not deployed; the switch is off by default.

VERDICT B3123A: GO
