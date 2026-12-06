#!/usr/bin/env python3
"""(L) notices: union of crates whose licence list names MPL (any form) in the tool's output for the
four targets, compared with THIRD-PARTY-NOTICES.md rows. Run with -I."""
import re, sys
Q = "/private/tmp/qa-as-b4011c"
T = ["aarch64-apple-darwin", "x86_64-apple-darwin", "x86_64-pc-windows-msvc", "aarch64-pc-windows-msvc"]
per = {}
for t in T:
    s = set()
    for line in open("%s/logs/L4_list_%s.log" % (Q, t)):
        m = re.match(r"^(\S+)@(\S+) \(\d+\): (.*)$", line.strip())
        if m and "MPL" in m.group(3).upper():
            s.add((m.group(1), m.group(2), m.group(3)))
    per[t] = s
    print(t, sorted(s))
union = set().union(*per.values())
print("same for all four:", all(per[t] == per[T[0]] for t in T))
rows = set()
for line in open(Q + "/h/apps/desktop/THIRD-PARTY-NOTICES.md"):
    m = re.match(r"^\| `([^`]+)` \| ([0-9.]+) \| ([^|]+) \|", line)
    if m:
        rows.add((m.group(1), m.group(2)))
tool = {(c, v) for c, v, _ in union}
print("notices rows:", sorted(rows))
print("in tool, missing from notices:", sorted(tool - rows))
print("in notices, not in tool:", sorted(rows - tool))
# control: a list with one crate dropped must be reported missing
print("control (drop option-ext from rows) reports:", sorted(tool - (rows - {("option-ext", "0.2.0")})))
sys.exit(0 if tool == rows else 1)
