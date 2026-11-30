"""Builds the input file from rows.py (+ the AE3-2o samples read from the head test file), runs the
probe binary, judges every row against the expectation written before the run, writes a TSV table.
usage: run_probe.py <probe binary> <head tree> <logs dir>"""
import os, re, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from rows import ROWS  # noqa: E402  (my own file, beside this one)

binary, head, logs = sys.argv[1:4]


def rust_str(s):
    return s.replace('\\"', '"').replace("\\\\", "\\")


src = open(os.path.join(head, "crates/coagent-audit/tests/ae3_email.rs"), encoding="utf-8").read()
fn = src[src.index("fn ae3_colon_forms_as_documented"):]
fn = fn[: fn.index("\n}\n")]
block = fn[fn.index('"AE3-2o"'):]
q = r'"((?:[^"\\]|\\.)*)"'
samples = re.findall(r"\(\s*" + q + r",\s*" + q + r",\s*" + q + r",\s*" + q + r",?\s*\)", block)
rows = list(ROWS)
for i, (name, text, addr, want) in enumerate(samples, 1):
    rows.append(("S-3", f"AE3-2o #{i:02d} {name}", rust_str(text), "=" + rust_str(want)))
print("AE3-2o samples read from the head test file:", len(samples))

ids = []
with open(os.path.join(logs, "probe_inputs.tsv"), "w") as f:
    for n, (s, label, text, want) in enumerate(rows, 1):
        rid = f"r{n:03d}"
        ids.append(rid)
        f.write(f"{rid}\t{text.encode().hex()}\n")
out = subprocess.run([binary, os.path.join(logs, "probe_inputs.tsv")], capture_output=True, text=True, check=True).stdout
res = {}
for line in out.splitlines():
    rid, spans, p, r = line.split("\t")
    res[rid] = (spans, bytes.fromhex(p).decode(), bytes.fromhex(r).decode())
assert sorted(res) == sorted(ids), "a row is missing from the probe output"

bad = 0
with open(os.path.join(logs, "probe_rows.tsv"), "w") as f:
    f.write("row\tsentence\tlabel\tinput\tspans\tpreview\tanswer\texpected\tas expected\n")
    for rid, (s, label, text, want) in zip(ids, rows):
        spans, p, r = res[rid]
        if spans == "" and p == text:
            ans = "kept"
        elif spans and p != text:
            ans = "masked"
        elif spans == "" and p != text:
            ans = "masked-by-another-rule"
        else:
            ans = "span-but-preview-unchanged"
        if want.startswith("="):
            ok = p == want[1:]
        elif want == "kept":
            ok = ans == "kept"
        else:
            ok = ans in ("masked", "masked-by-another-rule")
        bad += not ok
        f.write("\t".join([rid, s, label, repr(text), spans or "-", repr(p), ans, repr(want), "yes" if ok else "NO"]) + "\n")
print("rows:", len(rows), "not as expected:", bad)
for line in open(os.path.join(logs, "probe_rows.tsv")):
    c = line.rstrip("\n").split("\t")
    print(f"{c[0]} {c[1]:5} {c[6]:22} {c[8]:3} {c[2]} | {c[3]} -> {c[5]} [{c[4]}]")
