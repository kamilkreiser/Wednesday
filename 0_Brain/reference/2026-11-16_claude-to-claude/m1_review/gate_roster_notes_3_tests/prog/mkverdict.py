import re,sys,subprocess
Q='/private/tmp/r3qa/prog/'; R,S,V=sys.argv[1:4]; r=lambda f: open(f,encoding='utf-8').read()
dash=r(R+'/gate_ROSTER_NOTES_2_verdict.md').split('\n')[0].split(' ')[3]; assert dash.encode()==b'\xe2\x80\x94'
T=r(S).split('\n'); a=next(i for i,l in enumerate(T) if l.startswith('### RUN TABLE OF (E)')); z=next(i for i in range(a,len(T)) if T[i].startswith('No run NOT RUN'))
def span(l):
  L=open('/private/tmp/r3qa/logs/'+l).read().split('\n'); s=lambda x: sum(int(v)*m for v,m in zip(x.split(':'),(3600,60,1))); b,e=L[0][11:19],L[-2][11:19]; return f'{b}-{e} ({s(e)-s(b)})'
yp=f"| Y-P | `propose` reads the first recorded entry only | {span('M_yp.log')} | 265 / 3 | `rn_h` :569:5 (two, \"removed second\"), `rn_i` :708:5 (two, \"removed by version 4\"), `rn_k` :805:5 (four, first and third), all at `propose` | KILLED |"
du=subprocess.run(['du','-sh','/private/tmp/r3qa'],capture_output=True,text=True).stdout.split()[0]
t='VERDICT: GO WITH NOTES '+dash+' head 8424e22b12a3de50cd2cb4b4cd54090385a6c95d\n'+r(Q+'v_head.md')+r(Q+'verdict_mid.md').replace('@@YP@@',yp)+r(Q+'v_tail.md').replace('@@ETABLE@@','\n'.join(T[a+1:z+1])).replace('@@R163@@',span('R_163.log')).replace('@@DU@@',du)
assert '@@' not in t; open(V,'w',encoding='utf-8').write(t); print(t.split('\n')[0],len(t.split('\n')))
