# Must-fire controls on COPIES of the real outputs of seed 0x31E4968BD55E2849 (base, head). usage: fctl.py <comparer>
import sys,subprocess,re,os
Q='/private/tmp/qro-846fcbc'; s='0x31E4968BD55E2849'
B=open(f'{Q}/fout/F_base_{s}.txt').read().split('\n'); H=open(f'{Q}/fout/F_head_{s}.txt').read().split('\n')
def find(pred):
    for i,(b,h) in enumerate(zip(B,H)):
        if b and pred(b.split('|'),h.split('|')): return i
    raise SystemExit('no line for control')
def res(l): return l.split('|',5)[5]
def setres(l,r): p=l.split('|',5); p[5]=r; return '|'.join(p)
ctl={}
# K1 class (i) made disallowed: intake (i) line, head -> CandidateSignKeyInUse
i=find(lambda b,h: b[0]=='intake' and b[3].startswith('twin_sign(') and b[3].endswith(' full') and b[5]=='Ok' and h[5]=='Err(CandidateRemoved)')
ctl['K1 (i)->wrong error']=('H',i,setres(H[i],'Err(CandidateSignKeyInUse)'))
# K2 class (ii) made disallowed: evidence line where base!=head and head keeps a later holder: head kept+1
i=find(lambda b,h: b[0]=='evidence' and b[5]!=h[5] and 'second_holder' in b[4])
m=re.search(r'kept=(\d+)',H[i]); ctl['K2 (ii)->kept+1']=('H',i,H[i].replace(m.group(0),'kept=%d'%(int(m.group(1))+1),1))
# K3 class (ii-b) made disallowed: evidence same_holder_again line, head unkept -> base's
i=find(lambda b,h: b[0]=='evidence' and b[5]!=h[5] and 'same_holder_again' in b[4])
ctl['K3 (ii-b)->head=base']=('H',i,setres(H[i],res(B[i])))
# K4 must-refuse: (i) line, head -> Ok
i=find(lambda b,h: b[0]=='propose' and b[3].startswith('twin_noise(') and b[5]=='Ok' and h[5]=='Err(CandidateRemoved)')
ctl['K4 must-refuse propose (i)->Ok']=('H',i,setres(H[i],'Ok'))
i=find(lambda b,h: b[0]=='dintake' and b[5]=='Ok' and h[5]=='Err(CandidateRemoved)')
ctl['K4b must-refuse dintake (i)->Ok']=('H',i,setres(H[i],'Ok'))
# K5 must-stay: fresh propose Ok -> CandidateRemoved; late intake twin_sign -> CandidateRemoved
i=find(lambda b,h: b[0]=='propose' and b[3].startswith('fresh ') and b[5]=='Ok' and h[5]=='Ok')
ctl['K5 must-stay fresh->CandidateRemoved']=('H',i,setres(H[i],'Err(CandidateRemoved)'))
i=find(lambda b,h: b[0]=='intake' and b[3].startswith('twin_sign(') and b[3].endswith(' late') and b[5]=='Ok' and h[5]=='Ok')
ctl['K5b must-stay late intake->CandidateRemoved']=('H',i,setres(H[i],'Err(CandidateRemoved)'))
# C1 controls for correction 1: carrier line (base Ok head CR, direct-twin(sign) member) -> head Ok
i=find(lambda b,h: b[0]=='propose' and b[1]=='4' and b[2]=='6' and b[3].startswith('twin_sign_member(02052580)') and h[5]=='Err(CandidateRemoved)')
ctl['C1a carrier twin_sign_member->Ok']=('H',i,setres(H[i],'Ok'))
i=find(lambda b,h: b[0]=='propose' and b[3].startswith('twin_sign_member(') and 'elig=0' in b[4] and b[5]=='Ok' and h[5]=='Ok')
ctl['C1b non-carrier twin_sign_member elig=0 ->CandidateRemoved']=('H',i,setres(H[i],'Err(CandidateRemoved)'))
# MASK controls
i=find(lambda b,h: b[0]=='propose' and b[3].startswith('fresh ') and b[5]=='Ok' and h[5]=='Ok' and 'elig=0' in b[4])
pb=B[i].replace('elig=0','elig=1'); ph=setres(H[i].replace('elig=0','elig=1'),'Err(CandidateRemoved)')
ctl['MK1 tag trusted: fresh tagged elig=1 + refused']=('BH',i,(pb,ph))
i=find(lambda b,h: b[0]=='intake' and b[3].startswith('twin_sign(') and b[3].endswith(' full') and b[5]=='Ok' and h[5]=='Err(CandidateRemoved)')
ctl["MK2 (i') base Muted, head CandidateRemoved"]=('B',i,setres(B[i],'Err(Muted)'))
i=find(lambda b,h: b[0]=='evidence' and 'per={0: 1, 2: 1}' in h[5])
ctl['MK3 head keeps the wrong holder (per 2->5)']=('H',i,H[i].replace('per={0: 1, 2: 1}','per={0: 1, 5: 1}'))
i=find(lambda b,h: b[0]=='evidence' and 'hist=[0, 0, 2]' in b[4] and 'kept=2 unkept=1' in h[5] and 'per={0: 1, 2: 1}' in h[5])
ctl['MK4 hist tag forged [0,0,0] both files + head drops holder 2']=('BH',i,(B[i].replace('hist=[0, 0, 2]','hist=[0, 0, 0]'),H[i].replace('hist=[0, 0, 2]','hist=[0, 0, 0]').replace('kept=2 unkept=1','kept=1 unkept=2').replace('per={0: 1, 2: 1}','per={0: 1}')))
cmpr=sys.argv[1]
for name,(side,i,new) in ctl.items():
    b=list(B); h=list(H)
    if side=='H': h[i]=new
    elif side=='B': b[i]=new
    else: b[i],h[i]=new
    fb=f'{Q}/fctl/b.txt'; fh=f'{Q}/fctl/h.txt'
    open(fb,'w').write('\n'.join(b)); open(fh,'w').write('\n'.join(h))
    if 'qcmp' in cmpr:
        r=subprocess.run(['/usr/bin/python3','-I','-B','/private/tmp/qro-846fcbc/prog/allfails.py',cmpr,fb,fh],capture_output=True,text=True)
        r0=subprocess.run(['/usr/bin/python3','-I','-B','/private/tmp/qro-846fcbc/prog/allfails.py',cmpr,f'{Q}/fout/F_base_{s}.txt',f'{Q}/fout/F_head_{s}.txt'],capture_output=True,text=True)
        key='|'.join((new[1] if side=='BH' else (B[i] if side!='H' else H[i])).split('|',5)[:5])
        new_f=set(r.stdout.split('\n'))-set(r0.stdout.split('\n'))
        print(f'{name:62s} line {i+1}: new failures {len(new_f)}; on the planted line: {any(key in x for x in new_f)}')
    else:
        r=subprocess.run(['/usr/bin/python3','-I','-B',cmpr,fb,fh],capture_output=True,text=True)
        print(f'{name:62s} line {i+1}: rc {r.returncode}; FAIL lines: {[l[:150] for l in r.stdout.split(chr(10)) if l.startswith("FAIL")][:2]}')
