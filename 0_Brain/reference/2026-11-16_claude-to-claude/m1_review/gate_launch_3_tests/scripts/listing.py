# listing.py <root>... : JSON {root: [[relpath_hex, type, size, mode, link_hex, sha256]]} without following links
import os, sys, json, hashlib, stat
def walk(root):
    out=[]
    rb=os.fsencode(root)
    def one(p, rel):
        st=os.lstat(p); m=st.st_mode
        if stat.S_ISLNK(m): out.append([rel.hex(),'l',st.st_size,oct(m&0o7777),os.readlink(p).hex(),None])
        elif stat.S_ISDIR(m):
            out.append([rel.hex(),'d',0,oct(m&0o7777),None,None])
            for n in sorted(os.listdir(p)): one(os.path.join(p,n), rel+b'/'+n if rel else n)
        elif stat.S_ISREG(m):
            h=hashlib.sha256()
            try:
                with open(p,'rb') as f:
                    for c in iter(lambda:f.read(1<<20),b''): h.update(c)
                d=h.hexdigest()
            except OSError as e: d='unreadable:'+str(e.errno)
            out.append([rel.hex(),'f',st.st_size,oct(m&0o7777),None,d])
        else: out.append([rel.hex(),'o',st.st_size,oct(m&0o7777),None,None])
    if os.path.lexists(rb): one(rb,b'')
    return out
print(json.dumps({os.fsencode(r).hex(): walk(r) for r in sys.argv[1:]}))
