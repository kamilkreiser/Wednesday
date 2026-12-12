import subprocess, os, shutil, sys
Q = "/private/tmp/qop"; repo = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files"
H = "8d69cc56b508396fa2e39b3051f38b84a50726ca"
O = "crates/coagent-daemon/src/owner.rs"; T = "crates/coagent-daemon/tests/"
def mk(name):
    d = f"{Q}/{name}"; os.mkdir(d)
    a = subprocess.run(["git", "-C", repo, "archive", H], capture_output=True, check=True).stdout
    subprocess.run(["tar", "-x", "-C", d], input=a, check=True); return d
M = {
 "y0": ("AB-0", "            && matches!(again, At::Socket(id) if *id == first)\n", "", 0),
 "y1": ("AB-1", "        if is_ours(id, pid, &look(path)) {\n", "        if is_ours(id, pid, &At::Socket(id)) {\n", 0),
 "y2": ("AB-2", "            sh.busy_since.store(now, Ordering::SeqCst);\n", "            if hello {\n                sh.busy_since.store(now, Ordering::SeqCst);\n            }\n", 1),
 "y3": ("AB-3 = MY-2", "                    missing = None;\n", "", 0),
 "y4": ("AB-4", "        spawn(\"owner-clock\", CloseReason::SocketNotConfirmed, move || {\n", "        let _ = rt.clone().spawn(async move {\n", 0),
 "y5": ("MY-1", "    if nonce != boot_nonce {\n", "    if nonce.len() != boot_nonce.len() {\n", 0),
 "y6": ("MY-3", "        let b = std::thread::Builder::new().name(name.into());\n", "        if name == \"owner-write\" {\n            Handle::current().spawn(async move { f() });\n            return;\n        }\n        let b = std::thread::Builder::new().name(name.into());\n", 1),
}
def diff(n):
    r = subprocess.run(["diff", "-r", "--no-dereference", f"{Q}/h0", f"{Q}/{n}"], capture_output=True, text=True)
    print(f"== {n}: diff -r h0 {n}: rc {r.returncode}\n{r.stdout}")
for n, (lab, old, new, after) in M.items():
    d = mk(n); src = open(f"{Q}/h/{O}").read(); assert src == open(f"{d}/{O}").read()
    assert src.count(old) == 1 and (src + old).count(old) == 2, n
    s = src.replace(old, new); open(f"{d}/{O}", "w").write(s)
    print(f"{n} {lab}: line {src[:src.find(old)].count(chr(10))+1}; anchor 1 (doubled 2); after: old {s.count(old)}, new {s.count(new) if new else '-'}")
    assert s.count(old) == after; diff(n)
    shutil.copyfile(f"{Q}/src/qop_probe.rs", f"{d}/{T}qop_probe.rs")
d = mk("y-inline"); diff("y-inline")
d = mk("pr"); diff("pr"); shutil.copyfile(f"{Q}/src/qop_probe.rs", f"{d}/{T}qop_probe.rs")
