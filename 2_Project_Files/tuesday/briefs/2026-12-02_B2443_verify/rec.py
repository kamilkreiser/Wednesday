import re,difflib
B='/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/'
P='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/'
k=open(B+'2026-12-02_B2432B_SEAT-R379_oxpd2-feedback-design-records.md').read()
T={m.group(1):m.group(2) for m in re.finditer(r'```\n\[\[TEXT ([A-Z0-9-]+)\]\]\n(.*?)\n```',k,re.S)}
fill={'WRITE-DATE':'2026-12-02','C-1':'190','L-92':'92','L-212':'212','L-226':'226','DEV-E34':'DEV-24','DEV-MAIL':'DEV-25','DREC':'23'}
def f(t):
    for a,b in fill.items(): t=t.replace('<<%s>>'%a,b)
    return t
bef=P+'.tools/b2432b-r379/before/'
def rd(p): return open(p,'rb').read()
# CLARIFICATIONS
o=rd(bef+'CLARIFICATIONS.md'); n=rd(P+'1_Project_Definition/CLARIFICATIONS.md')
print('CL prefix',n.startswith(o)); add=n[len(o):].decode()
print('CL add equals "\\n"+C-A16+"\\n"', add=='\n'+f(T['C-A16'])+'\n')
# BACKLOG
o=rd(bef+'BACKLOG.md').decode().split('\n'); n=rd(P+'BACKLOG.md').decode().split('\n')
sm=difflib.SequenceMatcher(None,o,n,autojunk=False)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!='equal': print('BL',tag,i1,i2,j1,j2,[ (x==f(T[t])) for x in n[j1:j2] for t in ('BL-NOTE-92','BL-NOTE-212','BL-NOTE-226') if x==f(T[t])] , len(n[j1:j2]))
# history
o=rd(bef+'history.md').decode(); n=rd(P+'5_Project_History/history.md').decode()
print('hist len',len(o),len(n))
ol=o.split('\n'); nl=n.split('\n')
sm=difflib.SequenceMatcher(None,ol,nl,autojunk=False)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!='equal': print('H',tag,i1,i2,j1,j2)
add=nl[j1:j2] if False else None
add=nl[1:8]
print(repr(add[0][:30]), repr(add[-1]))
exp=[f(T[x]) for x in ('H-HEAD','H-DOCS','H-JIRA','H-REC','H-NOTDONE','H-FULL')]
hh=re.search(r'## 2026-12-02 (\d\d:\d\d) AEDT',add[1]).group(1)
exp[0]=exp[0].replace('<<HHMM>>',hh)
print('hist entry',hh, add[1:7]==exp, add[0]=='' , add[7]=='')
print(nl[0]); 
