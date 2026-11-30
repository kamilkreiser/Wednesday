"""P7 pointers: each quoted target counted in its scope (whitespace runs made one space), outside
the quoting line(s); the line(s) it is found on compared with the line the sentence means. Control:
the same quote with one byte changed is found 0 times.
usage: pointers.py <head tree> <CLARIFICATIONS.md>"""
import re, sys

head, clar = sys.argv[1:3]
F = {k: open(f"{head}/{v}", encoding="utf-8").read().split("\n") for k, v in {
    "M0": "docs/M0-OUTCOMES.md", "BL": "BACKLOG.md", "AU": "docs/AUDIT.md",
    "ae3": "crates/coagent-audit/tests/ae3_email.rs", "ae5": "crates/coagent-audit/tests/ae5_email.rs"}.items()}
F["CL"] = open(clar, encoding="utf-8").read().split("\n")


def section(f, start_prefix):
    L = F[f]
    hs = [i for i, l in enumerate(L, 1) if l.startswith(start_prefix)]
    assert len(hs) == 1, (start_prefix, hs)
    a = hs[0]
    b = next((i for i in range(a + 1, len(L) + 1) if L[i - 1].startswith("## ")), len(L) + 1)
    return range(a, b)


def entry(title):
    L = F["BL"]
    hs = [i for i, l in enumerate(L, 1) if l.startswith("- [") and title in l]
    assert len(hs) == 1, (title, hs)
    a = hs[0]
    b = next((i for i in range(a + 1, len(L) + 1) if not L[i - 1].startswith("  ")), len(L) + 1)
    return range(a, b)


def find(f, quote, lines=None, skip=()):
    """(count, [first line of each hit]) of quote in the given lines of file f."""
    L = F[f]
    lines = lines if lines is not None else range(1, len(L) + 1)
    text, where = "", []
    for i in lines:
        piece = "\x00" if i in skip else re.sub(r"\s+", " ", L[i - 1].strip(" "))
        if piece == "":
            piece = "\x00"
        if text:
            text += " "; where.append(i)
        text += piece; where.extend([i] * len(piece))
    q = re.sub(r"\s+", " ", quote)
    hits, k = [], text.find(q)
    while k >= 0:
        hits.append(where[k]); k = text.find(q, k + 1)
    return len(hits), hits


bad = ctl_bad = n = 0


def P(pid, s, what, f, quote, lines=None, skip=(), want=None):
    global bad, ctl_bad, n
    n += 1
    c, hits = find(f, quote, lines, skip)
    mid = len(quote) // 2
    ch = "q" if quote[mid] != "q" else "z"
    cc, _ = find(f, quote[:mid] + ch + quote[mid + 1:], lines, skip)
    ok = c == 1 and (want is None or hits == [want])
    bad += not ok; ctl_bad += cc != 0
    print(f"{pid} {s:5} {'OK ' if ok else 'BAD'} found {c} at {hits} (means {want}); control {cc} | {what}: {quote!r}")


sA = section("M0", "## 2026-11-26 — Email addresses blanked")
sB = section("M0", "## 2026-11-26 — Email addresses in links")
s27 = section("M0", "## 2026-11-27")
sG = section("M0", "## 2026-11-29 — GATE-BIND")
s30 = section("M0", "## 2026-11-30")
E = entry("Email addresses the new rule does not catch")
print("--- the drafter's 17")
P("P01", "S-7", "section name", "M0", "## 2026-11-26 — Email addresses blanked in the audit log's previews", want=sA[0])
P("P02", "S-7", "phrase in that section", "M0", "an scp or ssh target keeps its user name", sA, want=326)
P("P03", "S-7", "section name", "M0", "## 2026-11-26 — Email addresses in links, before a colon, and glued to other text", want=sB[0])
P("P04", "S-7", "phrase in that section", "M0", "an scp target with a path is not masked", sB, want=339)
P("P05", "S-7", "phrase in that section", "M0", "what remains is an address glued to a following link", sB, want=342)
P("P06", "S-7", "phrase in the 2026-11-27 section", "M0", "80 glued to a following link", s27, want=362)
P("P07", "S-9", "section title (outside the quoting line)", "M0", "2026-11-29 — GATE-BIND: the read witness names its call", skip=(457,), want=411)
P("P08", "S-9", "line that begins", "M0", "Correction (2026-11-29, the coordinator's ruling): in the 2026-11-28 section", skip=(457,), want=409)
P("P09", "S-10", "'the line above' of :414 holds what it quotes, in :409", "M0", "the independent check's corpus", [409], want=409)
P("P10", "S-11", "quoted words in the 2026-11-30 section", "M0", "\"a remote whose user is exactly `git`\"" [1:-1], s30, skip=(458,), want=439)
P("P11", "S-12", "sentence that begins", "M0", "Now masked, the user and the machine together", s30, skip=(459,), want=433)
P("P12", "S-12", "BACKLOG entry title", "BL", "Email addresses the new rule does not catch", skip=(1866,), want=1852)
P("P13", "S-13", "the line above that says", "BL", "an scp target is masked unless its user is exactly `git`", range(E[0], 1864), want=1860)
P("P14", "S-14", "the 2026-11-30 line that names", "BL", "the two indented lines dated 2026-11-29 at the end of this file", skip=(1865,), want=1861)
P("P15", "S-14", "first words (quoted in :1861)", "BL", "the 2026-11-28 line above keeps", skip=(1861,), want=1920)
P("P16", "S-14", "first words (quoted in :1861)", "BL", "the 2026-11-28 line above says a dot", skip=(1861,), want=1922)
P("P17", "S-15", "the 2026-11-30 line that says", "BL", "an address glued to a following link (`a@b.examplehttps://x.example/p` gives `[REDACTED]://x.example/p`)", skip=(1866,), want=1859)
first17 = n
print("--- further pointers I count (dates as section names, tags, 'the same words', counts)")
for pid, pref, who in [("Q01", "## 2026-11-27", "'the 2026-11-27 section'"), ("Q02", "## 2026-11-30", "'the 2026-11-30 section' (:456, :458, :459)")]:
    h = [i for i, l in enumerate(F["M0"], 1) if l.startswith(pref)]
    n += 1; bad += len(h) != 1
    print(f"{pid} date  {'OK ' if len(h) == 1 else 'BAD'} headings {h} | {who}")
P("Q03", "S-9", "'that section' target: GATE-BIND paragraph", "M0", "GATE-BIND (2026-11-29, the coordinator's ruling): in gate mode", sG, want=412)
four = [i for i in sG if F["M0"][i - 1].startswith("Correction (2026-11-30")]
alln = [i for i, l in enumerate(F["M0"], 1) if l.startswith("Correction (2026-11-30") and i > sG[0]]
n += 1; bad += len(four) != 4
print(f"Q04 S-9  {'OK ' if len(four) == 4 else 'BAD'} 'the four ... that follow the section': between that heading and the next, {four}; all such lines after that heading {alln}")
f0 = F["M0"][four[0] - 1]
n += 1; ok = f0.count("the line above") == 1; bad += not ok
print(f"Q05 S-10 {'OK ' if ok else 'BAD'} first of them is :{four[0]}; 'the line above' in it {f0.count('the line above')} time(s)")
P("Q06", "S-12", "'an address glued to a following link' in the named sentence (:433-437)", "M0", "an address glued to a following link", range(433, 438), want=435)
c, h = find("BL", "an address glued to a following link", E, skip=(1866,))
c2, h2 = find("BL", "an address glued to a following link", E)
n += 1; bad += (c != 1 or h != [1859])
print(f"Q07 S-12 {'OK ' if h == [1859] else 'BAD'} 'the same words in the BACKLOG entry': outside :1866 {c} at {h}; with :1866 (which quotes :1859) {c2} at {h2}")
between = [i for i in range(1921, 1922)]
ok = F["BL"][1920].startswith("  - 2026-11-30 (correction") and F["BL"][1922].startswith("- [x] ") and 1922 - 1920 == 2
n += 1; bad += not ok
print(f"Q08 S-14 {'OK ' if ok else 'BAD'} 'one correction line sits between them' (:1921) and 'other entries follow' (:1923); file has {len(F['BL'])-1} lines")
P("Q09", "S-15", "docs/AUDIT.md short form (paragraph)", "AU", "one glued to a following link (`a@b.examplehttps://x.example/p` gives `[REDACTED]://x.example/p`) are masked", want=730)
P("Q10", "S-15", "docs/AUDIT.md short form (table row)", "AU", "and glued to a following link are masked", want=927)
P("Q11", "S-15", "ae5 doc comment short form", "ae5", "and an address glued to a following link.", want=86)
P("Q12", "S-3", "tag AE3-2d", "ae3", "\"AE3-2d\"", want=360)
P("Q13", "S-3", "tag AE3-2o", "ae3", "\"AE3-2o\"", want=367)
P("Q14", "C-29", "the ruling named", "CL", "## C-29 ", want=258)
print(f"pointers counted: {n} ({first17} of the drafter's list); not once / wrong line: {bad}; controls that did not report 0: {ctl_bad}")
