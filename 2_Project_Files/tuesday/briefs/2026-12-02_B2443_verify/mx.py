import re,hashlib,random
P='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/'
M=open(P+'Registers/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.md',encoding='utf-8').read()
print('nonascii',sum(1 for c in M if ord(c)>126))
print([l for l in M.split('\n') if l.startswith('#')])
secs=re.split(r'^## ',M,flags=re.M)
def rows(s):
    r=[l for l in s.split('\n') if l.startswith('|')]
    return r
def cells(l): return [c.strip() for c in l.strip().strip('|').split('|')]
s2=[s for s in secs if s.startswith('2.')][0]
r=rows(s2); hdr=r[0]; print(hdr)
data=[x for x in r[2:]]
print('data rows',len(data), set(len(cells(x)) for x in data))
ids=[cells(x)[1] for x in data]
print('ids hash',hashlib.sha256(('\n'.join(ids)).encode()).hexdigest()[:16],'expect 16edd988', hashlib.sha256(('\n'.join(ids)+'\n').encode()).hexdigest()[:16])
empty=[(cells(x)[0],i) for x in data for i,c in enumerate(cells(x)) if c==''];print('empty',empty)
# itemisation order
it=open('/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2297_OXPD-1X-FEEDBACK-ITEMISED.md',encoding='utf-8').read().split('\n')
fbl=open('/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-11-30_kam-oxpd-feedback/feedback_v1.1.txt',encoding='utf-8').read().split('\n')
def norm(s):
    for a,b in (('×','x'),('–','-'),('—','-'),('·','-'),('→','->'),('"',"'"),('’',"'"),('‘',"'"),('“',"'"),('”',"'")): s=s.replace(a,b)
    return re.sub(r'\s+',' ',s)
FB=norm(' '.join(fbl)); FB2=norm(' | '.join(fbl))
# item ids ordering from itemisation lines 40-272
iid=[]
for l in it[39:272]:
    if l.startswith('| ') and not re.match(r'\|[ -|:]+\|$',l):
        c=cells(l)
        if c[0] in ('ID','Id','id') or c[0].lower().startswith('id'): continue
        iid.append(c[0])
print('itemisation ids',len(iid), iid[:3], 'order equal', iid==ids)
cols=hdr
H=cells(hdr);print(H)
di=[H.index(x) for x in ('SDK or API dependency','permission','capability check')]
random.seed(1)
bad=0;samples=[]
for x in data:
    c=cells(x)
    for i in di:
        v=c[i]
        if v!='not established':
            samples.append((c[1],H[i],v))
            for q in re.findall(r'"([^"]+)"',v) or [v]:
                qq=norm(re.sub(r'\s*\(?FB:[\d,\- ]+\)?\s*$','',q)).strip(' .;')
                if qq not in FB and qq not in FB2: bad+=1; print('NOTFOUND',c[1],H[i],v[:160])
print('nonestablished cells',len(samples),'bad',bad)
for s in random.sample(samples,10): print(s)
tk=set(re.findall(r'OXPD2-\d+',' '.join(cells(x)[-1] for x in data)))
print('ticket keys outside',[k for k in tk if not (k=='OXPD2-15' or 65<=int(k.split('-')[1])<=85)])
pf2=[cells(x) for x in data if cells(x)[1]=='PF-2'][0];print(pf2[-2][:40],'|',pf2[-1])
dispo={}
for x in data:
    d=cells(x)[H.index('disposition')]; k=re.sub(r'[\(:].*','',d); dispo[k]=dispo.get(k,0)+1
print(dispo)
s3=[s for s in secs if s.startswith('3.')][0]; r3=rows(s3); print('P1 rows',len(r3)-2, hashlib.sha256('\n'.join(cells(x)[0] for x in r3[2:]).encode()).hexdigest()[:16],'expect 54692eca')
s4=[s for s in secs if s.startswith('4.')][0]; r4=rows(s4); print(r4[0]); print('DR rows',len(r4)-2,[cells(x)[0] for x in r4[2:]][:3],cells(r4[-1])[0])
own=set(cells(x)[4] for x in r4[2:]);st=set(re.sub(r'\d+','n',cells(x)[-1]).split(';')[0] for x in r4[2:]);print(own,st)
print(set(cells(x)[6] for x in r4[2:]),set(cells(x)[7][:12] for x in r4[2:]))
