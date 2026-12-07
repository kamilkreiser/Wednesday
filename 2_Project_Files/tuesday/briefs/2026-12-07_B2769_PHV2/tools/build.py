"""B2769 PHV2: the v2 design of the phone sign-in screen at the four profile sizes, plus the landed page rebuilt for a
before/after. usage: build.py <out dir> <scratch dir>"""
import base64, html as H, os, shutil, subprocess, sys

OUT, SCR = sys.argv[1], sys.argv[2]
TOOLS = os.path.dirname(os.path.abspath(__file__))
PROTO = '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Panel_Screens_v2/prototype'
sys.path.insert(0, TOOLS)
import qr  # noqa: E402

ADDRESS = 'https://microsoft.com/devicelogin'
CODE = 'K7QM2XPRD'  # synthetic

# The landed strings, verbatim from HubStrings.cs / StateStrings.cs at 3db58c93
T = {
    'app': 'Sign in',
    'title': 'Sign in with your phone',
    'scan': '1. Scan the code with the camera of your phone, or open this address on your phone:',
    'enter': '2. Enter this code and sign in with your work account:',
    'moves': 'This page moves on by itself when you have signed in. If it does not, press Continue.',
    'cont': 'Continue',
}

PROF = {
    # res: body class, width, height, diagonal note (from the v2 profiles.tsv and page captions), ppi, mm/px, qr scale
    '480x272': dict(body='p-c', w=480, h=272, ppi=128.3047, mmpx=0.1980, diag='4.3', scale=4, cap='480 x 272 px, 4.3 inch diagonal (Analysis C1, the 4.3 inch class; HP qualification groups E and F: Analysis B1). 128.3 px per inch; 0.1980 mm a pixel; the panel 95.0 x 53.8 mm; a 44 px touch target is 8.71 mm.', rules='Compact', orient='portrait'),
    '800x600': dict(body='p-s', w=800, h=600, ppi=125.0, mmpx=0.2032, diag='8.0', scale=6, cap='800 x 600 px, 8.0 inch diagonal (the M577, the reference panel; diagonal: Analysis C1, the 8 inch class). 125.0 px per inch; 0.2032 mm a pixel; the panel 162.6 x 121.9 mm; a 44 px touch target is 8.94 mm.', rules='Standard', orient='portrait'),
    '1024x768': dict(body='p-s p-h', w=1024, h=768, ppi=160.0, mmpx=0.1588, diag='8.0', scale=8, cap='1024 x 768 px, 8.0 inch diagonal (Analysis C1, the 8 inch HD class; HP qualification groups C and D: Analysis B1). 160.0 px per inch; 0.1588 mm a pixel; the panel 162.6 x 121.9 mm; a 44 px touch target is 6.99 mm.', rules='Standard on the HD panel', orient='portrait'),
    '1280x800': dict(body='p-l', w=1280, h=800, ppi=149.4492, mmpx=0.1700, diag='10.1', scale=7, cap='1280 x 800 px, 10.1 inch diagonal (Analysis C1, the 10.1 inch class; HP qualification groups A and B: Analysis B1). 149.4 px per inch; 0.1700 mm a pixel; the panel 217.5 x 136.0 mm; a 44 px touch target is 7.48 mm.', rules='Large', orient='landscape'),
}

e = H.escape


def qr_file(scale):
    v, m, M = qr.encode(ADDRESS.encode('ascii'))
    name = 'qr-s%d.png' % scale
    open(os.path.join(OUT, name), 'wb').write(qr.png(M, scale))
    return name, (len(M) + 8) * scale, v


def ruler(res, w):
    # the ruler of rs.css: same classes as the v2 pages
    import re
    css = open(os.path.join(PROTO, 'rs.css')).read()
    ticks = sorted(int(n) for n in re.findall(r'\.rs-t-%d-(\d+) ' % w, css))
    spans = []
    for t in ticks:
        lab = '0 mm' if t == 0 else str(t * 10)
        last = t == ticks[-1] and w == 800
        spans.append('<span class="rs-tk rs-t-%d-%d">%s</span>' % (w, t, '' if last else '<span class="rs-tn">%s</span>' % lab))
    return '<div class="rs-rul rs-rul-%d">%s</div>' % (w, ''.join(spans))


def v2_frame(res, p, qname, qpx):
    """The v2 screen. Only ds.css and rs.css components, plus ph.css (.ps- layout lengths, no type, no colour of its own)."""
    img = '<img class="ps-qr" src="%s" width="%d" height="%d" alt="QR code of the address">' % (qname, qpx, qpx)
    addr = e(ADDRESS)
    if p['body'] == 'p-c':
        # Compact: no context bar (cnt-full); the page title takes the header's place; QR left, the two steps right;
        # the moves-on line under the steps; Continue at the footer's right.
        return (
            '<div class="frame">\n'
            '<div class="hdr"><div class="hdr-l"><h1 class="app">%s</h1></div><div class="hdr-r"></div></div>\n'
            '<div class="cnt cnt-full"><div class="pad">'
            '<div class="ps-qc"><div class="pv">%s</div></div>'
            '<div class="ps-st">'
            '<p class="mt">%s</p><p class="tx st-w ps-v">%s</p>'
            '<p class="mt ps-s2">%s</p><p class="sect ps-v">%s</p>'
            '<p class="mt">%s</p>'
            '</div></div></div>\n'
            '<div class="ftr"><div class="ftr-l"></div><div class="ftr-r"><a class="btn" href="#">%s</a></div></div>\n'
            '<div class="nat">Printer&#39;s own Home/Back bar: 40 px reserved, height UNMEASURED (not ours)</div>\n'
            '</div>\n') % (e(T['title']), img, e(T['scan']), addr, e(T['enter']), e(CODE), e(T['moves']), e(T['cont']))
    return (
        '<div class="frame">\n'
        '<div class="hdr"><div class="hdr-l"><span class="app">%s</span></div><div class="hdr-r"></div></div>\n'
        '<div class="ctx"><div class="ctx-l"><h1 class="ttl">%s</h1></div><div class="ctx-r"></div></div>\n'
        '<div class="cnt"><div class="pad"><div class="col2a">'
        '<div class="card"><p class="tx">%s</p><p class="sect ps-v">%s</p></div>'
        '<div class="card"><p class="tx">%s</p><p class="sect ps-v">%s</p></div>'
        '</div><div class="col2b"><div class="pv ps-qp">%s</div></div></div></div>\n'
        '<div class="ftr"><div class="ftr-l"><span class="why">%s</span></div><div class="ftr-r"><a class="btn" href="#">%s</a></div></div>\n'
        '<div class="nat">Printer&#39;s own Home/Back bar: 40 px reserved, height UNMEASURED (not ours)</div>\n'
        '</div>\n') % (e(T['app']), e(T['title']), e(T['scan']), addr, e(T['enter']), e(CODE), img, e(T['moves']), e(T['cont']))


def landed_frame(res, p, qname):
    """The landed page's frame markup as PhoneSignInPage.RenderWaiting + HubFrame.Render write it (the QR at scale 6)."""
    return (
        '<div class="frame">\n'
        '<div class="hdr"><div class="hdr-l"><span class="app">%s</span></div><div class="hdr-r"></div></div>\n'
        '<div class="ctx"><div class="ctx-l"><h1 class="ttl">%s</h1></div></div>\n'
        '<div class="cnt">\n<div class="pad"><div class="card"><p class="tx">%s</p><p class="sect">%s</p>'
        '<p><img src="%s"></p><p class="tx">%s</p><p class="sect">%s</p><p class="tx">%s</p></div></div>\n</div>\n'
        '<div class="ftr"><div class="ftr-l"><a class="btn" href="#">%s</a></div><div class="ftr-r"></div></div>\n'
        '</div>\n') % (e(T['app']), e(T['title']), e(T['scan']), e(ADDRESS), qname, e(T['enter']), e(CODE), e(T['moves']), e(T['cont']))


HEAD = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=%d">\n'
        '<title>%s</title>\n<link rel="stylesheet" href="%sds.css">\n<link rel="stylesheet" href="%srs.css">\n'
        '<link rel="stylesheet" href="%sph.css">\n</head>\n<body class="%s">\n')


def page(res, p, frame, prefix=''):
    title = 'PH Phone sign-in at %s px (proposal)' % res.replace('x', ' x ')
    return (HEAD % (p['w'], title, prefix, prefix, prefix, p['body'])
            + '<div class="page">\n'
            '<p class="lab">SIMULATOR: not a printer panel. A proposal for approval; nothing here is measured on a device.</p>\n'
            '<h1 class="pt">PH Phone sign-in at %s px</h1>\n'
            '<p class="note">v2 of the landed phone sign-in page (PR 223, Hub/PhoneSignInPage.cs at main 3db58c93): the same '
            'content (the address, its QR code, the code to enter, the moves-on line, Continue) on the Embedded Design System '
            'v1.0. Synthetic code; the address is the one the landed tests use.</p>\n'
            '<p class="cap">%s</p>\n'
            '<p class="cap">Two assumptions under every millimetre, each UNMEASURED: (a) the diagonal is the nominal size of its '
            'class, not a measured active area; (b) one page pixel is one panel pixel (no device pixel ratio is measured).</p>\n'
            '<p class="cap">On a screen this page is not to scale. Print the PDF at 100 per cent for real size.</p>\n'
            '<div class="gap"></div>\n%s\n%s</div>\n</body>\n</html>\n') % (res.replace('x', ' x '), p['cap'], ruler(res, p['w']), frame)


def frame_only(res, p, frame, prefix=''):
    return HEAD % (p['w'], 'frame ' + res, prefix, prefix, prefix, p['body']) + frame + '</body>\n</html>\n'


def main():
    os.makedirs(OUT, exist_ok=True)
    for d in ('frame', 'png', 'evidence', 'landed'):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    for f in ('ds.css', 'rs.css'):
        shutil.copyfile(os.path.join(PROTO, f), os.path.join(OUT, f))
    q6 = qr_file(6)
    for res, p in PROF.items():
        qname, qpx, ver = qr_file(p['scale'])
        fr = v2_frame(res, p, qname, qpx)
        open(os.path.join(OUT, 'r%s-PH.html' % res), 'w').write(page(res, p, fr))
        fr2 = v2_frame(res, p, '../' + qname, qpx)
        open(os.path.join(OUT, 'frame', 'r%s-PH.html' % res), 'w').write(frame_only(res, p, fr2, '../'))
        if res == '1024x768':
            continue  # main has three profiles (Compact, Standard, Large); which one serves 1024 x 768 is not read here
        lf = landed_frame(res, p, '../' + q6[0])
        open(os.path.join(OUT, 'landed', 'r%s-landed.html' % res), 'w').write(frame_only(res, p, lf, '../'))
        print(res, 'qr scale', p['scale'], 'px', qpx, 'mm %.1f' % (qpx * p['mmpx']), 'version', ver)


main()
