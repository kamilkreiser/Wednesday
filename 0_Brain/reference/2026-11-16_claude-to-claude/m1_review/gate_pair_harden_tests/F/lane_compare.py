"""PAIR-HARDEN differential comparer (written from the brief, section 6; not ported from the code).
usage: python3 -B -I compare.py <base.jsonl> <head.jsonl>
Rules:
 R0  the two files list the same inputs, in the same order, with the same method/fault/tag.
 R1  an input with no tag: every recorded field equal (each side's outcome sequence, final failed,
     whether the fault fired).
 R2  an input tagged (the harness put a small-order element into the pake.msg delivered to side X,
     as X's event k): the allowed class. Required: X's events before k equal at base and head;
     head X event k is exactly PakeMsg->Err(UnexpectedMessage("pake.msg")); base X event k went on
     (PakeMsg->Send[...]); head X failed; head other side received the abort
     (Abort->Err(PeerAborted)) and failed. The base's later failure is quoted, not judged.
Exit 0 only if no rule is violated."""
import json
import sys

HEAD_REFUSAL = 'PakeMsg->Err(UnexpectedMessage("pake.msg"))'


def load(p):
    return [json.loads(l) for l in open(p)]


def main():
    base, head = load(sys.argv[1]), load(sys.argv[2])
    bad = []
    equal = allowed = 0
    quoted = []
    if [r['id'] for r in base] != [r['id'] for r in head]:
        bad.append(('R0', '*', 'input lists differ'))
    for b, h in zip(base, head):
        i = b['id']
        for k in ('method', 'fault', 'tag'):
            if b[k] != h[k]:
                bad.append(('R0', i, f'{k} differs: {b[k]!r} vs {h[k]!r}'))
        if b['tag'] is None and h['tag'] is None:
            diffs = [k for k in ('inviter', 'joiner', 'inviter_failed', 'joiner_failed', 'fired') if b[k] != h[k]]
            if diffs:
                bad.append(('R1', i, f'fields differ: {diffs}; base={ {k: b[k] for k in diffs} } head={ {k: h[k] for k in diffs} }'))
            else:
                equal += 1
            continue
        if b['tag'] is None or h['tag'] is None:
            continue  # already reported by R0
        x = b['tag']['side']
        o = 'joiner' if x == 'inviter' else 'inviter'
        k = b['tag']['event']
        bx, hx = b[x], h[x]
        why = []
        if bx[:k] != hx[:k]:
            why.append('events before the tagged one differ')
        if len(hx) <= k or hx[k] != HEAD_REFUSAL:
            why.append(f'head did not refuse at the tagged message: {hx[k] if len(hx) > k else None!r}')
        if len(bx) <= k or not bx[k].startswith('PakeMsg->Send['):
            why.append(f'base did not go on at the tagged message: {bx[k] if len(bx) > k else None!r}')
        if not h[f'{x}_failed']:
            why.append('head side did not end failed')
        if 'Abort->Err(PeerAborted)' not in h[o] or not h[f'{o}_failed']:
            why.append('head other side did not receive the abort and fail')
        if why:
            bad.append(('R2', i, '; '.join(why)))
        else:
            allowed += 1
            later = [e for e in bx[k + 1:] + b[o] if 'Err(' in e]
            quoted.append((i, x, bx[k], later[:2]))
    print(f'inputs: base {len(base)} head {len(head)}; equal (R1): {equal}; allowed class held (R2): {allowed}; violations: {len(bad)}')
    for rule, i, msg in bad:
        print(f'VIOLATION {rule} {i}: {msg}')
    for i, x, ev, later in quoted:
        print(f'ALLOWED {i}: {x} at base: {ev}; base later: {later}')
    sys.exit(1 if bad else 0)


main()
