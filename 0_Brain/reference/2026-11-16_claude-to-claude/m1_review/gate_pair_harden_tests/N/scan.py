import sys, re, hashlib, urllib.parse
# usage: scan.py <files...> -- <needles...>   ; needles never printed
i=sys.argv.index('--'); files=sys.argv[1:i]; needles=sys.argv[i+1:]
def variants(n):
    v={n, n.replace(' ','\\ ').replace('!','\\!'), urllib.parse.quote(n), urllib.parse.quote(n,safe=''),
       re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-'), n.replace(' ','_'), n.replace(' ','')}
    return {x for x in v if len(x)>=3}
base=set(open('/private/tmp/qph-fc59c31/n/bl_d.txt','rb').read().split(b'\n'))
tot=0
for n in needles:
    h=hashlib.sha256(n.encode()).hexdigest()[:12]
    for f in files:
        data=open(f,'rb').read()
        for v in variants(n):
            for m in re.finditer(re.escape(v.encode()), data, re.I):
                s=data.rfind(b'\n',0,m.start())+1; e=data.find(b'\n',m.end()); line=data[s:e if e>=0 else None]
                same = line[1:] in base if line.startswith(b'+') else False
                tot+=1; print(f'HIT needle={h} file={f.split("/")[-1]} byte={m.start()} base_identical_line={same}')
print('total hits', tot, 'needles', len(needles), 'files', len(files))
