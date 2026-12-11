import re, sys
w = open(sys.argv[1]).read(); html = open(sys.argv[2]).read()
consts = dict(re.findall(r'pub const ([A-Z0-9_]+): &str =\s*"((?:[^"\\]|\\.)*)";', w, re.S))
alln = re.findall(r'\("([A-Z0-9_]+)", Side::(\w+),', w)
for n, side in alln:
    t = consts.get(n)
    if t is None: print(n, "not a simple const"); continue
    print(f"{n:22s} {side:5s} on_page_count={html.count(t)}")
