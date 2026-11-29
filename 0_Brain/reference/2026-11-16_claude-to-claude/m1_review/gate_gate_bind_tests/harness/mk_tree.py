#!/usr/bin/env python3
"""Make one planted tree: `git archive 32d42e0` from gho + ONE edit (old text must occur exactly once),
the check's harness copied in, every .rs touched, the diff saved. usage: python3 -B mk_tree.py <name>"""
import os, subprocess, sys, time

W = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgb/5145c1"
EVID = "/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_gate_bind_tests/mutants"
G = "crates/coagent-daemon/src/gate.rs"
M = "crates/coagent-mcp/src/main.rs"
I = "crates/coagent-daemon/src/ipc.rs"

PLANTS = {
    # PL-1: `consume` ignores the id (any read with a live witness releases).
    "pl1": (G, """        let named = match (call, slot.as_ref()) {
            (Some(c), Some(w)) => bounded(c) && c.as_bytes() == w.call.as_bytes(),
            _ => false,
        };""", """        let _ = call;
        let named = true; // PLANT PL-1: consume ignores the id"""),
    # PL-2: the id is checked, but the taint goes to the newest (most recently used) state's session.
    "pl2": (G, """        Some(Consumed {
            tool,
            cc_session: w.cc_session,
        })
    }

    /// Mark the witnessed Claude Code session tainted""", """        // PLANT PL-2: the taint goes to the most recently used policy state's session
        let newest = self
            .states
            .iter()
            .max_by_key(|(_, _, u)| *u)
            .map(|(s, _, _)| s.clone())
            .unwrap_or(w.cc_session);
        Some(Consumed {
            tool,
            cc_session: newest,
        })
    }

    /// Mark the witnessed Claude Code session tainted"""),
    # PL-3: coagent-mcp sends a fixed id.
    "pl3": (M, """    params
        .get("_meta")
        .and_then(|m| m.get("claudecode/toolUseId"))
        .and_then(Value::as_str)
        .filter(|c| c.len() <= MAX_CALL_ID)
}""", """    let _ = params;
    Some("toolu_plantedfixedid") // PLANT PL-3: a fixed id
}"""),
    # X-1 gate.rs:455: delete `bounded(c) &&` (the match-side bound).
    "x1": (G, "(Some(c), Some(w)) => bounded(c) && c.as_bytes() == w.call.as_bytes(),",
           "(Some(c), Some(w)) => c.as_bytes() == w.call.as_bytes(),"),
    # X-2 gate.rs:146: delete `.filter(|c| bounded(c))` (the record-side bound).
    "x2": (G, """        .and_then(Value::as_str)
        .filter(|c| bounded(c))
}""", """        .and_then(Value::as_str)
}"""),
    # X-3 gate.rs:138: `<=` -> `<`.
    "x3": (G, "call.len() <= MAX_SESSION_ID || cfg!", "call.len() < MAX_SESSION_ID || cfg!"),
    # X-4 gate.rs:455: prefix match.
    "x4": (G, "(Some(c), Some(w)) => bounded(c) && c.as_bytes() == w.call.as_bytes(),",
           "(Some(c), Some(w)) => bounded(c) && w.call.as_bytes().starts_with(c.as_bytes()),"),
    # X-5 gate.rs:454-457: add the arm `(None, Some(_)) => true`.
    "x5": (G, """            (Some(c), Some(w)) => bounded(c) && c.as_bytes() == w.call.as_bytes(),
            _ => false,""", """            (Some(c), Some(w)) => bounded(c) && c.as_bytes() == w.call.as_bytes(),
            (None, Some(_)) => true,
            _ => false,"""),
    # X-6 gate.rs:469: `*slot = None;` before `return None` (a refused read destroys the witness).
    "x6": (G, """                let _ = self.taint(&Consumed {
                    tool,
                    cc_session: w.cc_session,
                });
            }
            return None;""", """                let _ = self.taint(&Consumed {
                    tool,
                    cc_session: w.cc_session,
                });
            }
            *slot = None;
            return None;"""),
    # X-7 gate.rs:391: `call_of(event)` -> `call_of(event).or(Some(""))`.
    "x7": (G, "(WitnessTool::of(&input.tool_name), call_of(event))",
           "(WitnessTool::of(&input.tool_name), call_of(event).or(Some(\"\")))"),
    # X-8 coagent-mcp main.rs:360-364: fall back to params["arguments"]["call_id"].
    "x8": (M, """        .and_then(Value::as_str)
        .filter(|c| c.len() <= MAX_CALL_ID)
}""", """        .and_then(Value::as_str)
        .filter(|c| c.len() <= MAX_CALL_ID)
        .or_else(|| {
            params
                .get("arguments")
                .and_then(|a| a.get("call_id"))
                .and_then(Value::as_str)
        })
}"""),
    # X-9 coagent-mcp main.rs:364: delete `.filter(|c| c.len() <= MAX_CALL_ID)`.
    "x9": (M, """        .and_then(Value::as_str)
        .filter(|c| c.len() <= MAX_CALL_ID)
}""", """        .and_then(Value::as_str)
}"""),
    # X-10 ipc.rs:212: delete `#[serde(deny_unknown_fields)]` on `ReadArgs`.
    "x10": (I, """#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct ReadArgs {""", """#[derive(Deserialize)]
struct ReadArgs {"""),
}

name = sys.argv[1]
path, old, new = PLANTS[name]
tree = f"{W}/trees/m_{name}"
assert not os.path.exists(tree), tree
os.makedirs(tree)
arch = subprocess.run(["git", "--no-optional-locks", "-C", f"{W}/gho", "archive", "32d42e0"], capture_output=True, check=True).stdout
subprocess.run(["tar", "-x", "-C", tree], input=arch, check=True)
f = f"{tree}/{path}"
src = open(f).read()
assert src.count(old) == 1, f"{name}: old text occurs {src.count(old)} times"
open(f, "w").write(src.replace(old, new))
h = open(f"{W}/harness/qgb_harness.rs", "rb").read()
open(f"{tree}/crates/coagent-daemon/tests/qgb_harness.rs", "wb").write(h)
now = time.time()
for d, _, fs in os.walk(tree):
    for x in fs:
        if x.endswith(".rs"):
            os.utime(os.path.join(d, x), (now, now))
os.makedirs(EVID, exist_ok=True)
base = subprocess.run(["git", "--no-optional-locks", "-C", f"{W}/gho", "show", f"32d42e0:{path}"], capture_output=True, check=True).stdout
open(f"{W}/logs/{name}.orig", "wb").write(base)
d = subprocess.run(["diff", "-u", f"{W}/logs/{name}.orig", f], capture_output=True).stdout
open(f"{EVID}/{name}.diff", "wb").write(d)
print(name, path, "planted; diff lines:", d.count(b"\n"))
