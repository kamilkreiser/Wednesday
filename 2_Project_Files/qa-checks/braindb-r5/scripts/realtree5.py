#!/usr/bin/env python3
"""realtree5.py <work dir> <socket dir> - POINT 2, the other direction on the REAL tree: a fresh rebuild into MY scratch cluster,
then check, doctor, status. A = my scratch copy of the Wednesday seat's allow-listed files (copied 13:19); B = the real tree read
in place (the tool only reads it). Adapted from the third checker's realtree.py (my paths; the evidence file is round 5's; the
ledger-citation study left out). No lesson is opened by this script itself."""
import os, sys, re, json, time, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *
work, sock = sys.argv[1], sys.argv[2]
P = lambda s: print(s, flush=True)
REAL = "/Volumes/DevMASTER/WEDNESDAY"; COPY = S + "/real/WEDNESDAY"; pgd = work + "/pgreal"
EV = REAL + "/2_Project_Files/brain-db/evidence/left_out_lessons_round5.txt"
P("realtree5.py ; %s ; %s" % (time.strftime("%Y-%m-%d %H:%M:%S %Z"), os.popen("uptime").read().strip()))
evtxt = open(EV, encoding="utf-8").read()
ev = left_out_from_report(evtxt)
P("the seat's evidence file (left_out_lessons_round5.txt) names %d left-out lessons by my parser: %s" % (len(ev), json.dumps(dict((c, sum(1 for v in ev.values() if v[0] == c)) for c in "abcdtf"))))
sets = {}
for label, root in (("A copy", COPY), ("B real tree in place", REAL)):
    t0 = time.time(); rc, out = tool(["rebuild"], root, pgd, sock); dt = time.time() - t0
    open("%s/rebuild-%s.out" % (work, label[0]), "w").write(out)
    rep = left_out_from_report(out); sets[label] = rep
    lines = out.strip().split("\n")
    P("== %s: FRESH rebuild rc %d in %.1f s" % (label, rc, dt))
    for l in lines:
        if re.match(r"\s+(rules|lesson|ledger|daily|skill|identity|people|architecture|rules_index|total)\s+\d", l) or "LESSONS:" in l or "rules index:" in l or "NOT indexed" in l or "the tree changed" in l:
            P("   " + l.strip()[:230])
    P("   LAST LINE: " + lines[-1])
    by = dict((c, sorted(n for n, v in rep.items() if v[0] == c)) for c in "abcdtf")
    P("   names in the report: %d ; by clause %s" % (len(rep), dict((c, len(v)) for c, v in by.items() if v)))
    rc, co = tool(["check"], root, pgd, sock); open("%s/check-%s.out" % (work, label[0]), "w").write(co)
    P("   check rc %d: %s" % (rc, co.split("\n")[0]))
    P("   check: %s" % [l.strip() for l in co.split("\n") if "left out:" in l or "skipped for a fault" in l])
    rc, do = tool(["doctor"], root, pgd, sock); P("   doctor rc %d: %s" % (rc, do.strip()[:120] + " ... " + do.strip()[-260:]))
    rc, uo = tool(["up"], root, pgd, sock); P("   up rc %d: %s" % (rc, [l[:80] for l in uo.split("\n") if l.startswith("check:")]))
    rc, so = tool(["status"], root, pgd, sock); P("   status rc %d: %s" % (rc, [l.strip() for l in so.split("\n") if "left_out" in l or "faults" in l]))
    P("   the report's names equal the seat's round 5 evidence file's names: %s (only in mine: %s ; only in theirs: %s)" % (set(rep) == set(ev), sorted(set(rep) - set(ev)), sorted(set(ev) - set(rep))))
    P("   same clause for every name: %s" % all(rep[n][0] == ev[n][0] for n in rep if n in ev))
P("A and B name the same lessons: %s" % (set(sets["A copy"]) == set(sets["B real tree in place"])))
tool(["stop"], REAL, pgd, sock)
rc, do = tool(["doctor"], COPY, pgd, sock); P("server STOPPED, doctor on the copy: rc %d: %s" % (rc, do.strip()[:120] + " ... " + do.strip()[-200:]))
rc, so = tool(["status"], REAL, pgd, sock); P("status rc %d: %s" % (rc, [l for l in so.split("\n") if l.startswith("server")]))
files = sorted(n for n in os.listdir(REAL + "/0_Brain/learnings") if re.fullmatch(r"\d{4}-\d{2}-\d{2}[_-].+\.md", n))
P("my own listing of the real learnings folder: %d lesson-named files, of them sync or backup copies: %s" % (len(files), [n for n in files if "(conflict_on_" in n or ".pre-" in n]))
P("postmasters with -D under my work dir: %d" % len([x for x in postmasters() if work in x[1]]))
