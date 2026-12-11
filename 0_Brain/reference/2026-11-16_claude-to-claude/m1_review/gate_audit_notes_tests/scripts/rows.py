import sys,re
def count(t):
    out={}
    for arr in ('ROWS','MUTANTS'):
        m=re.search(r'^'+arr+r'=\($(.*?)^\)$',t,re.S|re.M)
        rows=[l for l in m.group(1).split('\n') if re.match(r'\s*"[^"]*(\\"[^"]*)*\|',l)] if m else []
        out[arr]=len(rows)
    return out
for p in sys.argv[1:]: print(p, count(open(p).read()))
