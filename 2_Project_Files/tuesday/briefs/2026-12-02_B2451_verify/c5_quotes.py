import re
P='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/'
srcs={'FB':open('/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-11-30_kam-oxpd-feedback/feedback_v1.1.txt',encoding='utf-8').read(),
'B1':open(P+'Analysis/B1_oxpd2-platform-guides.md',encoding='utf-8').read(),'C1':open(P+'Analysis/C1_oxpd1-platform-specs-sdk.md',encoding='utf-8').read(),
'CL':open(P+'CLARIFICATIONS.md',encoding='utf-8').read()}
def n(s):
    for a,b in [('×','x'),('–','-'),('—','-'),('‘',"'"),('’',"'"),('“','"'),('”','"'),('**','')]: s=s.replace(a,b)
    return re.sub(r'\s+',' ',s).lower()
N={k:n(v) for k,v in srcs.items()}
doc=open(P+'Embedded_Design_System_v1_Real_Size/01_Real_Size_Profiles.md').read()
secs=re.split(r'\n(?=## )',doc)
for s in secs:
    head=s.split('\n')[0][:40]
    for q in re.findall(r'"([^"]{20,})"',s):
        hit=[k for k,v in N.items() if n(q).rstrip('.') in v]
        print(head,'|',q[:70],'|',hit or 'NOT FOUND')
print('NEG control:',[k for k,v in N.items() if n('this span is found in no source at all zz') in v])
