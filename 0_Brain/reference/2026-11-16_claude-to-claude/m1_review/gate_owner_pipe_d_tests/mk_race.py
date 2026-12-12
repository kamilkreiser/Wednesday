"""mk_race.py : Q/pr2 (H) and Q/y1r (H + AB-1), compared with h0 before the probe file goes in."""
import subprocess, os, shutil
Q = "/private/tmp/qop"; repo = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files"
H = "8d69cc56b508396fa2e39b3051f38b84a50726ca"; O = "crates/coagent-daemon/src/owner.rs"
old, new = "        if is_ours(id, pid, &look(path)) {\n", "        if is_ours(id, pid, &At::Socket(id)) {\n"
for n in ["pr2", "y1r"]:
    d = f"{Q}/{n}"; os.mkdir(d)
    a = subprocess.run(["git", "-C", repo, "archive", H], capture_output=True, check=True).stdout
    subprocess.run(["tar", "-x", "-C", d], input=a, check=True)
    if n == "y1r":
        s = open(f"{d}/{O}").read(); assert s.count(old) == 1 and s.count(new) == 0
        open(f"{d}/{O}", "w").write(s.replace(old, new))
    r = subprocess.run(["diff", "-r", "--no-dereference", f"{Q}/h0", d], capture_output=True, text=True); print(n, "rc", r.returncode, r.stdout)
    shutil.copyfile(f"{Q}/src/qop_race2.rs", f"{d}/crates/coagent-daemon/tests/qop_race2.rs")
print("cmp", subprocess.run(["cmp", f"{Q}/pr2/crates/coagent-daemon/tests/qop_race2.rs", f"{Q}/y1r/crates/coagent-daemon/tests/qop_race2.rs"]).returncode)
