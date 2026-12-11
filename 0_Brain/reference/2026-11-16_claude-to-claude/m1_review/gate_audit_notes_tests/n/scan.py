# (N) scanner. Needles come ONLY from argv (never written to a file). Prints per needle a 12-hex hash and counts.
# Scope: added lines of `git diff B H` (lines starting '+' not '+++'), every commit message of B..H, and any
# extra files given after '--files'. Variants per needle: plain, backslash-escaped (space/!/' -> \x), URL-encoded,
# slug (lowercase, non-alnum runs -> '-'); matched case-insensitively. Id shapes: toolu_, UUID, 32-hex, 64-hex runs.
import sys, subprocess, hashlib, re, urllib.parse
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
B='82617aeec08413eade5180d3596ca2eebd44e22b'; H='190b740a40f5fed5a84cadeaf1ee7ae92a881c1e'
args=sys.argv[1:]; files=[]
if '--files' in args: i=args.index('--files'); files=args[i+1:]; args=args[:i]
needles=[a for a in dict.fromkeys(args) if len(a)>=3]
def h12(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
def variants(n):
    v={n, re.sub(r'([ !\'"])',r'\\\1',n), urllib.parse.quote(n), urllib.parse.quote(n,safe=''), re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-')}
    return [x for x in v if len(x)>=3]
def g(*a): return subprocess.run(['git','-C',R]+list(a),capture_output=True,check=True).stdout.decode('utf-8','replace')
units=[]  # (where, text, base_identical)
cur=None; blines={}
for l in g('diff','-U0',B,H).split('\n'):
    if l.startswith('+++ '): cur=l[6:] if l.startswith('+++ b/') else l[4:]; blines[cur]=None; continue
    if l.startswith('+') and cur:
        if blines[cur] is None:
            try: blines[cur]=set(g('show',f'{B}:{cur}').split('\n'))
            except subprocess.CalledProcessError: blines[cur]=set()
        units.append((cur,l[1:],l[1:] in blines[cur]))
nadded=len(units)
for m in g('log','--format=%H%x00%B%x01',f'{B}..{H}').split('\x01'):
    if '\x00' in m:
        sha,body=m.strip('\n').split('\x00',1)
        for ln in body.split('\n'): units.append(('msg '+sha[:7],ln,False))
for f in files:
    data=open(f,'rb').read().decode('latin-1')
    for ln in data.split('\n'): units.append(('file '+f.rsplit('/',1)[-1],ln,False))
print('added lines scanned',nadded,'(rule: lines of `git diff -U0 B H` starting with + and not +++), message lines',sum(1 for u in units if u[0].startswith('msg')),'extra-file lines',sum(1 for u in units if u[0].startswith('file')))
print('needles',len(needles))
tot=0
for n in needles:
    pats=[re.compile(re.escape(v),re.I) for v in variants(n)]
    hits=[(w,t,bi) for (w,t,bi) in units if any(p.search(t) for p in pats)]
    if not hits: continue
    graded=[x for x in hits if not x[2]]
    print(f'needle {h12(n)}: hits {len(hits)} (base-identical {len(hits)-len(graded)})')
    for w,t,bi in hits[:12]:
        words=set(re.findall(r'[A-Za-z0-9_.\-@/]+',t)); inw=[x for x in words if any(p.search(x) for p in pats)]
        print(f'   {"BASE-IDENT" if bi else "GRADED"} {w} word-hashes {[h12(x) for x in inw][:4]} word-is-needle {[x.lower()==n.lower() for x in inw][:4]}')
    tot+=len(graded)
shapes={'toolu':r'toolu_[A-Za-z0-9]+','uuid':r'\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b','hex64':r'(?<![0-9a-fA-F])[0-9a-fA-F]{64}(?![0-9a-fA-F])','hex32':r'(?<![0-9a-fA-F])[0-9a-fA-F]{32}(?![0-9a-fA-F])'}
for k,p in shapes.items():
    hs=[(w,t,bi) for (w,t,bi) in units if re.search(p,t)]
    print(f'shape {k}: hits {len(hs)} graded {sum(1 for x in hs if not x[2])}')
    for w,t,bi in hs[:10]:
        if not bi: print(f'   {w}: {[h12(m) for m in re.findall(p,t)][:3]} line {t.strip()[:100]!r}')
print('GRADED NEEDLE HITS',tot)
