STARTABLE: YES, once Tuesday stamps it and K1 to K6 are answered in S4 (every one has a default). Seat X319 writes the code itself, because no edit is frozen. Run stamp_check: rc 0, 21 of 21 claims measured.

# DRAFTER REPORT B2737A (commission B2737, seat X319, gate G1, class security)

Read-only drafter (Opus 5.5) for Tuesday s464, 2026-12-07.
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2737A_SEAT-X319_oxpd2-older-printer-phone-signin.md` (16,304 B) and its `.measured` sidecar.
- Design note: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2737_DESIGN-NOTE.md`.
- I wrote nothing over the previous drafter's `tree.txt` or `src/`. My own copies are in this session's scratchpad.

## BLUF
- **Phone sign-in on OXPd 1.x** reuses the device-code module's start, poll and error words, but with the user scope text. That text is `openid profile offline_access` plus Graph `.default`, the same as the redirect sign-in.
- **The sign-in yields** access, refresh and id tokens. The broker holds them exactly as it does today (C-282 custody is unchanged).
- **The panel page is ES5 only:** a server-drawn PNG QR, the address and code as text, a 5 s meta refresh, a Continue link, and a same-origin script that calls `OXPd.resetUIInactivityTimer()`. The script stops at the code's expiry.
- **The QR holds the address only.** Microsoft's page says `verification_uri_complete` "is not included or supported at this time".
- **M577 firmware:** HP's current readme lists revision `2510156_069175` (datecode 20260828, FutureSmart 5.10.0.7). The M577 already runs that revision, so no newer firmware is published there. Whether HP's support page lists anything newer is UNMEASURED: that page timed out twice.

## Decisions for Kam (defaults built into the kit)
- **K1:** a per-device `UserSignIn`. Absent means `Phone`.
- **K2:** "allow public client flows" on the existing user app registration. This is a tenant admin action, not the seat's.
- **K3:** a hand-written QR encoder and PNG writer, with no new package.
- **K4:** the QR is drawn only for Microsoft hosts on a fixed list.
- **K5:** the page lands in the existing hub style before its v2 design is approved, as the Gate B exception.
- **K6:** the printer's Inactivity Timeout stays at 60.

## Decisions made by the drafter (Tuesday's to confirm)
- The new user class keeps the admin device-code path unchanged. Its public members are frozen, and the landed tests must stay green.
- After a printer goes home, a second press resumes the sign-in through the binder cookie.
- The QR route is bound to the binder. It is not an open QR maker.

## Questions and risks
- **The biggest risk, UNMEASURED:** whether the M577 has `window.OXPd.resetUIInactivityTimer`, follows a meta refresh, keeps the cookie across Home, and renders the PNG. Without the reset, the panel goes home at 60 s and the user must press Datasec again.
- **UNMEASURED:** whether Entra returns an id token and a refresh token on a device-code poll. Also whether the confidential refresher can redeem a token from a public-client grant (K2).
- **Kit size:** 16,304 B, under 16 KB, so its list of tests is terse. QR test Q04 is circular; the real decode check is a phone at the M577.

## What was never run
- No clone, build, compile, test, mutant, commit or push. No printer, tenant, Azure, Jira, board or mail.
- No QR library was available to make a reference matrix.
- HP's readme PDF was fetched as public text only, into the scratchpad. No firmware was downloaded.
- Microsoft's two pages were read through a web-fetch agent.
