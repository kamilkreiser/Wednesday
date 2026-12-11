#!/usr/bin/python3 -I
"""Make must-fire plants P1..P6 from COPIES of real outputs. usage: mkplants.py base.jsonl head.jsonl outdir"""
import json, sys, os, copy
b = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
h = [json.loads(l) for l in open(sys.argv[2]) if l.strip()]
out = sys.argv[3]; os.makedirs(out, exist_ok=True)
BP = [0x58] + [0x66] * 31   # Ed25519 base point encoding (not small-order)

def idx(prefix):
    return next(i for i, r in enumerate(h) if r['id'].startswith(prefix))

def write(name, base, head):
    for tag, rows in (('base', base), ('head', head)):
        with open(f'{out}/{name}.{tag}.jsonl', 'w') as f:
            for r in rows:
                f.write(json.dumps(r) + '\n')

so = idx('Code-smallorder-toinvtrue-torsion3')   # S = inviter
hon = idx('Code-honest-0')

# P1: head went on (S events and failed taken from base)
H = copy.deepcopy(h); H[so]['inviter'] = b[so]['inviter']; H[so]['inviter_failed'] = b[so]['inviter_failed']
write('P1', b, H)
# P2: honest machine refused at head
H = copy.deepcopy(h)
k = next(i for i, e in enumerate(H[hon]['inviter']) if e.startswith('PakeMsg->'))
H[hon]['inviter'][k] = 'PakeMsg->Err(UnexpectedMessage("pake.msg"))'
write('P2', b, H)
# P3: other side's events before the abort differ
H = copy.deepcopy(h); H[so]['joiner'][0] = 'start:[Noise]'
write('P3', b, H)
# P4: the element is NOT small-order (base point) but the head still refuses; tag kept
B = copy.deepcopy(b); H = copy.deepcopy(h)
import re
for R in (B, H):
    R[so]['fault'] = re.sub(r'elem: \[[0-9, ]+\]', 'elem: [' + ', '.join(map(str, BP)) + ']', R[so]['fault'])
write('P4', B, H)
# P5: honest record, joiner_failed flipped at head
H = copy.deepcopy(h); H[hon]['joiner_failed'] = not H[hon]['joiner_failed']
write('P5', b, H)
# P6: an extra non-Finished event on S after the refusal
H = copy.deepcopy(h); H[so]['inviter'].append('Noise->Send[Noise]')
write('P6', b, H)
print('plants written: P1..P6 on', h[so]['id'], 'and', h[hon]['id'])
