# DESIGN: OXPd phone sign-in screens, new look (Tue 2026-12-08)

Design only; no repository change. Flow and wording are the approved ones (nothing added, nothing removed; two phone texts are shown as two lines, same words, see P-W2). Mock markup and CSS: scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s484/d2823/html/` (`*.html` = the markup a renderer should emit; `redesign.css` = the CSS below, byte for byte; `panel.css` = the current stylesheet + `redesign.css`).

## 0. Scope of the shared stylesheet (commission item 4)
- **G1.** Every new rule is keyed on a NEW class (`.ps*` printer, `.ph*` phone) or on the compound `.v1.ph`. No existing selector is edited or removed. The CSS is appended after `PanelStyle.Legacy` (a fourth part, e.g. `PanelStyle.PhoneSignIn`, joined into `PanelAssets.Stylesheet` the same way).
- **G2.** Pages that change look: ONLY the seven phone sign-in screens (printer: `PhoneSignInPage.RenderLinkWaiting`, `RenderMatch`, `RenderEnded` [all four ends]; phone: `PhoneLinkPage.RenderLink`, `RenderNumber`, `RenderEnded`, `RenderNotFinished`). Checked: no other renderer writes `ps`, `ps-*`, `ph` or `ph-*` (grep of `src/` at 29b3bcbf: the classes are new). ErrorPage, SignOutPage, LauncherPage, SignInPromptPage, LinkBadgePage, ConfirmingPage and the OneDrive pages keep their look.
- **G3. STOP items (named, not done; each would change other panel pages):** (a) the hub frame's dark "Sign in" header and the left-aligned title bar "Sign in with your phone" (`HubFrame.cs`) are shared by every hub page, so they stay as they are; centring that title would change them all. (b) The `.v1` rules (`PanelStyle.Legacy`) are shared by every landed page and are NOT edited; the phone pages escape them with `.v1.ph` (higher specificity). (c) The footer `.btn` style is not edited; Cancel gets an added class `ps-sec`.
- **G4.** Printer CSS is ES5-era safe: px units only; no flex, grid, calc, CSS variables, `vh`, transforms or web fonts in any `.ps*` rule; layout by `position: absolute`, `inline-block`, `text-align: center`. Phone CSS (`.v1.ph`, `.ph-*`) may use flex (phones only; the M577 ignores those pages).
- **G5. CSP unchanged.** No inline style, no `<style>`, no script, no new image or font fetch. The phone icons are inline SVG with presentation attributes (allowed under `style-src 'self'`). Measured: each mock page served with the real policy header produced 0 CSP violations in Chrome (positive control with an inline style: 2 violations logged).

## 1. Palette (the design system's existing colours only) and measured contrast (WCAG 2.x formula)
| Use | Fore | Back | Ratio | Need |
|---|---|---|---|---|
| Headings, body text, note text | #0D293C | #FFFFFF | 15.00:1 | 4.5 |
| Secondary text (hints, location, eyebrow) | #475569 | #FFFFFF | 7.58:1 | 4.5 |
| Blue number + blue outline (printer and phone) | #0075AD | #FFFFFF | 5.06:1 | 4.5 text / 3 non-text |
| Button label on blue | #FFFFFF | #0075AD | 5.06:1 | 4.5 |
| Note panel text | #0D293C | #F1F5F9 | 13.70:1 | 4.5 |
| Pressed number box (tint) | #0075AD | #E5F3FA | 4.47:1 | 3 (large text, 34 px+ bold) |
| Phone printer icon on tint badge | #0075AD | #E5F3FA | 4.47:1 | 3 non-text |
| Ended icon on grey badge | #475569 | #F1F5F9 | 6.92:1 | 3 non-text |
| Red mark (printer ended) | #B42318 | #FFFFFF | 6.57:1 | 3 non-text |
| Cancel border / disabled | #475569 | #FFFFFF | 7.58:1 | 3 non-text |
| Focus ring | #0D293C | #FFFFFF | 15.00:1 | 3 non-text |

## 2. Printer: number match (`RenderMatch`) — Kam's "blue outline, blue number, transparent inside, properly spaced"
Markup (content): `<div class="ps ps-match"><div class="ps-in"><p class="ps-q">{PhoneMatchHeading}</p><form class="ps-nums" method="post" action="/panel/hub/phone/match">` + three `<button class="ps-num" type="submit" name="pick" value="0|1|2">NN</button>` with NO whitespace between them + `</form><p class="ps-hint">{PhoneMatchNone}</p></div></div>`. Footer left: `<button class="btn ps-sec" ...>Cancel</button>` (same form). Form field, values and order unchanged.
- **M1.** Each number box: border 3 px solid #0075AD; background `transparent` (computed `rgba(0,0,0,0)`); number colour #0075AD, bold; border-radius 12 px (Compact 10, Large 14).
- **M2.** Box size / number size / gap between boxes: Standard 160x120 / 56 px / 40 px; Compact 112x64 / 34 px / 24 px; Large 200x150 / 72 px / 48 px. (Measured: Standard boxes at x 120, 320, 520; Compact 48, 184, 320; Large 292, 540, 788.)
- **M3.** The row of boxes and the question and hint are horizontally centred: left margin = right margin (measured Standard 120 = 120, Compact 48 = 48, Large 292 = 292); question and hint `text-align: center`.
- **M4.** Vertical rhythm: question -> 32 px -> boxes -> 32 px -> hint (Compact 8/8, Large 40/40); the group is vertically centred in the content area (Standard: 68 px above and 68 px below, measured).
- **M5.** Type: question 28 px bold #0D293C (Compact 18, Large 32); hint 18 px #475569 (Compact 14, Large 20).
- **M6.** Touch targets: every box >= 64 px high and >= 112 px wide on every profile (min 44).
- **M7.** Cancel is secondary and cannot be confused with a number: grey 2 px #475569 border, #0D293C label, white fill (not blue), in the footer's left place, 44 px high (Large 48).
- **M8.** States: pressed = fill #E5F3FA (outline and number unchanged); focus = 3 px #0D293C outline, 3 px offset; disabled (after submit, `panel.js`) = border and number #475569.
- **M9.** Nothing in the content area overflows it at 800x600, 480x272 or 1280x800 (measured: 0 elements outside `.cnt`).

## 3. Printer: QR page (`RenderLinkWaiting`), fixes the small-panel cut-off
Markup (content): `<div class="ps ps-qrp"><div class="ps-in"><div class="ps-qr"><img src="{PhoneQr}" alt=""></div><div class="ps-steps"><p class="ps-s1">{PhoneLinkScan}</p><p class="ps-s2">{PhoneLinkFollow}</p><p class="ps-life">{PhoneLinkLife}</p></div></div></div>` (no whitespace between `.ps-qr` and `.ps-steps`). Footer unchanged (Continue left; "No camera? Use a code" right when offered).
- **Q1.** Code and steps side by side, the pair centred: Standard 270 + 40 + 300 = 610 px wide, 95 px each side (measured); Compact 90 + 20 + 300 = 410, 35 each side (measured); Large 315 + 56 + 420.
- **Q2.** QR displayed size = a whole number of pixels per module: Standard 270 (6 px a module, the PNG as drawn now), Compact 90 (2 px), Large 315 (7 px). The served PNG stays 270 px (6 px a module); Compact draws it at exactly 1/3 by CSS (see Question 2 for the alternative).
- **Q3.** The whole code, with its quiet zone, is inside the content area at every profile; both steps and the life line are visible (measured: 0 overflow at 480x272).
- **Q4.** Decodes: the rendered picture at each profile reads back to the link (CoreImage: Standard, Compact, Large, and both "No camera?" variants = `https://printsuite.mock.datasec-rd.com/p/q7Lm2xR9vT4kPz0aBc8dEf`; the current Compact picture: NO QR FOUND).
- **Q5.** Type: step 1 20 px bold, step 2 18 px, life line 16 px #475569 (Compact 15/14/14; Large 24/20/18). Content area background white (the `.ps` stage).

## 4. Printer: ended page (`RenderEnded`, all four ends)
Markup: `<div class="ps ps-end"><div class="ps-in"><div class="ps-ico">!</div><p class="ps-h">{end heading}</p><p class="ps-p">{PhoneAgain}</p></div></div>`. Footer empty (unchanged).
- **E1.** Centred horizontally; group vertically centred (Standard top 110 px in the content area).
- **E2.** Mark: 64 px circle, 3 px #B42318 border, "!" 36 px bold #B42318; hidden on Compact (`display: none`) so the words stay 20 px.
- **E3.** Heading 26 px bold #0D293C (Compact 20, Large 30); then 12 px; body 18 px #475569 (Compact 16, Large 20).

## 5. Phone pages (`PhoneLinkPage`), body class `v1 ph`
Build: `Plain()` writes `<body class="v1 ph">` (one ReplaceOnce on `<body class="v1">`, the pattern the file already uses); the frame's `<h1>` stays first in the body.
- **P1.** Page: white; content column max 480 px, centred; padding 40 top / 24 sides / 32 bottom; everything `text-align: center`; system font stack (no web font). Readable at 390 px (rendered 390x844) and at 320 px (rendered 320x568: the link page then scrolls by about 36 px; nothing is cut).
- **P2.** Eyebrow h1 "Datasec printer sign-in": 15 px, weight 600, #475569, top of page.
- **P3.** One primary action per screen: the link page's "Sign in with Microsoft" is the only button: full width of the column (342 px at 390), 52 px high, radius 10, fill #0075AD, label 17 px 600 white, vertically centred in the button (fixes the low label: `.ph .ph-btn` outranks `.v1 button`); placed at the foot of the screen (flex column; measured y 760-812 of 844). Pressed: #0D293C; focus 3 px #0D293C outline.
- **P4.** Link page markup: `<div class="ph-main"><div class="ph-badge">{printer svg}</div><p class="ph-lbl">Printer:</p><p class="ph-name">{name}</p><p class="ph-sub">Location: {location}</p><p class="ph-note">{MobileWarning}</p></div><form class="ph-act" method="post"><button class="ph-btn" type="submit">Sign in with Microsoft</button></form>`. Name 28 px bold (the large heading); label 15 px #475569; location 17 px #475569; badge 72 px circle #E5F3FA with a 40 px icon; the safety text in a #F1F5F9 panel, radius 12, padding 16/20, 16 px #0D293C, 32 px below the location. With no name or no location the line is left out (as now).
- **P5.** Number page: `<div class="ph-main"><p class="ph-ask">{MobileTapNumber}</p><p class="ph-num">NN</p><p class="ph-sub">Printer: {name}</p></div><p class="ph-note">{MobileNumberWarning}</p>`. Ask 22 px bold; the number 72 px bold #0075AD in a 176x128 box with a 3 px #0075AD outline, radius 16, transparent inside (the same look as the printer's boxes: the visual cue to match); the warning panel at the foot.
- **P6.** Ended / not finished: `<div class="ph-main ph-mid"><div class="ph-badge ph-badge-w">{ended svg}</div><p class="ph-head">{first sentence}</p><p class="ph-sub">{second sentence}</p></div>`; group vertically centred; heading 24 px bold; second line 17 px #475569.
- **P-W2.** Wording: the same words; "This sign-in link has ended." / "Start again at the printer." and "Sign-in did not finish." / "Start again at the printer." become two strings each (two HubText values), and "Printer:" is drawn as its own line above the name (it is already its own HubText). No text added or removed.
- **P7.** No Microsoft logo, trademark artwork or product name beyond the existing button text "Sign in with Microsoft"; icons are our own simple line drawings.

## 6. The CSS (append as one part of the stylesheet; `redesign.css`, sha256 322e0a674b72d2417a4c70ed386cdf2c782b7adc69c85e013478fdb0e63b2460)
```css
/* ---------- phone sign-in, printer side: one white stage over the content area (.ps-*); px only, no flex, ES5-era CSS ---------- */
.ps { position: absolute; left: 0; top: 0; right: 0; bottom: 0; background-color: #FFFFFF; text-align: center; /* bg:#FFFFFF */ }
.ps-in { position: absolute; left: 0; right: 0; top: 0; }
.ps-q { font-size: 28px; line-height: 36px; font-weight: bold; color: #0D293C; padding: 0 16px; /* bg:#FFFFFF */ }
.ps-nums { margin: 32px 0 0 0; padding: 0; white-space: nowrap; }
.ps-num { display: inline-block; vertical-align: top; -webkit-box-sizing: border-box; box-sizing: border-box; -webkit-appearance: none; width: 160px; height: 120px; line-height: 114px; margin: 0 20px; padding: 0; border: 3px solid #0075AD; border-radius: 12px; background-color: transparent; color: #0075AD; font-family: sans-serif; font-size: 56px; font-weight: bold; text-align: center; /* nontext bg:#FFFFFF */ }
.ps-num:active, .ps-num.is-pressed { background-color: #E5F3FA; /* bg:#E5F3FA */ }
.ps-num:focus { outline: 3px solid #0D293C; outline-offset: 3px; /* nontext bg:#FFFFFF */ }
.ps-num[disabled] { border-color: #475569; color: #475569; /* bg:#FFFFFF */ }
.ps-hint { margin: 32px 0 0 0; padding: 0 16px; font-size: 18px; line-height: 24px; color: #475569; /* bg:#FFFFFF */ }
.ps-match .ps-in { top: 68px; }
.p-c .ps-match .ps-in { top: 2px; }
.p-l .ps-match .ps-in { top: 129px; }
.p-c .ps-q { font-size: 18px; line-height: 22px; }
.p-c .ps-nums { margin: 8px 0 0 0; }
.p-c .ps-num { width: 112px; height: 64px; line-height: 58px; margin: 0 12px; border-radius: 10px; font-size: 34px; }
.p-c .ps-hint { margin: 8px 0 0 0; font-size: 14px; line-height: 18px; }
.p-l .ps-q { font-size: 32px; line-height: 40px; }
.p-l .ps-nums { margin: 40px 0 0 0; }
.p-l .ps-num { width: 200px; height: 150px; line-height: 144px; margin: 0 24px; border-radius: 14px; font-size: 72px; }
.p-l .ps-hint { margin: 40px 0 0 0; font-size: 20px; line-height: 28px; }
.btn.ps-sec { border: 2px solid #475569; background-color: #FFFFFF; color: #0D293C; /* nontext bg:#FFFFFF */ }

/* the QR page: the code and its steps side by side, centred as one group */
.ps-qrp .ps-in { top: 55px; }
.p-c .ps-qrp .ps-in { top: 17px; }
.p-l .ps-qrp .ps-in { top: 120px; }
.ps-qr { display: inline-block; vertical-align: middle; width: 270px; height: 270px; }
.ps-qr img { display: block; width: 270px; height: 270px; }
.p-c .ps-qr, .p-c .ps-qr img { width: 90px; height: 90px; }
.p-l .ps-qr, .p-l .ps-qr img { width: 315px; height: 315px; }
.ps-steps { display: inline-block; vertical-align: middle; width: 300px; margin: 0 0 0 40px; text-align: left; }
.p-c .ps-steps { width: 300px; margin: 0 0 0 20px; }
.p-l .ps-steps { width: 420px; margin: 0 0 0 56px; }
.ps-s1 { font-size: 20px; line-height: 28px; font-weight: bold; color: #0D293C; /* bg:#FFFFFF */ }
.ps-s2 { margin: 16px 0 0 0; font-size: 18px; line-height: 26px; color: #0D293C; /* bg:#FFFFFF */ }
.ps-life { margin: 16px 0 0 0; font-size: 16px; line-height: 22px; color: #475569; /* bg:#FFFFFF */ }
.p-c .ps-s1 { font-size: 15px; line-height: 19px; }
.p-c .ps-s2 { margin: 6px 0 0 0; font-size: 14px; line-height: 18px; }
.p-c .ps-life { margin: 6px 0 0 0; font-size: 14px; line-height: 18px; }
.p-l .ps-s1 { font-size: 24px; line-height: 32px; }
.p-l .ps-s2 { margin: 20px 0 0 0; font-size: 20px; line-height: 28px; }
.p-l .ps-life { margin: 20px 0 0 0; font-size: 18px; line-height: 26px; }

/* the ended page: a mark, the end in words, how to start again; centred */
.ps-end .ps-in { top: 110px; }
.p-c .ps-end .ps-in { top: 26px; }
.p-l .ps-end .ps-in { top: 168px; }
.ps-ico { display: inline-block; -webkit-box-sizing: border-box; box-sizing: border-box; width: 64px; height: 64px; line-height: 58px; border: 3px solid #B42318; border-radius: 32px; color: #B42318; font-size: 36px; font-weight: bold; text-align: center; margin: 0 0 24px 0; /* bg:#FFFFFF */ }
.p-c .ps-ico { display: none; }
.ps-h { font-size: 26px; line-height: 34px; font-weight: bold; color: #0D293C; padding: 0 16px; /* bg:#FFFFFF */ }
.ps-p { margin: 12px 0 0 0; padding: 0 16px; font-size: 18px; line-height: 26px; color: #475569; /* bg:#FFFFFF */ }
.p-c .ps-h { font-size: 20px; line-height: 26px; }
.p-c .ps-p { margin: 8px 0 0 0; font-size: 16px; line-height: 22px; }
.p-l .ps-h { font-size: 30px; line-height: 38px; }
.p-l .ps-p { font-size: 20px; line-height: 28px; }

/* ---------- phone sign-in, phone side: the body carries "v1 ph" (phone pages only; no other page writes ph) ---------- */
.v1.ph { -webkit-box-sizing: border-box; box-sizing: border-box; display: -webkit-box; display: -webkit-flex; display: flex; -webkit-flex-direction: column; flex-direction: column; min-height: 100vh; max-width: 480px; margin: 0 auto; padding: 40px 24px 32px 24px; background-color: #FFFFFF; color: #0D293C; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; font-size: 17px; line-height: 1.45; text-align: center; -webkit-text-size-adjust: 100%; /* bg:#FFFFFF */ }
.v1.ph h1 { margin: 0; font-size: 15px; line-height: 20px; font-weight: 600; letter-spacing: 0.02em; color: #475569; /* bg:#FFFFFF */ }
.ph-main { -webkit-flex: 1 0 auto; flex: 1 0 auto; padding: 40px 0 24px 0; }
.ph-mid { display: -webkit-flex; display: flex; -webkit-flex-direction: column; flex-direction: column; -webkit-justify-content: center; justify-content: center; padding: 0 0 80px 0; }
.ph-badge { width: 72px; height: 72px; margin: 0 auto 24px auto; border-radius: 36px; background-color: #E5F3FA; }
.ph-badge svg { display: block; width: 40px; height: 40px; margin: 16px auto 0 auto; }
.ph-badge-w { background-color: #F1F5F9; }
.ph-lbl { margin: 0; font-size: 15px; line-height: 20px; color: #475569; /* bg:#FFFFFF */ }
.ph-name { margin: 4px 0 0 0; font-size: 28px; line-height: 34px; font-weight: 700; color: #0D293C; overflow-wrap: break-word; /* bg:#FFFFFF */ }
.ph-sub { margin: 12px 0 0 0; font-size: 17px; line-height: 24px; color: #475569; /* bg:#FFFFFF */ }
.ph-note { margin: 32px 0 0 0; padding: 16px 20px; border-radius: 12px; background-color: #F1F5F9; font-size: 16px; line-height: 23px; color: #0D293C; text-align: center; /* bg:#F1F5F9 */ }
.ph-ask { margin: 0; font-size: 22px; line-height: 28px; font-weight: 700; color: #0D293C; /* bg:#FFFFFF */ }
.ph-num { -webkit-box-sizing: border-box; box-sizing: border-box; width: 176px; height: 128px; margin: 28px auto 0 auto; border: 3px solid #0075AD; border-radius: 16px; background-color: transparent; color: #0075AD; font-size: 72px; line-height: 122px; font-weight: 700; letter-spacing: 0.02em; font-variant-numeric: tabular-nums; /* bg:#FFFFFF */ }
.ph-head { margin: 0; font-size: 24px; line-height: 30px; font-weight: 700; color: #0D293C; /* bg:#FFFFFF */ }
.ph-act { margin: 0; }
.ph .ph-btn { display: block; -webkit-box-sizing: border-box; box-sizing: border-box; -webkit-appearance: none; width: 100%; min-height: 52px; height: 52px; margin: 0; padding: 0 16px; border: 2px solid #0075AD; border-radius: 10px; background-color: #0075AD; color: #FFFFFF; font-family: inherit; font-size: 17px; line-height: 48px; font-weight: 600; text-align: center; /* nontext bg:#FFFFFF */ }
.ph .ph-btn:active { background-color: #0D293C; border-color: #0D293C; /* bg:#0D293C */ }
.ph .ph-btn:focus { outline: 3px solid #0D293C; outline-offset: 3px; /* nontext bg:#FFFFFF */ }
.ph .ph-btn[disabled] { background-color: #475569; border-color: #475569; /* bg:#475569 */ }
```

## 7. Gate checks a build seat can run
1. Render the seven screens at 800x600, 480x272 (and 1280x800) and 390x844 by the iframe-and-crop method; compare with the PNGs in scratch `png/`.
2. In each printer page: computed `background-color` of `.ps-num` = `rgba(0, 0, 0, 0)`, `border-top-color` = `rgb(0, 117, 173)`, `color` = `rgb(0, 117, 173)`; box sizes and gaps per M2; left gap = right gap per M3; 0 elements outside `.cnt`.
3. Decode the QR picture at every profile (CoreImage) = the link.
4. Serve each page with its real CSP header: 0 violations.
5. `grep` the other renderers for `ps-`/`ph-` = none; the rendered bytes of ErrorPage, SignOutPage, LauncherPage, SignInPromptPage, LinkBadgePage, ConfirmingPage and the OneDrive pages are unchanged apart from the longer stylesheet they link.
6. Every page stays under `PanelFrame.PageBudget` (65536 bytes); the stylesheet grows by 7479 bytes.
