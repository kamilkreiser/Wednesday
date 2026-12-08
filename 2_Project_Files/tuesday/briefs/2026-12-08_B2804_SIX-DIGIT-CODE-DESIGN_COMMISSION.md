# COMMISSION B2804 (Tuesday s482, Tue 2026-12-08, written after Kam's 11:26:28 ruling): ONE design drafter (read-only): our own 6-digit pairing code for the OXPd phone sign-in. Output: a design note with the build split into lanes, and the FIRST lane's kit only if it can start without touching seat X347's files.

Commission B2753 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2753_THREE-KITS-QR-NH-ML4A_COMMISSION.md`, read it whole) binds you for every rule in its first paragraph (DRAFTER_RULES.md, read verbs only, no `cd`, no credentials folders, Datasec only, claim marks, stamp_check, blank Stamp section ending `READ-WHOLE-BY-TUESDAY: ` plus four underscores, READY line, PRIOR WORK check, the project's own CLAUDE.md read). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2804/`.

## Kam's words and ruling (verbatim)
- Live board 11:01:13: "try to fix the refresh on the printer so it does not flicker.  Also, the code should be much shorter - 6 digits if possible"
- Card `datasec-oxpd-six-digit-code-1208` = a, 11:26:28, label: "Our own 6-digit code now"; option detail: "Build our own pairing code and phone page; the phone must reach the server in the client's Azure. Bigger build."

## Inputs (read whole)
- Plan `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2801_PHONE-SIGNIN-PLAN.md` section 4 (option b's shape: 6 digits on the printer, a QR of our phone address with a one-time 128-bit token, our phone page, the authorization-code flow the server already has for the panel redirect sign-in, callback `/oxpd1/signin/callback`; 10^6 space, at most 32 live entries, 5-minute life, 5 wrong tries, per-source rate limit, the printer's name shown before sign-in).
- Kit X347 `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2801_SEAT-X347_oxpd2-phone-page-no-flicker.md` (LIVE now: it owns PhoneSignInPage.cs, HubPaths.cs, PanelPhoneSignIn.cs, ServerHost.cs, two test files, two READMEs; it adds the `/panel/hub/phone/state` route your design should reuse).
- Kam's rulings that bind the design (read each by `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show <id>`): `datasec-oxpd-token-custody-1204` (how far we stay out of users' Microsoft tokens), `datasec-oxpd-m577-user-signin-route-1207`, `datasec-oxpd-p4-confirm-1127` (Phase 1 server in the client's Azure), `datasec-oxpd-phone-signin-v2-design-1207` (the approved screen; a changed screen needs his approval again: say what changes on it).
- OXPd main by GET (`datasecau/OXPd_2`, OXPd's own `GH_CONFIG_DIR`); main was 94f0dd29 at Tuesday's last read.

## The design note must answer
1. The flow end to end (printer, phone, our server, Microsoft), each route with who can call it with values they choose; how the phone's sign-in is bound to THIS printer's waiting entry and not another's.
2. Token custody against the 1204 ruling: what our server holds, for how long.
3. The 6-digit code: generation (CSPRNG), uniqueness among live entries, life, tries, rate limit, what the attacker's best guess rate gives; the phishing shape (a victim types an attacker's code) and the mitigation shown on the phone page.
4. Reachability: what the phone must reach (the server in the client's Azure in Phase 1; today's lab path through the relay), and the first measurement that proves a phone can reach it (UNMEASURED today).
5. Screen changes on the printer and the phone page (the v2 approval covers the current screen only).
6. The lanes, each with owned paths partitioned from X347's (or after X347 lands), size, gate tier, and order; and whether the Microsoft device-code route stays as a fallback.

## Report `2026-12-08_B2804_DRAFTER-REPORT.md`, note `2026-12-08_B2804_SIX-DIGIT-CODE-DESIGN.md` (in `tuesday/briefs/`)
`STARTABLE:` (for a first kit, or `NO: waits for X347` with the reason). Each question's answer in one line with its evidence, what needs Kam (screen approval, anything signature-class), what was never run. Reply under 120 words.
