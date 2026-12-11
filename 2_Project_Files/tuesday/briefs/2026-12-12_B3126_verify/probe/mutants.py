"""Red-first and six mutants against a copy of the head's build folder. argv: head_build base_guard workdir"""
import os
import re
import shutil
import subprocess
import sys

HEAD, BASE_GUARD, WORK = sys.argv[1:4]
COPY = os.path.join(WORK, "build")
shutil.copytree(HEAD, COPY)
RG = os.path.join(COPY, "release_guard.py")
ORIG = open(RG, "rb").read()


def run(label):
    r = subprocess.run([sys.executable, "-I", "-m", "unittest", "discover", "-s", os.path.join(COPY, "tests"), "-p", "test_release_guard.py"],
                       capture_output=True, text=True)
    out = r.stderr
    ran = re.findall(r"^Ran (\d+)", out, re.M)
    tail = out.strip().splitlines()[-1]
    reds = sorted(set(re.findall(r"^(?:FAIL|ERROR): (\S+)", out, re.M)))
    minus = set(); plus = set()
    for line in out.splitlines():
        for n in re.findall(r"GUARD: G3 ([a-z0-9]+)\.zip!", line):
            if line.startswith("-"): minus.add(n)
            if line.startswith("+"): plus.add(n)
    missing = sorted(plus - minus) if reds else []
    first = [l for l in out.splitlines() if l.startswith("AssertionError")]
    print("%-18s Ran %s %s reds=%s missing=%s %s" % (label, ran, tail, reds, missing, [f[:90] for f in first]))


MUTANTS = {
    "mNoStreamCheck": ("                if not member_stream_ends(data, member):\n", "                if False:\n"),
    "mStoredLax": ("        return member.compress_size == member.file_size\n", "        return True\n"),
    "mNoUnused": (" and d.eof and not d.unused_data", " and d.eof"),
    "mNoEof": (" and d.eof and not d.unused_data", " and not d.unused_data"),
    "mNoLength": ("return len(out) == member.file_size and d.eof", "return d.eof"),
    "mOtherMethodsRead": ("        return len(out) == member.file_size and d.eof and not d.unused_data\n    return False\n",
                          "        return len(out) == member.file_size and d.eof and not d.unused_data\n    return True\n"),
}
run("head")
shutil.copyfile(BASE_GUARD, RG)
run("red-first(base RG)")
for name, (old, new) in MUTANTS.items():
    text = ORIG.decode()
    assert text.count(old) == 1, name
    open(RG, "w").write(text.replace(old, new))
    run(name)
open(RG, "wb").write(ORIG)
assert open(RG, "rb").read() == ORIG
run("restored")
