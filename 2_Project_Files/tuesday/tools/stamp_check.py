#!/usr/bin/env python3
"""stamp_check.py — refuse a kit stamp until every literal the kit tells a seat to MATCH has a measurement.

WHY (ledger _ledger_laptop_datasec.md, 2026-11-12, w=3 REGRESSION of the stamped-text-not-measured family):
in one evening three seats halted on assertions Tuesday stamped without running them: B1544's "the name
appears once" (it was on 2 lines), B1545's step order (a cell needing files a later step makes) and B1545's
quoted `--check` line ("N runtime rows = N committed"; the tool prints "runtime rows N; committed rows N").
Reading a kit checks its sense; only an instrument checks its literals. Rules in memory lost three times.

WHAT IT DOES
  stamp_check.py <kit.md>            list every CLAIM (id, line, the literal, why it was picked) and check the
                                     sidecar <kit.md>.measured; exit 0 only if every claim id has a line there.
  stamp_check.py <kit.md> --init     write a sidecar skeleton (one line per claim, `<id> | TODO`) if none exists.
  stamp_check.py --selftest          run the built-in cases (fire and quiet paths).

A CLAIM is a backticked literal on a line that also asserts what a check will see:
  count words  (once, exactly N, N times, `-c`, prints N, reads N, count N)
  output words (prints, reads, holds, says, starts with, answers, returns, status NNN, rc N)
A sidecar line is `<id> | <what was run> -> <what it printed>`; a line still reading TODO does not count.

READ-LIST SIZE (B2941, 2026-12-09; ledger _ledger_laptop_datasec.md line 19, w=5 REGRESSION: five heavy kits stamped
without summing the files they tell the seat to read whole; X407 read ctx 55% while still in Step 1). After the claim
check, every file the kit tells the seat to read is listed with its bytes, and the total (the kit itself + the list)
is printed with total/4 as approximate tokens. Where a read list is taken from:
  - a `## READ ...` section (READ WHOLE FIRST, READ LIST, READ FIRST, READ, BEFORE STEP 1 ...; never READY), every clause;
  - a Stamp clause that hands the seat a file: `PART OF THIS KIT`, `read them/it/its ... whole`, `READ LIST:`
    (Tuesday's own record, "Kit read whole (Read tool ...)", "Read whole with the Read tool:", is not a read list);
  - any other clause holding read ... whole or PART OF THIS KIT;
  - `as <ALIAS> Step N` anywhere (the seat reads those steps of that kit: a ranged read).
  A file is a backticked token with a `/`, a defined alias (`X403K` = `/abs`) or a `<placeholder>`; placeholders and
  aliases resolve from the kit's own `X` = `value` lines, then from the companion kits on its list (`<briefs>` "as
  X403K"); `.../name` resolves against the directory of the paths before it; a repo path (no leading /) is sized in
  $STAMP_CHECK_REPO when it is set, else in `<clone>` when it exists; an absolute path under the kit's `<clone>`
  value that does not exist is a repo path too (sized at the same relative path in $STAMP_CHECK_REPO); an alias
  defined in a read section to a repo path (`AG` = `src/...`) is a definition, not a read. A file is RANGED when its
  mention names a line range, `:N-M`, sections, Steps or a Finding. Its bytes still count whole in the total (an
  upper bound).
  TWO MODES (B2946, 2026-12-09: B2941's check refused 53 of 96 claim-passing kits at LAUNCH, where brief_seat.sh runs
  this before `<clone>` exists; the size is a STAMP-time duty, so it is enforced there):
  - STAMP mode, $STAMP_CHECK_REPO set (to a checkout at the kit's BASE; read only, nothing is written there): the
    rules below REFUSE, rc 4 (rc 5 when the claim check also refuses). $STAMP_CHECK_REPO set but not a directory
    refuses rc 4 too (a stamp that meant to size the list must not silently skip it).
  - LAUNCH mode, $STAMP_CHECK_REPO unset or empty: the same list, sizes and total are printed; a repo path that does
    not resolve is printed `UNRESOLVED (advisory: repo path, sized at the stamp)`; every file that does resolve counts
    toward the total; and the read-list result is ADVISORY ONLY: a list the stamp would refuse prints
    `READ-LIST ADVISORY (launch mode): would be REFUSED at the stamp: <why>` and the read list adds nothing to rc.
    The rc in launch mode is the claim check's alone (0, 1 or 3), exactly as before B2941.
  STAMP-mode refusals (rc 4; rc 5 when the claim check also refuses):
  - any path that does not resolve or does not exist (UNRESOLVED), or a read clause naming a document in words only
    (no path): a read list that cannot be sized is not sized;
  - the kit uses read-list words but no file could be taken from it (write the paths, or a line `READ LIST: none`);
  - total over 153600 B, unless (a) every listed file of 15360 B or more is RANGED and the kit plus the files read
    whole without a range come to 153600 B or less, or (b) the Stamp's S7 names the HANDOVER step AND a resume kit
    (a B-number or a .md path after the words "resume kit").
  A kit with no read list at all passes and prints "no read list found" with a read-list total of 0.
It reads only; it writes only the sidecar, and only with --init.
"""
import hashlib, re, sys, os

COUNT = re.compile(r"\b(once|exactly\s+\d+|\d+\s+times|prints\s+\d+|reads\s+\d+|count\s+\d+)\b|(?<![\w-])-c\b", re.I)
OUTPUT = re.compile(r"\b(prints?|reads?|holds?|says|starts?(?:\s+with)?|answers?|returns?|status\s+\d{3}|rc\s+\d)\b", re.I)
TICK = re.compile(r"`([^`\n]{3,200})`")
SKIP = re.compile(r"^\s*(-\s*)?(STAMP|LAUNCH WINDOW|BASE|JIRA|MOVE|CREATE|RECORDS|REC-MERGE|Hard stop|HARD STOP|HEADS AT LAUNCH)\b.*____|READ-WHOLE-BY-TUESDAY", re.I)

QUOTE = re.compile(r'"([^"\n]{6,160})"')
# a clause ends at ';', '. ' or a table cell bar; kit lines are whole paragraphs, so the
# assertion word must sit in the SAME clause as the literal and within WIN characters of it
CLAUSE = re.compile(r";\s|\.\s|\s\|\s")
WIN = 50

def _window(line, a, b):
    """the text around a literal at [a,b), cut at the nearest clause break OUTSIDE the literal"""
    left = line[max(0, a - WIN):a]
    seps = list(CLAUSE.finditer(left))
    if seps:
        left = left[seps[-1].end():]
    right = line[b:b + WIN]
    m = CLAUSE.search(right)
    if m:
        right = right[:m.start()]
    return left + " " + right

def claims(text):
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        # The Stamp section is Tuesday's own text, written AFTER the measurement; it holds no literal a seat matches.
        # (2026-11-13 13:12: the launch gate refused B1551 on the word `.measured` inside Tuesday's stamp line.)
        if re.match(r"^##\s+Stamp\b", line, re.I):
            break
        if SKIP.search(line):
            continue
        for rx_lit, kind in ((TICK, "tick"), (QUOTE, "quote")):
            for m in rx_lit.finditer(line):
                lit = m.group(1)
                if lit.startswith(("/Volumes/", "http", "<<")) or (" " not in lit and re.search(r"\.(md|py|sh|json|ts|tsx|cs|js)$", lit)):
                    continue  # a path or a fill-in is a pointer, not a matched literal
                w = _window(line, m.start(), m.end())
                c, o = COUNT.search(w), OUTPUT.search(w)
                if kind == "quote" and not (c or re.search(r"\b(prints?|line|reads?)\b", w, re.I)):
                    continue
                if not (c or o):
                    continue
                why = ("count" if c else "output") + ("" if kind == "tick" else "/quoted")
                cid = hashlib.sha256(f"{n}:{lit}".encode()).hexdigest()[:8]
                if cid not in {x[0] for x in out}:
                    out.append((cid, n, lit, why))
    return out

def sidecar_ids(path):
    if not os.path.exists(path):
        return set()
    ok = set()
    for l in open(path, encoding="utf-8"):
        if "|" in l:
            cid, rest = l.split("|", 1)
            if rest.strip() and "TODO" not in rest:
                ok.add(cid.strip())
    return ok

# ---------------------------------------------------------------- READ-LIST SIZE (B2941, 2026-12-09)
RL_CAP = 153600                 # 150 KB: the read list a seat may take whole before a stamp must range or hand over
RL_LARGE = RL_CAP // 10         # a file this big or bigger must be RANGED for exemption (a)
RC_READLIST = 4                 # the read list refused, the claims passed
RC_BOTH = 5                     # both refused
RL_HEAD = re.compile(r"^##\s+(?:THE\s+)?READ\b(?!-)", re.I)            # READ WHOLE / READ LIST / READ FIRST / READ, ...; not READY
RL_ANYHEAD = re.compile(r"^#{1,2}\s")                      # a level-1/2 heading ends a region; ### stays inside it
RL_STAMPHEAD = re.compile(r"^##\s+Stamp\b", re.I)
RL_BYTUESDAY = re.compile(r"^\s*READ-WHOLE-BY-TUESDAY", re.I)
RL_NOTLIST = re.compile(r"not on your list", re.I)
RL_TOKEN = re.compile(r"`([^`\n]+)`")
RL_DEF = re.compile(r"`(<[\w.-]+>|[A-Za-z][\w-]{0,11})`\s*=\s*`(/[^`\n]+|[^`\s]+)`")   # an absolute value may hold spaces
RL_DEF_RHS = re.compile(r"\s*=\s*`(/[^`\n]+|[^`\s]+)`")
RL_LEAD = re.compile(r"^(<[\w.-]+>|[A-Za-z][\w-]{0,11})(?=/|$)")
RL_PH = re.compile(r"<[\w.-]+>")
RL_SUFFIX = re.compile(r":\d+(?:-\d+)?(?:,\s*:?\d+(?:-\d+)?)*$")
RL_RANGE = re.compile(r"^\s*:\d|\b(?:lines?|rows?|sections?|steps?|findings?|around|pages?|parts?)\s+\d"
                      r"|\b\d+\s*(?:-|to)\s*\d+\b|\bits\s+(?:first|last)\s+\d+|\bby\s+(?:line|range)", re.I)
RL_RANGE_NAMED = re.compile(r"\b[Ss](?:ections?|teps?)\s+[A-Z]{3,}")
RL_AS_STEP = re.compile(r"\bas\s+`?(<[\w.-]+>|[A-Za-z][\w-]{0,11})`?\s+Steps?\s+\d")
RL_STAMP_READ = re.compile(r"PART OF THIS KIT|\bread\s+(?:them|it|its\b[^;.]{0,40}?)\s+whole\b|\bREAD LIST:", re.I)
RL_BODY_READ = re.compile(r"(?<!-)\bread\b(?!-)(?!\s+tool)[^;]{0,160}?\bwhole\b(?!-)|PART OF THIS KIT", re.I)  # never READ-WHOLE-BY-TUESDAY
RL_MARK = re.compile(r"\bread\s+whole\b|\bread\s+list\b|PART OF THIS KIT", re.I)
RL_NONE = re.compile(r"^\s*(?:-\s*)?READ LIST:\s*none\b", re.I | re.M)
RL_DOCWORD = re.compile(r"\b(verdicts?|reports?|STATUS|kits?|README|CLAUDE\.md|prep|briefs?|notes?|design|documents?|register|history|findings?)\b", re.I)
RL_READCLAUSE = re.compile(r"^\W*(whole|at base|read)\b", re.I)
RL_THISKIT = re.compile(r"\bthis kit\b", re.I)
RL_S7 = re.compile(r"^\s*-\s*\(S7\)")
RL_SN = re.compile(r"^\s*-\s*\(S\d+\)")
RL_RESUME = re.compile(r"resume\s+kit[^.;]{0,60}?(?:\bB\d{3,5}[A-Z]?\b|\.md`)", re.I)
RL_SEP = re.compile(r";\s*|\.\s+|\s\|\s|\n")
RL_SENT = re.compile(r"\.\s+|\n")

def _rl_split(text, at, sep=RL_SEP):
    """(start, end) offsets of the clauses of text (placed at offset `at` of the kit), cut outside backticks"""
    masked = re.sub(r"`[^`\n]*`", lambda m: "x" * len(m.group()), text)
    out, prev = [], 0
    for m in sep.finditer(masked):
        if m.start() > prev:
            out.append((at + prev, at + m.start()))
        prev = m.end()
    if prev < len(text):
        out.append((at + prev, at + len(text)))
    return out

def _rl_dots(rest, hist, kitdir):
    """`.../rest`: the first existing join of rest with a directory seen before it (newest first) or an ancestor"""
    for d in list(reversed(hist)) + [kitdir]:
        a = d
        while True:
            c = os.path.join(a, rest)
            if os.path.exists(c):
                return c
            up = os.path.dirname(a)
            if up == a:
                break
            a = up
    return None

def _rl_subst(tok, defs):
    """replace a leading alias and every <placeholder>; (value, None) or (None, why)"""
    for _ in range(16):
        m = RL_LEAD.match(tok)
        if m and m.group(1) in defs:
            tok = defs[m.group(1)] + tok[m.end():]; continue
        m = RL_PH.search(tok)
        if m:
            if m.group(0) not in defs:
                return None, f"{m.group(0)} is not defined (no `{m.group(0)}` = `...` line in the kit or its companions)"
            tok = tok[:m.start()] + defs[m.group(0)] + tok[m.end():]; continue
        m = RL_LEAD.match(tok)
        if m and "/" not in tok and not re.search(r"\.\w{1,5}$", tok):
            return None, f"`{tok}` is not defined (no `{tok}` = `...` line in the kit or its companions)"
        return tok, None
    return None, "definitions refer to each other in a loop"

def _rl_size(p):
    if os.path.isdir(p):
        n = 0
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d != ".git"]
            n += sum(os.path.getsize(os.path.join(root, f)) for f in files)
        return n
    return os.path.getsize(p)

def _rl_regions(text):
    """(line_no, line_start_offset, line, kind) for every line; kind is read | stamp | body | skip"""
    out, kind, off = [], "body", 0
    for n, line in enumerate(text.split("\n"), 1):
        if RL_ANYHEAD.match(line):
            kind = "read" if RL_HEAD.match(line) else "stamp" if RL_STAMPHEAD.match(line) else "body"
            out.append((n, off, line, "skip"))
        elif RL_BYTUESDAY.match(line) or RL_NOTLIST.search(line):
            out.append((n, off, line, "skip"))
        else:
            out.append((n, off, line, kind))
        off += len(line) + 1
    return out

class _RL:
    def __init__(self, kit, text):
        self.kit, self.text = os.path.abspath(kit), text
        self.kitdir = os.path.dirname(self.kit)
        self.raw = {}                       # alias -> (value, offset of the value token) from the kit itself
        for m in RL_DEF.finditer(text):
            self.raw.setdefault(m.group(1), (m.group(2), m.start(2)))
        self.extra = {}                     # alias -> value from companion kits (fallback)

    def defs(self):
        d = {k: v for k, v in self.extra.items()}
        d.update({k: self.at.get(off - 1, v) if v.startswith(".../") else v for k, (v, off) in self.raw.items()})
        return d

    def history(self):
        """resolve every token in text order once, so `.../x` can use the directories named before it"""
        self.at, self.hist = {}, []                  # token offset -> resolved absolute path
        for m in RL_TOKEN.finditer(self.text):
            p = self.resolve_abs(m.group(1), m.start(), quiet=True)
            if p:
                self.at[m.start()] = p
                self.hist.append(p if os.path.isdir(p) else os.path.dirname(p))
        self.hist_at = [(off, p if os.path.isdir(p) else os.path.dirname(p)) for off, p in sorted(self.at.items())]

    def _hist_before(self, off):
        return [d for o, d in self.hist_at if o < off]

    def resolve_abs(self, tok, off, quiet=False):
        """history scan only: an absolute path that exists, else None (dots resolve against every path seen so far)"""
        tok = RL_SUFFIX.sub("", tok.strip())
        if not tok or (re.search(r"\s", tok) and not tok.startswith(("/", "<"))) or tok.startswith(("http", "<<")):
            return None
        d = {k: v for k, (v, _) in self.raw.items()}
        d.update({k: v for k, v in self.extra.items() if k not in d})
        if not tok.startswith(".../"):
            s, why = _rl_subst(tok, d)
            if not s:
                return None
            tok = s
        if tok.startswith(".../"):
            return _rl_dots(tok[4:], self.hist, self.kitdir)
        if tok.startswith("/") and os.path.exists(tok):
            return tok
        return None

    def resolve(self, tok, off):
        """(path, None) or (None, why)"""
        t = RL_SUFFIX.sub("", tok.strip())
        d = self.defs()
        if not t.startswith(".../"):
            s, why = _rl_subst(t, d)
            if not s:
                return None, why
            t = s
        if t.startswith(".../"):
            p = _rl_dots(t[4:], self._hist_before(off), self.kitdir)
            return (p, None) if p else (None, f"{t} matches no file under a directory named before it")
        repo = os.environ.get("STAMP_CHECK_REPO") or ""
        clone = d.get("<clone>")
        c = _rl_subst(clone, d)[0] if clone else None
        c = c.rstrip("/") if c and c.startswith("/") else None
        if t.startswith("/"):
            if os.path.exists(t):
                return t, None
            if c and t.startswith(c + "/"):              # B2946: `<clone>/src/x` before the clone exists is a repo path
                rel = t[len(c) + 1:]
                if repo and os.path.exists(os.path.join(repo, rel)):
                    return os.path.join(repo, rel), None
                return None, (f"repo path {rel} (under `<clone>`): not found in {repo}" if repo else
                              f"repo path {rel} (under `<clone>`): `<clone>` has no such file yet "
                              "(set STAMP_CHECK_REPO to a checkout at BASE)")
            return None, f"{t} does not exist"
        roots = ([repo] if repo else []) + ([c] if c and os.path.isdir(c) else [])   # B2946: the BASE checkout first
        for r in roots:
            if os.path.exists(os.path.join(r, t)):
                return os.path.join(r, t), None
        return None, (f"repo path {t}: not found in " + ", ".join(roots) if roots else
                      f"repo path {t}: no `<clone>` on disk to size it in (set STAMP_CHECK_REPO to a checkout at BASE)")

    def is_pathlike(self, tok):
        t = RL_SUFFIX.sub("", tok.strip())
        if not t or t.startswith(("http", "<<", "-")) or "*" in t:
            return False
        if re.search(r"\s", t):                    # a command line is not a path; a real path with a space is
            s, _ = _rl_subst(t, self.defs()) if t.startswith("<") else (t, None)
            return bool(s and s.startswith("/") and os.path.exists(s))
        if "/" in t or RL_PH.match(t):
            return True
        return t in self.raw or t in self.extra

    def extract(self):
        """items: (line, token, path|None, why|None, ranged, hint); prose: (line, clause); marks: [(line, text)]"""
        self.history()
        items, prose, marks, used = [], [], [], set()
        rcol = None                                      # index of a table's Range column, while inside that table
        for n, off, line, kind in _rl_regions(self.text):
            row_range = None
            if line.lstrip().startswith("|"):
                cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
                if any(re.fullmatch(r"(?i)ranges?|lines?", c) for c in cells):
                    rcol = next(i for i, c in enumerate(cells) if re.fullmatch(r"(?i)ranges?|lines?", c))
                    continue
                if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
                    continue
                if rcol is not None and rcol < len(cells):
                    row_range = cells[rcol]
            else:
                rcol = None
            if kind == "skip":
                if RL_HEAD.match(line):
                    marks.append((n, line.strip()[:120]))
                continue
            if RL_MARK.search(line) and not (kind == "stamp" and not RL_STAMP_READ.search(line)):
                marks.append((n, line.strip()[:120]))
            for m in RL_AS_STEP.finditer(line):        # `as X395K Step 1`: those steps of that kit (ranged)
                if kind == "stamp" and not RL_STAMP_READ.search(line):
                    continue
                a = off + m.start(1)
                if a in used or not (m.group(1) in self.raw or m.group(1) in self.extra
                                     or re.match(r"^(<[\w.-]+>|[A-Z]+\d+[A-Z]*)$", m.group(1))):
                    continue
                used.add(a)
                p, why = self.resolve(m.group(1), a)
                items.append((n, m.group(1), p, why, True, m.group(0)[len("as "):].strip()))
            clist = [(off, off + len(line))] if line.lstrip().startswith("|") and kind == "read" else []
            for ss, se in ([] if clist else _rl_split(line, off, RL_SENT)):   # outside READ sections a read marker opens its sentence
                if kind == "body" and not RL_BODY_READ.search(self.text[ss:se]):
                    continue
                cl = _rl_split(self.text[ss:se], ss)
                if kind == "body":                         # from the clause holding the marker to the sentence end
                    first = min((i for i, (a, z) in enumerate(cl) if RL_BODY_READ.search(self.text[a:z])), default=0)
                    cl = cl[first:]
                clist += cl
            for cs, ce in clist:
                clause = self.text[cs:ce]
                if kind == "stamp" and not RL_STAMP_READ.search(clause):
                    continue
                toks = [m for m in RL_TOKEN.finditer(clause)]
                pathish = [m for m in toks if self.is_pathlike(m.group(1))]
                if RL_READCLAUSE.match(clause):            # a clause opening "Whole:" / "At BASE:" / "Read": its items
                    for ps, pe in _rl_split(clause, 0, re.compile(r",\s+|\s+and\s+")):
                        it = clause[ps:pe]
                        if not RL_TOKEN.search(it) and RL_DOCWORD.search(it) and not RL_THISKIT.search(it):
                            prose.append((n, it.strip()[:100]))
                skip = set()
                for i, m in enumerate(pathish):
                    if m.start() in skip:
                        continue
                    tok, a, end = m.group(1), cs + m.start(), m.end()
                    if RL_DEF.match(clause, m.start()):         # `X` = `value`: the value is the item
                        rhs = RL_DEF_RHS.match(clause, m.end())
                        rv = rhs.group(1)
                        skip.add(rhs.start(1) - 1)
                        if not rv.startswith(("/", ".../")):
                            s, _ = _rl_subst(rv, self.defs())
                            if s is not None and not s.startswith(("/", ".../")):
                                continue                       # an alias for a repo path: a definition, not a read
                        tok, a, end = rv, cs + rhs.start(1) - 1, rhs.end()
                        p, why = self.resolve(tok, a)
                        if p and os.path.isdir(p):
                            continue                           # `<P>` = `/a/folder`: a definition, not a read
                    else:
                        p, why = self.resolve(tok, a)
                    nxt = [x.start() for x in pathish if x.start() >= end]
                    seg = clause[end:nxt[0] if nxt else len(clause)]
                    seg = re.split(r",\s+|\s+and\s+", seg, maxsplit=1)[0]   # the range belongs to this item only
                    tab = bool(row_range and not re.fullmatch(r"(?i)whole\b.*|all|-*", row_range))
                    ranged = bool(RL_SUFFIX.search(tok.strip()) or RL_RANGE.search(seg) or RL_RANGE_NAMED.search(seg)
                                  or re.match(r"^\W*by\s+(line|range)", clause, re.I) or tab)
                    if tab:
                        seg = "Range column: " + row_range
                    if a in used:
                        continue
                    used.add(a)
                    items.append((n, tok, p, why, ranged, seg.strip()[:60] if ranged else ""))
        return items, prose, marks

    def s7(self):
        lines, on, out = self.text.split("\n"), False, []
        for l in lines:
            if RL_S7.match(l):
                on = True
            elif on and (RL_SN.match(l) or RL_ANYHEAD.match(l) or RL_BYTUESDAY.match(l)):
                break
            if on:
                out.append(l)
        return "\n".join(out)

def read_list_check(kit, text):
    """print the read list and its size; 0 when it may be stamped, RC_READLIST when refused (STAMP mode only)"""
    repo = os.environ.get("STAMP_CHECK_REPO") or ""
    stamp = bool(repo)                       # B2946: STAMP mode refuses; LAUNCH mode (unset) is advisory only
    def refuse(msg):
        if stamp:
            print("stamp_check: READ-LIST REFUSED: " + msg)
            return RC_READLIST
        print("stamp_check: READ-LIST ADVISORY (launch mode, STAMP_CHECK_REPO unset): would be REFUSED at the stamp: " + msg)
        return 0
    print("stamp_check: READ-LIST mode " + (f"STAMP (STAMP_CHECK_REPO={repo}): a refusal is rc 4" if stamp else
          "LAUNCH (STAMP_CHECK_REPO unset): advisory only, never a refusal; set STAMP_CHECK_REPO to a checkout at BASE to stamp"))
    if stamp and not os.path.isdir(repo):
        print(f"stamp_check: READ-LIST REFUSED: STAMP_CHECK_REPO={repo} is not a directory (a checkout at BASE was meant)")
        return RC_READLIST
    rl = _RL(kit, text)
    kb = len(text.encode("utf-8"))
    for _ in range(4):                       # companion kits may define what this kit leaves to them
        items, prose, marks = rl.extract()
        new = {}
        for _, _, p, _, _, _ in items:
            if p and p.endswith(".md") and os.path.isfile(p) and os.path.abspath(p) != rl.kit:
                for m in RL_DEF.finditer(open(p, encoding="utf-8", errors="replace").read()):
                    k, v = m.group(1), m.group(2)
                    if k not in rl.raw and k not in rl.extra and k not in new and not v.startswith(".../"):
                        new[k] = v
        if not new:
            break
        rl.extra.update(new)
    files, unresolved = {}, []
    for n, tok, p, why, ranged, hint in items:
        if not p:
            unresolved.append((n, tok, why)); continue
        k = os.path.realpath(p)
        if k == os.path.realpath(rl.kit):
            continue                          # the kit is counted once, below
        f = files.setdefault(k, {"path": p, "bytes": _rl_size(p), "ranged": False, "hint": "", "line": n})
        if ranged and not f["ranged"]:
            f["ranged"], f["hint"] = True, hint
    print(f"READ  {kb:>7} B  {rl.kit}  (the kit itself: always read whole)")
    for f in files.values():
        print(f"READ  {f['bytes']:>7} B  {f['path']}  (line {f['line']}"
              + (f"; RANGED: {f['hint']})" if f["ranged"] else "; whole)"))
    for n, tok, why in unresolved:
        adv = "" if stamp else (" (advisory: repo path, sized at the stamp)" if why.startswith("repo path ") else " (advisory)")
        print(f"UNRESOLVED{adv}  `{tok}` (line {n}): {why}")
    for n, it in prose:
        print(f"UNRESOLVED{'' if stamp else ' (advisory)'}  \"{it}\" (line {n}): a document named in words, with no path")
    rb = sum(f["bytes"] for f in files.values())
    total = kb + rb
    if not files and not unresolved and not prose:
        if marks and not RL_NONE.search(text):
            n, t = marks[0]
            return refuse(f"the kit speaks of a read list (line {n}: \"{t}\") but no file "
                  "could be taken from it, so its size is unknown. Fix: name each file as a backticked path or a "
                  "defined alias (`X` = `/abs/path`), or write a line `READ LIST: none`.")
        print(f"stamp_check: READ-LIST no read list found; read-list total 0 B (~0 tokens); "
              f"with the kit itself {kb} B (~{kb // 4} tokens); cap {RL_CAP} B")
        return 0
    print(f"stamp_check: READ-LIST total {total} B (~{total // 4} tokens) = the kit {kb} B + {len(files)} files "
          f"{rb} B; cap {RL_CAP} B")
    if (unresolved or prose) and stamp:
        return refuse(f"{len(unresolved) + len(prose)} item(s) UNRESOLVED; a read list that "
              "cannot be sized is not sized. Fix: write each as an absolute path or as a placeholder/alias the kit "
              "defines (`<x>` = `/abs`); for a repo path at BASE set STAMP_CHECK_REPO to a checkout at BASE.")
    if unresolved or prose:                  # launch mode: say so, then judge the part that could be sized
        nrepo = sum(1 for _, _, why in unresolved if why.startswith("repo path "))
        refuse(f"{len(unresolved) + len(prose)} item(s) UNRESOLVED ({nrepo} repo path(s), which a checkout at BASE "
               "may resolve); the total above counts only the files that resolved.")
    if total <= RL_CAP:
        return 0
    big = [f for f in files.values() if f["bytes"] >= RL_LARGE and not f["ranged"]]
    whole = kb + sum(f["bytes"] for f in files.values() if not f["ranged"])
    s7 = rl.s7()
    if not big and whole <= RL_CAP:
        print(f"stamp_check: READ-LIST over the cap, PASSES on (a) RANGES: every file of {RL_LARGE} B or more is "
              f"ranged, and the kit plus the files read whole come to {whole} B <= {RL_CAP} B")
        return 0
    if re.search(r"\bHANDOVER\b", s7) and RL_RESUME.search(s7):
        print("stamp_check: READ-LIST over the cap, PASSES on (b) HANDOVER: S7 names the HANDOVER step and a resume kit")
        return 0
    why_a = (", ".join(f"{os.path.basename(f['path'].rstrip('/'))} ({f['bytes']} B)" for f in big) or "none") + \
            f"; the kit plus the files read whole now come to {whole} B"
    return refuse(f"total {total} B is over the cap {RL_CAP} B. Either of two lets it pass: "
          f"(a) RANGES: name a line range or a section for every file of {RL_LARGE} B or more read whole "
          f"(now unranged: {why_a}; that must be <= {RL_CAP} B); or (b) HANDOVER: write in S7 the HANDOVER step "
          f"AND a resume kit (\"resume kit B<nnnn>\" or its .md path) (S7 now: "
          + ("no HANDOVER" if not re.search(r"\bHANDOVER\b", s7) else "HANDOVER named, no resume kit")
          + ("; no S7 line" if not s7 else "") + ").")

def main(argv):
    if argv[1:] == ["--selftest"]:
        return selftest()
    if len(argv) < 2:
        print(__doc__); return 2
    kit = argv[1]; side = kit + ".measured"
    # 2026-11-16 s283: an EMPTY kit (a stamp script truncated it) printed rc 0 here: 0 claims, 0 measured.
    # A kit with no text cannot be a kit: refuse it (rc 3), never pass it.
    text = open(kit, encoding="utf-8").read()
    if not text.strip():
        print(f"stamp_check: REFUSED: {kit} is empty ({len(text)} bytes)"); return 3
    cs = claims(text)
    if "--init" in argv[2:]:
        if os.path.exists(side):
            print(f"stamp_check: sidecar exists, not overwritten: {side}"); return 2
        with open(side, "w", encoding="utf-8") as f:
            for cid, n, lit, why in cs:
                f.write(f"{cid} | TODO  (line {n}, {why}: {lit[:90]})\n")
        print(f"stamp_check: wrote {len(cs)} TODO lines to {side}"); return 0
    have = sidecar_ids(side)
    missing = [c for c in cs if c[0] not in have]
    for cid, n, lit, why in cs:
        print(f"{'OK  ' if cid in have else 'MISS'} {cid} line {n} [{why}] {lit[:110]}")
    print(f"stamp_check: {len(cs)} claims, {len(cs)-len(missing)} measured, {len(missing)} not measured (sidecar {side})")
    rc = 0
    if missing:
        print("stamp_check: REFUSED — measure each MISS (run the tool, print the result) and record it in the sidecar before stamping.")
        rc = 1
    # B2941 2026-12-09: the read list is sized after the claims (rc 4 alone, rc 5 with a claim refusal).
    rrc = read_list_check(kit, text)
    if rrc:
        return RC_BOTH if rc else RC_READLIST
    return rc

def selftest():
    import tempfile
    saved = os.environ.pop("STAMP_CHECK_REPO", None)   # B2946: the selftest sets the mode itself, case by case
    try:
        return _selftest()
    finally:
        os.environ.pop("STAMP_CHECK_REPO", None)
        if saved is not None:
            os.environ["STAMP_CHECK_REPO"] = saved

def _selftest():
    import tempfile
    ok = True
    kit = ("x\n- (iii) `Foo.Bar` appears once in the file\n- the tool prints `runtime rows N; committed rows N`\n"
           "- see `/Volumes/x/y.md` for detail\n- plain line with `code` and no assertion words\n- STAMP: ____\n")
    cs = claims(kit)
    lits = [c[2] for c in cs]
    def t(name, cond):
        nonlocal ok
        print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)
    t("count claim found (once)", "Foo.Bar" in lits)
    t("output claim found (prints)", "runtime rows N; committed rows N" in lits)
    t("path pointer ignored", not any(l.startswith("/Volumes/") for l in lits))
    t("plain backtick without assertion ignored", "code" not in lits)
    t("exactly two claims", len(cs) == 2)
    stamped = kit + "## Stamp\n- STAMP: Tuesday read `.measured` once and stamp_check prints `110 claims`\n"
    t("Stamp section text is not a claim", len(claims(stamped)) == 2)
    d = tempfile.mkdtemp(); k = os.path.join(d, "k.md"); open(k, "w").write(kit)
    t("refuses with no sidecar", main(["x", k]) == 1)
    t("--init writes skeleton", main(["x", k, "--init"]) == 0 and os.path.exists(k + ".measured"))
    t("TODO lines do not count", main(["x", k]) == 1)
    with open(k + ".measured", "w") as f:
        for cid, n, lit, why in cs:
            f.write(f"{cid} | grep -c -> 1\n")
    t("passes when every claim measured", main(["x", k]) == 0)
    with open(k + ".measured", "w") as f:
        f.write(f"{cs[0][0]} | grep -c -> 1\n")
    t("refuses when one claim missing", main(["x", k]) == 1)
    e = os.path.join(d, "empty.md"); open(e, "w").write("")
    t("refuses an empty kit (rc 3, not a pass)", main(["x", e]) == 3)
    selftest_readlist(t)
    selftest_modes(t)      # a statement: `ok &= f(t)` loads ok BEFORE f runs and drops the FAILs t records inside f
    print("selftest:", "OK" if ok else "FAILED")
    return 0 if ok else 1

def selftest_readlist(t):
    """B2941 fixtures: each kit has no claims, so its rc is the read-list check's alone"""
    import tempfile, io, contextlib
    d = os.path.realpath(tempfile.mkdtemp()); comp = os.path.join(d, "briefs"); os.makedirs(comp)
    def mk(name, n):
        p = os.path.join(d, name); open(p, "w").write("y" * (n - 1) + "\n"); return p
    mk("small1.md", 2000); mk("small2.md", 3000); mk("big1.md", 100000); mk("big2.md", 60000); mk("mid.md", 20000)
    os.makedirs(os.path.join(comp, "v")); open(os.path.join(comp, "v", "A.md"), "w").write("a" * 999 + "\n")
    open(os.path.join(comp, "v", "B.md"), "w").write("b" * 1999 + "\n")
    open(os.path.join(comp, "s.md"), "w").write("s" * 4999 + "\n")
    open(os.path.join(comp, "x9.md"), "w").write("9" * 6999 + "\n")
    open(os.path.join(comp, "c.md"), "w").write(f"## PLACES\n`<briefs>` = `{comp}`; `X9K` = `<briefs>/x9.md`.\n")
    places = f"## PLACES\n`<d>` = `{d}`.\n"
    stamprepo = os.path.join(d, "emptyrepo"); os.makedirs(stamprepo)
    def run(name, body, s7="- (S7) HARD-STOP: stop at 22:56.\n"):
        p = os.path.join(d, name + ".md")
        open(p, "w").write("From Tuesday.\n" + places + body + "\n## Stamp\n- (S1) STAMP: Tuesday, kit read whole (Read tool).\n" + s7)
        buf = io.StringIO()
        os.environ["STAMP_CHECK_REPO"] = stamprepo      # B2941's fixtures are STAMP-mode cases (B2946)
        try:
            with contextlib.redirect_stdout(buf):
                rc = main(["x", p])
        finally:
            os.environ.pop("STAMP_CHECK_REPO", None)
        return rc, buf.getvalue()
    os.makedirs(os.path.join(d, "a dir")); open(os.path.join(d, "a dir", "CLAUDE.md"), "w").write("c" * 99 + "\n")
    rc, out = run("under", f"## THE READ LIST\n`<d>/small1.md`; `<d>/small2.md`; `<P>/CLAUDE.md`. `<P>` = `{d}/a dir` (a folder with a space). "
              "Use `/usr/bin/grep -i -E 'x'` for the census.\n")
    t("read list under the cap passes (rc 0) and sizes 3 files (a placeholder value with a space)", rc == 0 and "+ 3 files 5100 B" in out)
    rc, out = run("over", "## READ LIST, HOLDS\nWhole: `<d>/big1.md`, `<d>/big2.md`. No printer.\n")
    t("read list over the cap refuses (rc 4) and names both ways out",
      rc == RC_READLIST and "(a) RANGES" in out and "(b) HANDOVER" in out and "big1.md (100000 B)" in out)
    rc, out = run("ranges", "## READ LIST\n`<d>/big1.md` lines 1-200; `<d>/big2.md` sections 2-4.\n")
    t("over the cap with ranges for its large files passes (rc 0, reason a)", rc == 0 and "(a) RANGES" in out)
    rc, out = run("rangesmid", "## READ LIST\n`<d>/big1.md` lines 1-200; `<d>/big2.md` sections 2-4; `<d>/mid.md` whole.\n")
    t("over the cap, ranges but a 20000 B file read whole: refuses naming it", rc == RC_READLIST and "mid.md (20000 B)" in out)
    rc, out = run("table", "## READ LIST\n| # | What | Range | Bytes |\n|---|---|---|---|\n| R1 | `<d>/big1.md` | 1, 3-4, 15-27 | 9053 |\n"
                  "| R2 | `<d>/big2.md` (THE RECIPE) | 129 | 788 |\n| R3 | `<d>/small1.md` | whole | 2000 |\nAfter the table.\n")
    t("a table's Range column ranges its rows; 'whole' does not (passes on reason a)",
      rc == 0 and "(a) RANGES" in out and re.search(r"small1\.md  \(line \d+; whole\)", out)
      and out.count("RANGED: Range column") == 2)
    rc, out = run("handover", "## READ LIST\nWhole: `<d>/big1.md`, `<d>/big2.md`.\n",
                  "- (S7) HARD-STOP: stop at 22:56 (then HANDOVER per Step 8; resume kit B9999A).\n")
    t("over the cap with S7 HANDOVER + resume kit passes (rc 0, reason b)", rc == 0 and "(b) HANDOVER" in out)
    rc, out = run("handover0", "## READ LIST\nWhole: `<d>/big1.md`, `<d>/big2.md`.\n",
                  "- (S7) HARD-STOP: stop at 22:56 (then HANDOVER per Step 8).\n")
    t("over the cap with HANDOVER but no resume kit refuses", rc == RC_READLIST and "no resume kit" in out)
    rc, out = run("unres", "## READ WHOLE FIRST\n`<d>/small1.md`; `<d>/missing.md`; `<nope>/x.md`.\n")
    t("an unresolved path refuses (rc 4) and prints UNRESOLVED", rc == RC_READLIST and out.count("UNRESOLVED  `") == 2)
    rc, out = run("prose", "## READ LIST, HOLDS\nWhole: `<d>/small1.md`, this kit, the gate verdict's Finding 1.\n")
    t("a document named in words only refuses; the range words of the next item do not range this one",
      rc == RC_READLIST and "gate verdict" in out and re.search(r"small1\.md  \(line \d+; whole\)", out))
    rc, out = run("body", "## THE WORK\n0. Setup.\nRefuse if `<d>/mid.md` exists; **Read whole, and nothing more:** this kit; `<d>/small1.md`; "
                  "`<d>/small2.md`. Then go.\n- A slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; `<d>/big1.md` exists.\n")
    t("a body 'Read whole' sizes the files from its clause to the sentence end; READ-WHOLE-BY-TUESDAY is no marker",
      rc == 0 and "+ 2 files 5000 B" in out)
    rc, out = run("nolist", "## THE WORK\n1. Do `x`.\n")
    t("no read list passes (rc 0), prints total 0 and 'no read list found'",
      rc == 0 and "no read list found" in out and "read-list total 0 B" in out)
    rc, out = run("hidden", "## READ LIST\nthe drafter's notes and the gate's findings.\n")
    t("a read list with no file in it refuses (a hidden list cannot pass silently)", rc == RC_READLIST)
    rc, out = run("none", "## READ LIST\nREAD LIST: none\n")
    t("an explicit `READ LIST: none` passes", rc == 0 and "no read list found" in out)
    rc, out = run("comp", f"## READ WHOLE FIRST\n`C` = `{comp}/c.md`; `.../v/A.md`; `VB` = `.../B.md`; `<briefs>/s.md`. "
                  "`AG` = `src/Agents`.\n## THE WORK\n1. Setup as X9K Step 1.\n",
                  "- (S1b) Stamp prep (`" + os.path.join(d, "small1.md") + "`) sections 2-4 are PART OF THIS KIT: read them whole.\n")
    t("companion defs, .../ paths, a Stamp PART OF THIS KIT clause and `as X9K Step 1` all sized; repo alias skipped",
      rc == 0 and "+ 6 files" in out and "A.md" in out and "B.md" in out and "s.md" in out and "x9.md" in out
      and "small1.md" in out and "src/Agents" not in out)

def selftest_modes(t):
    """B2946 fixtures: STAMP mode (STAMP_CHECK_REPO set) refuses; LAUNCH mode (unset) never refuses on the read list"""
    import tempfile, io, contextlib
    d = os.path.realpath(tempfile.mkdtemp())
    repo = os.path.join(d, "base"); os.makedirs(os.path.join(repo, "src"))
    open(os.path.join(repo, "src", "Big.cs"), "w").write("b" * 99999 + "\n")
    open(os.path.join(repo, "src", "Big2.cs"), "w").write("c" * 59999 + "\n")
    open(os.path.join(d, "small.md"), "w").write("s" * 1999 + "\n")
    open(os.path.join(d, "huge.md"), "w").write("h" * 199999 + "\n")
    clone = os.path.join(d, "clone-not-yet")             # `<clone>` named by the kit, absent at launch
    head = f"From Tuesday.\n## PLACES\n`<d>` = `{d}`; `<clone>` = `{clone}`.\n"
    def run(name, body, env):
        p = os.path.join(d, name + ".md")
        open(p, "w").write(head + body + "\n## Stamp\n- (S1) STAMP: Tuesday.\n- (S7) HARD-STOP: stop at 22:56.\n")
        buf = io.StringIO()
        if env is None:
            os.environ.pop("STAMP_CHECK_REPO", None)
        else:
            os.environ["STAMP_CHECK_REPO"] = env
        try:
            with contextlib.redirect_stdout(buf):
                rc = main(["x", p])
        finally:
            os.environ.pop("STAMP_CHECK_REPO", None)
        return rc, buf.getvalue()
    over = "## READ WHOLE FIRST\n`<d>/small.md`; `src/Big.cs`; `<clone>/src/Big2.cs`.\n"
    rc, out = run("stampover", over, repo)
    t("STAMP mode: repo paths (relative and under an absent `<clone>`) size in STAMP_CHECK_REPO; over the cap refuses rc 4",
      rc == RC_READLIST and "+ 3 files 162000 B" in out and "READ-LIST REFUSED: total" in out and "UNRESOLVED" not in out)
    rc, out = run("launchover", over, None)
    t("LAUNCH mode: the same kit passes rc 0, its repo paths UNRESOLVED (advisory) and the resolvable file still summed",
      rc == 0 and out.count("UNRESOLVED (advisory: repo path, sized at the stamp)") == 2
      and "+ 1 files 2000 B" in out and "READ-LIST REFUSED" not in out and "READ-LIST ADVISORY" in out)
    rc, out = run("launchhuge", "## READ WHOLE FIRST\n`<d>/huge.md`; `src/Big.cs`.\n", None)
    t("LAUNCH mode: resolvable files over the cap count and print an ADVISORY 'would be REFUSED', rc 0",
      rc == 0 and "would be REFUSED at the stamp: total" in out and re.search(r"total 2\d{5} B", out))
    rc, out = run("stamphuge", "## READ WHOLE FIRST\n`<d>/huge.md`; `src/Big.cs`.\n", repo)
    t("STAMP mode: the same kit refuses rc 4", rc == RC_READLIST and "READ-LIST REFUSED: total" in out)
    rc, out = run("stampmissing", "## READ WHOLE FIRST\n`<d>/small.md`; `src/Nope.cs`.\n", repo)
    t("STAMP mode: a repo path absent at BASE refuses rc 4 (UNRESOLVED)", rc == RC_READLIST and "item(s) UNRESOLVED" in out)
    rc, out = run("stampbadrepo", "## READ WHOLE FIRST\n`<d>/small.md`.\n", os.path.join(d, "no-such-dir"))
    t("STAMP mode: STAMP_CHECK_REPO not a directory refuses rc 4", rc == RC_READLIST and "is not a directory" in out)
    rc, out = run("stampunder", "## READ WHOLE FIRST\n`<d>/small.md`; `src/Big2.cs`.\n", repo)
    t("STAMP mode: under the cap passes rc 0", rc == 0 and "+ 2 files 62000 B" in out)
    p = os.path.join(d, "both.md")
    open(p, "w").write(head + "- the tool prints `rows 3; total 3`\n" + over)
    for env, want, nm in ((repo, RC_BOTH, "STAMP mode: claims unmeasured + list over the cap -> rc 5"),
                          ("", 1, "LAUNCH mode (STAMP_CHECK_REPO empty): claims unmeasured -> rc 1, the list adds nothing")):
        os.environ["STAMP_CHECK_REPO"] = env
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                rc = main(["x", p])
        finally:
            os.environ.pop("STAMP_CHECK_REPO", None)
        t(nm, rc == want)

if __name__ == "__main__":
    sys.exit(main(sys.argv))
