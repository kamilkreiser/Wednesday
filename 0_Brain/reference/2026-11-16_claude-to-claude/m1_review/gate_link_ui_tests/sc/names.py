# Cell (N) byte scan. Needles come ONLY from argv after "--"; never printed, never written.
# Inputs: added lines of `git diff -U0 M H` (lines starting "+" but not "+++ "), and each commit
# message of M..H; with --plant FILE, also the lines of FILE (the control).
import sys, subprocess, hashlib, re, urllib.parse, json
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
M='82617aeec08413eade5180d3596ca2eebd44e22b'; H='113217d39a05075a82efba41a4e833835ac74500'
args=sys.argv[1:]; i=args.index('--'); opts=args[:i]; needles=[n for n in args[i+1:] if n]
plant=opts[opts.index('--plant')+1] if '--plant' in opts else None
def h12(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
def forms(n):
    f={n.lower()}
    f.add(urllib.parse.quote(n).lower()); f.add(urllib.parse.quote_plus(n).lower())
    f.add(n.replace('/','\\').lower()); f.add(n.replace('/','\\\\').lower()); f.add(n.replace(' ','\\ ').lower())
    f.add(''.join('\\u%04x'%ord(c) for c in n).lower())
    f.add(json.dumps(n)[1:-1].lower())
    return {x for x in f if x}
lines=[]; f=None; ln=0
d=subprocess.run(['git','-C',R,'diff','-U0','--no-color',M,H],capture_output=True,text=True,check=True).stdout
for L in d.split('\n'):
    if L.startswith('+++ '): f=L[6:]; continue
    if L.startswith('@@'):
        ln=int(re.match(r'@@ -\S+ \+(\d+)',L).group(1)); continue
    if L.startswith('+'):
        lines.append((f,ln,L[1:])); ln+=1
nb=sum(1 for _,_,t in lines if t.strip()=='')
msgs=subprocess.run(['git','-C',R,'log','--format=%H%x00%B%x01',f'{M}..{H}'],capture_output=True,text=True,check=True).stdout
for chunk in msgs.split('\x01'):
    chunk=chunk.strip('\n')
    if not chunk: continue
    sha,body=chunk.split('\x00',1)
    for k,t in enumerate(body.split('\n'),1): lines.append(('commit:'+sha[:7],k,t))
if plant:
    for k,t in enumerate(open(plant).read().split('\n'),1): lines.append(('PLANT:'+plant,k,t))
binnum=subprocess.run(['git','-C',R,'diff','--numstat',M,H],capture_output=True,text=True).stdout
print('binary files in diff:',[l for l in binnum.split('\n') if l.startswith('-')])
print(f'scanned: {len(lines)} lines ({nb} blank added lines included) ; needles {len(needles)}')
hits=0
for n in needles:
    F=forms(n); c=0; where=[]
    for fl,k,t in lines:
        tl=t.lower()
        if any(x in tl for x in F):
            c+=1; where.append(f'{fl}:{k}')
    if c: print(f'NEEDLE {h12(n)} hits {c} at {where[:8]}')
    hits+=c
print('NAME HITS',hits)
CS=re.compile(r'[0-9]{1,8}(-[a-z]{1,32}){3}')
cs=[f'{fl}:{k}' for fl,k,t in lines if CS.search(t)]
print('CODE-SHAPE HITS',len(cs),cs[:40])
