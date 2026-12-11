import subprocess,time,signal,os,sys,re
Q='/private/tmp/qrn-82c0fc5'
def run(binary,args):
    p=subprocess.Popen([binary]+args,env={'PATH':'/usr/bin:/bin','HOME':f'{Q}/home'},stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,cwd=f'{Q}/ifc/wd')
    time.sleep(3); p.send_signal(signal.SIGTERM)
    out,err=p.communicate(timeout=15)
    return out.decode(),err.decode(),p.returncode,p.pid
FPR=r'fingerprint: \S+'
URLR=r'url: wss://[^ ]+:\d+/v1'
res={}
for tree,tgt in [('d','td'),('h','th')]:
    b=f'{Q}/{tgt}/debug/coagent'
    r=[]
    r.append(run(b,['relay','--listen','127.0.0.1:0','--status-secs','0']))
    for i in range(2):
        r.append(run(b,['relay','--listen','127.0.0.1:0','--allow-non-loopback','--status-secs','60','--identity-file',f'{Q}/ifc/{tree}/relay/relay.id']))
    res[tree]=r
def prefixes(out): return [re.match(r'^([^:]*:?\s?)',l).group(1) if ':' in l else l for l in out.split('\n')]
def fp(out): return [l for l in out.split('\n') if l.startswith('fingerprint: ')]
diffs=0
for i,name in enumerate(['default','app-form-1','app-form-2']):
    (od,ed,cd,_),(oh,eh,ch,_)=res['d'][i],res['h'][i]
    pd,ph=prefixes(od),prefixes(oh)
    print(f'== {name}: exit D {cd} H {ch}; prefixes equal: {pd==ph}')
    if pd!=ph or cd!=ch: diffs+=1
    for t,o in [('D',od),('H',oh)]:
        for l in o.split('\n'):
            if l.startswith('fingerprint: '): ok=re.fullmatch(FPR,l) is not None; print(f'  {t} fingerprint line ends cleanly: {ok}')
            if l.startswith('url: '): ok=re.fullmatch(URLR,l) is not None; print(f'  {t} url form ok: {ok}')
    print('  D stdout:'); print('\n'.join('    '+l for l in od.split('\n')))
    print('  H stdout:'); print('\n'.join('    '+l for l in oh.split('\n')))
for t in 'dh':
    f1,f2=fp(res[t][1][0]),fp(res[t][2][0]); print(f'{t}: second app-form start same fingerprint: {f1==f2 and len(f1)==1}')
print('DIFFERENCES:',diffs)
# control
pc=prefixes(res['h'][0][0]); pc[1]='changed: '
print('control (one prefix changed) reported:', pc!=prefixes(res['d'][0][0]))
