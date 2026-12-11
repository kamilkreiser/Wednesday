import subprocess, re, sys, hashlib
G='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H='846fcbcc2470057c66cd98bc9afbd802502c7971'; D='82617aeec08413eade5180d3596ca2eebd44e22b'; M='fc59c31c648cbfaf0d3c1846ca25af8904edc860'; K='4d28f76e4b9ea4559ae12b954fe2c4362d13b093'
LB='/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_ROSTER-NOTES_brief.md'
def git(*a, b=False):
    r=subprocess.run(['git','-C',G]+list(a),capture_output=True); 
    return r.stdout if b else r.stdout.decode()
def show(sha,path,b=False): return git('show',f'{sha}:{path}',b=b)
out=[]
def P(*x): out.append(' '.join(str(i) for i in x))
# 1 scope
pats=[r'^crates/coagent-roster/src/.+$',r'^crates/coagent-roster/build\.rs$',r'^crates/coagent-roster/tests/rn_[^/]*\.rs$',r'^crates/coagent-roster/tests/deputy_intake\.rs$',r'^crates/coagent-roster/tests/deputy_props\.rs$',r'^crates/coagent-roster/tests/deputy_admission\.rs$',r'^crates/coagent-roster/tests/deputy_common/mod\.rs$',r'^crates/coagent-roster/tests/api_stability\.rs$',r'^docs/ROSTER\.md$',r'^scripts/red-controls-roster\.sh$',r'^crates/coagent-proto/src/envelope\.rs$',r'^BACKLOG\.md$',r'^docs/M0-OUTCOMES\.md$']
open('/private/tmp/qro-846fcbc/prog/owned_patterns.txt','w').write('\n'.join(pats)+'\n')
def outside(paths): return [p for p in paths if not any(re.match(x,p) for x in pats)]
ph=git('diff','--name-only',D,H).split(); pm=git('diff','--name-only',D,M).split()
P('D1 paths D..H',len(ph),'outside OWNED:',outside(ph))
P('D1 control D..M outside OWNED (must be non-empty):',len(outside(pm)),outside(pm)[:3])
P('D1 Cargo.toml/Cargo.lock in list:',[p for p in ph if p.endswith('Cargo.toml') or p.endswith('Cargo.lock')])
# hunks helper
def hunks(a,b,path):
    d=git('diff','-U0',a,b,'--',path).split('\n'); hs=[]; cur=None
    for l in d:
        m=re.match(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',l)
        if m:
            cur={'old':int(m.group(1)),'oc':int(m.group(2) or 1),'new':int(m.group(3)),'nc':int(m.group(4) or 1),'minus':[],'plus':[]}; hs.append(cur); continue
        if cur is None or l.startswith('---') or l.startswith('+++'): continue
        if l.startswith('-'): cur['minus'].append(l[1:])
        elif l.startswith('+'): cur['plus'].append(l[1:])
    return hs
# build.rs
def chk_build(hs, text):
    ok=True
    arr_s=text.index('const RED_ROSTER'); arr_e=text.index('];',arr_s)
    start=text[:arr_s].count('\n')+1; end=text[:arr_e].count('\n')+1
    for h in hs:
        if h['minus']: ok=False
        for i,l in enumerate(h['plus']):
            ln=h['new']+i
            if not (start<ln<end) or not (re.match(r'^\s*"[a-z0-9_]+",$',l) or re.match(r'^\s*//',l)): ok=False
    return ok
bh=show(H,'crates/coagent-roster/build.rs'); P('D2 build.rs within grant:',chk_build(hunks(D,H,'crates/coagent-roster/build.rs'),bh))
# control: a fake hunk outside the array
fake=[{'new':1,'minus':[],'plus':['// x']}]; P('D2 build.rs control (added line 1, must be False):',chk_build(fake,bh))
# red script
sd=show(D,'scripts/red-controls-roster.sh'); sh=show(H,'scripts/red-controls-roster.sh')
def rows(t):
    s=t.index('ROWS=('); e=t.index('\n)\n',s); blk=t[s:e].split('\n')[1:]
    return [l for l in blk if l.strip().startswith('"')], s, e
def equiv(t):
    s=t.index('EQUIV=('); e=t.index('\n)\n',s); return [l for l in t[s:e].split('\n')[1:] if l.strip().startswith('"')]
rd,_,_=rows(sd); rh,s,e=rows(sh)
P('D2 ROWS D',len(rd),'H',len(rh),'EQUIV D',len(equiv(sd)),'H',len(equiv(sh)))
hs=hunks(D,H,'scripts/red-controls-roster.sh')
closing=sh[:e].count('\n')+2  # line of ')'
okscript = len(hs)==1 and not hs[0]['minus'] and all(l.strip().startswith('"') or l.strip().startswith('#') for l in hs[0]['plus']) and hs[0]['new']+len(hs[0]['plus'])==closing
P('D2 script: hunks',len(hs),'one contiguous added block ending before ROWS ) at line',closing,':',okscript, 'added rows', sum(1 for l in hs[0]['plus'] if l.strip().startswith('"')))
P('D2 script: H rows not added == D rows in order:', [r for r in rh if r not in hs[0]['plus']]==rd)
lines_h=sh.split('\n')
P('D2 rows at :57,:130,:131,:142 ->',[lines_h[i-1].split('|')[0].strip().strip('"') for i in (57,130,131,142)])
P('D2 added rows at lines', [i+1 for i,l in enumerate(lines_h) if l in hs[0]['plus'] and l.strip().startswith('"')])
# envelope.rs
ed=show(D,'crates/coagent-proto/src/envelope.rs'); eh=show(H,'crates/coagent-proto/src/envelope.rs')
hs=hunks(D,H,'crates/coagent-proto/src/envelope.rs')
alldoc=all(l.strip().startswith('///') for h in hs for l in h['minus']+h['plus'])
strip=lambda t:[l for l in t.split('\n') if not l.strip().startswith('///')]
P('D2 envelope: every changed line ///:',alldoc,'; without /// lines equal:',strip(ed)==strip(eh),'; hunks at new lines',[h['new'] for h in hs])
# which field each hunk documents (next non-/// line after the hunk)
hl=eh.split('\n')
for h in hs:
    j=h['new']-1+h['nc']
    while hl[j].strip().startswith('///'): j+=1
    P('   envelope hunk @',h['new'],'precedes:',hl[j].strip(), 'struct:', [x for x in hl[:j] if x.startswith('pub struct')][-1])
ctl=eh.replace('pub sig: Option<Signature64>,','pub sig: Option<Signature64>, ',1)
P('D2 envelope control (one non-/// byte moved, must be False):', strip(ed)==strip(ctl))
# deputy_intake D->K and K->H
p='crates/coagent-roster/tests/deputy_intake.rs'
dd,dk,dh=show(D,p),show(K,p),show(H,p)
P('D2 deputy_intake line counts D/K/H',dd.count('\n'),dk.count('\n'),dh.count('\n'))
hDK=hunks(D,K,p); hKH=hunks(K,H,p)
P('D2 D->K hunks:',[(h['old'],h['minus'],h['plus']) for h in hDK])
a1={492:('    // Starter v0, deputy v1, guests v2..v4; grant over seats 6, 7; versions up to 251 (members are','    // Starter v0, deputy v1, guests v2..v4; grant over seats 6, 7; versions up to 254 (members are'),
493:('    // first listed in version 2, so each member\'s chain holds 250 versions: 2..=251).','    // first listed in version 2, so each member\'s chain holds 253 versions: 2..=254).'),
502:('    while versions.len() < 251 {','    while versions.len() < 254 {'),
540:('    // The evidence compartment: full (four pairs kept) and one more counted, not kept.','    // The evidence compartment: one pair kept (the bound for its one holder), four more counted.'),
581:('    assert_eq!(acc.roster_versions, 250);','    assert_eq!(acc.roster_versions, 253);'),
600:('    assert_eq!(member.accounting().roster_versions, 251);','    assert_eq!(member.accounting().roster_versions, 254);'),
629:('    // As item18: starter v0, deputy v1, guests v2..v4; grant over seats 6, 7; versions up to 251.','    // Starter v0, deputy v1, guests v2..v4; grant over seats 6, 7; versions to 251 (item18: 254).'),
676:('    // The evidence compartment at the member: full (four pairs kept) and one more counted.','    // The evidence compartment at the member: one pair kept (one holder), four more counted.')}
kl=dk.split('\n'); hl2=dh.split('\n')
okA1=all(dk.count(o+'\n')==1 and kl[n-1]==o and hl2[n-1]==nw for n,(o,nw) in a1.items())
changedKH=sorted(n for n in range(1,len(hl2)+1) if n<=len(kl) and kl[n-1]!=hl2[n-1])
P('D2 K->H: <a1> eight old texts count 1 at K and at their lines, new texts at H:',okA1,'; changed lines K->H:',changedKH, '; == a1 set:', changedKH==sorted(a1))
# use-line analysis
name='MAX_DEPUTY_EVIDENCE'
dl=dd.split('\n')
dlines=[i+1 for i,l in enumerate(dl) if re.search(r'\b'+name+r'\b',l)]
hlines=[i+1 for i,l in enumerate(hl2) if re.search(r'\b'+name+r'\b',l)]
P('D2 use-line: MAX_DEPUTY_EVIDENCE at D lines',dlines,'at H lines',hlines)
ctrlname='PENDING_PER_SESSION'; P('   control: PENDING_PER_SESSION at H lines (must be non-empty)',[i+1 for i,l in enumerate(hl2) if re.search(r'\b'+ctrlname+r'\b',l)][:5])
# deputy_admission
hs=hunks(D,H,'crates/coagent-roster/tests/deputy_admission.rs'); P('D2 deputy_admission hunks:',[(h['old'],h['minus'],h['plus']) for h in hs])
# api_stability/deputy_common
for f in ['crates/coagent-roster/tests/api_stability.rs','crates/coagent-roster/tests/deputy_common/mod.rs']:
    P('D2 unchanged',f, show(D,f,True)==show(H,f,True))
api=show(H,'crates/coagent-roster/tests/api_stability.rs',True)
P('D3 head -218 api_stability sha256', hashlib.sha256(b''.join(api.split(b'\n')[:218]).join([]) if False else b'\n'.join(api.split(b'\n')[:218])+b'\n').hexdigest())
# BACKLOG prefix
for f in ['BACKLOG.md','docs/M0-OUTCOMES.md']:
    a=show(D,f,True); b=show(H,f,True); P('D2',f,'D prefix of H:',b.startswith(a),len(a),len(b))
a=show(D,'BACKLOG.md',True); bb=bytearray(show(H,'BACKLOG.md',True)); bb[1000]^=1; P('D2 BACKLOG control flipped byte in base part (must be False):',bytes(bb).startswith(a))
# protected sha
lb=open(LB).read().split('\n')[111:141]
prot=[l.split() for l in lb if re.match(r'^[0-9a-f]{64}  \S+$',l)]
bad=[f for h_,f in prot if hashlib.sha256(show(H,f,True)).hexdigest()!=h_]
P('D3 protected lines extracted',len(prot),'differ at H:',bad)
P('D3 control (sha of lib.rs vs gate_roster line, must differ):', hashlib.sha256(show(H,'crates/coagent-roster/src/lib.rs',True)).hexdigest()!=prot[0][0])
ap=[l for l in open(LB).read().split('\n') if 'head -218' in l and 'c5d8' in l]; P('D3 lb :143 value present:', 'c5d8ee6b30ba17c70fc71a8f6d461b5824749ec428a64439b731730b71870b05' in ''.join(ap))
for tr in ['crates/coagent-crypto','crates/coagent-audit','crates/coagent-audit-host','crates/coagent-daemon','apps','crates/coagent-roster']:
    P('D3 tree',tr,'equal D/H:', git('rev-parse',f'{D}:{tr}').strip()==git('rev-parse',f'{H}:{tr}').strip())
# pub
src=git('diff',D,H,'--','crates/coagent-roster/src').split('\n')
rx=re.compile(r'\bpub\b')
def pubhits(ls): return [l for l in ls if (l.startswith('+') or l.startswith('-')) and not l.startswith('+++') and not l.startswith('---') and not re.match(r'^[+-]\s*//[/!]',l) and rx.search(l[1:])]
P('D4 pub lines added/removed (non-doc):',pubhits(src))
P('D4 pub control (column 0 and indented both hit, must be 2):',len(pubhits(['+pub fn x() {}','+    pub(crate) fn y() {}'])))
uns=[l for l in src if l.startswith('+') and not l.startswith('+++') and re.search(r'\bunsafe\b',l)]
P('D4 unsafe in added lines:',uns,'; control at H lib.rs:',[l for l in show(H,'crates/coagent-roster/src/lib.rs').split('\n') if 'unsafe_code' in l])
itemrx=re.compile(r'^\s*pub(\([^)]*\))?\s+(unsafe\s+|async\s+|const\s+)?(fn|struct|enum|const|static|type|trait|mod|use|macro)\b')
def items(sha):
    fs=git('ls-tree','-r','--name-only',sha,'crates/coagent-roster/src').split()
    res=[]
    for f in fs:
        for l in show(sha,f).split('\n'):
            if re.match(r'^\s*//[/!]',l): continue
            if itemrx.match(l): res.append(f+': '+l.strip())
    return res
iD,iH=items(D),items(H)
P('D4 pub items D',len(iD),'H',len(iH),'equal:',iD==iH,'diff:',sorted(set(iD)^set(iH)))
P('D4 pub item control (must be 2):', sum(1 for l in ['pub fn x() {}','    pub(crate) struct Y;'] if itemrx.match(l)))
# A5
def body(t,sig):
    i=t.index(sig); ls=t[:i].rsplit('\n',1)[-1]; ind=len(ls)-len(ls.lstrip())
    j=t.index('\n'+' '*ind+'}\n',i); 
    st=t.rfind('\n',0,i)+1
    return t[st:j+ind+3]
for f,sig in [('crates/coagent-roster/src/lib.rs','fn check_proposal_shape('),('crates/coagent-roster/src/deputy.rs','fn check(&self, a: &SignedAdmission)'),('crates/coagent-roster/src/deputy.rs','fn check_rules_4_to_7('),('crates/coagent-roster/src/deputy.rs','fn keep_evidence(')]:
    bd,bh_=body(show(D,f),sig),body(show(H,f),sig)
    P('D5',sig,'D==H:',bd==bh_,'lines',bd.count('\n'))
print('\n'.join(out))
