import re,sys
V='/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2443_verify/'
for f in ('02_architecture','03_plan-of-attack-and-build'):
    miss=[];tot=0
    for l in open(V+'diff_'+f+'.txt',encoding='utf-8'):
        if l.startswith('>'):
            s=l[2:].rstrip('\n'); 
            if not s.strip() : continue
            tot+=1
            if 'OXPD2-66' not in s and 'OXPD2-83' not in s: miss.append(s[:200])
    print(f,'added nonblank',tot,'without marker',len(miss))
    for m in miss: print('   ',m)
