#!/usr/bin/env python3
"""PAIR-CODE section 5: the comparer (mine; written from the brief and docs/DAEMON.md §3).

Usage: python3 -B compare.py <base.json> <head.json>     -> prints differences, exit 0 iff none
                                                           outside the allowed class

THE MASKING RULE M (one function, applied alike to every reply, ctl stderr, daemon stderr line
and text file before any comparison):
  1. the run's own root path -> <ROOT>
  2. every maximal run of the characters [A-Za-z0-9_+/=-] of length >= 8 that contains a digit
     -> <T>   (key ids, session ids and their 8-hex short forms, mailbox ids, blobs, pins, tokens)
  3. every remaining maximal run of digits and colons holding >= 4 digits, and every digit run
     followed by " ms" -> <D>   (pids, ports, the time of day of a timestamp, durations)
     [CORRECTION M-1, after the base-vs-base noise run: as first written, clause 3 took runs of
     >= 4 digits only, so a timestamp's ":12:49Z" and "stopped 2 ms" differed between two runs of
     ONE build.]
Nothing else is masked: words, error codes, messages, small numbers (counts, seq, 600) compare.

Rules (each reports separately):
  R1 replies   each step's masked reply bytes equal, step by step, the step lists of equal length
               and the same labels and requests (masked);
               [CORRECTION R1-1, after the noise run: the value of a `"reconnects":<n>` field is
               not compared (two runs of the base gave 5 and 6 after the restore: retries while the
               peer restarts are counted by time).]
  R2 exits     each step's ctl exit code and each daemon's exit codes equal;
  R3 stderr    each daemon's masked stderr lines equal as a multiset (log lines of concurrent
               tasks may interleave differently between two runs of one build);
               [CORRECTION R3-1, after the noise run: lines beginning "relay| " (the relay
               child's own log, passed on by its guard) are left out: its last lines before a
               stop are cut at a random point (two runs of the base differed by one such line).
               The relay is compared by the relay differential instead.]
  R4 files     each snapshot: the same relative paths; text files' masked text equal; binary
               files' sizes equal; notes (poll results) equal.
               [CORRECTION R4-1, after the second noise run (four base runs, seed 367524058):
               (a) in session.json the value of `kk1_seen` is not compared (non-empty on the side
               whose first key-exchange message was seen first: a race; base runs gave a/b, b/a);
               (b) the size of `relay-identity.key` is not compared, its presence and kind are
               (base runs gave 569, 569, 570, 568 bytes).]
  R3-2 (RULED by ADDENDUM-3, (a) with one change; the last correction of R3): (1) the two log
               lines "key exchange confirmed by the peer's first frame" and "... by the
               responder's first frame" are compared as one line "key exchange confirmed by <one
               side's first frame>" (which daemon prints which is a race: base runs gave both
               orders; the count per daemon was 2, 2, 1, 1 in every run). (2) the line
               "session link down (relay refused chan.open (unauthorized)); reconnecting" leaves
               the pass/fail multiset and is COUNTED per run and daemon instead (`--count`).
Allowed class, closed: (A1) every difference inside scenario "A1" (`invite_code`/`join_code`:
base `unknown_command`, head RULING 2). Any difference elsewhere is counted.
"""
import collections
import json
import re
import sys

TOKEN = re.compile(r"[A-Za-z0-9_+/=-]{8,}")
DIGITS = re.compile(r"[0-9][0-9:]*[0-9]|[0-9]")
MS = re.compile(r"[0-9]+ ms\b")
RECONNECTS = re.compile(r'"reconnects":[0-9]+')
KK1 = re.compile(r'"kk1_seen":\[[^\]]*\]')
COUNTED_LINE = "session link down (relay refused chan.open (unauthorized)); reconnecting"


def r3_line(l):
    for v in ("key exchange confirmed by the peer's first frame",
              "key exchange confirmed by the responder's first frame"):
        l = l.replace(v, "key exchange confirmed by <one side's first frame>")
    return l


def r3_keep(l):
    return not l.startswith("relay| ") and COUNTED_LINE not in l


def mask(text, root):
    text = text.replace(root, "<ROOT>")
    text = TOKEN.sub(lambda m: "<T>" if any(c.isdigit() for c in m.group(0)) else m.group(0), text)
    text = MS.sub("<D> ms", text)
    return DIGITS.sub(lambda m: "<D>" if sum(c.isdigit() for c in m.group(0)) >= 4 else m.group(0), text)


def compare(base, head):
    diffs = []  # (rule, scenario, where, detail)
    rb, rh = base["root"], head["root"]
    names = sorted(set(base["scenarios"]) | set(head["scenarios"]))
    for sc in names:
        if sc not in base["scenarios"] or sc not in head["scenarios"]:
            diffs.append(("R1", sc, "-", "scenario missing on one side"))
            continue
        B, H = base["scenarios"][sc], head["scenarios"][sc]
        if len(B["steps"]) != len(H["steps"]):
            diffs.append(("R1", sc, "-", f"step count {len(B['steps'])} vs {len(H['steps'])}"))
        for i, (sb, sh) in enumerate(zip(B["steps"], H["steps"])):
            where = f"step {i} {sb.get('label')!r}"
            if sb.get("label") != sh.get("label"):
                diffs.append(("R1", sc, where, f"label {sb.get('label')!r} vs {sh.get('label')!r}"))
                continue
            if "reply" in sb:
                if mask(sb["req"], rb) != mask(sh["req"], rh):
                    diffs.append(("R1", sc, where, "request differs"))
                mb = RECONNECTS.sub('"reconnects":_', mask(sb["reply"], rb))
                mh = RECONNECTS.sub('"reconnects":_', mask(sh["reply"], rh))
                if mb != mh:
                    diffs.append(("R1", sc, where, f"reply\n    base: {mb.strip()[:300]}\n    head: {mh.strip()[:300]}"))
                if mask(sb["ctl_stderr"], rb) != mask(sh["ctl_stderr"], rh):
                    diffs.append(("R3", sc, where, "ctl stderr differs"))
                if sb["rc"] != sh["rc"]:
                    diffs.append(("R2", sc, where, f"ctl exit {sb['rc']} vs {sh['rc']}"))
            elif "note" in sb:
                if sb["note"] != sh["note"]:
                    rule = "R2" if "exit" in sb["label"] else "R4"
                    diffs.append((rule, sc, where, f"note {sb['note']!r} vs {sh['note']!r}"))
            elif "files" in sb:
                fb, fh = sb["files"], sh["files"]
                for dn in sorted(set(fb) | set(fh)):
                    a, b = fb.get(dn, {}), fh.get(dn, {})
                    for rel in sorted(set(a) | set(b)):
                        if rel not in a or rel not in b:
                            diffs.append(("R4", sc, f"{where} {dn}/{rel}", "present on one side only"))
                            continue
                        x, y = a[rel], b[rel]
                        if x["kind"] != y["kind"]:
                            diffs.append(("R4", sc, f"{where} {dn}/{rel}", f"kind {x['kind']} vs {y['kind']}"))
                        elif x["kind"] == "text" and mask(KK1.sub("kk1", x["text"]), rb) != mask(KK1.sub("kk1", y["text"]), rh):
                            diffs.append(("R4", sc, f"{where} {dn}/{rel}", "masked text differs"))
                        elif x["kind"] == "binary" and x["size"] != y["size"] and rel != "relay-identity.key":
                            diffs.append(("R4", sc, f"{where} {dn}/{rel}", f"size {x['size']} vs {y['size']}"))
        if B["exits"] != H["exits"]:
            diffs.append(("R2", sc, "daemon exits", f"{B['exits']} vs {H['exits']}"))
        for dn in sorted(set(B["stderr"]) | set(H["stderr"])):
            cb = collections.Counter(r3_line(mask(l, rb)) for l in B["stderr"].get(dn, []) if r3_keep(l))
            ch = collections.Counter(r3_line(mask(l, rh)) for l in H["stderr"].get(dn, []) if r3_keep(l))
            if cb != ch:
                only_b = list((cb - ch).elements())[:6]
                only_h = list((ch - cb).elements())[:6]
                diffs.append(("R3", sc, f"stderr {dn}", f"only base: {only_b}\n    only head: {only_h}"))
    return diffs


def count_main(paths):
    for f in paths:
        r = json.load(open(f))
        cells = []
        for sc in sorted(r["scenarios"]):
            for dn, ls in sorted(r["scenarios"][sc]["stderr"].items()):
                n = sum(COUNTED_LINE in l for l in ls)
                if n:
                    cells.append(f"{sc}/{dn}={n}")
        print(f"{f.rsplit('/', 1)[-1]} seed {r['seed']}: {', '.join(cells) or 'none'}")


def main():
    if sys.argv[1] == "--count":
        return count_main(sys.argv[2:])
    base = json.load(open(sys.argv[1]))
    head = json.load(open(sys.argv[2]))
    diffs = compare(base, head)
    allowed = [d for d in diffs if d[1] == "A1"]
    counted = [d for d in diffs if d[1] != "A1"]
    steps = sum(len(v["steps"]) for v in base["scenarios"].values())
    print(f"seeds base {base['seed']} head {head['seed']}; scenarios {len(base['scenarios'])}; base steps {steps}")
    for rule in ("R1", "R2", "R3", "R4"):
        print(f"{rule}: counted {sum(1 for d in counted if d[0] == rule)}, allowed A1 {sum(1 for d in allowed if d[0] == rule)}")
    for d in counted:
        print(f"COUNTED {d[0]} {d[1]} {d[2]}: {d[3]}")
    for d in allowed:
        print(f"A1 {d[0]} {d[2]}: {d[3][:200]}")
    print(f"TOTAL counted differences: {len(counted)}")
    sys.exit(0 if not counted else 1)


if __name__ == "__main__":
    main()
