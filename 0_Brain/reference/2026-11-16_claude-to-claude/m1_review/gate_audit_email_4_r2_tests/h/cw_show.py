# show cw inputs: label | input | preview at each given tag | emails spans. usage: cw_show.py <tag>...
import sys
C = '/private/tmp/claude-501/qae4r2/corp/'
lab = open(C + 'cw.lab').read().split('\n'); inp = open(C + 'cw.hex').read().split('\n')
outs = {t: open(C + 'cw.%s.out' % t, 'rb').read().split(b'\n') for t in sys.argv[1:]}
for i, l in enumerate(lab):
    if not l: continue
    t = bytes.fromhex(inp[i]).decode()
    row = [l, repr(t)]
    for tg, o in outs.items():
        f = o[i].split(b'\t'); pv = bytes.fromhex(f[7].decode()).decode()
        row.append('%s=%s%s [%s]' % (tg, 'KEPT' if pv == t else repr(pv), '', f[2].decode()))
    print(' | '.join(row))
