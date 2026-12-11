# usage: python3 -B -I o1count.py <repo> <sha> [plantfile]   folds whitespace runs to one space per file, counts old/new O-1 forms
import sys,subprocess,re
repo,sha=sys.argv[1],sys.argv[2]
OLD="an access-control entry, and `ls -l` then shows `+` or `@` after the permissions"
OLDS="then shows `+` or `@`"
NEW="Use `ls -le` for this, not `ls -l`: the `@` that `ls -l` prints after the permissions also appears on files that have no access-control entry"
ls=subprocess.run(['git','-C',repo,'ls-tree','-r','-z',sha],capture_output=True,check=True).stdout.split(b'\0')
ents=[l.split(b'\t',1) for l in ls if l]
blobs=[(m.split()[2].decode(),p.decode('utf-8','replace')) for m,p in ents if m.split()[1]==b'blob']
inp=''.join(b+'\n' for b,_ in blobs).encode()
out=subprocess.run(['git','-C',repo,'cat-file','--batch'],input=inp,capture_output=True,check=True).stdout
pos=0; data={}
for b,p in blobs:
    nl=out.index(b'\n',pos); hdr=out[pos:nl].split(); size=int(hdr[2]); data[p]=out[nl+1:nl+1+size]; pos=nl+1+size+1
if len(sys.argv)>3:  # control: replace one file's content with plantfile's
    pp=sys.argv[3]; tgt=sys.argv[4]; data[tgt]=open(pp,'rb').read()
tot={'old':0,'oldshort':0,'new':0}
for p,d in sorted(data.items()):
    t=re.sub(r'\s+',' ',d.decode('utf-8','replace'))
    # also a fold that drops comment markers between wrapped lines
    c=(t.count(OLD),t.count(OLDS),t.count(NEW))
    if any(c): print('%-50s old=%d oldshort=%d new=%d'%(p,*c))
    for k,v in zip(tot,c): tot[k]+=v
print('files',len(data),'TOTAL',tot)
