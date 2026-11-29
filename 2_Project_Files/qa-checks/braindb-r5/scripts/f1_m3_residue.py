#!/usr/bin/env python3
"""f1_m3_residue.py <work dir> <socket dir> - what is LEFT when a lesson is also read and hashed again at validation
(the trial fix shape, QTOOL = my patched scratch copy): B, A, B with mapped writes. The lesson is read in B (OTHER, row tuesday);
the tree is in A (OWNER, row all) while the index is read and hashed again; it is back in B when the lesson is read again.
Both reads of the lesson see OTHER, both reads of the index see `all`, none of the five numbers moves. Same invariant as everywhere:
at every instant, text OTHER implies row tuesday."""
import os, sys, time, mmap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *
work, sock = sys.argv[1], sys.argv[2]
P = lambda s: print(s, flush=True)
Z = "2027-01-02_q-flip.md"; OWN, OTH = "qzmapOWNER", "qzmapOTHER"
TXT = lambda t: FM + "\n# Flip\n\nThe word is %s here.\n" % t
root = os.path.join(work, "m3"); pgd = os.path.join(work, "m3-pg"); rows = base_tree(root)
zp = os.path.join(root, L + Z); ip = os.path.join(root, L + "_rules_index.tsv")
idx = lambda seats: "# header\n" + "\n".join(rows + [row(Z, seats, rule="When testing: qzfliprule%s do it." % seats)]) + "\n"
P("f1_m3_residue.py ; tool %s ; %s" % (TOOL.split("scratchpad/")[1], time.strftime("%Y-%m-%d %H:%M:%S %Z")))
put(ip, idx("tuesday")); put(zp, TXT(OTH))
fd = os.open(zp, os.O_RDWR); mm = mmap.mmap(fd, 0, mmap.MAP_SHARED, mmap.PROT_READ | mmap.PROT_WRITE)
to_A = lambda: (mm.__setitem__(slice(None), TXT(OWN).encode()), put(ip, idx("all")))      # text first, then the row
to_B = lambda: (put(ip, idx("tuesday")), mm.__setitem__(slice(None), TXT(OTH).encode()))  # row first, then the text
rc, out, reached = tool_holds(["rebuild"], root, pgd, sock, [("1-" + Z, to_A), ("1-MIDVALIDATE", to_B)])
d, _ = dump(sock)
P("rebuild rc %d ; pause points reached %s ; 'read it again' notices %d" % (rc, reached, out.count("the tree changed while it was read (try")))
P("last line: %s" % last(out)[:150])
P(">>> OTHER text in the index: %d ; rule line of the `all` row in the index: %d ; lesson named as left out: %s" % ((d or "").count(OTH), (d or "").count("qzflipruleall"), Z in left_out_from_report(out)))
rc, o = tool(["check"], root, pgd, sock); P("check afterwards (disk is in B): rc %d: %s" % (rc, first(o, 2)[:230]))
mm.close(); os.close(fd); tool(["stop"], root, pgd, sock)
P("postmasters with -D under my work dir: %d" % len([x for x in postmasters() if work in x[1]]))
