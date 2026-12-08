From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X395 (kit B2883A): the printer's phone entry makes a one-time link (`PhoneLink`), the QR shows that link, and device code leaves the button's path (B2881 S1 + S6). Tests first.** One commit, gate **G1**, model `claude-opus-5-5` (row C3, `fleet/specs/model-routing.md:93`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **No edit is frozen; the drafter compiled and ran nothing.**

## WHY (MEASURED at main e1fca7a8; `SV` = `src/Datasec.Suite.Server`, `ST` = `tests/Datasec.Suite.Server.Tests`, `HB` = `src/Datasec.Suite.Panel/Hub`)
- Card `datasec-oxpd-security-defaults-530035-1208` = b (the product owner): defaults stay on; the phone signs in by authorization code from OUR link.
- `SV/Oxpd1/PanelPhoneSignIn.cs:90-91` starts device code at the entry; `:96` its view; `:118` its background wait; `:35` Lifetime from `DeviceCodeUserSignIn.MaxWait`; `:164-170`, `:547` the QR of Microsoft's address. Factory `SV/ServerHost.cs:107`, using `:8`.
- Built, unserved: `SV/Oxpd1/PhoneLink.cs` (Create `:163`, Find `:173`, TrySpend `:198`, TryHold `:239`; lives `:70`, `:73`, `:76`); `HB/PhoneSignInPage.cs:247` RenderLinkWaiting, `:295` LinkQrAllowed, `:313` LinkQrPng.

## INT-1 (intermediate state the gate is asked to accept, Q1)
Alone, S1+S6 is not coherent: the QR's `https://<HostName>/p/<link>` is 404 until S2, and nothing completes until S4; the path replaced is already refused live (530035). **Main after this commit shows a QR to a 404; the lab server is NOT redeployed from any main between this commit and S4's.** INT-1 goes in the commit body and FOR RECORDS.

## RULES (CLOSED; else a STOP question)
1. **Entry.** `PanelPhoneSignIn(TimeProvider time)`, no factory. A start makes `PhoneLink.Create(time)` and holds it with device, profile, binder and the start's UTC time: no Microsoft call, no background task, no linked source. MaxHeld, one per device, the resume and the start window as today. A replaced, dropped or disposed entry's link is `End()`ed. `Lifetime` = LinkLife + AwayLife + MatchLife + 5 min (22 min).
2. **Host name** read as `SV/Panel/PanelRoutes.cs:384` reads it; null at a start: 503 TryLater, nothing held.
3. **Page.** Linked or Away: `RenderLinkWaiting(new PhoneLinkWaitView(end, codeFallback: false), profile, now)`, `end` = `link.ExpiresAt` while Linked, start + LinkLife + AwayLife while Away. Declined, Expired, Mismatch: their `RenderEnded`. Refused, Matching, Matched: link `End()`ed, Refused drawn (fail closed until S4). Every end clears the binder and drops the entry.
4. **QR:** `LinkQrPng(new Uri("https://" + host + PhoneLinkPage.PathPrefix + link), host)` while Linked or Away, else 404 no body. **State:** 404 while Linked or Away, else the fixed image.
5. **Seams** (internal, fixed time over every entry): `LinkOf(string? binder)` (text while Linked or Away, else null); `FindLink(string? link)` via `PhoneLink.Find` (S2 needs it). Link text reaches no page, header, log line or exception text.
6. **No device code:** `/usr/bin/grep -c -i devicecode` on `SV/Oxpd1/PanelPhoneSignIn.cs` and on `SV/ServerHost.cs`: 0 each (positive control: the same grep on BASE's `SV/README.md`). `OpenAsync` stays, uncalled, for S4 (a build warning on it: STOP question).
7. **Binder cookie** Max-Age 1320, the Lifetime (Q2).
8. **`SV/README.md`** `:33-37` and `:287-317` only, to the link path; the script sentence points to `HB/README.md` with no count (X396 may change the script). **CLARIFICATIONS.md: this seat adds NOTHING.**

## CENSUS (checklist rule 6: `ST/PanelPhoneSignInCellTests.cs`, 26 cells at BASE; PREDICTED, re-verdicted in STATUS)
KEEP: C02 C03 C13 PD04. AMEND (Microsoft starts pinned 0; code/address pins become QR image and script): C01 (and Max-Age), C04, C09, C12, C14, C17 (and `AssertWaitingAsync`; `SourcesAsync` goes), C20, C21, C22, PD01, PD02, PD03. REWRITE on the link, same id: C06 (rows declined, refused, expired-link, expired-away, by `FindLink`/`TrySpend`/`TryHold`), C07 (rows link, no-binder), C08 (resume keeps the link), C10 (no link text in a log, header or body), C11 (a replaced link is not live), C15 (spent: state 404, page waits), C16 (declined end). REMOVE, each with its reason (device code only; S4 owes a successor): C05, C18, C19.
**New:** C23 a proven start sends nothing to Microsoft (`Entra.Starts`, `Entra.Polls` 0) and holds one Linked link. C24 the QR PNG equals `LinkQrPng` of `https://<HostName>/p/<LinkOf>`, `LinkQrAllowed` true. C25 a link spent at 4:00 still draws the script and no `http-equiv` at 5:15, and the Expired end at spend + 10:00. C26 a link brought to Matching draws Refused and is no longer live.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2883a-x395`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2883a/x395-phone-entry-link-not-device-code`, push only it. Never `cd`.
**OWNED PATHS:** `git diff --name-status --no-renames <BASE>` = exactly `SV/Oxpd1/PanelPhoneSignIn.cs`, `SV/ServerHost.cs`, `SV/README.md`, `ST/PanelPhoneSignInCellTests.cs`, each `M` (`<lane>/gate/owned_x395.txt`). **X396 (kit B2883B) owns `HB/` and `tests/Datasec.Suite.Panel.Hub.Tests/` at the same time; the sets are disjoint. An edit there or to `SV/Oxpd1/PhoneLink.cs`: STOP at once.**

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2883a` by GET not 0 (control `heads/b2836`: 4 at drafting); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; a pane S3 does not allow; an `x395` name in `<briefs>` (your STATUS and kit copy aside).

## THE WORK
0. FIRST line of `<briefs>/2026-12-09_B2883A_X395_STATUS.md`: `PROGRESS B2883A-X395: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in the same command).
1. **Setup.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`; tools; owned list; `commit-message-x395.txt` (subject `Phone sign-in: the printer's entry makes a one-time link and shows it as the QR; device code leaves the button's path`; body: cells, INT-1), sha256 in STATUS; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK by GET: an open PR or another branch on an owned path: STOP; `git grep -n -w 'FindLink' -- SV ST` empty (control `git grep -l -w 'TrySpend' -- SV ST`: two files; `LinkOf` is no test, a private helper of `ST/CellWatch.cs` has that name). Re-print each WHY line by `grep -n`. BASE (HEAVY): locked restore, build, `ST` whole; Total (0: STOP).
2. **Tests first** (CENSUS, C23-C26; product untouched): the build fails only on `LinkOf`, `FindLink` and the one-argument constructor (print each error): the RED. Any other error: STOP.
3. **Rules 1-8.** Build `0 Warning(s)`; `ST` whole Failed 0; Total with its arithmetic from Step 1.
4. **Mutants** (`<lane>/scratch/mutants_x395.json`, sha256 in STATUS first; suite `server`, cells every label of the class; OLD from your tree, once each; NEW compiled once, an error a STOP question). **mDeviceCodeStart**: before the link, `_ = await new Datasec.Suite.Identity.Entra.DeviceCode.DeviceCodeUserSignIn(<HttpClient>, <EntraOptions>, <TimeProvider>, null).StartAsync(context.RequestAborted);` (services from the request), red C23 C01. **mQrOtherLink**: the QR from `PhoneLink.Create(time).Link`, red C24 C07. **mAwayAtLinkLife**: Away's `end` = `link.ExpiresAt`, red C25. **mReplacedLive**: replace without `End()`, red C11. Reds PREDICTED. ONE `run`, owner `'B2883A seat X395'`: 4 of 4 MATCH, undone equal; a DIFFER: STOP question.
5. **Chain** (`CI=true`, `-p:NuGetAudit=false` on every restore/build/publish; restore `--locked-mode`): `git add` the 4 by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` = S2's rules count.
6. **CHECKS:** OWNED PATHS by program (plant `SV/Oxpd1/PhoneLink.cs`: fires; quarantine); Rule 6 counts; `gitleaks git --staged` clean (planted `ghp_` finds 1); `words.py` on added lines and message (`--control`: `CONTROL FIRED: 13 of 13`); non-ASCII bytes ADDED 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
7. **Commit, push, hosted.** ONE commit `-F` the message file, configured identity only (no `git -c user.*`, no `GIT_*` identity); print `git log --format='%h %ae | %ce' -1`. GET main; moved with an owned path changed: STOP; else rebase (conflict: abort, STOP), Steps 3 and 5, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + ST Total change> --rules <Step 5's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. Red: STOP, never re-run.
8. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-09_B2883A_X395_HANDOVER.md`, last line `HANDOVER B2883A-X395: next <step> | done <steps>`.
9. STATUS: per step, PRIOR WORK, READ LIST, CENSUS, SECURITY, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (INT-1; follow-ups S2-S4, S5(a), `HB/README.md:39`, `:51` "not served yet"). **LAST LINE:** `READY B2883A-X395: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## SECURITY (stamp rule 8; into STATUS with what the cells proved)
**Create:** only the HTTPS phone entry for a held device with its proven panel key; 6 per device per window, 32 held, one per device (a new one ends the old). **Read:** only as the QR PNG, to the holder of that entry's binder cookie (host-only, Secure, HttpOnly, Lax); never as text, header, log or exception text; anyone seeing the screen can scan it (by design; after S2 the phone key and the number match guard it). **Reuse:** spent once by `TrySpend` (S2); no route here reads or spends a link by text. **Life:** Linked 5 min, Away 10, Match 2, entry 22, cookie 1320 s; in memory; fixed-time compares.

## READ LIST, HEAVY, HOLDS
At BASE: `<project>/CLAUDE.md`; `SV/Oxpd1/PanelPhoneSignIn.cs`, `SV/Oxpd1/PhoneLink.cs`, `ST/PanelPhoneSignInCellTests.cs` whole; `HB/PhoneSignInPage.cs` 50-66, 239-328; `HB/PhoneLinkPage.cs` 60-100; `SV/ServerHost.cs` 100-110, 200-215; `SV/README.md` 30-40, 285-318; `<src>/mutants_c3.py` 1-40.
ONE OXPd slot via `<lane>/gate/heavy.py`. RECORDED, never a STOP: 247 (a Server cell at its 120 s bound), 204 (a lone red of `ContextTests.N08`/`.N14`, `ScanTests.S08`/`.S11`, `WriteTests.W05`, `Oxpd1WriteTests.V04`); a hosted red is a STOP. PR 269 may land (Identity.Entra only). No printer, Azure, deploy, relay or message to a human; never delete (quarantine); no B-number or seat id in the repo; STATUS via temp file and `os.replace`. **No history.md entry.**

## Questions with defaults
Q1 INT-1: (a) accept, with the deploy hold; (b) STOP, widen to S1-S4 in one kit. Q2 cookie: (a) 1320 s; (b) 900 s (a late spend loses its printer). Q3 the QR while Away: (a) drawn; (b) 404. Q4 a mutant compile error: (a) STOP question.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
