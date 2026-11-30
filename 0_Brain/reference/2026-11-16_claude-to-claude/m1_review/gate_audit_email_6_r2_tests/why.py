"""For the `git` addresses the email rule keeps but a preview hides: the context text that triggers it."""
import sys, re, collections
sys.argv = sys.argv[:5]
src = open(sys.argv[0].rsplit("/", 1)[0] + "/r5.py").read()
src = src.replace('# ---------------- scheme-only URIs', '''for k, v in wex.items():
    c = collections.Counter()
    for t, r in v:
        low = t.lower().split("@git")[0]
        trig = [w for w in ("key", "token", "password", "curl -u", "://") if w in t]
        c[tuple(trig)] += 1
    print("TRIGGERS", k, c.most_common())
    only = sorted([x for x in v if not any(w in x[0] for w in ("key", "token", "password", "curl -u"))], key=lambda x: len(x[0]))
    for t, r in only[:5] + only[len(only)//2:len(only)//2+5] + only[-3:]:
        print("EX", k, repr(t), "->", repr(r))
sys.exit(0)
# ''', 1)
exec(compile(src, "r5-why", "exec"), {"__name__": "__why__", "sys": sys, "collections": collections})
