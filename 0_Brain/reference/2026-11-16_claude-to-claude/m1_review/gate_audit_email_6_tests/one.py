"""One input through my probe, readably.  usage: one.py '<input>' ['<input>' ...]"""
import subprocess, sys

PROBE = ("/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/target/qae6-fd2100/"
         "t-probe/debug/examples/qae6_probe")
inputs = sys.argv[1:]
data = "".join(f"{i}\t{t.encode().hex()}\n" for i, t in enumerate(inputs))
out = subprocess.run([PROBE, "/dev/stdin"], input=data, capture_output=True, text=True, check=True).stdout
for line, text in zip(out.splitlines(), inputs):
    _, spans, p, _r = line.split("\t")
    print(f"{text!r} -> preview {bytes.fromhex(p).decode()!r}  email spans [{spans or '-'}]")
