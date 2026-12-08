# COMMISSION B2811 (Tuesday s482, Tue 2026-12-08, written after Kam's 14:25:24 decision): ONE design drafter (read-only): the OXPd phone sign-in, workshop row 3 (BUILD NOW) and row 5 (a build path). Output: one design note with lanes; the FIRST lane's kit only if it is disjoint from seat X350's owned paths.

Commission B2753 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2753_THREE-KITS-QR-NH-ML4A_COMMISSION.md`, read it whole) binds you for every rule in its first paragraph (DRAFTER_RULES.md, read verbs only, no `cd`, no credentials folders, Datasec only, claim marks, stamp_check, blank Stamp section ending `READ-WHOLE-BY-TUESDAY: ` plus four underscores, READY line, PRIOR WORK check, the project's own CLAUDE.md). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2811/`.

## His decision (verbatim, live board 14:25:24)
"lets go with option 3 and 5.  Option 3 is immediate and 5 is added as a build path while we are testing the solution". Options are the rows of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2810_SIGNIN-OPTIONS.md` (read whole). His earlier note of 14:06:28 (in the same page, top) sets the bar: no compromise of security, as frictionless as possible. Tuesday asked him at 14:26 whether to add the printer-side number match (the page's 'optional hardening'); default: YES, built in. Design it in.

## Inputs (read whole)
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2804_SIX-DIGIT-CODE-DESIGN.md` (Route F = Microsoft's normal sign-in on the phone through our server's existing redirect sign-in; the link, binding to the printer's waiting entry, token custody, reachability).
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2801_PHONE-SIGNIN-PLAN.md` (the M577 browser; access findings: re-test with the lab test user).
- The live lane: kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2808_SEAT-X350_oxpd2-up-auto-release-store.md` (its 7 owned paths include `SV/ServerHost.cs`); X347's landed state route (main a6245b77).
- Rulings by `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show <id>`: `datasec-oxpd-token-custody-1204`, `datasec-oxpd-p4-confirm-1127`, `datasec-oxpd-passkey-route-1125` (row 5 meets it), `datasec-oxpd-phone-signin-v2-design-1207` (a changed screen needs his approval again).
- OXPd main by GET (OXPd's own `GH_CONFIG_DIR`).

## The note must give
1. Row 3 end to end: printer press, the one-time link (size, life, single use, binding to the waiting entry), our phone page (printer name and location), Microsoft's authorization-code + PKCE sign-in from the phone, the callback, the PRINTER-SIDE match (the phone shows 2 digits, the printer shows 3 choices, the user taps one on the printer; what a wrong tap does), the printer moving on (X347's state route). For each route: who can call it with values they choose.
2. What stays: the device-code route as a fallback only where the tenant allows it, and the typed code on screen? Say which, with the reason.
3. Token custody against the 1204 ruling.
4. The screens that change (printer, phone page): mock-up descriptions for his approval, with the approval as a gate before the screen lane lands.
5. Reachability: what the lab needs for a row-3 test (the X351 measurement in progress), what a customer's Azure server needs (a public name and a publicly trusted certificate), stated as a requirement for the client, not built by us.
6. Lanes: owned paths, order, size, gate tier; which lane can start before X350 lands (disjoint from its 7 paths) and which must wait.
7. Row 5 (build path): what must be measured first on an OXPd 2 panel (WebAuthn hybrid, Bluetooth, Microsoft's sign-in page in its browser), and the device we would need; no build.

## Report `2026-12-08_B2811_DRAFTER-REPORT.md`, note `2026-12-08_B2811_ROW3-SIGNIN-DESIGN.md` (in `tuesday/briefs/`)
`STARTABLE:` (a first kit, or `NO: waits for X350` with the reason). Each item in one line with its evidence; what needs Kam (screen approval; anything signature-class); what was never run. Reply under 120 words.
