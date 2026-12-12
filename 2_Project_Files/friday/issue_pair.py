#!/usr/bin/python3
"""Issue a check pair: assert both refs on origin, fill the two tokens, refuse an existing issued name.
usage: issue_pair.py <brief FINAL> <brief issued> <AB FINAL> <AB issued> <lane ref> <lane sha> <main sha>
"""
import subprocess, sys, os, hashlib, datetime

bf, bi, af, ai, ref, nsha, msha = sys.argv[1:8]
R = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
for p in (bi, ai):
    if os.path.exists(p):
        sys.exit('REFUSED: issued name exists: ' + p)
t0 = datetime.datetime.now()
out = subprocess.run(['git', '-C', R, 'ls-remote', 'origin', 'refs/heads/' + ref, 'refs/heads/main'],
                     capture_output=True, text=True)
t1 = datetime.datetime.now()
if out.returncode != 0:
    sys.exit('REFUSED: ls-remote rc %d: %s' % (out.returncode, out.stderr.strip()))
got = {}
for line in out.stdout.splitlines():
    sha, name = line.split('\t')
    got[name] = sha
if got.get('refs/heads/' + ref) != nsha:
    sys.exit('REFUSED: %s on origin is %r, expected %s' % (ref, got.get('refs/heads/' + ref), nsha))
if got.get('refs/heads/main') != msha:
    sys.exit('REFUSED: main on origin is %r, expected %s' % (got.get('refs/heads/main'), msha))
hhmm = t1.strftime('%H:%M')
lsline = '%s to %s AEDT: `%s` = `%s`, `main` = `%s`' % (
    t0.strftime('%H:%M:%S'), t1.strftime('%H:%M:%S'), ref, nsha, msha)
TT, LT = '<HH:MM>', '@@LSREMOTE-LINE@@'
b = open(bf, encoding='utf-8').read()
a = open(af, encoding='utf-8').read()
counts = (b.count(TT), b.count(LT), a.count(TT), a.count(LT))
if counts != (1, 1, 1, 0):
    sys.exit('REFUSED: token counts (brief time, brief lsremote, AB time, AB lsremote) = %r, expected (1, 1, 1, 0)' % (counts,))
if not b.splitlines()[0].count(TT) == 1 or not a.splitlines()[0].count(TT) == 1:
    sys.exit('REFUSED: the time token is not on line 1 of both files')
b2 = b.replace(TT, hhmm).replace(LT, lsline)
a2 = a.replace(TT, hhmm)
for txt in (b2, a2):
    if TT in txt or '@@' in txt:
        sys.exit('REFUSED: a token is left after the fill')
for p, txt in ((bi, b2), (ai, a2)):
    with open(p, 'x', encoding='utf-8') as f:
        f.write(txt)
    raw = open(p, 'rb').read()
    print('ISSUED %s | %d bytes | %d lines | sha256 %s' % (p, len(raw), raw.count(b'\n'), hashlib.sha256(raw).hexdigest()[:16]))
print('TIME ' + hhmm)
print('LSREMOTE ' + lsline)
print('STAT ' + ' ; '.join('%s born %s' % (os.path.basename(p), datetime.datetime.fromtimestamp(os.stat(p).st_birthtime).strftime('%H:%M:%S')) for p in (bi, ai)))
