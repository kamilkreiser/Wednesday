# treecmp.py <a> <b>: every path (links by target, never followed), bytes compared; diffs shown
import os,sys,difflib
def tree(d):
    o={}
    for r,ds,fs in os.walk(d,followlinks=False):
        for n in ds+fs:
            p=os.path.join(r,n); k=os.path.relpath(p,d)
            if os.path.islink(p): o[k]=('link',os.readlink(p).encode())
            elif os.path.isdir(p): o[k]=('dir',b'')
            else: o[k]=('file',open(p,'rb').read())
    return o
a,b=tree(sys.argv[1]),tree(sys.argv[2])
for k in sorted(set(a)|set(b)):
    if a.get(k)==b.get(k): continue
    if k not in b: print('ONLY A',k)
    elif k not in a: print('ONLY B',k,len(b[k][1]))
    else:
        print('DIFF',k)
        sys.stdout.writelines(difflib.unified_diff(a[k][1].decode().splitlines(1),b[k][1].decode().splitlines(1),'h/'+k,'copy/'+k,n=1))
print('paths',len(a),len(b))
