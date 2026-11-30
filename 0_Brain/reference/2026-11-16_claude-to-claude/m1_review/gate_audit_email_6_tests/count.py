"""P9: counts from the five-target logs and the red log, by program, with planted-failure controls.
usage: count.py <base run.out> <head run.out> [<red_full.log>]"""
import re, sys


def five(text):
    r = re.findall(r"^test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored", text, re.M)
    return len(r), sum(int(x[1]) for x in r), sum(int(x[2]) for x in r), sum(int(x[3]) for x in r)


base, head = (open(p).read() for p in sys.argv[1:3])
for n, t in (("base", base), ("head", head)):
    k, p, f, i = five(t)
    print(f"five targets {n}: {k} result lines, {p} passed, {f} failed, {i} ignored")
planted = head.replace("test result: ok. 9 passed; 0 failed", "test result: FAILED. 8 passed; 1 failed", 1)
print("control (one planted failure in a copy of the head log):", five(planted))
if len(sys.argv) > 3:
    log = open(sys.argv[3], errors="replace").read()

    def red(t):
        rows = re.findall(r"^([A-Za-z0-9_]+) +(.+?) +(RED|NOT-RED) +([A-Za-z0-9_:]+) *$", t, re.M)
        return (len(rows), sum(r[2] == "RED" for r in rows), sum(r[2] == "NOT-RED" for r in rows)), rows
    c, rows = red(log)
    print(f"red log: result rows {c[0]}, RED {c[1]}, NOT-RED {c[2]}")
    for pat in (r"^rows: .*$", r"^GREEN.*$", r"^RED CONTROLS .*$"):
        print("  ", re.findall(pat, log, re.M))
    for r in rows:
        if r[0].startswith("email_"):
            print("   email row:", r[0], r[2], r[3])
    for name in ("email_colon_path_led_kept", "email_colon_git_token_kept"):
        m = re.search(r"^" + name + r" .*\n((?: +evidence: .*\n){1,2})", log, re.M)
        print("   evidence", name, ":", m.group(1).strip().split("\n")[0] if m else None)
    planted = log.replace(" RED     test1_", " NOT-RED test1_", 1)
    print("control (one row turned NOT-RED in a copy):", red(planted)[0])
