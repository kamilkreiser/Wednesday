# B2769 PHV2: the v2 design of the phone sign-in screen (design only, no code change)

Written Mon 2026-12-07 late evening by design agent B2769 for Tuesday. Nothing emailed or posted; Tuesday sends the PDF.

**Deliverable:** `OXPd_Phone_SignIn_v2_Design_2026-12-08.pdf`, 438767 bytes, 5 A4 pages (Skia/PDF, headless Chrome, the tool X190 used): a cover with what changed from the landed page, then one labelled real-size page per profile size (480 x 272, 800 x 600, 1024 x 768 portrait; 1280 x 800 landscape).

## Sources read
- Landed page at OXPd_2 main 3db58c9373fb271efa0d5e91b60f7a2de907354d (GitHub GET; the local checkout lacks that object, nothing fetched into it): Hub/PhoneSignInPage.cs, QrCode.cs, QrPng.cs, HubFrame.cs, HubStrings.cs, States/StateStrings.cs, PanelShell.cs, PanelStyle.cs, tests QrCodeTests.cs. sha256 of the three named files: evidence/sources.sha256.
- Design system: Panel_Screens_v2/prototype ds.css and rs.css (byte copies here); reference screens H1 at 480 x 272, 800 x 600, 1024 x 768 and 1280 x 800. Panel_Screens_v2_1 changes no page.
- Font: ds.css sets sans-serif, "no web font"; HP Forma DJR Office is NOT used by the v2 design system, so not used here.

## Content (what the landed page shows, nothing new)
Title, step 1 line + address, QR of the address, step 2 line + code, moves-on line, Continue. The landed page shows no risk line and no time line (ExpiresAt only gates the keep-alive script), so the design has none. Code K7QM2XPRD is synthetic; the address is the landed tests' one.

## What changed (cover of the PDF)
Two step cards; QR in its own column (Compact: left of the steps); QR per panel near the M577's 45 mm (scale 4/6/8/7 px a module = 29.3/45.1/47.0/44.0 mm; landed 6 everywhere); moves-on line in the footer beside Continue at the right; Compact drops the context bar (cnt-full), title in the header; labelled Home/Back reserve. New CSS: ph.css, six .ps- length rules, no type, no colour.

## Finding about the landed page (probe of the rebuilt landed markup, evidence/probe.txt)
- 480 x 272: 14 problems; the card runs to 500 px in a content area ending at 216 px: QR cut, step 2, the code and the moves-on line off the panel. The control that shows the probe sees clipping.
- 800 x 600: card ends 2 px past the content area (bottom border cut). 1280 x 800: 0 problems.
- 1024 x 768: main has three profiles; which serves 1024 x 768 was not read (UNMEASURED); no landed render.

## Checks
- v2 probe, all four sizes: PROBLEMS 0 (nothing outside the frame, nothing clipped); smallest text 14 px; smallest target 44 px (48 px on 1280 x 800); every image loaded.
- QR: every frame PNG and every QR PNG decodes to https://microsoft.com/devicelogin (macOS CIDetector); control, v2 H1 PNG: NO DECODE (evidence/qr-decode.txt). The QR PNGs come from a scratch Python port of the landed encoder's scope (byte mode, level M, quiet zone 4); the build uses the landed encoder.
- PDF: 5 pages, pages 1-4 A4 portrait, page 5 A4 landscape; panel images placed at 128/125/160/149 ppi = the panels' ppi, i.e. real size (evidence/pdf.txt). I opened all five page images: every page renders, no blank page, no overflow (each page's text 502 to 3832 characters; each frame wholly on its page).
- UNMEASURED: every millimetre (nominal diagonals, one page px per panel px), phone scanning off a real panel, device rendering.

## Files
r<WxH>-PH.html (page per size), frame/ (frame-only sources the PNGs are shot from), png/ (4 renders), qr-s4/6/7/8.png, ds.css, rs.css, ph.css, landed/ + evidence/landed-png/ (landed rebuild), book.html (PDF source), tools/ (build, render, probe, book, QR, decode), evidence/.

DESIGN B2769: DONE 438767
