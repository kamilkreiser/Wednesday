"""book.py <stage dir>: book.html (cover + one real-size page per profile size), printed to PDF by headless Chrome."""
import html as H, os, sys

ST = sys.argv[1]
E = H.escape
PROF = [
    # res, rules, mm/px, panel mm, qr scale, qr px, orientation, landed note
    ('480x272', 'Compact (body p-c)', 0.1980, '95.0 x 53.8', 4, 148, 'portrait'),
    ('800x600', 'Standard (body p-s); the M577, the reference panel', 0.2032, '162.6 x 121.9', 6, 222, 'portrait'),
    ('1024x768', 'Standard on the HD panel (body p-s p-h)', 0.1588, '162.6 x 121.9', 8, 296, 'portrait'),
    ('1280x800', 'Large (body p-l)', 0.1700, '217.5 x 136.0', 7, 259, 'landscape'),
]
LANDED_NOTE = {
    '480x272': 'Landed today at this size: the card runs to 500 px in a content area that ends at 216 px. The QR is cut off; step 2, the code and the moves-on line are not on the panel at all (probe: 7 elements clipped).',
    '800x600': 'Landed today at this size: everything shows; the card ends 2 px under the content area, so its bottom border is cut (probe).',
    '1024x768': 'Landed today: main has three profiles (Compact, Standard, Large); which one serves a 1024 x 768 panel was not read for this design, so no landed render is shown.',
    '1280x800': 'Landed today at this size: everything shows, stacked in one card at the left with the QR at 222 px (37.7 mm); the right half of the panel is empty.',
}
CHANGES = [
    'Two cards, one per step: step 1 holds its line and the address; step 2 holds its line and the code. Landed: one card with everything stacked, the QR between the address and step 2.',
    'The QR code sits in its own column beside the steps (the design system\'s two-column layout and its preview box), so the steps and the code stay at the top of the panel. On the 480 x 272 panel the QR sits left of the steps.',
    'The QR is sized per panel so that it is about the M577\'s 45 mm wherever it fits: 6 px a module on 800 x 600 (45.1 mm, as landed), 8 px on 1024 x 768 (47.0 mm), 7 px on 1280 x 800 (44.0 mm). On 480 x 272 it is 4 px a module (29.3 mm), the largest that fits. Landed: 6 px a module at every size (QrScale = 6).',
    'The moves-on line moves into the footer beside Continue (480 x 272: under the steps, where the footer has no room); Continue moves to the footer\'s right, the shell\'s action place. Landed: Continue at the footer\'s left, the line inside the card.',
    'On 480 x 272 only: the context bar is not drawn (content from 44 px, the design system\'s cnt-full) and the page title takes the header\'s place; the address shows in 16 px bold and the step lines in 14 px. This is what lets the whole page fit; landed, it does not.',
    'The Printer\'s own Home/Back bar reserve is labelled as on every v2 page (40 px, height UNMEASURED; not on Compact).',
]
SAME = 'Unchanged: every word (HubStrings.cs at main 3db58c93: the title, the two steps, the moves-on line, Continue), the address and the code, the QR symbol (level M, version 3 for this address, a quiet zone of 4 modules), the five-second refresh and the keep-alive script, the header with no control, the nine colours and the design system\'s type and controls. Nothing new is added: the landed page shows no risk line and no time line (the code\'s end time is held, not shown), so neither does this design.'
OPEN = [
    'The QR\'s millimetres on every panel are UNMEASURED (nominal diagonals; one page pixel per panel pixel), and whether a phone reads it off a real panel is UNMEASURED. On 480 x 272 the code is 29.3 mm with 0.79 mm modules.',
    'The code is drawn in the design system\'s section type (20 px bold, 22 px on Large). A typeface that tells 0 from O and 1 from I would need a type rule the design system does not have (the device code\'s alphabet is not read here).',
    'Per-profile QR scale needs a change to PhoneSignInPage (QrScale is one constant today); that is the later restyle build lane, not this design.',
    'The three ended pages (cancelled, expired, did not work) are not redrawn here: one card with a heading and one line, which already fits every size.',
]


def li(xs):
    return ''.join('<li>%s</li>' % E(x) for x in xs)


def ruler(mm):
    t = []
    for i in range(0, int(mm) + 1):
        h = 4 if i % 10 == 0 else (2.5 if i % 5 == 0 else 1.5)
        t.append('<div class="ht" style="left:%dmm;height:%.1fmm"></div>' % (i, h))
        if i % 10 == 0:
            t.append('<div class="hl" style="left:%dmm">%s</div>' % (i, '0 mm' if i == 0 else i))
    return '<div class="hr" style="width:%dmm">%s</div>' % (mm, ''.join(t))


css = '''@page { size: A4 portrait; margin: 10mm; }
@page land { size: A4 landscape; margin: 10mm; }
body { margin: 0; font-family: sans-serif; font-size: 9pt; color: #0D293C; background-color: #FFFFFF; }
h1 { font-size: 15pt; margin: 0 0 2mm 0; } h2 { font-size: 11pt; margin: 3mm 0 1.5mm 0; }
p, li { line-height: 1.3; margin: 0 0 1.2mm 0; } ul { margin: 0 0 1mm 0; padding-left: 5mm; }
.lab { background-color: #0D293C; color: #FFFFFF; font-weight: bold; padding: 1.2mm 2mm; margin: 0 0 3mm 0; }
.pg { break-before: page; } .land { page: land; break-before: page; }
.hr { position: relative; height: 7mm; margin: 2mm 0 1mm 0; border-bottom: 0.3mm solid #0D293C; }
.ht { position: absolute; bottom: 0; width: 0; border-left: 0.2mm solid #0D293C; }
.hl { position: absolute; top: 0; font-size: 2.6mm; line-height: 1; white-space: nowrap; }
.pn { display: block; border: 0.2mm solid #475569; }
.th { display: inline-block; vertical-align: top; width: 60mm; margin: 0 2mm 0 0; font-size: 7.5pt; }
.th img { display: block; width: 58mm; border: 0.2mm solid #475569; margin: 0 0 1mm 0; }
table { border-collapse: collapse; font-size: 8pt; margin: 1mm 0; } td, th { border: 0.2mm solid #475569; padding: 0.6mm 1.5mm; text-align: left; vertical-align: top; }
.sm { font-size: 8pt; color: #475569; }'''

b = ['<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>OXPd phone sign-in screen v2 design (proposal)</title><style>%s</style></head><body>' % css]
b.append('<p class="lab">SIMULATOR: not a printer panel. A proposal for approval; nothing here is built or measured on a device.</p>')
b.append('<h1>The phone sign-in screen on the v2 design (proposal), 8 December 2026</h1>')
b.append('<p>The phone sign-in page landed in PR 223 in the current style ("Land it now, restyle later"). This is its v2 design on the approved Embedded Design System v1.0, at the four panel sizes of Panel Screens v2, for your approval before the restyle is built. One page per size follows, each at real size when printed at 100 per cent on A4.</p>')
b.append('<h2>What changed from the landed page</h2><ul>%s</ul>' % li(CHANGES))
b.append('<h2>What did not change</h2><p>%s</p>' % E(SAME))
b.append('<p>Typeface: the design system sets <b>sans-serif</b> and no web font (ds.css, "no web font"), so HP Forma DJR Office is not used here.</p>')
b.append('<h2>Landed today (renders of the landed markup, not to scale)</h2>')
for res in ('480x272', '800x600', '1280x800'):
    b.append('<div class="th"><img src="evidence/landed-png/r%s-landed.png">%s px: %s</div>' % (res, res.replace('x', ' x '), E({'480x272': 'step 2 and the code are cut off', '800x600': 'fits; card border cut by 2 px', '1280x800': 'fits; right half empty'}[res])))
b.append('<h2>Open points</h2><ul>%s</ul>' % li(OPEN))
b.append('<p class="sm">Sources: main 3db58c93 Hub/PhoneSignInPage.cs, QrCode.cs, QrPng.cs, HubFrame.cs, HubStrings.cs (read by GitHub GET); Panel_Screens_v2 prototype ds.css and rs.css (byte copies), H1 at each size as the reference screens. Synthetic code K7QM2XPRD; the address is the one the landed tests use. Every QR here was read back by the macOS QR detector to that address.</p>')

for res, rules, mmpx, panel, scale, qpx, orient in PROF:
    w, h = (int(x) for x in res.split('x'))
    wmm, hmm = w * mmpx, h * mmpx
    b.append('<div class="%s">' % ('land' if orient == 'landscape' else 'pg'))
    b.append('<p class="lab">SIMULATOR: not a printer panel. A proposal for approval.</p>')
    b.append('<h1>%s px: the phone sign-in screen, v2</h1>' % res.replace('x', ' x '))
    b.append('<p>%s. Panel %s mm at %.4f mm a pixel. QR: %d px a module, %d px = %.1f mm. Smallest text 14 px = %.2f mm; smallest target %d px = %.2f mm.</p>' % (E(rules), panel, mmpx, scale, qpx, qpx * mmpx, 14 * mmpx, 48 if w == 1280 else 44, (48 if w == 1280 else 44) * mmpx))
    if orient == 'portrait':
        b.append('<p class="sm">%s</p>' % E(LANDED_NOTE[res]))
    b.append(ruler(int(wmm)))
    b.append('<img class="pn" src="png/r%s-PH.png" style="width:%.2fmm;height:%.2fmm">' % (res, wmm, hmm))
    if orient == 'landscape':
        b.append('<p class="sm">%s</p>' % E(LANDED_NOTE[res]))
    b.append('</div>')
b.append('</body></html>\n')
open(os.path.join(ST, 'book.html'), 'w').write(''.join(b))
