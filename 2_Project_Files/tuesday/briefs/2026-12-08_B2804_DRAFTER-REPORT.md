STARTABLE: NO: waits for X347. Route Q's first build lane (L1) owns `PanelPhoneSignIn.cs`, `HubPaths.cs`, `ServerHost.cs` and both READMEs, which are X347's paths; X347 read "Step 4 Mutants ... Running since 11:25" in its STATUS at 11:30. Lane L0 (the reachability window) needs no build, only the product owner's phone with the relay up. Lane L3 (the printer's display name, `PanelDevices.cs` and its cells) is disjoint from X347 and could be drafted now if Tuesday puts it first. No kit was written.

# B2804 drafter report (Tuesday s482, 2026-12-08, about 11:35 AEDT)

## BLUF
- The note `2026-12-08_B2804_SIX-DIGIT-CODE-DESIGN.md` follows the product owner's 11:30 email, as Tuesday's message directed.
  - PRIMARY: Route Q. The QR carries OUR 128-bit short link. The phone page shows the printer's name and the code, and has one button, "Copy code and open Microsoft". The sign-in stays on Microsoft's device-code path.
  - FALLBACK: Route F. Our own link or 6-digit code, then Microsoft's authorization-code sign-in through the callback the server already has (a third state table in its dispatcher, no app-registration change).
- Microsoft documents neither a code-carrying link nor a pre-filled code (MEASURED, pages read about 11:32 AEDT):
  - `v2-oauth2-device-code` (updated 2026-12-05): "The `verification_uri_complete` response field is not included or supported at this time."
  - MSAL.NET device-code page (updated 2026-11-02): the user is "prompted to enter the code".
  - Microsoft Q&A 2150552, a Microsoft moderator, 2025-01-23: a query string is "not supported".
- So every no-typing design needs the phone to reach our server. Route Q falls back to today's typed code if the phone cannot reach it. Route F has no such fallback.

## The six answers, one line each
1. **Flow and binding:** printer entry unchanged (panel key) -> entry gains a link -> the QR is `https://<HostName>/p/<link>` -> the phone page (anyone may call it; it answers only for a waiting entry's 128-bit link and takes nothing) -> Microsoft's devicelogin -> the existing wait gets the grant -> X347's state route moves the printer on. The binding is Microsoft's device code, as today (`PanelPhoneSignIn.cs:215-245`, `:248-266` at 94f0dd29).
2. **Custody:** unchanged. The grant is held in memory in the entry for at most 20 minutes (`:35`), then goes to the broker ("no new store", DeviceCode README:81). This fits the 2026-12-05 ruling, option c. The phone never receives a token.
3. **6-digit code (Route F only):** CSPRNG, unique among the 32 live entries, a 5-minute life. Because a wrong guess names no entry, the tries limit is per source plus a GLOBAL ceiling. P(hit) <= G x 32 / 10^6, which is 0.046 a day at G = 60 an hour with 32 entries live all day. The host refuses forwarded headers (`ServerHost.cs:118`), so behind the relay or an Azure front end every phone may share one source. Phishing: the phone page shows the printer's name; the table has no name today (`PanelDevices.cs:16`).
4. **Reachability:** UNMEASURED. The lab name resolved to the relay Mac (RELAYED X332 S1), and its certificate chains to a Datasec private root that a phone does not trust (DERIVED). First measurement: his phone opens `https://printsuite.mock.datasec-rd.com/health` on the lab Wi-Fi, then on mobile data. Record whether the name resolves, whether there is a certificate warning, and whether `ok` is shown.
5. **Screens:** the printer QR points at our link, and its version grows from 3 to 4 or 5 (DERIVED from capacity tables). Step 2 becomes the typed fallback. Microsoft's address line goes. The phone page is NEW. All of this needs his approval, because the 2026-12-08 approval covers the current screen only.
6. **Lanes:**
   - L0: measure only, first.
   - L1: the link and the phone page, G1, after X347.
   - L2: the printer page, merged with the approved v2 restyle, after L1 and his approval.
   - L3: the printer's name, disjoint.
   - Device code stays the path in Route Q. In Route F it stays as the printer's fallback.

## Q-questions for Tuesday (each with a default)
- Q1 Route: Q (default), or F. A card: a = Q, b = F, c = both, F after Q.
- Q2 Link life: 5 minutes (default), against the code's 15 minutes.
- Q3 Link length: 128 bits, giving QR version 5 for the lab name (default); or 96 bits, version 4.
- Q4 Order L3 first, so a kit can start now? Default: no, L0 first.

## Needs the product owner
- His screen approval for the printer change and the new phone page.
- The L0 window with his phone.
- For Phase 1: a phone-reachable name with a publicly trusted certificate in the client's Azure. This is approval-class (network and Azure), not signature-class.
- The 2026-12-08 "no permission" refusal (plan B2801 section 3) still blocks any end-to-end test.

## Cards read (by `decision_queue.sh show <id>` into scratch, each with an id-hit control of 1)
`datasec-oxpd-token-custody-1204` (c), `datasec-oxpd-m577-user-signin-route-1207` (c, "Talk first"), `datasec-oxpd-p4-confirm-1127` (a), `datasec-oxpd-phone-signin-v2-design-1207` (a), `datasec-oxpd-six-digit-code-1208` (a).

## UNMEASURED and never run
- Not run: no build, compile, test or az; no HTTP to the test server, the relay or Microsoft's sign-in; no device code started.
- The phone's DNS answer and certificate behaviour.
- Whether the M577 launcher shows who is signed in.
- The clipboard call in his phone's browser.
- The QR versions through `QrCode.cs` (computed from the standard's capacity table only).
- `stamp_check.py` on the note: 10 of 10 claims measured, rc 0.

## Outside the fences
- Read: Microsoft's public pages and one Q&A page (fetch and search), the OXPd repo by GET under its own `GH_CONFIG_DIR`, the OXPd briefs folder (read-only), and the v2 PDF's text.
- Written: only the note, its `.measured` sidecar, this report and the scratch folder.
