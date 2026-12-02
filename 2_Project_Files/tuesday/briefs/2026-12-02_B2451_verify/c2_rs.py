import re,sys,math
D='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/'
def rules(t):
    t=re.sub(r'/\*.*?\*/','',t,flags=re.S)
    return [(s.strip(),b) for s,b in re.findall(r'([^{}]+)\{([^}]*)\}',t)]
CTRL=['.btn','.hb','.fld','.row','.tile','.cb','.sw','.chk']
def check(t):
    probs=[]
    for sel,body in rules(t):
        for part in sel.split(','):
            p=part.strip()
            if not (p.startswith('.p-h ') or p.startswith('.rs-')): probs.append('SEL '+p)
            toks=re.findall(r'\.[A-Za-z0-9_-]+',p)
            if any(c in toks for c in CTRL) and re.search(r'(^|;)\s*(font-size|height|min-height|width|min-width|padding|line-height)\s*:',body): probs.append('CTRLSIZE '+p)
    return probs
rs=open(D+'Embedded_Design_System_v1_Real_Size/prototype/rs.css').read()
print('rs.css problems',check(rs), 'rules',len(rules(rs)))
print('NEG1 planted .btn{}:',check(rs+'\n.btn { }'))
print('NEG2 planted .p-h .btn{height:30px}:',check(rs+'\n.p-h .btn { height: 30px; }'))
# colours
ds=open(D+'Embedded_Design_System_v1/prototype/ds.css').read()
dsc=set(c.upper() for c in re.findall(r'#[0-9A-Fa-f]{6}\b',ds)); rsc=set(c.upper() for c in re.findall(r'#[0-9A-Fa-f]{3,8}\b',rs))
print('ds colours',len(dsc),'rs colours',sorted(rsc),'not in ds',sorted(rsc-dsc))
# RT
ppi={'480':math.hypot(480,272)/4.3,'800':math.hypot(800,600)/8,'1024':math.hypot(1024,768)/8,'1280':math.hypot(1280,800)/10.1}
bad=0;n=0
for r,k,l in re.findall(r'\.rs-t-(\d+)-(\d+)\s*\{\s*left:\s*(\d+)px',rs):
    n+=1; w=round(int(k)*10*ppi[r]/25.4)
    if w!=int(l): bad+=1; print('RT BAD',r,k,l,w)
print('RT rules',n,'bad',bad)
# expected tick count: floor(panel mm/10)+1
for r,(w,h,d) in {'480':(480,272,4.3),'800':(800,600,8),'1024':(1024,768,8),'1280':(1280,800,10.1)}.items():
    mm=w*25.4/ppi[r]; have=len(re.findall(r'\.rs-t-%s-\d+\s'%r,rs)); print('ticks',r,'have',have,'expect',int(mm//10)+1)
t2=re.sub(r'(\.rs-t-800-5 \{ left: )246',r'\g<1>251',rs); b2=sum(1 for r,k,l in re.findall(r'\.rs-t-(\d+)-(\d+)\s*\{\s*left:\s*(\d+)px',t2) if round(int(k)*10*ppi[r]/25.4)!=int(l)); print('NEG RT +5 bad',b2)
