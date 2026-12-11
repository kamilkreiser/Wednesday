import sys, re, json
sys.path.insert(0, '/private/tmp/qkt2-88fd7ba/bin')
import pcmp
Q='/private/tmp/qkt2-88fd7ba/pout/'
x,_,_=pcmp.load(Q+'my_p0.tsv')
raw=open(Q+'my_p1.tsv',encoding='utf-8').read().split('\n')
def plant(prefix, fn):
    lines=list(raw); hits=[i for i,l in enumerate(lines) if l.startswith(prefix)]
    assert len(hits)==1, (prefix,len(hits))
    i=hits[0]; new=fn(lines[i]); assert new!=lines[i]; lines[i]=new
    p=Q+'ctl.tsv'; open(p,'w',encoding='utf-8').write('\n'.join(lines)); return pcmp.load(p)[0]
def run(name, h, want):
    res,looser,outside,f1bad,dbad,out=pcmp.grade(x,h,'my',quiet=True)
    got={'LOOSER':len(looser),'OUTSIDE':len(outside),'F1':len(f1bad)}
    fired=all(got[k]>=1 for k in want)
    print(name,'fired' if fired else 'DID NOT FIRE', got)
k1='C1\t"/.env"\tOpen\tnoexcl\tConsole\tno_view\t'
print('M1 row at X:', [l for l in open(Q+'my_p0.tsv').read().split('\n') if l.startswith(k1)][0][:140])
run('M1 (/.env -> Allow PostSessionRead)', plant(k1, lambda l: k1+'Allow { why: PostSessionRead }'), ['LOOSER','F1'])
k2='C1\t"*.rs"\tOpen\tnoexcl\tConsole\tno_view\t'
run('M2 (*.rs Grep->Grap)', plant(k2, lambda l: l.replace('tool_name: "Grep"','tool_name: "Grap"',1)), ['OUTSIDE'])
k3='C1\t"/.env"\tClosedTainted\tnoexcl\tConsole\tno_view\t'
print('M3 row at H:', [l for l in raw if l.startswith(k3)][0][:100])
run('M3 (/.env closed tier T3->T2)', plant(k3, lambda l: l.replace('tier: T3','tier: T2',1)), ['F1'])
run('M4 (reasons: [PLANT] after the hash)', plant(k2, lambda l: re.sub(r'(input_hash: "sha256:[0-9a-f]{64}")', r'\1, reasons: [PLANT]', l, count=1)), ['OUTSIDE'])
