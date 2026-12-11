import subprocess, hashlib, re, sys, os
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
LB='/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_KNOWN-TOOLS_brief.md'
Q='/private/tmp/qkt2-88fd7ba'
H='88fd7ba855d8a0b8364c385ab66a68178a434e87'; H0='75805f2e4ebb969293b82d665b25787116ed7f4c'
D='82617aeec08413eade5180d3596ca2eebd44e22b'; M='fc59c31c648cbfaf0d3c1846ca25af8904edc860'
X='8d4b3194f895f41025558b38c8c613a5346ca4af'
def g(*a, raw=False):
    out=subprocess.run(['git','-C',R]+list(a),capture_output=True,check=True).stdout
    return out if raw else out.decode()
def names(a,b): return [l for l in g('diff','--name-only',a,b).split('\n') if l]
P=print
P('== (D)1 scope of git diff X H')
xh=names(X,H); P('paths:',len(xh)); P(g('diff','--numstat',X,H).rstrip())
# a2 Scope list, written as patterns to a file
scope=['crates/coagent-policy/src/action.rs','crates/coagent-policy/src/known.rs','crates/coagent-policy/tests/t30_own_inbox_tools.rs','docs/POLICY.md','BACKLOG.md']
open(Q+'/d_scope.txt','w').write('\n'.join(scope)+'\n')
pats=[l for l in open(Q+'/d_scope.txt').read().split('\n') if l]
def filt(lst): return [p for p in lst if p not in pats]
P('filter over X..H (outside Scope):', filt(xh))
dh0=names(D,H0); P('control filter over D..H0 (must be non-empty):', len(filt(dh0)), filt(dh0)[:3])
P('== (D)2 hunks, -U0, every - line')
for f in xh:
    d=g('diff','-U0',X,H,'--',f)
    hunks=[l for l in d.split('\n') if l.startswith('@@')]
    minus=[l for l in d.split('\n') if l.startswith('-') and not l.startswith('---')]
    plus=[l for l in d.split('\n') if l.startswith('+') and not l.startswith('+++')]
    P('--',f,'hunks',len(hunks),'-',len(minus),'+',len(plus))
    for h in hunks: P('   ',h)
    for m in minus: P('   MINUS:',m)
# action.rs item 4: the two removed lines byte-equal to two added lines
d=g('diff','-U0',X,H,'--','crates/coagent-policy/src/action.rs')
minus=[l[1:] for l in d.split('\n') if l.startswith('-') and not l.startswith('---')]
plus=[l[1:] for l in d.split('\n') if l.startswith('+') and not l.startswith('+++')]
doc2=[m for m in minus if m.startswith('/// Root of a Glob search') or m.startswith('/// anywhere is uncertain')]
P('item4 removed doc lines:',len(doc2),'each also added:',all(m in plus for m in doc2))
# where are the action.rs hunks, by function context at H
ah=g('show',f'{H}:crates/coagent-policy/src/action.rs').split('\n')
for h in [l for l in d.split('\n') if l.startswith('@@')]:
    m=re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',h); s=int(m.group(3)); n=int(m.group(4) or 1)
    span=ah[s-1:s-1+n] if n else []
    # nearest fn above and below
    above=[i for i in range(s-1,-1,-1) if ah[i].lstrip().startswith('fn ')][:1]
    below=[i for i in range(s-1,len(ah)) if ah[i].lstrip().startswith(('fn ','#[cfg'))][:1]
    P('   action.rs hunk',h,'-> next item below at H line',below[0]+1 if below else None,':',ah[below[0]].strip()[:60] if below else '')
# BACKLOG prefix
bx=g('show',f'{X}:BACKLOG.md',raw=True); bh=g('show',f'{H}:BACKLOG.md',raw=True)
P('BACKLOG X',len(bx),'H',len(bh),'X prefix of H:',bh[:len(bx)]==bx,'appended lines:',bh[len(bx):].count(b'\n'))
fl=bytearray(bx); fl[1000]^=1
P('control flipped byte in base part reported (prefix False):', bh[:len(fl)]==bytes(fl))
P('== (D)3 the lane as it will land')
mh=names(M,H); P('M..H',len(mh),'D..H0',len(dh0),'equal lists:',mh==dh0)
ctl=dh0[1:]; P('control (one name dropped) reported unequal:', mh!=ctl)
for p in mh:
    if p in xh: continue
    a=g('rev-parse',f'{H0}:{p}').strip(); b=g('rev-parse',f'{H}:{p}').strip()
    P('   blob H0=H' if a==b else '   BLOB DIFFERS',p,a[:10],b[:10])
P('== (D)4 protected sha256 from <lb>:117-134')
lb=open(LB,encoding='utf-8').read().split('\n')
rows=[]
for i in range(116,134):
    m=re.match(r'\| `([^`]+)`[^|]*\| `([0-9a-f]{64})` \|',lb[i])
    if m: rows.append((m.group(1),m.group(2)))
P('rows extracted:',len(rows))
def check(rows):
    res=[]
    for f,hx in rows:
        got=hashlib.sha256(g('show',f'{H}:crates/coagent-policy/tests/{f}',raw=True)).hexdigest()
        res.append((f,got==hx))
    return res
res=check(rows)
for f,ok in res: P('  ','EQ  ' if ok else 'DIFF',f)
crow=list(rows); crow[0]=(crow[0][0],'0'*64); P('control (one hash changed) reported:', [f for f,ok in check(crow) if not ok][:2])
t21=g('diff','-U0',D,H,'--','crates/coagent-policy/tests/t21_bypass_refusals.rs')
P('t21 D..H hunks:',[l for l in t21.split('\n') if l.startswith('@@')])
t21m=[l[1:] for l in t21.split('\n') if l.startswith('-') and not l.startswith('---')]
t21p=[l for l in t21.split('\n') if l.startswith('+') and not l.startswith('+++')]
dt21=g('show',f'{D}:crates/coagent-policy/tests/t21_bypass_refusals.rs').split('\n')
P('t21 removed == D lines 164-167:', t21m==dt21[163:167], '; added lines:',len(t21p))
for l in t21m: P('   t21 -',l)
P('== blob equalities')
for p in ['crates/coagent-policy/src/engine.rs','crates/coagent-policy/src/bypass.rs','crates/coagent-policy/src/owner_mode.rs','crates/coagent-policy/src/glob.rs','crates/coagent-policy/red-controls.sh','crates/coagent-policy/Cargo.toml','crates/coagent-policy/src/action.rs']:
    a=g('rev-parse',f'{H0}:{p}').strip(); b=g('rev-parse',f'{H}:{p}').strip(); P('  H0/H','EQ  ' if a==b else 'DIFF',p)
for p in ['Cargo.toml','Cargo.lock','crates/coagent-daemon','crates/coagent-hook','crates/coagent-mcp','crates/coagent-crypto','crates/coagent-proto','apps','scripts','crates/coagent-policy/src/action.rs']:
    a=g('rev-parse',f'{M}:{p}').strip(); b=g('rev-parse',f'{H}:{p}').strip(); P('  M/H ','EQ  ' if a==b else 'DIFF',p)
P('== (D)5 unsafe / pub in added lines of X..H')
full=g('diff',X,H)
def scan(text):
    added=[l for l in text.split('\n') if l.startswith('+') and not l.startswith('+++')]
    return len(added),[l for l in added if re.search(r'\bunsafe\b',l)],[l for l in added if re.match(r'\+\s*pub(\(|\s)',l)]
n,u,pb=scan(full); P('added lines',n,'unsafe',u,'pub',pb)
removed=[l for l in full.split('\n') if l.startswith('-') and not l.startswith('---') and re.match(r'-\s*pub(\(|\s)',l)]
P('pub in removed lines',removed)
n2,u2,pb2=scan(full+'\n+    pub unsafe fn planted() {}\n'); P('control planted line found: unsafe',len(u2),'pub',len(pb2))
