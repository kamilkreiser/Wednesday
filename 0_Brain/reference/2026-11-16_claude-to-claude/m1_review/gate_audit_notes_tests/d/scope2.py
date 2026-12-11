import subprocess, re
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
B='82617aeec08413eade5180d3596ca2eebd44e22b'; H='190b740a40f5fed5a84cadeaf1ee7ae92a881c1e'
def g(*a): return subprocess.run(['git','-C',R]+list(a),capture_output=True,check=True).stdout.decode()
def show(s,p): return g('show',f'{s}:{p}')
C='crates/coagent-audit/'; T=C+'tests/'
FAIL=[]
def bad(m): FAIL.append(m); print('  N1? '+m)
def hunks(p,s1=B,s2=H):
    out=[];cur=None
    for l in g('diff','-U0',s1,s2,'--',p).splitlines():
        m=re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',l)
        if m:
            cur=dict(bs=int(m[1]),bn=int(m[2] or 1),hs=int(m[3]),hn=int(m[4] or 1),minus=[],plus=[]); out.append(cur)
        elif cur is not None and l.startswith('-') and not l.startswith('---'): cur['minus'].append(l[1:])
        elif cur is not None and l.startswith('+') and not l.startswith('+++'): cur['plus'].append(l[1:])
    return out
def inserted_only(bl,hl):
    # head minus some lines == base, return inserted line indexes (greedy LCS-free check via difflib)
    import difflib
    sm=difflib.SequenceMatcher(None,bl,hl,autojunk=False); ins=[];ok=True
    for op,a1,a2,b1,b2 in sm.get_opcodes():
        if op=='equal': continue
        if op=='insert': ins.append((b1,b2))
        else: ok=False
    return ok,ins
print('== D5 ruled gate hunks by program')
def ruled(f,brange,newexp,src):
    hs=hunks(T+f); print(f,'hunks -U0:',len(hs))
    if len(hs)!=1: bad(f+' hunk count'); return
    h=hs[0]; bl=show(B,T+f).split('\n')
    rl=h['plus'][0]; was=[x for x in h['plus'] if x.strip().startswith('// was:')]; new=[x for x in h['plus'][1+len(was):]]
    okr=bool(re.match(r'^\s*// RULING \(the coordinator, \d{4}-\d{2}-\d{2}; [^)]*'+re.escape(src),rl)) and not re.search(r'Friday|Wednesday|Tuesday|seat',rl)
    okw=[w.strip()[len('// was: '):] for w in was]==[bl[i-1].strip() for i in range(h['bs'],h['bs']+h['bn'])]
    print('  RULING ok',okr,'| was == B lines %d-%d after blanks:'%(h['bs'],h['bs']+h['bn']-1),okw,'| new lines == ruled:',[x.strip() for x in new]==newexp)
    if not(okr and okw and [x.strip() for x in new]==newexp): bad(f+' ruled form')
ruled('gate_r3.rs',None,['let Ok(seq) = pa.record(&w.ids[p], input("x.y", &big_s, &big_f), t(k)) else { break; };'],'One release-only gate measurement no longer runs to its end')
ruled('gate_r5.rs',None,['let before = snap(&w, &v);','f.put.set(true);','let r = v.receive(&w.ids[V], a2.event(1).unwrap(), t(12));','f.put.set(false);','assert!(matches!(r, Err(AuditError::Receive(_))), "fork evidence: answered {r:?}");','assert_eq!(before, snap(&w, &v), "fork evidence: the member changed although the write failed");'],'design 07 §1.7 step 3')
# fix_notes_pinned RULED 2
hs=hunks(T+'fix_notes_pinned.rs'); bl=show(B,T+'fix_notes_pinned.rs').split('\n'); hl=show(H,T+'fix_notes_pinned.rs').split('\n')
was=[x.strip()[len('// was: '):] for x in hs[0]['plus'] if x.strip().startswith('// was:')]
c1=was==[bl[i].strip() for i in range(317,322)]
c2=hs[0]['bs']==317 and hs[0]['bn']==0 and hs[1]['bs']==319 and hs[1]['bn']==3 and len(hs)==2
c3=hs[1]['plus']==['        chain, None,','        "N2: no empty chain is left after a refused first event (AUDIT-NOTES F1)"'] and hl[323].strip()=='assert_eq!(' and hl[326].strip()==');'
c4=hs[0]['plus'][0].strip()=='// RULING (the coordinator, 2026-12-12; AUDIT-NOTES F1): the empty chain this pinned is no longer left after a refused first event.'
ok,ins=inserted_only([l for i,l in enumerate(bl) if i not in(318,319,320)],[l for i,l in enumerate(hl) if not(317<=i<=322) and i not in(324,325)])
print('fix_notes_pinned: was==B318-322',c1,'| two -U0 hunks @317+0 and @319,3',c2,'| live stmt',c3,'| RULING == a1 text',c4,'| rest equal',ok and not ins)
if not(c1 and c2 and c3 and c4 and ok and not ins): bad('fix_notes_pinned form')
hs=hunks(T+'a3_props.rs'); print('a3_props:',[(h['bs'],h['minus'],h['plus']) for h in hs])
if not(len(hs)==1 and not hs[0]['minus'] and hs[0]['plus']==['        Record::Segment(_) => coagent_audit::budget::SEGMENT_SLOT_MAX,']): bad('a3_props')
hs=hunks(T+'fix_qam1_seat.rs'); print('fix_qam1_seat:',[(h['bs'],h['minus'],h['plus']) for h in hs])
if not(len(hs)==1 and len(hs[0]['minus'])==1 and len(hs[0]['plus'])==1 and hs[0]['minus'][0].startswith('fn qam1_finding_resume_defaults') and hs[0]['plus'][0].startswith('fn ')): bad('fix_qam1_seat')
print('== D6 crate Cargo.toml')
def cargo_chk(bl,hl,label):
    ok,ins=inserted_only(bl,hl)
    lines=[hl[i] for a,b in ins for i in range(a,b)]
    form=all(l.startswith('#') or l=='[[test]]' or re.fullmatch(r'name = "aun_[a-z0-9_]+"',l) for l in lines)
    pos=len(ins)==1 and hl[ins[0][0]-1]=='name = "ae5_email"' and hl[ins[0][1]]=='' and '[lints]' in hl[ins[0][1]+1:ins[0][1]+3]
    print(f'  {label}: inserts only {ok}; blocks {len(ins)}; lines {len(lines)}; form {form}; position after ae5_email/before blank above [lints] {pos}')
    return ok and form and pos
bl=show(B,C+'Cargo.toml').split('\n'); hl=show(H,C+'Cargo.toml').split('\n')
if not cargo_chk(bl,hl,'real'): bad('Cargo.toml')
hl2=list(hl); i=hl2.index('name = "ae5_email"'); x=hl2.pop(3); hl2.insert(i,x)
print('  CONTROL (one base line moved) reported:', not cargo_chk(bl,hl2,'control'))
print('  aun names:',[l for l in hl if l.startswith('name = "aun_')])
print('== D7 build.rs RED')
bb=show(B,C+'build.rs').split('\n'); hb=show(H,C+'build.rs').split('\n')
ok,ins=inserted_only(bb,hb); blk=[hb[i] for a,b in ins for i in range(a,b)]
close=[i for i,l in enumerate(hb) if l.strip()=='];']
print('  inserts only',ok,'blocks',len(ins),'| block:',blk)
print('  block ends right before a `];`:', len(ins)==1 and hb[ins[0][1]].strip()=='];', '| first line a comment:', blk and blk[0].strip().startswith('//'), '| comment lines', sum(1 for l in blk if l.strip().startswith('//')))
names=re.findall(r'"([a-z0-9_]+)"',' '.join(blk))
src=''.join(show(H,C+'src/'+f) for f in g('ls-tree','-r','--name-only',H,'--',C+'src').replace(C+'src/','').split())
used=set(re.findall(r'coagent_audit_red\s*=\s*"([a-z0-9_]+)"',src))
redall=set(re.findall(r'"([a-z0-9_]+)"',' '.join(hb[hb.index(next(l for l in hb if 'RED' in l and '[' in l)):])))
print('  names in block',len(names),names)
print('  cfg names used in src at H not in RED:',sorted(used-redall),'| block names not used in src:',sorted(set(names)-used))
if not ok or len(ins)!=1 or used-redall: bad('build.rs')
ctl=redall-{names[0]}; print('  CONTROL one name removed -> missing:',sorted(used-ctl))
print('== D8 red script rows')
bs=show(B,'scripts/red-controls-audit.sh').split('\n'); hs_=show(H,'scripts/red-controls-audit.sh').split('\n')
ok,ins=inserted_only(bs,hs_); blk=[hs_[i] for a,b in ins for i in range(a,b)]
print('  inserts only',ok,'blocks',len(ins),'lines',len(blk),'| next line after block:',repr(hs_[ins[0][1]]) if ins else None,'| first is comment', blk[0].strip().startswith('#'))
tests_h={}
for f in g('ls-tree','-r','--name-only',H,'--',T).split():
    if f.endswith('.rs') and f.count('/')==3: tests_h[f.split('/')[-1][:-3]]=show(H,f)
stanzas=set(re.findall(r'name = "([a-z0-9_]+)"',show(H,C+'Cargo.toml')))
rows=[l for l in blk if not l.strip().startswith('#')]
def rowchk(r):
    s=r.strip()
    if not(s.startswith('"') and s.endswith('"')): return 'not a quoted string'
    body=s[1:-1]; f=body.split('|')
    if len(f)!=5: return 'fields %d'%len(f)
    if any(c in body for c in '`$') or '"' in body: return 'bad char'
    name,tgt,test,item,ev=f
    if name not in names: return 'name not in block'
    if tgt not in stanzas and tgt not in tests_h: return 'target not a test'
    ct=show(H,C+'Cargo.toml'); m=re.search(r'name = "'+re.escape(tgt)+r'"\npath = "tests/([a-z0-9_]+)\.rs"',ct)
    wrap=tests_h.get(m.group(1),'') if m else tests_h.get(tgt,'')
    fn=test.split('::')[-1]; src=tests_h.get(test.split('::')[-2],'') if '::' in test else wrap
    if not re.search(r'\bfn '+re.escape(fn)+r'\s*\(',src): return 'fn missing'
    if '::' in test:
        mods=test.split('::')[:-1]
        if not all(re.search(r'\bmod '+m_+r'\b',wrap) for m_ in mods): return 'module missing'
    if len(ev)<12: return 'short evidence'
    return 'ok'
res=[(r.strip()[:90],rowchk(r)) for r in rows]
for r,v in res: print('   ',v,'|',r)
if any(v!='ok' for r,v in res): bad('red rows')
print('  CONTROL module not declared ->',rowchk('"evidence_store_error_answered|gate_r3|gate_r5::r5_ok_all_or_nothing_on_every_write_path|AUN-F3|fork evidence: answered"'))
print('  CONTROL row with $ ->',rowchk('"x|aun_chain|aun_refused_input_leaves_no_received_chain|AUN-F1|ev $x here long"'),'| unknown fn ->',rowchk('"%s|aun_chain|no_such_fn|AUN-F1|AUN-F1: empty chain left"'%names[0]))
print('  base ROWS untouched in order:',ok)
print('== D9 src hunks with enclosing items at H (and B for pure deletions)')
def encl(lines,n):
    for i in range(min(n,len(lines))-1,-1,-1):
        m=re.match(r'^\s*(pub(\([a-z]+\))? )?(const |static |fn |struct |enum |impl|mod |trait |type )\s*([A-Za-z_0-9<>&: ]*)',lines[i])
        if m and not lines[i].strip().startswith('//'): return '%d:%s'%(i+1,lines[i].strip()[:70])
    return '?'
for f in ('src/session.rs','src/redact.rs'):
    hl=show(H,C+f).split('\n'); bl=show(B,C+f).split('\n')
    print(' ##',f)
    for h in hunks(C+f):
        e=encl(hl,h['hs']+max(h['hn'],1)-1) if h['hn'] else encl(bl,h['bs'])
        print('   @B%d,%d H%d,%d -%d +%d in %s'%(h['bs'],h['bn'],h['hs'],h['hn'],len(h['minus']),len(h['plus']),e))
        for m in h['minus']: print('      - '+m.rstrip()[:150])
print('== D10 BACKLOG / M0 append-only')
def apponly(p,bl=None,hl=None):
    hs=hunks(p) if bl is None else None
    if bl is not None:
        ok,ins=inserted_only(bl,hl); return ok
    return all(not h['minus'] and h['bn']==0 for h in hs), len(hs)
for p in ('BACKLOG.md','docs/M0-OUTCOMES.md'):
    a,n=apponly(p); print(' ',p,'every -U0 hunk pure +:',a,'hunks',n)
    if not a: bad(p+' not append-only')
    bl=show(B,p).split('\n'); hl=show(H,p).split('\n'); print('   head minus inserted == base:',apponly(None,bl,hl))
    hl2=list(hl); j=next(i for i,l in enumerate(hl2) if len(l)>5); hl2[j]=chr(ord(hl2[j][0])^1)+hl2[j][1:]
    print('   CONTROL one flipped byte in a base line reported:', not apponly(None,bl,hl2))
print('== D11 docs/AUDIT.md hunks')
al=show(H,'docs/AUDIT.md').split('\n')
for h in hunks('docs/AUDIT.md'):
    sec=next((al[i] for i in range(h['hs']-1,-1,-1) if al[i].startswith('#')),'?')
    print('   @B%d,%d H%d,%d -%d +%d under %s'%(h['bs'],h['bn'],h['hs'],h['hn'],len(h['minus']),len(h['plus']),sec[:80]))
print('== D12 pub items, unsafe, deps')
def pubsigs(text):
    L=text.split('\n'); out=[]
    for i,l in enumerate(L):
        if re.match(r'^\s*pub ',l):
            s=[l]; j=i
            while not re.search(r'[{;]\s*$',L[j]) and j+1<len(L) and j-i<20: j+=1; s.append(L[j])
            out.append('\n'.join(s))
    return out
srcs=lambda s: {f:show(s,f) for f in g('ls-tree','-r','--name-only',s,'--',C+'src').split()}
sb,sh=srcs(B),srcs(H)
missing=[];added=[]
for f in sb:
    pb=pubsigs(sb[f]); ph=pubsigs(sh.get(f,''))
    missing+= [(f,x.split('\n')[0].strip()) for x in pb if x not in ph]
    added+= [(f,x.split('\n')[0].strip()) for x in ph if x not in pb]
for f in set(sh)-set(sb): added+=[(f,x) for x in pubsigs(sh[f])]
print('  base pub signatures missing at H:',missing,'| added pub at H:',added)
if missing or added: bad('pub items')
f0=next(f for f in sb if 'pub fn' in sb[f]); txt=sb[f0].replace('pub fn ','pub fn  ',1)
pb=pubsigs(sb[f0]); ph=pubsigs(txt); print('  CONTROL one pub fn line changed reported:',any(x not in ph for x in pb))
add=[l for l in g('diff','-U0',B,H,'--','crates').splitlines() if l.startswith('+') and not l.startswith('+++')]
print('  added lines holding `unsafe`:',[l for l in add if re.search(r'\bunsafe\b',l)])
print('  [dependencies]/[dev-dependencies] sections at B == H:', re.findall(r'(?s)\[(?:dev-)?dependencies\].*?(?=\n\[)',show(B,C+'Cargo.toml'))==re.findall(r'(?s)\[(?:dev-)?dependencies\].*?(?=\n\[)',show(H,C+'Cargo.toml')))
print('FAILS',FAIL if FAIL else 'none')
