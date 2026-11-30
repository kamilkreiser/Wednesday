import re, sys, subprocess, hashlib
T=sys.argv[1]; V=sys.argv[2]
rd=lambda p: open(p,'rb').read()
a=rd(T+'/prev/docs/DAEMON.md').decode(); b=rd(T+'/head/docs/DAEMON.md').decode()
ver=open(V,encoding='utf-8').read()
new=re.search(r'\*\*F-1 \(W-1\).*?\nFix in words: "(.*?)" \(the bracketed list goes\)',ver,re.S).group(1)
old="A session that never had peer text released to it gets the same decisions as before the ruling (allow, ask, deny, block, and the stopped daemon's block); like every session's, its questions no longer name a requester (CLARIFICATIONS C-34)."
ws=lambda s: re.sub(r'\s+',' ',s)
A,B=ws(a),ws(b)
print('R2 old sentence count prev/head', A.count(old), B.count(old))
print('R2 new sentence (verdict F-1 text) count prev/head', A.count(new), B.count(new))
def rest(a_,b_): return ws(a_).replace(old,'<S>')==ws(b_).replace(new,'<S>')
print('R2 rest equal:', rest(a,b))
# position: inside section 8 Decisions
h=b.index('### Decisions (`src/gate.rs`)'); h2=b.index('\n### ',h+5); s8=b.index('## 8. Gate mode')
m=re.search(r'A session\s+that never had peer text',b); print('R2 sentence offset inside Decisions:', h<m.start()<h2, 's8 before:', s8<h)
al=a.split('\n'); bl=b.split('\n')
print('R2 line counts', len(al), len(bl), 'differing line numbers', [i+1 for i,(x,y) in enumerate(zip(al,bl)) if x!=y])
# controls: one byte changed elsewhere, at three places
for pos in (100, h+60, len(b)-50):
    c=b[:pos]+('X' if b[pos]!='X' else 'Y')+b[pos+1:]
    print('R2 control byte at',pos,'rest equal:',rest(a,c))
c=b.replace('`p1p_taint_persists` and','`p1p_taint_persistz` and',1); print('R2 control same-hunk neighbour sentence changed, rest equal:',rest(a,c))
# R3
x=rd(T+'/prev/BACKLOG.md'); y=rd(T+'/head/BACKLOG.md')
tail=y[len(x):]
print('R3 prefix', y.startswith(x), 'bytes', len(x), len(y), '+', len(tail), 'lines', x.count(b'\n'), y.count(b'\n'), 'tail newlines', tail.count(b'\n'), 'prev ends nl', x.endswith(b'\n'), 'head ends nl', y.endswith(b'\n'), 'CR', b'\r' in tail)
for off in (0, 183364, len(x)-1):
    f=bytearray(y); f[off]^=1; print('R3 control flip at',off,'prefix:',bytes(f).startswith(x))
