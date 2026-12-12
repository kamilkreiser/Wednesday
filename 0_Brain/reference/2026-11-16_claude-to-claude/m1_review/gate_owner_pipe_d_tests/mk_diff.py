import subprocess, os, shutil
Q = "/private/tmp/qop"; repo = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files"
H = "8d69cc56b508396fa2e39b3051f38b84a50726ca"; B = "1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac"
MAIN = "crates/coagent-daemon/src/main.rs"; T = "crates/coagent-daemon/tests/qop_diff.rs"
os.mkdir(f"{Q}/out")
PL = {"pl1": ("    let _owner = owner_dir.as_deref().map(coagent_daemon::owner::start);\n", "    let _owner = Some(coagent_daemon::owner::start(&cfg.data_dir));\n"),
      "pl2": ("    let _owner = owner_dir.as_deref().map(coagent_daemon::owner::start);\n", "    let _owner = owner_dir.as_deref().map(coagent_daemon::owner::start);\n    if _owner.is_none() {\n        coagent_daemon::log!(\"owner channel: off\");\n    }\n")}
for n, s, ref in [("dh", H, "h0"), ("db", B, "b"), ("pl1", H, "h0"), ("pl2", H, "h0")]:
    d = f"{Q}/{n}"; os.mkdir(d)
    subprocess.run(["tar", "-x", "-C", d], input=subprocess.run(["git", "-C", repo, "archive", s], capture_output=True, check=True).stdout, check=True)
    if n in PL:
        o, w = PL[n]; t = open(f"{d}/{MAIN}").read(); assert t.count(o) == 1; open(f"{d}/{MAIN}", "w").write(t.replace(o, w)); print(n, "anchor 1")
    r = subprocess.run(["diff", "-r", "--no-dereference", f"{Q}/{ref}", d], capture_output=True, text=True); print(f"== {n} against {ref}: rc {r.returncode}\n{r.stdout}")
    shutil.copyfile(f"{Q}/src/qop_diff.rs", f"{d}/{T}")
for n in ["dh", "pl1", "pl2"]: print("cmp db", n, subprocess.run(["cmp", f"{Q}/db/{T}", f"{Q}/{n}/{T}"]).returncode)
