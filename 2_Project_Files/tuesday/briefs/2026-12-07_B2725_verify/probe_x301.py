"""Probe of lane B2706A (seat X301): gate B2690's evidence reach.py (whole suite in-process, test_oxpd1_edition.plain_jobs
wrapped) narrowed in its print to cell K25. For each plain_jobs call made inside K25 it records the subTest label and why
plain_jobs is empty: TEXT = the WORKFLOW_TEXT refusal; R6 = check_spellings finds a line; OTHER = empty by another rule
of plain_jobs; PLAIN = not empty. usage: python3 -I -B probe_x301.py <tree>
Prints `RAN <n> FAILURES <f> ERRORS <e>`, one `REACH test_k25 | <label> | <whys>` line per K25 row in run order,
and last `REACH k25 rows <n> TEXT <t> R6 <r> OTHER <o> PLAIN <p>`. Reads only; writes nothing."""
import collections, inspect, os, sys, unittest
tree = sys.argv[1]
tests = os.path.join(tree, "build", "tests")
sys.path.insert(0, os.path.join(tree, "build")); sys.path.insert(0, tests)
import repo_rules, test_oxpd1_edition as ed
original = ed.plain_jobs
seen = collections.OrderedDict()
def wrapped(workflow):
    result = original(workflow)
    test, label = "?", ""
    for info in inspect.stack():
        me = info.frame.f_locals.get("self")
        if isinstance(me, unittest.TestCase):
            test = me._testMethodName
            sub = getattr(me, "_subtest", None)
            label = (sub._message if sub is not None and isinstance(sub._message, str) else
                     (str(sub.params) if sub is not None else ""))
            break
    if not ed.WORKFLOW_TEXT.match(workflow):
        why = "TEXT"
    elif repo_rules.check_spellings(workflow.splitlines()):
        why = "R6"
    elif not result:
        why = "OTHER"
    else:
        why = "PLAIN"
    if test.startswith("test_k25"):
        seen.setdefault(label, set()).add(why)
    return result
ed.plain_jobs = wrapped
suite = unittest.defaultTestLoader.discover(tests)
res = unittest.TextTestRunner(stream=open(os.devnull, "w"), verbosity=0).run(suite)
print("RAN", res.testsRun, "FAILURES", len(res.failures), "ERRORS", len(res.errors))
count = collections.Counter()
for label, whys in seen.items():
    for why in whys:
        count[why] += 1
    print("REACH test_k25 |", label, "|", " ".join(sorted(whys)))
print("REACH k25 rows %d TEXT %d R6 %d OTHER %d PLAIN %d" % (len(seen), count["TEXT"], count["R6"], count["OTHER"],
                                                             count["PLAIN"]))
