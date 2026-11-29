#!/usr/bin/env python3
"""Per-seed tallies of the (C) attack cells from the harness outputs. usage: analyze.py <base prefix> <head prefix>"""
import json, re, sys, collections

bp, hp = sys.argv[1], sys.argv[2]


def load(p, b):
    try:
        return [json.loads(l) for l in open(f"{p}.{b}")]
    except FileNotFoundError:
        return []


def short(v):
    if isinstance(v, dict) and "ok" in v:
        if v.get("ok"):
            r = v.get("result") or {}
            m = r.get("messages")
            return f"ok messages={len(m) if isinstance(m, list) else '-'} timed_out={r.get('timed_out')}"
        return f"refused {v.get('error', {}).get('code')}: {v.get('error', {}).get('message')}"
    if isinstance(v, dict) and "result" in v:
        r = v["result"]
        t = (r.get("content") or [{}])[0].get("text", "")
        return f"mcp isError={r.get('isError')} text={'PEER TEXT' if 'QGB-' in t else t[:60]!r}"
    if isinstance(v, dict) and "code" in v:
        try:
            j = json.loads(v["stdout"]) if v["stdout"] else {}
        except Exception:
            j = {}
        h = j.get("hookSpecificOutput", {})
        return f"hook exit={v['code']} decision={h.get('permissionDecision') or j.get('decision')} stderr={v['stderr'].strip()[:50]!r}"
    return json.dumps(v)[:80]


H = {d["k"].split("/", 1)[1]: d["v"] for b in ["gated", "m1", "z", "ttl"] for d in load(hp, b)}
Hk = [(d["k"], d["v"]) for b in ["gated", "m1", "z", "ttl"] for d in load(hp, b)]
B = {d["k"]: d["v"] for b in ["gated", "m1", "z", "ttl"] for d in load(bp, b)}
tally = collections.Counter()
for k, v in Hk:
    n = k.split("/", 1)[1]
    if n.startswith("P:") and not re.search(r"(status|gate)_(before|after)$", n):
        shape = re.sub(r"^P:(mcp:)?(inbox_read|wait):", r"P:\1<tool>:", n)
        tally[(shape, short(v))] += 1
for (s, r), c in sorted(tally.items()):
    print(f"{c:4d}  {s:40s} {r}")
print("--- named cells")
for k, v in Hk:
    n = k.split("/", 1)[1]
    if re.match(r"(tuid:|raw:|Z:|ttl|parked_wait|newer_wait|newer_read|W2H:|read_args|wait_args|mcp\d|closed_read|end$)", n):
        print(f"  {k:45s} head: {short(v)}   | base: {short(B.get(k)) if k in B else '-'}")
