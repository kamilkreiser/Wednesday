import sys,os,re,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
BIN,TAG=sys.argv[1],sys.argv[2]
raw=lambda l: re.sub(r'"id":\d+,?','',l)
print('PROBE end-raw',time.strftime('%F %T'),BIN)
e=Env(BIN,TAG+'q')
try:
    u=e.daemon('u'); print('(i) fresh daemon:',raw(u.ctl('end')[0]))
    w=e.daemon('e'); w.ctl('invite_code',{}); print('(iii) state before:',w.status()['pairing'].get('state')); print('(iii) after invite_code:',raw(w.ctl('end')[0])); print('(iii) state after:',w.status()['pairing'].get('state'))
    a=e.daemon('a'); b=e.daemon('b'); pair(a,b); wait_until(lambda: connected(a) and connected(b),30)
    print('(ii) live session:',raw(a.ctl('end')[0]))
finally: e.cleanup()
print('PROBE end',time.strftime('%F %T'))
