#!/usr/bin/env python3
"""seat_mutant_verdicts.py <tests/mutants.sh of my byte copy> <dir of <name>.suite.log.gz>
The verdict of every seat mutant, computed AGAIN from the kept suite logs by the seat's own rule (tests/mutants.sh `one`):
CAUGHT = at least one '  FAIL  ' line matches the mutant's EXPECT pattern; RED-ELSEWHERE = FAIL lines, none matching;
SURVIVED = no FAIL line. I compute it here because the driver's own log in raw/ was replaced on disk under the running
driver by another session's commit (see verdict, 'Things of mine that went wrong'), so that log is not complete."""
import sys, re, gzip, os
src = open(sys.argv[1], encoding="utf-8").read()
py = src.split("<<'PY'\n", 1)[1].split("\nPY\n", 1)[0]
head = py.split('if name == "--list":')[0].replace("name, lane, pf, dst = sys.argv[1:5]", "")
ns = {}; exec(head, ns); M = ns["M"]
d = sys.argv[2]; caught = other = missing = 0; rows = []
for name, m in M.items():
    p = os.path.join(d, name + ".suite.log.gz")
    if not os.path.exists(p):
        rows.append((name, "NOT RUN YET (no suite log)")); missing += 1; continue
    log = gzip.open(p, "rt", encoding="utf-8", errors="replace").read().split("\n")
    fails = [l for l in log if "  fail  " in l.lower()]; passes = sum(1 for l in log if "  pass  " in l.lower())
    result = next((l for l in log if l.startswith("RESULT:")), "no RESULT line")
    if m is None:
        rows.append((name, "CONTROL-OK  %d passed, 0 failed [%s]" % (passes, result[:40]) if not fails and "0 failed" in result else "CONTROL-BROKEN %d FAIL lines [%s]" % (len(fails), result[:40]))); continue
    hits = [l for l in fails if re.search(m[3], l, re.I)]
    if hits:
        caught += 1; rows.append((name, "CAUGHT  %d failing line(s), %d on the expected assertion  [%s]" % (len(fails), len(hits), hits[0].strip()[6:120])))
    elif fails:
        other += 1; rows.append((name, "RED-ELSEWHERE  %d failing line(s), none on /%s/ ; first: %s" % (len(fails), m[3], fails[0].strip()[6:120])))
    else:
        other += 1; rows.append((name, "SURVIVED  the suite passed (%d) with this broken [%s]" % (passes, result[:40])))
for n, v in rows:
    print("%-42s %s" % (n, v))
print("MUTANTS (recomputed from %d kept suite logs): %d of %d caught on the expected assertion; %d not; %d not run yet" % (len(M) - missing, caught, len(M) - 1, other, missing))
