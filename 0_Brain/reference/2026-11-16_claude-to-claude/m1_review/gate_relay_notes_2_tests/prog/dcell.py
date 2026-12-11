import subprocess,sys,re,ast,hashlib
R,H,H0,D=sys.argv[1:5]
def g(*a,inp=None): return subprocess.run(['git','-C',R,*a],capture_output=True,check=True,input=inp).stdout
def show(sha,p): return g('show',f'{sha}:{p}')
out=[]
def say(*a): print(*a); 
SCOPE=['crates/coagent-cli/tests/rn_identity_notes.rs','crates/coagent-relay/tests/rn_slow_reader.rs','crates/coagent-relay/red-controls/run.py','crates/coagent-cli/src/args.rs','crates/coagent-cli/README.md','crates/coagent-cli/tests/identity_cli.rs','crates/coagent-cli/src/identity_file.rs','BACKLOG.md']
def outside(a,b): return [p for p in g('diff','--name-only',a,b).decode().split('\n') if p and p not in SCOPE]
say('1 paths H0..H:',len(g('diff','--name-only',H0,H).decode().split()),'outside scope:',outside(H0,H),'| control D..H0 outside:',outside(D,H0))
def prefix(a,b): return b.startswith(a)
# BACKLOG
a,b=show(H0,'BACKLOG.md'),show(H,'BACKLOG.md'); say('2 BACKLOG H0 prefix of H:',prefix(a,b),len(a),len(b),'| control (one byte flipped in H0 copy):',prefix(a[:100]+bytes([a[100]^1])+a[101:],b))
# rn_identity_notes
a,b=show(H0,'crates/coagent-cli/tests/rn_identity_notes.rs'),show(H,'crates/coagent-cli/tests/rn_identity_notes.rs'); say('3 rn_identity_notes H0 prefix:',prefix(a,b),len(a),len(b),'| control:',prefix(a[:-5]+b'X'+a[-4:],b))
# run.py
a,b=show(H0,'crates/coagent-relay/red-controls/run.py').decode(),show(H,'crates/coagent-relay/red-controls/run.py').decode()
al,bl=a.split('\n'),b.split('\n')
def runcheck(al,bl):
    # find insertion: bl == al[:k] + block + al[k:]
    k=0
    while k<len(al) and al[k]==bl[k]: k+=1
    n=len(bl)-len(al)
    ok= bl[k+n:]==al[k:]
    return k,n,ok,bl[k:k+n]
k,n,ok,blk=runcheck(al,bl)
say('4 run.py: H0 lines kept in order with one block:',ok,'block at H line',k+1,'len',n,'| line before block:',bl[k-1][:40],'| line after:',repr(bl[k+n]))
sw=list(al); sw[10],sw[11]=sw[11],sw[10]; say('  control (two H0 lines swapped):',runcheck(sw,bl)[2])
# USAGE
def usage_span(t):
    i=t.index('USAGE'); s=t.index('"',i); e=t.index('";',s+1); return t.count('\n',0,s)+1,t.count('\n',0,e)+1
a,b=show(H0,'crates/coagent-cli/src/args.rs').decode(),show(H,'crates/coagent-cli/src/args.rs').decode()
d=g('diff','-U0',H0,H,'--','crates/coagent-cli/src/args.rs').decode()
hunks=re.findall(r'@@ -(\d+),?(\d*) \+(\d+),?(\d*) @@',d)
say('5 args.rs hunks',hunks,'USAGE span H0',usage_span(a),'H',usage_span(b))
# identity_file: non //! lines equal
def strip(t): return [l for l in t.split('\n') if not l.lstrip().startswith('//!')]
a,b=show(H0,'crates/coagent-cli/src/identity_file.rs').decode(),show(H,'crates/coagent-cli/src/identity_file.rs').decode()
d=g('diff','-U0',H0,H,'--','crates/coagent-cli/src/identity_file.rs').decode()
ch=[l for l in d.split('\n') if l and l[0] in '+-' and not l.startswith(('+++','---'))]
print('   ch:',[c[:12] for c in ch]); say('6 identity_file changed lines',len(ch),'all //!:',all(l[1:].startswith('//!') for l in ch),'| non-//! equal:',strip(a)==strip(b),len(strip(b)),'| control (one code byte changed):',strip(a)==strip(b.replace('fn temp_name_base','fn temp_name_basf',1)))
# identity_cli one line 769
d=g('diff','-U0',H0,H,'--','crates/coagent-cli/tests/identity_cli.rs').decode()
say('7 identity_cli hunks',re.findall(r'@@ .* @@',d))
# README words
a,b=show(H0,'crates/coagent-cli/README.md').decode(),show(H,'crates/coagent-cli/README.md').decode()
d=g('diff','-U0',H0,H,'--','crates/coagent-cli/README.md').decode(); say('8 README hunks',re.findall(r'@@ .* @@',d))
def para(t,key):
    ps=t.split('\n\n'); return [x for x in ps if key in x][0]
pa,pb=para(a,'What is and is not checked'),para(b,'What is and is not checked')
OLDC=', and `ls -l` then shows `+` or `@` after the permissions.'
NEWC='. Use `ls -le` for this, not `ls -l`: the `@` that `ls -l` prints after the permissions also appears on files that have no access-control entry.'
fa=' '.join(pa.split()); fb=' '.join(pb.split())
say('  README paragraph: H0 with old clause replaced == H:',fa.count(OLDC)==1 and fa.replace(OLDC,NEWC)==fb,'| control (one word dropped):',fa.replace(OLDC,NEWC)==fb.replace(' beta.',' .'))
say('  other paragraphs equal:',a.replace(pa,'')==b.replace(pb,''))
# rn_slow_reader
a,b=show(H0,'crates/coagent-relay/tests/rn_slow_reader.rs').decode(),show(H,'crates/coagent-relay/tests/rn_slow_reader.rs').decode()
import difflib
al,bl=a.split('\n'),b.split('\n')
sm=difflib.SequenceMatcher(None,al,bl,autojunk=False)
HELPER=['/// Attaching and making a channel (each holds 5 s waits of its own): 30 s, then the test fails.','async fn bounded_setup<T>(what: &str, f: impl Future<Output = T>) -> T {','    match tokio::time::timeout(Duration::from_secs(30), f).await {','        Ok(v) => v,','        Err(_) => panic!("timed out: {what}"),','    }','}','']
bad=[]
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': continue
    rem,add=al[i1:i2],bl[j1:j2]
    lines=list(range(i1+1,i2+1))
    if all(l.lstrip().startswith(('//!','///')) for l in rem+add) and (set(lines)<= {14,15,63,183} or (not rem)):
        kind='comment place H0 %s'%lines
        if not set(lines)<= {14,15,63,183}: bad.append(('comment outside places',lines,add))
    elif not rem and add in (HELPER,HELPER[:-1],['']+HELPER[:-1]): kind='helper block'
    else:
        unw=[re.sub(r'bounded_setup\("[^"]*", (.*)\)\.await',r'\1.await',l) for l in add]
        kind='wrap' if unw==rem else 'OTHER'
        if kind=='OTHER': bad.append((tag,lines,rem,add))
    print('   rn_slow_reader',tag,'H0',i1+1,'-',i2,'H',j1+1,'-',j2,kind)
say('9 rn_slow_reader outside grant:',bad)
# frozen trees
def tree(sha,p): return g('rev-parse',f'{sha}:{p}').decode().strip()
for p in ['crates/coagent-relay/src','apps','scripts','crates/coagent-daemon']:
    say('10 tree',p,len({tree(s,p) for s in (D,H0,H)})==1)
say('   control crates/coagent-cli/src D/H0/H distinct ids:',len({tree(s,'crates/coagent-cli/src') for s in (D,H0,H)}))
fl=[l.split('\t')[1] for l in g('ls-tree','-r',H,'crates/coagent-cli/src').decode().split('\n') if l]
neq=[f for f in fl if g('rev-parse',f'{H0}:{f}')!=g('rev-parse',f'{H}:{f}')]
say('11 cli/src files differing H0..H:',neq)
# pub/unsafe
d=g('diff',H0,H).decode()
add=[l for l in d.split('\n') if l.startswith('+') and not l.startswith('+++')]
chg=[l for l in d.split('\n') if l and l[0] in '+-' and not l.startswith(('+++','---'))]
say('12 added/removed lines with pub item:',[l for l in chg if re.match(r'^[+-]\s*pub(\(|\s)',l)],'| added lines with unsafe:',[l for l in add if 'unsafe' in l])
pubs=[l for l in show(H,'crates/coagent-cli/src/identity_file.rs').decode().split('\n') if re.match(r'\s*pub fn',l)]
lib=show(H,'crates/coagent-cli/src/lib.rs').decode().split('\n')
say('   controls: pub fn lines in identity_file.rs:',len(pubs),'| lib.rs:5 unsafe hit:','unsafe' in lib[4],repr(lib[4]))

bt='\n'.join(bl); ht='\n'.join(HELPER)
say('9b helper block occurs in H:',bt.count(ht))
bl2=bt.replace(ht,'',1).split('\n')
sm=difflib.SequenceMatcher(None,al,bl2,autojunk=False); bad=[]
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal': continue
    rem,add=al[i1:i2],bl2[j1:j2]; lines=list(range(i1+1,i2+1))
    if rem and all(l.lstrip().startswith(('//!','///')) for l in rem+add) and set(lines)<={14,15,63,183}: kind='comment place H0 %s'%lines
    else:
        unw=[re.sub(r'bounded_setup\("[^"]*", (.*)\)\.await',r'\1.await',l) for l in add]
        kind='wrap' if unw==rem else 'OTHER'
        if kind=='OTHER': bad.append((tag,lines,rem,add))
    print('   9b',tag,'H0',i1+1,'-',i2,kind)
say('9b rn_slow_reader outside grant:',bad)
# control: one byte moved outside the grant
bl3=list(bl2); bl3[30]=bl3[30]+' '
sm=difflib.SequenceMatcher(None,al,bl3,autojunk=False)
ctl=[(t,i1) for t,i1,i2,j1,j2 in sm.get_opcodes() if t!='equal' and not (al[i1:i2] and all(l.lstrip().startswith(('//!','///')) for l in al[i1:i2]+bl3[j1:j2])) and [re.sub(r'bounded_setup\("[^"]*", (.*)\)\.await',r'\1.await',l) for l in bl3[j1:j2]]!=al[i1:i2]]
say('   9b control (a space added to H line 31 after helper removal) reported:',ctl)
