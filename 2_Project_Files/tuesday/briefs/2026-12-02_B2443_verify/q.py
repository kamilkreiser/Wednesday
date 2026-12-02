import re
V='/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2443_verify/'
P='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/'
fbl=open('/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-11-30_kam-oxpd-feedback/feedback_v1.1.txt',encoding='utf-8').read().split('\n')
def norm(s):
    for a,b in (('×','x'),('–','-'),('—','-'),('·','-'),('→','->'),('"',"'"),('’',"'"),('‘',"'"),('“',"'"),('”',"'")): s=s.replace(a,b)
    return re.sub(r'\s+',' ',s)
fbn=norm(' '.join(fbl)); fbn2=norm(' | '.join(fbl))
cl=open(P+'CLARIFICATIONS.md',encoding='utf-8').read()
c143=norm(re.search(r'^## C-143$.*?(?=^## C-\d+$)',cl,re.S|re.M).group(0))
c142=norm(re.search(r'^## C-142$.*?(?=^## C-\d+$)',cl,re.S|re.M).group(0))
clall=norm(cl)
def fbrange(a,b): return norm(' '.join(fbl[a-1:b]))+' || '+norm(' | '.join(fbl[a-1:b]))
tot=0;bad=0;linebad=0
for f in ('02_architecture','03_plan-of-attack-and-build'):
    for l in open(V+'diff_'+f+'.txt',encoding='utf-8'):
        if not l.startswith('>'): continue
        s=l[2:]
        for m in re.finditer(r'"([^"\n]{12,}?)"(\s*\((?:[^()]*?)FB:(\d+)(?:-(\d+))?\))?',s):
            q=norm(m.group(1)).rstrip('.;,')
            tot+=1
            ok=q in fbn or q in fbn2 or q in c143 or q in c142 or q in clall
            if not ok:
                bad+=1; print(f,'NOTFOUND:',q[:150])
            elif m.group(3) and q in fbn+fbn2:
                a=int(m.group(3)); b=int(m.group(4) or a)
                if q not in fbrange(a,b):
                    linebad+=1; print(f,'LINEMISMATCH FB:%d-%d:'%(a,b),q[:120])
print('quotes',tot,'notfound',bad,'linemismatch',linebad)
