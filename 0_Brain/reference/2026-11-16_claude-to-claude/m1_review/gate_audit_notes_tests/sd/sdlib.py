# QA-AUDIT-NOTES session comparer library. Removal test (stated before the first run, AFTER-BLIND RULED 3, in
# this harness's record terms): a step is REMOVABLE when its answer starts with "Err" and some peer column that
# did not read EMPTY before the step reads EMPTY after it, where EMPTY = "Some((None, None, 0, None))" (no top
# event, no top checkpoint, log length 0, no anchor: nothing by every public reading peer() gives).
import subprocess, os, re
EMPTY='Some((None, None, 0, None))'
Q='/private/tmp/qan-190b740'
ENV=dict(os.environ, HOME=Q+'/home', TMPDIR=Q+'/tmpd')
def run(binary, out, seed, n, mode, skip=None, jobs=None, steps=14):
    e=dict(ENV, QAN_SD_OUT=out, QAN_SD_SEED=str(seed), QAN_SD_N=str(n), QAN_SD_MODE=mode, QAN_SD_STEPS=str(steps))
    e.pop('QAN_SD_SKIP',None); e.pop('QAN_SD_JOBS',None)
    if skip is not None:
        p=out+'.skip'; open(p,'w').write(''.join(f'{a} {b}\n' for a,b in sorted(skip))); e['QAN_SD_SKIP']=p
    if jobs is not None:
        p=out+'.jobs'; open(p,'w').write(''.join(f'{a} {b}\n' for a,b in jobs)); e['QAN_SD_JOBS']=p
    r=subprocess.run([binary,'--exact','qan_sd_run','--nocapture','--test-threads','1'],env=e,capture_output=True,text=True)
    if r.returncode: raise SystemExit('harness failed: '+r.stdout[-2000:]+r.stderr[-2000:])
    return parse(out)
def pstate(s):
    m=re.match(r'peers=\[(.*)\];parts=(.*);n=(\d+);digest=([0-9a-f]+)$',s)
    peers=re.findall(r'"((?:[^"\\]|\\.)*)"',m.group(1))
    return {'peers':peers,'parts':m.group(2),'n':int(m.group(3)),'digest':m.group(4),'raw':s}
def parse(path):
    S={}
    for l in open(path):
        f=l.rstrip('\n').split('\t')
        sid=f[0]; st=int(f[1])
        S.setdefault(sid,{})[st]={'op':f[2],'fail':int(f[3]),'ans':f[4],'state':pstate(f[5])}
    return S
def removable(sch,st):
    a=sch[st]; b=sch.get(st-1)
    if not a['ans'].startswith('Err') or b is None: return False
    return any(x==EMPTY and y!=EMPTY for x,y in zip(a['state']['peers'],b['state']['peers']))
def col_of(op):
    if ' own ' in op: return None
    if 'outsider' in op: return 3
    if re.search(r'(main|fork|badsig |othersession |join )A|join A',op) or re.search(r'\bA\d|\bA$|mainA|forkA',op): return 0
    if re.search(r'mainC|forkC|join C',op): return 1
    return None
def kept_rule(b,h):
    """per-step rule at a kept step: equal, or F2/F3 (failure injected; nothing stored: states equal)."""
    if b['ans']==h['ans'] and b['state']['raw']==h['state']['raw']: return 'EQUAL'
    same=b['state']['raw']==h['state']['raw']
    op=h['op']; f=h['fail']
    if same and f and b['ans'].startswith('Err(Store(') :
        if op.startswith('roster fork') and h['ans'].startswith('Err(Roster(Fork('): return 'F2'
        if (op.startswith('ev ') or op.startswith('head ')) and h['ans'].startswith('Err(Receive(Fork('): return 'F3'
        if op.startswith('hs ') and h['ans'].startswith('Ok([') and h['ans']!='Ok([])': return 'F3'
    # an F1 shape at a kept step (for Rule A's count): answers equal, only EMPTY vs None columns differ
    if b['ans']==h['ans'] and b['state']['digest']==h['state']['digest'] and b['state']['n']==h['state']['n']:
        d=[(x,y) for x,y in zip(b['state']['peers'],h['state']['peers']) if x!=y]
        if d and all(x==EMPTY and y=='None' for x,y in d): return 'F1-SHAPE'
    return 'UNATTRIBUTED'
