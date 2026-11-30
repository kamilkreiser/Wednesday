"""Compose the verdict: first line with the long dash taken from line 1 of the first verdict."""
import sys, re
first, body, out = sys.argv[1:4]
line1 = open(first, encoding="utf-8").readline()
m = re.match(r"^VERDICT: NO GO (\S) head [0-9a-f]{40}\n$", line1)
assert m and ord(m.group(1)) == 0x2014, line1
text = open(body, encoding="utf-8").read()
old = "Nothing in what the audit log blanks or shows has changed: the blanking code is byte-for-byte the same, only a test comment and one added note differ, and the email tests run as before (33 pass, none fail, 4 skipped)."
new = "Nothing in what the audit log blanks or shows has changed: the blanking code is byte-for-byte the same, only a test comment and one added note differ, and the email tests list the same 37 tests with 33 passing, none failing and 4 skipped."
assert text.count(old) == 1
text = text.replace(old, new)
assert text.count("outside a web link's own login part") == 1
text = text.replace("outside a web link's own login part", "outside a link's own login part")
head = f"VERDICT: GO WITH NOTES {m.group(1)} head ea36af52f3abdd77e4f4809929f37e2440f708be\n"
open(out, "w", encoding="utf-8").write(head + text)
