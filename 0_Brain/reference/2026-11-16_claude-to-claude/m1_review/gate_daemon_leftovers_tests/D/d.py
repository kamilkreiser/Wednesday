import subprocess, re, hashlib, sys
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H='cf0e2bea9e9359dad177ee15093d2430eed1ba01'; D='d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c'; M='82617aeec08413eade5180d3596ca2eebd44e22b'
LB='/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_DAEMON-LEFTOVERS_brief.md'
def g(*a, raw=False):
    out=subprocess.run(['git','-C',R]+list(a),capture_output=True,check=True).stdout
    return out if raw else out.decode()
OWN=[r'^BACKLOG\.md$',r'^docs/M0-OUTCOMES\.md$',r'^docs/DAEMON\.md$',r'^scripts/red-controls-daemon\.sh$',r'^crates/coagent-daemon/build\.rs$',r'^crates/coagent-daemon/src/(engine|relay_child|link)\.rs$',r'^crates/coagent-daemon/tests/dl_[^/]*\.rs$',r'^crates/coagent-daemon/tests/(dn_g28|dn_cert)\.rs$']
def outside(paths): return [p for p in paths if not any(re.search(o,p) for o in OWN)]
dh=g('diff','--name-only',D,H).split(); dm=g('diff','--name-only',D,M).split()
print('[1] D..H paths', len(dh), 'outside OWNED:', outside(dh))
print('[1c] control D..M outside OWNED count:', len(outside(dm)), outside(dm)[:4])
# forbidden by program
dfiles=set(g('ls-tree','-r','--name-only',D).split())
forb=[]
for p in dh:
    if re.search(r'(^|/)Cargo\.(toml|lock)$',p) or re.match(r'^(apps|preview|spikes)/',p): forb.append(p)
    if p.startswith('crates/') and not p.startswith('crates/coagent-daemon/'): forb.append(p)
    if re.match(r'^crates/coagent-daemon/src/(gate|datadir|store|ipc|main|watch|activity|audit|release|release_audit|limits|lib|recovery|invite|conversation)\.rs$',p): forb.append(p)
    if re.match(r'^crates/coagent-daemon/tests/(gate|common)/',p): forb.append(p)
    if p.startswith('crates/coagent-daemon/tests/') and p in dfiles and p!='crates/coagent-daemon/tests/dn_cert.rs': forb.append(p)
    if p=='scripts/check.sh': forb.append(p)
print('[2] forbidden hits:', forb)
for p in ['crates/coagent-daemon/src/link.rs','crates/coagent-daemon/tests/dn_g28.rs']:
    print('[2] blob', p, g('rev-parse',f'{D}:{p}').strip()==g('rev-parse',f'{H}:{p}').strip())
print('[2] dl_join_open at H:', 'crates/coagent-daemon/tests/dl_join_open.rs' in g('ls-tree','-r','--name-only',H).split())
print('[2] item8 names at H (git grep count):', subprocess.run(['git','-C',R,'grep','-c','-E','joiner_open_not_retried|dl_join_open|DL-8',H],capture_output=True).stdout.decode().strip() or 'none')
# protected sha
lb=open(LB).read().splitlines()
tab=[l.split() for l in lb[204:229]]
assert len(tab)==25 and all(len(t)==2 and len(t[0])==64 for t in tab), 'table shape'
def check(tab):
    bad=[]
    for h,p in tab:
        if hashlib.sha256(g('show',f'{H}:{p}',raw=True)).hexdigest()!=h: bad.append(p)
    return bad
print('[3] protected sha256: 25 lines, mismatches:', check(tab))
t2=[list(t) for t in tab]; t2[3][0]='0'*64
print('[3c] control (one hash changed) mismatches:', check(t2))
# tree ids
def tid(sha,p): return g('rev-parse',f'{sha}:{p}').strip()
crates=[l.split('\t')[1] for l in g('ls-tree',D,'crates/').splitlines()]
names=['apps']+[c for c in crates if c!='crates/coagent-daemon']+['crates/coagent-daemon/tests/common','crates/coagent-daemon/tests/gate','crates/coagent-daemon/tests/rr_support']
diffs=[n for n in names if tid(D,n)!=tid(H,n)]
print('[4] tree ids compared:', len(names), names, 'differ:', diffs)
print('[4c] control differ src:', tid(D,'crates/coagent-daemon/src')!=tid(H,'crates/coagent-daemon/src'), 'scripts:', tid(D,'scripts')!=tid(H,'scripts'))
