STARTABLE: YES (after the Stamp: S1 to S7 and READ-WHOLE are the only blanks; `stamp_check.py` rc 0, 33 of 33 claims measured)

# B2951 drafter report (Tuesday s522, Thu 2026-12-10, drafting 05:31 to 05:36 AEDT)

Marks: MEASURED (run here), RELAYED (from a seat record, cited), DERIVED, PREDICTED, UNMEASURED.

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2951A_SEAT-X413_oxpd-passkey-test-window.md`, **9851 bytes**, 59 lines, sha256 48657a1b8b50... (MEASURED). Sidecar `.measured` beside it, 33 lines, `stamp_check.py <kit>` rc 0 (launch mode; read list 26459 B). Underscore slots: 8 lines (S1 to S7, S4 holds START and END, plus READ-WHOLE).
- Seat X413, pane `Datasec/OXPd2-X413`, lane `.tools/b2951a-x413`. **Free (MEASURED 05:32-05:33):** no X413/B2951 file in the briefs folder or OXPd Briefs; lane absent; history.md, BACKLOG.md, CLARIFICATIONS.md hold X413 0 and B2951 0 (control OXPd 211/832/506). No azbridge runs (pgrep rc 1, control zsh rc 0); nothing listens on 443 (lsof rc 1). Panes: `%0 tuesday`, `%1519`, `%1520` unnamed.
- Main by GET (05:32): `da93e8ed1006a14add7dde3c42b2ad1ced307a2c`, PR 281 (MEASURED) = the image the lab server runs since 21:40 AEDT 2026-12-09 (RELAYED X408 READY).
- Recipe: X351's, unchanged (`-L` only, GUARD, background UP, pid, 60 s check, DOWN, keychain quarantine, `watch_x315.py`, 3-minute reads, Tuesday's ANSWER-1 file). Added: a WAIT FOR START step, a per-read `lsof` of the forwarder's established peers (to tell the phone from the printer), a final 443 check, `CLOSE` as a last-line word, the number-page READY line.

## THE FINDING THAT CHANGES B2939 SECTION 4
B2939's step sheet has the agent seeing "entry POST 303", "`GET /p/...` 200", "POST 302", "callback 200". **No agent can see those lines** (MEASURED in the X408 lane clone at da93e8ed):
- `src/Datasec.Suite.Server/ServerHost.cs:78`: `Microsoft.AspNetCore.Hosting.Diagnostics` set to `LogLevel.None`, so no request lines are written (deliberate: the callback query holds a code and a state).
- `src/Datasec.Suite.Server/Oxpd1/PhoneLinkRoutes.cs:40`: "No link, phone key, state or code reaches a page, a log line ...".
- `ILogger` count 0 in `PhoneLinkRoutes.cs`, `PanelPhoneSignIn.cs`, `PanelSignIn.cs` (control `internal` 10/36/27).
- TLS ends on the server; azbridge on this Mac relays bytes and its log names only the local endpoint (X351 log, MEASURED), not the peer or the path.
So the seat records connection counts and clocks (`L conn`, `printer sockets`, other peers by `lsof`), and the pass is Kam's screen. That is why the kit has **no Azure read** (Q-2 default (a)): a container log read would show nothing for these hops (DERIVED). If Tuesday wants one anyway, it needs a new read script under the agent login, which this kit does not carry.

## WHY X351 ENDED NO SHOW (RELAYED X351 STATUS + ANSWER-1)
Not a fault. The path opened 14:15:51, health from this Mac `http 200 | verify 0 | remote 192.168.20.220:443`, body `ok`. Tuesday posted the phone steps 14:16:34; the board then held no phone result from Kam (his 14:25 message was a decision on sign-in options). ANSWER-1 ended `NO SHOW`; the watcher counted `END conn 0`. DOWN at 14:45 was clean (kill -INT, ps rc 1, 443 closed, 1 keychain quarantined). So phone reach (lab Wi-Fi, mobile data) is still **UNMEASURED**; the PREDICTION stays: lab Wi-Fi works with a certificate warning only if the Wi-Fi routes to 192.168.20.0/24; mobile data fails (the name points to the private address 192.168.20.220, MEASURED by `dig` 05:32 from 1.1.1.1 and the Mac's resolver).

## KAM'S STEP TEXT FOR THE BOARD (copy-ready, one step per block)

Before you start: the test account needs a passkey. On any browser, sign in as oxpd.test2@kamildatasecrd.onmicrosoft.com at https://mysignins.microsoft.com/security-info and check that a passkey is listed (to add one: Add sign-in method, then Passkey; Microsoft asks for a fresh approval first). If Passkey is not offered at all, the tenant does not allow it yet: stop and tell Tuesday. Then wait for Tuesday's "path open" message.

On your phone, join the lab Wi-Fi (the network the printer is on) and turn mobile data OFF. Mobile data will not work: the test server has a lab-only address. Whether the lab Wi-Fi reaches it has never been tried; this is the first try.

On the printer, press the phone sign-in button on the home screen. You should see a screen with a QR code and the printer's name. You have 5 minutes from here to scan it.

On your phone, scan the QR code with the camera and open the link. If Safari says "This Connection Is Not Private", tap Show Details, then "visit this website" (it is the lab server's own certificate). You should see a page with the printer's name, a warning and a "Sign in with Microsoft" button. If Safari cannot open the page at all, tell Tuesday "no page" and stop: that is the Wi-Fi question, not the passkey.

Tap "Sign in with Microsoft". You should see Microsoft's sign-in page.

Choose "Sign-in options", then "Sign in with a passkey" (or type the test account's name, then choose to use your passkey). Approve with Face ID. Do not use the password. If Microsoft asks "Stay signed in?", either answer is fine.

You should now see a page with a two-digit number to tap on the printer. This page is the pass: the passkey sign-in worked. Tell Tuesday "number". If you see a "not finished" page or a Microsoft error instead, tell Tuesday the exact words and any AADSTS code.

Look at the printer: it leaves the QR screen and shows that the sign-in did not finish. This is expected today: picking the number on the printer is not built yet. Do not retry.

Optional, for your own proof: in the Entra admin centre, Sign-in logs, open the row for "OXPd Test Server" at that minute; under Authentication Details the method should read Passkey.

Say "done". Tuesday closes the lab path.

Honest limits for the sheet: lab Wi-Fi reach, Safari keeping the sign-in cookie after a tapped-through warning, and the printer's phone button on the new server are all UNMEASURED (X351 NO SHOW; B2939 section 2; X408 FOR TUESDAY T4, printer step not run). If the phone ends on "not finished" after Microsoft, the retry is Q-1 (b): install the lab's private root on the phone (from `<project>/.tools/ca-ceremony-20261201/public/root.crt`, sent by AirDrop, then Settings, General, About, Certificate Trust Settings, full trust on). That is Kam's choice and is unmeasured too.

## Where the step text differs from B2939 section 4
- Server is main da93e8ed (X408 READY), not 3ab03792; PRs 280/281 add no phone hop (DERIVED from their titles in X408 STATUS).
- Step 0 names the passkey on the test account at mysignins and what to do if Passkey is not offered (the tenant policy is UNMEASURED, B2939 3A item 3).
- Every "Agent:" line dropped: those lines are not observable (finding above). The window and its close are Tuesday's words only.
- The 5-minute link life (RELAYED B2939, `PhoneLink.cs:70`; MEASURED at da93e8ed `LinkLife = TimeSpan.FromMinutes(5)`) is stated at the QR step.

## Questions (defaults in the kit)
- Q-1 certificate: (a) tap through; (b) root on the phone. Default (a), (b) as the retry.
- Q-2 Azure reads: (a) none; (b) one container log read after CLOSE. Default (a).
- Q-3 close on his word: (a) at `DONE` or `CLOSE`; (b) hold to END. Default (a).
- Stamp defaults: START 09:00, END 10:00 AEDT Thu 10 Dec; latest launch = START; hard stop = END + 15 min (10:15).

## Tool hashes (shasum -a 256, 05:32:23; all equal X351's S2)
- watch_x315.py `8a3a1346cf15fb6291a663e2f3e11ef31fc6e590f02c8530a2dddc01f7f1964a` (selftest 05:34:38 rc 0, `SELFTEST: PASS`, TMPDIR in the drafter's scratchpad)
- azbridge `be57da394470e3a0038bdadd15fe4fa5220a8bd6084797e9f1cc749b74cde6cb`
- root.crt `650c9e060a5d6d9e8d985531c598ae39bd537ae170c150bff88da13ca43b177c`

## Launch line (X351's form)
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X413 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2951A_SEAT-X413_oxpd-passkey-test-window.md'"`

## Never run / outside the fences (disclosure)
- Never run: azbridge, curl or any HTTP to the server or relay, az, Graph, the printer, any passkey or tenant page.
- Ran: `gh api -X GET commits/main` with OXPd_2's own `GH_CONFIG_DIR`; `dig` for the one name to 1.1.1.1 and 192.168.20.1; `ifconfig`, `pgrep`, `lsof` (one per-pid `lsof` on a local system process to prove the flag form), `tmux list-panes`; reads of the X408 lane clone (da93e8ed) and the X351 lane logs; `watch_x315.py --selftest` in my scratchpad (`/private/tmp/claude-501/s/220645426969/scratchpad/b2951/`, left there with the fill helper).
- `ls -la` of the PEM path showed its mode and size only (stat, not opened). No other file under `3_Access_Keys/` or `4_Credentials/` was touched; one harness tool result was saved under this seat's `4_Credentials/.claude/.../tool-results/` and was not opened.
- Wrote nothing in the OXPd project.

DRAFTER B2951: DONE
