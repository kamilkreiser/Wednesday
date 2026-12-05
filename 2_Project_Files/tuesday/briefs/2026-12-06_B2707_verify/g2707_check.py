#!/usr/bin/env python3
"""Gate B2707 byte check (read-only: opens project files with 'rb' only)."""
import hashlib, re, sys

KIT = '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2706B_SEAT-X302_oxpd2-documents-378-review-findings.md'
P = '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/'
DATE = '2026-12-06'

def rd(p):
    with open(p, 'rb') as f:
        return f.read()

kit = rd(KIT).decode('utf-8')
texts = {}
for m in re.finditer(r'```\n\[\[TEXT (\w+)\]\]\n(.*?)\n```', kit, re.S):
    texts[m.group(1)] = m.group(2)
table = {}
for m in re.finditer(r'^\| (\w+) \| (\d+) \| (\d+) \| `([0-9a-f]{64})` \|', kit, re.M):
    table[m.group(1)] = (int(m.group(2)), int(m.group(3)), m.group(4))
print('texts parsed', sorted(texts), 'table rows', sorted(table))
for k, t in texts.items():
    ch, ln, sh = table[k]
    got = (len(t), t.count('\n') + 1, hashlib.sha256(t.encode()).hexdigest())
    print(f'FROZEN {k}: chars {got[0]}={ch} lines {got[1]}={ln} sha {got[2]==sh} fills {t.count("<<WRITE-DATE>>")}')
F = {k: v.replace('<<WRITE-DATE>>', DATE).encode('ascii') for k, v in texts.items()}

def lines(b):
    assert b.endswith(b'\n')
    return b[:-1].split(b'\n')

def report(name, old, new, expect_changed, built):
    ok = True
    for i, (a, b) in enumerate(zip(old, new)):
        n = i + 1
        if n in expect_changed:
            continue
        if a != b:
            print(f'  {name}: UNEXPECTED change at line {n}'); ok = False
    if len(new) != len(built) or new != built:
        # compare built full content
        diffs = [i+1 for i, (a, b) in enumerate(zip(new, built)) if a != b]
        print(f'  {name}: built != live; lens {len(new)} {len(built)}; first diffs {diffs[:5]}'); ok = False
    print(f'{name}: rebuilt from pre-1206b + frozen texts == live: {ok and new == built}; lines {len(old)} -> {len(new)}')
    return ok

def hi(b):
    return [x for x in b if x > 126]

res = {}
# 02
o = lines(rd(P + 'Design/02_architecture.pre-1206b.md')); n = lines(rd(P + 'Design/02_architecture.md'))
b = list(o)
b[612] = o[612] + b' ' + F['L613X']
b += [b'', F['CL02B']]
print('02:613 old is prefix of new:', n[612].startswith(o[612]), '| sep after old:', repr(n[612][len(o[612]):len(o[612])+1]))
report('02', o, n, {613}, b)
print('02 added bytes >126:', len(hi(n[612][len(o[612]):])), '| old line >126:', len(hi(o[612])), 'new line >126:', len(hi(n[612])))
print('02 file ends LF:', rd(P + 'Design/02_architecture.md').endswith(b'\n'))
# 03
o = lines(rd(P + 'Design/03_plan-of-attack-and-build.pre-1206b.md')); n = lines(rd(P + 'Design/03_plan-of-attack-and-build.md'))
anchor = b'and this pass does not change what the list says of them.'
print('03:247 anchor count old', o[246].count(anchor))
i = o[246].index(anchor) + len(anchor)
b = list(o)
b[246] = o[246][:i] + b' ' + F['E31B'] + o[246][i:]
b += [b'', F['CL03B']]
report('03', o, n, {247}, b)
print('03:247 old text kept (old == new minus inserted):', n[246].replace(b' ' + F['E31B'], b'', 1) == o[246])
print('03:247 owed item 353 passage kept:', b'**Amended by the documents pass of 2026-12-06 (owed item 353):**' in n[246])
print('03:247 bytes >127 old', len(hi(o[246])), 'new', len(hi(n[246])), 'same seq', hi(o[246]) == hi(n[246]))
print('03 file ends LF:', rd(P + 'Design/03_plan-of-attack-and-build.md').endswith(b'\n'))
# matrix
o = lines(rd(P + 'Registers/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.pre-1206b.md')); n = lines(rd(P + 'Registers/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.md'))
def cells(l):
    return l.split(b' | ')
c118o, c118n = o[117].split(b'|'), n[117].split(b'|')
c258o, c258n = o[257].split(b'|'), n[257].split(b'|')
print('matrix 118 cells (pipe split) old', len(c118o) - 2, 'new', len(c118n) - 2, '| 258 old', len(c258o) - 2, 'new', len(c258n) - 2)
b = list(o)
c = o[117].split(b'|'); old_disp = c[11].strip(); c[11] = b' ruled: C-143 answer 8 '; b[117] = b'|'.join(c)
c = o[257].split(b'|'); old_stat = c[9].strip(); c[9] = b' ruled (C-143 answer 8) '; b[257] = b'|'.join(c)
b[279] = o[279].replace(b'ruled 12, ruled in part 2, open 9', b'ruled 13, ruled in part 1, open 9')
b += [b'', b'## 6. Amendments', b'', F['MX6']]
report('matrix', o, n, {118, 258, 280}, b)
mx6 = F['MX6']
print('MX6 quotes old row-97 cell whole:', (b'"' + old_disp + b'"') in mx6, '| old DR-12 status whole:', (b'"' + old_stat + b'"') in mx6)
print('matrix any byte >126 in new file:', len(hi(rd(P + 'Registers/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.md'))))
# register
o = lines(rd(P + 'Registers/DEVIATION-REGISTER_DRAFT.pre-1206b.md')); n = lines(rd(P + 'Registers/DEVIATION-REGISTER_DRAFT.md'))
print('register 33 `02:81` old', o[32].count(b'`02:81`'), 'new', n[32].count(b'`02:81`'), '| `02:82` old', o[32].count(b'`02:82`'), 'new', n[32].count(b'`02:82`'))
b = list(o)
b[32] = o[32].replace(b'`02:81`', b'`02:82`')
b += [b'', ('## Correction, %s (documents pass)' % DATE).encode(), b'', F['REGC']]
report('register', o, n, {33}, b)
print('register 33 cells old', o[32].count(b'|'), 'new', n[32].count(b'|'))
# all added texts
allb = b''.join(F.values())
print('added texts max byte', max(allb), 'any >126', any(x > 126 for x in allb), '| any | in texts', b'|' in allb)
# negative control: a planted 1-byte change is detected by the same compare
o2 = lines(rd(P + 'Design/02_architecture.pre-1206b.md'))
n2 = list(lines(rd(P + 'Design/02_architecture.md'))); n2[99] = n2[99] + b'x'
print('NEG CONTROL planted change at 02:100 detected:', any(a != c for a, c in zip(o2[:612], n2[:612])))
