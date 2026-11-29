# FOR RECORDS: gate B2241 (G1, round 1 of 2), OXPd lane L8 slice 1, the card path's checked accessories callback (kit B2237, seat X121)

For the records pass (seat R348 or its successor). Every number here was measured by the gate (Opus, read-only, in
scratch `fleet/state/s340/g2241/`) unless it is marked RELAYED. Verdict: see `VERDICT.md` (first line).

## What lands

- Branch `b2237/x121-l8-card-path` at `9930ede35240988987135e505a1f013854974ac9`, ONE commit, one parent `33e3598a`
  (main, PR 78), 5 files, all `A`, under `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/` and
  `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/`; four blobs the kit's prototype byte for byte, the
  README the prototype with the seat's one wording correction (D-1); the message the kit's `commit-message.txt` byte
  for byte. The head is its own squash on main: tree `34b4689ca257c093969b66f4d7ab39944ab66ee8`, 844 files.
- The seat rebased its unpushed commit twice under the kit's moved-main rule (onto 71c27cdf after PR 77, then onto
  33e3598a after PR 78), each clean, Steps 4 to 6 re-run at each (RELAYED from STATUS; the gate re-measured at 33e3598a).
- Lane L8 slice 1 (WP2.1's "accessory handling", 03:294; requirement F2, RELAYED): `Oxpd1CheckedAccessoriesEndpoint`
  takes HP's `HidReportEvent` and `OwnedAccessoryEvent` ONLY behind the device's callback credential of PR 76
  (`Oxpd1CallbackCredentials.TryVerify` first): a refused caller gets 401, the fixed Sender fault and the challenge,
  with no byte read and no handler asked; a passed call is read with the landed strict parser against HP's committed
  `accessories.xsd` (digits-only ids, the schema's bounds; stricter in some forms, looser in two: finding F1) and handed
  once to the handler of THAT device, with the credential's device key; answered 202 with an empty body. No unchecked
  form exists. Cells C01 to C12 (50 cases) against a fake card reader; eleven mutants. Against fakes only.
- Decisions (RELAYED from the kit's Stamp S4): Q1 "a" and Q2 "a" in words; Q3 to Q10 the defaults; every choice is
  Tuesday's as coordinator. No repository text names who decided anything (`words.py` clean over the added lines and
  the message).

## Totals (gate's runs, macOS arm64, on main 33e3598a)

- Main 33e3598a's push run, read by the gate: `HOSTED 33e3598a...: PASS` at 3019 / 839 / 30 / 31.
- Head (= squash): agent test executable `Total: 145, Failed: 0` (95 + 50); whole solution `total: 3069`, `failed: 0`,
  `succeeded: 3065`, `skipped: 4` (3019 + 50); `RULES: clean (844 files)` (839 + 5); `Ran 117 tests` OK; publish linux /
  windows `GUARD: clean (30 files)` / `(31 files)` (unchanged); `checks_c8.py` `CHECKS: 12 of 12 PASS`; mutants re-run
  by the gate on 33e3598a `MUTANTS: 11 of 11 MATCH, 11 of 11 undone equal` (equal to the seat's run at 3e53a9da).
- Head's hosted push run re-read: `HOSTED 9930ede3...: PASS` at 3069 / 844 / 30 / 31 (control `--total 3070` FAIL 4).

## The card path uses the checked endpoints only

This slice's callback is checked by construction (one public constructor over `Oxpd1CallbackCredentials`; readers
`internal`; the agent host's only `InternalsVisibleTo` is its own test project). The pre-prompt answer of a card
sign-in (a later slice) MUST go through `Oxpd1CheckedAgentEndpoint` over the same device's handler, never the bare
`Oxpd1AuthenticationAgentEndpoint` (RELAYED from the kit; README Limits says so).

## Owed to later slices (the kit's FOR RECORDS items 1 to 5; each NAMED, none built here: checked by the gate)

1. L8 slice 2: the card decode through the cards library (`CardReadAssembler.Accept`), which needs a
   `ProjectReference` from the agent host to `src/Datasec.Suite.Cards` (a project file and two lock files: its own
   Question); the per-reader assembler keyed by device and reader; the stale-read guard and reader re-open of 02:571.
   The gate adds: such a slice should copy what it keeps of an event (`Reports` is a `List<>` and `Data` exposes its
   array: gate I3), and is the place to settle the ordinal and any replay (the same envelope twice is two events here).
2. The reserve of an authentication context on the device (lane L1x client call in `src/Datasec.Suite.Adapters.Oxpd1/**`)
   and the pre-prompt answer Succeeded through `Oxpd1CheckedAgentEndpoint`.
3. Lane L3b: a host route for THIS endpoint (sending `Oxpd1CheckedAgentEndpoint.Challenge` as `WWW-Authenticate` on a
   401, and the 202 with no body) and the swap of X113's bare agent route to `Oxpd1CheckedAgentEndpoint` (gate B2233's
   condition, RELAYED). The gate adds: the handler factory is asked for every passed caller before the content type or
   any byte is checked (gate I1), so the host's factory must be cheap and side-effect free.
4. Lane L7 (onboarding): `RegisterOwnedAccessory` and `HidOpen` + `HidStartReading` with the device's issued credential
   in each `callback`'s `networkCredentials` (`accessories.xsd:462`, `:774`), re-bound on every `OwnedAccessoryEvent`
   (C2 line 102, RELAYED).
5. The device run on the M577 with the reader (K3, RELAYED, plan r2 line 51), under the printer grant: what the device
   sends, with or without the credential at first, the action it carries, how it treats 202.

## Findings carried

- **F1 MINOR (owed to this folder's next change, L8 slice 2):** the reading is looser than HP's schema in two forms,
  MEASURED against .NET's validator: an attribute on any element of the event (also `xsi:type`, `xsi:nil`) is read
  past, and the timestamp is checked for 1 to 64 carried characters, not as `xs:dateTime`. No attribute value or
  timestamp reaches a handler. The endpoint summary ("every value checked against HP's committed accessories.xsd"), the
  README's first table row and the "checked for its form" wording of the README Limits and both event summaries
  overstate it; one README Limits line (or a stricter reading) closes it.
- I1 to I6 (Info): see `VERDICT.md`. I2: the envelope checks are the landed agent's line for line, so `Body` before
  `Header`, an extra `Envelope` child, two `Header` elements and a first-of-two `wsa:Action` are taken by both
  endpoints; owed, if ever, to a lane that hardens the shared envelope check for both.

## Coupling

- The X113 question: this slice did not depend on X113's route; PR 77 landed during the seat's run and changed none of
  its paths (RELAYED, STATUS; the gate's compare at 33e3598a agrees). The card path end to end does (item 3).
- The Graph layer (X117, landed as PR 78): nothing changes for this lane; check 12 counts 0 Graph names.
- Never beside an L1 or AZ-1X round (plan r2 line 87, RELAYED).
- Nothing here ran against a device, a reader, a tenant, a Microsoft host or HP.
