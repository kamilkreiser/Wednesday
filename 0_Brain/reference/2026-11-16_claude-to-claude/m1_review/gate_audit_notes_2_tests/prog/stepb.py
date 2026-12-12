"""Step B: fresh archives of N, T, H; every tree laid against its source with diff -r --no-dereference."""
import os,re,subprocess,hashlib,sys
Q='/private/tmp/qn2/'; R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
C={'n0c':'77bac8fe342578f5c97a4aa2c2ad16d639d9a031','t0c':'94035dd55989c8f480b66b1fc48677b448b1cf91','h0c':'190b740a40f5fed5a84cadeaf1ee7ae92a881c1e'}
for d,c in C.items():
    os.mkdir(Q+d)
    a=subprocess.Popen(['git','-C',R,'archive',c],stdout=subprocess.PIPE); t=subprocess.run(['tar','-x','-C',Q+d],stdin=a.stdout)
    assert a.wait()==0 and t.returncode==0; print('archive',d,c,'files',sum(len(f) for _,_,f in os.walk(Q+d)))
def diff(a,b): return subprocess.run(['diff','-r','-u','--no-dereference',Q+a,Q+b],capture_output=True)
def norm(s):  # drop the time stamps and the tree name of the header lines
    out=[]
    for l in s.split('\n'):
        if l.startswith(('--- ','+++ ')): l=l.split('\t')[0]
        out.append(re.sub(r'/private/tmp/qn2/(n0c|t0c|h0c|n)(?=/|:| |$)','SRC',l))
    return '\n'.join(out)
AC='crates/coagent-audit/'
H=open(Q+'rn/'+AC+'tests/qan_rd.rs','rb').read(); print('qan_rd.rs sha256',hashlib.sha256(H).hexdigest())
TP=open(Q+'prog/qn2_time.rs','rb').read()
def show(a,b,want_only,want_hunks):
    r=diff(a,b); s=r.stdout.decode()
    files=re.findall(r'^diff .* (\S+)$',s,re.M); only=re.findall(r'^Only in (\S+): (\S+)$',s,re.M)
    plus=[l for l in s.split('\n') if re.match(r'^[+-](?![+-]{2} )',l)]
    other=[l for l in s.split('\n') if l and not re.match(r'^(diff |--- |\+\+\+ |@@ |[ +\-\\]|Only in )',l)]
    on=sorted(x[1] for x in only); ch=sorted(f.split('/'+b+'/')[-1] for f in files)
    ok= on==sorted(want_only) and ch==sorted(want_hunks) and not other and r.stderr==b''
    print(f'{b} against {a}: rc {r.returncode}; only in one side {only}; files changed {ch}; other lines {other[:3]}; stderr {r.stderr[:80]!r}; AS NAMED {ok}')
    return s
for a,b in (('n0c','n'),('n0c','c'),('t0c','t')): show(a,b,[],[])
for a,b in (('n0c','pt'),('t0c','ptt')):
    s=show(a,b,['qn2_time.rs'],[AC+'Cargo.toml']); print('   stanza lines',[l for l in s.split('\n') if l[:1] in '+-' and l[:3] not in('+++','---')],'probe cmp-equal',open(Q+b+'/'+AC+'tests/qn2_time.rs','rb').read()==TP)
def harn(b): return open(Q+b+'/'+AC+'tests/qan_rd.rs','rb').read()==H
for a,b,ch in (('n0c','rn',[]),('h0c','rh',[]),('n0c','pl1',[AC+'src/redact.rs'])):
    s=show(a,b,['qan_rd.rs'],[AC+'Cargo.toml']+ch); print('   harness equal',harn(b),[l for l in s.split('\n') if l[:1] in '+-' and l[:3] not in('+++','---')])
S={'x8':'session.rs'}
for m in ['x1','x2p','x4','x5','x8','yc','ya','ys','y1','y3','yq']:
    on=(['qan_rd.rs'] if m[0]=='y' else [])+(['qn2_time.rs'] if m=='yq' else [])
    s=show('n0c',m,on,[AC+'src/'+S.get(m,'redact.rs')]+([AC+'Cargo.toml'] if m[0]=='y' else []))
    old=open(Q+'diff_'+m+'.txt').read(); print('   equal to its diff_ file (names and time stamps apart)',norm(s)==norm(old),'harness equal',harn(m) if m[0]=='y' else '-','| edit',[l for l in s.split('\n') if l[:1] in '+-' and l[:3] not in('+++','---') and 'test' not in l and 'name = ' not in l and len(l)>1])
for m in ('pl1','rn','pt'):
    src='n0c'; print(m,'equal to its diff_ file',norm(diff(src,m).stdout.decode())==norm(open(Q+'diff_'+m+'.txt').read()))
# control: a tree that does differ is reported
print('control: t against n0c names files',re.findall(r'^diff .*/n0c/(\S+) ',diff('n0c','t').stdout.decode(),re.M))
