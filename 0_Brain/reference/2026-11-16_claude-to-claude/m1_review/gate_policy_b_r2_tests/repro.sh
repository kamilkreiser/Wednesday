#!/bin/bash
# QA-POLICY-B-R2 reproduction: the rows rows_repro_r2.jsonl through the check's three built trees (probe.sh: the built
# harness executables, no cargo), printed as base | cd7b6fd | head, four columns, per state. Needs the trees of prep.sh/build.sh.
W=/private/tmp/claude-501/qpb2
export QPB_XST='[["**/x",["**/x"]]]' QPB_ONLYST='default,**/.env,**/.env*,**/x'
for t in base c7 head; do bash $W/h/probe.sh $t $W/rows/rows_repro_r2.jsonl $W/out/repro_$t.jsonl > /dev/null; done
python3 -B - <<'PY'
import json
O='/private/tmp/claude-501/qpb2/out'
def load(t): return {v['id']:v for v in (json.loads(l) for l in open(f'{O}/repro_{t}.jsonl',encoding='utf-8')) if not v.get('meta')}
b,c,h=load('base'),load('c7'),load('head')
notes={json.loads(l)['id']:json.loads(l)['note'] for l in open('/private/tmp/claude-501/qpb2/rows/rows_repro_r2.jsonl',encoding='utf-8')}
for rid,hv in h.items():
    st='**/x' if ':x:' in rid else ('**/.env' if 'w5a' in rid or ':name:.env' in rid else 'default')
    f=lambda v: next(x['f4'] for x in v['states'] if x['st']==st)
    print(f"{notes[rid]}: {st} {f(b[rid])} -> {f(c[rid])} -> {f(hv)}; head B work {hv['b_ad']['work']} over {hv['b_ad']['over']}")
PY
