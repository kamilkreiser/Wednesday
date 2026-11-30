"""Edit my own r5.py: clause-drop controls over every glued git input; per-user-class counts; cross-checks."""
import sys
p = sys.argv[1]
s = open(p).read()
def sub(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)

# cross-checks of my two oracles against the code, and the clause-drop controls moved before the address filter
sub('''    ad = read_address(b, at)
    if not inside:''', '''    ad = read_address(b, at)
    tally("oracle").add("inside by my definition => no email span", not (inside and covering), text, row)
    if not inside and ad is not None and b[ad[1]:ad[1] + 1] != b":":
        tally("oracle").add("outside, read address not before a colon => exactly that span", covering == [ad], text, row)
    # clause-drop controls: every glued input whose local run is `git`, address read or not
    j = at
    while j > 0 and chr(b[j - 1]) in LOCALB:
        j -= 1
    nm0 = FMT.sub("", name)
    if (not inside and b[j:at].decode().lstrip(".") == "git" and tail.startswith("://") and nm0
            and b[at + 1:].startswith((nm0 + tail).encode()) and ":" not in nm0 and "/" not in nm0):
        for d in [None] + DROPS:
            if accept(nm0, d):
                tally(f"W-3-drop:{d}").add("accepted => readable", not covering, text, row)
            elif front(nm0, d):
                tally(f"W-3-drop:{d}").add("front only => masked", bool(covering), text, row)
    if not inside:''')
sub('''            for d in DROPS:
                a2 = accept(nm, d)
                if a2:
                    tally(f"W-3-drop:{d}").add("clause dropped: accepted => readable", kept_email, text, row)
                elif front(nm, d):
                    tally(f"W-3-drop:{d}").add("clause dropped: front only => masked", masked, text, row)
''', '')
# apart class split by user, both colon forms
sub('''        if not inside and b.find(b":/", at) >= 0 and tail.startswith((":/", ":~")):
            note(("W-1 address read does not stand directly before the colon", "masked" if masked else "kept"), text, row)''',
'''        if not inside and tail.startswith((":/", ":~")):
            note(("W-1 address read does not stand directly before the colon",
                  "user git" if user == "git" else "other user", "masked" if masked else "no span"), text, row)''')
# per user class, outside a part
sub('''    addr = b[s:e].decode()
''', '''    addr = b[s:e].decode()
    w_u = FMT.sub("", u)
    ucls = ("git" if w_u == "git" else "dots+git" if w_u.lstrip(".") == "git" else
            "rule reads git, written user longer" if user == "git" else
            "contains/resembles git" if "git" in w_u.lower() or w_u in ("gi", "g.it", "gi t") else "another user")
''')
sub('''        # wrong reading: `.git` counted as another user''', '''        if not inside:
            percls[("W-1", ucls, "kept" if kept_email else "masked")] += 1
        # wrong reading: `.git` counted as another user''')
sub('''        if cls == "neither":''', '''        if not inside:
            percls[("W-3..5 " + cls, ucls, "kept" if kept_email else "masked")] += 1
        if cls == "neither":''')
sub('''    # ---- W-3, W-4, W-5: user git glued to a following link `name://`''', '''    if user != "git" and not inside and tail.startswith("://") and name and ":" not in name and "/" not in name:
        nm = FMT.sub("", name)
        if b[at + 1:].startswith((nm + tail).encode()) and (accept(nm) or front(nm)):
            percls[("outside W-3..5 (other users, no claim) " + ("accepted" if accept(nm) else "front only"), ucls,
                    "kept" if kept_email else "masked")] += 1
    # ---- W-3, W-4, W-5: user git glued to a following link `name://`''')
sub('''# ---------------- the pool.''', '''percls = collections.Counter()


# ---------------- the pool.''')
# classify what hides a kept address in the preview
sub('''# ---------------- scheme-only URIs''', '''print("\\nwhat hides, in the preview, a git address the email rule keeps (accepted name, outside a part):")
why = collections.Counter()
wex = {}
for (c, u, name, tail, kind), text, row in zip(ALL, TEXTS, ROWS):
    if not tail.startswith("://"):
        continue
    clean = FMT.sub("", text)
    b = clean.encode()
    at = len(FMT.sub("", c + u).encode())
    if any(x <= at < y for x, y in parts(b)):
        continue
    ad = read_address(b, at)
    nm = FMT.sub("", name)
    if ad is None or b[ad[0]:at] != b"git" or not accept(nm) or ":" in nm or "/" in nm or not b[at + 1:].startswith((nm + tail).encode()):
        continue
    if any(x <= at < y for x, y in row[1]) or b[ad[0]:ad[1]].decode() in row[0]:
        continue
    # the URL rule's signature: from a `://` to the LAST `@` of the token, with a `:` in between
    ps = [m.end() for m in re.finditer("://", clean[:len(b[:at].decode())])]
    url = False
    if ps:
        seg = clean[ps[0]:len(b[:at].decode())]
        url = ":" in seg and not re.search("[ \\t\\n\\x0c\\r\\"'<>`]|[^\\x00-\\x7f]", seg) and "[REDACTED]@" in row[2]
    k = "URL rule (user-info up to this @)" if url else "other"
    why[k] += 1
    wex.setdefault(k, []).append((text, row[2]))
for k, v in why.items():
    print(f"  {k}: {v}")
    for t, r in sorted(wex[k], key=lambda x: len(x[0]))[:6]:
        print(f"      {t!r} -> redact {r!r}")
print("\\nper written user, outside a part (sentence, user class, what the email rule did):")
for k in sorted(percls):
    print(f"  {k}: {percls[k]}")

# ---------------- scheme-only URIs''')
open(p, "w").write(s)
