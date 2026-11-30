import sys,os,re,glob,json,hashlib,subprocess
L='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2363-x149'
S='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-11-30_B2363_X149_STATUS.md'
O='/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2366_verify'
X142='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2337-x142'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def rd(p): return open(p,errors='replace').read()
def J(p): return json.load(open(p))
def mt(p): return os.stat(p).st_mtime
QUAD=re.compile(r'(?<![\d.])\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}(?![\d.])')
print('== CONTROL tool pin')
print('open2363 sha match', sha(L+'/gate/open2363.py')=='92ff96032b5bbe43954a35926e3b88e0bb7e304586f74075cfb995ad4079b82d')
print('dep2339 sha match', sha(L+'/gate/dep2339.py')=='d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40')
print('gate files', sorted(os.listdir(L+'/gate')))
print('== (1)')
idrc=sorted(os.path.basename(p)[:-6] for p in glob.glob(L+'/logs/*-id.rc'))
runs=sorted(os.path.basename(p)[4:-4] for p in glob.glob(L+'/scratch/run-*.txt'))
print('id.rc', len(idrc), 'run files', len(runs), 'equation', len(idrc)==len(runs)-3)
print('run labels minus id labels', sorted(set(runs)-set(idrc)), 'id minus run', sorted(set(idrc)-set(runs)))
def kinds(t):
    return [len(re.findall(r'(?m)^IDENTITY: PASS\s*$',t)),len(re.findall(r'(?m)^REFUSED:',t)),len(re.findall(r'(?m)^LOGGED-OUT:',t))]
bad=0
for r in runs:
    k=kinds(rd(L+'/scratch/run-%s.txt'%r))
    ok=sum(k)==1
    bad+= not ok
    print(' ',r,k,'ok' if ok else 'BAD')
print('run files not exactly one:',bad)
print('control: a synthetic file with two IDENTITY: PASS lines judged', 'BAD' if sum(kinds('IDENTITY: PASS\nIDENTITY: PASS\n'))!=1 else 'ok')
print('FAIL/other verdict lines in run files:', sum(len(re.findall(r'(?m)^(IDENTITY: FAIL|OPEN: FAILED|TOKEN-OR-KEY|REFUSED)',rd(L+'/scratch/run-%s.txt'%r))) for r in runs if not r.startswith('never')))
print('== (2)')
pre=J(L+'/judged/pre.json'); att=J(L+'/attempt-open.json')
print('pre ok',pre['ok'],'dt',round(att['clock']-pre['clock'],2),'<=900',0<=att['clock']-pre['clock']<=900)
print('nrs_label',pre['nrs_label'],'sha eq', pre['nrs_file_sha']==sha(L+'/logs/%s.out'%pre['nrs_label']))
print('control sha of nrs-post.out equal?', pre['nrs_file_sha']==sha(L+'/logs/nrs-post.out'))
print('attempt bodies sha eq open,rollback', att['bodies']['open']==sha(L+'/body/open.json'), att['bodies']['rollback']==sha(L+'/body/rollback.json'))
print('== (3)')
cmds={os.path.basename(p):rd(p) for p in glob.glob(L+'/logs/*.cmd')}
print('cmd files',len(cmds))
put=[k for k,v in cmds.items() if 'rest --method put' in v]
print('put lines',put,'naming open.json',[k for k in put if 'body/open.json' in cmds[k]],'naming rollback.json',[k for k,v in cmds.items() if 'body/rollback.json' in v])
print('resource patch',[k for k,v in cmds.items() if 'resource patch' in v])
print('keys/listKeys/authorization-rule',[k for k,v in cmds.items() if re.search(r'keys|listKeys|authorization-rule',v,re.I)])
print('other write verbs (put/patch/delete/create/update/set/deployment) in cmds:',[k for k,v in cmds.items() if re.search(r'\b(patch|delete|create|update|--set|deployment|regenerate)\b',v,re.I)])
print('control: rest --method put in list-x149.txt count', rd(L+'/scratch/list-x149.txt').count('rest --method put'))
print('== (4) in memory')
def props(p):
    d=J(p); return d.get('properties',d) if isinstance(d,dict) else d
npre=props(L+'/logs/nrs-pre.out'); npost=props(L+'/logs/nrs-post.out')
ob=J(L+'/body/open.json'); rb=J(L+'/body/rollback.json')
obp=ob.get('properties',ob); rbp=rb.get('properties',rb)
print('open body top keys',sorted(ob.keys()),'props keys',sorted(obp.keys()))
print('nrs-pre props keys',sorted(npre.keys()))
def diff(a,b):
    ks=set(a)|set(b); return sorted(k for k in ks if a.get(k,'<ABSENT>')!=b.get(k,'<ABSENT>'))
sent=set(obp.keys())
print('open vs pre (over sent keys)', diff({k:npre.get(k) for k in sent}, obp))
print('open vs pre (all keys)', diff(npre,obp))
print('rollback vs pre (sent keys)', diff({k:npre.get(k) for k in sent}, rbp), 'rollback keys==open keys', set(rbp)==sent)
print('open pna', obp.get('publicNetworkAccess'), 'pre pna', npre.get('publicNetworkAccess'))
print('control: nrs-post vs nrs-pre props diff', diff(npre,npost))
print('== (5)')
post=J(L+'/judged/post.json'); o=mt(L+'/logs/open-1.rc')
print('post ok',post['ok'],'labels',post['labels'])
for lab in post['labels'][1:]:
    print(' ',lab,'after open-1.rc by %.2f s'%(mt(L+'/logs/%s.rc'%lab)-o))
print('control: pre labels before open-1.rc', [round(mt(L+'/logs/%s.rc'%l)-o,2) for l in pre['labels']])
print('attempt clock before open rc', att['clock']<o, 'post.json after last post rc', mt(L+'/judged/post.json')>max(mt(L+'/logs/%s.rc'%l) for l in post['labels']))
print('== (8)')
t=rd(L+'/scratch/run-acct-after.txt')
print('LOGGED-OUT: PASS count',len(re.findall(r'(?m)^LOGGED-OUT: PASS',t)),'acct-after rc',rd(L+'/logs/acct-after.rc').strip(),'after logout.rc', mt(L+'/logs/acct-after.rc')>mt(L+'/logs/logout.rc'),'logout rc',rd(L+'/logs/logout.rc').strip())
print('latest mtime of any az log', max((mt(p),os.path.basename(p)) for p in glob.glob(L+'/logs/*')))
print('== (7) address')
ips=[r.get('ipMask') or r.get('ipAddress') for r in npre.get('ipRules',[])]
addr=ips[0].split('/')[0] if ips else None
print('nrs-pre ipRules',len(ips),'addr is a quad',bool(addr and QUAD.fullmatch(addr)))
st=rd(S)
print('STATUS full quads',len(QUAD.findall(st)),'lab addr count',st.count(addr),'masked count',st.count('.'.join(addr.split('.')[:3])+'.x'))
print('control planted quad file', len(QUAD.findall(rd(O+'/quad-plant.txt'))), 'control: nrs-pre.out lab addr count', rd(L+'/logs/nrs-pre.out').count(addr))
src=rd(L+'/scratch/status-src-x149.md'); print('status-src == STATUS', src.rstrip('\n')==st.rstrip('\n'), 'src quads',len(QUAD.findall(src)))
qc=rd(L+'/scratch/quad-control-x149.txt'); print('seat quad-control holds lab addr?', addr in qc, 'quads', len(QUAD.findall(qc)))
hits=[]
allow={'logs/nrs-pre.out','logs/nrs-post.out','logs/open-1.out','body/open.json','body/rollback.json'}
for p in glob.glob(L+'/**/*',recursive=True):
    r=os.path.relpath(p,L)
    if os.path.isdir(p) or r.startswith('gate/'): continue
    if addr in rd(p): hits.append(r)
print('lane files holding the full address', sorted(hits), 'outside expected:', sorted(set(hits)-allow))
# X142 param
pp=X142+'/whatif/green/parameters.json'
if os.path.exists(pp):
    print('X142 param sha prefix ok', sha(pp).startswith('9c4c4944'), 'addr in param', addr in rd(pp))
print('== (6)')
r=subprocess.run(['/usr/bin/grep','-r','-c','-i','-E','primaryKey|secondaryKey|SharedAccessKey=','--exclude-dir=gate',L,S],capture_output=True,text=True)
lines=r.stdout.splitlines(); nz=[l for l in lines if not l.endswith(':0')]
print('files scanned',len(lines),'non-zero',[l.replace(L,'<lane>') for l in nz],'grep rc',r.returncode,'stderr',r.stderr.strip()[:200])
for c in [['/usr/bin/grep','-c','RootManageSharedAccessKey',L+'/logs/rules-pre.out'],['/usr/bin/grep','-c','-i','-E','primaryKey|secondaryKey|SharedAccessKey=',O+'/key-plant.txt'],['/usr/bin/grep','-c','-i','-E','primaryKey|secondaryKey|SharedAccessKey=',L+'/gate/open2363.py']]:
    print('control',os.path.basename(c[-1]),subprocess.run(c,capture_output=True,text=True).stdout.strip())
print('== adversarial: field-by-field')
def leaves(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items(): yield from leaves(v,p+'.'+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from leaves(v,p+'[%d]'%i)
    else: yield p,x
for a in ['ns','nrs','hyco']:
    A=dict(leaves(J(L+'/logs/%s-pre.out'%a))); B=dict(leaves(J(L+'/logs/%s-post.out'%a)))
    d=sorted(k for k in set(A)|set(B) if A.get(k,'<ABSENT>')!=B.get(k,'<ABSENT>'))
    show=[(k,A.get(k),B.get(k)) if 'publicNetworkAccess' in k or 'provisioning' in k.lower() or 'status' in k.lower() else k for k in d]
    print(a,'leaves',len(A),len(B),'differ',show)
op=J(L+'/logs/open-1.out'); opp=op.get('properties',{})
print('open-1.out props keys',sorted(opp),'equal to body props',opp==obp, 'diff', diff(obp,opp))
nsA=J(L+'/logs/ns-pre.out'); nsB=J(L+'/logs/ns-post.out')
for k in ['updatedAt','createdAt','status','provisioningState']:
    print(' ns',k,'same', nsA.get('properties',{}).get(k)==nsB.get('properties',{}).get(k))
# post read also hyco requiresClientAuthorization unchanged
print('rollback attempt file exists', os.path.exists(L+'/attempt-rollback.json'), 'quarantine entries', len(os.listdir(L+'/_quarantine')) if os.path.isdir(L+'/_quarantine') else 'absent')
