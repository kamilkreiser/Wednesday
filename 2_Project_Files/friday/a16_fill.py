#!/usr/bin/env python3
"""a16_fill.py: fill the five placeholders of the SERVICES ADDENDUM-16 main-in order.

usage: a16_fill.py <main full sha> <tree id> <main paths list file> <lane paths list file> <order in> <order out>

Reads the order, writes <order out> (never the input). Refuses when: a sha is not 40 hex, a list
is empty, the lane list is not 38 paths, a placeholder is absent from the input, or any brace
pair is left in the output. Prints the counts it used. Written 2026-12-07 by the Friday seat.
"""
import re
import sys

if len(sys.argv) != 7:
    sys.exit("usage: a16_fill.py <M> <TREE> <main list> <lane list> <order in> <order out>")
m, tree, f_main, f_lane, f_in, f_out = sys.argv[1:]
for name, v in (("M", m), ("TREE", tree)):
    if not re.fullmatch(r"[0-9a-f]{40}", v):
        sys.exit(f"REFUSED: {name} is not 40 hex: {v!r}")
if f_in == f_out:
    sys.exit("REFUSED: the output must not be the input")


def paths(f):
    rows = [x.strip() for x in open(f).read().splitlines() if x.strip()]
    if not rows:
        sys.exit(f"REFUSED: no path in {f}")
    if len(set(rows)) != len(rows):
        sys.exit(f"REFUSED: a path twice in {f}")
    return rows


pm, pl = paths(f_main), paths(f_lane)
if len(pl) != 38:
    sys.exit(f"REFUSED: the lane list holds {len(pl)} paths, the order says 38")
both = sorted(set(pm) & set(pl))
if both != ["BACKLOG.md"]:
    sys.exit(f"REFUSED: paths in both lists are {both}, expected BACKLOG.md alone")

t = open(f_in).read()
vals = {
    "{{M}}": m,
    "{{M_SHORT}}": m[:7],
    "{{TREE}}": tree,
    "{{PATHS_MAIN}}": f"{len(pm)} paths: " + ", ".join(f"`{p}`" for p in pm),
    "{{PATHS_LANE}}": ", ".join(f"`{p}`" for p in pl),
}
for k, v in vals.items():
    c = t.count(k)
    if c == 0:
        sys.exit(f"REFUSED: {k} is not in the input")
    t = t.replace(k, v)
    print(f"{k}: {c} place(s)")
left = sorted(set(re.findall(r"\{\{[^}]*\}\}", t)))
if left:
    sys.exit(f"REFUSED: left in the output: {left}")
open(f_out, "w").write(t)
print(f"written {f_out}: {len(t.encode())} bytes, main paths {len(pm)}, lane paths {len(pl)}, M {m[:7]}, tree {tree[:8]}")
