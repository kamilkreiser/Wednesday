import re,glob,hashlib,subprocess
B='/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/'
V=B+'2026-12-02_B2443_verify/'
def blocks(p):
    t=open(p).read(); d={}
    for m in re.finditer(r'```\n\[\[TEXT ([A-Z0-9-]+)\]\]\n(.*?)\n```',t,re.S): d[m.group(1)]=m.group(2)
    return d
x=blocks(B+'2026-12-02_B2438_SEAT-X187_oxpd2-68-embedded-design-system.md')
r=blocks(B+'2026-12-02_B2432B_SEAT-R379_oxpd2-feedback-design-records.md')
tab={'J-68':'f4179c341da6627ae0a9c2f316c19c66916035641362625a287cec62bc127f9b'}
print('J-68 sha',hashlib.sha256(x['J-68'].encode()).hexdigest()==tab['J-68'],len(x['J-68']))
def cmp(key,txt,fills):
    for k,v in fills.items(): txt=txt.replace('<<%s>>'%k,v)
    got=open(glob.glob(V+'jc_'+key+'_*.txt')[0]).read().rstrip('\n')
    print(key,'EQUAL' if got==txt else 'DIFF',len(got),len(txt),'leftover<<' if '<<' in txt else '')
    if got!=txt:
        import difflib
        for l in difflib.unified_diff(txt.split('\n'),got.split('\n'),lineterm='',n=0): print('   ',l[:300])
cmp('OXPD2-68',x['J-68'],{'WRITE-DATE':'2026-12-02','PAIRS':'87','PAGES':'18'})
fl=open(V+'filelines.txt').read().rstrip('\n') if False else None
for k,j in (('OXPD2-65','J-65'),('OXPD2-66','J-66'),('OXPD2-19','J-19'),('OXPD2-83','J-83')):
    cmp(k,r[j],{'WRITE-DATE':'2026-12-02','DEV-E34':'DEV-24','DEV-MAIL':'DEV-25','DREC':'23'})
tab2={'J-65':'18ba32a8','J-66':'68803192','J-19':'995cdcd0','J-83':'03d8c5e0','J-55':'b315a5d6'}
for j,h in tab2.items(): print(j,hashlib.sha256(r[j].encode()).hexdigest()[:8]==h)
import json
json.dump({'J-55':r['J-55']},open(V+'j55.json','w'))
