# B3074 ANALYSIS: kit C (B3069A, seat X479) against HP's OXPd 1.9 Action card demo

Analyst B3074 for Tuesday, Fri 2026-12-11, written 19:01 AEDT (`date`). Read only; the only write is this file.
Marks: MEASURED (read at source, line printed), DERIVED (reasoned from measured lines), UNMEASURED.
Aliases: `SAA` = HP demo `CloudAuthPullPrint.Core/Agents/SecureActionAgent.cs`; `ACH` = `.../Agents/AccessoriesCallbackHandler.cs`; `INS` = `CloudAuthPullPrintDemoInstructions.md`; `PRG` = `CloudAuthPullPrint.Server/Program.cs`; `AD` = `actiondomain.xsd` (domain_action_2025_01_29); `ACX` = `accessories.xsd`, `ACW` = `accessories.wsdl` (service_accessories_2010_04_14); `KIT` = kit C B3069A.

## BLUF
1. Kit C does NOT match HP's demo. HP never uses `HidReadReportAction`: the card bytes reach HP's server through the LEGACY accessories callback `HidReportEvent` (ACH:46-57), and the HID trigger only makes the agent check that buffer and return `ReserveAuthenticationContextAction` once it holds `0D` (SAA:315-341).
2. The drafter is right: the trigger carries no bytes (AD:344-368). PLAN-READ:26 is right about what the demo does, but the "report" it tests is that callback-filled buffer, not the trigger payload.
3. The accessoryContextId cannot be learned from any 1.9 Action payload: the Owned trigger has no such field (AD:318-342). HP's demo takes it from the legacy `OwnedAccessoryEvent` callback (ACH:65-82; ACX:411-417).
4. `HidOpen` and `HidStartReading` CAN be Action operations (HP does this at SAA:212-243). But `HidStartReadingActionPayload` requires a `callback` URI (AD:1023), and the device sends the reports there. So a "1.9 only, no accessories callback" tap has no measured byte path.
5. A device run is still needed for one thing above all: does `HidReadReportAction`(Input), sent after a HID trigger, return the tapped card's report? The product owner should get a card choosing between the callback hybrid (HP's pattern) and kit C's unproven read.

## Q1. What HP's agent returns on each trigger, and where the card bytes arrive

**OwnedAccessoryEventTrigger** (SAA:84-87 routes it to `SendOwnedAccessoryUpdate`, SAA:164-262), MEASURED:
- `ContextRevoked`: clears the stored accessory context (SAA:176-179, ClearAccessoryContext SAA:288-302). Zero operations (SAA:247-251).
- `ContextCreated` / `ContextResent` (SAA:180-181): reads the accessory context id from its own device store (SAA:183), and busy-waits if it is empty (SAA:184-189). It then returns four operations, each authorised `Guest:` (SAA:190):
  - `HidStopReadingAction` (SAA:216-222)
  - `HidCloseAction` (SAA:223-229)
  - `HidOpenAction` (SAA:230-236)
  - `HidStartReadingAction` (SAA:237-243), with `callback.uri = BaseUrlByIP + "/services/AccessoriesCallback"` and `networkCredentials = null` (SAA:199-211)
- The `actionOperationId` is the constant `owned_accessory_update_secure` (SAA:172).

**HidReportEventTrigger** (SAA:89-92, `SendHidReportUpdate` SAA:304-358), MEASURED:
- It never reads `triggerPayloadXmlValue`. It reads `CardData` from the device store (SAA:315), then sleeps 100 ms "to ensure all data is received" (SAA:323).
- If `cardData.Contains("0D")`, the reader's terminating character (SAA:325-327), it does three things:
  - calls `SubmitCardDataAsync` (SAA:330)
  - returns ONE operation, `ReserveAuthenticationContextAction` for the authentication agent id (SAA:332-342)
  - clears the buffer (SAA:343)
- Otherwise it returns zero operations (SAA:347-351). The `actionOperationId` is the constant `hid_report_update_secure` (SAA:321).

**Where `CardData` comes from** (MEASURED): `AccessoriesCallbackHandler.HidReportEvent`, the legacy `IAccessoriesServiceCallback`. It appends hex of every `hidReport.data` in the callback's `reports` (ACH:46-57). `DeviceManager.UpdateCardDataAsync` concatenates (`device.CardData += cardData`, DeviceManager.cs:61-69). The callback is served at `/services/AccessoriesCallback`, "which doesn't have Enhanced Security version" (PRG:195-206). The device posts there because the agent's own `HidStartReadingAction` named that URI (SAA:206).

**After the trigger** (MEASURED):
- `ActionCompleted` stores the `authenticationContextId` from the Reserve result (SAA:139-153).
- The authentication agent's `GetPrePromptResult` signs in "cardUser" whenever card data is present (SecureAuthenticationAgent.cs:62-72).

**Settled:**
- Card bytes are in neither the `HidReportEventTrigger` payload nor any Action completion in HP's demo. They arrive in the legacy accessories `HidReportEvent` callback (ACX:217-274: `HidReportEventData` with `ordinal` :253 and `reports` :274).
- The drafter's reading of AD:344-368 is correct. The trigger payload is serverContextId (AD:150), vendorId, productId, serialNumber and timestamp (AD:285-312), plus eventOrdinal (AD:358). It has no `reports` element.
- PLAN-READ:26 describes the demo correctly ("when the report holds the terminating character"). Its "report" is the callback-accumulated buffer.
- HP's demo has no `HidReadReportAction` at all (SAA has 0 occurrences of `HidReadReport`; grep over SAA, MEASURED).

## Q2. Can the accessoryContextId come from the 1.9 OwnedAccessoryEventTrigger payload?

**No (MEASURED).**
- `AccessoriesAgentOwnedEventTriggerPayload` (AD:318-342) extends AD:271-316 and adds only `eventCode` (AD:332). Its fields are serverContextId, vendorId, productId, serialNumber, timestamp and eventCode.
- `accessoryContextId` occurs in AD only inside the seven HID ACTION payloads (AD:865, 891, 917, 943, 976, 1009, 1049; `grep -n`, 7 hits). It is in no trigger payload.
- The domain has only three result payloads: ReserveAuthenticationContext (AD:1111), HidGetInfo (AD:1176) and HidReadReport (AD:1202). So `ResendOwnedAccessoryEventAction` (AD:627-633, payload AD:1061-1099) returns no id through Action either. HP: "a web application may use this method to receive the accessory context ID" (ACW:669-671), which means through the callback.

HP's contract and HP's demo both put the id in the legacy event:
- The `OwnedAccessoryEventData.accessoryContextId` element (ACX:411): "The 'Owner' will obtain the accessory context ID ... by receiving the OwnedAccessoryEvent" (ACX:416-417).
- The demo stores it from `ACH.OwnedAccessoryEvent` (ACH:65-82). `SecureActionAgent` only reads it back (SAA:183-188).
- The demo registers that callback as an owned accessory: VID 1008, PID 69, serial null, Soap12, `/services/AccessoriesCallback` (INS:22-32). That is `RegisterOwnedAccessory` (ACW:281-305, DERIVED from the field match).

**Consequence:** kit C's host seam (KIT Q1, `IOxpd1AccessoryContexts`) cannot be fed by its own Owned-trigger handling. Only the legacy `OwnedAccessoryEvent` callback feeds it, and it is a 32-128 character `Nonce` (ACX:414). The seam abstraction is still sound; its only real filler is the callback.

## Q3. Are HidOpen + HidStartReading needed, and can they be Action operations?

**Needed (MEASURED + DERIVED):**
- HidOpen: "An HID accessory must be opened before info, read, and write operations are allowed" (ACW:438, and again for HidReadReport ACW:467).
- HidStartReading: "When new reports are read, the reports are sent as HidReportEvents to the callback" (ACW:529). It also purges stale reports (ACW:528). The first event after it has ordinal 1 (ACX:260).
- `HidReportEventTrigger` "Fires upon the device issuing an Accessories Service HidReportEvent" (AD:30-33). DERIVED: with no `HidStartReading` there is no `HidReportEvent`, so no HID trigger.
- The field record agrees: "After the device sends the context id the solution must bind with `HidOpen` + `HidStartReading`; a swipe wakes the device only when the accessory has a reader bound" (C2:102).

**As Action operations: yes (MEASURED).**
- `HidOpenAction` (AD:592-598, payload AD:903-928) and `HidStartReadingAction` (AD:613-619, payload AD:995-1033) are listed operations, each "Equivalent to calling" the accessories method.
- HP's demo returns both, plus Stop and Close first, to the Owned trigger (SAA:216-243). No server-to-printer call is needed.

**Limits on "no callback":**
- (a) Both payloads need an `accessoryContextId` (AD:917, AD:1009). Per Q2, that comes only from the callback.
- (b) `HidStartReadingActionPayload` requires `callback` (`common:WebResourceWithTimeout`, no `minOccurs="0"`, AD:1023-1029). That is "The callback to which to send report events" (AD:1026). The bytes therefore go to a callback endpoint we must host. This is not a callback REGISTRATION call, but it is the accessories callback path all the same.
- (c) An Owned trigger only fires when the device issues an `OwnedAccessoryEvent` (AD:23-26). DERIVED from ACW:294-303: that requires an owned registration (`RegisterOwnedAccessory`, an admin config write with a callback URI in HP's demo, INS:22-32). Whether the device would fire the Owned trigger for a registration whose callback is unreachable is UNMEASURED.

## Q4. Where kit C's frozen SPEC differs from HP's demo flow

| # | Kit C (KIT line) | HP demo (evidence) | Verdict |
|---|---|---|---|
| D1 | Bytes from `HidReadReportAction`(Input) answered on each HID trigger, decoded from the `ActionCompleted` result (KIT:6, :14-15) | Bytes from the legacy callback `HidReportEvent`, accumulated (ACH:46-57). No HidReadReport anywhere (SAA) | **Gap, design-level. Hold kit C here, or route it to the product owner.** `HidReadReport` "Synchronously reads an input or feature report from the control pipe" (ACW:465) and returns "Null if the accessory did not return a report" (ACW:474). Card readers send keyboard reports on the interrupt pipe that `HidStartReading` drains to the callback (ACW:526-529; C2:97). DERIVED: kit C's read may return null or a stale report, not the tapped card. UNMEASURED until a device run. AD:1215 makes `hidReport` mandatory in the result, so how a null read is framed is UNMEASURED too. |
| D2 | Owned trigger: drop the pending read; answer None (KIT:14) | `ContextCreated`/`ContextResent`: Stop, Close, Open, StartReading (SAA:180-243). `ContextRevoked`: clear the context (SAA:176-179) | **Gap to add in kit C now (unstamped).** Build the four operations behind the seam, with the context id from `IOxpd1AccessoryContexts` and the callback as a ctor value. Without them no reader is bound and no HID trigger fires (Q3). Whether the callback URI is reachable is a wiring-lane matter. |
| D3 | `ReserveAuthenticationContext` on EVERY qualifying HID trigger (KIT:14; ruling B3072:20) | Reserve only when the buffer holds `0D`, once per card (SAA:327-343) | **Gap to add in kit C now.** One card is many 8-byte reports (C2:97). "Devices may buffer multiple reports into a single event" (ACW:531). So kit C would reserve several times per tap. DERIVED risk: Concurrency faults on Reserve and a sign-in started before a card is decoded (C2:107). Reserve once, after the decoder finishes a card. |
| D4 | One pending read per device, replaced by each trigger; one report per completion; decoder opens only on ordinal 1 (KIT:7, :14-15) | Accumulates every report across events until the terminator (ACH:52-57; DeviceManager.cs:66) | **Gap to add in kit C now**, if D1's read path is kept at all: a multi-report card cannot be assembled across replaced pendings. Under the callback hybrid, the existing `Oxpd1CardDecoder` over `Oxpd1HidReportEvent` (KIT:7) already fits the callback's ordinal stream. |
| D5 | accessoryContextId from a host seam (KIT Q1, :54) | From the legacy `OwnedAccessoryEvent` callback (ACH:65-82) | Seam: **harmless.** Filling it: **gap for the wiring lane.** It needs an accessories callback endpoint and an owned registration: the C-375 / 2026-12-09 ruling question, a product-owner card. |
| D6 | Completion matched by device key, any operation id, within the lifetime (KIT Q7; ruling B3072:22) | Matched by a CONSTANT `actionOperationId` string (SAA:134-139), with no per-issue binding | **Harmless** relative to HP: HP's demo binds no tighter. Tuesday's narrow Q7 ruling stands. |
| D7 | Reserve's result ignored | Stores `authenticationContextId` from the Reserve result (SAA:145-152) | **Gap for the wiring / sign-in lane.** Note: HP's demo tests the type string `...ReserveAuthenticationContextActionResultPayload` (SAA:145), but the schema element is `ReserveAuthenticationContextResultPayload` (AD:1110). Which one the device sends is UNMEASURED. |
| D8 | Trust in a card value rests on the signed Action route (KIT:18) | The bytes travel on the UNSIGNED accessories callback (PRG:195). The security agent lists both agent ids and `AccessoryIds: 1008:69` (INS:80-81) | **Gap for the wiring lane** (security): under the hybrid, the card bytes' trust needs its own control. Whether listing `accessoryIds` makes the device sign accessories callbacks is UNMEASURED. |
| D9 | Reader table ON rows filter (KIT:14) | Demo supports only VID 1008 / PID 69, and the trigger itself is not filtered (INS:124) | **Harmless** (stricter). |
| D10 | Unreadable payload throws `InvalidDataException` → 500 (KIT:14) | Returns null or no operations on errors (SAA:106-110, :353-357) | **Harmless** (stricter). UNMEASURED: how a device treats a 500. |
| D11 | Authorization `Guest:` on every operation (`Oxpd1ActionOperations.cs:6-14` at local origin/main 244ec064) | `Guest:` (SAA:190, :331) | **Match.** |
| D12 | Device keyed by the route's device key | Keyed by the action agent's `agentContext` (SAA:311; INS:57) | **Harmless.** The wiring lane maps one to the other. |
| D13 | Trigger names `HidReportEventTrigger` / `OwnedAccessoryEventTrigger` (KIT:13) | Registration text `Unfiltered//HidReportEvent, Unfiltered//OwnedAccessoryEventTrigger` (INS:63), against the enum `HidReportEventTrigger` (AD:30) | **Gap for the registration lane** (X480). Which spelling the device accepts at registration is UNMEASURED. The handler's names follow the schema and are right. |
| D14 | No ordinal reset | Stop + Start on each context event resets the ordinal (SAA:216-243). HP's field advice: reset per card or assemble by ordinal (C2:98) | **Gap to add in kit C now**, folded into D2. |

## Q5. Is a device measurement still needed?

Yes. In priority order, each one UNMEASURED:
1. **Kit C's premise.** After `HidOpenAction` + `HidStartReadingAction`, a tap gives a `HidReportEventTrigger`. Does answering it with `HidReadReportAction`(Input) return that card's report, or null / stale / a fault? If it does not, D1 kills the 1.9-only byte path and the callback hybrid (HP's pattern) is the only measured design.
2. Does the HID trigger fire at all when `HidStartReadingAction`'s callback URI is unreachable or a dummy? This decides whether the bytes path can avoid hosting the callback.
3. Does the Owned trigger fire for a `RegisterOwnedAccessory` record, and does that record need a reachable callback? Does `ResendOwnedAccessoryEventAction` produce a new Owned trigger?
4. The M577's `GetActionServiceProfile`: which triggers and HID operations it actually offers (PLAN-READ:44, :106).
5. Smaller items:
   - the Reserve result element name (D7)
   - the trigger spelling at registration (D13)
   - whether `Guest:` is accepted
   - whether accessories callbacks are signed when `accessoryIds` are listed (D8)
   - the frame of both trigger payloads (KIT Q3)

Items 1-3 need a reader and a tap on the M577 (a person), except the Owned-trigger half of item 3, which fires on registration or replug (ACW:294-296, DERIVED). Item 4 is a guest/admin read with no person.

## FOUND / TESTED / HOW

**FOUND**
- Q1: HP's demo answers the Owned trigger with Stop/Close/Open/StartReading, and the HID trigger with Reserve-on-`0D`. Bytes come only through the legacy `HidReportEvent` callback.
- Q2: no Action payload carries the accessoryContextId.
- Q3: Open + StartReading are needed and are Action operations, but StartReading names a callback that receives the bytes.
- Q4: 14 differences. Three are kit C gaps now (D2, D3, D4, with D14 folded into D2). D1 is design-level (hold, or a product-owner card). Four are wiring/registration-lane gaps (D5, D7, D8, D13). The rest are harmless or match.
- Q5: one decisive device measurement (item 1).

**TESTED** (commands run; outputs as quoted above)
- `shasum -a 256` of the scratch copies of SAA (`7eb7585a…`), ACH (`b63c108c…`) and INS (`c1569583…`) at `/private/tmp/claude-501/s/840439208448/scratchpad/b2912/cap/Demos/CloudAuthPullPrint/`. Each is EQUAL to `unzip -p` of the same entry from `/Volumes/DEV-Working/Datasec/WIP/OXpd1.9/hp-ext-oxpd-cloudauthpullprintdemo-1.0.zip`. So the scratch copy is HP's file.
- `cat -n` of SAA whole (359 lines). ACH:28-115, INS whole (126 lines), DeviceManager.cs:55-130, PRG:180-222, SecureAuthenticationAgent.cs:55-80.
- `grep -rn` over the demo for `AccessoriesContextId|CardData|AccessoriesCallback|HidReport|OwnedAccessory|accessoryContextId`.
- `git -C <OXPd_2>/2_Project_Files --no-optional-locks show origin/main:<AD>` into my scratch. Local origin/main is `244ec064…` (Fri 11 Dec 06:36), NOT the drafter's 111a6156, which this clone does not hold. AD is 1227 lines, sha256 `550b9679…`, last changed by `d2abf62` (#282). Kit C's cited lines AD:344-368, 929-960 and 1201-1225 hold the named content here. That they are byte-equal at 111a6156 is UNMEASURED (DERIVED likely: one commit touches the file).
- `grep -n` / `awk NR==` over AD, ACX (941 lines) and ACW (779 lines) for the line numbers cited.
- `grep -n -i` of the B3072 rulings for kit C's Q2/Q7.

**HOW**
- Read whole: KIT, the B3069 drafter report, PLAN-READ (118 lines), SAA, INS.
- Read in part: C2:90-108; `Oxpd1ActionOperations.cs` at local origin/main.
- No build, run, device, network write, git write, mail or message. 3_Access_Keys and 4_Credentials were not opened.
- Scratch: `/private/tmp/claude-501/s/597670411355/scratchpad/{ad.xsd,acc.xsd,acc.wsdl}`.
- UNMEASURED: every device behaviour in Q5; AD byte-equality at 111a6156; the `Oxpd1CardDecoder` lines KIT:7 cites (not re-read).

ANALYSIS B3074: DONE
