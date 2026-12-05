#!/usr/bin/env python3
"""Gate B2707 render check: reads the placed docx/pdf (and .pre-1206b) read-only; writes only under scratch."""
import zipfile, re, subprocess, difflib, sys, html
sys.path.insert(0, '/nonexistent')
S = '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s448/g2707/'
D = '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Design/'
KIT = '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2706B_SEAT-X302_oxpd2-documents-378-review-findings.md'
kit = open(KIT, encoding='utf-8').read()
T = {m.group(1): m.group(2).replace('<<WRITE-DATE>>', '2026-12-06') for m in re.finditer(r'```\n\[\[TEXT (\w+)\]\]\n(.*?)\n```', kit, re.S)}

def norm(s):
    s = s.replace('**', '').replace('`', '')
    s = s.replace('’', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).strip()

def docx_text(p):
    x = zipfile.ZipFile(p).read('word/document.xml').decode('utf-8')
    paras = re.findall(r'<w:p[ >].*?</w:p>', x, re.S)
    out = []
    for para in paras:
        out.append(''.join(html.unescape(t) for t in re.findall(r'<w:t(?: [^>]*)?>(.*?)</w:t>', para, re.S)))
    return '\n'.join(out)

def pdf_pages(p, tag):
    o = S + 'r/' + tag + '.raw.txt'
    subprocess.run(['pdftotext', p, o], check=True)
    return open(o, encoding='utf-8').read().split('\f')

for name, keys, needle in [('02_architecture', ['L613X', 'CL02B'], '41626 and 41632'), ('03_plan-of-attack-and-build', ['E31B', 'CL03B'], 'row DEV-14')]:
    dn, do = docx_text(D + name + '.docx'), docx_text(D + name + '.pre-1206b.docx')
    pn, po = pdf_pages(D + name + '.pdf', name + '.live'), pdf_pages(D + name + '.pre-1206b.pdf', name + '.pre')
    ndn, ndo = norm(dn), norm(do)
    npn, npo = norm(' '.join(pn)), norm(' '.join(po))
    for k in keys:
        t = norm(T[k])
        print(f'{name} {k}: docx new whole {t in ndn} (old {t in ndo}); pdf new whole {t in npn} (old {t in npo})')
        if t not in npn:
            # sentence chunks
            parts = [c.strip() for c in re.split(r'(?<=[.;:)])\s', t) if len(c.strip()) > 20]
            miss = [c for c in parts if c not in npn]
            print(f'   pdf sentence chunks {len(parts)-len(miss)}/{len(parts)} present; missing: {[m[:70] for m in miss]}')
    pg = [i + 1 for i, p in enumerate(pn) if needle in norm(p)]
    print(f'{name} needle "{needle}" on pdf pages {pg}; old pdf pages {[i+1 for i, p in enumerate(po) if needle in norm(p)]}')
    # word-level diff of docx text and of pdf text (old vs new)
    for lab, a, b in [('docx', ndo, ndn), ('pdf', npo, npn)]:
        wa, wb = a.split(' '), b.split(' ')
        sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
        ops = [op for op in sm.get_opcodes() if op[0] != 'equal']
        lost = sum(i2 - i1 for tag, i1, i2, j1, j2 in ops if tag in ('delete', 'replace'))
        added = sum(j2 - j1 for tag, i1, i2, j1, j2 in ops if tag in ('insert', 'replace'))
        print(f'{name} {lab} word diff: tokens old {len(wa)} new {len(wb)}; non-equal ops {len(ops)}; tokens lost {lost}; tokens added {added}')
        with open(S + f'E3_worddiff_{name[:2]}_{lab}.txt', 'w') as f:
            for tag, i1, i2, j1, j2 in ops:
                f.write(f'{tag} old[{i1}:{i2}] new[{j1}:{j2}]\n  - {" ".join(wa[i1:i2])[:600]}\n  + {" ".join(wb[j1:j2])[:1500]}\n')
    # title of 02 docx
    m = re.search(r'revised by the documents pass of [^)]*\)', dn)
    print(f'{name} docx title phrase: {m.group(0) if m else None}')
