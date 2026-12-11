#!/usr/bin/env python3
"""receipt_verify.py: a checker's receipt against its kit and the tracked tools, by program (design B3059 2c and 2f; B3066).

A BARE CALL (no arguments) prints this usage and exits 2. It never writes anything.
  python3 -I receipt_verify.py <receipt.md> <kit.md> [--tools-dir <dir>] [--pool-sha <sha>] [--stamp-brief <file>]

WHY: design 2f. The coordinator's audit of every receipt is mechanical first: the receipt must be about THIS kit as it
is now, name every instrument, pin every tool to its tracked sha, carry a control beside every zero, print clocks as
`date` prints them, and end in a legal CHECK line. A receipt that fails any of these is not read further.

CHECKS (each prints OK or FAIL with the line; NOT-RUN where a fact cannot be read)
  header     `# CHECK RECEIPT <B> for <kit file name>` (the name must be the kit's), CHECKER/MODEL/KIND (KC|MC),
             KIT-SHA256-START, KIT-SHA256-END, KIT-LINES-READ, BASE, DRAFTING-BASE, TOOLS (KC), STARTED, ENDED.
  kit sha    START = END = sha256 of the kit now (64 hex each).
  lines      KIT-LINES-READ `<n> of <m>`: m = the kit's line count (wc -l), n = m.
  items      KC: every item of K1 K2a K2b K3 K4 K5 K6a K6b K7 K9 K11 K12 K13 K14 K15a K15b K16a K16b K18 K19 K20 K21
             has a table row or a `NOT-RUN: <item>:` line (a row's Item may join items: `K5/K20`). MC: K6c.
  rows       every row has 7 cells; a verdict PASS/FAIL row names an instrument (not empty, not `-`, not `(not run)`);
             a row with no instrument counts as NOT-RUN, so a PASS claimed there is FAIL.
  controls   a PASS row whose Printed cell holds a zero (a standalone 0, `none`, `empty`) has a Control cell that says
             FIRED or names what fired (not empty, not `-`).
  tools      each `TOOLS: <path> sha256 <16 hex>`: the file's sha256 prefix now equals the line AND equals the blob
             tracked at HEAD in its git repo (DIFFER = FAIL; UNTRACKED = NOT-RUN); every tools/*.py|*.sh an M row's
             instrument runs has a TOOLS line.
  clocks     STARTED, ENDED and the BASE `printed at` value read like `date` output (`Fri 11 Dec 2026 17:33:43 AEDT`);
             no CLOCK_X typed clock anywhere (the pattern is read from stamp_brief.py, one source).
  words      no "Tuesday read" / "Tuesday checked" / "by Tuesday" in the receipt (a checker never attests as Tuesday).
  pool       with --pool-sha: a `POOL <tag> <sha>` line with that sha.
  last line  exactly `CHECK <B>: PASS`, `CHECK <B>: FAIL <items>` or `CHECK <B>: STOPPED <reason>`, B = the header's.
             PASS with any FAIL row, NOT-RUN row or NOT-RUN line is FAIL (NOT-RUN is never folded into PASS);
             FAIL <items> must name every FAIL row's item.
PRINTED FOR THE COORDINATOR: the NOT-RUN lines, the PROPOSALS, and AUDIT-PICK (first hex of the kit's sha256 mod 3:
0 = in the 1-in-3 sample; the pilot audits 100%).
RESULT: rc 1 FAIL on any FAIL; else rc 3 NOT-RUN on any NOT-RUN check; else rc 0 PASS. rc 2 usage.
Arms: tests/receipt_verify_arms.sh.
"""
import argparse, hashlib, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import kitparse as kp  # noqa: E402

NAME = "receipt_verify"
HERE = os.path.dirname(os.path.realpath(__file__))
KC_ITEMS = "K1 K2a K2b K3 K4 K5 K6a K6b K7 K9 K11 K12 K13 K14 K15a K15b K16a K16b K18 K19 K20 K21".split()
MC_ITEMS = ["K6c"]
DATE = re.compile(r"^[A-Z][a-z]{2} +\d{1,2} [A-Z][a-z]{2} \d{4} \d{2}:\d{2}:\d{2} [A-Z]{2,5}$")
ZERO = re.compile(r"(?<![\w.:/-])0(?![\w.:/-])|\bnone\b|\bempty\b", re.I)


def cells(line):
    parts = re.split(r"(?<!\\)\|", line.strip())
    return [p.strip().replace("\\|", "|") for p in parts[1:-1]]


def main():
    if len(sys.argv) == 1:
        print(__doc__.split("WHY:")[0].strip(), file=sys.stderr)
        return 2
    ap = argparse.ArgumentParser()
    ap.add_argument("receipt")
    ap.add_argument("kit")
    ap.add_argument("--tools-dir", default=HERE)
    ap.add_argument("--pool-sha")
    ap.add_argument("--stamp-brief", default=os.path.join(HERE, "stamp_brief.py"))
    a = ap.parse_args()
    print(kp.lib_line())
    for f in (a.receipt, a.kit):
        if not os.path.isfile(f):
            print(f"NOT-RUN: no file {f}")
            return kp.result(NAME, "NOT-RUN")
    rec = kp.read(a.receipt)
    lines = rec.rstrip("\n").split("\n")
    kit_sha = kp.sha256_file(a.kit)
    with open(a.kit, "rb") as fh:
        kit_wc = fh.read().count(b"\n")
    print(f"KIT {a.kit} sha256 {kit_sha} lines {kit_wc}")
    print(f"RECEIPT {a.receipt} sha256 {kp.sha256_file(a.receipt)} lines {len(lines)}")
    fails, notrun = [], []

    def bad(msg):
        fails.append(msg); print(f"FAIL: {msg}")

    def ok(msg):
        print(f"OK {msg}")

    def field(key):
        m = re.search(r"^%s:?\s*(.*)$" % re.escape(key), rec, re.M)
        return m.group(1).strip() if m else None

    # header
    m = re.match(r"^# CHECK RECEIPT (\S+) for (.+?)\s*$", lines[0]) if lines else None
    b = m.group(1) if m else None
    if not m:
        bad("first line is not `# CHECK RECEIPT <B> for <kit file name>`")
    elif m.group(2) != os.path.basename(a.kit):
        bad(f"header names kit '{m.group(2)}', the kit is '{os.path.basename(a.kit)}'")
    else:
        ok(f"header: receipt {b} for {m.group(2)}")
    hdr = field("CHECKER")
    kind = re.search(r"KIND:\s*(KC|MC)\b", hdr or "")
    if not hdr or not re.search(r"MODEL:\s*\S", hdr) or not kind:
        bad("CHECKER line lacks `CHECKER: <id> | MODEL: <id> | KIND: KC|MC`")
    kind = kind.group(1) if kind else "KC"
    for key in ("KIT-SHA256-START", "KIT-SHA256-END", "KIT-LINES-READ", "BASE", "DRAFTING-BASE", "STARTED"):
        if field(key) is None:
            bad(f"no {key} line")
    # kit sha
    for key in ("KIT-SHA256-START", "KIT-SHA256-END"):
        v = field(key)
        h = re.match(r"([0-9a-f]{64})\b", v or "")
        if v is None:
            continue
        if not h:
            bad(f"{key} is not 64 hex: {v[:70]}")
        elif h.group(1) != kit_sha:
            bad(f"{key} {h.group(1)[:16]}... differs from the kit now {kit_sha[:16]}...")
        else:
            ok(f"{key} = the kit now")
    # lines
    v = field("KIT-LINES-READ")
    lm = re.match(r"(\d+)\s+of\s+(?:<?wc -l\s*)?(\d+)", v or "")
    if v is not None:
        if not lm:
            bad(f"KIT-LINES-READ is not `<n> of <m>`: {v[:60]}")
        elif int(lm.group(2)) != kit_wc or int(lm.group(1)) != kit_wc:
            bad(f"KIT-LINES-READ {lm.group(1)} of {lm.group(2)}; the kit has {kit_wc} lines (wc -l)")
        else:
            ok(f"KIT-LINES-READ {kit_wc} of {kit_wc}")
    # rows
    rows = []
    for i, l in enumerate(lines, 1):
        if re.match(r"^\|\s*K\d", l):
            c = cells(l)
            if len(c) != 7:
                bad(f"line {i}: a row with {len(c)} cells, not 7")
                continue
            rows.append((i, c))
    nr_lines = [(i, l) for i, l in enumerate(lines, 1) if l.startswith("NOT-RUN:")]
    print(f"rows {len(rows)}, NOT-RUN lines {len(nr_lines)}")
    covered = set()
    for _, c in rows:
        covered.update(x.strip() for x in c[0].split("/"))
    for _, l in nr_lines:
        mm = re.match(r"NOT-RUN:\s*([K\d\w/ ,]+?):", l)
        if mm:
            covered.update(x.strip() for x in re.split(r"[/, ]+", mm.group(1)) if x.strip())
    need = MC_ITEMS if kind == "MC" else KC_ITEMS
    miss = [k for k in need if k not in covered]
    if miss:
        bad(f"items with no row and no NOT-RUN line ({kind}): {' '.join(miss)}")
    else:
        ok(f"every {kind} item has a row or a NOT-RUN line ({len(need)})")
    fail_items, nr_rows = [], 0
    used_tools = set()
    for i, c in rows:
        item, cls, inst, rc, printed, ctl, verdict = c
        v = verdict.split()[0].upper() if verdict else ""
        no_inst = inst in ("", "-", "(not run)")
        if v in ("PASS", "FAIL") and no_inst:
            bad(f"line {i} {item}: verdict {v} with no instrument (a row with no instrument counts as NOT-RUN)")
        if v == "FAIL":
            fail_items.append(item)
        elif v != "PASS":
            nr_rows += 1
        if v == "PASS" and ZERO.search(printed) and ctl in ("", "-"):
            bad(f"line {i} {item}: a zero ('{ZERO.search(printed).group(0)}' in the printed text) with no control")
        if cls.startswith("M"):
            for t in re.findall(r"[\w./-]*tools/([\w.-]+\.(?:py|sh))\b", inst):
                used_tools.add(t)
    # tools
    tool_lines = [l for l in lines if l.startswith("TOOLS:")]
    pinned = set()
    for l in tool_lines:
        tm = re.match(r"TOOLS:\s*(\S+)\s+sha256\s+([0-9a-f]{16})\b", l)
        if not tm:
            bad(f"TOOLS line not `TOOLS: <path> sha256 <16 hex>`: {l[:90]}")
            continue
        p, pref = tm.group(1), tm.group(2)
        pinned.add(os.path.basename(p))
        f = p if os.path.isabs(p) else os.path.join(a.tools_dir, p)
        if not os.path.isfile(f):
            bad(f"TOOLS {p}: no such file")
            continue
        cur = kp.sha256_file(f)
        if cur[:16] != pref:
            bad(f"TOOLS {p}: receipt {pref}, the file now {cur[:16]}")
            continue
        d = os.path.dirname(os.path.realpath(f))
        top = subprocess.run(["git", "-C", d, "rev-parse", "--show-toplevel"], capture_output=True, text=True)
        if top.returncode != 0:
            notrun.append(f"TOOLS {p}: not in a git repo"); print(f"NOT-RUN: TOOLS {p}: not in a git repo")
            continue
        rel = os.path.relpath(os.path.realpath(f), top.stdout.strip())
        rc, out, err = kp.git(top.stdout.strip(), "show", f"HEAD:{rel}")
        if rc != 0:
            notrun.append(f"TOOLS {p}: untracked"); print(f"NOT-RUN: TOOLS {rel} is not tracked at HEAD (UNTRACKED)")
            continue
        tr = hashlib.sha256(out).hexdigest()
        if tr[:16] != pref:
            bad(f"TOOLS {rel}: receipt and file {pref}, tracked at HEAD {tr[:16]} (someone's copy)")
        else:
            ok(f"TOOLS {rel} {pref} = tracked")
    if kind == "KC" and not tool_lines:
        bad("no TOOLS line (a KC receipt runs the scripts)")
    for t in sorted(used_tools - pinned):
        bad(f"an M row runs tools/{t} but no TOOLS line pins it")
    # clocks
    for key in ("STARTED", "ENDED"):
        mm = re.search(r"%s:\s*(.+?)(?:\s{2,}|$)" % key, rec, re.M)
        if mm is None:
            if key == "ENDED":
                bad("no ENDED value")
            continue
        if not DATE.match(mm.group(1).strip()):
            bad(f"{key} '{mm.group(1).strip()}' is not `date` output")
        else:
            ok(f"{key} {mm.group(1).strip()}")
    bm = re.search(r"printed at ([^)]+)\)", field("BASE") or "")
    if field("BASE") is not None:
        if not bm or not DATE.match(bm.group(1).strip()):
            bad(f"BASE line has no `printed at <date output>`: {(field('BASE') or '')[:90]}")
        if not re.search(r"\b[0-9a-f]{40}\b", field("BASE") or ""):
            bad("BASE line has no sha40")
    cm = re.search(r'^CLOCK_X\s*=\s*re\.compile\(r"([^"]+)"\)', kp.read(a.stamp_brief), re.M) \
        if os.path.isfile(a.stamp_brief) else None
    if not cm or not re.search(cm.group(1), "08:2x"):
        notrun.append("CLOCK_X unreadable"); print(f"NOT-RUN: CLOCK_X not read from {a.stamp_brief} (or its control did not fire)")
    else:
        tc = [(i, l) for i, l in enumerate(lines, 1) if re.search(cm.group(1), l)]
        for i, l in tc:
            bad(f"typed clock line {i}: {l.strip()[:90]}")
        if not tc:
            ok("no typed clock (CLOCK_X from stamp_brief.py; control '08:2x' FIRED)")
    # words
    for i, l in enumerate(lines, 1):
        if re.search(r"\bTuesday (read|checked)\b|\bby Tuesday\b", l):
            bad(f"line {i} attests as Tuesday: {l.strip()[:90]}")
    # pool
    if a.pool_sha:
        pm = re.search(r"^POOL\s+\S+\s+([0-9a-f]{7,40})\b", rec, re.M)
        if not pm or not (a.pool_sha.startswith(pm.group(1)) or pm.group(1).startswith(a.pool_sha)):
            bad(f"POOL sha {'absent' if not pm else pm.group(1)} is not the commission's {a.pool_sha}")
        else:
            ok(f"POOL {pm.group(1)}")
    # last line
    last = lines[-1].strip() if lines else ""
    lm2 = re.match(r"^CHECK (\S+): (PASS|FAIL (.+)|STOPPED (.+))$", last)
    if not lm2:
        bad(f"last line is not a legal CHECK line: {last[:90]!r}")
    else:
        if b and lm2.group(1) != b:
            bad(f"last line names {lm2.group(1)}, the header {b}")
        if lm2.group(2) == "PASS" and (fail_items or nr_rows or nr_lines):
            bad(f"CHECK PASS with {len(fail_items)} FAIL row(s), {nr_rows} NOT-RUN row(s), {len(nr_lines)} NOT-RUN line(s)")
        if lm2.group(3):
            named = set(re.split(r"[\s,/]+", lm2.group(3)))
            for it in fail_items:
                if not set(it.split("/")) & named:
                    bad(f"FAIL row {it} is not named on the CHECK FAIL line")
        if not fails:
            ok(f"last line: {last}")
    # for the coordinator
    for i, l in nr_lines:
        print(f"READ (NOT-RUN) line {i}: {l[:150]}")
    pi = next((i for i, l in enumerate(lines) if l.startswith("PROPOSALS")), None)
    if pi is not None:
        for l in lines[pi + 1:]:
            if not l.startswith("- "):
                break
            print(f"READ (PROPOSAL): {l[:150]}")
    print(f"AUDIT-PICK: kit sha256 first hex {kit_sha[0]} -> {int(kit_sha[0], 16) % 3} "
          f"({'in' if int(kit_sha[0], 16) % 3 == 0 else 'not in'} the 1-in-3 sample; the pilot audits 100%)")
    print(f"checks: FAIL {len(fails)}, NOT-RUN {len(notrun)}")
    if fails:
        return kp.result(NAME, "FAIL")
    return kp.result(NAME, "NOT-RUN" if notrun else "PASS")


if __name__ == "__main__":
    sys.exit(main())
