# B2891 drafter report: kit X398 (B2891A), phone link routes (B2881 S2 + S3)

Drafter B2891 for Tuesday s509, 2026-12-09, Datasec / OXPd_2 only. Two files written: the kit `2026-12-09_B2891A_SEAT-X398_oxpd2-phone-link-routes.md` (13221 B, 76 lines, 0 non-ASCII bytes by python, last line `READ-WHOLE-BY-TUESDAY: ____`, Stamp slots `____`; measured 12:27:35) and this report. Nothing was compiled, run, pushed, stamped or launched; no project folder written; no git write verb; nobody messaged.
Code read ONLY by `gh api repos/datasecau/OXPd_2/contents/<path>?ref=586ff2953b9738671fd8f7eb37f8eec6aabf734c` (project GH_CONFIG_DIR) into `/private/tmp/claude-501/s/352786947534/scratchpad/b2891/tree/` (124 files: every `.cs`/`.md` of SV and ST, HB, Identity.Entra top level, PanelFrame.cs, two csproj; tree GET truncated false, 1172 blobs; 12:17:10-12:18:03). Main = 586ff295 by `commits/main` at 12:17:10.

## 1. S2 alone or S2 + S3: S2 + S3, one commit (DERIVED)
- S2 alone leaves the phone, back from Microsoft, on the agent's bare 400 (`SV/Oxpd1/SignInRoutes.cs:228-232`), and its phone key cookie is written but never read: no S2 cell could show the key works. S3 adds one seam (`FindAway`), ~25 product lines in `PhoneLinkRoutes.cs` and one `if` in `PanelSignIn.cs:335-341`, and lets one cell (PL07) prove the phone side end to end.
- S3 redeems nothing, so it is correct without S5(a): the 12 vs 10 min conflict bites at S4's `CompleteAsync` (`EntraSignIn.cs:157`) and at `Begin`'s sweep (`:79`). S5(a) is FOR RECORDS to S4, not a Question here.
- PREDICTED size: PhoneLinkRoutes.cs ~180 lines, PanelPhoneSignIn.cs +~70, PanelSignIn.cs +~8, ServerHost.cs +~3, README +~25, cells ~450. Same order as X395.

## 2. Findings that shaped the kit (MEASURED at 586ff295 unless marked)
- F1 **Link in request paths: already mitigated by the host.** `SV/ServerHost.cs:79-80` set `Microsoft.AspNetCore.Hosting.Diagnostics` None and the route matcher Warning; `SV/README.md:820-833` (cells S16, P17, S23): the callback's query and the scan receiver's path secret reach no log under the host's config; a provider-scoped rule re-opens them. B2885 F13 / X395's FOR RECORDS called this UNMEASURED; it is measured for the same class of value. Mitigation proposed: PL10 (link, key, state, code in no captured line at Trace) + a README Limits line (Q5 default a).
- F2 **Entra pending room (new, security).** Every phone spend calls `EntraSignIn.Begin`, which shares `MaxPending` 64 (`EntraOptions.cs:97`) with the agent's flow (64 contexts, `SV/Oxpd1/SignInFlow.cs:57-59,66`) and the panel's 32 (`PanelSignIn.cs:40-42`, "half ... so the agent's own sign-in has room"; README `:815-817`). X395 ends a replaced link but cancels nothing at Entra (X395 kit Rules 1, 3). DERIVED: a holder of one stolen panel key can start 6 per 60 s (`PanelPhoneSignIn.cs:481`, `SignInRoutes.cs:48,51`), read each QR, spend each link: up to 60 pending states in 10 min, so every sign-in on the host meets `TooManyPending`. Kit: Rule 2 cancels at every end (PL06, mutant mNoCancel); Rule 3 `MaxSpent` 16 keeps panel + phone at 48 of 64 (PL05). Both are Q3 with default (a).
- F3 `FindLink` returns ended links (B2885 F12 / X395 FOR RECORDS): closed by `FindLive` (Rule 4, B1, PL02, mEndedShown).
- F4 `PhoneNumberView` throws outside 10-99 (`HB/PhoneLinkPage.cs:51-52`) and `PhoneLink.Number` is 0 unless Matching (`PhoneLink.cs:136-146`): Rule 7 reads the number once and draws Not finished when it is below 10 (avoids a 500 on the Tick race).
- F5 `SignInStart`'s constructor is internal to Identity.Entra and the Server tests have no InternalsVisibleTo there (`Identity.Entra.csproj:8` names only its own tests): so `Spend` takes a `Func<SignInStart>` and every cell runs through the host's real `EntraSignIn`; cancellation is observed by `EntraSignIn.Cancel(state)` returning false (`EntraSignIn.cs:122-129`).
- F6 `Dispose` excluded from Rule 2: resolving `EntraSignIn` from a disposing provider would throw (DERIVED, general knowledge of the container).
- F7 Referrer: the POST 302 leaves from the `/p/<link>` page; the default browser policy sends only the origin cross-site (general knowledge, UNMEASURED); Rule 7 sets `no-referrer` anyway.
- F8 Remote phishing: a forwarded link can be spent by a person not at the printer; the page warns (`HB/HubStrings.cs:271`), and the printer's pick is 1 of 3 (`PhoneLink.cs:61`): FOR RECORDS to S4, not this kit's behaviour.
- F9 The callback dispatch method group (`SV/ServerHost.cs:205`) takes its services by inference; `PanelPhoneSignIn` is a registered singleton (`:107`), so adding a parameter needs no map change (DERIVED; the build proves it).

## 3. Mutants (frozen anchors, Rule 9; red sets DERIVED from the census text)
| Mutant | OLD -> NEW | Red | Why the others stay green |
|---|---|---|---|
| mEndedShown | `found?.IsLive != true` -> `found is null` | PL02 | POST on a spent link still fails `TrySpend` (Ended, 404); replaced links are not held |
| mSpentBound | `>= MaxSpent` -> `> MaxSpent` | PL05 | only PL05 reaches 16 spent |
| mNoCancel | `_cancel?.Invoke(spentState);` -> `_ = spentState;` | PL06 | not-finished cancels by A2, the race by `begun.State` |
| mSpendNoKey | `PhoneKeyCookie + "=" + phoneKey + PhoneKeyAttributes` -> `PhoneKeyCookie + "=" + PhoneKeyAttributes` | PL03 PL07 PL08 PL09 PL10 | PL05, PL06 read only the 302 and its state |
| mNotFinishedKept | `signIn.Cancel(state);` -> `_ = state;` | PL08 | PL07 is Matching (no cancel) |
| mPhoneBranchOff | `phone.FindAway(state, out string? device)` -> `phone.FindAway(state + "x", out string? device)` | PL07 PL08 PL09 PL10 | PL01-PL06 never call back |
Compile, DERIVED: each NEW keeps types and names in scope; no `if (false)` (CS0162 would be an error under warnings-as-errors). UNMEASURED: run time of 6 whole Server runs.

## 4. Numbers (PREDICTED)
- Cases: PL01 1, PL02 8, PL03 1, PL04 2, PL05 1, PL06 1, PL07 1, PL08 7, PL09 3, PL10 1 = **+26**.
- Hosted total: 586ff295 measured 5950 (X396 STATUS line 60); X395 -3 (its kit) -> 5947; + 26 -> **5973**; if X397 (+8, its kit) lands first -> **5981**.
- Rules: 1172 files at 586ff295 (X396 STATUS line 45; tree GET 1172 blobs); `repo_rules.py` counts tracked files (`build/repo_rules.py:1`, `:467`); + 2 new files -> **1174** + whatever X397 adds.

## 5. Sidecar lines (FOUND / TESTED / NOT TESTED / HOW)
- FOUND: every WHY, RULES and SECURITY line source cited in the kit, read by `cat -n`/`sed -n`/`/usr/bin/grep -n` over the scratch tree at 586ff295 (above). Live probes by GET 12:20:39: `matching-refs/heads/b2883a` 0, `heads/b2891a` 0, control `heads/b2836` 4; no open PR; no `x398` name in `<briefs>` (ls; control: `x396`, `x397` names listed); no `.tools/b2891a-x398` (ls of `.tools`: b2872..b2886a only); X395 not launched (no X395 STATUS, no lane).
- TESTED: nothing executed (no build, test, HTTP to a host). Kit checks by `/usr/bin/grep -c -F` on the kit: each anchor text present; ASCII 0; size 13221 B.
- NOT TESTED: every red set, the +26, PhoneRig's shape after X395 (the kit STOPs if it is gone), HTTP/2 cookie line merging, browser Lax cookie on Microsoft's redirect back (same reliance as `PanelSignIn.cs:208`), Referer behaviour, the relay Mac's own logging of paths.
- HOW: `gh api` contents GETs (rc 0, 0 failures of 124 + 3); `shasum -a 256` of `<src>` at 12:25:23: clone.py 6dc83945..., heavy.py df9add82..., hosted3.py 969fe376..., mutants_c3.py 08e43be7..., words.py 1863886b... (= B2887 section 5); `mutants_c3.py` read whole (label rule `:37-38`, MATCH `:140`).

## 6. Open Questions (defaults in the kit)
Q1 INT-2 (a); Q2 statuses (a); Q3 Entra room (a) cancel at every end + MaxSpent 16; Q4 no new request bound (a); Q5 PL10 + README line (a); Q6 mutant compile error STOP (a). Q3 is the one with new state-machine behaviour: Tuesday's ruling.

## 7. Proposed Stamp values
- (S1) Tuesday s509, `<date>`; kit read whole; who decided as WHY line 1; X395 must be READY and merged first.
- (S2) BASE = main holding X395's merge; X395 READY sha; total 5973 (or 5981 after X397); rules 1174 (+ X397's new files).
- (S3) as X395's S3. (S4) Q1-Q6 a. (S5) claude-opus-5-5, level opus (C3). (S6) the five values above, re-taken at the stamp. (S7) start at launch; push within 90 min; READY within 120; stop at 165.

## 8. Launch line (after the stamp, queued; form of B2887 section 6)
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X398 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2891A_SEAT-X398_oxpd2-phone-link-routes.md'"`

## 9. Deviations and limits
- D1 Size 13221 B, over the 6-10 KB aim (X395's kit 13846 B). The growth is the six frozen anchors, mutant texts and the required SECURITY section; Steps 1 and 4-9 point at X395's kit copy in `<briefs>` instead of repeating it.
- D2 Seat id X398 and letter B2891A chosen by the drafter (no `x398` in `<briefs>`); a different id is a stamp edit.
- D3 PanelPhoneSignIn.cs line numbers are at 586ff295 and will move under X395: the kit tells the seat to re-print by `grep -n`.
- D4 Clocks: `date` ran in its own commands beside the reads (12:17:10, 12:18:03, 12:20:39, 12:25:23, 12:27:35), not inside every read.

DRAFTER B2891: DONE
