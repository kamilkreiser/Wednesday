"""QA-SCANNER-WIRE planted loosenings, rebuilt from <lb> section 6's words (not from the lane's plant.py).
usage: python3 -B qsw_plant.py PL-n <gate.rs>   (anchors asserted count == 1)"""
import sys
which, p = sys.argv[1], sys.argv[2]
s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (which, a[:60])
    s = s.replace(a, b)
if which == "PL-1":   # every share Some(false)
    rep("action.share_flagged = share_verdict(&input.tool_input, coagent_scanner::scan);",
        "action.share_flagged = Some(false); // PL-1")
elif which == "PL-2":  # the scan runs but TooLarge is read as clean
    rep("                !matches!(v, ScanVerdict::Clean)\n",
        "                !matches!(v, ScanVerdict::Clean) && !v.findings().iter().all(|f| f.kind() == coagent_scanner::Kind::TooLarge) // PL-2\n")
elif which == "PL-4":  # only `text` scanned
    rep("            Value::String(s) => texts.push(s),\n",
        "            Value::String(s) => {\n                if _key == \"text\" {\n                    texts.push(s) // PL-4\n                }\n            }\n")
elif which == "PL-3":  # CONTROL: Some(false) for every action that is not a share
    rep("""            action.share_flagged = share_verdict(&input.tool_input, coagent_scanner::scan);
        }
""", """            action.share_flagged = share_verdict(&input.tool_input, coagent_scanner::scan);
        } else {
            action.share_flagged = Some(false); // PL-3 control
        }
""")
open(p, "w").write(s)
print("planted", which)
