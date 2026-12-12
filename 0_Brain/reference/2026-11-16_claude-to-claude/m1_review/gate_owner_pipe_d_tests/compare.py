"""compare.py A.jsonl B.jsonl : rows of two drives of qop_diff, after this normaliser. Allowed class of differences: none.
Normaliser, written before the first run from the orders' section 8 and docs/DAEMON.md 3 and 8:
  N1 the run folder's path (the root named in the first record)                     -> <ROOT>
  N2 the daemon's pid, only as the value of "pid" in a status reply equal to the started child's -> <PID>
  N3 the device key id, read from the first status reply's key_id of each daemon     -> <KEY>   (in every record of that daemon)
  N4 activity: "at_ms":<n> and "start":"<32 hex>"                                    -> <MS>, <START>
  N5 in stderr lines only: "<n> ms"                                                  -> <MS> ms
Every other byte is compared."""
import json, re, sys
def load(p):
    rows = [json.loads(l) for l in open(p, encoding="utf-8")]
    root = rows[0]["root"]; pid = {}; key = {}; out = []
    for r in rows:
        if r["k"] == "start": pid[r["who"]] = r["pid"]
        if r["k"] == "ipc" and r["who"] not in key:
            m = re.search(r'"key_id":"([^"]+)"', r["res"])
            if m: key[r["who"]] = m.group(1)
    for r in rows:
        if r["k"] == "run": r = {"k": "run", "seed": r["seed"]}
        if r["k"] == "start": r = {"k": "start", "who": r["who"]}
        s = json.dumps(r, sort_keys=True, ensure_ascii=False)
        s = s.replace(root, "<ROOT>")                                               # N1
        w = r.get("who")
        if w in key: s = s.replace(key[w], "<KEY>")                                 # N3
        if r["k"] == "ipc":
            s = s.replace('\\"pid\\":%d' % pid[w], '\\"pid\\":<PID>')               # N2
            s = re.sub(r'\\"at_ms\\":\d+', r'\\"at_ms\\":<MS>', s)                   # N4
            s = re.sub(r'\\"start\\":\\"[0-9a-f]{32}\\"', r'\\"start\\":\\"<START>\\"', s)
        if r["k"] == "stderr": s = re.sub(r"\b\d+ ms\b", "<MS> ms", s)               # N5
        out.append(s)
    return out, root, key
(a, ra, ka), (b, rb, kb) = load(sys.argv[1]), load(sys.argv[2])
import difflib
n = 0
for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if t == "equal": continue
    n += max(i2 - i1, j2 - j1)
    for s in a[i1:i2][:6]: print("  A:", s[:300])
    for s in b[j1:j2][:6]: print("  B:", s[:300])
kinds = {}
for s in a:
    k = json.loads(s)["k"] if s.startswith("{") else "?"; kinds[k] = kinds.get(k, 0) + 1
print(f"rows {len(a)}/{len(b)}; differing {n}; kinds in A {kinds}")
sys.exit(1 if n else 0)
