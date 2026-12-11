# VERDICT X486 Reader B (security), commission B3103 (G1 round 2; shape B3096 -> B3075, Reader B; plus B3103 "Reader B first jobs")

Reader B, model claude-opus-5-5. Started `date` Sat 12 Dec 2026 00:09:34 AEDT; written Sat 12 Dec 2026 00:11:59 AEDT (`date`).
Read verbs only: `gh api -X GET` (GH_CONFIG_DIR by path) and `git --no-optional-locks show/diff/grep/rev-parse` in the lane clone `.tools/b3097a-x486/clone`. No build, test, fetch or checkout. Nothing under `!CODING` written; no `4_Credentials/` or `3_Access_Keys/` file opened. Every run figure below is **RELAYED from STATUS and the lane logs, not re-run**.

## Inputs read whole
- Commissions B3103, B3096 and B3075.
- Kit B3097A (63 lines, S1-S8, last line `READ-WHOLE-BY-TUESDAY: DONE`).
- Drafter report B3097 (last line `DRAFT B3097: DONE`).
- ANSWER-1 (TapBUsages `internal static readonly`).
- Round-1 verdicts VERDICT-X479-A.md and VERDICT-X479-B.md.
- STATUS `2026-12-11_B3097A_X486_STATUS.md`, last line `READY B3097A-X486: 8630269e69110ab75bf31134ea9c17bf7c13e164`.
- The project's `CLAUDE.md`.
- Lane: `gate/` (lists only), `scratch/census.py` (diffed with X479's), `logs/mutants3.out`, `logs/census3.out`, `logs/whole3.log`.

## Subject (GET 00:09:52 AEDT)
- Branch `b3079a/x479-oxpd-flow1-card-trigger-handler` = `8630269e69110ab75bf31134ea9c17bf7c13e164`. Lane clone HEAD is the same; `git status --short` is empty.
- `compare main...8630269e`: ahead 2, merge base `13932b520497dafbbefa115b69cb82ba9267233d`.
- Commits:
  - `5cbdf9d5` (X479, parent 13932b52)
  - `8630269e` (the fix, parent 5cbdf9d5)
  - Author and committer of both: `kamil.kreiser@datasec.com.au`.
- 9 files (the same 9 as round 1, same letters):
  - A +185 `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1AccessoryTriggerPayloads.cs`
  - M +2 -2 `.../Action/Oxpd1ActionEndpoint.cs`
  - M +6 -1 `.../Action/Oxpd1ActionTypes.cs`
  - A +435 `.../Action/Oxpd1CardTriggerHandler.cs` (CTH)
  - M +31 -5 `.../Action/README.md` (AR)
  - A +60 `.../Security/Oxpd1SecurityActionSignature.cs`
  - M +9 -5 `.../Security/README.md` (SRM)
  - A +594 `tests/.../Action/CardTriggerHandlerTests.cs` (CTT)
  - A +151 `tests/.../Security/SecurityActionSignatureTests.cs`
- Check-runs on 8630269e (GET): rules, windows, secret-scan and linux are each `completed success`. There is no CodeQL run on a branch push.
- **MAIN MOVED DURING THIS GATE.** At 00:09:52, main = `d484f3beb07440cea0ec1a1463b8bb605ee74c21`.
  - That is PR 315 (X484, `b3084a/x484-oxpd-flow1-accessory-registration`), merged at 13:09:51Z = 00:09:51 AEDT, after the seat's READY.
  - `compare d484f3be...8630269e`: ahead 2, behind 1, diverged. The first compare's "behind 0" was read against the old main.
  - PR 315 changes 8 files, all outside the 9 (`S/Adapters.Oxpd1/Oxpd1OwnedAccessory.cs`, 4 under `S/Server/Oxpd1/`, 3 test files). No path overlaps. See Info I1.
- Open PRs: 316 only (X485, `b3088a/x485-...`), which is not this branch.

Line numbers below are `git show 8630269e:<path>`.

## Round-2 scope (b): is 5cbdf9d5 = 638ec6f1 rebased, with no content change?
- **YES.** The nine paths' blobs at 638ec6f1 and at 5cbdf9d5 are identical (`rev-parse <c>:<path>`, all 9 EQ). For example:
  - CTH 85ffdaea0f
  - AR f9c9e94e89
  - SRM 30f9b24be4
  - CTT 0cf2f35873
  - These equal the kit's S2 values.
- The four M paths' base blobs are also equal at 4d170877 and 13932b52 (AEP 179f65fb, ATY 531f913c, AR 327b6a59, SRM f5f2470b). So the patch is the same patch.
- `git diff 638ec6f1 5cbdf9d5 -- src tests` is NOT empty, but only because main moved. It shows X481's 5 Server/Server.Tests paths; none of the 9 is among them.
- `diff --name-status 13932b52 5cbdf9d5` gives the nine, with the same letters (5 A, 4 M).
- Round 1's verdicts therefore stand for 5cbdf9d5.

## Round-2 scope (a): the fix commit 8630269e against kit B3097A
`git diff 5cbdf9d5 8630269e`: 4 files (CTH, AR, SRM, CTT), +66 -12. This is OWNED exactly; no src type, member or file was added.
- **SPEC 1 is met.** CTH:216 is `if (card is not null && session.Card is null && session.ReserveId is null)`. It is the only code line changed. The expiry drop is CTH:209-213 (`long now`, `if (Expired(session, now)) { session.Clear(); }`) and comes before it. The decoder still decodes every event of the session's reader (CTH:215).
- **SPEC 2 is met.** CTH:190-196 keeps the first two sentences, and the third is the kit's sentence verbatim.
- **SPEC 3 is met.** In AR:30 the row text replaced is the kit's. The Limits item is AR:80-84, the kit's text wrapped. No other AR line changed.
- **SPEC 4 is met.** In SRM:5-11 the bold words are kept and the rest is the kit's sentence, wrapped.
- **CELLS are met.**
  - CardB const, and `internal static readonly byte[] TapBUsages` per ANSWER-1, with doc lines ":30 at BASE" and ":36 at BASE".
  - `Tap` gains a last parameter `byte[]? usages = null`.
  - The class summary reads "(CT01 to CT19)".
  - CT18 and CT19 are as the kit words them.
- **KNOWN RECORD DEFECT check.** The added lines and the 8630269e commit message were grepped for `kam|product owner|owner|ruling|ruled|tuesday|decision|18 Dec|christmas`: 0 hits. The only "post-Christmas" in AR is round-1 text (AR:79), with no attribution. No ruling is attributed, so no `decision_queue.sh show` was needed.
- Non-ASCII in added lines: 0.

## Round-2 scope (c): M1, M2 and M3 fixed as Tuesday ruled
- **M1 (held card replaced) is FIXED** per Q1 (a). See Job 1.
- **M2 (stale SRM) is FIXED.** At this head:
  - SRM:6-9 names `SecretStoreSecurityKeyStore` and the verb `oxpd1-register-card-reader`.
  - `oxpd1-register-card-reader` appears in src only in the verb's own file (`Oxpd1RegisterCardReaderVerb.cs:40, :53, :68`) and SRM:8. So it is not in the executable's verb list, and the sentence holds.
  - X484's 8 files at d484f3be name none of the census types (positive control: `HidReportAsync` fired in its `OwnedAccessoryContexts.cs:85`). Its `Oxpd1RegisterOwnedReaderVerb.cs:90` says it, too, is NOT in the verb list. SRM stays true after PR 315.
- **M3 (`xmlns`) is FIXED** per Q2 (a), as a Limits item only (AR:80-84). It names all five written values, and CTH has no behaviour change.

## Round-2 scope (d): X481 census (security view; Reader A owns the full census)
- X481 (PR 314) adds `Server/Oxpd1/CardReportRoute.cs` (POST `/oxpd1/accessories/card-report`), `CardReportHost.cs`, and ServerHost:103 `AddSingleton(Oxpd1CardReportHost.Off)` with :210 `MapPost(...)`.
- **One definition of "card report".** The route hands the body to `Oxpd1CheckedAccessoriesEndpoint`. That endpoint checks `credentials.TryVerify` first (`Oxpd1CheckedAccessoriesEndpoint.cs:123`), then calls `handler.HidReportAsync` (:215).
- **The route's handler type exists.** It is `IOxpd1AccessoriesCallbackHandler` (`Oxpd1AccessoriesEvents.cs:171`), which CTH implements (CTH:38).
- **Nothing in src outside the Agents assembly names `Oxpd1CardTriggerHandler`.** The shipped route maps Off (404 before any read, CardReportRoute:37-43), so AR:19 "The shipped route registers none of it" holds.
- **The CTH doc sentence at :123-125 is true.** It says the card-report route checks a callback by these credentials before `HidReportAsync`, and that is what happens when the host is turned On.
- The STATUS records that the seat re-ran S1 correction 7's census after PR 314 (RELAYED). My grep agrees.
- No disagreement found. Wiring notes are in Info I3 and I4.

## Job 1: can a second card displace, bind to, or start a second sign-in over a held, unreserved card?
**Displace: no.**
- In HidReportAsync, under `lock (sync)` (CTH:200-221), a card is held only when `session.Card is null && session.ReserveId is null` (CTH:216).
- A second read is still decoded (CTH:215), so the decoder's ordinal state follows, but it is not stored. `Since` is not reset, so the lifetime does not restart.
- This holds for another user's tap on the same reader and session, and for a forged frame by a credential holder.
- **Pinned by CT18** (CTT:392-406). The sink takes `CardA`, and a later HID trigger answers 0 operations. It is red under mLatestWins (RELAYED).

**Replayed frame:** even if it arrives after the held card is consumed, it is not re-held.
- The decoder passes the ordinal as the assembler's sequence. `CardReadAssembler.Accept` refuses `sequence <= lastDelivered` before decoding (`Datasec.Suite.Cards/CardReadAssembler.cs:202`).
- A frame under another server context id, or from another reader, is not decoded (CTH:202-204).
- This is unchanged from round 1 and has no cell in this lane (decoder cells own it).

**Bind: no.**
- A reserve is recorded only when `session.Card` is not null (CTH:349, :355).
- The completion takes `session.Card` out under the same lock that compares the id (CTH:168-174).
- Since the held card can no longer change between reserve and completion, the reserved card is the one that was held when the HID trigger came.
- A read during an issued reserve is also dropped, because `Card` is non-null whenever `ReserveId` is (Info I6).

**Second sign-in: no.**
- A HID trigger answers a Reserve only while `ReserveId is null` (CTH:350).
- After the completion, `Clear()` empties both fields (CTH:174, :393-397). The dropped tap B was never queued, so the next HID trigger answers None. CT18's last assertion pins this (CTT:405).

**Expired held card (Q1 a): held cleanly.**
- CTH:210-213 runs `Expired` (CTH:363: `Card is not null && GetElapsedTime(Since, now) >= lifetime`), then `Clear()`, which drops the card and any reserve.
- In the same lock, the new read is held with `Since = now` (CTH:218-219).
- **Pinned by CT19** (CTT:410-426): the sink takes `CardB`. It is red under mHeldPastExpiry and mNoExpiry (RELAYED).
- A completion of the dropped reserve that arrives late finds `ReserveId` null, or a new id, and returns (CTH:157, :168). The id comparison is pinned by CT08 and CT15 (mAnyId); the exact sequence "expired reserve, new card, late old completion" has no cell (Info I6).
- At exactly the lifetime the card counts as expired (`>=`). This is the Stamp's S1(6a), a fact with no cell.

## Job 2: locks and clocks
- **One lock.** The expiry check, the drop and the hold-or-drop decision are all inside the one `lock (sync)` block, CTH:200-221. Inside it:
  - `time.GetTimestamp()` reads a clock
  - `decoder.Decode` runs under the decoder's own nested lock (`Oxpd1CardDecoder.cs:71`), CPU only: the assembler, no I/O
  - no `await`, no wait, no I/O
  - The lock order is unchanged from round 1: handler `sync` -> decoder `sync`. No callback into the handler, so no deadlock.
- **Clock in code.** Only the injected `TimeProvider`'s monotonic stamp is read (CTH:69, :115, :209, :338, :363; doc :74 "only its monotonic stamp is read"). No wall clock is used.
- **Clock in cells.** `CardTime : TimeProvider` (`CardFakes.cs:9-21`) is a fixed stamp moved only by `Advance`. CT19 advances `DefaultCardLifetime + 1 s` (CTT:417). CT18 does not advance.

## Job 3: round 1's Reader B Info items for the wiring lane, re-read at 8630269e
- **I1 (same signature instance in handler and endpoint): still true.** CTH:63 and :132 are unchanged.
- **I2 (TriggeredAsync is synchronous; `contexts.TryGet` must not block): still true, and the context has changed.**
  - X484 (landed in d484f3be, after this head) adds `Oxpd1OwnedAccessoryContexts.TryGet` (`Server/Oxpd1/OwnedAccessoryContexts.cs:56-81`). It has the same shape as `IOxpd1AccessoryContexts.TryGet` (CTH:13-17) and is the natural filler.
  - It waits up to 3 s by `Monitor.Wait` (:22, :79). It runs outside the handler's lock (CTH:283), so other devices are not stalled, but the request thread is held up to 3 s, outside the endpoint's handler bound. See Info I1.
- **I3 (password in clear inside the Action reply; the callback must be https): still true for the action route.**
  - X481's card-report route now refuses a non-HTTPS call with 403 when it is On (CardReportRoute:45-50).
  - CTH:95-99 still requires an https callback.
- **I4 (`xmlns`): now named in Limits (AR:80-84).** Closed as Info.
- **I5 (server context id and reserve id compared ordinally, not in fixed time): unchanged** (CTH:168, :204).
- **I6 (a failed run prints the synthetic password): unchanged.** CT18 and CT19 assert only synthetic card strings (`CardA` "k7q9w2", `CardB` "p3m8"); no password is involved.
- **Round-1 Job 3 (b) (a reply failure after a reserve leaves the reserve until the lifetime, and cards are dropped in that window): still true, and the window is wider.**
  - With the fix, an unreserved held card also blocks every later read until it is reserved, completed or expired.
  - The lifetime defaults to 10 s and is capped at 2 min (CTH:59, :104). The cap applies to the reserve stage too, because `Since` is reset at the reserve (CTH:356).
  - So a credential holder, or a stale first tap, can squat the slot for that long. This is the kit's ruled shape (kit B3079A:16; Stamp S1(5)), and AR:57 already names a leaked device credential.

## Relayed measurements (STATUS and the lane logs, not re-run)
- **Red-first** (cells only): Agents.Tests 412, failed 1 = CT18, with CT19 green. This matches PREDICTED.
- **Green after SPEC 1-4:** 412, failed 0, build 0 warnings. This matches PREDICTED (A0 410 + 2).
- **Mutants, run 3 at 8630269e** (`logs/mutants3.out`, read): all ten MATCH, compile errors 0, each restored equal. This matches kit Step 4.

  | Mutant | Red set |
  |---|---|
  | mSeamIgnored | CT01 |
  | mReserveEach | CT07 |
  | mAnyId | CT08, CT15 |
  | mAnyContext | CT09 |
  | mNoExpiry | CT10, CT19 |
  | mNoObserve | CT11 |
  | mAnyReader | CT03 (2 cases) |
  | **mLatestWins** | **CT18** |
  | **mHeldPastExpiry** | **CT19** |
  | mBindAny | SX03, SX05 |

  Runs 1 and 2 (at 4d170877/37bfa084 and at 48392064) also all match, per STATUS.
- **Census:** `logs/census3.out` reads CENSUS PASS, and the plant FAILs (`FAIL PLANT:7`).
  - The ONE adaptation, from `diff` of X479's and this lane's `scratch/census.py`: the README allowance accepts lines whose exact text equals SPEC 3b's three Limits lines. Exact-text matching cannot admit any other line.
  - Accepted: these lines name the word "password" and carry no value.
- **Whole run** (`logs/whole3.log` tail): total 6528 = 6499 + 29, failed 0. This matches PREDICTED as re-based on main 13932b52 (the kit's 6522 = 6493 + 29 at 4d170877 and 3192d246; STATUS says those runs also gave 6522).
- **Rules:** RULES clean 1286 = 1281 + 5.
- **Hosted:** 8630269e, run 48786974547, PASS: `--total 6528 --rules 1286`, skipped 4/21, unit/floor 168, guard 50/51. My GET agrees: all four check-runs succeeded.

## Findings
- **Blocker:** none.
- **Major:** none.
- **Minor:** none.
- **Info I1 (for Tuesday, process; not a defect of this head).** Main moved to d484f3be (PR 315, X484) at 00:09:51, after READY, and the branch is now behind 1.
  - Paths are disjoint, and X484's files hit no SRM census name (M2's sentence stays true).
  - The squash lands on the new main. Whether to re-run hosted, or ask for a rebase before the merge, is Tuesday's call under the kit's Main-moved rule.
  - This verdict covers 8630269e only.
- **Info I2 (wiring lane).** The natural `IOxpd1AccessoryContexts` filler at main d484f3be (`Oxpd1OwnedAccessoryContexts.TryGet`, :56-81) waits up to 3 s by `Monitor.Wait`. That wait would sit in the synchronous `TriggeredAsync`, outside the endpoint's handler bound (round-1 I2).
- **Info I3 (wiring lane).** `Oxpd1CardReportHost.On(credentials, handler)` (CardReportHost:28) takes the credential set separately from the handler.
  - The wiring must pass this handler's own `CallbackCredentials` (CTH:126). Another set fails closed: no device verifies.
  - The CTT rig's synthetic callback `.../oxpd1/callbacks/card-report` (CTT rig `Callback`) differs from the route's path `/oxpd1/accessories/card-report` (CardReportRoute:25). This is a synthetic test value; the host chooses the real address.
- **Info I4 (wiring lane).** X484's `Oxpd1OwnedAccessoryContexts` is a second `IOxpd1AccessoriesCallbackHandler`, on the owned-event route. Its `HidReportAsync` keeps nothing. CTH's decoder learns ContextCreated and Revoked from the owned triggers only (CTH:271, :301, :304), not from that route's events. There are not two definitions of "card report", but the wiring must not point the card-report route at that store.
- **Info I5.** The fix widens the window in which real taps are dropped: a held, unreserved card now blocks them, for up to the lifetime (10 s default, 2 min cap, CTH:59, :104). This is the kit's ruled shape (Stamp S1(5)).
- **Info I6.** With the fix, `Card` is non-null whenever `ReserveId` is.
  - So the `session.ReserveId is null` conjunct at CTH:216 is redundant. A mutant removing it would be equivalent (it survives by construction; this is not a test gap).
  - No cell runs the sequence "reserve expires, new card held, late completion of the old id". It is closed by `Clear()` plus the ordinal id comparison (CTH:157, :168), which CT08 and CT15 pin.

VERDICT B3103B: GO
