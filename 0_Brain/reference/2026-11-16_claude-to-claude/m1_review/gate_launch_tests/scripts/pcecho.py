# compare each PC echo record with the plan: argv bytes equal, env names/values equal (less the six the python shim adds)
import json
Q='/private/tmp/ql2-68cd610'
SHIM={b'CPATH',b'LC_CTYPE',b'LIBRARY_PATH',b'MANPATH',b'SDKROOT',b'__CF_USER_TEXT_ENCODING'}
n0=int(open(Q+'/rows/pc/rec_before.txt').read())
recs=[json.loads(l) for l in open(Q+'/sa/rec.jsonl').read().splitlines()[n0:]]
plans=[r for r in json.load(open(Q+'/rows/pc/result.json')) if r.get('plan') and 'args' in r['plan']]
echo=json.load(open(Q+'/rows/pc/echo.json'))
assert len(recs)==len(plans)==len(echo), (len(recs),len(plans),len(echo))
bad=0
for p,r,e in zip(plans,recs,echo):
    pe=sorted((bytes.fromhex(k),bytes.fromhex(v)) for k,v in p['plan']['kind']['pc']['env'])
    re_=sorted((bytes.fromhex(k),bytes.fromhex(v)) for k,v in r['env'] if bytes.fromhex(k) not in SHIM)
    ok = r['argv']==p['plan']['args'] and pe==re_ and e['exit']==0 and r['kind']=='run'
    bad+= not ok
    print(p['name'], 'OK' if ok else 'DIFF', 'args', [bytes.fromhex(a) for a in r['argv']], 'env names', [k for k,_ in re_][:6], '...', len(re_), 'work_dir text', bytes.fromhex(p['plan']['work_dir']))
print('rows',len(plans),'diff',bad)
