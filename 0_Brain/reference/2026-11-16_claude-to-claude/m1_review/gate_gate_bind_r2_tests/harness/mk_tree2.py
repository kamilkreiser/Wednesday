#!/usr/bin/env python3
"""R2: make one mutant tree: `git archive 86c79db` from gho + ONE edit (old text must occur exactly once),
the R2 harness copied in, every .rs touched, the diff saved. usage: python3 -B mk_tree2.py <name>"""
import os, subprocess, sys, time
W = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgb2/cbc897"
EVID = "/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_gate_bind_r2_tests/mutants"
HEAD = "86c79db"
G = "crates/coagent-daemon/src/gate.rs"; M = "crates/coagent-mcp/src/main.rs"; I = "crates/coagent-daemon/src/ipc.rs"
P = {
 # X-1: delete the match-side bound `bounded(c) &&`.
 "x1": (G, "                bounded(c)\n                    && (c.as_bytes() == w.call.as_bytes()", "                (c.as_bytes() == w.call.as_bytes()"),
 # X-2: delete the record-side bound (the round's empty-id refusal kept).
 "x2": (G, ".filter(|c| !c.is_empty() && bounded(c))", ".filter(|c| !c.is_empty())"),
 # X-3: `<=` -> `<`.
 "x3": (G, "call.len() <= MAX_SESSION_ID || cfg!", "call.len() < MAX_SESSION_ID || cfg!"),
 # X-4: the exact match made a prefix match (the first check's x4.diff, made by hand on the new formatting).
 "x4": (G, "&& (c.as_bytes() == w.call.as_bytes()", "&& (w.call.as_bytes().starts_with(c.as_bytes())"),
 # X-5: add the arm `(None, Some(_)) => true`.
 "x5": (G, "w.call.as_bytes().starts_with(c.as_bytes())))\n            }\n            _ => false,", "w.call.as_bytes().starts_with(c.as_bytes())))\n            }\n            (None, Some(_)) => true,\n            _ => false,"),
 # X-6: a refused read destroys the witness.
 "x6": (G, "                    cc_session: w.cc_session,\n                });\n            }\n            return None;", "                    cc_session: w.cc_session,\n                });\n            }\n            *slot = None;\n            return None;"),
 # X-7: an event without a usable id records a witness with the empty id.
 "x7": (G, "(WitnessTool::of(&input.tool_name), call_of(event))", "(WitnessTool::of(&input.tool_name), call_of(event).or(Some(\"\")))"),
 # X-8: coagent-mcp falls back to params.arguments.call_id.
 "x8": (M, "        .and_then(Value::as_str)\n        .filter(|c| c.len() <= MAX_CALL_ID)\n}", "        .and_then(Value::as_str)\n        .filter(|c| c.len() <= MAX_CALL_ID)\n        .or_else(|| {\n            params\n                .get(\"arguments\")\n                .and_then(|a| a.get(\"call_id\"))\n                .and_then(Value::as_str)\n        })\n}"),
 # X-9: coagent-mcp forwards an id of any length.
 "x9": (M, "        .and_then(Value::as_str)\n        .filter(|c| c.len() <= MAX_CALL_ID)\n}", "        .and_then(Value::as_str)\n}"),
 # X-10: `ReadArgs` without deny_unknown_fields.
 "x10": (I, "#[derive(Deserialize)]\n#[serde(deny_unknown_fields)]\nstruct ReadArgs {", "#[derive(Deserialize)]\nstruct ReadArgs {"),
 # Y-1: the round's empty-id refusal at record removed.
 "y1": (G, ".filter(|c| !c.is_empty() && bounded(c))", ".filter(|c| bounded(c))"),
 # Y-2: the round's argument-shape test for inbox_read removed (any non-empty args value is parsed as ReadArgs).
 "y2": (I, "} else if let Some(v @ serde_json::Value::Object(_)) = raw.args {", "} else if let Some(v) = raw.args {"),
 # Y-3: the same for wait (any args value is parsed as WaitArgs, call_id included).
 "y3": (I, "Some(v @ serde_json::Value::Object(_)) => args(id, Some(v))?,", "Some(v) => args(id, Some(v))?,"),
}
name = sys.argv[1]
path, old, new = P[name]
tree = f"{W}/trees/m_{name}"
assert not os.path.exists(tree), tree
os.makedirs(tree)
arch = subprocess.run(["git", "--no-optional-locks", "-C", f"{W}/gho", "archive", HEAD], capture_output=True, check=True).stdout
subprocess.run(["tar", "-x", "-C", tree], input=arch, check=True)
f = f"{tree}/{path}"
src = open(f).read()
assert src.count(old) == 1, f"{name}: old text occurs {src.count(old)} times"
open(f, "w").write(src.replace(old, new))
open(f"{tree}/crates/coagent-daemon/tests/qgb_harness.rs", "wb").write(open(f"{W}/harness/qgb2_harness.rs", "rb").read())
now = time.time()
for d, _, fs in os.walk(tree):
    for x in fs:
        if x.endswith(".rs"):
            os.utime(os.path.join(d, x), (now, now))
os.makedirs(EVID, exist_ok=True)
orig = subprocess.run(["git", "--no-optional-locks", "-C", f"{W}/gho", "show", f"{HEAD}:{path}"], capture_output=True, check=True).stdout
os.makedirs(f"{W}/logs/orig", exist_ok=True)
open(f"{W}/logs/orig/{name}.orig", "wb").write(orig)
d = subprocess.run(["diff", "-u", f"{W}/logs/orig/{name}.orig", f], capture_output=True).stdout
open(f"{EVID}/{name}.diff", "wb").write(d)
print(name, path, "planted; diff lines:", d.count(b"\n"))
