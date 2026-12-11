"""Extract chosen probe cases with unzip, ditto and jar; report whether the library name surfaces. argv: casesdir outdir"""
import os
import subprocess
import sys

CASES, OUT = sys.argv[1], sys.argv[2]
LIB = ("oxpd2" + "lib").encode("ascii")
for case in ("A03_method_differential", "A04_local_sizes_longer_stored", "A05_dir_entry_payload", "L10_empty_deflated_cs0"):
    z = os.path.join(CASES, case, "x.zip")
    for tool in ("unzip", "ditto", "jar", "bsdtar"):
        d = os.path.join(OUT, case, tool)
        os.makedirs(d, exist_ok=False)
        cmd = {"unzip": ["/usr/bin/unzip", "-o", z, "-d", d], "ditto": ["/usr/bin/ditto", "-x", "-k", z, d],
               "jar": ["/usr/bin/jar", "xf", z], "bsdtar": ["/usr/bin/bsdtar", "-xf", z, "-C", d]}[tool]
        r = subprocess.run(cmd, cwd=d, capture_output=True)
        hits, files = 0, 0
        for cur, _, names in os.walk(d):
            for n in names:
                files += 1
                with open(os.path.join(cur, n), "rb") as h:
                    if LIB in h.read().lower():
                        hits += 1
        msg = (r.stdout + r.stderr).decode("latin-1").replace("\n", " ")[:110]
        print("%-32s %-7s rc %d files %d lib-hits %d  %s" % (case, tool, r.returncode, files, hits, msg))
