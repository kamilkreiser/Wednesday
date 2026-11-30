"""R4: the test lists at both SHAs and the head's run, judged from the logs my build.sh wrote."""
import hashlib, re, sys

L = sys.argv[1]
read = lambda n: open(f"{L}/{n}", "rb").read()
base, head = read("list_base.out"), read("list_head.out")
sh = lambda b: hashlib.sha256(b).hexdigest()


def tests(b):
    return [l for l in b.decode().split("\n") if l.endswith(": test")]


def same(a, b):
    return a == b


failed = []


def want(name, ok, text):
    print(("PASS " if ok else "FAIL ") + name + ": " + text)
    if not ok:
        failed.append(name)


want("R4-list", same(base, head) and len(tests(head)) == 37 and sh(head).startswith("77f886ab") and sh(head).endswith("4214"),
     f"base sha256 {sh(base)}; head {sh(head)}; {len(tests(head))} tests")
t = tests(head)[0]
edited = head.replace(t.encode(), t.replace(": test", "x: test").encode(), 1)
want("R4-list-control", edited != head and not same(base, edited), f"one name edited ({t!r}): equal {same(base, edited)}, sha256 {sh(edited)[:16]}")
out, err = read("test_head.out").decode(), read("test_head.err").decode()
rows = re.findall(r"^test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored; (\d+) measured; (\d+) filtered out", out, re.M)
runs = re.findall(r"Running tests/(\S+)\.rs", err)
for n, r in zip(runs, rows):
    print(f"   {n}: {r[0]} {r[1]} passed, {r[2]} failed, {r[3]} ignored, {r[5]} filtered out")
tot = [sum(int(r[i]) for r in rows) for i in (1, 2, 3, 5)]
want("R4-run", len(rows) == 5 and sorted(runs) == [f"ae{n}_email" for n in ("2", "3", "4", "5")] + ["ae_email"] or
     (len(rows) == 5 and sorted(runs) == sorted(["ae_email", "ae2_email", "ae3_email", "ae4_email", "ae5_email"]) and tot == [33, 0, 4, 0]),
     f"{len(rows)} targets {runs}: {tot[0]} passed, {tot[1]} failed, {tot[2]} ignored")
want("R4-counts", tot == [33, 0, 4, 0], f"totals {tot}")
print("warnings in build logs:", sum(len(re.findall(r"^warning", read(n).decode(), re.M)) for n in ("list_base.err", "list_head.err", "test_head.err", "probe_build.log")))
print("FAILED:", failed or "none")
