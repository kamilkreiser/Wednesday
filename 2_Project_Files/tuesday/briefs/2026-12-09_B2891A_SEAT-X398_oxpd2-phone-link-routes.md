From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X398 (kit B2891A): the phone's side of the sign-in by link, `GET`/`POST /p/{link}` and the callback branch for a spent link (B2881 S2 + S3). Tests first.** One commit, gate **G1**, model `claude-opus-5-5` (row C3, `fleet/specs/model-routing.md:93`). **Frozen: Rule 9's anchors. The drafter ran nothing: a failure traceable to this kit's wording is a STOP question.**

## WHY (MEASURED at 586ff295; `SV` = `src/Datasec.Suite.Server`, `ST` = `tests/Datasec.Suite.Server.Tests`, `HB` = `src/Datasec.Suite.Panel/Hub`; X395 rewrites `SV/Oxpd1/PanelPhoneSignIn.cs`: re-print by `grep -n`)
- Who decided (RELAYED): product owner, board 2026-12-08 14:25:24, "lets go with option 3 and 5.  Option 3 is immediate" (option 3 = `tuesday/briefs/2026-12-08_B2810_SIGNIN-OPTIONS.md:16`); card `datasec-oxpd-security-defaults-530035-1208` = b; steps `tuesday/briefs/2026-12-09_B2881_PHONE-SIGNIN-LIVE-STEP.md` S2, S3.
- No `/p/` route (`SV/ServerHost.cs:198-248`); a phone `state` falls to the agent's callback (`SV/Oxpd1/PanelSignIn.cs:335-341`): 400, no body (`SV/Oxpd1/SignInRoutes.cs:228-232`).
- Unserved: `HB/PhoneLinkPage.cs` `:80` PathPrefix, `:88` IsLink, `:111` RenderLink (CSP `:124`), `:129` RenderEnded, `:133` RenderNumber, `:148` RenderNotFinished; `SV/Oxpd1/PhoneLink.cs` `:198` TrySpend, `:221` HoldsState (Away only), `:239` TryHold, `:136-146` Number (0 unless Matching), `:173-192` Find (no state check).
- `PanelRoutes.RenderAsync(context, status, render)` (`SV/Panel/PanelRoutes.cs:856`) writes the page's CSP (`:886`), no-store, nosniff (`:818-822`); the guard's no-store is `/panel` only (`SV/Panel/PanelPathGuard.cs:49-53`).

## INT-2 (Q1)
After this commit a phone at Matching shows its number while the printer page ends the link (X395 Rule 3) until S4. **Tuesday's hold:** no OXPd lab redeploy until S4 lands. You deploy nothing.

## RULES (CLOSED; else a STOP question)
1. `internal PanelPhoneSignIn(TimeProvider time, Action<string>? cancel = null)`; `SV/ServerHost.cs` passes `state => services.GetRequiredService<EntraSignIn>().Cancel(state)`.
2. **End cancels (Q3):** every end of an entry's link (replace, Lifetime drop, the page's end; not `Dispose`) then cancels a non-null `SignInState`, in one place holding B3.
3. `internal const int MaxSpent = 16;` (Q3): entries whose link is Away or Matching, under the lock.
4. `internal PhoneLink? FindLive(string? link, out string? device)`: under the lock, `PhoneLink.Find` over every entry's link; not live (B1): null.
5. `internal PhoneSpend Spend(string? link, Func<SignInStart> begin, out SignInStart? start, out string? phoneKey)`, `internal enum PhoneSpend { Ended, Full, Spent }`, all under the lock: `FindLive` null: Ended, `begin` not called; count (B2): Full; `SignInStart begun = begin();` (exceptions out); `TrySpend` false: `_cancel?.Invoke(begun.State);`, Ended; else Spent.
6. `internal PhoneLink? FindAway(string? state, out string? device)`: `HoldsState` on every entry's link, no early exit.
7. **New `SV/Oxpd1/PhoneLinkRoutes.cs`** (`internal static class PhoneLinkRoutes`): `Path = PhoneLinkPage.PathPrefix + "{link}"`; `PhoneKeyCookie = "__Host-dsphonekey"`; `PhoneKeyAttributes = "; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age="` + `(int)PhoneLink.AwayLife.TotalSeconds` (600), invariant. Every answer: not HTTPS 403 no body; else `Referrer-Policy: no-referrer`; pages by `PanelRoutes.RenderAsync` (statuses Q2).
   - **GET:** `IsLink` and `FindLive`: 200 `RenderLink(new PhoneLinkView(DisplayName, Location, EntraOptions.AuthorizeAddress))` (names by `PanelDevices.TryGet`, `SV/Panel/PanelDevices.cs:33,36`); else 404 `RenderEnded()`.
   - **POST** (reads no body): `Spend(IsLink ? link : null, () => <EntraSignIn>.Begin(null), ...)`. Ended: 404 `RenderEnded()`. Full, `TooManyPending`, host refusal: 503 `RenderNotFinished()`. Spent: 302 to `start.Address.AbsoluteUri`, no-store, ONE Set-Cookie (A1).
   - **Callback** `CallbackAsync(HttpContext, PhoneLink, string? device, string state)`: `TryHold(<key>, query has error, exactly one code else null)`; key = one Cookie line with one `__Host-dsphonekey` pair, else null (form of BASE `BinderOf`). Key cookie cleared (`Max-Age=0`) always. Matching and `link.Number` >= 10: 200 `RenderNumber(new PhoneNumberView(number, DisplayName))`; else `signIn.Cancel(state);` (A2), 403 `RenderNotFinished()`. No `CompleteAsync`, Graph or broker.
8. **Dispatch:** `PanelSignInRoutes.CallbackAsync` gains `PanelPhoneSignIn phone`; after the panel branch: `if (IsStateText(state) && phone.FindAway(state, out string? device) is PhoneLink link)` to `PhoneLinkRoutes.CallbackAsync`. Map GET and POST `PhoneLinkRoutes.Path` in `SV/ServerHost.cs`.
9. **Anchors, each once in its file.** `PanelPhoneSignIn.cs`: B1 `found?.IsLive != true`; B2 `>= MaxSpent`; B3 `_cancel?.Invoke(spentState);`. `PhoneLinkRoutes.cs`: A1 `PhoneKeyCookie + "=" + phoneKey + PhoneKeyAttributes`; A2 `signIn.Cancel(state);`. `PanelSignIn.cs`: A3 `phone.FindAway(state, out string? device)`.
10. Link, key, state, code reach no page, header (the Location aside), log, exception or `ToString`. `grep -c -i devicecode` on `PanelPhoneSignIn.cs`, `ServerHost.cs`: 0. **CLARIFICATIONS.md: NOTHING.**
11. **`SV/README.md`**, phone section and Limits only: `/p/` and the callback branch; request lines are off (`SV/ServerHost.cs:79-80`) but a provider-scoped rule writes `/p/<link>` (as S23, `SV/README.md:820-833`); Entra room panel 32 + `MaxSpent` 16 of `MaxPending` 64 (`:815-817`).

## CENSUS (new `ST/PhoneLinkRouteCellTests.cs`, class `PhoneLinkRouteCellTests`, on `PhoneRig` as BASE holds it; extra args via its `devices` array; no `PhoneRig`: STOP)
Existing cells: KEEP. **PL01** GET live: 200, `RenderLink` bytes, its CSP, no-store, no-referrer, no Set-Cookie, still Linked. **PL02** (GET unknown, not-a-link, spent, expired, replaced; POST unknown, spent, expired): 404, `RenderEnded` bytes, no Set-Cookie. **PL03** POST live: 302 to `PhoneValues.AuthorizeAddress`, ONE Set-Cookie = `PhoneKeyCookie + "=" + <43> + PhoneKeyAttributes` with `Max-Age=600`, Away, `SignInState` = Location's `state`; again: 404. **PL04** (GET, POST) plain HTTP: 403. **PL05** 17 devices: 16 spend, the 17th 503 and still Linked; device 0 replaced, then it spends. **PL06** spent entry replaced: `<EntraSignIn>.Cancel(state)` false; unreplaced control true. **PL07** whole path: 200 `RenderNumber` bytes, Matching, key cleared, `Entra.Starts`, `Polls` 0, `Cancel(state)` true. **PL08** (no cookie, wrong key, two pairs, `error`, no code, two codes, empty code): 403 `RenderNotFinished`, Declined (`error`) else Refused, `Cancel(state)` false. **PL09** (a panel state: panel branch; unknown state, phone state after Matching: 400 no body). **PL10** whole path at Trace: no log line holds link, key, state or code; control: Matching, lines not empty. PREDICTED 10 cells, 26 cases.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2891a-x398`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `X395K` = `<briefs>/2026-12-09_B2887A_SEAT-X395_oxpd2-phone-entry-link-v2.md`. Branch `b2891a/x398-phone-link-routes`, push only it. Never `cd`.
**OWNED PATHS:** `git diff --name-status --no-renames <BASE>` = exactly `A SV/Oxpd1/PhoneLinkRoutes.cs`, `M SV/Oxpd1/PanelPhoneSignIn.cs`, `M SV/Oxpd1/PanelSignIn.cs`, `M SV/ServerHost.cs`, `M SV/README.md`, `A ST/PhoneLinkRouteCellTests.cs`. **Any other edit (`PhoneLink.cs`, `HB/`, `ST/PanelPhoneSignInCellTests.cs` included): STOP.**

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; X395's READY sha (S2) not in BASE (`compare/<it>...<BASE>` `behind_by` not 0) or `X395K` absent; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2891a` by GET not 0 (control `heads/b2836`: 4); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; a pane S3 does not allow; an `x398` name in `<briefs>` (STATUS and kit copy aside).

## THE WORK
0. FIRST line of `<briefs>/2026-12-09_B2891A_X398_STATUS.md`: `PROGRESS B2891A-X398: PENDING` within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in that command).
1. **Setup** as `X395K` Step 1 (names x398; subject `Phone sign-in: the phone's link page and Sign in, and the callback holds the code and shows the number`; body: cells, INT-2). `git grep -n -w -e FindLive -e FindAway -e PhoneLinkRoutes -- SV ST` empty (control `-w FindLink`: 1+ file). Re-print WHY by `grep -n`. BASE heavy: restore, build, `ST` whole; Total (0: STOP).
2. **Tests first:** the build fails only on `PhoneLinkRoutes`, `FindLive`, `FindAway`, `Spend`, `PhoneSpend`, `MaxSpent`, the two-argument constructor (print each). Else STOP.
3. **Rules 1-11.** `0 Warning(s)`; `ST` whole Failed 0; Total change +26 (else STOP question).
4. **Mutants** (`<lane>/scratch/mutants_x398.json`, sha256 in STATUS first; suite `server` as `X395K` Step 4, cells the 10 PL labels). MATCH = `mutants_c3.py:140`.
   - mEndedShown B1 -> `found is null`. Red PL02.
   - mSpentBound B2 -> `> MaxSpent`. Red PL05.
   - mNoCancel B3 -> `_ = spentState;`. Red PL06.
   - mSpendNoKey A1 -> `PhoneKeyCookie + "=" + PhoneKeyAttributes`. Red PL03 PL07 PL08 PL09 PL10.
   - mNotFinishedKept A2 -> `_ = state;`. Red PL08.
   - mPhoneBranchOff A3 -> `phone.FindAway(state + "x", out string? device)`. Red PL07 PL08 PL09 PL10.
   ONE `run`, owner `'B2891A seat X398'`: 6 of 6 MATCH, undone equal. Compile error or DIFFER (247-shape included): STOP question.
5. **Chain** as `X395K` Step 5 (`git add` the 6 by name); `repo_rules.py .` = S2's count + 2 (PREDICTED).
6. **CHECKS** as `X395K` Step 6 (plant `SV/Oxpd1/PhoneLink.cs`: fires); Rule 10 counts.
7. **Commit, push, hosted** as `X395K` Step 7 with `--total <S2's total + 26> --rules <Step 5's count>`, other flags as there. Red: STOP, never re-run.
8. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-09_B2891A_X398_HANDOVER.md`, last line `HANDOVER B2891A-X398: next <step> | done <steps>`.
9. STATUS as `X395K` Step 9; FOR RECORDS: INT-2; to S4: S5(a) not built (AwayLife 10 + MatchLife 2 vs `PendingLifetime` 10, `PhoneLink.cs:73,76`, `src/Datasec.Suite.Identity.Entra/EntraOptions.cs:94`; `Begin`'s sweep drops a held state past 10 min, `EntraSignIn.cs:79`); the pick is 1 of 3 (`PhoneLink.cs:61`). **LAST LINE:** `READY B2891A-X398: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## SECURITY (into STATUS with what the cells proved)
**`/p/` text:** anyone; `IsLink` then a fixed-time compare over at most 32 entries; one 404 page for every non-live reason (PL02); `Begin` once per live link (Q4). A link holder (photo, forward) can spend it first: the page warns (`HB/HubStrings.cs:271`), the printer's pick remains (S4). **Key cookie:** set only by a spend, fixed time, wrong or absent ends the link (PL08). **`state`:** anyone; matched only to an Away link, fixed time. **`code`:** held unredeemed; forged fails at S4's PKCE redeem. **`error`:** Declined, cancelled. **Entra room:** without Rule 2 a stolen panel key's replaces pile pending states (PL06); `MaxSpent` keeps the panel's half-share rule (`SV/Oxpd1/PanelSignIn.cs:40-42`). **Logs:** request lines off (`SV/ServerHost.cs:79-80`, cells S16, P17); PL10 adds the link; README names the provider-scoped rule (Q5).

## READ LIST, HEAVY, HOLDS
At BASE: `<project>/CLAUDE.md`; whole: `SV/Oxpd1/PanelPhoneSignIn.cs`, `SV/Oxpd1/PhoneLink.cs`, `HB/PhoneLinkPage.cs`; `X395K` Steps 1, 4-7, 9; `SV/Oxpd1/PanelSignIn.cs` 320-460; `SV/Oxpd1/SignInRoutes.cs` 200-240; `src/Datasec.Suite.Identity.Entra/EntraSignIn.cs` 55-130; `SV/ServerHost.cs` 60-110, 198-215; `ST/PanelPhoneSignInCellTests.cs` classes `PhoneRig`, `PhoneValues`, `PhoneEntra`.
ONE OXPd slot via `heavy.py`. 247, 204 RECORDED in Steps 1, 3, 5 only, as `X395K`; a hosted red is a STOP. Disjoint: X394R, X397 (`contracts/**`). No printer, Azure, deploy, relay or human message; never delete (quarantine); no B-number or seat id in the repo; STATUS via temp file and `os.replace`. **No history.md entry.**

## Questions with defaults
Q1 INT-2: (a) accept with Tuesday's hold; (b) STOP, widen to S4. Q2 statuses: (a) link 200, ended 404, full 503, number 200, not finished 403; (b) all 200. Q3 Entra room: (a) Rules 2 and 3; (b) Rule 2 only, README names 32 + 32 = 64. Q4 a request bound on `/p/`: (a) none; (b) global. Q5 link in request paths: (a) PL10 + README line; (b) STOP. Q6 a mutant compile error: (a) STOP question.

## Stamp
- (S1) STAMP: ____
- (S2) BASE, X395's READY sha, hosted total, rules count: ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
