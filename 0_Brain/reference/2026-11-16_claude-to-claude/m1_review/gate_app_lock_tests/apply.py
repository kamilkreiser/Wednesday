"""apply.py <file> <old text file> <new text file>: one edit by text, refused a second time."""
import sys
f, o, n = sys.argv[1:4]
data = open(f, "rb").read()
old, new = open(o, "rb").read(), open(n, "rb").read()
co, cn = data.count(old), data.count(new)
print(f"before: old text {co}, new text {cn}")
if cn >= 1:
    print("REFUSED: the new text is already there"); sys.exit(2)
if co != 1:
    print("REFUSED: the old text is not there exactly once"); sys.exit(3)
data = data.replace(old, new)
open(f, "wb").write(data)
data = open(f, "rb").read()
print(f"after: old text {data.count(old)}, new text {data.count(new)}")
