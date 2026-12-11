#!/usr/bin/env python3
"""selector_check.py: every test selector a kit hands a seat, matched against the real test names at BASE (design B3059 K4; B3066).

A BARE CALL (no arguments) prints this usage and exits 2. It never writes anything.
  python3 -I selector_check.py <kit.md> --repo <git dir> --base <sha> [--frame <repo path>]... [--new-name <title>]... [--names]

WHY: stamp checklist item 4 and DRAFTER_RULES 2026-11-19 ("a test selector is checked against the NAMES it must
match"; "a filter that matches nothing returns rc 0"). Kit B1687 handed jest `-t 'MASK-\\|C-BODY-HOURS'`: grep syntax.
In a JavaScript regex `\\|` is a literal `|`, so the selector matched no test and jest ran nothing, green.

WHAT IT READS FROM THE KIT (each kit line; a selector holding a `<placeholder>` or `____` is TEMPLATE, skipped and printed)
  jest   `-t '<re>'`, `-t "<re>"`, `--testNamePattern[= ]'<re>'`; a `-t` on a line naming docker or tmux is another tool's
         flag (OTHER-TOOL, printed). The regex is compiled as Python; a construct whose meaning differs from JavaScript
         (`(?P`, inline flags `(?i)`, `\\A`, `\\Z`, possessive `*+`) or that does not compile is UNPARSED.
  vstest `--filter '<expr>'` / `--filter "<expr>"`: `|`, `&`, `!`, parentheses, `Prop=V`, `Prop!=V`, `Prop~V`, `Prop!~V`,
         a bare value = `FullyQualifiedName~value`. Props: FullyQualifiedName, DisplayName (= the full name). Any other
         property is UNPARSED.
  mtp    `--filter-class X`, `--filter-method X`, `--filter-namespace X` (`*` wildcard, whole-name match).
         `--filter-not-*` excludes and cannot be zero-checked: SKIP, printed.
NAMES AT BASE (git ls-tree + cat-file in --repo; read verbs only)
  jest   test files (`*.test.*`, `*.spec.*`, `__tests__/`): describe/test/it titles with their describe nesting, joined
         by one space (jest's full name). A template-literal or `.each` title with `${}`/`%`/`$` is DYNAMIC: not
         evaluated, counted and printed.
  C#     `.cs` files under a path segment holding `test`: `[Fact]`/`[Theory]` (and Skippable*) methods, full name
         `Namespace.Class.Method` (`Outer+Inner` for nested classes, the VSTest form).
  frame  a jest selector is matched against the test files its own kit line names (backticked or bare path tokens,
         kit aliases resolved by kitparse) when the line names any, else against every test file; `--frame` overrides.
  NEW    titles the kit itself writes as `test('...'` / `it(` / `describe(` (a test the build adds) and `--new-name`;
         for C#, a test `.cs` file a kit alias names that is absent at BASE: class `Namespace.Stem` when the alias's
         own line states `namespace` `X` (else `?.Stem`, which a class filter cannot match: ZERO, never guessed).
MATCHING is CASE-SENSITIVE for the verdict (the stricter reading: never a false PASS); a case-insensitive count is
printed beside it as INFO.
VERDICTS per selector: MATCH (>= 1 name at BASE or NEW), ZERO (0: FAIL; the frame's DYNAMIC titles are printed and are
the checker's to read), UNPARSED (the checker judges it: NOT-RUN), TEMPLATE / OTHER-TOOL / SKIP (printed, not counted).
RESULT: rc 1 FAIL on any ZERO; else rc 3 NOT-RUN on any UNPARSED, on no checkable selector while the kit holds selector
words, or on a control that does not fire; else rc 0 PASS (a kit with no selector word at all passes with 0, its
control printed). rc 2 usage. Also read: the flag in its own backticks with backticked dotted names on the same line
("Selectors (MTP, `--filter-class`): classes `Ns.{A,B}`", brace lists expanded).
CONTROLS (each run): the frame holds >= 1 parsed name; the first name, escaped, matches >= 1 (FIRED); an absent token
matches 0 (FIRED). Arms: tests/selector_check_arms.sh.
"""
import argparse, fnmatch, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import kitparse as kp  # noqa: E402

NAME = "selector_check"
JEST_SEL = re.compile(r"(?:(?<![\w-])-t|--testNamePattern)(?:\s+|=)(['\"])(.*?)\1")
VST_SEL = re.compile(r"--filter\s+(['\"])(.*?)\1")
MTP_SEL = re.compile(r"--filter-(not-)?(class|method|namespace)\s+(['\"]?)([^\s'\"`|]+)\3")
JS_TEST = re.compile(r"\.(?:test|spec)\.[cm]?[jt]sx?$|(?:^|/)__tests__/.*\.[cm]?[jt]sx?$")
JS_BAD = re.compile(r"\(\?P|\(\?[aiLmsux-]+[):]|\\[AZ]|[*+?}]\+")
SEL_WORDS = re.compile(r"(?<![\w-])-t\s+['\"]|--testNamePattern|--filter|\bselectors?\b", re.I)
KIT_TITLE = re.compile(r"(?<![\w.$])(?:describe|test|it)(?:\.\w+)*\s*\(\s*(['\"`])((?:\\.|(?!\1).)*)\1")


def blank(src, cs=False):
    """(code with strings/comments/regex literals blanked to spaces, [(start, value, dynamic)] string literals)."""
    out, lits, i, n = list(src), [], 0, len(src)
    prev = ""  # last significant code char (JS regex-literal detection)

    def wipe(a, b):
        for k in range(a, min(b, n)):
            if out[k] != "\n":
                out[k] = " "
    while i < n:
        c = src[i]
        if src.startswith("//", i):
            j = src.find("\n", i)
            j = n if j < 0 else j
            wipe(i, j); i = j; continue
        if src.startswith("/*", i):
            j = src.find("*/", i + 2)
            j = n if j < 0 else j + 2
            wipe(i, j); i = j; continue
        if cs and src.startswith('"""', i):
            j = src.find('"""', i + 3)
            j = n if j < 0 else j + 3
            lits.append((i, src[i + 3:j - 3], True)); wipe(i, j); i = j; prev = '"'; continue
        if cs and (src.startswith('@"', i) or src.startswith('$@"', i) or src.startswith('@$"', i)):
            j = src.find('"', i) + 1
            while j < n:
                if src[j] == '"' and j + 1 < n and src[j + 1] == '"':
                    j += 2; continue
                if src[j] == '"':
                    break
                j += 1
            lits.append((i, src[i:j], True)); wipe(i, j + 1); i = j + 1; prev = '"'; continue
        if c in "'\"" or (c == "`" and not cs):
            j, val, dyn, depth = i + 1, [], False, 0
            while j < n:
                d = src[j]
                if d == "\\" and j + 1 < n:
                    val.append(src[j + 1]); j += 2; continue
                if c == "`" and src.startswith("${", j):
                    dyn, k, depth = True, j + 2, 1
                    while k < n and depth:
                        depth += {"{": 1, "}": -1}.get(src[k], 0); k += 1
                    val.append("${}"); j = k; continue
                if d == c or (d == "\n" and c != "`"):
                    break
                val.append(d); j += 1
            if cs and c == '"' and i > 0 and src[i - 1] == "$":
                dyn = True
            lits.append((i, "".join(val), dyn)); wipe(i + 1, j); i = j + 1; prev = c; continue
        if not cs and c == "/" and (prev == "" or prev in "(,=:[!&|?{};+-*%<>~^" or
                                    re.search(r"\breturn\s*$", src[max(0, i - 8):i])):
            j, cls = i + 1, False
            while j < n and src[j] != "\n":
                if src[j] == "\\":
                    j += 2; continue
                if src[j] == "[":
                    cls = True
                elif src[j] == "]":
                    cls = False
                elif src[j] == "/" and not cls:
                    break
                j += 1
            wipe(i + 1, j); i = j + 1; prev = "/"; continue
        if not c.isspace():
            prev = c
        i += 1
    return "".join(out), lits


def brace_scopes(code):
    """{open pos: close pos} over blanked code; None when unbalanced (the file is then UNPARSED)."""
    st, sc = [], {}
    for i, c in enumerate(code):
        if c == "{":
            st.append(i)
        elif c == "}":
            if not st:
                return None
            sc[st.pop()] = i
    return None if st else sc


def lit_at(lits, pos):
    for s, v, d in lits:
        if s == pos:
            return v, d
    return None


def paren_close(code, i):
    depth = 0
    for k in range(i, len(code)):
        depth += {"(": 1, ")": -1}.get(code[k], 0)
        if depth == 0:
            return k
    return -1


def jest_names(path, src):
    code, lits = blank(src)
    sc = brace_scopes(code)
    if sc is None:
        return None
    opens = sorted(sc)
    descs, tests = [], []
    for m in re.finditer(r"(?<![\w.$])(describe|test|it)((?:\.\w+)*)\s*\(", code):
        kind, mods, p = m.group(1), m.group(2), m.end() - 1
        if ".each" in mods:
            q = paren_close(code, p)
            mm = re.match(r"\s*\(", code[q + 1:]) if q >= 0 else None
            if not mm:
                continue
            p = q + 1 + mm.end() - 1
        k = p + 1
        while k < len(code) and code[k].isspace():
            k += 1
        got = lit_at(lits, k)
        if not got:
            continue
        title, dyn = got
        dyn = dyn or (".each" in mods and re.search(r"[%$]", title) is not None)
        if kind == "describe":
            o = next((x for x in opens if x > k), None)
            if o is not None:
                descs.append((o, sc[o], title, dyn))
        else:
            tests.append((m.start(), title, dyn))
    out = []
    for pos, title, dyn in tests:
        anc = [d for d in sorted(descs) if d[0] < pos < d[1]]
        full = " ".join([d[2] for d in anc] + [title])
        out.append((full, dyn or any(d[3] for d in anc)))
    return out


def cs_names(path, src):
    code, _ = blank(src, cs=True)
    sc = brace_scopes(code)
    if sc is None:
        return None
    opens = sorted(sc)
    ns_file = re.search(r"^\s*namespace\s+([\w.]+)\s*;", code, re.M)
    nss = []
    for m in re.finditer(r"\bnamespace\s+([\w.]+)\s*\{", code):
        o = code.index("{", m.start())
        nss.append((o, sc[o], m.group(1)))
    classes = []
    for m in re.finditer(r"\b(?:class|record)\s+([A-Za-z_]\w*)", code):
        o = next((x for x in opens if x > m.end()), None)
        semi = code.find(";", m.end())
        if o is not None and not (0 <= semi < o):
            classes.append((o, sc[o], m.group(1)))
    out = []
    for m in re.finditer(r"\[\s*(?:Xunit\.)?(?:Fact|Theory|SkippableFact|SkippableTheory)\b", code):
        k = m.start()
        while True:  # skip consecutive attribute groups
            depth = 0
            for j in range(k, len(code)):
                depth += {"[": 1, "]": -1}.get(code[j], 0)
                if depth == 0:
                    break
            k = j + 1
            nx = re.match(r"\s*\[", code[k:])
            if not nx:
                break
            k += nx.end() - 1
        mm = re.search(r"([A-Za-z_]\w*)\s*(?:<[^<>()]*>)?\s*\(", code[k:])
        if not mm:
            continue
        meth = mm.group(1)
        cls = [c for c in sorted(classes) if c[0] < m.start() < c[1]]
        if not cls:
            continue
        ns = [x for x in sorted(nss) if x[0] < m.start() < x[1]]
        nsname = ".".join(x[2] for x in ns) or (ns_file.group(1) if ns_file else "")
        cname = "+".join(c[2] for c in cls)
        out.append(((nsname + "." if nsname else "") + cname + "." + meth, False))
    return out


def py_from_js(rx):
    if JS_BAD.search(rx):
        return None, "a construct that differs from JavaScript"
    try:
        return re.compile(re.sub(r"\(\?<(?=[A-Za-z_])", "(?P<", rx)), ""
    except re.error as e:
        return None, f"does not compile: {e}"


def vst_parse(expr, fold=False):
    """VSTest filter -> predicate(fqn) or raises ValueError. fold: compare ignoring case (the INFO count)."""
    toks, i = [], 0
    while i < len(expr):
        c = expr[i]
        if c.isspace():
            i += 1
        elif c in "|&()":
            toks.append(c); i += 1
        elif c == "!" and i + 1 < len(expr) and expr[i + 1] == "(":
            toks.append("!"); i += 1
        else:
            j, buf = i, []
            while j < len(expr) and expr[j] not in "|&)":
                if expr[j] == "\\" and j + 1 < len(expr):
                    buf.append(expr[j + 1]); j += 2; continue
                if expr[j] == "(" and not buf:
                    break
                buf.append(expr[j]); j += 1
            toks.append(("C", "".join(buf).strip())); i = j
    pos = [0]

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def cond(t):
        m = re.match(r"^(\w+)\s*(!=|!~|=|~)\s*(.*)$", t)
        prop, op, val = (m.group(1), m.group(2), m.group(3)) if m else ("FullyQualifiedName", "~", t)
        if prop not in ("FullyQualifiedName", "DisplayName"):
            raise ValueError(f"property {prop} is not one this tool reads")
        if fold:
            val = val.lower()
        f = {"=": lambda n: n == val, "!=": lambda n: n != val,
             "~": lambda n: val in n, "!~": lambda n: val not in n}[op]
        return (lambda n: f(n.lower())) if fold else f

    def factor():
        t = peek()
        if t == "!":
            pos[0] += 1
            g = factor()
            return lambda n: not g(n)
        if t == "(":
            pos[0] += 1
            g = orx()
            if peek() != ")":
                raise ValueError("unbalanced parentheses")
            pos[0] += 1
            return g
        if isinstance(t, tuple):
            pos[0] += 1
            return cond(t[1])
        raise ValueError(f"unexpected token {t!r}")

    def andx():
        fs = [factor()]
        while peek() == "&":
            pos[0] += 1; fs.append(factor())
        return lambda n: all(f(n) for f in fs)

    def orx():
        fs = [andx()]
        while peek() == "|":
            pos[0] += 1; fs.append(andx())
        return lambda n: any(f(n) for f in fs)
    g = orx()
    if peek() is not None:
        raise ValueError(f"trailing token {peek()!r}")
    return g


def mtp_pred(kind, val):
    def m(s):
        return fnmatch.fnmatchcase(s, val)
    if kind == "class":
        return lambda n: m(n.rsplit(".", 1)[0])
    if kind == "method":
        return lambda n: m(n)
    return lambda n: m(n.rsplit(".", 2)[0]) or n.rsplit(".", 2)[0].startswith(val.rstrip("*") + ".")


def main():
    if len(sys.argv) == 1:
        print(__doc__.split("WHY:")[0].strip(), file=sys.stderr)
        return 2
    ap = argparse.ArgumentParser()
    ap.add_argument("kit")
    ap.add_argument("--repo", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--frame", action="append", default=[])
    ap.add_argument("--new-name", action="append", default=[])
    ap.add_argument("--names", action="store_true")
    a = ap.parse_args()
    print(kp.lib_line())
    kit = kp.read(a.kit)
    print(f"KIT {a.kit} sha256 {kp.sha256_file(a.kit)}")
    rc, _, err = kp.git(a.repo, "rev-parse", "--verify", "-q", f"{a.base}^{{commit}}")
    if rc != 0:
        print(f"NOT-RUN: git cannot read {a.base} in {a.repo}: {err.strip() or 'not a commit'}", file=sys.stderr)
        return kp.result(NAME, "NOT-RUN")
    al = kp.aliases(kit)

    # 1. selectors from the kit
    sels = []  # [kind, literal, sub, lines, frame tokens]
    for ln, line in enumerate(kit.split("\n"), 1):
        found = []
        for m in JEST_SEL.finditer(line):
            k = "OTHER-TOOL" if re.search(r"\b(docker|tmux)\b", line, re.I) else "jest"
            found.append((k, m.group(2), ""))
        for m in VST_SEL.finditer(line):
            found.append(("vstest", m.group(2), ""))
        for m in MTP_SEL.finditer(line):
            found.append(("SKIP" if m.group(1) else "mtp", m.group(4), m.group(2)))
        # the flag in its own backticks, the names as other backticked dotted tokens on the line (brace lists expanded):
        # "Selectors (MTP, `--filter-class`): classes `Ns.{A,B}`" (kit B3050A line 213)
        fm = re.search(r"`--filter-(class|method|namespace)`", line)
        if fm:
            for t in kp.BACKTICK.findall(line):
                if re.fullmatch(r"[\w.{},*+]+", t) and "." in t and not t.startswith("--"):
                    for x in kp.expand_braces(t):
                        found.append(("mtp", x, fm.group(1)))
        if not found:
            continue
        toks = [t for t in kp.BACKTICK.findall(line)] + re.findall(r"[\w./-]+\.(?:test|spec)\.[cm]?[jt]sx?", line)
        for k, lit, sub in found:
            if re.search(r"<[^<>]+>|____", lit) and k not in ("OTHER-TOOL", "SKIP"):
                k = "TEMPLATE"
            for s in sels:
                if s[0] == k and s[1] == lit and s[2] == sub:
                    s[3].append(ln); s[4].extend(toks); break
            else:
                sels.append([k, lit, sub, [ln], list(toks)])
    print(f"selectors in the kit: {len(sels)} distinct")

    # 2. names at BASE
    try:
        files = kp.tree_files(a.repo, a.base, [])
    except RuntimeError as e:
        print(f"NOT-RUN: {e}", file=sys.stderr)
        return kp.result(NAME, "NOT-RUN")
    js_files = [f for f in files if JS_TEST.search(f) and "node_modules/" not in f]
    cs_files = [f for f in files if f.endswith(".cs") and re.search(r"(^|/)[^/]*test[^/]*/", f, re.I)
                and not re.search(r"/(bin|obj)/", f)]
    need_js = any(s[0] == "jest" for s in sels)
    need_cs = any(s[0] in ("vstest", "mtp") for s in sels)
    names = {}  # file -> [(full, dynamic)] or None (unparsed)
    data = kp.blobs(a.repo, a.base, (js_files if need_js else []) + (cs_files if need_cs else []))
    for f, b in data.items():
        t = kp.text_of(b)
        names[f] = None if t is None else (jest_names(f, t) if f in js_files else cs_names(f, t))
    bad = [f for f, v in names.items() if v is None]
    print(f"BASE {a.base[:12]}: jest test files {len(js_files) if need_js else 0}, C# test files "
          f"{len(cs_files) if need_cs else 0}, parsed names {sum(len(v) for v in names.values() if v)}, "
          f"unparsed files {len(bad)}" + (f" ({', '.join(bad[:5])})" if bad else ""))
    new = list(a.new_name) + [m.group(2) for m in KIT_TITLE.finditer(kit) if "${" not in m.group(2)]
    print(f"NEW names (written in the kit as test/describe titles, plus --new-name): {len(new)}")
    # a C# test file the kit names by alias and that is absent at BASE is one the seat writes: its class is NEW,
    # named Namespace.Stem only when the alias's own kit line states `namespace` `X` (never guessed)
    new_cs, fset = [], set(files)
    for line in kit.split("\n"):
        for m in kp.ALIAS_DEF.finditer(line):
            for pth in (kp.resolve(m.group(2), al) or [m.group(2)]):
                if pth.endswith(".cs") and re.search(r"test", pth, re.I) and pth not in fset:
                    seg = line[m.end():m.end() + 200]
                    ns = re.match(r"[^`]*?\(namespace\s+`([\w.]+)`", seg)
                    stem = os.path.basename(pth)[:-3]
                    nm = (ns.group(1) + "." if ns else "?.") + stem + ".<NEW>"
                    if nm not in new_cs:
                        new_cs.append(nm)
                        print(f"NEW C# class (alias {m.group(1)} -> {pth}, absent at BASE): {nm}")
    if a.names:
        for f in sorted(names):
            for nm, d in (names[f] or []):
                print(f"NAME {f} {'DYNAMIC ' if d else ''}{nm}")

    # 3. controls
    pool = [(f, nm) for f, v in names.items() if v for nm, d in v if not d]
    if (need_js or need_cs) and not pool:
        print("NOT-RUN: CONTROL the frame holds no parsed test name")
        return kp.result(NAME, "NOT-RUN")
    if pool:
        f0, n0 = pool[0]
        hit = sum(1 for _, nm in pool if re.search(re.escape(n0), nm))
        miss = sum(1 for _, nm in pool if "zzz-absent-b3066-7f3c" in nm)
        print(f"CONTROL first name '{n0[:70]}' ({f0}) escaped -> {hit} match(es) ({'FIRED' if hit else 'DID NOT FIRE'});"
              f" absent token -> {miss} ({'FIRED' if miss == 0 else 'DID NOT FIRE'})")
        if not hit or miss:
            return kp.result(NAME, "NOT-RUN")

    # 4. evaluate
    rows, zero, unp, checked = [], 0, 0, 0
    for k, lit, sub, lines, toks in sels:
        lns = ",".join(str(x) for x in lines[:6]) + ("..." if len(lines) > 6 else "")
        if k in ("TEMPLATE", "OTHER-TOOL", "SKIP"):
            rows.append((lns, k, lit, "-", "-", "-", k, ""))
            continue
        checked += 1
        if k == "jest":
            fr = a.frame or sorted({p for t in toks for p in kp.resolve(t, al) if p in js_files} |
                                   {t for t in toks if t in js_files})
            frame = fr or js_files
            frl = (", ".join(fr) if fr else f"all {len(js_files)} test files")
            rx, why = py_from_js(lit)
            if rx is None:
                unp += 1
                rows.append((lns, k, lit, frl, "-", "-", "UNPARSED", why)); continue
            pred = rx.search
            ci = re.compile(rx.pattern, re.I).search
        else:
            frame = a.frame or cs_files
            frl = ", ".join(a.frame) if a.frame else f"all {len(cs_files)} C# test files"
            try:
                pred = vst_parse(lit) if k == "vstest" else mtp_pred(sub, lit)
            except ValueError as e:
                unp += 1
                rows.append((lns, k, lit, frl, "-", "-", "UNPARSED", str(e))); continue
            ci = (vst_parse(lit, fold=True) if k == "vstest" else
                  (lambda n, _p=mtp_pred(sub, lit.lower()): _p(n.lower())))
        fnames = [(f, nm, d) for f in frame for nm, d in (names.get(f) or [])]
        st = [nm for f, nm, d in fnames if not d and pred(nm)]
        sti = sum(1 for f, nm, d in fnames if not d and ci(nm))
        nw = [nm for nm in new if pred(nm)] if k == "jest" else [nm for nm in a.new_name + new_cs if pred(nm)]
        dyn = [nm for f, nm, d in fnames if d]
        unparsed_in = [f for f in frame if names.get(f) is None]
        if st or nw:
            v, note = "MATCH", (st or nw)[0][:90]
        else:
            zero += 1
            v = "ZERO"
            note = (f"case-insensitive {sti}; " if sti else "") + (f"{len(dyn)} DYNAMIC title(s) in frame not "
                    f"evaluated, e.g. '{dyn[0][:60]}'; " if dyn else "") + \
                   (f"{len(unparsed_in)} unparsed file(s) in frame; " if unparsed_in else "")
            if k == "jest" and "\\|" in lit:
                note += "`\\|` is a literal `|` in a JavaScript regex (grep syntax)"
        rows.append((lns, k, lit, frl, str(len(st)), str(len(nw)), v, note))
    print("\n| kit line(s) | kind | selector | frame | BASE matches | NEW | verdict | first match / note |")
    print("|---|---|---|---|---|---|---|---|")
    for r in rows:
        print("| " + " | ".join(x.replace("|", "\\|") if i == 2 else x for i, x in enumerate(r)) + " |")
    print(f"\nselectors: {checked} checked, ZERO {zero}, UNPARSED {unp}, not counted {len(rows) - checked}")
    if zero:
        return kp.result(NAME, "FAIL")
    if not checked and not unp and not SEL_WORDS.search(kit) and SEL_WORDS.search("planted --filter x"):
        print("no selector words in the kit (`-t '`, `--testNamePattern`, `--filter`, `selector`): nothing to check "
              "(CONTROL the word pattern matched planted '--filter x': FIRED)")
        return kp.result(NAME, "PASS")
    if unp or not checked:
        if not checked:
            print("NOT-RUN: no checkable selector in the kit, yet it holds selector words (the checker reads them)")
        return kp.result(NAME, "NOT-RUN")
    return kp.result(NAME, "PASS")


if __name__ == "__main__":
    sys.exit(main())
