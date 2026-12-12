import sys,re,hashlib,urllib.parse,subprocess
Q='/private/tmp/qk3n/o/';R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files';X4='d552acab558fe7800a35e7795241eada37ee174a'
needles=[n for n in dict.fromkeys(a.strip() for a in sys.argv[1:]) if len(n)>2]
pats=[]
for n in needles:
    v={n,n.replace('\\','\\\\'),n.replace(' ','\\ ').replace('!','\\!'),urllib.parse.quote(n),urllib.parse.quote(n,safe=''),re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-'),re.sub(r'[^a-z0-9]+','_',n.lower()).strip('_')}
    v={x for x in v if len(x)>2}
    pats.append((hashlib.sha256(n.encode()).hexdigest()[:12],re.compile('|'.join((r'(?<![A-Za-z])%s(?![A-Za-z])' if len(x)<7 else '%s')%re.escape(x) for x in v),re.I)))
shape={'toolu':r'toolu_[A-Za-z0-9]+','uuid':r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}','hex64':r'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])','hex32':r'(?<![0-9a-f])[0-9a-f]{32}(?![0-9a-f])','mail':r'[\w.+-]+@[\w-]+\.[a-z]{2,}','cred':r'-----BEGIN|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{16,}|xox[bp]-|eyJ[A-Za-z0-9_-]{10,}','card':r'\bcard[-_ ]?(?:id)?[-_ #:]?[0-9a-f]*\d[0-9a-f]*\b'}
pats+=[(k,re.compile(v,re.I)) for k,v in shape.items()]
def scan(t): return [k for k,p in pats if p.search(t)]
f=None;ad=[]
for l in open(Q+'x4n.diff',encoding='utf-8').read().split('\n'):
    if l.startswith('+++ '): f=l[6:]
    elif l.startswith('+'): ad.append((f,l[1:]))
base={f:set(subprocess.run(['git','-C',R,'show',f'{X4}:{f}'],capture_output=True,text=True).stdout.split('\n')) for f in {a for a,_ in ad}}
print('needles',len(needles),'shapes',len(shape),'added lines',len(ad))
for i,(f,t) in enumerate(ad):
    for k in scan(t): print('HIT',f,'added#',i,k,'BASE' if t in base[f] else 'NEW')
for c in('d552acab','1efb5e1c','ecf58203','1fb59430'):
    for t in open(Q+f'msg_{c}.txt').read().split('\n'):
        for k in scan(t): print('MSG',c,k,'TRAILER' if t.startswith('Co-Authored-By') else 'TEXT')
# planted controls, under Q only
open(Q+'plant_line.txt','w').write('\n'.join(t for _,t in ad)+'\nplanted '+needles[0]+' here\n')
open(Q+'plant.bin','wb').write(b'\0\xff\x01'+needles[0].encode()+b'\0\xfe')
print('CONTROL line',sum(bool(scan(t)) for t in open(Q+'plant_line.txt').read().split('\n')[-2:-1]),'binary',len([k for k,p in pats if p.search(open(Q+'plant.bin','rb').read().decode('latin1'))]))
