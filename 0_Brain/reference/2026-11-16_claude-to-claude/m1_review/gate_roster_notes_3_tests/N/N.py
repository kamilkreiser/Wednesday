# needles: argv + run-time reads; prints counts and 12-hex hashes, never a needle nor a line
import sys,os,re,subprocess,hashlib,getpass,socket,urllib.parse
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
g=lambda *a: subprocess.run(['git','-C',R,*a],capture_output=True,check=True).stdout
N3='8424e22b12a3de50cd2cb4b4cd54090385a6c95d';T3='2405b13356e907f9e2631c40072a33b1416d1634';N='7c16ef9490c1ae8de99002eb24e9f5525c98c9ef'
C='/Volumes/Laptop-DEV/!CODING'
strong=list(sys.argv[1:])+[getpass.getuser(),socket.gethostname(),socket.gethostname().split('.')[0],'/Users/','/Volumes/','Laptop-DEV','!CODING','Claude to Claude',os.path.expanduser('~'+getpass.getuser())]
fold=[]
for d in os.listdir(C):
  if d.startswith('.') or not os.path.isdir(C+'/'+d): continue
  fold.append(d)
  if d not in ('Claude to Claude',): 
    try: fold+=[x for x in os.listdir(C+'/'+d) if os.path.isdir(f'{C}/{d}/{x}') and not x.startswith('.')]
    except OSError: pass
def forms(n):
  return {n,re.sub(r'([^A-Za-z0-9])',r'\\\1',n),urllib.parse.quote(n,safe=''),urllib.parse.quote(n),re.sub(r'[^A-Za-z0-9]+','-',n).strip('-'),re.sub(r'[^A-Za-z0-9]+','_',n).strip('_')}
need={}
for k,l in (('strong',strong),('folder',fold)):
  for n in l:
    for f in forms(n):
      if len(f)>=3: need.setdefault(f.lower(),k)
def scan(name,b):
  t=b.decode('utf-8','replace').lower(); tot=0
  for n,k in sorted(need.items()):
    c=t.count(n)
    if c:
      w=len(re.findall(r'(?<![a-z0-9])'+re.escape(n)+r'(?![a-z0-9])',t)); tot+=c
      print(f'  {name}: needle {hashlib.sha256(n.encode()).hexdigest()[:12]} ({k}, {len(n)} characters) hits {c}, as a whole word {w}')
  print(f'{name}: total {tot}')
add=[l[1:] for l in g('diff','-U0',N,N3).decode().split('\n') if l.startswith('+') and not l.startswith('+++ ')]
print('needles',len(need),'(forms); added lines scanned',len(add),'(lines of git diff -U0 N N3 beginning +, the two +++ headers aside)')
txt='\n'.join(add); scan('added lines',txt.encode())
for s in (T3,N3):
  m=g('log','-1','--format=%B',s).decode(); body='\n'.join(l for l in m.split('\n') if not l.startswith('Co-Authored-By:'))
  scan('message '+s[:8]+' without its trailer',body.encode()); print('  trailer lines',m.count('Co-Authored-By:'))
  txt+='\n'+body
for nm,p in {'toolu':r'toolu_[A-Za-z0-9]+','uuid':r'\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b','hex32+':r'(?<![0-9a-fA-F])[0-9a-fA-F]{32,64}(?![0-9a-fA-F])','card id':r'general-c2c-','mail':r'[\w.+-]+@[\w-]+\.\w+','credential':r'(?i)(BEGIN [A-Z ]*PRIVATE KEY|sk-[A-Za-z0-9]{16}|ghp_|AKIA[0-9A-Z]{12}|xox[bp]-|(password|secret|token|api_?key)\s*[:=]\s*["\'][^"\']+)'}.items():
  print('shape',nm,len(re.findall(p,txt)),'| control',len(re.findall(p,'toolu_ab1 123e4567-e89b-12d3-a456-426614174000 '+'ab'*16+' general-c2c-x a@b.co password = "x"')))
os.makedirs('/private/tmp/r3qa/plant',exist_ok=True)
f=g('show',f'{N3}:crates/coagent-roster/tests/rn_removed_keys.rs')
open('/private/tmp/r3qa/plant/line.rs','wb').write(f+b'// '+strong[0].encode()+b'\n'); open('/private/tmp/r3qa/plant/bin','wb').write(b'\0\1\2'+strong[0].encode()+b'\0\xff')
scan('CONTROL planted line',open('/private/tmp/r3qa/plant/line.rs','rb').read()); scan('CONTROL planted binary',open('/private/tmp/r3qa/plant/bin','rb').read())
