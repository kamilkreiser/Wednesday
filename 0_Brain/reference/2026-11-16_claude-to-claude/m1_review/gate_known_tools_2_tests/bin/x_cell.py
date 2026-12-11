import subprocess, hashlib, re
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H='88fd7ba855d8a0b8364c385ab66a68178a434e87'; H0='75805f2e4ebb969293b82d665b25787116ed7f4c'
D='82617aeec08413eade5180d3596ca2eebd44e22b'; M='fc59c31c648cbfaf0d3c1846ca25af8904edc860'
X='8d4b3194f895f41025558b38c8c613a5346ca4af'
def g(*a, raw=False):
    o=subprocess.run(['git','-C',R]+list(a),capture_output=True,check=True).stdout
    return o if raw else o.decode()
def names(a,b): return sorted(l for l in g('diff','--name-only',a,b).split('\n') if l)
P=print
P('parents of X:', g('rev-list','--parents','-n','1',X).split()[1:], '(expect H0 then M)')
P('X tree', g('rev-parse',X+'^{tree}').strip())
dm=names(D,M); dh0=names(D,H0)
P('D..M',len(dm),'D..H0',len(dh0),'both sides:',sorted(set(dm)&set(dh0)))
xh0=names(H0,X); xm=names(M,X)
P('H0..X == D..M:', xh0==dm, len(xh0)); P('M..X == D..H0:', xm==dh0, len(xm))
for p in dm:
    if p=='BACKLOG.md': continue
    try: a=g('rev-parse',f'{X}:{p}').strip()
    except subprocess.CalledProcessError: a='ABSENT'
    try: b=g('rev-parse',f'{M}:{p}').strip()
    except subprocess.CalledProcessError: b='ABSENT'
    P('  X=M' if a==b else '  DIFF', p)
for p in dh0:
    if p=='BACKLOG.md': continue
    P('  X=H0' if g('rev-parse',f'{X}:{p}').strip()==g('rev-parse',f'{H0}:{p}').strip() else '  DIFF', p)
bd,bh0,bm,bx=[g('show',f'{c}:BACKLOG.md',raw=True) for c in (D,H0,M,X)]
P('sizes D/H0/M/X',len(bd),len(bh0),len(bm),len(bx))
sh0=bh0[len(bd):]; sm=bm[len(bd):]
P('D prefix of H0, M:', bh0[:len(bd)]==bd, bm[:len(bd)]==bd)
P('X == D+Msuffix+H0suffix:', bx==bd+sm+sh0, '; X == D+H0suffix+Msuffix:', bx==bd+sh0+sm)
P('added lines M',sm.count(b'\n'),'H0',sh0.count(b'\n'),'X lines',bx.count(b'\n'),'X blob',g('rev-parse',f'{X}:BACKLOG.md').strip())
ctl=bytearray(bx); ctl[len(bd)+5]^=1; P('control flipped byte in M part: equal?', bytes(ctl)==bd+sm+sh0)
def markers(b): return sum(1 for l in b.split(b'\n') if re.match(rb'^(<<<<<<<|=======|>>>>>>>)( |$)',l))
P('markers X:BACKLOG',markers(bx),'H:BACKLOG',markers(g('show',f'{H}:BACKLOG.md',raw=True)))
tot=0
for p in names(X,H)+names(H0,X):
    try: tot+=markers(g('show',f'{H}:{p}',raw=True))
    except subprocess.CalledProcessError: pass
P('markers over every file changed H0..X or X..H, at H:',tot)
P('control planted:', markers(bx+b'<<<<<<< HEAD\nx\n=======\ny\n>>>>>>> M\n'))
# tree derivation
def entries(c):
    out=g('ls-tree','-r','-z',c,raw=True).split(b'\0')
    d={}
    for e in out:
        if not e: continue
        meta,path=e.split(b'\t',1); mode,typ,sha=meta.split(b' ')
        d[path]=(mode,sha)
    return d
def treehash(d):
    root={}
    for path,(mode,sha) in d.items():
        parts=path.split(b'/'); node=root
        for q in parts[:-1]: node=node.setdefault(q,{})
        node[parts[-1]]=(mode,sha)
    def h(node):
        items=[]
        for name,v in node.items():
            if isinstance(v,dict): items.append((name+b'/',b'40000',name,bytes.fromhex(h(v))))
            else: items.append((name,v[0],name,bytes.fromhex(v[1].decode())))
        items.sort(key=lambda t:t[0])
        body=b''.join(m+b' '+n+b'\0'+s for _,m,n,s in items)
        return hashlib.sha1(b'tree %d\0'%len(body)+body).hexdigest()
    return h(root)
for c,n in ((M,'M'),(H0,'H0'),(H,'H')):
    P('control',n,'computed',treehash(entries(c)),'git',g('rev-parse',c+'^{tree}').strip())
e=entries(H0); em=entries(M); ed=entries(D)
for p in set(em)|set(ed):
    if em.get(p)!=ed.get(p):
        if p in em: e[p]=em[p]
        else: e.pop(p,None)
blob=subprocess.run(['git','-C',R,'hash-object','--stdin'],input=bd+sm+sh0,capture_output=True,check=True).stdout.decode().strip()
P('hash-object of D+Msuffix+H0suffix:',blob)
e[b'BACKLOG.md']=(e[b'BACKLOG.md'][0],blob.encode())
P('derived X tree',treehash(e),'git',g('rev-parse',X+'^{tree}').strip())
