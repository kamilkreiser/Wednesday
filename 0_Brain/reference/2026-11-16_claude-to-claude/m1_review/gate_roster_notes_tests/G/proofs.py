# usage: proofs.py <result> <D file> <other> <yours>   -> each proof PASS/FAIL; exit 0 iff all pass
import sys
r,d,o,y=[open(p,'rb').read() for p in sys.argv[1:5]]
R,Dl,O,Y=[x.decode().split('\n') for x in (r,d,o,y)]
def subseq(a,b):
    it=iter(b); return all(any(x==z for z in it) for x in a)
ok=True
def P(name,c):
    global ok; ok&=c; print(('PASS ' if c else 'FAIL ')+name)
P('no conflict marker',not any(l.startswith(('<<<<<<< ','>>>>>>> ','||||||| ')) or l=='=======' for l in R))
P('D is a subsequence of result',subseq(Dl,R))
P('other side is a subsequence',subseq(O,R))
P('your side is a subsequence',subseq(Y,R))
so,sy=set(O),set(Y); P('every result line is a line of one side',all(l in so or l in sy for l in R))
import difflib
added=sum(len(b) - 0 for tag,a1,a2,b1,b2 in difflib.SequenceMatcher(None,Dl,Y,autojunk=False).get_opcodes() if tag=='insert' for b in [Y[b1:b2]])
P(f'line count = other {len(O)} + your added {added} (result {len(R)})',len(R)==len(O)+added)
if o.startswith(d) and y.startswith(d):
    P('byte: D prefix of both sides',True)
    P('byte: other side is a byte prefix of result',r.startswith(o))
    P('byte: your added bytes are a byte suffix of result',r.endswith(y[len(d):]))
    P('byte: size is the sum',len(r)==len(o)+len(y)-len(d))
else: print('byte proofs: not applicable (a side is not D followed by added bytes)')
sys.exit(0 if ok else 1)
