# the retry clock's path (on_tick): the `coagent` program is moved aside, so a start fails on the saved port AND on port 0
import sys,os,shutil,json,time,socket
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
BIN,TAG=sys.argv[1],sys.argv[2]
def watch(a,secs):
    ts=[];t0=now()
    while now()-t0<secs:
        t=now(); a.ctl('status',timeout=60); ts.append((round(t-t0,2),round(now()-t,3))); time.sleep(0.05)
    return ts
def case(tag,aside,hold):
    e=Env(BIN,TAG+tag)
    try:
        prog=os.path.join(e.root,'cg'); shutil.copy2(e.bin('coagent'),prog)
        a=e.daemon('a',['--appflags','--coagent',prog]); b=e.daemon('b')
        pair(a,b); wait_until(lambda: connected(a) and connected(b),30)
        s=a.status(); port=port_of(s['relay']['url']); rp=s['relay']['relay_pid']
        base=max(t for _,t in watch(a,2))
        os.rename(prog,prog+'.aside'); sock=None
        sig(rp,'-KILL')
        if hold:
            t0=now()
            while sock is None and now()-t0<8:
                so=socket.socket(); so.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
                try: so.bind(('127.0.0.1',port)); so.listen(1); sock=so
                except OSError: so.close(); time.sleep(0.002)
        w1=watch(a,aside); fail=(a.status().get('relay') or {})
        os.rename(prog+'.aside',prog); tb=now()
        w2=watch(a,12)
        back=wait_until(lambda: (a.status().get('relay') or {}).get('relay_pid'),40)
        tb=now()-tb; s=a.status()
        slow=lambda w:[x for x in w if x[1]>=1]
        print('OBS '+json.dumps(dict(case=tag,program_aside_s=aside,port_held=hold,status_before_max=base,aside_reads=len(w1),aside_max=max(t for _,t in w1),aside_slow=slow(w1),
          relay_status_while_failing={k:v for k,v in fail.items() if k not in('fingerprint','pin')},after_reads=len(w2),after_max=max(t for _,t in w2),after_slow=slow(w2),same_port=port_of((s.get('relay') or {}).get('url'))==port,
          log=[l[:150] for l in a.log().splitlines() if 'relay' in l and ('restart' in l or 'exited' in l or 'started' in l)][-8:]),sort_keys=True),flush=True)
        if sock: sock.close()
        print('relinked after',wait_until(lambda: connected(a) and connected(b),40) if not hold else 'n/a (port moved)',flush=True)
    finally: e.cleanup()
print('PROBE tick start',time.strftime('%F %T'),BIN,flush=True)
case('k1',14,False); case('k2',4,True)
print('PROBE end',time.strftime('%F %T'),flush=True)
