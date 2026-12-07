# One markdown table per cell from rows/<name>/{result,drive}.json (by program).
import json, os, re, sys
Q='/private/tmp/ql2-68cd610'
def load(n):
    try: return json.load(open(f'{Q}/rows/{n}/result.json')), json.load(open(f'{Q}/rows/{n}/drive.json'))
    except Exception as e: return None, None
def cut(s,n=90):
    s=str(s).replace('|','/').replace('\n','\\n'); return s if len(s)<=n else s[:n]+'…'
CELLS=[('F',r'^f\d+$'),('V',r'^v(\d+|1b|1c|9t)$'),('V-PC',r'^v\d+w$|^v9tw$'),('B',r'^b\d+$'),('S',r'^s\d+[a-z]?$|^sx$|^sy$'),('PG',r'^g\d+b?$'),
       ('Q',r'^q\d+$'),('Q-homes',r'^hq\d+$'),('E',r'^e1[b-f]?$'),('L',r'^l\d+$'),('C-sandbox',r'^(b1sb|q2sb)$'),('M-reruns',r'^(q2m|e1m|s13m)$'),('extra',r'^x\d+$')]
names=sorted(os.listdir(Q+'/rows'))
out=[]
for cell,rx in CELLS:
    rows=[n for n in names if re.match(rx,n)]
    rows.sort(key=lambda n:[int(t) if t.isdigit() else t for t in re.split(r'(\d+)',n)])
    out.append(f'\n#### ({cell}) {len(rows)} rows\n')
    out.append('| row | ready | claude | work folder | add-on | program | plan | start answer | opener calls | secs |')
    out.append('|---|---|---|---|---|---|---|---|---|---|')
    for n in rows:
        r,d=load(n)
        if r is None: out.append(f'| {n} | (no result) |||||||||'); continue
        chk=[s for s in r['steps'] if 'check' in s]; st=[s for s in r['steps'] if 'start' in s]
        c=chk[-1]['check'] if chk else None
        def part(k): return '' if not c else ('OK ' if c[k]['ok'] else 'NO ')+cut(c[k]['lines'][0] if c[k]['lines'] else '',70)
        import ast
        o=d.get('open') if d else None
        opens=len(o) if isinstance(o,list) else (len(ast.literal_eval(o)) if o else 0)
        out.append(f"| {n} | {c['ready'] if c else ''} | {part('claude')} | {part('work_folder')} | {part('addon')} | {part('program')} | {part('plan')} | {cut(st[-1]['start'],80) if st else ''} | {opens} | {float(d['secs']):.2f} |")
open(Q+'/logs/tables.md','w').write('\n'.join(out)+'\n'); print(len(out))
