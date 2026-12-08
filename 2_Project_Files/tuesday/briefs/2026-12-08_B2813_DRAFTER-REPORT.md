STARTABLE: YES (one condition: Q-1 is ruled before Tuesday writes GO, because step 4 needs the test user's password and authenticator code in the product owner's hands)

# DRAFTER REPORT B2813 (seat X353, the M577 phone sign-in re-test), drafted 18:05-18:11 AEDT 2026-12-08

## BLUF
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2813_SEAT-X353_oxpd2-m577-phone-signin-retest.md`, 10226 bytes (wc -c), sha256 cd34ada43e5a... at drafting. Sidecar `.measured` beside it: `stamp_check.py` 9 claims, 9 measured, rc=0 (plus 13 EXTRA lines). It has 7 Stamp slots and the READ-WHOLE line left as four underscores (8 runs, counted by grep). Cockpit name `Datasec/OXPd2-X353` is free: 0 files matching x353 in OXPd's Briefs; 0 X353 panes. The one live OXPd2 pane at 18:10 is `%1878 Datasec/OXPd2-X352`, a build seat (kit B2811). Its kit matches M577, button or azbridge 0 times.

**A new tool was needed.** X332's `probe_x332.py` FAILS at P2 on the server as it is now, because it requires `refresh 5 s x1` (line 134: `refresh != 1`). PR 239 removed that refresh. The new tool is `probe_x353.py` in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2813/seat-tools/`, sha256 267290bd0eb867f5a6d5220d8094d781d9fdd12d1073f87d42630434969e9c00. Its selftest prints `SELFTEST: 36 of 36 PASS` (rc 0), and 7 of 8 mutants were killed. `m577_x332.py` was copied there unchanged: sha 0f0a6f6a..., `SELFTEST: 58 of 58 PASS`.

## What changed from X332's kit (B2758B)
- **Server.** `datasec-suite-server:a6245b774fd7`. X349's last line is `READY B2807-X349: datasec-suite-server:a6245b774fd7 | health ok | state route 200 png 67 | ...` (grep: 1). I found no deploy after it. In OXPd's Briefs, the X350 and X352 STATUS files are builds and X351's is a phone-reach window. All three count 0 of `az vm|restart|up-img|docker build|SUITE_SERVER_IMAGE`. The server itself was not read, because drafters send no HTTP to hosts. The seat's dry run is the check: P4 must match the landed script byte for byte, and N2 must return 67 bytes.
- **Main has moved.** It is now 09642cbb (PR 240, the Universal Print store, merged 04:14:55Z, read by gh GET). The test server does not carry it, and this test does not need it. Both points are stated in the kit.
- **What the dry run now expects** (read from the landed code at a6245b77):
  - The waiting page holds no `http-equiv`. `PhoneSignInPage.cs:113-116` adds the refresh meta only at or after the code's end.
  - It holds exactly one `<script src="/panel/hub/phone.js">`, which replaces the frame's `/panel/assets/panel.js`.
  - The script is 563 bytes. My Python copy matches the C# literals at lines 66-87, joined by a program (control fired).
  - `/panel/hub/phone/state` answers 404 with an empty body while the entry waits (`PanelPhoneSignIn.cs:545-563`). Otherwise it answers 200 image/png with 67 bytes; I decoded the base64 at line 399 to check that size.
  - The new probe steps are P6 (the state with the cookie: 404, empty) and N2 (the state with no cookie: 200, png, 67 bytes).
- **Window start.** The window starts on `GO <HH:MM>` in `<B>/2026-12-08_B2813_X353_ANSWER-0.md` (`CANCEL` stops it). The seat checks every 3 minutes. The path opens at the GO time minus 5 minutes, and the window ends at WEND = GO + 45 minutes. S6 holds the latest GO time and the hard stop.
- **Step sheet.** Step 3 is now the typed address and step 4 the lab test user. The flicker question was added, and the READY line and the hand-back line are new.
- **Kept from X332's kit.** The relay recipe, GUARD, DOWN, keychain quarantine, the CLOSE rules, the `ANSWER-2` form (plus a `FLICKER` line) and the `NEEDS KAM: PATH OPEN X353` literal.
- **READY line.** `READY B2813-X353: steps reported <n> of 5 | flicker <yes|no|unknown> | apps list <reached|not reached> | forwarders stopped, 443 closed`. Line 56 of `status_watch.sh` ends the watch on this line; the pattern is quoted below.
  `      VERDICT:*|STOPPED:*|...|"READY B"[0-9]*|"DEPLOYED B"[0-9]*|"PARTIAL B"[0-9]*|"HANDOVER B"[0-9]*|"RECORDS DRY RUN ONLY:"*)`

## Where the test user's sign-in name comes from (the name itself is not repeated here)
- **OXPd's tracked records do not hold it.** I counted the user id `c1033aec`, "OXPd Test User" and the domain token over `CLARIFICATIONS.md`, `BACKLOG.md` and `history.md`: 0 each. A positive control fired on all three files. In the Briefs, the domain token appears in 0 files.
- **Where it is recorded:**
  - Tuesday's own record `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s334/d2164/REPORT.md`, line 15. That row reads: Test user `<address>`, "OXPd Test User", id c1033aec-8829-44bd-980b-3affb6619280.
  - OXPd's credentials file, as `OXPD_TEST_USER_UPN` (RELAYED B2279 X130 STATUS line 7; not opened).
- B2279's X130 STATUS also records the account's second factor: a software TOTP whose seed (`OXPD_TEST_USER_TOTP_SEED`) and password exist only in that credentials file. The product owner's phone authenticator holds that seed only if he added it himself. Hence Q-1.
- Business Premium is RELAYED from the B2279 kit, line 35.

## Copy-ready step sheet (one step per block)

1. At the M577's home screen, press **Datasec phone** (the second button). Do not press Datasec.

2. The printer shows "Sign in with your phone": an address, a QR code and a short code. Does the printer screen still flicker while it waits?

3. On your phone, open Safari and type `microsoft.com/devicelogin`. Do not scan the QR this time.

4. Type the short code from the printer screen, then sign in with the **lab test user** (the test tenant's account with Business Premium), not your own account.

5. Watch the printer. It should move on to the apps list by itself within a few seconds; if it does not, press Continue. Tell Tuesday the time and what you saw at each step.

## Decisions (D)
- D1: P2 counts `http-equiv` case-blind, in any form. The plain landed form is `<meta http-equiv="refresh" content="5">`.
- D2: The window opens at GO minus 5 minutes, not X332's minus 12. The product owner is already at the printer when he says he is ready.
- D3: The step sheet's own name for the account is "lab test user". The address is not written into the kit, because the commission keeps it out.

## Questions for Tuesday (with defaults)
- **Q-1 (STOP-class, before GO):** how do the password and the authenticator code reach the product owner? Default: by his own hand, from the project's credentials file; no agent reads them. Alternative: a lab-admin seat issues a Temporary Access Pass, which is a tenant write and needs a new ruling.
- **Q-2:** the dry run starts ONE real device code, as X332's did. Default: yes.
- **Q-3:** the window lasts at most 45 minutes. Default: 45.

## Never run
- `probe_x353.py` and `m577_x332.py check` against the server or the printer.
- Any azbridge, curl or HTTP to the test server.
- Any az call, and any read of `3_Access_Keys/` or `4_Credentials/`.
- Any compile. The script literal was checked against the source by a program, not by a build.

## UNMEASURED
- Whether Microsoft lets the test user through the device-code flow for this app to the apps list. That is X348's F1, still a hypothesis.
- How the M577's browser runs the new state script.
- Whether the flicker is gone on the printer.

## Outside the fences (disclosure)
- I read Tuesday's `fleet/state/s334/d2164/REPORT.md`, line 15 and lines 10-20 with addresses masked. A `grep -o '@...'` printed the domain part of the test user's address into my session. The local part was never printed, and neither appears in the kit or this report.
- I read the X332 ANSWER-2 file, which names the product owner's own account. That account is not copied anywhere.
- I made `gh api -X GET` reads under OXPd's `GH_CONFIG_DIR` and ran tmux list-panes.
- Selftests and mutants ran on my own tools only. The mutants were in the session scratchpad, and no project lock is involved.
- Three superseded sidecars were moved, not deleted, to `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2813/`.
