# tree comparer: trees.py A B -> every path that differs; links by readlink, files by bytes
import os,sys
def walk(r):
  d={}
  for b,ds,fs in os.walk(r,followlinks=False):
    for n in ds+fs:
      p=os.path.join(b,n); k=os.path.relpath(p,r)
      d[k]=('L',os.readlink(p)) if os.path.islink(p) else (('D',) if os.path.isdir(p) else ('F',p))
  return d
A,B=walk(sys.argv[1]),walk(sys.argv[2]); n=0; links=files=0
for k in sorted(set(A)|set(B)):
  a,b=A.get(k),B.get(k)
  if a is None or b is None or a[0]!=b[0]: print('DIFF (set/kind)',k); n+=1; continue
  if a[0]=='L':
    links+=1
    if a!=b: print('DIFF (link)',k); n+=1
  if a[0]=='F':
    files+=1
    if open(a[1],'rb').read()!=open(b[1],'rb').read(): print('DIFF (bytes)',k); n+=1
print(f'paths differing {n}; files {files}; links {links}')
