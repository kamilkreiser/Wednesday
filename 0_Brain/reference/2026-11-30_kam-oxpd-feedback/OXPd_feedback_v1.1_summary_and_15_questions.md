# OXPd 1.x feedback v1.1: what it means for the build, and 15 questions

**For Kam, 30 Nov 2026.** Your document was read in full and checked line by line against the design (02, 03), the owed list, your recorded rulings and the code on GitHub.

## In short
- **160 items** in the document. Of the 62 that can be checked against the design and code today: 9 already met, 32 partly, 19 not yet, 2 conflict.
- **The sign-in is already full-page, not a frame.** The open sign-in work sends the printer's browser straight to Microsoft's page (a redirect, `SignInRoutes.cs:109`), and our pages forbid being framed. The design still says "try the frame first", from your 20 Nov words (question 1).
- **OXPd 2 is in today's build.** The solution and the server both include the OXPd 2 adapter (`Datasec.Suite.slnx:5`, `Datasec.Suite.Server.csproj:4`). Your feedback says keep it out of the first release (question 2).
- **8 places where the feedback differs from something you said earlier or from the approved design.** Each is one of the questions below; none has been changed on my say-so.
- **22 tickets are drafted** (not yet filed) covering every item. They are filed once you answer, and the work starts.

## The 15 questions (my recommendation is the default)

1. **Microsoft sign-in frame (K1).** The new feedback says no Microsoft sign-in inside a frame; your note of 20 Nov said "display 2 digit in iframe". Default: Microsoft's page opens as a full page of the printer's browser, never in a frame (the open code already does this); the design's frame-first default is dropped.
2. **OXPd 2 in the first release (K2).** Default: the 20 December OXPd 1.x delivery ships without the OXPd 2 adapter (a build switch and a release check prove it); OXPd 2 stays on main for the 12 January delivery.
3. **Phone-side sign-in alternative (K3).** Default: not built; it comes back to you with options only if the full-page test on the M577 fails.
4. **Colours (K4).** Default: the feedback's colour set replaces the playbook colours in the v2 designs.
5. **Passkey on the sign-in screen (K5).** Default: stays parked; v2's sign-in screen shows no passkey button, and device code is not built unless a customer's policy needs it.
6. **Teams quick access (K6, T4).** Default: not in the first release; moved to the optional backlog.
7. **Mailflow quick messages (K7, M4/M5).** Default: not in the first release (switched off in today's code); backlog, editor in a tenant portal if approved later.
8. **Administrator status screen (C7, D19).** Default: not built until you rule on the server-console design choice; read-only if approved.
9. **Designs before more panel code (K8).** Default: library and server work carries on; new panel screens wait for your approval of the v2 components (Gate B); the landed OneDrive pages are restyled after.
10. **Release prompt, if the user declines (H5).** Default: continue to the apps (not sign out), and never release on timeout.
11. **Mail body: plain or rich text (M3).** Default: plain text, recorded as a deviation until the Workpath team says what the shipped app sends.
12. **Scan to Me tile (Mailflow).** Default: not in the first release.
13. **Nexus AI telemetry (P2).** Default: not in the first release; reporting stays Log Analytics only, as your w15 answer said.
14. **Administrator controls over delete/edit and administrator-published destinations (OneDrive scope note, S1).** Default: not in the first release; the user's own Microsoft permissions decide.
15. **Font.** Default: the printer's resident sans-serif; HP Forma only once its licence and panel support are confirmed.


The full itemised table (every item, its evidence and the proposed tickets) is the second file in the drawer.
