"""cmp.py INPUT.hex A.tsv B.tsv : byte comparison per input; direction by where the mask stands. Control: one flipped byte."""
import sys
inp,fa,fb=sys.argv[1:4]; show=int(sys.argv[4]) if len(sys.argv)>4 else 12
I=open(inp).read().split('\n')[:-1]; A=open(fa).read().split('\n')[:-1]; B=open(fb).read().split('\n')[:-1]
assert len(I)==len(A)==len(B),(len(I),len(A),len(B))
d=[k for k in range(len(I)) if A[k]!=B[k]]
C=list(B); C[0]=('00' if C[0][:2]!='00' else '01')+C[0][2:]; ctl=sum(A[k]!=C[k] for k in range(len(I)))
M=b'[REDACTED]'
u=lambda h: bytes.fromhex(h)
more=less=oth=0; ex=[]
for k in d:
    a,b=[u(x.split('\t')[0]) for x in (A[k],B[k])]; ca,cb=a.count(M),b.count(M)
    t='B masks more' if cb>ca else 'B masks less' if cb<ca else 'same count'
    more+=cb>ca; less+=cb<ca; oth+=cb==ca; ex.append((len(u(I[k])),k,t,u(I[k]),a,b))
print(f'{fa.split("/")[-1]} vs {fb.split("/")[-1]}: inputs {len(I)}, differing {len(d)} (B masks more {more}, less {less}, same count {oth}); control with one flipped byte reports {ctl} (want {len(d)+1 if 0 not in d else len(d)})')
for n,k,t,i,a,b in sorted(ex)[:show]: print('   ',t,'|',i[:120],'| A',a[:120],'| B',b[:120])
