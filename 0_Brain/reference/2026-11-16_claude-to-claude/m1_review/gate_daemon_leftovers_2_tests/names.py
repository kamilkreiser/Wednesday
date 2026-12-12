# needles: argv[2:], never printed; argv[1] = 'scan' ; reads Q/work/nm/* files
import sys,re,hashlib,urllib.parse,subprocess,os
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; Q='/private/tmp/qdl2-58ef160/work/nm/'
H='58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3';H1='cf0e2bea9e9359dad177ee15093d2430eed1ba01';X='78e12ef57da6061af95b11f9e4f0ac4b457415ab'
g=lambda *a:subprocess.run(['git','-C',R,*a],check=True,capture_output=True).stdout
SKIP=re.compile(r"^(coagent|docs|src|tools|tests|scripts|[0-9]_.*|_.*|\..*|node_modules|archive|agents|skills|assets|public|data|app|web|backend|frontend|dist|build|lib|hooks|examples)$",re.I)
B="/Volumes/Laptop-DEV/!CODING"; FN=set()
for a in os.scandir(B):
    if a.is_dir():
        FN.add(a.name); FN.update(b.name for b in os.scandir(a.path) if b.is_dir())
FN={n for n in FN if not SKIP.match(n)}; print("folder names",len(FN),sorted(FN),file=sys.stderr)
nd=sorted({n for n in list(FN)+sys.argv[1:] if len(n)>=3})
def pats(n):
    s=re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-')
    fs={n,re.sub(r'([ !&()])',r'\\\1',n),urllib.parse.quote(n),urllib.parse.quote(n,safe=''),s,s.replace('-','_'),s.replace('-','')}
    return [re.compile(rb'(?<![A-Za-z])'+re.escape(f.encode())+rb'(?![a-z])',re.I) for f in fs if len(f)>=3]
P={n:pats(n) for n in nd}; hh=lambda n:hashlib.sha256(n.encode()).hexdigest()[:12]
SH={'tool-id':rb'toolu_[A-Za-z0-9]+','uuid':rb'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b','hex32':rb'\b[0-9a-fA-F]{32}\b','hex64':rb'\b[0-9a-fA-F]{64}\b','hex40':rb'\b[0-9a-f]{40}\b','cred':rb'(?i)(sk-[A-Za-z0-9-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY|(password|secret|token|api_?key)\s*[=:]\s*["\'][^"\']{6,})','email':rb'[\w.+-]+@[\w-]+\.[\w.]+'}
def scan(label,lines,old=()):
    k=0
    for i,l in enumerate(lines,1):
        for n in nd:
            if any(p.search(l) for p in P[n]): k+=1; print('HIT',label,i,'needle',hh(n),'BASE-IDENTICAL' if l in old else ('TRAILER' if l.startswith(b'Co-Authored-By: ') else 'NEW'))
        for s,p in SH.items():
            if re.search(p,l): k+=1; print('SHAPE',label,i,s,'TRAILER' if l.startswith(b'Co-Authored-By: ') else 'NEW')
    return k
f=None;A={}
hd=True
for l in g('diff','-U0',X,H).split(b'\n'):
    if l.startswith(b'diff --git'): hd=True; f=l.split(b' b/')[-1].decode(); A[f]=[]
    elif l.startswith(b'@@'): hd=False
    elif not hd and l.startswith(b'+'): A[f].append(l[1:])
t=0
for f,ls in A.items():
    old=set(g('show',X+':'+f).split(b'\n')); t+=len(ls); print(f,'added lines',len(ls),'hits',scan(f,ls,old))
for c in g('log','--first-parent','--format=%H',H1+'..'+H).decode().split(): print('message',c[:12],'hits',scan('msg '+c[:12],g('log','-1','--format=%B',c).split(b'\n')))
print('needles',len(nd),'added lines scanned',t)
os.makedirs(Q,exist_ok=True)
ls=list(A['crates/coagent-daemon/tests/dl_orphan.rs']); ls.insert(5,b'// planted '+nd[0].encode()); print('control text:',scan('planted-text',ls))
b=b'\x00\xff'+nd[-1].encode()+b'\x00'; print('control binary:',scan('planted-binary',[b]))
