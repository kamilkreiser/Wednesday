"""Make each plant/mutant copy: git archive H into Q/<name>, apply ONE edit, verify it applied once."""
import os, subprocess, sys
Q = "/private/tmp/qa-pr-f84b5f"; H = "9f731965eda4b252fa50ff93f4fca64778a9ba5c"
S = "apps/desktop/src-tauri/src/"
LINE = '// std::fs::create_dir("y")\n'

def archive(name):
    d = Q + "/" + name
    os.makedirs(d)
    a = subprocess.run(["git", "-C", Q + "/gho", "archive", H], capture_output=True, check=True).stdout
    subprocess.run(["tar", "-x", "-C", d], input=a, check=True)
    return d

def replace_once(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert s.count(old) >= 1, (path, old)
    s2 = s.replace(old, new, 1)
    assert s2 != s
    open(path, "w", encoding="utf-8").write(s2)

def append(path, text):
    s = open(path, encoding="utf-8").read()
    open(path, "w", encoding="utf-8").write(s + ("" if s.endswith("\n") else "\n") + text)

edits = {
    "p1": lambda d: (os.makedirs(d + "/" + S + "plugins"), open(d + "/" + S + "plugins/x.rs", "w").write(LINE)),
    "p2": lambda d: open(d + "/" + S + "plugin_x.rs", "w").write(LINE),
    "p3": lambda d: append(d + "/" + S + "client.rs", LINE),
    "p4": lambda d: append(d + "/" + S + "plugin/checks.rs", '// std::process::Command::new("x")\n'),
    "p5": lambda d: append(d + "/" + S + "plugin/checks.rs", '// std::fs::remove_dir_all("x")\n'),
    "m1": lambda d: replace_once(d + "/" + S + "plugin/escape.rs", "            ' '..='~' => out.push(c),\n",
                                 "            ' '..='~' => out.push(c),\n            c if !c.is_ascii() => out.push(c),\n"),
    "m2": lambda d: replace_once(d + "/apps/desktop/templates/mac/hooks/hooks.json.tmpl",
                                 '            "timeout": 30,\n            "onFailure": "block"\n',
                                 '            "onFailure": "block",\n            "timeout": 30\n'),
    "m3": lambda d: replace_once(d + "/" + S + "plugin/checks.rs", "    let forms = spellings(plugin_dir);\n",
                                 "    let forms = vec![fold(&plugin_dir.to_string_lossy())];\n"),
    "m4": lambda d: replace_once(d + "/" + S + "plugin/checks.rs", "        match std::fs::symlink_metadata(&cur) {\n",
                                 "        match std::fs::metadata(&cur) {\n"),
    "m5": lambda d: replace_once(d + "/" + S + "plugin/mod.rs",
                                 "            PC_MANIFEST.as_bytes().to_vec(),\n        ),\n",
                                 "            PC_MANIFEST.as_bytes().to_vec(),\n        ),\n        (\"hooks/hooks.json\", fill(MAC_HOOKS, bin_dir, data_dir)),\n"),
    "m6": lambda d: replace_once(d + "/" + S + "plugin/checks.rs", "            if p.contains(MAC_GLOB) {\n",
                                 "            if false && p.contains(MAC_GLOB) {\n"),
    "m7": lambda d: replace_once(d + "/" + S + "plugin/write.rs", "        clean_up(&made);\n", "        let _ = &made;\n"),
    "m8": lambda d: replace_once(d + "/" + S + "plugin/launch.rs", "    if os == Os::Windows && opts.pc_skip_permissions {\n",
                                 "    if os == Os::Windows {\n"),
}
for name in sys.argv[1:]:
    if name == "m3x":
        d = archive("m3x"); edits["m3"](d)
        import shutil; shutil.copy(Q + "/src/qa_pr_render.rs", d + "/apps/desktop/src-tauri/tests/qa_pr_render.rs")
    else:
        d = archive(name); edits[name](d)
    r = subprocess.run(["diff", "-r", Q + "/h/apps", d + "/apps"], capture_output=True, text=True)
    open(Q + "/logs/diff_" + name + ".txt", "w").write(r.stdout)
    print(name, "diff lines:", len(r.stdout.splitlines()))
