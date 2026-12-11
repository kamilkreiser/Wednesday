import subprocess,re,hashlib,os
repo=os.environ['repo']; g=lambda *a:subprocess.run(['git','-C',repo,*a],capture_output=True,check=True).stdout
N,H,D,M,X=[os.environ[k] for k in 'NHDMX']
ok=lambda c:'OK' if c else 'DIFFERS'
names=lambda a,b:sorted(g('diff','--name-only',a,b).decode().split('\n')[:-1])
print('parents',ok(g('log','-1','--format=%P',X).decode().split()==[H,M]))
print('M X == D H',len(names(M,X)),ok(names(M,X)==names(D,H)),'| H X == D M',len(names(H,X)),ok(names(H,X)==names(D,M)),'| control lists differ:',names(M,X)!=names(D,M))
def ents(s):
    r={}
    for l in g('ls-tree','-r','-z',s).split(b'\0'):
        if l: m,p=l.split(b'\t',1); mode,t,o=m.split(); r[p]=(mode,o.decode())
    return r
eX,eH,eM=ents(X),ents(H),ents(M)
for side,e,l in (('H',eH,names(D,H)),('M',eM,names(D,M))):
    bad=[p for p in l if p!='BACKLOG.md' and eX.get(p.encode())!=e.get(p.encode())]
    print('blobs at X equal',side,len(l)-1,'paths, differ:',bad)
b=lambda s:g('show',s+':BACKLOG.md'); bx,bm,bh,bd=b(X),b(M),b(H),b(D)
def proof(x): return x.startswith(bm) and bh.startswith(bd) and x[len(bm):]==bh[len(bd):]
fl=bytearray(bx); fl[-100]^=1; fl2=bytearray(bx); fl2[100]^=1
print('BACKLOG M prefix + lane suffix',len(bm),'+',len(bh)-len(bd),'=',len(bx),ok(proof(bx)),'| controls:',proof(bytes(fl)),proof(bytes(fl2)))
open('/private/tmp/qrn2-7c16ef9/BACKLOG_X.md','wb').write(bx); open('/private/tmp/qrn2-7c16ef9/BACKLOG_marker.md','wb').write(bx+b'<<<<<<< planted\n')
def build(e):
    root={}
    for p,(m,o) in e.items():
        d=root; ps=p.split(b'/')
        for q in ps[:-1]: d=d.setdefault(q,{})
        d[ps[-1]]=(m,o)
    def h(d):
        it=[]
        for n,v in d.items():
            if isinstance(v,dict): it.append((n+b'/',b'40000',n,h(v)))
            else: it.append((n,v[0],n,v[1]))
        body=b''.join(m+b' '+n+b'\0'+bytes.fromhex(o) for _,m,n,o in sorted(it))
        return hashlib.sha1(b'tree %d\0'%len(body)+body).hexdigest()
    return h(root)
t=lambda s:g('rev-parse',s+'^{tree}').decode().strip()
print('control builder H',ok(build(eH)==t(H)),'M',ok(build(eM)==t(M)))
res=bm+bh[len(bd):]; e=dict(eM)
for p in names(D,H): 
    if p!='BACKLOG.md':
        if p.encode() in eH: e[p.encode()]=eH[p.encode()]
        else: e.pop(p.encode(),None)
e[b'BACKLOG.md']=(eM[b'BACKLOG.md'][0],hashlib.sha1(b'blob %d\0'%len(res)+res).hexdigest())
print('X^{tree}',t(X),'derived',build(e),ok(build(e)==t(X)),'BACKLOG blob',e[b'BACKLOG.md'][1])
msg=g('log','-1','--format=%B',X).decode(); print('message non-empty lines',[l for l in msg.split('\n') if l.strip()])
