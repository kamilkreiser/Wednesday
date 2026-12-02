import re,sys
P='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/'
doc=open(P+'1_Project_Definition/Embedded_Design_System_v1/01_Embedded_Design_System_v1.0.md').read()
fb=open('/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-11-30_kam-oxpd-feedback/feedback_v1.1.txt',encoding='utf-8').read()
cl=open(P+'1_Project_Definition/CLARIFICATIONS.md',encoding='utf-8').read()
def norm(s):
    return (s.replace('×','x').replace('–','-').replace('—','-').replace('·','-').replace('→','->').replace('"',"'").replace('’',"'").replace('‘',"'").replace('“',"'").replace('”',"'"))
n=lambda s:re.sub(r'\s+',' ',norm(s))
fbn=n(fb)
m=re.search(r'^## C-143$.*?(?=^## C-\d+$)',cl,re.S|re.M); c143=n(m.group(0)); 
m=re.search(r'^## C-142$.*?(?=^## C-\d+$)',cl,re.S|re.M); c142=n(m.group(0))
print(len(c143),len(c142))
spans=re.findall(r'"([^"]{20,})"',doc)
print(len(spans))
for s in spans:
    sn=n(s).replace('’',"'")
    r=('FB' if sn in fbn else '')+('C143' if sn in c143 else '')+('C142' if sn in c142 else '')
    print(r or 'NONE', '|', s[:110])
# by section
sec=None;cnt={}
for l in doc.split('\n'):
    mm=re.match(r'## (\d+)\.',l)
    if mm: sec=int(mm.group(1))
    for s in re.findall(r'"([^"]{20,})"',l):
        cnt[sec]=cnt.get(sec,0)+1
print(cnt)
