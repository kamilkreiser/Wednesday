# usage: python3 -B -I scan.py <needle>...   (needles only on the command line; output: counts and 12-hex hashes)
import sys, subprocess, re, hashlib, urllib.parse, os
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H='cf0e2bea9e9359dad177ee15093d2430eed1ba01'; D='d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c'
Q='/private/tmp/qdl-cf0e2be/ncell'
args=sys.argv[1:]
if args and args[0]=="--dir": args=args[2:]+sorted(os.listdir(sys.argv[2]))
needles=[n for n in args if len(n)>=3]
def variants(n):
    v={n, n.replace(' ','\\ '), urllib.parse.quote(n), urllib.parse.quote(n,safe=''), re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-'), n.replace('!','\\!')}
    return {x for x in v if len(x)>=3}
def h12(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
diff=subprocess.run(['git','-C',R,'diff',D,H],capture_output=True).stdout.decode('utf-8','replace').splitlines()
added=[]; cur=None
for l in diff:
    if l.startswith('+++ '): cur=l[6:]; continue
    if l.startswith('+') and not l.startswith('+++'): added.append((cur,l[1:]))
msgs=subprocess.run(['git','-C',R,'log','--format=%B',f'{D}..{H}'],capture_output=True).stdout.decode().splitlines()
def dlines(p):
    r=subprocess.run(['git','-C',R,'show',f'{D}:{p}'],capture_output=True)
    return set(r.stdout.decode('utf-8','replace').splitlines()) if r.returncode==0 else set()
cache={}
def scan(items, label):
    total=0
    for n in needles:
        vs=variants(n); hits=0; baseid=0
        for (p,l) in items:
            low=l.lower()
            if any(v.lower() in low for v in vs):
                if p and p not in cache: cache[p]=dlines(p)
                if p and l in cache[p]: baseid+=1
                else: hits+=1
        if hits or baseid: print(f'  {label}: needle#{h12(n)} new-line hits {hits}, base-identical {baseid}')
        total+=hits
    return total
print('added lines scanned:', len(added), '(rule: lines of `git diff D H` starting "+" but not "+++")', '; commit message lines:', len(msgs), '; needles:', len(needles))
t=scan(added,'added'); t+=scan([(None,m) for m in msgs],'commit msg')
print('TOTAL new-line needle hits:', t)
ids={'toolu':r'toolu_[A-Za-z0-9]+','uuid':r'[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}','hex64':r'(?<![0-9a-fA-F])[0-9a-fA-F]{64}(?![0-9a-fA-F])','hex32':r'(?<![0-9a-fA-F])[0-9a-fA-F]{32}(?![0-9a-fA-F])'}
for k,rx in ids.items():
    c=[(p,l) for p,l in added if re.search(rx,l)]+[(None,m) for m in msgs if re.search(rx,m)]
    print(f'id shape {k}: {len(c)}', [(p, h12(l)) for p,l in c][:5])
# planted controls
pl=os.path.join(Q,'planted'); os.makedirs(pl,exist_ok=True)
src=subprocess.run(['git','-C',R,'show',f'{H}:crates/coagent-daemon/tests/dl_saved_port.rs'],capture_output=True).stdout.decode()
open(os.path.join(pl,'dl_saved_port.rs'),'w').write(src+'// planted '+needles[0]+'\n')
open(os.path.join(pl,'blob.bin'),'wb').write(b'\x00\x01\xff'+needles[-1].encode()+b'\x00')
for f in ['dl_saved_port.rs','blob.bin']:
    data=open(os.path.join(pl,f),'rb').read().decode('latin-1').lower()
    fired=[h12(n) for n in needles if any(v.lower() in data for v in variants(n))]
    print('planted control', f, 'fired for', fired)
