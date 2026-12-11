import subprocess, re, sys, hashlib
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
B='82617aeec08413eade5180d3596ca2eebd44e22b'; H='190b740a40f5fed5a84cadeaf1ee7ae92a881c1e'; D='d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c'
LB='/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_AUDIT-NOTES_brief.md'
def g(*a, raw=False):
    r=subprocess.run(['git','-C',R]+list(a),capture_output=True)
    if r.returncode: raise SystemExit('git failed %r %s'%(a,r.stderr))
    return r.stdout if raw else r.stdout.decode()
def show(sha,p): return g('show',f'{sha}:{p}',raw=True)
FAIL=[]
def bad(m): FAIL.append(m); print('  N1? '+m)
T='crates/coagent-audit/tests/'
print('== D1 paths')
names=g('diff','--name-only',B,H).split()
print('diff --name-only B H | wc -l =',len(names))
print(g('diff','--numstat',B,H),end='')
pats=[re.compile(l.strip()) for l in open('/private/tmp/qan-190b740/d/owned.pat') if l.strip()]
left=[n for n in names if not any(p.search(n) for p in pats)]
print('left by the OWNED filter:',left)
ctl=[n for n in g('diff','--name-only',D,B).split() if not any(p.search(n) for p in pats)]
print('CONTROL filter over D..B: %d left (first 3: %s)'%(len(ctl),ctl[:3]), 'FIRED' if ctl else 'DID NOT FIRE')
for n in left:
    if n==T+'fix_notes_pinned.rs': print('  settled:',n,'GRANTED by ADDENDUM-1 G-2 / AFTER-BLIND RULED 2 (form checked below)')
    else: bad('path outside OWNED: '+n)
print('== D2 forbidden set and tree ids')
forb=[n for n in names if n in('Cargo.lock','Cargo.toml','CLARIFICATIONS.md','docs/AUDIT-HOST.md') or n.startswith('apps/') or (n.startswith('crates/') and not n.startswith('crates/coagent-audit/'))]
print('forbidden paths changed:',forb); [bad('forbidden '+f) for f in forb]
def tid(sha,p):
    o=g('rev-parse',f'{sha}:{p}').strip(); return o
for p in ['crates/coagent-audit-host','crates/coagent-roster','crates/coagent-daemon','crates/coagent-crypto','crates/coagent-proto','apps','Cargo.lock','Cargo.toml','docs/AUDIT-HOST.md','crates/coagent-audit']:
    a,b=tid(B,p),tid(H,p); print(f'  {p:30s} B {a} H {b} {"equal" if a==b else "DIFFER"}')
    if a!=b and p!='crates/coagent-audit': bad('tree/blob differs '+p)
print('  CONTROL crates/coagent-audit differs:', tid(B,'crates/coagent-audit')!=tid(H,'crates/coagent-audit'))
print('  CLARIFICATIONS.md at B/H:', [x for x in g('ls-tree','--name-only',B).split()+g('ls-tree','--name-only',H).split() if x=='CLARIFICATIONS.md'])
print('== D3 protected sha256')
line=open(LB,encoding='utf-8').read().split('\n')[79]
tab=re.findall(r'`([\w/.]+)` ([0-9a-f]{8})…([0-9a-f]{4,8})',line)
extra=[(p,h,t) for p,h,t in tab if p in('Cargo.lock',)]
tab=[(p,h,t) for p,h,t in tab if not p.startswith('crates/') and p!='Cargo.lock']
for p,h,t in extra:
    f=hashlib.sha256(show(B,p)).hexdigest(); fh=hashlib.sha256(show(H,p)).hexdigest(); print(f'  {p} <lb> {h}…{t} B {f} H {fh} abbrev-match {f.startswith(h) and f.endswith(t)} equal {f==fh}')
f=hashlib.sha256(show(B,'crates/coagent-audit/Cargo.toml')).hexdigest(); print('  crate Cargo.toml B',f,'<lb> 67facec9…8125b match',f.startswith('67facec9') and f.endswith('8125b'),'H',hashlib.sha256(show(H,'crates/coagent-audit/Cargo.toml')).hexdigest())
print('entries parsed from <lb>:80 =',len(tab))
def chk(tab,label):
    miss=[]
    for p,h,t in tab:
        f=hashlib.sha256(show(B,T+p)).hexdigest()
        if not(f.startswith(h) and f.endswith(t)): miss.append(p)
    return miss
miss=chk(tab,'real'); print('abbreviation mismatches at B:',miss)
for p,h,t in tab:
    fb=hashlib.sha256(show(B,T+p)).hexdigest(); fh=hashlib.sha256(show(H,T+p)).hexdigest()
    print(f'  {p:48s} B {fb} H {fh} {"=" if fb==fh else "CHANGED"}')
    if fb!=fh and p not in('gate_r3.rs','gate_r5.rs'): bad('protected changed '+p)
ct=list(tab); p,h,t=ct[3]; ct[3]=(p,'00000000',t)
print('CONTROL one hash changed ->',chk(ct,'ctl'))
print('== D4 every other existing tests/ file blob-equal')
def lst(sha): return dict((l.split('\t')[1],l.split()[2]) for l in g('ls-tree','-r',sha,'--',T).splitlines())
lb_,lh_=lst(B),lst(H)
diff=[p for p in lb_ if lb_[p]!=lh_.get(p)]
print('base test files differing at H:',diff)
allowed={T+x for x in('a3_props.rs','fix_qam1_seat.rs','fix_notes_pinned.rs','gate_r3.rs','gate_r5.rs')}
for p in diff:
    if p not in allowed: bad('test file changed '+p)
print('added at H:',sorted(set(lh_)-set(lb_)))
print('CONTROL gate_r5.rs listed:', T+'gate_r5.rs' in diff)
print('removed at H:',sorted(set(lb_)-set(lh_)))
if FAIL: print('FAILS',FAIL)
else: print('D1-D4 OK')
