From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X415 (kit B2955A): S4, the printer's number match of the phone sign-in by link. The printer page draws the number match; `POST /panel/hub/phone/match` takes ONE pick, redeems the held code once, opens the panel session; `POST /panel/hub/phone/cancel` ends it.** One commit, gate **G1**. The drafter ran no build: a failure traceable to this wording is a STOP question.

## WHY (MEASURED by drafter B2955, 07:17-07:22 2026-12-10, raw GET at BASE `d2abf624`; `PS` = `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs`, `SH` = `src/Datasec.Suite.Server/ServerHost.cs`, `PL` = `src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs`, `HP` = `src/Datasec.Suite.Panel/Hub/HubPaths.cs`, `RM` = `src/Datasec.Suite.Server/README.md`, `PT` = `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs`, `MT` = `tests/Datasec.Suite.Server.Tests/PanelPhoneMatchCellTests.cs` (new))
- Who decided (RELAYED): card `datasec-oxpd-passkey-phone-test-1209` = a ("S4 build started, full test carded when it lands"); the number match itself, C-362 (tapped 2026-12-08 18:27:35 "Yes, build it in"); the match screen's look, C-364 (approved 2026-12-08 20:11:25, built by X366, PR 242). Routes, rules, wording: TUESDAY'S.
- The gap: `PS:129` ends every state but Linked/Away, `PS:536` draws Matching as Refused; `PL:276` `Pick`: 0 callers in `PS`; `PS:608` `OpenAsync` never called; `SH:211-216` map no `HubPaths.PhoneMatch`/`PhoneCancel` (`HP:41,47`); `RM:333-334` "not served yet".
- **The trap:** `PS:298-305` `EndOf` CANCELS the Entra sign-in (wired `SH:106` to `EntraSignIn.Cancel`): a Matched entry dropped through `EndOf` before `CompleteAsync` makes every redeem `StateUnknown`. `PL:301-311` `End()` leaves Matched as it is.

## RULES (CLOSED; else a STOP question)
1. **Look (`PS:117-138`).** `TryLook` ends only states outside Linked, Away, Matching. `Look` carries the choices read under the same `_sync`; a Matching look with not 3 choices (ran out between reads) is Expired: ended, dropped.
2. **Page (`PS:530-546`).** Matching draws `RenderMatch(new PhoneMatchView(c0, c1, c2), profile)` via `PanelRoutes.RenderAsync`, no Set-Cookie; `:536` and `PS:386-389` corrected (Refused, Matched end). `PhoneSignInPage.cs` NOT changed (C-364).
3. **Pick (new `PanelPhoneSignIn.TryPick(binder, pick, ...)`, one `_sync` hold).** No entry: `NoEntry`. Link Linked/Away: `Waiting`, nothing changed. Else `PL.Pick`: Matched: the entry is REMOVED WITHOUT `EndOf` (no cancel) and its device, profile, `SignInState` and code are handed out; Mismatch/Expired/other: `EndOf`, removed, the end handed out.
4. **Match route** `MatchAsync`, in order: not HTTPS 403 no body; not a form 415 General; `ReadFormAsync` null 413 General; `TryPick(BinderOf, PanelRoutes.One(form, "pick"))`: `NoEntry` 403 SignInAgain; `Waiting` `ToPage`; an end: `BinderCleared` + `RenderEnded` (Mismatch, Expired, else Refused) as `PageAsync`; Matched: `CompleteAsync(state, code, RequestAborted)`, `EntraException` (only, as `PanelSignIn.cs:373-381`) gives `BinderCleared` + Refused end; then `OpenAsync` (`PS:608-646`, summary corrected).
5. **Cancel route** `CancelAsync`: not HTTPS 403 no body; else the binder's entry, if held, gets `EndOf` and is removed; answer 303 `HubPaths.Prompt`, `no-store`, `BinderCleared`, held or not (Q1).
6. **Map** after `SH:214`, exactly two `app.MapPost` lines in the form of `SH:211`: `HubPaths.PhoneMatch` to `MatchAsync(context, phone, sessions)`, `HubPaths.PhoneCancel` to `CancelAsync(context, phone)`.
7. **Docs.** `HP:5-9`: match and Cancel answered; `PhoneCode` and 3 other links not yet. `RM`: two rows after `RM:37`; `RM:302-305` (Matching draws the match); `RM:333-334` replaced by the routes' behaviour and Q2's bound. No log line names a pick, number, code or binder.
8. **Lifetimes unchanged** (Q2 a): `PL` NOT touched.

## CELLS (FIXED; case count is the prediction)
- `PT` C26 (`PT:809-830`) REWRITTEN, same count: the Matching page draws the match (three `pick` buttons = `link.Choices` in order), no Set-Cookie, `rig.Phone.Count` 1, link Matching. `PhoneEntra` (`PT:1002`, filter `PT:1066`) also answers `authorization_code` with an id token for the start's nonce (as `SignInFakes.cs:96-113`, READ ONLY). Class summary corrected.
- `MT` (new, `PhoneRig`; Matching by the real `/p/{link}` POST and callback, as `PhoneLinkRouteCellTests.cs:497-520`): M01 right place: 303 `/panel/apps`, session + cleared binder cookies, one `authorization_code` POST holding the code, link Matched. M02 Theory 8 (other place x2, `3`, empty, `00`, `x`, none, two picks): Mismatch end, 0 POSTs. M03 second pick after M01: 403. M04 pick at `MatchLife`: Expired end. M05 Theory 2 (Linked, Away): 303 `/panel/hub/phone`, unchanged. M06 Theory 3 (no binder, unknown, two pairs): 403, link Matching. M07 Theory 2 (415, 413). M08 redeem refused (fake 400): Refused end, sessions 0. M09 callback at 9:30, pick at 10:30 from the spend: Refused end, 0 POSTs. M10 Theory 2 cancel (held, none). M11 Theory 2 GET of each: as C03. M12 no log, page or header holds code, number, binder or state (as C10).
- PREDICTED: hosted `total` 6150 + 25 = **6175**; RULES 1208 + 1 = **1209**.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2955a-x415`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy its `clone.py`, `heavy.py`, `hosted3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `X395K` = `<briefs>/2026-12-09_B2887A_SEAT-X395_oxpd2-phone-entry-link-v2.md`. Branch `b2955a/x415-oxpd1-phone-match-step`, push only it. Launch name `Datasec/OXPd2-X415`. Never `cd`.
**OWNED PATHS** (`<lane>/gate/owned_x415.txt`): `git diff --name-status --no-renames <BASE>` = exactly `M PS`, `M SH`, `M HP`, `M RM`, `M PT`, `A MT`. **Any other path (`PL`, `PhoneLinkRoutes.cs`, `PanelSignIn.cs`, `SignInFakes.cs`, `PhoneSignInPage.cs`, `Identity.Entra/**`): STOP.** Alongside: X413 (`.tools/b2951a-x413/**`, its STATUS), X414 (no repo path), R446 (`1_Project_Definition/**`, Jira); X415 writes in `<briefs>` only `2026-12-10_B2955A_X415_*`. No lab redeploy, device run or tenant call (INT-1 hold stands until S4 lands and is gated).

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2955a` not 0; dotnet not 10.0.404; an `x415` name in `<briefs>`; a pane S3 does not allow; `MT` at BASE; BASE's `PS` blob not `ac02ed60e2` or `SH` not `b1d1360342` unless S2 names the move.

## THE WORK
0. FIRST line of `<briefs>/2026-12-10_B2955A_X415_STATUS.md`: `PROGRESS B2955A-X415: PENDING` within 5 min; REFUSE AT ONCE; `cp -n` this kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>`.
1. **Setup** as `X395K` Step 1 (names x415; subject `OXPd 1.x phone sign-in: the printer's number match redeems the held code once and opens the panel session`) WITHOUT its `-w -e FindLink -e WaitEnd` check (`X395K`:34; both are at BASE). PRIOR WORK by GET: open PR or unlanded branch on an owned path: STOP. Re-print WHY citations by `grep -n`. BASE (HEAVY): locked restore, build, Server.Tests whole, whole-solution Total.
2. **Tests first.** CELLS only (C26 rewrite, `PhoneEntra`, `MT`). Build 0 warnings; Server.Tests red = exactly C26 + the 25 `MT` cases; another set: STOP.
3. **Rules 1-8.** Server.Tests whole Failed 0, Total = Step 1's + 25; `PhoneSignInPageTests` unchanged and green. Mutants (each must red a cell): `EndOf` in place of the no-cancel removal (M01); `TryLook` ends Matching again (C26); Pick taken twice (M03).
4. **Chain** as `X395K` Step 5 (`git add` the 6 by name); OWNED PATHS; lock files equal BASE; whole solution `failed: 0`, Total = Step 1's + 25; `repo_rules.py .` = 1209.
5. **CHECKS** as `X395K` Step 6; `words.py` on the message and README added lines; non-ASCII ADDED 0.
6. **Commit, push, hosted** as `X395K` Step 7, `--total 6175 --rules 1209`. Main moved: rebase, Step 1's BASE heavy again, Steps 3-4 again, numbers = moved main's (ci job logs by GET) + 25 / + 1. Owned-path conflict or red: STOP, never re-run.
7. **CONTEXT:** ~75% `<briefs>/2026-12-10_B2955A_X415_HANDOVER.md`, last line `HANDOVER B2955A-X415: next <step> | done <steps>`.
8. STATUS as `X395K` Step 9 (FOR RECORDS: S4 served; X408 redeploy may be carded; Q2's bound). **LAST LINE:** `READY B2955A-X415: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## SECURITY (into STATUS)
One pick per link (`PL:276-298`), blind guess 1 in 3 (C-362); binder SameSite=Lax (`PS:408`): cross-site POST 403; `CompleteAsync` removes the pending first (`EntraSignIn.cs:151-154`); no secret logged (M12).

## READ LIST, HEAVY, HOLDS
At BASE: `<project>/CLAUDE.md`; `PS` 1-360, 375-660; `PL` 170-372; `SH` 100-110, 195-220; `HP` whole; `RM` 28-40, 285-342; `PT` 1-80, 800-830, 1000-1284; `tests/Datasec.Suite.Server.Tests/PhoneLinkRouteCellTests.cs` 400-543; `tests/Datasec.Suite.Server.Tests/SignInFakes.cs` 60-130; `src/Datasec.Suite.Server/Oxpd1/PanelSignIn.cs` 320-420; `X395K` Steps 1, 5-7, 9. ONE OXPd slot via `heavy.py`. No printer, Azure, deploy or human message; quarantine, never delete; no B-number or seat id in repo. **No history.md entry.**

## Questions with defaults
Q1 Cancel: (a) 303 `HubPaths.Prompt`, binder cleared, held or not; (b) the Declined end. Q2 Entra keeps a start 10 min (`EntraOptions.cs:94`); callback up to 10 min after the spend, pick 2 after it: (a) no change, a late pick draws Refused (M09), recorded; (b) `AwayLife` 8 min (`PL` owned, `Lifetime` 20, `Max-Age=1200`, README). Q3 Fetch Metadata on the posts: (a) none (Lax binder guards; M577 headers UNMEASURED); (b) as `PhoneLinkRoutes`.

## Stamp
- (S1) STAMP: STAMPED 07:26 AEDT 2026-12-10 by Tuesday s524. Read whole by Tuesday: this kit (10238 B). Drafter report B2955 NOT read whole (its BLUF only: base 6150/1208 measured, match screen approved C-364, Q1-Q3 open). LAUNCH CONFIG: default account (same as X413 and R446).
- (S2) BASE (main sha40; hosted Total; rules count): d2abf624824373f78c0ea4bd754028caf242bd19 (main by GET at the stamp, unmoved since PR 282); hosted Total 6150 linux and windows, failed 0 (push ci run 48393273036, read by s523); RULES 1208. Blobs at BASE by GET: PS ac02ed60e2, SH b1d1360342 (= the kit); MT absent (404); matching-refs heads/b2955a 0; <lane> absent; x415 names in <briefs> 0.
- (S3) PANES AND SLOT: Allowed beside: %0 Tuesday, %2087 Datasec/OXPd2-X413, %2093 Datasec/OXPd2-R446, and panes titled Datasec/OXPd2-X414, -X416, -X417 if they appear (X416/X417 wait for the heavy slot). X415 takes the ONE OXPd heavy slot via heavy.py; no other heavy OXPd job is running at the stamp.
- (S4) Q-ANSWERS: Q1 a; Q2 a (no lifetime change; a late pick draws Refused, recorded FOR RECORDS); Q3 a. Tuesday's choices, the kit's defaults.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5, BRIEF_SEAT_LEVEL=opus (OXPd CLAUDE.md line 7, C-56).
- (S6) TOOLS-SHA (`<src>` files): Read by Tuesday at the stamp: clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea (each equal to kit B2927A's S6).
- (S7) HARD-STOP (start, push-by, READY-by, stop): Start by 2026-12-10 09:00 AEDT; push by 12:30; READY by 13:30; hard stop 14:30.

READ-WHOLE-BY-TUESDAY: DONE (Tuesday s524, 07:26)
