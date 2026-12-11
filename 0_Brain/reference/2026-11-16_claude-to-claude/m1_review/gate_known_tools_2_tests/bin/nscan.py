"""(N) scanner. argv: corpus files..., then '--', then needles. Prints per needle variant: count, 12-hex hash, locations."""
import sys, re, hashlib, urllib.parse
i=sys.argv.index('--'); files=sys.argv[1:i]; needles=[n for n in sys.argv[i+1:] if n]
def variants(n):
    v={n, n.replace(' ','\\ ').replace('!','\\!'), urllib.parse.quote(n), urllib.parse.quote(n,safe=''), re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-'), n.replace(' ','_'), n.replace(' ','')}
    return [x for x in v if x]
def lines(f):
    data=open(f,'rb').read()
    if b'\0' in data[:8000]:   # binary: one record
        return [(f+':bin', data.decode('latin-1'))]
    return [(('%s:%d'%(f,k+1)), l) for k,l in enumerate(data.decode('utf-8','replace').split('\n'))]
recs=[r for f in files for r in lines(f)]
tot=0
for n in needles:
    h=hashlib.sha256(n.encode()).hexdigest()[:12]
    for v in variants(n):
        pat=re.compile((r'(?<![A-Za-z0-9])'+re.escape(v)+r'(?![A-Za-z0-9])') if len(v)<=4 else re.escape(v), re.I)
        locs=[loc for loc,l in recs if pat.search(l)]
        if locs:
            tot+=len(locs); print('HIT needle %s variant %s count %d at %s'%(h, hashlib.sha256(v.encode()).hexdigest()[:12], len(locs), ' '.join(locs[:12])))
print('needles',len(needles),'records',len(recs),'hits',tot)
# id shapes and card ids, credential-shaped literals
shapes={'toolu':r'toolu_[A-Za-z0-9]+','uuid':r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b','hex64':r'\b[0-9a-f]{64}\b','hex32':r'\b[0-9a-f]{32}\b','card-id':r'\b[a-z0-9]+(?:-[a-z0-9]+){2,}-\d{4}\b','cred':r'(?i)(?:api[_-]?key|secret|token|password|passwd|bearer)\s*[:=]\s*["\']?[A-Za-z0-9_\-]{12,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY'}
for k,p in shapes.items():
    locs=[(loc,m) for loc,l in recs for m in re.findall(p,l)]
    print('SHAPE %s count %d %s'%(k,len(locs),' '.join('%s#%s'%(loc,hashlib.sha256(m.encode()).hexdigest()[:12]) for loc,m in locs[:10])))
