import sys,os,urllib.parse,json
# usage: namescan.py <listfile-of-paths> -- needle1 needle2 ...   (needles only on the command line)
i=sys.argv.index('--'); files=open(sys.argv[1]).read().split('\n'); needles=[n for n in sys.argv[i+1:] if n]
def forms(n):
    f={'plain':n.lower()}
    f['url']=urllib.parse.quote(n).lower(); f['bs-escaped']=n.replace('\\','\\\\').lower(); f['json-u']=json.dumps(n)[1:-1].lower()
    f['json-uall']=''.join('\\u%04x'%ord(c) for c in n)
    return {k:v for k,v in f.items() if v}
hits=0; nfiles=0
for p in files:
    if not p: continue
    b=open(p,'rb').read(); nfiles+=1; low=b.lower()
    try: u16=b.decode('utf-16-le').lower()
    except Exception: u16=None
    for k,n in enumerate(needles):
        for fn,v in forms(n).items():
            if v.encode() in low: print(f'HIT needle#{k} {fn} {p}'); hits+=1
        if n.lower().encode('utf-16-le') in low: print(f'HIT needle#{k} utf-16-le-bytes {p}'); hits+=1
print(f'scanned {nfiles} files, {len(needles)} needles, {hits} hits')
