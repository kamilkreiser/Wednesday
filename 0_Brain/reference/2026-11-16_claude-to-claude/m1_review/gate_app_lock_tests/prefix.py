"""prefix.py <base> <head> <block template> <exit> <message> <date> <added out>: BACKLOG bytes."""
import sys
base, head = open(sys.argv[1], "rb").read(), open(sys.argv[2], "rb").read()
print("base bytes", len(base), "lines", base.count(b"\n"), "ends in newline", base.endswith(b"\n"))
print("head bytes", len(head), "lines", head.count(b"\n"))
print("prefix:", head.startswith(base))
flipped = bytes([base[0] ^ 1]) + base[1:]
print("control, first byte flipped:", head.startswith(flipped))
added = head[len(base):]
open(sys.argv[7], "wb").write(added)
lines = added.decode().splitlines()
print("added bytes", len(added), "lines", added.count(b"\n"))
want = ["- [ ] ", "  - Where:", "  - Symptom:", "  - Why deferred:", "  - Discovered:"]
print("one entry in the file's form:", len(lines) == 5 and all(l.startswith(w) for l, w in zip(lines, want)))
tpl = open(sys.argv[3], "rb").read().decode()
exp = tpl.replace("<exit>", sys.argv[4]).replace("<message>", sys.argv[5]).replace("<date>", sys.argv[6]).encode()
print("equal to the block with its three fills:", exp == added, len(exp), len(added))
if exp != added:
    for i, (x, y) in enumerate(zip(exp, added)):
        if x != y:
            print("first differing byte", i, exp[i:i + 60], added[i:i + 60]); break
print("control, one byte of the block changed:", exp.replace(b"stale", b"stole", 1) == added)
