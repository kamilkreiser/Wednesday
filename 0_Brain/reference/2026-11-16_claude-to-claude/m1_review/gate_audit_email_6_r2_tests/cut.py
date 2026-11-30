"""Is any 'hidden in the preview' case only the preview's 3-line / 240-character cut? And which
context words stand in the hidden cases' inputs."""
import subprocess, sys, collections
probe, pool = sys.argv[1:3]
texts = [bytes.fromhex(l).decode() for l in open(pool).read().split()]
out = subprocess.run([probe, pool], capture_output=True, text=True, check=True).stdout.split("\n")[:-1]
cut = both = 0
for t, line in zip(texts, out):
    pv, sp, rd = line.split("\t")
    pv, rd = bytes.fromhex(pv).decode(), bytes.fromhex(rd).decode()
    cut += pv != rd
    both += "git@" in rd and "git@" not in pv
print(f"inputs {len(texts)}; preview differs from redact (cut) {cut}; `git@` in redact but not in preview {both}")
print("longest input", max(map(len, texts)), "chars; most newlines", max(t.count(chr(10)) for t in texts))
