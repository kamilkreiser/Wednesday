import sys;sys.argv=['x','/private/tmp/qk3n/o/meta.jsonl','/private/tmp/qk3n/o/p1.tsv'];sys.path.insert(0,'/private/tmp/qk3n/bin')
from judge import *
rows,inp=load(OUT);g=defaultdict(dict)
V=('none','own_ask','own_all','both_live','both_shell')
for k,d in rows.items():
    if k[0].startswith('fb.') and k[5]=='Console': g[(k[0][3:].replace('|Grep',''),k[1])][(k[2],k[3],k[6])]=cls(d)
def s(x): return x.replace('deny:Excluded','X').replace('allow','A').replace('ask:','').replace('refused:','R:')[:14]
print('input | cwd | targets | none/Open none/Taint env/Open env/Taint  (5 views each)')
for (i,c),v in g.items():
    tg=inp[('fb.'+i+'|Grep',c)][-1]; t=re.findall(r'role: (\w+).*?(?:raw: "([^"]*)"|lexical: "([^"]*)")',tg)
    print(i,'|',c,'|',len(re.findall('Path \{',tg)),'|',' ; '.join(','.join(s(v[(a,l,w)]) for w in V) for a in('none','env') for l in('Open','Tainted')))
