# COMMISSION B2823 (Tuesday s484, Tue 2026-12-08, written after Kam's 19:51:22 message): ONE UX/UI design agent: redesign the OXPd phone sign-in screens and the printer's number match for the product owner's approval. Design and mock-ups only; no repository change.

**Kam, live board 19:51:22 view=tuesday, verbatim:** "comments on the design - Phone screen looks very dated.  model the design after the microsoft authenticator look and feel.  Centre what needs centred.  Space things more so it looks polished.  3)number match - it looks very cramped.  get a UX / UI agent to redesign based on UX and UI best practice.  on this screen, it should be blue outline of the box with a blue number but transparent inside.  And properly spaced out."
Earlier the same evening (19:48:11) he approved the current screens with three faults fixed (card `datasec-oxpd-phone-screens-approve-1208` = a); this message replaces their LOOK, not their flow or wording.

## Read first
- The current screens: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2819_screens/OXPd_phone_signin_screens_2026-12-08.pdf` and `2026-12-08_B2819_REPORT.md` (whole: findings F1-F5, the renderer file:line list, the render method in scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s483/d2819/`).
- The design note `2026-12-08_B2811_ROW3-SIGNIN-DESIGN.md` (the flow, the security text that must stay: printer name and location, "only continue if you are standing at this printer", the number match as the anti-phishing step).
- The real constraints, from the code at `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s483/d2819/clone` (read only): the phone pages carry NO script and a strict CSP (what may load); the printer pages run in the M577's old ES5 browser at 800x600 (Standard) and must also work at 480x272 (Compact); the stylesheet `PanelStyle.cs` / `PanelAssets.cs` is shared by every panel page.

## The design
1. **Phone pages** (link page, number page, link ended, sign-in did not finish): modelled on the LOOK AND FEEL of Microsoft Authenticator's approval screens (clean white, generous spacing, centred content, a large clear heading, one prominent primary button, calm secondary text), meeting UX best practice (touch targets at least 44 px, contrast WCAG AA, readable at 390 px, one primary action per screen). **No Microsoft logo, trademark, product name or copied artwork** on our pages: it is our product modelled on that feel, never an imitation of their app. The phone's number shown very large (design note M3).
2. **Printer number match (800x600 and 480x272):** three numbers, each a box with a BLUE OUTLINE, a BLUE number and a TRANSPARENT inside, properly spaced (his words); large touch targets for a printer panel; Cancel clearly secondary; the question centred.
3. Printer QR and ended pages: bring into the same spacing and centring where it serves the flow; the QR must fit and scan at 480x272 (F1).
4. One palette and type scale for all, written as CSS that the shared stylesheet can carry without changing other panel pages (say which existing panel pages, if any, would change look; a change to them is out of scope: STOP and name it).

## Output (in `tuesday/briefs/2026-12-08_B2823_redesign/`)
- `DESIGN.md`: the rules above as numbered, checkable properties (sizes, spacing, colours with contrast ratios measured, alignment) a build seat can implement and a gate can check, plus the CSS.
- Mock-ups rendered at real sizes (printer 800x600 and 480x272; phone 390x844), drawn from HTML+CSS you write (B2819's iframe-and-crop method; headless Chrome's 500 px minimum width), into ONE PDF `OXPd_phone_signin_redesign_2026-12-08.pdf`: a cover (what changed and why, in plain words, no internal names, B-numbers or seat ids), then before and after for each screen. Decode each drawn QR as B2819 did.
- `READY B2823: <pdf path>` as the last line of `2026-12-08_B2823_REPORT.md` with: what was measured, what was never run (the M577's browser), questions with defaults for the product owner.

Rules: write only under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2823_redesign/`, the report, and scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s484/d2823/`. Never write under `/Volumes/Datasec_DEV/!CODING/`. No `cd`. Datasec only. No message to anyone; Tuesday sends the PDF.
