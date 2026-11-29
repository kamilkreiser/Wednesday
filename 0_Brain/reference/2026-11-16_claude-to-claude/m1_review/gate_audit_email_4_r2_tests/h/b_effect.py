# B: per mutant and corpus, inputs where the mutant SHOWS a byte the head masks (a byte covered by the head's `find`
# spans on the clean text and not by the mutant's), and inputs where it masks MORE; first example of each.
# usage: b_effect.py <corpus> <mutant>...
import sys
C = '/private/tmp/claude-501/qae4r2/corp/'; cor = sys.argv[1]
def cov(sp):
    s = set()
    for x in sp.split(b','):
        if x: a, b = map(int, x.split(b'-')); s.update(range(a, b))
    return s
H = open(C + '%s.ph.out' % cor, 'rb').read().split(b'\n')
for m in sys.argv[2:]:
    try: M = open(C + '%s.h_%s.out' % (cor, m), 'rb').read().split(b'\n')
    except FileNotFoundError: print(m, cor, 'NO OUTPUT'); continue
    assert len(M) == len(H)
    shows = more = diff = 0; ex_s = ex_m = None
    for h, x in zip(H, M):
        if h == x: continue
        diff += 1; hf, xf = h.split(b'\t'), x.split(b'\t')
        hc, xc = cov(hf[0]) | cov(hf[1]), cov(xf[0]) | cov(xf[1])
        clean = bytes.fromhex(hf[4].decode())
        if hc - xc or hf[7] != xf[7] and not (hc - xc) and len(bytes.fromhex(xf[7].decode())) > len(bytes.fromhex(hf[7].decode())) and False: pass
        if hc - xc:
            shows += 1
            if ex_s is None: ex_s = (clean.decode('utf-8', 'replace')[:90], bytes.fromhex(hf[7].decode()).decode()[:90], bytes.fromhex(xf[7].decode()).decode()[:90])
        elif xc - hc:
            more += 1
            if ex_m is None: ex_m = (clean.decode('utf-8', 'replace')[:90], bytes.fromhex(hf[7].decode()).decode()[:90], bytes.fromhex(xf[7].decode()).decode()[:90])
    print('%-14s %s: inputs %d differ %d | shows a byte the head masks %d | masks more %d' % (m, cor, len([1 for l in H if l]), diff, shows, more))
    if ex_s: print('    first shown: %r head %r mutant %r' % ex_s)
    if ex_m: print('    first masks-more: %r head %r mutant %r' % ex_m)
