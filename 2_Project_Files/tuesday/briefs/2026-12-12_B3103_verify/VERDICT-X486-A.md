# VERDICT X486 Reader A (commission B3103, G1 round 2, whole lane)

Reader A, model claude-opus-5-5. Started `date`: Sat 12 Dec 2026 00:09:31 AEDT; written after `date` Sat 12 Dec 2026 00:12:27 AEDT. Read only: `gh api -X GET` (GH_CONFIG_DIR by path) and `git --no-optional-locks` show/diff/grep/log/rev-parse in the lane clone. No build, test, fetch, checkout or GitHub write; no file under `!CODING` written. Shape: B3075 Reader A list, through B3096, with B3103's substitutions.

Read whole (Read tool): commission B3103; commission B3096; commission B3075; kit B3097A (63 lines, Stamp S1-S8, last line `READ-WHOLE-BY-TUESDAY: DONE`); drafter report B3097 (last line `DRAFT B3097: DONE`); ANSWER-1 B3097A-X486; round 1's VERDICT-X479-A.md and VERDICT-X479-B.md; STATUS `2026-12-11_B3097A_X486_STATUS.md` (48 lines, last line `READY B3097A-X486: 8630269e69110ab75bf31134ea9c17bf7c13e164`); the project's `CLAUDE.md`. Lane read: `gate/owned_x486.txt`, `gate/nine_x479.txt`, `logs/red.log`, `logs/mutants3.out`, `logs/census3.out`, `logs/whole3.log` (tail), `logs/hosted-8630269e.out`, `scratch/census.py` (diffed against the X479 lane's).

## Subject, re-read by GET (`date` Sat 12 Dec 2026 00:11:10 AEDT)

- Branch `b3079a/x479-oxpd-flow1-card-trigger-handler` = `8630269e69110ab75bf31134ea9c17bf7c13e164` (= STATUS READY; lane clone HEAD the same, `git status --short` empty).
- **main MOVED after the commission's GET (00:08:53):** main = `d484f3beb07440cea0ec1a1463b8bb605ee74c21` = PR 315 (X484, "OXPd 1.x owned card reader registration and its context callback, off by default"), merged 2026-12-11T13:09:52Z (00:09:52 AEDT), parent 13932b52. compare main...8630269e = **ahead 2, behind 1**, merge base `13932b520497dafbbefa115b69cb82ba9267233d`. See M2.
- Commits: `5cbdf9d5` (X479's, rebased) and `8630269e` (the fix), both author and committer `kamil.kreiser@datasec.com.au` (the repo identity).
- Files (compare, 9, = X479's nine, same letters):
  - added +185 -0 `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1AccessoryTriggerPayloads.cs`
  - modified +2 -2 `.../Action/Oxpd1ActionEndpoint.cs`
  - modified +6 -1 `.../Action/Oxpd1ActionTypes.cs`
  - added +435 -0 `.../Action/Oxpd1CardTriggerHandler.cs` (CTH)
  - modified +31 -5 `.../Action/README.md` (AR)
  - added +60 -0 `.../Security/Oxpd1SecurityActionSignature.cs`
  - modified +9 -5 `.../Security/README.md` (SRM)
  - added +594 -0 `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/CardTriggerHandlerTests.cs` (CTT)
  - added +151 -0 `tests/.../Security/SecurityActionSignatureTests.cs`
- Fix commit alone (`git diff --name-status --no-renames 5cbdf9d5 8630269e`): M CTH, AR, SRM, CTT = kit OWNED PATHS exactly (= `gate/owned_x486.txt`). No csproj, lock, slnx or records file.
- Check-runs on 8630269e (GET): rules, windows, secret-scan, linux: all `completed success`. No CodeQL on a branch push (read on the PR).
- Open PRs (GET): 316 only (`b3088a/x485-oxpd-flow2-ble-third-level`, X485). PR 315 closed, merged.

## (b) 5cbdf9d5 = round 1's 638ec6f1 rebased, no content change

- The nine files' blobs at 638ec6f1 and 5cbdf9d5 are identical, each (first 10 hex): ATP 8676c9ae0f, AEP 7fa4986254, ATY d015682b9c, CTH 85ffdaea0f, AR f9c9e94e89, SAS ccd1526b1d, SRM 30f9b24be4, CTT 0cf2f35873, SAT da722d4e07 (CTH/AR/SRM/CTT = kit S2's HEAD0 blobs).
- `git patch-id --stable` of `diff 4d170877 638ec6f1` and of `diff 13932b52 5cbdf9d5`: both `8592bb7902c13e13fca795819d98f841fa15e518`. Commit messages byte-equal.
- Info I1: the commission's alternative test, `git diff 638ec6f1 5cbdf9d5 -- src tests` = empty, is NOT empty (543 lines): it carries main's own movement between the two bases (PR 314's five Server/Server.Tests files). The blob and patch-id comparisons are the right instruments; by them round 1's verdicts stand for 5cbdf9d5.

## (a) The fix commit 8630269e against kit B3097A (+ ANSWER-1)

- **SPEC 1:** CTH:216 `if (card is not null && session.Card is null && session.ReserveId is null)`; the expiry drop stays before it (CTH:209-213: `long now = time.GetTimestamp(); if (Expired(session, now)) { session.Clear(); }`); the decode still runs on every event of the session's reader (CTH:215). No other code line of CTH changes (diff: the one condition and the summary only). Matches.
- **SPEC 2:** CTH:190-196: first two sentences kept; the third is the kit's text word for word. Matches.
- **SPEC 3a:** AR:30, one row, the kit's sentence word for word. **3b:** AR:80-84, one Limits item after the old last item, the kit's text word for word, wrapped at 114-116 (the file's width; neighbours 110-118). No other AR line changes. Matches.
- **SPEC 4:** SRM:5-11: bold words kept; the rest is the kit's text word for word, wrapped at <= 117. No other SRM line changes. Matches.
- **CELLS:** `CardB` internal const (CTT:487-488, doc "Copied from CardDecodeTests.cs:30 at BASE (tap B's card)"); `TapBUsages` `internal static readonly` (CTT:495-496, doc ":36 at BASE") = ANSWER-1 (a), the one word that differs from CELLS; `Tap` gains LAST optional `byte[]? usages = null`, sends `usages ?? TapAUsages` (CTT:557-560), its summary reworded to say so; every existing call unchanged; class summary "(CT01 to CT19)". CT18 (CTT:389-407) and CT19 (CTT:409-426) are the kit's steps exactly (CT18: tap A ord 1, tap B ord 2, one Reserve, sink 1 = CardA, next HID trigger 0 ops; CT19: Advance(DefaultCardLifetime + 1 s), sink 1 = CardB). CardDecodeTests.cs:29-36 identical at 4d170877, 13932b52 and 8630269e; the copied values equal its `CardB = "p3m8"` and `TapBUsages`. No other member added. Matches.
- **No product type, member, file, package, logger added** (SPEC, as S1 correction 1 reads it). No change none of kit / ANSWER-1 names.
- **Seat's choices where the spec was silent, judged by the kit:** (1) the census program's one adaptation (`scratch/census.py`: the SPEC 3b Limits item's three exact line texts are allowed as "named", added to the X479 program's README lines 29/73; diff read): the Limits item SPEC 3b orders contains the words "card-report password" by the kit's own text, so a census that failed on it would refuse the kit; the allowance is by exact text, not by line number or by pattern, so it cannot hide a new hit. Accept. (2) The `Tap` summary rewording: needed for the new parameter. Accept.

## (c) Round 1's M1, M2, M3 fixed as Tuesday ruled (s563 S4: Q1 a, Q2 a, Q3 a)

- **M1 (held card replaced): FIXED.** A card read while one is held is dropped (CTH:216); an expired held card and any reserve for it are dropped first and the new read is held (CTH:209-213, `Expired` CTH:363 `>=` lifetime) = Q1 (a). The completion clears card and reserve (CTH:173-174), so the next tap after a reserve completes is held. CT18 pins first-wins (mLatestWins reds it), CT19 pins expired-is-not-held (mHeldPastExpiry and mNoExpiry red it). The doc (CTH:193-196), AR:30 and the commit body now say the same as the code.
- **M2 (stale SRM sentence after PR 312): FIXED,** and true at 8630269e and at main d484f3be: `SecretStoreSecurityKeyStore` (Server/Oxpd1/SecretStoreSecurityKeyStore.cs:17) implements `IOxpd1SecurityKeyStore`; `Oxpd1RegisterCardReaderVerb.cs:143-161` issues the response key and a client through it and hands the device the public key; the verb is not in the executable's verb list (`Program.cs:9` -> `Oxpd1OnboardAgentVerb.IsVerb` :70-73 names secret-put, onboard-agent, enrol-panel-key only; unchanged at d484f3be by GET). Census (`git grep -i -E` of the six kit names + `Oxpd1SecurityCredentials|IOxpd1SecurityKeyStore` over `src` outside `AG/Security/`, at 8630269e): hits only Oxpd1RegisterCardReaderVerb.cs (:50, :143, :144, :155) and SecretStoreSecurityKeyStore.cs (:17, :27, :84). X484's five new src files at d484f3be (contents GET): 0 hits of those names. "no route runs the check or signs a reply with it": `Oxpd1ResponseSigner` is constructed only in the verb (:155); no route names the core.
- **M3 ('xmlns' as a Limit): FIXED** as Q2 (a): AR:80-84 Limits item, no behaviour change. Its facts true: CTH:320-322 write callback uri, userName (= device key, issued for the device), password; agent id into Reserve (CTH:359); accessory context id CTH:282 into the payload; 2/64 per letter case-insensitive over 39 positions = about 1.2e-6 (DERIVED, as the text says).

## (d) X481 landed (PR 314) before this head; X484 landed (PR 315) after it

- **Seat's census per S1 correction 7: DONE** (STATUS:27, re-run after PR 314: WHY item 3 names hit only the two SV files; verb not in the list; STATUS:46 (2) no file under src outside the Agents assembly names `Oxpd1CardTriggerHandler` or `HidReportAsync`). Re-checked by me (`git grep` at 8630269e over src and tests outside the Agents projects: 0 hits of `Oxpd1CardTriggerHandler`; `HidReportAsync` only in the X481 test's recording handler, Server.Tests/Oxpd1CardReportRouteCellTests.cs:179). AR:19 "The shipped route registers none of it" holds: `ServerHost.cs:103` registers `Oxpd1CardReportHost.Off`, `:210` maps `/oxpd1/accessories/card-report` to the Off host (404 before any read).
- **No route mapped to a handler that does not exist; no type name collides.** X481's `Oxpd1CardReportHost.On(Oxpd1CallbackCredentials, IOxpd1AccessoriesCallbackHandler)` takes any handler of the interface CTH implements (CTH:38); X484's types (Oxpd1OwnedAccessoryContexts, Oxpd1OwnedAccessoryHost/Route, Oxpd1RegisterOwnedReaderVerb, SecretStoreAccessoryHashStore, Oxpd1AccessoryRegistrar, ...) share no name with the branch's (Oxpd1CardTriggerHandler, Oxpd1HidTrigger, Oxpd1OwnedTrigger, Oxpd1AccessoryTriggerReader, IOxpd1AccessoryContexts, IOxpd1CardReservedSink, IOxpd1DeviceClients, Oxpd1SecurityActionSignature).
- **One disagreement, for the wiring lane: see M1 below** (which credential set checks a card report).

## KNOWN RECORD DEFECT check

`git diff 5cbdf9d5 8630269e` `+` lines and the 8630269e message grepped (case-insensitive) for `kam|product owner|owner|ruling|ruled|tuesday|decision|christmas|18 dec`: 0 hits. No ruling quoted or attributed in the fix; nothing to print beside `decision_queue.sh show`. Round 1's check of 638ec6f1 stands for 5cbdf9d5 (blob-equal). Also 0 hits of `X4nn`/`B3nnn` ids; non-ASCII bytes in the fix diff + message: 0 (python).

## Gates (RELAYED from STATUS and the lane logs, NOT re-run), against the kit's predictions

- Baseline Agents.Tests at HEAD0: 410 = PREDICTED (A0 = 410).
- Red-first (cells only, CTH untouched, `logs/red.log` read): total 412, failed 1 = CT18 (`Expected "k7q9w2"` / `Actual "p3m8"`, CTT:405); CT19 green. = PREDICTED.
- After SPEC 1-4: 412, failed 0, build 0 warnings. = PREDICTED.
- Mutants, three runs (bases 4d170877, 3192d246, 13932b52; `logs/mutants3.out` read): mSeamIgnored CT01; mReserveEach CT07; mAnyId CT08, CT15; mAnyContext CT09; **mNoExpiry CT10, CT19**; mNoObserve CT11; mAnyReader CT03 (2 cases); **mLatestWins CT18**; **mHeldPastExpiry CT19**; mBindAny SX03, SX05. MATCH 10, compile errors 0, each restored equal. = PREDICTED.
- Census: PASS each run, plant `FAIL PLANT:7` fires, CTH code control fires (`logs/census3.out` read).
- Whole run at 13932b52 (`logs/whole3.log` tail read): total 6528 = 6499 + 29, failed 0, succeeded 6524, skipped 4. The kit's 6522 = 6493 + 29 was at 4d170877; the kit's Main-moved rule takes T from the new main's own push run (6499, read by the seat's hosted3 on run 48784461248). = PREDICTED by the rule. No class 247/204 event.
- RULES clean 1286 = 1281 + 5 (same rule; 1267 at the old base).
- Hosted on 8630269e, run 48786974547 (`logs/hosted-8630269e.out` read): PASS; total 6528 both legs, skipped 4, guard 50, unit 168 floor 168, RULES clean 1286, secret-scan hardened lines OK. My GET: 4 x success.

## Findings

Blocker: none.

Major: none.

- **Minor M1 (X481 x X479 disagreement, wiring lane; commission item d).** Two credential sets for one "card-report credential". CTH issues the card-report password through its OWN `CallbackCredentials` over a private in-memory store (CTH:117, :126, :305), and its doc says "The card-report route checks a callback by them" (CTH:123-124). X481's card-report route is turned on with `Oxpd1CardReportHost.On(credentials, handler)` (Server/Oxpd1/CardReportHost.cs:28), and the repo's only On pattern (Server.Tests/Oxpd1CardReportRouteCellTests.cs:43-49) passes the HOST's DI `Oxpd1CallbackCredentials` (over `SecretStoreCallbackHashStore`, ServerHost.cs:102), a different set. A wiring lane that copies X481's cells would 401 every card report of a CTH-issued password (fails closed; nothing wired today, so no false statement at the head). Not a seat defect (S1 correction 7 asked a names census, which the seat ran). For the PR body (named below) and the wiring brief: `On(handler.CallbackCredentials, handler)`.
- **Minor M2 (process, for Tuesday before landing).** main moved to d484f3be (PR 315, X484) one minute after the commission's GET; the branch is behind 1. Measured by me: X484 adds 8 files only (5 src, 3 tests), none of the nine; no type name shared; verb list unchanged; SRM's sentence still true; no X484 file names `IOxpd1AccessoryContexts`, `Oxpd1CardTriggerHandler` or the security core. So a squash onto d484f3be is textually clean, but the merged tree has not been built or run (hosted ran on 8630269e over 13932b52). Tuesday's call: rebase + hosted (the kit's Main-moved rule, T and rules from d484f3be's own push run), or land on the measured disjointness and read main's own push run after.
- Info I1: commission (b)'s `git diff 638ec6f1 5cbdf9d5 -- src tests` is not empty (main's own movement, PR 314's five files); blobs and patch-id prove the rebase carried no content change (above).
- Info I2 (X484 x X479, wiring lane): X484's `Oxpd1OwnedAccessoryContexts.TryGet` (Server/Oxpd1/OwnedAccessoryContexts.cs:56-82, at d484f3be) is the natural source of the accessory context id CTH asks through `IOxpd1AccessoryContexts` (CTH:282), but it does not implement that interface and it WAITS up to its arrival wait (0-3 s, `Monitor.Wait` under its own lock). CTH calls `contexts.TryGet` outside its own lock inside the synchronous `TriggeredAsync`, so a wired adapter delays that device's trigger answer by up to 3 s and stalls no other device's session. Also its ContextRevoked removes an id only when the id matches (:109-113), while CTH drops the device's card session on a revoke of any accessory (AR:78-79 Limits). Both for the wiring lane.
- Info I3: CTT:490's synthetic callback `https://printsuite.example.test:8443/oxpd1/callbacks/card-report` differs in path from X481's route `/oxpd1/accessories/card-report` (CardReportRoute.cs:25). Test-only synthetic value; CTH takes the address from the host (CTH:88-114). A wiring lane passes the route's own path.
- Info I4 (carried from the drafter, kit's choice): first-wins trades round 1's later-wins race for a slot hold: a stale or forged first card (from a holder of that device's card-report credential) blocks real taps until a reserve completes or the lifetime (default 10 s) passes. Kit B3079A:16's ruled shape; AR:57 names a leaked credential.
- Info I5 (process): STATUS:19 records one subshell `cd` into the clone for repo_rules (read-only; no result depends on it).
- Info I6: the squash drops both commits' Co-Authored-By trailer; the PR title should be X479's subject (below).

## PR BODY

**Agents: OXPd 1.9 card tap the HP way, card-report callback and one reserve per card, off by default**

What changed (library only, `src/Datasec.Suite.Adapters.Oxpd1.Agents`, and its tests; two commits squashed):
- `Oxpd1ActionTrigger` gains `OperationId`: the action endpoint now makes the trigger's `actionOperationId` (trigger name, `.`, a new 32-digit GUID) before the handler is asked and hands it over; the reply carries the same id. Two lines of `Oxpd1ActionEndpoint.cs` change.
- `Oxpd1CardTriggerHandler` (new), for `OwnedAccessoryEventTrigger` and `HidReportEventTrigger` and as the card-report callback's handler:
  - An owned ContextCreated/ContextResent of an enabled reader whose accessory context id the host knows answers four operations: HidStopReadingAction, HidCloseAction, HidOpenAction, HidStartReadingAction. The last carries a new 64-character lower-hex server context id and the card-report callback (SOAP 1.2, connection and response time-outs 5 s) with a card-report credential issued for the device; only its hash is kept, in memory.
  - Card bytes arrive at the callback as HID report events (never in a trigger). An event of the session's reader under the session's server context id is decoded. A held card past its lifetime (default 10 s), with any reserve issued for it, is dropped first; then the first card the event finishes is held while the session holds no card. A card read while one is held is dropped and never replaces it.
  - The first HID report trigger while a card is held and no reserve is issued answers ONE `ReserveAuthenticationContext(agentId)` and records the issued id. Only a completion of exactly that id, with a `ReserveAuthenticationContextResultPayload` holding one `authenticationContextId` of 32-128 ASCII letters and digits, hands the card and that id to the host's `IOxpd1CardReservedSink`. The card and the reserve id then leave the session, so the next card gets its own reserve.
  - ContextRevoked drops the device's session and credential. At most 64 devices hold a session. With the signature seam off the handler answers 0 operations to every trigger and acts on no completion.
- `Oxpd1AccessoryTriggerReader` (new): reads HP's two accessory trigger payloads by local name in HP's order; anything else is false and the handler throws (500 Receiver fault, no payload value in the body).
- `Oxpd1SecurityActionSignature` (new): the action route's signature seam ON over the security core: the HMAC request check, the device's recorded client compared in constant time (UTF-8), the reply signer. `IOxpd1DeviceClients` is the host's record; no implementation in this assembly.
- READMEs: Action (the card tap, two rows, the one password-carrying builder field, Limits) and Security (two rows; the paragraph on what calls the core now names the server's store over the host's secret store and the operator verb `oxpd1-register-card-reader`, which is not in the server executable's verb list; no route runs the check or signs a reply with it).

Cells (fakes only): CT01-CT19 (`CardTriggerHandlerTests`), SX01-SX05 (`SecurityActionSignatureTests`): 29 new cases. CT18: a second card while one is held is dropped (the sink takes the first card; no reserve follows for the second). CT19: a held card past its lifetime is replaced by the next card.

Measured (relayed from the lanes' STATUS and logs, not re-run here):
- First commit, red-first: 26 red (CT01-CT13, CT15-CT17, SX01-SX05), CT14 green, as predicted. Second commit, red-first: CT18 red, CT19 green (the code already dropped an expired card), as predicted.
- Ten mutants, each red set as predicted (run at three bases): seam ignored -> CT01; reserve per trigger -> CT07; any completion id -> CT08, CT15; any server context -> CT09; no expiry -> CT10, CT19; no Observe on revoke -> CT11; any reader -> CT03; any client bound -> SX03, SX05; later card replaces the held one -> CT18; held card kept past its lifetime -> CT19.
- At main 13932b52: whole run 6528 = 6499 + 29, failed 0, skipped 4, warnings 0; repo rules clean 1286 = 1281 + 5; password census pass (only the HidStartReading builder field carries a password; README lines that name it are the named rows and Limits items).
- Hosted on 8630269e (run 48786974547): linux, windows, rules, secret-scan all success; total 6528 both legs.

Limits (in the Action README):
- UNMEASURED: every frame of the card tap (both triggers' payloads, the four operations, the card-report events, the Reserve result).
- The card-report password travels inside the signed Action reply and is kept as a hash in memory only; after a restart a device's card reports are refused until its next owned accessory trigger.
- At most 64 devices hold a card session; the next is refused until a revoke or restart.
- The HID report trigger's own serverContextId is read for its form and not compared (whose it is is UNMEASURED).
- A ContextRevoked of any accessory on the device drops the card session; whether that should be limited to the session's reader is for the post-Christmas security assessment.
- A value the handler writes into an answer that holds the text `xmlns` in any letter case (the card-report password, the device key, the callback address, the host's accessory context id, the authentication agent's id) makes the reply signer refuse the reply: with the seam on that trigger is a 500; for a random password about one start in a million (DERIVED, not run).

For the wiring lane (not in the README): the card-report route on main (`/oxpd1/accessories/card-report`, shipped off) must be turned on over the handler's own `CallbackCredentials`, the set that issues the card-report password, not the host's registered callback credentials; a held first card blocks later taps until it is reserved or its lifetime passes.

NOT RUN / NOT WIRED: no route registers the handler or the seam (the shipped action route is unchanged: empty dispatch, seam off; the shipped card-report route is off); no host supplies `IOxpd1AccessoryContexts` or `IOxpd1DeviceClients`; no device, reader, card, frame capture, tenant or HP action. Not deployed; not wired.

## VERDICT

GO: no Blocker, no Major. The fix is the kit's one condition plus its doc, README and cells, word for word. 5cbdf9d5 is 638ec6f1 rebased with no content change. Round 1's M1, M2 and M3 are fixed as ruled. The relayed gates equal the predictions. Before the squash, Tuesday decides on M2 (main moved to d484f3be, branch behind 1, paths disjoint). M1 goes to the wiring brief.

VERDICT B3103A: GO
