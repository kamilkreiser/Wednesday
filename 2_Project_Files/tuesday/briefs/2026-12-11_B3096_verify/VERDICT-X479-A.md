# VERDICT X479 Reader A (B3096, G1 round 1, whole lane)

Reader A, model claude-opus-5-5. Started `date`: Fri 11 Dec 2026 22:16:19 AEDT. Read only; no build, test, fetch, checkout or GitHub write. Shape per commission B3075 (Reader A list), substitutions per B3096.

Read whole: commission B3096; commission B3075; kit B3079A (69 lines, Stamp S1-S8, last line `READ-WHOLE-BY-TUESDAY: DONE`); ANSWER-1 (s561); ANSWER-2 (s562); rulings B3083; STATUS (last line `READY B3079A-X479: 638ec6f1c09a86b2b10b0ae42b3b1653f92c5bb7`). Lane read: `gate/`, `scratch/mutants.py`, `logs/round3.out`, `logs/whole3.log` (tail), `logs/hosted-638ec6f1.out` (tail). Diff and head files by `gh api -X GET` (compare diff, contents raw, tarball of 638ec6f1 into the session scratchpad).

## Subject, re-read by GET (`date` Fri 11 Dec 2026 22:16:32 AEDT)

- main = `4d170877da41d66be265dd9cec59d6dc1908be72` (unmoved).
- compare main...638ec6f1: ahead 1, behind 0, merge base 4d170877, 9 files:
  - added +185 -0 `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1AccessoryTriggerPayloads.cs` (ATP)
  - modified +2 -2 `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs` (AEP)
  - modified +6 -1 `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionTypes.cs` (ATY)
  - added +434 -0 `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1CardTriggerHandler.cs` (CTH)
  - modified +26 -5 `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/README.md` (AR)
  - added +60 -0 `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SecurityActionSignature.cs` (SAS)
  - modified +3 -1 `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/README.md` (SRM)
  - added +548 -0 `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/CardTriggerHandlerTests.cs` (CTT)
  - added +151 -0 `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Security/SecurityActionSignatureTests.cs` (SAT)
- = kit OWNED PATHS (M AR, SRM, ATY, AEP; A CTH, ATP, SAS, CTT, SAT) exactly; no csproj, lock, slnx or records file. = Tuesday s563's list.
- check-runs on 638ec6f1: secret-scan, windows, linux, rules: all completed success.
- Commit: one, parent 4d170877; author and committer `kamil.kreiser@datasec.com.au` (the repo identity). Subject as kit Step 7. Open PRs: none listed.

## 1. Diff against the kit, the rulings, ANSWER-1, ANSWER-2

- SPEC 0: AEP changes exactly :193 (`string id = trigger.OperationId;`) and :314 (ctor passes `name + "." + Guid.NewGuid().ToString("N")`). ATY: ctor gains `string operationId` as the LAST parameter, one assignment, and `public string OperationId { get; }` with a doc line naming the id. Nothing else. Matches.
- SPEC 1 (ATP): `Oxpd1HidTrigger`, `Oxpd1OwnedTrigger` public sealed, ToString = type name; `Oxpd1AccessoryTriggerReader` public static, root local names exact, children by local name in HP's order (count must be 6), serverContextId 1-256, serial 0-256, ushort/uint by XmlConvert, ordinal >= 1, eventCode only HP's three. Matches.
- SPEC 2 (CTH): interfaces and ctor as written; null/agent-id/callback/lifetime checks as written (CTH:83-107); consts HidTrigger, OwnedTrigger, MaxSessions (= decoder MaxReaders), TimeoutSeconds 5; DefaultCardLifetime is a static property (a TimeSpan cannot be const; Info). Seam off -> None before any read (CTH:132-135, :149-152). Owned: unreadable -> InvalidDataException fixed text (:264); Revoked: Observe, drop session, Forget, None (:268-278); table / contexts / cap refusals -> None (:280-296); Observe of earlier reader and of this reader, Issue, 64-hex serverContextId, one session per device, four ops in order, callback children in the common namespace (:288-325). HID: unreadable throws (:332); expiry sweep, then one reserve recording `trigger.OperationId` (:335-358). CompletedAsync: id compared ordinal, card AND reserve id cleared (P1 / ruling B3083:17), Reserve result read as Q5 (a) and 32-128 ASCII letters/digits (:146-188, :243-258). Matches kit + S4 + P1.
- SPEC 3 (SAS): as written; FixedTimeEquals over UTF-8 (SAS:50-52). Matches.
- SPEC 4: AR :10-11, :24 (now :34), :48 (now :58-59), :58 (now :69-70) as written; new paragraph; rows for CTH and the reader; C2 exception sentence on the Operations row (AR:29); Limits items: frames UNMEASURED, password in signed reply / hash in memory / restart, MaxSessions 64, Q3 serverContextId not compared, P2 item with ANSWER-1's 'assessment'. SRM :5 and the two rows. Matches.
- CELLS: CT01-CT17, SX01-SX05 present; CT03 2 and CT05 5 InlineData; C3 asserts in CT02 (networkCredentials/password count 1 only in HidStartReading, password text once in the reply bytes) and CT06 (none in the Reserve payload). 27 cases. Matches.
- ANSWER-2 census: relayed from STATUS (CENSUS PASS, plant FAIL PLANT:7); I see the same hit set in the head files (CTH:322 code; AR:29, :73; ATY BASE doc comments).
- No change none of kit / rulings / answers names. Seat's three choices where the spec was silent, judged by the kit:
  (1) null accessory context id treated as unknown (CTH:283): fail closed, consistent with "contexts.TryGet false: None". Accept.
  (2) HidReportAsync drops an expired card/reserve before holding a new card (CTH:208-212): this is P1's "an expired reserve id is dropped with its card". Accept.
  (3) payload root names private: SPEC names no public const. Accept.

## 2. Comments, README lines and commit message at the head

- No seat id, B-number or person name in added lines or the commit message (regex over the diff's `+` lines: the only hit of my broader name/ruling pattern is AR:79 'post-Christmas security assessment', no attribution). Non-ASCII added: 0 (python scan of the diff).
- KNOWN RECORD DEFECT check: no comment, README line or test name in this diff quotes or attributes a ruling to Kam or the product owner. Nothing to print beside `decision_queue.sh show`; for the record I ran `decision_queue.sh show datasec-oxpd-action-security-proof-not-switch-1209`: ruled 'a' "Prove both, switch the sign-in after Fri 18", ruled_ts 2026-12-09T16:24:41. The diff's Limits line names a "post-Christmas security assessment" without attributing it to anyone; true as Tuesday's ruling 4 + ANSWER-1 word it. No misattribution.
- Findings on text truth: see Minor M1, M2, M3 below. All other comment/README lines I read are true at the head.

## 3. Gates (RELAYED from STATUS and the lane logs, not re-run)

- Red-first (at 87793291): 26 red = CT01-CT13, CT15, CT16, CT17, SX01-SX05; CT14 green. = kit Step 3 as amended by S4 ruling 1. RELAYED.
- Mutants, round 3 at 4d170877 (`logs/round3.out`, read): mSeamIgnored CT01; mReserveEach CT07; mAnyId CT08 CT15; mAnyContext CT09; mNoExpiry CT10; mNoObserve CT11; mAnyReader CT03 (2 cases); mBindAny SX03 SX05; each MATCH, compile errors 0, restored equal; worktree clean. = kit Step 4 PREDICTED. Same in rounds 1 and 2 per STATUS. RELAYED.
- CENSUS PASS; planted control FAIL PLANT:7; RULES clean 1267 = 1262 + 5. RELAYED (round3.out).
- Whole run 6520 = 6493 + 27, failed 0, succeeded 6516, skipped 4, warnings 0 (`logs/whole3.log` tail). RELAYED.
- Hosted 638ec6f1 run 48769757387 attempt 1: PASS (`logs/hosted-638ec6f1.out`: rules RULES clean 1267, unit floor 168, secret-scan hardened lines OK, no leaks). Check-runs re-read by me: 4 x success.
- Mutant script read (`scratch/mutants.py`): each mutant is one anchored replace (anchor count asserted 1) in CTH or SAS, restored from a kept copy. Fits kit Step 4 wording.

## Findings

Blocker: none.

Major: none.

- **Minor M1 (commit message and CTH:193-194 vs CTH:214-219).** The commit body says "the first card decoded under the session's reader and server context id is held"; CTH's doc says "every other read is dropped". The code holds the LATEST card while no reserve is issued: a second card-report event with a card before the HID trigger replaces the held card and restarts its lifetime (`if (card is not null && session.ReserveId is null) { session.Card = card; ... }`). The kit (kit:16 "the FIRST read of outcome Card is held ... other reads are dropped") reads most naturally as first-in-the-event, so the code is within the kit, but the commit body's sentence is not true at the head when two taps arrive before a trigger, and no cell pins either behaviour. Fix: word the PR body (squash message) as below; the doc line may stay or say "a later card replaces a held card until a reserve is issued". For Reader B: last-tap-wins inside the window.
- **Minor M2 (SRM:5-6, a line this diff edits).** At the head (main 4d170877, PR 312 landed after the kit was written) `src/Datasec.Suite.Server/Oxpd1/SecretStoreSecurityKeyStore.cs:17` implements `IOxpd1SecurityKeyStore` and `Oxpd1RegisterCardReaderVerb.cs:143-147` issues through `Oxpd1SecurityCredentials`. So the rest of the sentence the seat edited, ": no route, no host and no registration reads it. Later slices bring the host's store over the server's secret store ... the registration that gives a device its client id ...", is no longer true; the bold words the kit ordered ("No route of the suite calls it yet") are true (the verb is not in the executable's verb list, its own doc says so). Staleness came with PR 312, not this lane; the kit's SPEC 4 fixed only the bold words. For Tuesday: a records follow-up or a one-line fix in the wiring lane.
- **Minor M3 (AR Limits, missing item; STATUS OPEN item confirmed).** The reply signer's normaliser refuses a Body holding `xmlns` in any case (`Security/Oxpd1SoapBodyNormaliser.cs:32-33`, `:69`, SRM:42). The HidStartReading payload carries the 43-character base64url password (`Callbacks/Oxpd1CallbackCredentials.cs:82-83`), the host-chosen device key as userName and the host-configured callback uri. A password containing `xmlns` (rare, derived, UNMEASURED) makes the seam-on Sign throw -> 500 Receiver; a device key or callback uri containing it would fail every start for that device. Fails closed (session and credential are left set but unusable until the next owned trigger). Not a kit requirement, so not Major; it belongs in Limits / the wiring lane. Seat reported it OPEN; PR body below names it.
- Info I1: `IOxpd1DeviceClients` has a natural filler at the head: `SecretStoreSecurityKeyStore.TryGetDeviceClient(string deviceKey, out string? clientId)` (internal, Server/Oxpd1/SecretStoreSecurityKeyStore.cs:66-77). For the wiring lane.
- Info I2: SX05's "sink 0" is vacuous (no completion is sent, so the sink cannot be reached on any path); the 401 assertions and the call order (foreign-signed call first, so a wrongly accepted call would consume the reserve and the bound call would answer 0 operations) carry the cell, and mBindAny reds it. Kit wording, not a seat defect.
- Info I3: CT02 `Assert.Single(Regex.Matches(body, password))` / `Assert.Contains(password, ...)` and CT16 `Assert.DoesNotContain(value, ...)` would print the issued synthetic password in a FAILED run's output. C3 asks for the occurrence count, which needs the text; the password is per-run, synthetic and in memory. No passing run prints it.
- Info I4: OwnedAccessoryAsync calls `decoder.Observe` with the seam off (kit:16 "decoder.Observe(event) only"); "with the seam off it ... does nothing" (AR:30, CTH:34, commit body) is true of the action triggers and completions, not of the accessories callback path. Kit-faithful.
- Info I5 (process): STATUS records one early `cd` into the clone; no result depends on it.
- Info I6: the squash merge drops the commit's Co-Authored-By trailer; the PR title should be the kit's subject.

## PR BODY

**Agents: OXPd 1.9 card tap the HP way, card-report callback and one reserve per card, off by default**

What changed (library only, `src/Datasec.Suite.Adapters.Oxpd1.Agents`):
- `Oxpd1ActionTrigger` gains `OperationId`: the action endpoint now makes the trigger's `actionOperationId` (trigger name, `.`, a new 32-digit GUID) before the handler is asked and hands it over; the reply carries the same id. Two lines of `Oxpd1ActionEndpoint.cs` change.
- `Oxpd1CardTriggerHandler` (new), for `OwnedAccessoryEventTrigger` and `HidReportEventTrigger` and as the card-report callback's handler:
  - An owned ContextCreated/ContextResent of an enabled reader whose accessory context id the host knows answers four operations: HidStopReadingAction, HidCloseAction, HidOpenAction, HidStartReadingAction. The last carries a new 64-character lower-hex server context id and the card-report callback (SOAP 1.2, connection and response time-outs 5 s) with a card-report credential issued for the device; only its hash is kept, in memory.
  - Card bytes arrive at the callback as HID report events (never in a trigger). An event of the session's reader under the session's server context id is decoded; a decoded card is held for the card lifetime (default 10 s) while no reserve is issued (a later card replaces a held one until then).
  - The first HID report trigger while a card is held and no reserve is issued answers ONE `ReserveAuthenticationContext(agentId)` and records the issued id. Only a completion of exactly that id, with a `ReserveAuthenticationContextResultPayload` holding one `authenticationContextId` of 32-128 ASCII letters and digits, hands the card and that id to the host's `IOxpd1CardReservedSink`. The card and the reserve id then leave the session, so the next card gets its own reserve.
  - ContextRevoked drops the device's session and credential. At most 64 devices hold a session. With the signature seam off the handler answers 0 operations to every trigger and acts on no completion.
- `Oxpd1AccessoryTriggerReader` (new): reads HP's two accessory trigger payloads by local name in HP's order; anything else is false and the handler throws (500 Receiver fault, no payload value in the body).
- `Oxpd1SecurityActionSignature` (new): the action route's signature seam ON over the security core: the HMAC request check, the device's recorded client compared in constant time (UTF-8), the reply signer. `IOxpd1DeviceClients` is the host's record; no implementation in this assembly.
- READMEs: Action (the card tap, two rows, the one password-carrying builder field, Limits) and Security (two rows).

Cells (fakes only): CT01-CT17 (`CardTriggerHandlerTests`), SX01-SX05 (`SecurityActionSignatureTests`): 27 new cases.

Measured (relayed from the lane's STATUS and logs, at main 4d170877):
- Red-first: 26 red (CT01-CT13, CT15-CT17, SX01-SX05), CT14 green, as predicted.
- Eight mutants, each red set as predicted (run at three bases): seam ignored -> CT01; reserve per trigger -> CT07; any completion id -> CT08, CT15; any server context -> CT09; no expiry -> CT10; no Observe on revoke -> CT11; any reader -> CT03; any client bound -> SX03, SX05.
- Whole run 6520 = 6493 + 27, failed 0, skipped 4, warnings 0; repo rules clean 1267 = 1262 + 5; password census pass (only the HidStartReading builder field carries a password).
- Hosted on 638ec6f1: linux, windows, rules, secret-scan all success.

Limits (in the Action README):
- UNMEASURED: every frame of the card tap (both triggers' payloads, the four operations, the card-report events, the Reserve result).
- The card-report password travels inside the signed Action reply and is kept as a hash in memory only; after a restart a device's card reports are refused until its next owned accessory trigger.
- At most 64 devices hold a card session; the next is refused until a revoke or restart.
- The HID report trigger's own serverContextId is read for its form and not compared (whose it is is UNMEASURED).
- A ContextRevoked of any accessory on the device drops the card session; whether that should be limited to the session's reader is for the post-Christmas security assessment.
- Not in the README, for the wiring lane: the reply signer refuses a Body holding the text `xmlns` in any case; a card-report password (random), a device key or a callback uri holding it makes that owned trigger a 500 with the seam on.

NOT RUN / NOT WIRED: no route registers the handler or the seam (the shipped action route is unchanged: empty dispatch, seam off); no accessory context id source on main; no device, reader, card, frame capture, tenant or HP action. Not deployed; not wired.

VERDICT B3096A: GO
