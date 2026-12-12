# prove.py : step B of ADDENDUM-1. Every scratch tree against a fresh archive of N3 (Q/n3c), and each mutant's hunk against its prep_ log.
import sys,os,re,subprocess,difflib
Q='/private/tmp/r3qa'; LIB='crates/coagent-roster/src/lib.rs'; PROP='crates/coagent-roster/src/proposal.rs'; PRB='crates/coagent-roster/tests/qa_rn3_probe.rs'
def cmp(a,b):
  r=subprocess.run(['/usr/bin/python3','-B','-I',Q+'/prog/trees.py',a,b],capture_output=True,text=True); assert r.returncode==0,r.stderr
  L=r.stdout.strip().split('\n'); m=re.match(r'paths differing (\d+); files (\d+); links (\d+)',L[-1]); return [x.split(') ',1)[1] for x in L[:-1]],L,int(m[1]),int(m[3])
# control: a planted byte, link and missing file are each reported
c=Q+'/plantB'
if not os.path.isdir(c):
  for s in 'xy':
    os.makedirs(f'{c}/{s}/d'); open(f'{c}/{s}/same','w').write('1'); open(f'{c}/{s}/d/byte','w').write('1' if s=='x' else '2'); os.symlink('same' if s=='x' else 'd',f'{c}/{s}/ln'); os.symlink('same',f'{c}/{s}/ln2')
  open(c+'/x/gone','w').write('1')
p,L,n,k=cmp(c+'/x',c+'/y'); print('CONTROL',L); assert sorted(p)==['d/byte','gone','ln'] and n==3 and k==2
rd=lambda f: open(f,'rb').read()
bad=0
def chk(t,want):
  global bad
  p,L,n,k=cmp(Q+'/n3c',Q+'/'+t); ok=sorted(p)==sorted(want) and k==3; bad+=not ok; print(t,'|',' ; '.join(L),'| as named' if ok else '| UNLIKE',want)
for t in ('n','c'): chk(t,[])
mut={'qm1':LIB,'qm3':LIB,'y2':LIB,'x9':LIB,'yl':LIB,'a1':LIB,'a2':LIB,'a3':LIB,'o1':LIB,'o2':LIB,'o3':LIB,'yp':PROP}
for t,f in mut.items():
  chk(t,[f]); d=[x for x in difflib.unified_diff(rd(f'{Q}/n3c/{f}').decode().split('\n'),rd(f'{Q}/{t}/{f}').decode().split('\n'),lineterm='') if x and x[0] in '+-' and x[:3] not in ('+++','---')]
  g=open(f'{Q}/logs/prep_{t}.log').read().split('\n'); q=[x for x in g if x and x[0] in '+-' and x[:3] not in ('+++','---')]
  s=d==q and bool(q); bad+=not s; print('   hunk lines',len(d),'prep log lines',len(q),'equal',s,'| control, one dropped, equal',d[1:]==q)
  for x in d: print('     ',x)
pm={'p1':None,'p2':'a1','p3':'a2','p4':'a3','p5':'o1','p6':'o2','p7':'o3'}
for t,m in pm.items():
  chk(t,[PRB]+([mut[m]] if m else [])); a=rd(f'{Q}/{t}/{PRB}')==rd(Q+'/prog/qa_rn3_probe.rs'); b=(not m) or rd(f'{Q}/{t}/{mut[m]}')==rd(f'{Q}/{m}/{mut[m]}'); bad+=(not a)+(not b); print('   probe byte-equal',a,'| mutant file equal to',m,b,'| prep_p log names',[l for l in open(f'{Q}/logs/prep_{t}.log').read().split('\n') if l][1:3])
print('UNLIKE total',bad); sys.exit(1 if bad else 0)
