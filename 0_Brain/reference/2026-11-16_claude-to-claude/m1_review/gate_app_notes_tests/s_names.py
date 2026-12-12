# names.py <planted needle> <needle>... : needles only from the command line; prints counts and 12-hex hashes
import sys,re,subprocess,hashlib,urllib.parse
Q='/private/tmp/qapn-6c2db79'; R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H='6c2db79743a91bd9483d8204f16cd0c192c45782'; M='1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac'
g=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,check=True).stdout
diff=g('diff',M,H); add=[]; inh=False
for l in diff.split(b'\n'):
    if l.startswith(b'diff --git'): inh=True
    elif l.startswith(b'@@'): inh=False
    elif not inh and l.startswith(b'+'): add.append(l[1:])
msgs=g('log','--format=%B',M+'..'+H)
def forms(n):
    s=re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-')
    return {f.lower().encode() for f in (n,n.replace(' ','\\ '),urllib.parse.quote(n),s,s.replace('-','_')) if len(f)>1}
def hits(t,ns):
    t=t.lower(); o=[]
    for n in ns:
        c=sum(len(re.findall(re.escape(f) if len(f)>5 else rb'(?<![a-z0-9])'+re.escape(f)+rb'(?![a-z0-9])',t)) for f in forms(n))
        if c: o.append((hashlib.sha256(n.encode()).hexdigest()[:12],c))
    return o
A=b'\n'.join(add); P=sys.argv[1]; N=sys.argv[2:]
print('added lines scanned:',len(add),'(every + line inside a hunk, headers left out); message bytes:',len(msgs),'; needles:',len(N))
print('hits added lines:',hits(A,N)); print('hits messages:',hits(msgs,N))
f=g('show',H+':apps/desktop/src-tauri/tests/ln_start_callers.rs')
open(Q+'/plant_text.rs','wb').write(f+b'// '+P.encode()+b'\n'); open(Q+'/plant.bin','wb').write(bytes(range(256))+P.encode()+b'\x00\xff')
print('control text:',hits(open(Q+'/plant_text.rs','rb').read(),[P]),'without the plant:',hits(f,[P])); print('control binary:',hits(open(Q+'/plant.bin','rb').read(),[P]))
SH={'toolu':rb'toolu_[A-Za-z0-9]+','uuid':rb'(?i)[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}','hex32+':rb'(?i)(?<![0-9a-f])[0-9a-f]{32,}(?![0-9a-f])','hex7-40 in messages':None,'credential':rb'(?i)(?:sk-[a-z0-9]{8}|ghp_|AKIA[0-9A-Z]{8}|BEGIN [A-Z ]*PRIVATE KEY|(?:api[_-]?key|password|secret|token)\s*[=:]\s*[\'"][^\'"]{6,})','home path':rb'/Users/[A-Za-z0-9._-]+','mail':rb'[A-Za-z0-9._-]+@[A-Za-z0-9-]+\.[a-z]{2,}'}
for k,r in SH.items():
    if r:
        for w,t in (('added',A),('messages',msgs)):
            m=re.findall(r,t); print('shape',k,w,len(m),sorted({hashlib.sha256(x).hexdigest()[:12] for x in m})[:6])
bad=b'toolu_abc12 01234567-89ab-cdef-0123-456789abcdef '+b'a1'*16+b' sk-abcdefgh1 /Users/someone x@y.org'
print('shape control:',[k for k,r in SH.items() if r and re.search(r,bad)])
print('trailer lines in messages:',msgs.count(b'Co-Authored-By:'),'of commits',len(g('rev-list',M+'..'+H).split()))
