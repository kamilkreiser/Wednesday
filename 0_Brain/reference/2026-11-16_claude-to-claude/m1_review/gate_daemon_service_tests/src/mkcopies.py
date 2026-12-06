#!/usr/bin/env python3
"""Make each plant / mutant copy: git archive of the head + ONE edit; diff -r kept."""
import subprocess, sys, os

Q = "/private/tmp/qa-ds-44f38e"
H = "33b6c12a6f381f27a660978216197a40717cb49d"
ENG = "crates/coagent-daemon/src/engine.rs"
IPC = "crates/coagent-daemon/src/ipc.rs"
MAIN = "crates/coagent-daemon/src/main.rs"

BLOCK_START = "        if matches!(r.cmd, Command::Shutdown) {\n"
SAVE_FAILED = """        if changes_state && self.save_failed && self.flush().is_err() {
            let _ = r.reply.send(Response::err(
                id,
                code::NOT_SAVED,
                "state could not be saved",
            ));
            return;
        }
"""


def block_move(s):
    """M-5 / PL-2: the whole `if matches!(r.cmd, Command::Shutdown) { ... }` block (with its comment
    lines just above it left in place) moved to just after the save_failed refusal block."""
    i = s.index(BLOCK_START)
    j = s.index("\n        }\n", i) + len("\n        }\n")
    block = s[i:j]
    assert block.count("return;") == 1, block
    s2 = s[:i] + s[j:]
    k = s2.index(SAVE_FAILED) + len(SAVE_FAILED)
    return s2[:k] + block + s2[k:]


EDITS = {
    "pl1": (IPC, lambda s: rep(s, '"shutdown" => need_none(&raw.args).map(|_| Command::Shutdown)?,', '"shutdown" => Command::Shutdown,')),
    "pl2": (ENG, block_move),
    "pl3": (IPC, lambda s: rep(s, '"end" => need_none(&raw.args).map(|_| Command::End)?,', '"end" => need_none(&raw.args).map(|_| Command::Shutdown)?,')),
    "m1": (ENG, lambda s: rep(s, "                self.quit = true;\n            }\n            return;\n        }\n", "            }\n            return;\n        }\n", 1)),
    "m2": (ENG, lambda s: rep(s, BLOCK_START, BLOCK_START + "            let _ = self.cmd_end(r.id).await;\n")),
    "m3": (ENG, lambda s: rep(s, '            log!("shutdown requested; stopping");\n', '            log!("shutdown requested; stopping");\n            let _ = self.audit.seal_command(0, &self.id, true);\n')),
    "m4": (MAIN, lambda s: rep(s, "        return Some(Duration::MAX);", "        return Some(Duration::from_secs(1));")),
    "m5": (ENG, block_move),
    "m6": (ENG, lambda s: rep(s, '            let _ = r.reply.send(Response::ok(r.id, json!({"stopping": true})));\n', "")),
}


def rep(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a))
    return s.replace(a, b)


for name in sys.argv[1:]:
    d = os.path.join(Q, name)
    os.makedirs(d)
    subprocess.run("git -C %s/gho archive %s | tar -x -C %s" % (Q, H, d), shell=True, check=True)
    path, fn = EDITS[name]
    p = os.path.join(d, path)
    s = open(p).read()
    s2 = fn(s)
    assert s2 != s
    open(p, "w").write(s2)
    r = subprocess.run(["diff", "-r", os.path.join(Q, "h"), d], capture_output=True, text=True)
    open(os.path.join(Q, "logs", "diff_%s.txt" % name), "w").write(r.stdout)
    print("== %s (diff -r Q/h Q/%s):\n%s" % (name, name, r.stdout))
