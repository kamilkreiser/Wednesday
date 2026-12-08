# DRAFTER REPORT B2825 (seat X364, the M577 phone sign-in re-test as the new lab test user), drafted 20:11-20:22 AEDT 2026-12-08

## BLUF
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2825A_SEAT-X364_oxpd2-m577-retest-oxpd-test2.md`. It is 10186 bytes (`wc -c`), standalone, and has 7 Stamp slots plus the READ-WHOLE line left as four underscores (8 runs). Its sidecar `.measured` passes `stamp_check.py`: 10 claims, 10 measured, rc=0, plus 11 EXTRA lines.

STARTABLE once stamped. Two things need Tuesday's attention first:
- **Q-4 (server log).** The commission asks the seat to record the server's log lines at a refusal. B2813's fences forbid az, so this seat cannot read the server container's log. The kit's default is to copy the `azb-2` path log lines within 120 s of his time and to write `NOT RUN (Q-4)` for the container log. That default is weak evidence: at main the phone sign-in code makes 0 log calls (DERIVED, EXTRA-9), so the container would hold nothing to read for a refusal anyway. A real container read needs a separate seat with its own login and a `docker logs` tool. No such tool is built.
- **X358 (code seat, B2820) changes the phone page script** (5-minute time-out). If it is landed AND deployed before X364 runs, probe P4 no longer matches the 563-byte script. The dry run then STOPs, which is the correct outcome. Do not deploy X358 before this re-test, or re-cut the probe if you do.

## What changed from B2813 (a list)
1. Labels: seat X364, kit B2825A, files `B2825_X364_*`, lane `<project>/.tools/b2825-x364`, cockpit `Datasec/OXPd2-X364`, `PROGRESS`/`READY`/`HANDOVER B2825-X364`.
2. Step sheet step 4: sign in as `oxpd.test2@kamildatasecrd.onmicrosoft.com` with its password (he reads `OXPD_TEST2_PASSWORD` from the Tuesday credentials file himself) and then the Authenticator code or approval. No passkey, not his own account. If the phone shows an error, he types its exact words and code to Tuesday.
3. Step sheet step 3 now says "type the address the printer shows" instead of `microsoft.com/devicelogin`. See the dry-run section: the old step 3 did not match step 2's screen.
4. Step sheet steps 2 and 5 now name what main serves: the Continue button on the waiting page, and the three end pages ("Sign-in did not work", "Sign-in was cancelled", "The code has expired").
5. ANSWER-2 gains a `REFUSAL <HH:MM> <the phone's words> | code <code or none>` line. Step 7 gains a REFUSAL section: his words and code copied whole, the printer's words, the `azb-2` log lines within 120 s, and `Server container log: NOT RUN (Q-4)`.
6. The READY line gains `| refusal <none|code|words only>`.
7. Q-1 is reworded: password plus Authenticator, by his own hand, no agent reads it. Q-4 is new: no container log read here.
8. "Changed since X353" replaces "Changed since X332". It covers X353's result, the new user, main f0daf636 with 0 phone files changed since a6245b77, and the server still on a6245b77.
9. REFUSE AT ONCE adds "a deploy since (S2)". The holds allow the lab test user's address in files, and no other account address.
10. The kit was cut to fit 10 KB. These were removed: the cost line, the `status_watch.sh:56` pointer, "Unmeasured: the printer running the script" in step 7, X332 history, and the probe-feature sentence. Nothing operative was removed.

Kept unchanged: 0 device writes, ONE button-list read, the azbridge recipe (labels, ten exports, GUARD, pid, DOWN, keychain quarantine), the 45-minute window opening at GO − 5, 3-minute reads, CLOSE rules, the context band, the partition, the same five tools at the same paths and hashes.

## What was measured, and how
- **Main (gh GET under OXPd's `GH_CONFIG_DIR`, 20:12):**
  - `commits/main` is `f0daf6364d1875f34ad496c4165d104d343b619b` (PR 241, merged 08:03:00Z).
  - PR 243 and PR 242 are open.
  - `compare/a6245b774fd7...f0daf6364d18` shows 9 files changed, and 0 match Phone/Hub/DeviceCode/Identity.
- **Server image:** X349's last line still reads `datasec-suite-server:a6245b774fd7` (RELAYED). The seven OXPd STATUS files since then count 0 deploy terms each.
- **Tool hashes (`shasum -a 256`, 20:18):** all seven equal B2813 S7. Values are in EXTRA-4, ready to paste as S7.
- **Selftests re-run (TMPDIR in the scratchpad):** probe_x353 printed `SELFTEST: 36 of 36 PASS` (rc 0) and m577_x332 printed `58 of 58` (rc 0). stamp_check's own selftest printed OK.
- **Lane, Briefs and port:**
  - The lane `.tools/b2825-x364` is absent (control: b2813-x353 is present).
  - 0 b2825/x364 files are in Briefs.
  - azbridge pgrep rc 1, and 443 LISTEN lsof rc 1.
  - ifconfig shows 2 IPv4 addresses: 127.0.0.1 and 192.168.20.220.
- **Panes (20:18):** the only OXPd2 pane is `%1893 Datasec/OXPd2-X358`, a code seat. S4 should allow it, plus X362 and X363 if launched. X363 runs az reads under the owner's login, not azbridge.
- **Server pages, read from source at f0daf636 by gh contents raw:** HubStrings.cs:204-212, PhoneSignInPage.cs (RenderWaiting / RenderEnded), PanelPhoneSignIn.cs:379 and :500-523 and :611-612, ServerHost.cs:207 and :211-214, and DeviceCodeSignIn.cs:145-167.

## Step sheet dry run (followed from the first page, at source on main f0daf636; the 12-06 ledger row)
1. **Home button.** Datasec phone is the second button, target `/panel/entry/phone` (RELAYED X353 button read). It is answered by `ServerHost.cs:207` (POST EntryPath, `PanelPhoneSignIn.cs:379`) and gives 303 to `/panel/hub/phone` (X353 P1, MEASURED by that seat). FOLLOWED.
2. **Waiting page.** Title "Sign in with your phone", then "1. Scan the code ... or open this address on your phone:", the address, the QR, "2. Enter this code and sign in with your work account:", the code, "This page moves on by itself when you have signed in. If it does not, press Continue.", and a Continue button. It has no refresh and one script. FOLLOWED.
3. **Address. B2813's step 3 could NOT be followed as written against step 2's screen.** The page prints Microsoft's `verification_uri`, which X353 measured as `https://login.microsoft.com/device`. The sheet told him to type a different address, `microsoft.com/devicelogin`. Both may work at Microsoft (UNMEASURED). The new sheet says to type the address the printer shows. FOLLOWED after the change.
4. **Code, password and Authenticator.** These are Microsoft's pages, not main's server. **Could NOT be followed by the drafter**: the screens between the code and the Authenticator are UNMEASURED. They may include "Are you trying to sign in to OXPd Test Server?", a forced password change at first sign-in, or "Stay signed in?". Whether the new user was created with a forced change: UNMEASURED by me; Tuesday knows.
5. **Apps list.** On Done, the page 303s to `/panel/apps` (`PanelPhoneSignIn.cs:511-512`, `:611-612`). On an end, it draws Refused, Declined or Expired with the texts above. Followed at source only. **Could NOT be followed end to end**: no sign-in has ever reached Done, and how the printer runs the script is UNMEASURED.
- **DERIVED for the reading.** A Microsoft "no access" page like X353's does not reach the token poll as a grant. The poll keeps answering `authorization_pending` until the code ends, so the printer most likely ends on "The code has expired". `access_denied` gives "Sign-in was cancelled" and any other error gives "Sign-in did not work" (`DeviceCodeSignIn.cs:145-167`). Which one happens is UNMEASURED.

## NOT run
- Any HTTP to the test server or the printer, azbridge, probe or button check.
- az, build, server start, git writes, messages to any person.
- No file under `4_Credentials/` or `3_Access_Keys/` was opened. `OXPD_TEST2_PASSWORD` is named from the commission only.
- Microsoft's device-code pages for the new user. No mutant run (the tools are unchanged from B2813, whose mutants ran 7 of 8 killed).
- Outside the fences (disclosure): I read X353's lane log listing and counted lines in `azb-2.azb.out` (read-only, for the sidecar). I also read Tuesday's ledger line 42 for the 12-06 row.

## Step sheet, ready to post

1. At the M577's home screen, press **Datasec phone** (the second button). Do not press Datasec.

2. The printer shows "Sign in with your phone": an address, a QR code, a short code and a Continue button. Does the screen flicker while it waits?

3. On your phone, open Safari and type the address the printer shows. Do not scan the QR.

4. Type the printer's short code. Sign in as **oxpd.test2@kamildatasecrd.onmicrosoft.com**: take its password from the Tuesday credentials file (`OXPD_TEST2_PASSWORD`), then approve or type the code in Microsoft Authenticator. Do not use a passkey or your own account. If Microsoft asks "Are you trying to sign in to OXPd Test Server?", press Continue. If the phone shows an error, type its exact words and any code (AADSTS...) to Tuesday.

5. Watch the printer. It should move to the apps list by itself within seconds; if it does not, press Continue. If it shows "Sign-in did not work", "Sign-in was cancelled" or "The code has expired", say which. Tell Tuesday the time and what you saw at each step.

READY B2825: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2825A_SEAT-X364_oxpd2-m577-retest-oxpd-test2.md
