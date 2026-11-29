#!/usr/bin/env python3
"""f2_extra.py <work dir> <socket dir> - POINT 2, the rest: (E1) the other direction, MUST STAY GREEN: lessons left out by clauses
a, b, c, d, t are not a gap; (E2) gaps combined; (E3) one word longer than Postgres indexes (a note, not a file-level gap);
(E4) a file that fails a NAMING rule and is also unreadable (by design not a gap: recorded)."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rlib import *
work, sock = sys.argv[1], sys.argv[2]; root, pgd = work + "/tree", work + "/pg"
P = lambda s: print(s, flush=True); T = lambda a: tool(a, root, pgd, sock)
P("f2_extra.py ; %s ; %s" % (time.strftime("%Y-%m-%d %H:%M:%S %Z"), os.popen("uptime").read().strip()))
rows = base_tree(root)
w(root, "0_Brain/daily/2027-01-20.md", "# d\n\n## Sessions\n- 06:19 the word is qzdaily here.\n")
les = {  # name: (text, row or None, clause planned)
 "2027-02-01_q-norow.md": (FM + "\n# a\n\nqzouta\n", None, "a"),
 "2027-02-02_q-otherseat.md": (FM + "\n# b\n\nqzoutb\n", row("2027-02-02_q-otherseat.md", "tuesday,friday"), "b"),
 "2027-02-03_q-notier.md": ("---\ndate: 2027-01-01\n---\n\n# c\n\nqzoutc\n", row("2027-02-03_q-notier.md"), "c"),
 "2027-02-04_q-mixed.md": (FM.replace("tier: W", "tier: MIXED") + "\n# c2\n\nqzoutc2\n", row("2027-02-04_q-mixed.md"), "c"),
 "2027-02-05_q-marker.md": (FM + "\n# d\n\n<!-- tier: P-Other/X -->\nqzoutd\n", row("2027-02-05_q-marker.md"), "d"),
 "2027-02-06_q-zwsp.md": (FM + "\n# t\n\nqz​outt\n", row("2027-02-06_q-zwsp.md"), "t"),
 "2027-02-07_q-latin1.md": ((FM + "\n# t2\n\nqzoutt2 caf").encode() + b"\xe9\n", row("2027-02-07_q-latin1.md"), "t"),
 "2027-02-08_q-in.md": (FM + "\n# in\n\nqzneighbourin\n", row("2027-02-08_q-in.md"), None),
}
for n, (text, r, cl) in les.items():
    w(root, L + n, text)
    if r: rows.append(r)
w(root, L + "_rules_index.tsv", "# h\n" + "\n".join(rows) + "\n")
P("== E1. MUST STAY GREEN: seven lessons left out by the RULE (a 1, b 1, c 2, d 1, t 2), nothing unreadable")
rc, o = T(["rebuild"]); rep = left_out_from_report(o)
P("  rebuild rc %d ; last line: %s" % (rc, last(o)[:330]))
P("  named: %s ; each under the planned clause: %s" % (dict((k, v[0]) for k, v in sorted(rep.items())), all(rep.get(n, ("?",))[0] == cl for n, (_, _, cl) in les.items() if cl)))
d, _ = dump(sock); P("  in the index: left-out tokens %d (want 0) ; neighbour %d (want > 0)" % (sum(d.count(t) for t in ("qzouta", "qzoutb", "qzoutc", "qzoutd", "qzoutt")), d.count("qzneighbourin")))
for c in ("check", "doctor", "up"):
    rc, o = T([c]); P("  %-6s rc %d : %s" % (c, rc, (first(o) if c != "up" else [l for l in o.split("\n") if l.startswith("check:")][-1])[:330]))
T(["stop"]); rc, o = tool(["doctor"], root, pgd, sock); P("  doctor, server stopped: rc %d : %s" % (rc, first(o)[:60] + " ... " + first(o)[-200:]))
P("== E2. the same tree, gaps COMBINED: a lesson mode 000, a lesson that is a FIFO, the ledger a symlink, the daily folder mode 000, a hard-linked skill, a skill row over the limit")
os.chmod(root + "/" + L + "2027-02-08_q-in.md", 0)
os.mkfifo(root + "/" + L + "2027-02-09_q-fifo.md")
os.rename(root + "/" + L + "_ledger.md", root + "/" + L + "_ledger.real"); os.symlink("_ledger.real", root + "/" + L + "_ledger.md")
os.chmod(root + "/0_Brain/daily", 0)
w(root, "0_Brain/skills/hl.md", "# hl\n\nqzhl\n"); os.link(root + "/0_Brain/skills/hl.md", work + "/hl.second")
w(root, "0_Brain/skills/big.md", "# big\n\n" + "word " * 18000 + "\n")
rc, o = T(["rebuild"]); P("  rebuild rc %d ; last line: %s" % (rc, last(o)[:420]))
P("  want: 4 other file(s) (unreadable 1, not a plain file 2, cut 1), and 2 lesson file(s) ; left out a=1 b=1 c=2 d=1 t=2 f=2")
for c in ("check", "doctor", "up"):
    rc, o = T([c]); P("  %-6s rc %d : %s" % (c, rc, (first(o) if c != "up" else [l for l in o.split("\n") if l.startswith("check:")][-1])[:420]))
    if c == "check":
        P("         names printed: %s" % [l.strip()[:80] for l in o.split("\n") if "NOT indexed:" in l])
T(["stop"]); rc, o = tool(["doctor"], root, pgd, sock); P("  doctor, server stopped: rc %d : %s" % (rc, first(o)[:330]))
os.chmod(root + "/0_Brain/daily", 0o755); os.chmod(root + "/" + L + "2027-02-08_q-in.md", 0o644)
P("== E3. (note) one WORD of 3,000 letters in a skill: Postgres does not index a word over 2,047 characters")
root3, pg3 = work + "/tree3", work + "/pg3"; rows = base_tree(root3); w(root3, L + "_rules_index.tsv", "# h\n" + "\n".join(rows) + "\n")
w(root3, "0_Brain/skills/longword.md", "# longword\n\nqzbefore " + "q" * 3000 + " qzafter\n")
rc, o = tool(["rebuild"], root3, pg3, sock); P("  rebuild rc %d ; psql notice lines: %s ; last line: %s" % (rc, [l[:80] for l in o.split("\n") if "too long" in l][:2], last(o)[:60]))
rc, o = tool(["search", "q" * 3000], root3, pg3, sock); P("  search for the long word: %s" % last(o)[:60])
rc, o = tool(["search", "qzafter"], root3, pg3, sock); P("  search for the word after it (control): %s" % last(o)[:60])
rc, o = tool(["check"], root3, pg3, sock); P("  check rc %d: %s" % (rc, first(o)[:100]))
P("== E4. (by design) a daily note NOT named as a plain date, and unreadable: a naming rule, not a gap")
w(root3, "0_Brain/daily/2027-01-20 copy.md", "# d\n\n- qzcopy\n"); os.chmod(root3 + "/0_Brain/daily/2027-01-20 copy.md", 0)
rc, o = tool(["rebuild"], root3, pg3, sock); P("  rebuild rc %d ; last line: %s" % (rc, last(o)[:200]))
rc, o = tool(["check"], root3, pg3, sock); P("  check rc %d: %s" % (rc, first(o)[:60]))
tool(["stop"], root3, pg3, sock)
P("postmasters with -D under my work dir: %d" % len([x for x in postmasters() if work in x[1]]))
