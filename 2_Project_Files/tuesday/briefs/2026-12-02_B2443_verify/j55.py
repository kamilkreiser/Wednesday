import json,hashlib,os,time
V='/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2443_verify/'
D='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Design/'
t=json.load(open(V+'j55.json'))['J-55']
fl=[]
for n in ['02_architecture.docx','02_architecture.pdf','03_plan-of-attack-and-build.docx','03_plan-of-attack-and-build.pdf']:
    s=os.stat(D+n); fl.append('%s: %d bytes, last saved %s AEDT, sha256 %s'%(n,s.st_size,time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(s.st_mtime)),hashlib.sha256(open(D+n,'rb').read()).hexdigest()))
t=t.replace('<<WRITE-DATE>>','2026-12-02').replace('<<ATT-IDS>>','23993, 23994, 23995 and 23996').replace('<<FILE-LINES>>','\n'.join(fl))
g=open(V+'jc_OXPD2-55_41627.txt').read().rstrip('\n')
print('J-55','EQUAL' if g==t else 'DIFF')
if g!=t:
    import difflib
    for l in difflib.unified_diff(t.split('\n'),g.split('\n'),lineterm='',n=0): print(l[:250])
