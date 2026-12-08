# B2881 — OXPd: what remains to put the phone sign-in-by-link path LIVE on the printer (read-only research)

Commissioned by Tuesday s507, 2026-12-09. Model: Opus (model-routing row: security design). In-session agent, read only.
Output: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2881_PHONE-SIGNIN-LIVE-STEP.md` (the ONLY write). Last line: `B2881 DONE: <one-line answer>` or `B2881 STOPPED: <reason>`.

## The question (one sentence)
At OXPd_2 main `e1fca7a8a1c74120e03b0662b4fbe64591360dc4`, what exact code and configuration steps remain between today's tree and a printer user tapping the Microsoft sign-in on the M577 panel, scanning a QR code, signing in with Microsoft's normal sign-in on their phone, and the printer session being signed in — under the lab tenant's security defaults left ON?

## The ruled design (Kam's, do not re-open)
- Card `datasec-oxpd-security-defaults-530035-1208` ruled **b** (2026-12-08 21:00): "Keep security defaults on, build a sign-in that passes them. No tenant change." Device-code sign-in was refused with 530035 (security defaults); the read-only seats X390 and X392 found all three refusals were device-code transfers.
- Kam's option 3, as recorded by Tuesday: the panel shows a QR code to OUR one-time link; the phone opens it and runs Microsoft's normal (authorization-code, browser) sign-in; our server completes it and signs the printer session in. No device-code flow.
- Kam approved the four phone sign-in screen designs at 07:25 today ("the phone designs look great. they are approved"). The four screens were built as renderers in PR 242 (merged 2026-12-08 12:48Z, "held for screen approval").

## Where to read (all read only)
- Code: download the tree by GET, do NOT clone with keys and do NOT touch any checkout under `!CODING`:
  `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config' gh api repos/datasecau/OXPd_2/tarball/e1fca7a8a1c74120e03b0662b4fbe64591360dc4 > <your scratch dir>/oxpd.tgz`, then extract in your own scratch dir. (The local checkout's origin/main is stale at 7e1a01c: do not use it.)
- PR 242 and its files: `gh api repos/datasecau/OXPd_2/pulls/242` and `/pulls/242/files` (same GH_CONFIG_DIR).
- Look for: the PR 242 renderers (phone sign-in pages), the sign-in hub route, `PanelRoutes` and the `/panel/hub/microsoft` placeholder (on 2026-12-06 it returned 503 "drawn, not live"; check whether that is still so at e1fca7a8), the one-time link / QR issue and redeem path, the X358/X365 QR timeout work, `EntraSignIn.cs` (authorize address), `IdTokenReader.cs`, the Entra options, the server's callback/redirect handling, and how a phone-side completion is bound back to the panel session.
- Plans and results (Tuesday's tree and the project's Briefs folder, read only):
  - `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2801_PHONE-SIGNIN-PLAN.md`
  - `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2804_SIX-DIGIT-CODE-DESIGN.md`
  - `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-09_B2872A_X390_STATUS.md` and `2026-12-09_B2876A_X392_STATUS.md` (which sign-ins were refused and how)
  - the same Briefs folder: `2026-12-08_B2820_X358_STATUS.md`, `2026-12-08_B2827_X365_STATUS.md`, `2026-12-08_B2811_X352_STATUS.md`
  - `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (grep phone, QR, device code, 530035)
- The Azure app registration (OXPd Test Server, appId 07ae7bd7-6179-46fa-9a69-b523a9e7b625, tenant ec01829b): do NOT call az or Graph. If a redirect URI or platform setting on the registration is needed, name it as a step for a separate card.

## What to write (the output file)
1. **ANSWER:** the ordered list of remaining steps, each: what (file:line or setting), why (source line that shows it is missing), size (S/M/L), and whether it needs Kam (tenant/registration change, printer device run, spend) or is agent work.
2. **The first build step**, small enough for one seat kit, with the directories it touches, so Tuesday can partition parallel lanes (name which steps can run in DISJOINT directories at the same time).
3. **Does anything already built use device code on the phone path?** Name every call site of the device-code flow reachable from the panel's Microsoft sign-in, by file:line.
4. FOUND / TESTED (and NOT TESTED) / HOW sections, with the instrument for every claim (file:line at e1fca7a8, a GET, or 'unmeasured').

## Boundaries
- Read only. No push, no branch, no PR, no comment, no mail, no board post, no az, no Graph, no printer, no write under `!CODING`.
- No secrets: never open `4_Credentials/.env` or `3_Access_Keys/`; the GH_CONFIG_DIR is used only via `gh`.
- Datasec only; no other client's material.
- If the question cannot be answered at source, STOP and write why.
