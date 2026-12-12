"""Makes every tree of the check from archives: one edit each, harness where needed. usage: mk.py"""
import ast,os,re,subprocess,sys,shutil,hashlib
sys.path.insert(0,'/private/tmp/qn2/prog'); from my_mutants import MY
Q='/private/tmp/qn2/'; R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
E='/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_audit_notes_tests/'
AB='/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_QA-AUDIT-NOTES-2_AFTER-BLIND.md'
N='77bac8fe342578f5c97a4aa2c2ad16d639d9a031';H='190b740a40f5fed5a84cadeaf1ee7ae92a881c1e';T='94035dd55989c8f480b66b1fc48677b448b1cf91'
RED='crates/coagent-audit/src/redact.rs'; SES='crates/coagent-audit/src/session.rs'
sha=lambda b: hashlib.sha256(b).hexdigest()
def tree(name,c):
    d=Q+name; os.mkdir(d)
    a=subprocess.Popen(['git','-C',R,'archive',c],stdout=subprocess.PIPE); t=subprocess.run(['tar','-x','-C',d],stdin=a.stdout); assert a.wait()==0 and t.returncode==0
def harness(name,rd,tm):
    c=Q+name+'/crates/coagent-audit/'
    for on,f,st in ((rd,E+'harness/qan_rd.rs',E+'harness/qan_rd.stanza'),(tm,Q+'prog/qn2_time.rs',Q+'prog/qn2_time.stanza')):
        if not on: continue
        b=open(f,'rb').read(); p=c+'tests/'+os.path.basename(f); assert not os.path.exists(p); open(p,'wb').write(b)
        assert open(p,'rb').read()==b; open(c+'Cargo.toml','ab').write(open(st,'rb').read())
def edit(name,f,pairs,want=None):
    p=Q+name+'/'+f; s=open(p).read(); clean=open(Q+'n/'+f).read(); assert s==clean
    for o,n in pairs:
        bo,bn=s.count(o),s.count(n); assert bo==1,(name,bo); dbl=(s+s).count(o)
        s=s.replace(o,n,1); print(f'{name}: before old {bo} new {bn} (doubled copy {dbl}); after old {s.count(o)} new {s.count(n)}; line {clean[:clean.index(o)].count(chr(10))+1}')
    open(p,'w').write(s)
ab=open(AB).read().split('\n')
line=lambda start:[l for l in ab if l.startswith(start)]
code=lambda l: re.findall(r'`( {16,}[^`]*)`',l)
i=[k for k,l in enumerate(ab) if l.startswith('`                let held')]; assert len(i)==1; i=i[0]
x2o=code(ab[i])[0]+'\n'+code(ab[i+1])[0]+'\n'; x2n=code(ab[i+2])[0]+'\n'
ya=code(line('- **Y-A,')[0]); ys=code(line('- **Y-S,')[0]); yq=code(line('- **Y-Q,')[0]); print('taken',ya,ys,yq)
src=open(Q+'n/'+RED).read().split('\n'); seven='\n'.join(src[608:615])+'\n'
assert src[608]=='        SENSITIVE_NAME_PARTS.iter().any(|p| {' and src[614]=='            let mut i = 0;'
SPEC=None
for n in ast.parse(open(E+'scripts/plant.py').read()).body:
    if isinstance(n,ast.Assign) and n.targets[0].id=='SPEC': SPEC=ast.literal_eval(n.value)
P={'x1':(RED,SPEC['x1'][2]),'x4':(RED,SPEC['x4'][2]),'x5':(RED,SPEC['x5'][2]),'x8':(SES,SPEC['x8'][2]),'x2p':(RED,[(x2o,x2n)]),
 'yc':(RED,[(seven,'        let mut i = 0;\n'+'\n'.join(src[608:614])+'\n')]),
 'ya':(RED,[(ya[0]+'\n',ya[1]+'\n')]),'ys':(RED,[(ys[0]+'\n',ys[1]+'\n')]),'yq':(RED,[(yq[0]+'\n',yq[1]+'\n'+yq[0]+'\n')]),
 'y1':(RED,[MY['y1'][1:]]),'y3':(RED,[MY['y3'][1:]]),'pl1':(RED,SPEC['pl1'][2])}
print('Y-S text equals my Y2:',(ys[0]+'\n',ys[1]+'\n')==MY['y2'][1:])
for nm,c,rd,tm in (('rh',H,1,0),('rn',N,1,0),('pt',N,0,1),('ptt',T,0,1),('t',T,0,0),('c',N,0,0)): tree(nm,c); harness(nm,rd,tm)
for nm,(f,pairs) in P.items(): tree(nm,N); edit(nm,f,pairs); harness(nm,nm[0] in 'yp',nm=='yq')
print('harness sha256 source',sha(open(E+'harness/qan_rd.rs','rb').read()),'copy in rn',sha(open(Q+'rn/crates/coagent-audit/tests/qan_rd.rs','rb').read()))
for nm in ['rn','pt','c']+list(P):
    d=subprocess.run(['diff','-r','-u','--no-dereference',Q+'n',Q+nm],capture_output=True).stdout.decode(); open(Q+'diff_'+nm+'.txt','w').write(d)
    print(nm,'files that differ:',re.findall(r'^(?:diff .*/n/|Only in )(\S+)',d,re.M),'hunks',len(re.findall(r'^@@',d,re.M)))
