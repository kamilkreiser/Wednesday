import re,sys
E='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Embedded_Design_System_v1/01_Embedded_Design_System_v1.0.md'
L=open(E,encoding='ascii').read().split('\n')
sec=None;rows=[]
for i,l in enumerate(L,1):
    m=re.match(r'## (\d+)\.',l)
    if m: sec=int(m.group(1))
    if sec in (3,4,5) and l.startswith('|') and not re.match(r'\|[-| :]+\|$',l):
        rows.append((i,sec,l))
bad=[(i,s,l[:160]) for i,s,l in rows if not (re.search(r'\b(DS|PF)-\d+',l) and re.search(r'FB:\d+',l))]
print('rows',len(rows),'lacking',len(bad))
for b in bad: print(b)
