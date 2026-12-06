#!/usr/bin/env python3
"""QA-DAEMON-SERVICE (X) comparer: SIGTERM twin against `shutdown` twin of one scenario.
usage: xcmp.py <term/record.json> <sd/record.json>
THE ONE MASK RULE (applied to every string value, and to every number under a key in TIME_KEYS):
  (a) a decimal integer of 4+ digits -> <N>; (b) a hex run of 8+ chars -> <H>; (c) a run of 16+ chars of
  [A-Za-z0-9+/_=-] containing at least one digit -> <B>; (d) an RFC3339-like date-time -> <DT>;
  (e) the run folder's absolute path -> <RUN>; integers that are JSON numbers are masked by (a) too
  (pids, ports, ms clocks); the harness's own fields `t` (wall clock), `exit_ms` (a time) and `method`
  (the twin label) are not observations and are dropped.
ALLOWED, closed: (a) the `shutdown` reply (the stop step's `shutdown` field, sd twin only; it must equal
  {"v":1,"id":1,"ok":true,"result":{"stopping":true}} as JSON, else it is a difference);
  (b) the stop line `coagentd: SIGTERM received; stopping` <-> `coagentd: shutdown requested; stopping`.
Everything else is printed as a difference (path, term value, sd value)."""
import json, re, sys

A_LINE = "coagentd: SIGTERM received; stopping"
B_LINE = "coagentd: shutdown requested; stopping"
DROP = {"t", "exit_ms", "method"}
RX = [
    (re.compile(r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:?\d{2})?"), "<DT>"),
    (re.compile(r"(?=[A-Za-z0-9+/_=-]*\d)[A-Za-z0-9+/_=-]{16,}"), "<B>"),
    (re.compile(r"[0-9a-fA-F]{8,}"), "<H>"),
    (re.compile(r"\d{4,}"), "<N>"),
]


def mask_s(s, run):
    s = s.replace(run, "<RUN>")
    for rx, rep in RX:
        s = rx.sub(rep, s)
    return s


def mask(v, run):
    if isinstance(v, dict):
        return {k: mask(x, run) for k, x in v.items() if k not in DROP}
    if isinstance(v, list):
        return [mask(x, run) for x in v]
    if isinstance(v, str):
        # a JSON reply kept as text: parse, mask inside, so key order is not a difference
        if v[:1] == "{":
            try:
                return mask(json.loads(v), run)
            except Exception:
                pass
        return mask_s(v, run)
    if isinstance(v, bool) or v is None:
        return v
    if isinstance(v, int) and abs(v) >= 1000:
        return "<N>"
    return v


def diff(a, b, path, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            diff(a.get(k, "<absent>"), b.get(k, "<absent>"), path + "." + k, out)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            diff(x, y, "%s[%d]" % (path, i), out)
    elif a != b:
        out.append((path, a, b))


def main():
    ta, tb = sys.argv[1], sys.argv[2]
    A, B = json.load(open(ta)), json.load(open(tb))
    ra = ta.rsplit("/", 1)[0]
    rb = tb.rsplit("/", 1)[0]
    allowed, out = [], []
    sa, sb = A["steps"], B["steps"]
    if [s["step"] for s in sa] != [s["step"] for s in sb]:
        out.append(("steps", [s["step"] for s in sa], [s["step"] for s in sb]))
    for i, (x, y) in enumerate(zip(sa, sb)):
        x, y = json.loads(json.dumps(x)), json.loads(json.dumps(y))
        if x.get("step") == "stop":
            sd = y.get("shutdown")
            if x.get("shutdown") is None and sd is not None:
                ok = sd.get("ctl_exit") == 0 and json.loads(sd.get("reply") or "null") == {"v": 1, "id": 1, "ok": True, "result": {"stopping": True}}
                (allowed if ok else out).append(("step%d.stop.shutdown" % i, None, sd))
                x.pop("shutdown", None); y.pop("shutdown", None)
            for key in ("stderr",):
                xa, ya = x.get(key, []), y.get(key, [])
                if A_LINE in xa and B_LINE in ya and xa.count(A_LINE) == 1 and ya.count(B_LINE) == 1:
                    allowed.append(("step%d.stop.stderr" % i, A_LINE, B_LINE))
                    x[key] = [B_LINE if l == A_LINE else l for l in xa]
        if x.get("step") == "cleanup":
            pass
        diff(mask(x, ra), mask(y, rb), "step%d(%s)" % (i, x.get("step")), out)
    print("ALLOWED %d" % len(allowed))
    for p, a, b in allowed:
        print("  allowed", p, json.dumps(a)[:200], "|", json.dumps(b)[:200])
    print("DIFFERENCES %d" % len(out))
    for p, a, b in out:
        print("  diff", p, "\n     term:", json.dumps(a)[:600], "\n     sd  :", json.dumps(b)[:600])
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main())
