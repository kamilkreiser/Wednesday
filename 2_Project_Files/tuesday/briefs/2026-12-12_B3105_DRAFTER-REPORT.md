STARTABLE: kit B3105A (X487) YES once Tuesday stamps S1-S8 and answers Q1-Q7 (defaults stated). No live lane shares a path: PR 318 landed during drafting (`apps/` only); the only other live kit is records seat R459 (BACKLOG/CLARIFICATIONS). Read finding F1 first: it may decide whether Sunday's test gets past the first trigger, and nothing in this kit can fix it.

# B3105 DRAFTER REPORT: the flow-1 wiring kit (seat X487), OXPd_2

Drafter B3105, Opus, in session. Started after `date` printed Sat 12 Dec 2026 00:37:37 AEDT; this report was written after `date` printed 00:48:32 AEDT. Files written, all in Tuesday's briefs:
- `2026-12-12_B3105A_SEAT-X487_oxpd-flow1-serverhost-wiring.md`: 69 lines, 20314 B, sha256 prefix bd5dbcc689d4357d (after the M2 addition; `date` 00:49:44). Stamp slots and READ-WHOLE are left `____`.
- its `.measured` sidecar: 29 lines, one per claim.
- this report.

Nothing else was written: nothing under `!CODING`, no Jira, no message. Code was read from a tarball of main 74582840 extracted in the drafter's scratchpad, and from `gh api -X GET`.

## BLUF
1. **What the kit does.** One commit on `b3105a/x487-oxpd-flow1-serverhost-wiring` composes every landed flow-1 piece behind ONE lab switch, `Suite:Oxpd1:CardTap`, which is OFF by default. With the switch ON:
   - the action route gets the card trigger handler for both triggers, behind the production HMAC seam;
   - the card-report route is turned on over the HANDLER's own credentials;
   - the owned-event route is mapped (off by default, with a logger) and turned on over its own persisted set;
   - the contexts adapter and the device-clients adapter are added;
   - a lab sink is added that logs and does nothing else;
   - both registration verbs are added to the verb list;
   - the card-reader verb gets the host-name check;
   - the owned-reader verb prints an OWED line on a throw after the credential is issued.
2. **Size.** 13 owned paths (2 added, 11 modified). 20 new cases, all PREDICTED. 10 mutants with PREDICTED red sets.
3. **Sign-in.** Nothing switches the sign-in: a reserved card only logs one line (Q5 default). This follows "Prove both, switch the sign-in after Fri 18", read with `kam_rulings_today.sh 2026-12-09` (the tool takes a date), 16:21.
4. **`stamp_check.py`:** rc 0 in launch mode, and rc 0 in stamp mode with `STAMP_CHECK_REPO` set to the 74582840 tarball.
   - 29 of 29 claims are measured.
   - The read list passes stamp mode again after the M2 addition (rc 0). It passes on rule (a): every file of 15360 B or more is ranged, and the kit plus the files read whole come to 31784 B.
5. **Over the commission's size target.** The kit is about 20.3 KB of instruction; the target was 6-10 KB. The excess is the 13 paths, the 10 mutants and the C3 section. Tuesday may cut WHY's confirmed-at-main bullet or the SECURITY section into the Stamp if a seat's read budget needs it.

## FACTS MEASURED (instrument)
- **Main and PRs:**
  - Main was 74582840463ab2d1197bf8cdf640ea820601e184 at 00:38:17.
  - At 00:48:13 main was 16066f1a7907f116d255acfae6a6fecd4f98d05f: PR 318 (X483) landed. The compare reads ahead 1, 14 files, 0 outside `apps/`.
  - Open PRs after that: 0.
  - `matching-refs/heads/b3105a` 0 (control `heads/b3050a` 1).
- **Owned-path blobs at 74582840** (`git hash-object`, first 10 hex; unchanged at 16066f1a, which touched only `apps/`):

  | File | Blob | Lines |
  |---|---|---|
  | ServerHost.cs | 81f0c0a1a7 | 267 |
  | ActionRoute.cs | 645f99f419 | 209 |
  | Oxpd1OnboardAgentVerb.cs | 5f719d91e3 | 415 |
  | Oxpd1RegisterCardReaderVerb.cs | 5db152666d | 226 |
  | Oxpd1RegisterOwnedReaderVerb.cs | 50301beac9 | 334 |
  | Server README.md | 2389b75997 | 955 |
  | Security README.md | 625e48a212 | 105 |
  | Oxpd1SecurityActionSignature.cs | ccd1526b1d | 60 |
  | AgentRouteCellTests.cs | cd8dd7ff7b | 233 |
  | Oxpd1RegisterCardReaderVerbTests.cs | 6414027908 | 289 |
  | Oxpd1RegisterOwnedReaderVerbTests.cs | d02cd29b49 | 339 |

  The two new paths do not exist at main.
- **Census over the tarball:**
  - `CardTap` 0 hits (control `LibraryWiring` 1).
  - Cell prefix `WR` 0 (control `KS` 4).
  - `IOxpd1CardReservedSink`, `IOxpd1AccessoryContexts` and `IOxpd1DeviceClients` have no implementation under `src/`; only test fakes implement them.
- **Hosted at main 74582840:** the push run is `ci` 48792591163, and every check-run succeeded (linux, windows, rules, secret-scan, CodeQL csharp/python/actions/swift). Its job logs came back empty to `gh api`, so T, the rules count and the guards are NOT measured here. S2 reads them with hosted3, from the run of the main the seat starts on.
- **Partition:** `part.py` checked OWNED (13 paths) against `apps/**` and the records files and found 0 hits. Planted `apps/README.md` and `BACKLOG.md` fired.
- **Every `file:line` in the kit** was printed by `awk NR==` or `grep -n` over the tarball before writing. The literal ones are in the sidecar.

## WIRING LIST, each item confirmed at its source or marked
1. **Card-report ON over the handler's `CallbackCredentials`.** CONFIRMED.
   - `CTH:117` builds the handler's own set over a memory store; `CTH:126` exposes it; `CTH:305` issues into it.
   - The host's set at `SH:102` is a different set.
   - Sources: VERDICT-X481-B I2, VERDICT-X486-A M1, VERDICT-X486-B I3.
   - Kit: SPEC 1(b), cell WR04, mutant mCardReportHostCreds.
2. **X484's store is a second accessories handler and is never wired to card-report.** CONFIRMED.
   - `OAC:17` implements `IOxpd1AccessoriesCallbackHandler`; `OAC:85-89` keeps no report.
   - Source: VERDICT-X486-B I4.
   - Kit: SPEC 1(b) and cell WR03.
3. **`TryGet` can wait up to arrivalWait outside the handler's time limit.** CONFIRMED.
   - `OAC:79` waits with `Monitor.Wait`.
   - `CTH:137` answers with `Task.FromResult`, so the wait runs before `WaitAsync(bound)` at `AEP:276`.
   - Kit: Limit L2 and Q1.
4. **The parser's null level must become failure or off in the HTTP client.** CONFIRMED, but it is flow 2 (Android).
   - Source: VERDICT-X483-B:64, "The future HTTP client has to turn that null into a throw ... or into OFF".
   - NOT in this kit (Q2 default: a later kit).
5. **The session id is bound to the posting device.** CONFIRMED already true at main.
   - `CAE:123` takes the device from the credential; `CTH:202-204` keys the session by it and compares the server context id.
   - Source: VERDICT-X481-B I1.
   - Kit: a cell row in WR04.
6. **The owned route builds its own credentials over the new hash store, never a second registered object of the credentials type.** CONFIRMED.
   - `SH:102` is the only `Oxpd1CallbackCredentials(` in SH (count 1).
   - Source: VERDICT-X484-B I2.
   - Kit: SPEC 2 and cell WR02 (exactly one descriptor).
7. **Replay, no freshness.** CONFIRMED.
   - Static Basic bearer on both accessories routes (VERDICT-X481-B I4).
   - The signature window is 300 s (`SN:35`).
   - Kit: Limit L1.
8. **No handler timeout.** CONFIRMED (VERDICT-X481-B I7). Kit: Limit L2.
9. **Map owned-event off, with a logger, and add it to A03.** CONFIRMED.
   - `OwnedAccessoryRoute.cs:61` takes an `ILogger`.
   - A03's list (`ARC:72`) holds 5 routes today.
   - Kit: SPEC 2, ARC, WR02, mutant mOwnedUnmapped.
10. **Adapter to `IOxpd1AccessoryContexts`.** CONFIRMED: the signatures are equal (`CTH:16` and `OAC:56`). Kit: SPEC 1(c).
11. **Verb list.** CONFIRMED.
    - `OAV:70-73` lists three verbs.
    - `RCV:42` and `ROV:90` say each verb is NOT in the list, and so does `SRM:9` for the card-reader verb.
    - Kit: SPEC 4 and 5, WR07.
12. **arrivalWait.** CONFIRMED that the code has no default: the constructor takes 0 to 3 s (`OAC:28-37`). Kit: Q1.
13. **Per-device caps** (the shared 64 cap, VERDICT-X484-B M1). CONFIRMED. Kit: Limit L3 and Q3.
14. **A throw after issue keeps the new hash.** CONFIRMED.
    - `ROV:256` issues, `ROV:258` registers, and the catch at `ROV:280-284` prints only `failed`.
    - RO10's port throws inside RegisterAsync (`ROT:314-316`).
    - Kit: SPEC 4, RO11, Q4.
15. **Host-name equality.** CONFIRMED that the card-reader verb lacks the check: `RCV:103-110` has none.
    - The enrol verb (`EPK:122-141`) and the owned-reader verb (`ROV:180-196`) do check.
    - Source: VERDICT-X480-B Info 1.
    - Kit: KS04 row `otherhost`. The handler's callback is built on `Suite:HostName` (WR05, mCallbackHost).
16. **Tuesday's B3072 lane C item 3** (completions bind to the issued operation id). CONFIRMED already true at main: `AEP:314`, `CTH:355` and `CTH:168`. Kit: WR05, through the route.
17. **Tuesday's B3093 R3** (`TryGet` outside kit A's lock). CONFIRMED: `CTH:283` sits between the locks at `:272` and `:291`. Kit: WR06.

## D-LINES (drafter's decisions)
- D1: ONE switch with two keys, in `PanelSignInPull`'s form (`PSP:8-9`). Off is byte-equivalent to the landed statics (`ACR:33`, `:36`), so R01-R04 and CK01 stay green.
- D2: the composition lives in ONE new file (`CTW`) and is one disposable singleton. The routes resolve their hosts from it, and the card-report and owned host types stay as landed.
- D3: when the switch is On, the build resolves the composition eagerly and refuses by key. The signer needs the response key, which X480's verb issues (`RS:23-25`). This uses the `SH:164-186` dispose-then-throw form.
- D4: a test seam is added as an internal constructor taking the signature seam. Server.Tests cannot sign HMAC (`Oxpd1HmacSignature` is internal to Agents; InternalsVisibleTo names only Agents.Tests). The production seam is proved by WR09: an unsigned call is 401.
- D5: the card-reader verb's host check and the owned verb's OWED line are in this lane: they are on the commission's list and touch only verbs this lane lists.
- D6: `AR` (Action README) is NOT owned. Its off-host sentences stay true. `AR:11-12` ("Later slices bring the registration of the action agent ...") is already stale at main (X480 landed it), and that goes FOR RECORDS.

## FOR TUESDAY
1. **[SECURITY / SUNDAY] F1, the action route's credential.**
   - `ACR:12-13` and `AEP:61` check the HOST's Basic callback credential (the sign-in agent's, keyed by the serial).
   - X480's action-agent registration sends only HP's `runtimeAuthorizationToken`, which the verb draws and does not keep (`RCV:178-179`).
   - HP's SDK documentation for it says only "A secure string used as a run time authorization token" (OXPdLibNetFramework-1.9.0.xml:1580).
   - Which Authorization the device sends on ActionTriggered is UNMEASURED. If it is not the sign-in agent's Basic credential, every trigger is 401 on Sunday and this kit cannot change that.
   - Not ruled by the drafter. Suggest a Sunday check: capture the first ActionTriggered's Authorization scheme, not its value.
2. **[SECURITY] F2.** With the switch ON, the action route requires HP's HMAC signature by the client X480's verb recorded (`AEP:96-102`). Whether the lab device signs is UNMEASURED; an unsigned device gets 401 (WR09).
3. **Q1-Q7**, with the defaults in the kit:
   - Q1 (a): 2 s arrival wait.
   - Q2 (a): flow 2 in a later kit. This also covers VERDICT-X474-A:72 (switching to `off` does not stop phone badges enrolled earlier) and VERDICT-X485-B M2 (an unknown channel must never be classed as an NFC read).
   - Q3 (a): Limit.
   - Q4 (a): OWED line, exit 8.
   - Q5 (a): the lab sink, no sign-in.
   - Q6 (a): configuration keys.
   - Q7 (a): STOP.
4. **F3, the integration README.** The B3093 ROUND-2 Limits sentence (the password in the printer's non-volatile memory; a shared record replaced unseen) is carried into `SRD` Limits as L4. This lane owns the Server README.
5. **VERDICT-X485-B M2 (routed by Tuesday s566 mid-draft), read at source (VERDICT-X485-B.md:67).** The kit makes it a Limit, L7, rather than a cell, because this lane maps no read channel to a proximity evidence kind.
   - `PhoneBadgePolicy` and `NfcRead` have 0 hits in `src/` outside `src/Datasec.Suite.SignIn/` (control: the SignIn files hit).
   - A card from the owned HID reader goes only to the lab sink.
   - The rule binds the lane that first maps a channel (flow 2, Q2).
   - Step 5 adds a grep of the lane's added lines for those two names: 0 expected, and any hit is a STOP q.
6. **Main re-measured by GET at 00:49:44:** 16066f1a7907f116d255acfae6a6fecd4f98d05f (PR 318 landed, `apps/` only).
7. **F4 (minor, records).** VERDICT-X484-B 6(e) says X481's Off "logs nothing". At main, `CardReportRoute.cs:40` logs `off 404`, which CK01 asserts. It is the same on both routes; nothing to do.

## WHAT SUNDAY'S 1PM TEST NEEDS FROM THIS BUILD (B3084 items 3-7; each is the product owner's)
- **3, deploy.** The host's configuration needs:
  - `Suite:HostName` equal to the name the printer calls;
  - `Suite:Oxpd1:CardTap=on`;
  - `Suite:Oxpd1:CardTapAgentId` = the GUID the sign-in agent was onboarded with (`oxpd1-onboard-agent --agent-id`);
  - the response key in the secret store before the host starts with the switch on, or the build refuses (WR08).

  The callback is `https://<HostName>/oxpd1/accessories/card-report` on port 443 (L5).
- **4, X480's verb `--execute`.** Run it with the host STOPPED: the verbs open the store themselves, one process per partition (`Oxpd1OnboardAgentVerb` RunAsync doc). It needs `Suite__HostName` in the environment for the new host check, and an `--action-target` on that host.
- **5, the owned-reader verb.**
  - First a dry run, then `--execute`, still with the host stopped.
  - The device's first OwnedAccessoryEvent then has no listener. After the host starts, run `--resend --execute`. Since the verbs need the host stopped, the order is: stop, resend, start, or accept the race; Tuesday's to sequence.
  - Then press a card and read the logs: the `owned accessory: OwnedAccessoryEvent 202` line, the four operations, `card report: HidReportEvent 202`, and `card tap: reserved`.
- **6, checks.** WR03-WR05 are the same checks run against fakes. Capture frames with no id, password, serial or card in any log.
- **7, UNDO.** The undo lines are printed first by each verb. Switch the wiring off with `Suite:Oxpd1:CardTap=off` (or remove the key) and restart.

## UNMEASURED
- Every device behaviour and frame.
- The Authorization on action calls (F1).
- Whether the device signs (F2).
- Whether the owned trigger arrives before the OwnedAccessoryEvent, which is what Q1 depends on.
- The device's time-out on an action answer.
- Hosted T, the rules count and the guards at main (S2 reads them).
- Nothing was compiled; every count and red set is PREDICTED.

DRAFT B3105: DONE
