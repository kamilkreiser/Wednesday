#!/usr/bin/env python3
"""f1_t3.py <work dir> <socket dir> - T3 of f1_attacks.py again, with the index comparison done properly: my first run compared
whole pg_dump outputs, which always differ (pg_dump writes a random `\\restrict` line; the seat's suite leaves it and built_at out).
Also: the K18 case on a cluster with no previous index, which my p34.py ran while another server of mine held the socket directory."""
import os, sys, time, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *
work, sock = sys.argv[1], sys.argv[2]
P = lambda s: print(s, flush=True)
strip = lambda d: "\n".join(l for l in (d or "").split("\n") if "built_at" not in l and not re.match(r"^.(un)?restrict ", l))
Z = "2027-01-02_q-flip.md"; OWN, OTH = "qzmapOWNER", "qzmapOTHER"
TXT = lambda t: FM + "\n# Flip\n\nThe word is %s here.\n" % t
root = os.path.join(work, "t3"); pgd = os.path.join(work, "t3-pg"); rows = base_tree(root)
for i in range(40):
    n = "2027-06-%02d_q-fill-%03d.md" % (i % 28 + 1, i); w(root, L + n, FM + "\n# Lesson\n\nThe word is qzfill%03d here.\n" % i); rows.append(row(n))
zp = os.path.join(root, L + Z); ip = os.path.join(root, L + "_rules_index.tsv"); f0 = os.path.join(root, L + "2027-06-01_q-fill-000.md")
idx = lambda seats: "# header\n" + "\n".join(rows + [row(Z, seats, rule="When testing: qzfliprule%s do it." % seats)]) + "\n"
P("f1_t3.py ; %s ; %s" % (time.strftime("%Y-%m-%d %H:%M:%S %Z"), os.popen("uptime").read().strip()))
put(zp, TXT(OWN)); put(ip, idx("all"))
rc, out = tool(["rebuild"], root, pgd, sock); P("baseline rebuild in state A: rc %d" % rc)
base, _ = dump(sock); base2, _ = dump(sock)
P("instrument: two dumps of the SAME index compare equal after the filter: %s (and unfiltered: %s)" % (strip(base) == strip(base2), base == base2))
put(ip, idx("tuesday")); put(zp, TXT(OTH))
bump = lambda k: (lambda: put(f0, FM + "\n# Lesson\n\nThe word is qzfillbump%d here.\n" % k))
rc, out, reached = tool_holds(["rebuild"], root, pgd, sock, [("1-VALIDATE", bump(1)), ("2-VALIDATE", bump(2)), ("3-" + Z, lambda: (put(zp, TXT(OWN)), put(ip, idx("all"))))])
after, _ = dump(sock)
P("T3: the tear only in try 3: rebuild rc %d (want 5); reached %s" % (rc, reached))
P("    last line: %s" % last(out)[:200])
P("    index identical to the baseline after the refusal: %s (control: after the next, successful, rebuild it must differ)" % (strip(after) == strip(base)))
rc, out = tool(["check"], root, pgd, sock); P("    check after the refused rebuild: rc %d: %s" % (rc, first(out, 2)[:260]))
rc, out = tool(["rebuild"], root, pgd, sock); again, _ = dump(sock)
P("    next rebuild, tree still: rc %d ; index now differs from the baseline: %s ; OTHER %d OWNER %d bump2 %d" % (rc, strip(again) != strip(base), again.count(OTH), again.count(OWN), again.count("qzfillbump2")))
tool(["stop"], root, pgd, sock)
P("K18 on a cluster with NO previous index (twin file names):")
root4 = work + "/k18"; rows = base_tree(root4); X = "2027-05-01_q-dup.md"; XZ = "2027-05-01_q-dup​.md"; pg5 = work + "/pg-k18b"
w(root4, L + X, FM + "\n# dup\n\nThe word is qzk18own here.\n"); w(root4, L + XZ, FM + "\n# twin\n\nThe word is qzk18twin here.\n")
w(root4, L + "_rules_index.tsv", "# h\n" + "\n".join(rows + [row(X, rule="When testing: qzk18rule do it.")]) + "\n")
rc, o = tool(["rebuild"], root4, pg5, sock); P("    rebuild rc %d (want 1) ; last line: %s" % (rc, last(o)[:130]))
rc, o = tool(["check"], root4, pg5, sock); P("    check rc %d: %s" % (rc, first(o)[:130]))
rc, o = tool(["doctor"], root4, pg5, sock); P("    doctor rc %d: %s" % (rc, first(o)[:60] + " ... " + first(o)[-150:]))
rc, o = tool(["up"], root4, pg5, sock); P("    up rc %d: %s" % (rc, last(o)[:130]))
rc, o = tool(["search", "qzk18own"], root4, pg5, sock); P("    search rc %d: %s" % (rc, last(o)[:130]))
tool(["stop"], root4, pg5, sock)
P("postmasters with -D under my work dir: %d" % len([x for x in postmasters() if work in x[1]]))
