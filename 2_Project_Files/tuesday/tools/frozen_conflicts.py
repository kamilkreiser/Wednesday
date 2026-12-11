#!/usr/bin/env python3
"""frozen_conflicts.py: a kit's frozen ban rules against its own D-lines and the FORM files they copy (design B3059 K13; B3066).

A BARE CALL (no arguments) prints this usage and exits 2. It never writes anything.
  python3 -I frozen_conflicts.py <kit.md> --repo <git dir> --base <BASE sha> [--rules <file>]

WHY: stamp checklist item 13. Kit B2702A froze R2 ("the added lines of src/**/*.cs hold NO line that starts, after its
indent, with public or protected") and, in D1, told the seat that the flow's and the entry's `ToString()` are fixed
texts, copying THE FORM `SV/Oxpd1/SignInFlow.cs`, whose line 238 is `public override string ToString() => ...`. In C# an
override of ToString is `public` by the language, so D1 could not be built under R2: seat X299 STOPPED (09:47). Two
frozen rules that cannot both hold are found by program, not by the seat at build time.

THE RULES (a fenced ```FROZEN-RULES block in the kit, or --rules <file> with the same lines; proposal B3066 P2)
  BAN <id> <F|E>[i] <text> [SCOPE <glob>]   a banned shape: F fixed text, E Python regex, i ignore case
  CONTROL <id> <text>                       a line the ban MUST match (every ban needs one that fires)
  EXEMPT <id> D<n>: <reason>                a conflict the coordinator accepted (design K13/K17: the checker only
                                            proposes it); a conflict it names is EXEMPTED, an EXEMPT naming no
                                            conflict is STALE (FAIL)
WHAT IS CHECKED
  D-lines   a kit line starting `- **D<n>` and the indented lines under it. Each backticked literal is tested, plus the
            C# members a literal implies: `ToString()` -> `public override string ToString()`, `Equals(` ->
            `public override bool Equals(object? obj)`, `GetHashCode()` -> `public override int GetHashCode()`.
  FORM      every backticked token on a kit line holding `THE FORM` that resolves (kit aliases, kitparse) to a file
            at BASE (read by git cat-file in --repo). A FORM line that a ban matches AND that declares a member
            (`Name(`) some D-entry names is a conflict of that ban with that D-entry ("the D-line copies the form").
  NOT COVERED  frozen TOOL rules (mutant cells, MATCH) against the D-lines and the frozen suite: they need a reader
            (checker K13, class D). Printed when the kit names mutants or MATCH; it does not change rc.
RESULT: rc 1 FAIL on any un-exempted CONFLICT or a STALE EXEMPT; rc 3 NOT-RUN with no rules, a ban whose CONTROL is
missing or does not fire, no D-line in the kit, or an unreadable BASE; rc 0 PASS. rc 2 usage. Read verbs only.
Arms: tests/frozen_conflicts_arms.sh.
"""
import argparse, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import kitparse as kp  # noqa: E402

NAME = "frozen_conflicts"
DSTART = re.compile(r"^\s*-\s*\*\*D(\d+)\b")
IMPLIED = [(re.compile(r"\bToString\(\)"), "public override string ToString()"),
           (re.compile(r"\bEquals\("), "public override bool Equals(object? obj)"),
           (re.compile(r"\bGetHashCode\(\)"), "public override int GetHashCode()")]
KEYWORDS = {"if", "for", "foreach", "while", "switch", "using", "catch", "return", "new", "nameof", "typeof", "lock"}


def parse_rules(lines):
    bans, ctl, exempt, errs = {}, {}, [], []
    for l in lines:
        s = l.strip()
        if not s or s.startswith("#"):
            continue
        m = re.match(r"^BAN\s+(\S+)\s+([FE])(i?)\s+(.+?)(?:\s+SCOPE\s+(\S+))?$", s)
        if m:
            txt = m.group(4)
            try:
                rx = re.compile(txt if m.group(2) == "E" else re.escape(txt), re.I if m.group(3) else 0)
            except re.error as e:
                errs.append(f"BAN {m.group(1)} does not compile: {e}")
                continue
            bans[m.group(1)] = (rx, txt, m.group(5) or "")
            continue
        m = re.match(r"^CONTROL\s+(\S+)\s+(.+)$", s)
        if m:
            ctl[m.group(1)] = m.group(2)
            continue
        m = re.match(r"^EXEMPT\s+(\S+)\s+D(\d+):\s*(.+)$", s)
        if m:
            exempt.append((m.group(1), m.group(2), m.group(3)))
            continue
        errs.append(f"unreadable rule line: {s[:80]}")
    return bans, ctl, exempt, errs


def d_entries(text):
    out, cur = [], None
    for i, l in enumerate(text.split("\n"), 1):
        m = DSTART.match(l)
        if m:
            cur = {"d": m.group(1), "lines": [(i, l)]}
            out.append(cur)
        elif cur is not None and l[:1] in (" ", "\t") and l.strip():
            cur["lines"].append((i, l))
        else:
            cur = None
    return out


def main():
    if len(sys.argv) == 1:
        print(__doc__.split("WHY:")[0].strip(), file=sys.stderr)
        return 2
    ap = argparse.ArgumentParser()
    ap.add_argument("kit")
    ap.add_argument("--repo", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--rules")
    a = ap.parse_args()
    print(kp.lib_line())
    kit = kp.read(a.kit)
    print(f"KIT {a.kit} sha256 {kp.sha256_file(a.kit)}")
    rc, _, err = kp.git(a.repo, "rev-parse", "--verify", "-q", f"{a.base}^{{commit}}")
    if rc != 0:
        print(f"NOT-RUN: git cannot read {a.base} in {a.repo}: {err.strip() or 'not a commit'}", file=sys.stderr)
        return kp.result(NAME, "NOT-RUN")
    if a.rules:
        rl, src = kp.read(a.rules).split("\n"), f"--rules {a.rules} (sha256 {kp.sha256_file(a.rules)[:16]})"
    else:
        blocks = kp.fenced(kit, "FROZEN-RULES")
        rl, src = [l for b in blocks for l in b], f"kit block ```FROZEN-RULES ({len(blocks)} block(s))"
    print(f"RULES FROM: {src}")
    bans, ctl, exempt, errs = parse_rules(rl)
    for e in errs:
        print(f"NOT-RUN: {e}")
    if errs or not bans:
        if not bans:
            print("NOT-RUN: no BAN rule (no FROZEN-RULES block and no --rules)")
        return kp.result(NAME, "NOT-RUN")
    for bid, (rx, txt, scope) in bans.items():
        c = ctl.get(bid)
        fired = c is not None and rx.search(c) is not None
        print(f"BAN {bid} /{txt}/ scope {scope or '(none)'}: CONTROL {c!r} -> {'FIRED' if fired else 'DID NOT FIRE'}")
        if not fired:
            return kp.result(NAME, "NOT-RUN")
    ds = d_entries(kit)
    print(f"D-entries: {len(ds)} ({' '.join('D' + d['d'] for d in ds)})")
    if not ds:
        print("NOT-RUN: the kit has no `- **D<n>` line")
        return kp.result(NAME, "NOT-RUN")
    conflicts = []  # (ban, d, where, text)
    for d in ds:
        body = "\n".join(l for _, l in d["lines"])
        for i, l in d["lines"]:
            for lit in kp.BACKTICK.findall(l):
                cands = [(lit, "literal")] + [(imp, f"implied by `{lit}`") for rx, imp in IMPLIED if rx.search(lit)]
                for c, why in cands:
                    for bid, (rx, _, _) in bans.items():
                        if rx.search(c):
                            conflicts.append((bid, d["d"], f"kit line {i} ({why})", c))
        d["members"] = set(re.findall(r"\b([A-Z]\w*)\s*\(", body))
    al = kp.aliases(kit)
    forms = []
    for l in kit.split("\n"):
        if "THE FORM" in l:
            for t in kp.BACKTICK.findall(l):
                # `SV/Oxpd1/x.cs` with `SV` = `src/...` (an alias with no trailing slash): kitparse.resolve keeps it
                # literal, so the first segment is expanded here (proposal B3066 P3 for kitparse)
                head = t.split("/", 1)
                if len(head) == 2 and head[0] in al and not head[0].endswith("/"):
                    t = al[head[0]].rstrip("/") + "/" + head[1]
                for p in kp.resolve(t, al):
                    if p not in forms:
                        forms.append(p)
    data = kp.blobs(a.repo, a.base, forms) if forms else {}
    present = [p for p in forms if data.get(p) is not None]
    print(f"FORM files named: {len(forms)}, present at BASE: {len(present)} ({', '.join(present)})")
    for p in present:
        t = kp.text_of(data[p]) or ""
        for n, l in enumerate(t.split("\n"), 1):
            for bid, (rx, _, _) in bans.items():
                if not rx.search(l):
                    continue
                mem = [x for x in re.findall(r"\b([A-Za-z_]\w*)\s*\(", l) if x not in KEYWORDS]
                for d in ds:
                    shared = [x for x in mem if x in d["members"]]
                    if shared:
                        conflicts.append((bid, d["d"], f"FORM {p}:{n} (member {shared[0]} named by D{d['d']})", l.strip()))
    if re.search(r"\bmutants?\b|\bMATCH\b", kit):
        print("NOT COVERED: frozen tool rules (mutant cells, MATCH) against the D-lines and the frozen suite need a "
              "reader (checker K13, class D)")
    used, live = set(), []
    for c in conflicts:
        ex = next((e for e in exempt if e[0] == c[0] and e[1] == c[1]), None)
        if ex:
            used.add(ex)
        else:
            live.append(c)
    print("\n| ban | D-entry | where | text (first 120) | status |")
    print("|---|---|---|---|---|")
    for c in conflicts:
        st = "CONFLICT" if c in live else "EXEMPTED"
        print(f"| {c[0]} | D{c[1]} | {c[2]} | {c[3][:120].replace('|', '/')} | {st} |")
    stale = [e for e in exempt if e not in used]
    for e in stale:
        print(f"STALE EXEMPT {e[0]} D{e[1]}: names no conflict ({e[2][:80]})")
    print(f"\nconflicts: {len(conflicts)} (live {len(live)}, exempted {len(conflicts) - len(live)}); stale exempts {len(stale)}")
    return kp.result(NAME, "FAIL" if live or stale else "PASS")


if __name__ == "__main__":
    sys.exit(main())
