"""RULED 5 over the name grid: my own statement of R2 (from the lane's brief, line 125) against N's output, input by input."""
import re,collections
Q='/private/tmp/qn2/'; src=open(Q+'n/crates/coagent-audit/src/redact.rs').read()
W=set(re.findall(r'"(\w+)"',src.split('const ORDINARY_PASS_WORDS: &[&str] = &[')[1].split('];')[0])); assert len(W)==14
P=re.findall(r'"([^"]+)"',src.split('SENSITIVE_NAME_PARTS: &[&str] = &[')[1].split('];')[0]); print('sensitive parts',P)
def parts(n):  # split at _ - . quote, lower-to-upper, digit boundary
    o=[];s=0
    for i,c in enumerate(n):
        if c in '_-."\'': o.append((s,i)); s=i+1
        elif i>s and ((n[i-1].islower() and c.isupper()) or (n[i-1].isdigit()!=c.isdigit())): o.append((s,i)); s=i
    o.append((s,len(n))); return o
def secret(n,starts=False):
    l=n.lower(); pr=[p for p in parts(n) if l[p[0]:p[1]] in W or (starts and any(l[p[0]:p[1]].startswith(w) for w in W))]
    for p in P:
        for m in re.finditer('(?='+re.escape(p)+')',l):
            if p in('pass','pw') and any(s<=m.start() and m.start()+len(p)<=e for s,e in pr): continue
            return True
    return False
I=open(Q+'rd/grid.hex').read().split('\n')[:-1]; A=open(Q+'rd/out_rn_grid.tsv').read().split('\n')[:-1]
F=[(re.compile(r'^--(.*) v1x$'),'flag'),(re.compile(r'^"(.*)": "v1x"$'),'json'),(re.compile(r'^(.*)=v1x$'),'='),(re.compile(r'^(.*): v1x$'),'colon')]
def run(starts=False):
    c=collections.Counter(); ex=collections.defaultdict(list)
    for h,a in zip(I,A):
        x=bytes.fromhex(h).decode(); o=bytes.fromhex(a.split('\t')[0]).decode()
        for r,k in F:
            m=r.match(x)
            if m: break
        n=m[1]; s=secret(n,starts); masked='v1x' not in o
        env= k=='=' and bool(re.fullmatch(r'[A-Z_][A-Z0-9_]*',n)) and any(ch.isupper() for ch in n)
        key=('secret by R2' if s else 'ordinary by R2','masked' if masked else 'shown',k,'env-style' if env else '')
        c[key]+=1
        if len(ex[key])<4: ex[key].append((x,o))
    return c,ex
c,ex=run()
for k,v in sorted(c.items()): print(v,k,ex[k][:3] if (k[0][0]=='s')!=(k[1]=='masked') else '')
c2,_=run(True); print('control: my rule with starts-with disagrees on',sum(v for k,v in c2.items() if (k[0][0]=='s')!=(k[1]=='masked') and not k[3]),'inputs')
