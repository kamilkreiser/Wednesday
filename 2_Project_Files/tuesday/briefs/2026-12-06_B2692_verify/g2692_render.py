import re, sys, difflib
S = '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s442/g2692/'
KIT = '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2687B_SEAT-X293_oxpd2-documents-353-f18-design-system.md'
kit = open(KIT, encoding='utf-8').read()
T = {m.group(1): m.group(2).replace('<<WRITE-DATE>>', '2026-12-06') for m in re.finditer(r'```\n\[\[TEXT (\w+)\]\]\n(.*?)\n```', kit, re.S)}

def norm(s):
    s = s.replace('**', '').replace('`', '')
    s = s.replace('’', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).strip()

def nospace(s):
    return re.sub(r'\s+', '', norm(s))

where = {'02': ['F18C5', 'L613', 'CL02'], '03': ['E31A', 'W313T', 'CL03']}
names = {'02': '02_architecture', '03': '03_plan-of-attack-and-build'}
for d, keys in where.items():
    for kind, suf in [('docx', '.docx.txt'), ('pdf', '.txt')]:
        new = open(S + names[d] + suf, encoding='utf-8').read()
        old = open(S + names[d] + '.pre-1206' + suf, encoding='utf-8').read()
        nn, on = nospace(new), nospace(old)
        for k in keys:
            t = nospace(T[k])
            print(f'{d} {kind:4} {k:6} new-whole {nn.count(t)} old-whole {on.count(t)}', end='')
            if nn.count(t) == 0:
                # sentence chunks
                parts = [p for p in re.split(r'(?<=[.;:])', norm(T[k])) if len(p.strip()) > 15]
                hit = sum(1 for p in parts if nospace(p) in nn)
                print(f' | chunks {hit}/{len(parts)}', end='')
                miss = [p for p in parts if nospace(p) not in nn]
                for m in miss[:3]:
                    print('\n      MISS:', m[:120], end='')
            print()
# word-level diff old vs new render text
for d in ['02', '03']:
    for kind, suf in [('docx', '.docx.txt'), ('pdf', '.txt')]:
        new = norm(open(S + names[d] + suf, encoding='utf-8').read()).split(' ')
        old = norm(open(S + names[d] + '.pre-1206' + suf, encoding='utf-8').read()).split(' ')
        sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
        ops = [o for o in sm.get_opcodes() if o[0] != 'equal']
        ins = sum(j2 - j1 for t, i1, i2, j1, j2 in ops if t in ('insert', 'replace'))
        dele = sum(i2 - i1 for t, i1, i2, j1, j2 in ops if t in ('delete', 'replace'))
        with open(S + f'worddiff_{d}_{kind}.txt', 'w') as f:
            for t, i1, i2, j1, j2 in ops:
                f.write(f'{t} old[{i1}:{i2}] new[{j1}:{j2}]\n  - {" ".join(old[i1:i2])[:600]}\n  + {" ".join(new[j1:j2])[:600]}\n')
        print(f'WORDDIFF {d} {kind}: old words {len(old)} new {len(new)}; non-equal ops {len(ops)}; words deleted {dele}, inserted {ins}')
