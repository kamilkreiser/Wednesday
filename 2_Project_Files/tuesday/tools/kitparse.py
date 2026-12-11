#!/usr/bin/env python3
"""kitparse.py: the shared kit reader for the B3059 check scripts (B3062, 2026-12-11). A library, not a check.

A bare call (`python3 -I kitparse.py <kit>`) prints what it parses from the kit (aliases, E rows, owned paths,
blob pairs, fenced block names) and exits 0; it writes nothing. The check scripts import it from their own
directory and print its sha256 (`LIB kitparse.py sha256 <16 hex>`) so a receipt pins the parser it used.

What it reads (each the shape the OXPd/NexusAI kits of 2026-12 write; anything else is NOT parsed and the
calling script says so, never guesses):
  aliases      `ALIAS` = `value`  (plain `LP`, prefix `S/` ending in /, placeholder `<project>`)
  E rows       the fenced block ```E-TABLE: header lines `E14 SPT 16 R` / `E20 SPT 150-155 D` / `E01 LP 4 A`
  fenced       any ```NAME block (CENSUS-PATTERNS, FROZEN-RULES, E-TABLE ...)
  sections     `## TITLE` to the next `## `
  owned paths  the backticked tokens on the line(s) holding `OWNED PATHS` that resolve to repo paths
  blob pairs   `ALIAS` <7-40 hex> inside a REFUSE AT ONCE section
Exit codes of the shared helpers' callers: 0 PASS, 1 FAIL, 2 usage, 3 could not run (NOT-RUN).
"""
import fnmatch, hashlib, os, re, subprocess, sys

ALIAS_DEF = re.compile(r"`(<[\w-]+>|[A-Za-z][\w.]*/?)`\s*=\s*`([^`]+)`")
EROW = re.compile(r"^(E\d+\w*)\s+(\S+)\s+(\d+)(?:-(\d+))?\s+([RAD])\s*$")
BLOB_PAIR = re.compile(r"`([^`\s]+)`\s+([0-9a-f]{7,40})\b")
BACKTICK = re.compile(r"`([^`\n]+)`")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def lib_line():
    return f"LIB kitparse.py sha256 {sha256_file(os.path.realpath(__file__))[:16]}"


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def aliases(text):
    out = {}
    for m in ALIAS_DEF.finditer(text):
        out.setdefault(m.group(1), m.group(2).strip())
    return out


def expand_braces(tok):
    m = re.search(r"\{([^{}]*)\}", tok)
    if not m:
        return [tok]
    res = []
    for part in m.group(1).split(","):
        res.extend(expand_braces(tok[:m.start()] + part.strip() + tok[m.end():]))
    return res


def resolve(tok, al, _depth=0):
    """A kit token to the repo path(s) it names; [] when it names none. Never guesses a suffix."""
    tok = tok.strip().rstrip(".,;:")
    if _depth > 5 or not tok:
        return []
    tok = re.sub(r":\d+(?:-\d+)?$", "", tok)
    out = []
    for t in expand_braces(tok):
        if t in al and not t.endswith("/"):
            out.extend(resolve(al[t], al, _depth + 1) or [al[t]])
            continue
        done = False
        for k, v in sorted(al.items(), key=lambda kv: -len(kv[0])):
            if k.endswith("/") and t.startswith(k):
                out.extend(resolve(v + t[len(k):], al, _depth + 1) or [v + t[len(k):]])
                done = True
                break
            if k.startswith("<") and t.startswith(k + "/"):
                # <clone>/src/x.cs or <repo>/src/x.cs names a repo path; any other placeholder (<lane>, <project>,
                # <briefs>, <src>) is a local folder, never a repo path
                if k in ("<clone>", "<repo>"):
                    out.append(t[len(k) + 1:])
                done = True
                break
        if not done and "/" in t and not t.startswith("/") and " " not in t:
            out.append(t)
    return out


def fenced(text, name):
    """Lines of every ```NAME block (NAME may carry nothing else on its fence line)."""
    blocks, cur = [], None
    for line in text.split("\n"):
        s = line.strip()
        if cur is None and s == "```" + name:
            cur = []
        elif cur is not None and s.startswith("```"):
            blocks.append(cur)
            cur = None
        elif cur is not None:
            cur.append(line)
    return blocks


def all_fenced(text):
    """(start line no, tag, lines) for every fenced block."""
    out, cur, tag, start = [], None, None, 0
    for i, line in enumerate(text.split("\n"), 1):
        s = line.strip()
        if cur is None and s.startswith("```"):
            cur, tag, start = [], s[3:].strip(), i + 1
        elif cur is not None and s.startswith("```"):
            out.append((start, tag, cur))
            cur = None
        elif cur is not None:
            cur.append(line)
    return out


def etable(text):
    rows = []
    for block in fenced(text, "E-TABLE"):
        for line in block:
            m = EROW.match(line)
            if m:
                a = int(m.group(3))
                rows.append({"id": m.group(1), "alias": m.group(2), "a": a,
                             "b": int(m.group(4)) if m.group(4) else a, "kind": m.group(5)})
    return rows


def sections(text, title_re):
    out, cur = [], None
    rx = re.compile(title_re, re.I)
    for line in text.split("\n"):
        if line.startswith("## "):
            if cur is not None:
                out.append(cur)
            cur = [line] if rx.search(line) else None
        elif cur is not None:
            cur.append(line)
    if cur is not None:
        out.append(cur)
    return out


def owned_paths(text, al):
    """The DEFINITION of the owned list only: a line that STARTS with OWNED PATHS (bold, `- `, or `OWNED PATHS:`),
    or the body of a `## ... OWNED PATHS` section. A line that only mentions the list (a step that checks it,
    a planted control) is not the definition."""
    paths, tokens = [], []
    lines = [l for l in text.split("\n") if re.match(r"^\s*(?:-\s*)?(?:\*\*)?(?:THE )?OWNED PATHS", l)]
    for sec in sections(text, r"^## .*OWNED PATHS"):
        lines.extend(sec[1:])
    for line in lines:
        for m in BACKTICK.finditer(line):
            t = m.group(1)
            r = resolve(t, al)
            if r and all(re.search(r"\.\w+$", p) for p in r):
                tokens.append(t)
                for p in r:
                    if p not in paths:
                        paths.append(p)
    return paths, tokens


def blob_pairs(text, al):
    out = []
    for sec in sections(text, r"REFUSE AT ONCE"):
        for m in BLOB_PAIR.finditer("\n".join(sec)):
            tok, hexp = m.group(1), m.group(2)
            out.append({"token": tok, "prefix": hexp, "paths": resolve(tok, al)})
    return out


def glob_match(path, pattern):
    """`**` spans directories, `*` stays inside one."""
    rx = ""
    i = 0
    while i < len(pattern):
        c = pattern[i]
        if pattern.startswith("**", i):
            rx += ".*"
            i += 2
            if i < len(pattern) and pattern[i] == "/":
                i += 1
            continue
        rx += "[^/]*" if c == "*" else ("[^/]" if c == "?" else re.escape(c))
        i += 1
    return re.fullmatch(rx, path) is not None


def git(repo, *args, inp=None):
    """A read verb in a scratch clone. Returns (rc, stdout bytes, stderr text); stderr is never discarded."""
    r = subprocess.run(["git", "-C", repo, "--no-optional-locks"] + list(args), input=inp,
                       capture_output=True)
    return r.returncode, r.stdout, r.stderr.decode("utf-8", "replace")


def tree_files(repo, ref, frames):
    rc, out, err = git(repo, "ls-tree", "-r", "--name-only", ref, "--", *(frames or ["."]))
    if rc != 0:
        raise RuntimeError(f"git ls-tree {ref} failed rc {rc}: {err.strip()}")
    return [p for p in out.decode("utf-8", "replace").split("\n") if p]


def blobs(repo, ref, paths):
    """{path: bytes} via one `git cat-file --batch` (read only)."""
    if not paths:
        return {}
    inp = "".join(f"{ref}:{p}\n" for p in paths).encode()
    rc, out, err = git(repo, "cat-file", "--batch", inp=inp)
    if rc != 0:
        raise RuntimeError(f"git cat-file --batch failed rc {rc}: {err.strip()}")
    res, pos = {}, 0
    for p in paths:
        nl = out.index(b"\n", pos)
        head = out[pos:nl].decode()
        pos = nl + 1
        if head.endswith(" missing"):
            res[p] = None
            continue
        size = int(head.split()[2])
        res[p] = out[pos:pos + size]
        pos += size + 1
    return res


def disk_files(tree, frames):
    out = []
    for fr in (frames or ["."]):
        base = os.path.join(tree, fr)
        if os.path.isfile(base):
            out.append(os.path.relpath(base, tree))
            continue
        for d, dirs, files in os.walk(base):
            dirs[:] = [x for x in dirs if x not in (".git", "bin", "obj", "node_modules")]
            for f in files:
                out.append(os.path.relpath(os.path.join(d, f), tree))
    return sorted(set(out))


def text_of(data):
    if data is None or b"\0" in data[:8000]:
        return None
    return data.decode("utf-8", "replace")


def result(name, status):
    print(f"RESULT {name}: {status}")
    return {"PASS": 0, "FAIL": 1, "NOT-RUN": 3}[status]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: kitparse.py <kit.md>", file=sys.stderr)
        sys.exit(2)
    t = read(sys.argv[1])
    al = aliases(t)
    print(lib_line())
    print(f"aliases {len(al)}: " + ", ".join(f"{k}={v}" for k, v in al.items()))
    er = etable(t)
    print(f"E rows {len(er)}: " + " ".join(f"{r['id']}:{r['alias']}:{r['a']}-{r['b']}:{r['kind']}" for r in er))
    op, ot = owned_paths(t, al)
    print(f"owned paths {len(op)} (from tokens {ot})")
    for b in blob_pairs(t, al):
        print(f"blob {b['token']} {b['prefix']} -> {b['paths']}")
    print("fenced blocks: " + ", ".join(f"{tag or '(untagged)'}@{s}" for s, tag, _ in all_fenced(t)))
