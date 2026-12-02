import json,hashlib,re,subprocess
K='/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2447_SEAT-X189_oxpd2-68-real-size-profiles.md'
J='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2447-x189/jira/'
F='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Embedded_Design_System_v1_Real_Size/'
L=open(K).read().split('\n'); i=L.index('[[TEXT J-68R]]'); j=L.index('```',i)
t='\n'.join(L[i+1:j]); print('frozen chars',len(t),'lines',t.count('\n')+1,hashlib.sha256(t.encode()).hexdigest())
pages=re.search(r'Pages:\s+(\d+)',subprocess.run(['/opt/homebrew/bin/pdfinfo',F+'pdf/OXPd_Design_System_v1.0_Real_Size_PROPOSAL.pdf'],capture_output=True,text=True).stdout).group(1)
pairs=re.search(r'pairs (\d+)',open(F+'evidence/contrast.txt').read()).group(1)
filled=t.replace('<<WRITE-DATE>>','2026-12-02').replace('<<PAGES>>',pages).replace('<<PAIRS>>',pairs)
print('fills pages',pages,'pairs',pairs,'left <<',filled.count('<<'),'filled chars',len(filled),hashlib.sha256(filled.encode()).hexdigest())
def adf_paras(d):
    out=[]
    for p in d['body']['content']:
        out.append(''.join(x.get('text','') for x in p.get('content',[])))
    return out
rbw=json.load(open(J+'readback.json')); print('readback code',rbw['code']); rb=rbw['answer']; print('readback id',rb.get('id'),'created',rb.get('created'))
paras=adf_paras(rb); fl=filled.split('\n')
print('paras',len(paras),'equal',[a==b for a,b in zip(paras,fl)], 'ALL EQUAL', paras==fl)
neg=fl[:]; neg[2]=neg[2].replace('88','87'); print('NEG pairs 87 equal:',paras==neg)
pf=open(J+'J-68R-filled.txt').read(); print('seat filled file equal to mine:',pf==filled)
for f in ['oxpd2-68-after.json','pre-post-comments.json']:
    d=json.load(open(J+f)); d=d.get('answer',d)
    if 'fields' in d: print(f,'status',d['fields']['status']['name'])
    else: print(f,'total',d.get('total'),[c['id'] for c in d.get('comments',[])])
