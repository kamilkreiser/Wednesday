#!/usr/bin/env python3
"""QA-GATE-BIND's own comparer (rules R0-R7 and N, as written in STATUS_QA_GATE_BIND.md before any run).
usage: python3 -I -B qgb_compare.py <base prefix> <head prefix> [--noise <noise.json>] [--learn-noise <noise.json>]
  <prefix>.{gated,m1,z,ttl} are the harness outputs. Exit 0: no difference outside the allowed class; 1 otherwise.
  --learn-noise: (noise control, base vs base) write every differing (cell name, json path) to the file.
  --noise: ignore exactly the (cell name, json path) pairs of that file (and nothing else).
"""
import json, re, sys

BLOCKS = ["gated", "m1", "z", "ttl"]
GATE_MISSING = {"code": "gate_missing", "message": "no witnessed tool call: the gate did not see this read"}
BAD_ARGS_TEXTS = {"this command takes no arguments", "arguments missing or invalid"}
MCP_GATE_MISSING = {"content": [{"text": "coagent: the daemon refused (gate_missing).", "type": "text"}], "isError": True}
HEX32 = re.compile(r"\b[0-9a-f]{32}\b")


def load(prefix, block):
    cells = {}
    try:
        f = open(f"{prefix}.{block}")
    except FileNotFoundError:
        return None
    for line in f:
        d = json.loads(line)
        assert d["k"] not in cells, f"duplicate key {d['k']}"
        cells[d["k"]] = d["v"]
    return cells


class Norm:
    def __init__(self, meta):
        self.subs = []
        for name, tag in (("key_h", "<KEY_H>"), ("key_g", "<KEY_G>")):
            k = meta.get(name)
            if isinstance(k, str) and k:
                self.subs.append((k, tag))
                self.subs.append((k[:8], tag + "8"))
        if meta.get("root"):
            self.subs.insert(0, (meta["root"], "<ROOT>"))
        self.mids = {}

    def s(self, x):
        for a, b in self.subs:
            x = x.replace(a, b)

        def mid(m):
            v = m.group(0)
            if v not in self.mids:
                self.mids[v] = f"<MID{len(self.mids)}>"
            return self.mids[v]

        return HEX32.sub(mid, x)

    def cell(self, name, x, in_activity=False):
        """N correction 1 (after the first base-vs-head run, the one correction of rule N)."""
        y = self.v(x, in_activity)
        if isinstance(y, dict) and y.get("jsonrpc") == "2.0" and "id" in y and re.search(r"(^|:)mcp", name):
            y = {k: val for k, val in y.items() if k != "id"}
        if isinstance(y, dict) and isinstance(y.get("session"), dict):
            y = dict(y, session={k: val for k, val in y["session"].items() if k != "last_proven_frame_s"})
        return y

    def v(self, x, in_activity=False):
        if isinstance(x, str):
            return self.s(x)
        if isinstance(x, list):
            return [self.v(i, in_activity) for i in x]
        if isinstance(x, dict):
            out = {}
            for k, val in x.items():
                if in_activity and k in ("at_ms", "start"):
                    continue
                out[self.s(k)] = self.v(val, in_activity)
            return out
        return x


def name_of(k):
    return k.split("/", 1)[1]


def gen_path(p):
    return re.sub(r"\[\d+\]", "[*]", p)


def diff_paths(a, b, p=""):
    if type(a) != type(b):
        return [p or "."]
    if isinstance(a, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append(f"{p}.{k}")
            else:
                out += diff_paths(a[k], b[k], f"{p}.{k}")
        return out
    if isinstance(a, list):
        if len(a) != len(b):
            return [p + ".len"]
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += diff_paths(x, y, f"{p}[{i}]")
        return out
    return [] if a == b else [p or "."]


def strip_ignored(v, cellname, noise, p=""):
    """Remove the (cell name, path) pairs the noise control listed; nothing else."""
    if isinstance(v, dict):
        return {k: strip_ignored(x, cellname, noise, f"{p}.{k}") for k, x in v.items()
                if (gen_name(cellname), gen_path(f"{p}.{k}")) not in noise}
    if isinstance(v, list):
        return [strip_ignored(x, cellname, noise, f"{p}[{i}]") for i, x in enumerate(v)]
    return v


def gen_name(n):
    # activity lines are keyed by seq; generalise numbers inside names
    return re.sub(r"\d+", "#", n)


def is_probe_ok(v):
    """R3: a head-only IPC probe answer."""
    if not isinstance(v, dict) or v.get("ok") is not False or "result" in v:
        return False
    e = v.get("error") or {}
    if e.get("code") == "gate_missing":
        return e.get("message") == GATE_MISSING["message"]
    if e.get("code") == "bad_args":
        return e.get("message") in BAD_ARGS_TEXTS
    return False


def is_mcp_probe_ok(v):
    r = (v or {}).get("result")
    if r == MCP_GATE_MISSING:
        return True
    # refused by the server before the daemon: an isError result without peer text
    if isinstance(r, dict) and r.get("isError") is True:
        t = json.dumps(r)
        return "QGB-" not in t and "messages" not in t
    return False


def main():
    a = sys.argv[1:]
    bp, hp = a[0], a[1]
    noise, learn = set(), None
    if "--noise" in a:
        noise = {tuple(x) for x in json.load(open(a[a.index("--noise") + 1]))}
    if "--learn-noise" in a:
        learn = a[a.index("--learn-noise") + 1]
    diffs, listed, counts, learned = [], [], {}, set()

    def count(c):
        counts[c] = counts.get(c, 0) + 1

    for blk in BLOCKS:
        B, H = load(bp, blk), load(hp, blk)
        if B is None and H is None:
            continue
        if B is None or H is None:
            diffs.append((blk, "block missing on one side"))
            continue
        mb = next(v for k, v in B.items() if name_of(k) == "meta")
        mh = next(v for k, v in H.items() if name_of(k) == "meta")
        nb, nh = Norm(mb), Norm(mh)
        head_is_base = learn is not None  # noise control: both sides are base runs
        # R0
        if head_is_base:
            kb, kh = set(B), set(H)
        else:
            kb = {k for k in B if not name_of(k).startswith(("B:", "W2B:"))}
            kh = {k for k in H if not name_of(k).startswith(("P:", "W2H:"))}
        for k in sorted(kb ^ kh):
            if name_of(k).startswith("Z:") or name_of(k) == "meta":
                continue
            diffs.append((blk, f"R0 key on one side only: {k} ({'base' if k in kb else 'head'})"))
        # walk the head's cells in order
        probe_status = {}
        for k in sorted(set(B) | set(H)):
            n = name_of(k)
            if n == "meta":
                continue
            act = n.startswith("activity")
            vb = nb.cell(n, B[k], act) if k in B else None
            vh = nh.cell(n, H[k], act) if k in H else None
            if n.startswith("P:") and not head_is_base:
                if vh is None:
                    continue
                if n.startswith("P:mcp:") and not re.search(r"(status|gate)_(before|after)$", n):
                    count("R3 mcp probe")
                    if not is_mcp_probe_ok(H[k]):
                        diffs.append((blk, f"R3 MCP probe released or answered otherwise: {k}: {json.dumps(H[k])[:300]}"))
                elif re.search(r"(status|gate)_(before|after)$", n):
                    step = k.split("/")[0]
                    which = re.sub(r"_(before|after)$", "", n)
                    probe_status.setdefault((step, which), {})[n.rsplit("_", 1)[1]] = nh.cell(n, H[k])
                else:
                    count("R3 ipc probe")
                    if not is_probe_ok(H[k]):
                        diffs.append((blk, f"R3 probe not refused as required: {k}: {json.dumps(H[k])[:300]}"))
                continue
            if n.startswith("B:"):
                count("B base-only (listed)")
                listed.append((blk, k, "base", json.dumps(B.get(k))[:260]))
                continue
            if n.startswith("Z:"):
                count("R7 Z")
                if n.startswith("Z:event_without_id"):
                    if vb != vh:
                        diffs.append((blk, f"R7/R1 Z hook answer differs: {k}"))
                else:
                    listed.append((blk, k, "Z", f"base={json.dumps(B.get(k))[:200]} | head={json.dumps(H.get(k))[:200]}"))
                continue
            if n.startswith("W2H:") or n.startswith("W2B:"):
                continue
            if vb is None or vh is None:
                continue  # R0 already reported
            vb2, vh2 = strip_ignored(vb, n, noise), strip_ignored(vh, n, noise)
            kind = "R5 activity" if act else ("R1 hook" if isinstance(vb, dict) and set(vb) == {"code", "stdout", "stderr"} else ("R4 gate.json" if "gate" in n and isinstance(vb, str) else "R2 ipc/mcp"))
            count(kind)
            if vb2 != vh2:
                if learn is not None:
                    for pth in diff_paths(vb, vh):
                        learned.add((gen_name(n), gen_path(pth)))
                else:
                    diffs.append((blk, f"{kind} differs: {k}: paths {diff_paths(vb2, vh2)[:6]} base={json.dumps(vb2)[:240]} head={json.dumps(vh2)[:240]}"))
        # R3: status and gate.json unchanged across each probe group
        for (step, which), d in probe_status.items():
            count("R3 probe-group status/gate")
            if d.get("before") != d.get("after"):
                diffs.append((blk, f"R3 {which} changed across the probe group at step {step}: {json.dumps(d)[:400]}"))
        # R6: W-2 shapes
        if not head_is_base:
            for k in sorted(H):
                n = name_of(k)
                if n.startswith("W2H:"):
                    kb2 = k.replace("W2H:", "W2B:")
                    count("R6 W-2 pair")
                    vh, vb = nh.cell(n, H[k]), nb.cell(kb2, B.get(kb2))
                    sb = B.get(k.replace("W2H:", "B:") + ":shape")
                    if vh != vb:
                        diffs.append((blk, f"R6 W-2 shape at head != base without call_id: {k}: base={json.dumps(vb)[:200]} head={json.dumps(vh)[:200]}"))
                    listed.append((blk, k, "W-2", f"base(shape)={json.dumps(sb)[:160]} | head(shape)={json.dumps(H[k])[:160]}"))
    if learn is not None:
        json.dump(sorted(learned), open(learn, "w"), indent=0)
        print(f"noise control: {len(learned)} (cell, path) pairs differ between the two base runs:")
        for x in sorted(learned):
            print("   ", x)
    print("cells compared per rule:", json.dumps(counts, sort_keys=True))
    print(f"differences outside the allowed class: {len(diffs)}")
    for d in diffs:
        print("  DIFF", d[0], d[1])
    print(f"listed (allowed class / findings against RULING 7 / base-only): {len(listed)}")
    for x in listed:
        print("  LIST", *x)
    sys.exit(1 if diffs else 0)


main()
