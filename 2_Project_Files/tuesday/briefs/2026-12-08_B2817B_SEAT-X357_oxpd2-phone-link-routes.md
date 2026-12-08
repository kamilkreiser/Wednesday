From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X357 (kit B2817B), lane L3b of the phone sign-in by link: routes, callback branch, the printer's match, the opt-in typed-code setting.** One commit, gate **G1 with a second independent check round**. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; row C2, `fleet/specs/model-routing.md:92`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **No edit is frozen: you write the code to the design note** (L2's renderers may still change). The drafter compiled and ran nothing.

## STARTS ONLY AFTER (REFUSE AT ONCE otherwise)
L1 (PR 241), L2 (the screens; lands after the product owner approves the mock-ups) and L3a (kit B2817A) landed. At S2's BASE `class PhoneLink` (`SV/Oxpd1/`), `RenderLinkWaiting` (Hub) and `DisplayName` (`SV/Panel/PanelDevices.cs`) are each present by `git grep -l`; any absent: REFUSE.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2817-x357`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s483/d2817/kit-tools-b`; `<design>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2811_ROW3-SIGNIN-DESIGN.md`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `SV` = `src/Datasec.Suite.Server`, `ST` = `tests/Datasec.Suite.Server.Tests`. Branch `b2817/x357-phone-link-routes`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE DESIGN (`<design>` sections 1 to 3 are the specification; read whole)
BASE differing from a cited line: `STOPPED: NEEDS TUESDAY source differs: <what>`. Refinements (DERIVED):
1. Press: the entry holds a `PhoneLink`, no `DeviceCodeUserSignIn` call; no `Suite:HostName`: 503 TryLater, nothing held. QR link = `https://` + that name + `/p/` + link, never a request value.
2. `GET /p/{link}`: live: `RenderLink` (name, location, authorize address); every other case ONE byte-equal ended page and status; no Set-Cookie; `no-store`; spends nothing.
3. `POST /p/{link}`: `Begin(null)`, then `TrySpend(state)`; refused: `Cancel(state)`, the ended page; spent: 303 to Microsoft, `Set-Cookie: __Host-dslink=<key>; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=600`.
4. Callback (`CallbackAsync`): panel table, then link table (`HoldsState`), then the agent's. Key = the one `__Host-dslink` pair of one Cookie line. Matching: number page, cookie cleared; else `Cancel(state)`, 403 not-finished. NEVER redeemed here.
5. State route: 404 while Linked or Away, 200 from Matching on.
6. `POST .../phone/match` (binder holder): `Pick`; Matched: `CompleteAsync` once, then `OpenAsync` as today; else `Cancel(state)`, the end, binder cleared. `POST .../phone/cancel`: `End()`, `Cancel(state)`, 303 to the prompt, binder cleared.
7. `Suite:Panel:PhoneCodeFallback`: absent = false; `true`/`false` exactly, else the build refused by KEY. Off: `POST .../phone/code` 404, no body. On: the live link ended, today's device code started for that entry once.
8. The `/p/` routes share ONE global ceiling, 300 per 60 s (Q3); over: 429. No per-source limit (`ServerHost.cs:118` refuses forwarded headers).
9. No link, state, key, code, number, name, location or object id in a log or exception text.
10. README: 5 routes, the setting, the phone paragraph, L1's owed rows `Suite:Devices:<i>:DisplayName`, `:Location`.
11. (AMENDED) After kit B2820 lands (`WaitLife` by `git grep -l`; absent: REFUSE): the printer's link wait ends `PhoneLink.LinkLife` after the link's start, Linked or Away (bounds item 5): view end = the link's `ExpiresAt`; then the state route answers the image, `HubPaths.Phone` draws the ended page (it returns to the start), the state is `Cancel`led; the shared script stops polling and resetting.

## WHO CAN CALL EACH NEW ROUTE WITH VALUES THEY CHOOSE
`/p/{link}`, callback: anyone (the phone); bounded by the 128-bit link, one spend, the 256-bit key of the spending phone, 10 minutes, `prompt=login`, the ceiling. `match`, `cancel`, `code`: the binder holder only; one pick in 2 minutes. Custody (the product owner's 2026-12-05 ruling, encrypted session records stay): no token before a right pick, then today's broker hand-over; nothing new stored.

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly the 7 rows of `<src>/owned_x357.txt` (6 M, 1 A). Any other path (a Panel or Hub file, a lock file, `.github/**`): STOP question.

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2817B_X357_STATUS.md`: `PROGRESS B2817B-X357: PENDING`, within 5 minutes; REFUSE also on: a Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file not S6; `<lane>` exists; `matching-refs/heads/b2817/x357` by GET not 0; dotnet not 10.0.404; an OXPd2 pane S3 does not allow. `cp -n` this kit into `<briefs>`, `cmp`. Each step ends `WORKING:` and a `date` clock (same command).
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -F '__Host-dslink' -- src tests` and `git grep -c -F 'PhoneCodeFallback' -- src tests` print nothing (control: `__Host-dsphone` prints counts). Read the READ LIST. BASE (HEAVY): restore, build, the Server tests whole; Total (0: STOP).
2. **Tests first:** `ST/PhoneLinkRouteCellTests.cs`, cells R01 to R14; every existing phone cell that started a device code at the press moves to the fallback path (setting on, the code tap), never deleted, each listed in STATUS. Build fails only on names the change adds.
3. **The change.** Build `0 Warning(s)`; Server Total = BASE + your new rows, Failed 0.
4. **Mutants:** `<lane>/scratch/mutants_x357.json` (`mutants_c3.py` form, lines 1-40), at least the 13 rows below, its sha256 in STATUS before the run; compile each NEW once; ONE `run`, owner `'B2817B seat X357'`; all MATCH, all undone; DIFFER with only class-247 extras: re-run once; else STOP.
5. **Chain** (`CI=true`, `--locked-mode`, `-p:NuGetAudit=false`): `git add` by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` = S2's rules count + 1 (one file added; PREDICTED).
6. **CHECKS:** OWNED PATHS by program (plant `src/Datasec.Suite.Panel/Hub/HubPaths.cs`: fires); `gitleaks git --staged` clean (planted `ghp_` control finds 1, quarantined); `words.py` on added lines and the message (`--control` prints `CONTROL FIRED: 13 of 13`); bytes outside printable ASCII in staged files 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
7. **Commit, MOVED-MAIN, push, hosted:** ONE commit `-F '<lane>/gate/commit-message-x357.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. Main moved: owned path changed by GET: STOP; else fetch, rebase (conflict: STOP), Steps 3 and 5, `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + your rows> --rules <Step 5> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. Red: STOP.
8. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2817B_X357_HANDOVER.md`, last line `HANDOVER B2817B-X357: next <step> | done <steps>`.
9. **LAST LINE:** `READY B2817B-X357: <sha40>` (`status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## CELLS AND MUTANTS (each mutant reds at least its cell)
R01 press: no Microsoft call; QR of the configured host (another `Host` sent): **mPressCallsMicrosoft**, **mHostFromRequest**. R02 live GET: name, location encoded, authorize origin in `form-action`, no cookie, GETs then POST still spends: **mGetSpends**, **mCspSelfOnly**. R03 unknown, spent, expired, malformed: one byte-equal page: **mEndedVaries**. R04 POST: one Begin, cookie line exact, second POST ended. R05 right key: number page, token calls 0, state 200: **mRedeemAtCallback**. R06 no, wrong, other link's key: 403, cancelled, calls 0: **mNoPhoneKey**. R07 error, no code. R08 right pick: one redeem, session, 303 `/panel/apps`. R09 wrong, invalid, late pick: end, Cancel ran, calls 0, second pick nothing: **mWrongPickRedeems**. R10 match with no or another device's binder: nothing changes: **mMatchWithoutBinder**. R11 setting off 404, on once, bad value refused by key: **mFallbackAlways**. R12 full run: logs and exception texts hold no value of item 9: **mLogsLink**. R13 ceiling: 429 past it, printer routes unaffected: **mNoCeiling**. R14 link wait (rows Linked, Away): 4:59 state 404; 5:00 state 200, ended page with `ReturnLine`, cancelled, a later callback 403; `LinkLife` equals `WaitLife` and the waiting page's text names those minutes: **mLinkWaitOutlives** (the wait follows `AwayLife`).

## READ LIST (about 178 KB with this kit; lines at 09642cbb, L1 and L2 files at their heads)
`<project>/CLAUDE.md`; `<design>` whole; `SV/Oxpd1/PhoneLink.cs` and `SV/Oxpd1/PanelPhoneSignIn.cs` whole; `SV/Oxpd1/PanelSignIn.cs` 1-60, 300-420; `SV/ServerHost.cs` 80-150, 195-215; `SV/Composition/SuiteHostOptions.cs` whole; `src/Datasec.Suite.Identity.Entra/EntraSignIn.cs` 55-200; Hub `PhoneSignInPage.cs` 1-130, 205-300 and `PhoneLinkPage.cs` whole; `SV/Panel/PanelDevices.cs` 1-60; `ST/PanelPhoneSignInCellTests.cs` 1-140, 800-1109; `ST/SignInFakes.cs` 60-125 (the code-grant fake); `SV/README.md` 25-40, 280-320, 600-630.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot through `<lane>/gate/heavy.py`, a new label per job; never move another lane's lock; a restore error but NU1900 is a STOP. Local classes 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch) are RECORDED; any hosted red is a STOP. **Partition** (`d2817/disjoint2817.py`): these 7 paths share none with L2's 8, L1's 2, L3a's 2; control (`Hub/HubPaths.cs` planted) FIRED. Never edit an L2 file (a misfit renderer: STOP question). **Open fact:** design section 5 item (5) leans on a derived refusal cause, refuted tonight for another account (a reads seat has it); this code does not depend on it, the lab window (L4) does. No printer, Azure, deploy, relay or Microsoft call. A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never delete (quarantine); no B-number, seat id or name in the repo; STATUS built whole, then `os.replace`d. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 ended page status: (a) 404 always. Q2 Away on the state route: (a) 404. Q3 ceiling: (a) 300 per 60 s. Q4 cancel: (a) 303 to the prompt.

AMENDED 2026-12-08 19:28:08 AEDT (B2820 drafter; the product owner's 19:10:56 rule, a 5-minute QR screen time-out): item 11, cell R14, mutant mLinkWaitOutlives; Step 2 R01 to R14; Step 4 at least 13 rows. Unstamped.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (the main after L1, L2 and L3a; hosted total and rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X357 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2817B_SEAT-X357_oxpd2-phone-link-routes.md'"`

READ-WHOLE-BY-TUESDAY: ____
