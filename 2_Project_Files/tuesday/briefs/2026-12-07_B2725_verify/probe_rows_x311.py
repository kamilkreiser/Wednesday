"""Drafter probe (lane B2721C): for every call to test_oxpd1_edition.plain_jobs made inside a cell whose name starts
test_k08, test_k14, test_k24 or test_k25, records the subTest label and what R6 says of that workflow text:
SPELL = check_spellings finds a line; BYTE = check_plain finds a line; TEXT = WORKFLOW_TEXT refuses it; else CLEAN.
usage: python3 -I -B probe_rows_c.py <tree>. Prints per cell the count of rows and, for each row R6's spelling check
refuses, one `REFUSED <cell> | <label>` line; last `ROWS <cell> n <rows> spell-refused <s> byte-refused <b> text-refused <t>` lines.
Reads only (the tree's own test modules in-process); writes nothing."""
import collections, inspect, os, sys, unittest
tree = sys.argv[1]
tests = os.path.join(tree, "build", "tests")
sys.path.insert(0, os.path.join(tree, "build")); sys.path.insert(0, tests)
import repo_rules, test_oxpd1_edition as ed
original = ed.plain_jobs
CELLS = ("test_k08", "test_k14", "test_k24", "test_k25")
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
    if test.startswith(CELLS):
        lines = workflow.splitlines()
        seen.setdefault((test[:8], label), set()).update(
            (["SPELL"] if repo_rules.check_spellings(lines) else []) + (["BYTE"] if repo_rules.check_plain(workflow.encode("utf-8")) else [])
            + (["TEXT"] if not ed.WORKFLOW_TEXT.match(workflow) else []) or ["CLEAN"])
    return result
ed.plain_jobs = wrapped
res = unittest.TextTestRunner(stream=open(os.devnull, "w"), verbosity=0).run(unittest.defaultTestLoader.discover(tests))
print("RAN", res.testsRun, "FAILURES", len(res.failures), "ERRORS", len(res.errors))
per = collections.defaultdict(lambda: collections.Counter())
for (cell, label), whys in seen.items():
    per[cell]["n"] += 1
    for w in whys:
        per[cell][w] += 1
    if whys & {"SPELL", "BYTE", "TEXT"}:
        print("REFUSED", cell, "|", label, "|", " ".join(sorted(whys)))
for cell in sorted(per):
    c = per[cell]
    print("ROWS %s n %d spell-refused %d byte-refused %d text-refused %d" % (cell, c["n"], c["SPELL"], c["BYTE"], c["TEXT"]))
