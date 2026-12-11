#!/usr/bin/env python3
"""kit_census.py: the census at BASE by program (design B3059 K6a; built by B3062, 2026-12-11).

A BARE CALL (no arguments) prints this usage and exits 2. It never writes anything.
  python3 -I kit_census.py <kit.md> --repo <git dir> --ref <BASE sha> [--patterns <file>]
  python3 -I kit_census.py <kit.md> --tree <checked-out dir>      [--patterns <file>]

WHY: kit B3050A (seat X466) was stamped 2026-12-11 15:41 and STOPPED at 15:48 on `SPT:207`, a line holding
`PanelApp.UniversalPrint` that no E row named: the drafter's census missed it and the stamp did not re-run it
(stamp checklist item 6). A census written in prose is re-read by eye; this runs it.

WHAT IT DOES: reads the kit's machine-readable census block (or --patterns <file>, the same body, for a kit
written before the block existed), greps every PATTERN over the FRAME at BASE, and names each hit:
  E<n>          an E-TABLE row covers the line: `R` covers line n, `D` covers a-b (an `A` row inserts after n
                and names no existing line)
  NOT-A-PIN     the block lists the line as not a pin (with its reason)
  UNNAMED       neither: the seat would meet a census site the kit does not handle -> FAIL
The block (DRAFTER_RULES proposal in report B3062), between ```CENSUS-PATTERNS and the next ```:
  FRAME tests/                      repeatable; the paths the census covers (none = the whole tree)
  PATTERN Fi rl-x                   F = fixed string, E = Python regex; a trailing i = ignore case
  NOT-A-PIN CRT:402 a path table    alias or repo path, :line, then the reason
  # a comment
VERDICTS: rc 1 FAIL on any UNNAMED hit, any NOT-A-PIN that resolves to no hit (STALE) or to no file
(UNRESOLVED). rc 3 NOT-RUN when there is no block and no --patterns, when an E row's alias is not defined,
when git cannot read the ref, or when a PATTERN finds 0 hits (a zero is a suspect, never a PASS: each
pattern's own non-empty hit list is its control). FAIL wins over NOT-RUN. rc 0 PASS only when every pattern
hit at least once and every hit is named. rc 2 usage.
Read verbs only (`git ls-tree`, `git cat-file --batch`) in the clone you pass; use a scratch clone
(`git clone --no-checkout` into tuesday/.trials/), never a project repo.
Arms: tests/kit_census_arms.sh.
"""
import argparse, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import kitparse as kp  # noqa: E402

NAME = "kit_census"


def parse_block(lines):
    frames, pats, nap, bad = [], [], [], []
    for raw in lines:
        line = raw.rstrip()
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        m = re.match(r"^FRAME\s+(\S+)$", s)
        if m:
            frames.append(m.group(1).rstrip("/") + "/" if not re.search(r"\.\w+$", m.group(1)) else m.group(1))
            continue
        m = re.match(r"^PATTERN\s+([FE])(i?)\s+(.+)$", s)
        if m:
            pats.append({"id": f"P{len(pats) + 1}", "mode": m.group(1), "ic": bool(m.group(2)), "text": m.group(3)})
            continue
        m = re.match(r"^NOT-A-PIN\s+(\S+?):(\d+)\s*(.*)$", s)
        if m:
            nap.append({"tok": m.group(1), "line": int(m.group(2)), "why": m.group(3)})
            continue
        bad.append(s)
    return frames, pats, nap, bad


def main():
    if len(sys.argv) == 1:
        print(__doc__.split("WHY:")[0].strip(), file=sys.stderr)
        return 2
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("kit")
    ap.add_argument("--repo")
    ap.add_argument("--ref")
    ap.add_argument("--tree")
    ap.add_argument("--patterns")
    a = ap.parse_args()
    if not ((a.repo and a.ref) or a.tree) or (a.tree and a.repo):
        print("usage: kit_census.py <kit> (--repo <git dir> --ref <sha> | --tree <dir>) [--patterns <file>]",
              file=sys.stderr)
        return 2
    print(kp.lib_line())
    kit = kp.read(a.kit)
    print(f"KIT {a.kit} sha256 {kp.sha256_file(a.kit)}")
    al = kp.aliases(kit)
    if a.patterns:
        body = [kp.read(a.patterns).split("\n")]
        src = f"--patterns {a.patterns} (sha256 {kp.sha256_file(a.patterns)[:16]})"
    else:
        body = kp.fenced(kit, "CENSUS-PATTERNS")
        src = f"kit block ```CENSUS-PATTERNS ({len(body)} block(s))"
    print(f"PATTERNS FROM: {src}")
    if not body:
        print("NOT-RUN: the kit has no ```CENSUS-PATTERNS block and no --patterns was given; nothing to census")
        return kp.result(NAME, "NOT-RUN")
    frames, pats, nap, bad = parse_block([l for b in body for l in b])
    for b in bad:
        print(f"UNPARSED LINE in the census block: {b!r}")
    if bad:
        print("NOT-RUN: a census line this tool cannot read is a census nobody runs")
        return kp.result(NAME, "NOT-RUN")
    if not pats:
        print("NOT-RUN: the census block holds no PATTERN line")
        return kp.result(NAME, "NOT-RUN")
    print(f"FRAME: {' '.join(frames) if frames else '(whole tree)'}   AT: {a.ref or a.tree}")

    # E rows -> covered (path, line) set
    covered = {}
    for r in kp.etable(kit):
        paths = kp.resolve(r["alias"], al)
        if not paths:
            print(f"NOT-RUN: E row {r['id']} names alias {r['alias']!r}, which the kit does not define")
            return kp.result(NAME, "NOT-RUN")
        if r["kind"] == "A":
            continue
        for p in paths:
            for n in range(r["a"], r["b"] + 1):
                covered.setdefault((p, n), r["id"])
    print(f"E rows naming lines: {len(set(covered.values()))} (R/D rows; A rows name no existing line)")

    try:
        if a.tree:
            files = kp.disk_files(a.tree, frames)
            data = {}
            for p in files:
                with open(os.path.join(a.tree, p), "rb") as f:
                    data[p] = f.read()
        else:
            files = kp.tree_files(a.repo, a.ref, frames)
            data = kp.blobs(a.repo, a.ref, files)
    except Exception as e:  # git could not read: the third state
        print(f"NOT-RUN: {e}", file=sys.stderr)
        return kp.result(NAME, "NOT-RUN")
    if not files:
        print("NOT-RUN: the frame holds 0 files at this ref (a frame that reads nothing is not a census)")
        return kp.result(NAME, "NOT-RUN")

    compiled = []
    for p in pats:
        flags = re.I if p["ic"] else 0
        try:
            rx = re.compile(re.escape(p["text"]) if p["mode"] == "F" else p["text"], flags)
        except re.error as e:
            print(f"NOT-RUN: PATTERN {p['id']} {p['text']!r} is not a valid regex: {e}")
            return kp.result(NAME, "NOT-RUN")
        compiled.append((p, rx))

    hits = []  # (path, line no, pattern id, text)
    for path in files:
        t = kp.text_of(data.get(path))
        if t is None:
            continue
        for n, line in enumerate(t.split("\n"), 1):
            for p, rx in compiled:
                if rx.search(line):
                    hits.append((path, n, p["id"], line.strip()))

    # NOT-A-PIN resolution: alias / repo path / unique suffix among the frame's files
    nap_set, fails = {}, []
    for e in nap:
        cand = kp.resolve(e["tok"], al)
        if not cand:
            suf = [f for f in files if f == e["tok"] or f.endswith("/" + e["tok"])]
            cand = suf if len(suf) == 1 else []
        cand = [c for c in cand if c in files]
        if len(cand) != 1:
            fails.append(f"UNRESOLVED NOT-A-PIN {e['tok']}:{e['line']} (resolves to {len(cand)} files in the frame)")
            continue
        nap_set[(cand[0], e["line"])] = e

    named = 0
    unnamed = []
    print("\n| # | pattern | file:line | named by | text (first 110 chars) |")
    print("|---|---|---|---|---|")
    by_line = {}
    for path, n, pid, text in hits:
        by_line.setdefault((path, n), []).append((pid, text))
    rev = {v: k for k, v in al.items() if not k.endswith("/") and not k.startswith("<")}
    for i, ((path, n), lst) in enumerate(sorted(by_line.items()), 1):
        if (path, n) in covered:
            who = covered[(path, n)]
        elif (path, n) in nap_set:
            who = f"NOT-A-PIN ({nap_set[(path, n)]['why'][:40]})"
        else:
            who = "UNNAMED"
        short = rev.get(path, path)
        pids = ",".join(sorted(set(p for p, _ in lst)))
        print(f"| {i} | {pids} | {short}:{n} | {who} | {lst[0][1][:110]} |")
        if who == "UNNAMED":
            unnamed.append(f"{short}:{n}")
        else:
            named += 1
    for (path, n), e in nap_set.items():
        if (path, n) not in by_line:
            fails.append(f"STALE NOT-A-PIN {e['tok']}:{n} (no PATTERN hits that line at this ref)")

    print("\nper pattern (each pattern's non-empty hit list is its control):")
    zero = []
    for p, _ in compiled:
        c = sum(1 for h in hits if h[2] == p["id"])
        print(f"  {p['id']} {p['mode']}{'i' if p['ic'] else ''} {p['text']!r}: {c} hit line(s)")
        if c == 0:
            zero.append(p["id"])
    print(f"\ncensus: {len(by_line)} hit lines, {named} named, {len(unnamed)} unnamed; files read {len(files)}")
    for u in unnamed:
        print(f"UNNAMED: {u}")
    for f in fails:
        print(f)
    if unnamed or fails:
        return kp.result(NAME, "FAIL")
    if zero:
        print(f"NOT-RUN: pattern(s) {', '.join(zero)} found 0 hits; a zero is a suspect until a control fires")
        return kp.result(NAME, "NOT-RUN")
    return kp.result(NAME, "PASS")


if __name__ == "__main__":
    sys.exit(main())
