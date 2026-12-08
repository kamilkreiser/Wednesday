# Name scan: needles from argv only (never written). Prints per-hit count and 12-hex hash.
import sys,hashlib,urllib.parse,json,os
args=sys.argv[1:]; sep=args.index('--'); files=args[:sep]; needles=[n for n in args[sep+1:] if n]
def forms(n):
    f={n.lower()}
    f.add(urllib.parse.quote(n).lower()); f.add(urllib.parse.quote(n,safe='').lower())
    f.add(n.replace('\\','\\\\').replace(' ','\\ ').replace('/','\\/').lower())
    f.add(''.join('\\u%04x'%ord(c) for c in n).lower())
    f.add(json.dumps(n)[1:-1].lower())
    return [(x.encode(),'b') for x in f]+[(n.lower().encode('utf-16-le'),'u16')]
tot=0
for path in files:
    data=open(path,'rb').read().lower()
    for n in needles:
        h=hashlib.sha256(n.encode()).hexdigest()[:12]
        c=0
        for fb,_ in forms(n): c+=data.count(fb)
        if c: print(f"HIT {os.path.basename(path) if path.startswith('/private/tmp/qwz') and '/n/' in path else path}\t{h}\t{c}"); tot+=c
print("NEEDLES",len(needles),"FILES",len(files),"TOTAL",tot)
