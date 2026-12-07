# nscan.py <files-list> <commits-file> -- needles... : every needle, any case, in plain, URL-encoded,
# backslash-escaped, JSON \u-escaped and UTF-16LE forms, over each file WHOLE and the commit messages.
# Prints only file:offset:form:needle-index (never the needle text).
import sys, urllib.parse, re
i=sys.argv.index('--'); files=[l for l in open(sys.argv[1]).read().split('\n') if l]; commits=sys.argv[2]; needles=[n for n in sys.argv[i+1:] if len(n)>=3]
def forms(n):
    f={'plain':n.encode(),'url':urllib.parse.quote(n).encode(),'url+':urllib.parse.quote_plus(n).encode(),
       'bslash':n.replace('\\','\\\\').replace('/','\\/').encode(),'json_u':''.join('\\u%04x'%ord(c) for c in n).encode(),'utf16le':n.encode('utf-16-le')}
    return f
hits=0; scanned=0
for path in files+[commits]:
    try: data=open(path,'rb').read()
    except Exception as e: print('UNREADABLE',path,e); continue
    scanned+=1; low=data.lower()
    for k,n in enumerate(needles):
        for name,b in forms(n).items():
            pat=re.compile(re.escape(b),re.I) if name!='utf16le' else re.compile(re.escape(b),re.I)
            for m in pat.finditer(data):
                hits+=1
                if '--counts' not in sys.argv[:i]: print(f'HIT {path} @{m.start()} form={name} needle#{k}')
print(f'scanned {scanned} files, {len(needles)} needles, hits {hits}')
if '--counts' in sys.argv[:i]:
    import collections
    C=collections.Counter()
    for path in files+[commits]:
        data=open(path,'rb').read()
        for k,n in enumerate(needles): C[k]+=len(re.findall(re.escape(n.encode()),data,re.I))
    for k,c in C.most_common():
        if c: import hashlib; print('COUNT',c,'needle#%d'%k,'sha256:'+hashlib.sha256(needles[k].encode()).hexdigest()[:12])
