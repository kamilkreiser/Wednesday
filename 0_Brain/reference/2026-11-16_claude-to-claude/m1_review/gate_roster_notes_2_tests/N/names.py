# needles are built at run time from the arguments after '--' and the folder names; never written or printed.
import sys,re,hashlib,urllib.parse,os
i=sys.argv.index('--'); files=sys.argv[1:i]; nd=set(); raw=list(sys.argv[i+1:])
root='/Volumes/Laptop-DEV/!CODING'; skip={'coagent','Claude to Claude','docs','scripts','tools','worktrees','archive','apps','src'}
for a in os.scandir(root):
    if a.is_dir():
        raw.append(a.name)
        for b in os.scandir(a.path):
            if b.is_dir() and b.name not in skip and not re.match(r'^(\d_|\.)',b.name): raw.append(b.name)
for n in raw:
    n=n.strip()
    if len(n)<4: continue
    for f in (n,n.replace(' ','\\ ').replace('!','\\!'),urllib.parse.quote(n),urllib.parse.quote(n,safe=''),re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-'),re.sub(r'[^a-z0-9]+','_',n.lower()).strip('_'),re.sub(r'[^A-Za-z0-9]','-',n)):
        if len(f)>=4: nd.add(f.lower())
print('needles',len(raw),'forms',len(nd))
shapes={'toolu':r'toolu_[A-Za-z0-9]+','uuid':r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b','hex32':r'(?<![0-9a-f])[0-9a-f]{32}(?![0-9a-f])','hex64':r'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])','email':r'[\w.+-]+@[\w-]+\.[\w.]+','cred':r'(?i)(BEGIN [A-Z ]*PRIVATE KEY|sk-[a-z0-9]{12,}|gh[pousr]_[a-z0-9]{20,}|AKIA[0-9A-Z]{16}|(?:password|secret|token|api_key)\s*[:=]\s*["\'][^"\']{6,})'}
for f in files:
    b=open(f,'rb').read(); t=b.decode('utf-8','replace'); l=t.lower()
    h=[(hashlib.sha256(n.encode()).hexdigest()[:12],l.count(n)) for n in nd if n in l]
    print(f.split('/')[-1],'bytes',len(b),'needle hits',sorted(h),'shapes',{k:len(re.findall(p,t)) for k,p in shapes.items() if re.search(p,t)})
