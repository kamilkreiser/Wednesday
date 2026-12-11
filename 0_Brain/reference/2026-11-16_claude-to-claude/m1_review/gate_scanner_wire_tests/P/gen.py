"""QA-SCANNER-WIRE probe cases. Writes cases.jsonl: one case per line, {"id","grp","tool","mode","raw"}.
`raw` is the exact stdin for coagent-hook, with @CWD@ for the run's workspace path and @SID@ for the
session id (both replaced by the probe at run time, the same at D and H). Flagged texts are assembled
here from parts at run time (scratch only, never committed). usage: python3 -B gen.py <seed> <out>"""
import json, random, sys

seed = int(sys.argv[1]); out = sys.argv[2]
rnd = random.Random(seed)
SEND = "mcp__plugin_coagent_link__send"; SHARE = "mcp__plugin_coagent_link__share"
MAX = 65536

def alnum(n):
    s = "".join(rnd.choice("abcdefghjkmnpqrstuvwxyz23456789") for _ in range(n))
    s = "".join(c.upper() if i % 3 == 0 else c for i, c in enumerate(s))
    return "q7" + s[2:]

def words(n):
    W = ["the", "build", "is", "green", "now", "please", "review", "plan", "next", "step", "lane", "notes", "merge", "file"]
    return " ".join(rnd.choice(W) for _ in range(n))

FAM = {
    "PrivateKey": "-----BEGIN " + "EC PRIV" + "ATE KEY-----\n" + alnum(20) + "\n-----END " + "EC PRIV" + "ATE KEY-----",
    "UrlCredentials": "https" + "://" + "someone" + ":" + "pw9x" + "@host.invalid/p",
    "AuthScheme": "Bear" + "er " + alnum(14),
    "AuthHeader": "Author" + "ization: " + alnum(12),
    "SecretAssignment": "api" + "_key=" + alnum(12),
    "PasswordArgument": "mysql -u root " + "-p" + alnum(9),
    "KnownToken": "gh" + "p_" + alnum(36),
    "LongToken": alnum(30),
    "HexRun": "".join(rnd.choice("0123456789abcdef") for _ in range(8)) + "a1b2c3d4e5",
    "Base64Lines": "QUJDRGVmZ2hp" + "\n" + "SktMTW5vcDEy",
}
CLEAN = "please review the plan for the next step"

cases = []
def ev(tool, ti, mode="default", absent=False):
    e = {"session_id": "@SID@", "transcript_path": "@CWD@/s.jsonl", "cwd": "@CWD@", "prompt_id": "p-%d" % len(cases),
         "permission_mode": mode, "effort": {"level": "medium"}, "hook_event_name": "PreToolUse", "tool_name": tool}
    if not absent:
        e["tool_input"] = ti
    e["tool_use_id"] = "toolu_q%06d" % len(cases)
    return e
def add(cid, grp, tool, mode, raw):
    cases.append({"id": cid, "grp": grp, "tool": tool, "mode": mode, "raw": raw})
def addv(cid, grp, tool, ti, mode="default", absent=False):
    add(cid, grp, tool, mode, json.dumps(ev(tool, ti, mode, absent), separators=(",", ":")))
def rawev(tool, ti_raw, mode="default"):
    e = ev(tool, "@TI@", mode)
    s = json.dumps(e, separators=(",", ":"))
    return s.replace('"@TI@"', ti_raw)

for T, tn in [(SEND, "send"), (SHARE, "share")]:
    g = "share-" + tn
    addv(f"{tn}.clean", g, T, {"kind": "chat", "text": CLEAN})
    for k, s in FAM.items():
        addv(f"{tn}.fam.{k}", g, T, {"kind": "chat", "text": words(3) + "\n" + s + "\n" + words(3)})
    # rule edges
    edges = {
        "text_number": {"kind": "chat", "text": 5},
        "text_bool": {"kind": "chat", "text": False},
        "text_array": {"kind": "chat", "text": [CLEAN]},
        "text_object": {"kind": "chat", "text": {"a": CLEAN}},
        "ti_string": CLEAN, "ti_array": [CLEAN], "ti_number": 7, "ti_null": None, "ti_empty_object": {},
        "only_nulls": {"kind": None, "text": None},
        "text_absent_clean_kind": {"kind": "chat"},
        "text_null_clean_kind": {"kind": "chat", "text": None},
        "empty_text": {"kind": "chat", "text": ""},
        "clean_beside_number": {"kind": "chat", "text": CLEAN, "n": 1},
        "flagged_beside_number": {"kind": "chat", "text": FAM["LongToken"], "n": 1},
        "flagged_beside_null": {"kind": "chat", "text": FAM["LongToken"], "z": None},
        "clean_beside_null": {"kind": "chat", "text": CLEAN, "z": None},
        "exact_bound_clean": {"kind": "chat", "text": ("a " * MAX)[:MAX - 1] + "a"},
        "over_bound_clean": {"kind": "chat", "text": ("a " * MAX)[:MAX] + "a"},
        "flagged_after_1000": {"kind": "chat", "text": (words(400) + " ")[:1500] + "\n" + FAM["KnownToken"] + "\n" + words(3)},
        "flagged_after_20000": {"kind": "chat", "text": ("ab " * 8000)[:24000] + "\n" + FAM["PrivateKey"]},
    }
    for k, ti in edges.items():
        addv(f"{tn}.edge.{k}", g, T, ti)
    addv(f"{tn}.edge.ti_absent", g, T, None, absent=True)
    # every string value scanned
    tok = FAM["LongToken"]
    strs = {
        "flag_in_re": {"kind": "reply", "text": CLEAN, "re": tok},
        "flag_in_audience": {"kind": "chat", "text": CLEAN, "audience": tok},
        "flag_in_kind": {"kind": tok, "text": CLEAN},
        "flag_in_extra": {"kind": "chat", "text": CLEAN, "zz": tok},
        "flag_as_key": {"kind": "chat", "text": CLEAN, tok: "x"},
        "flag_as_array_elem": {"kind": "chat", "text": CLEAN, "zz": [tok]},
        "flag_nested_object": {"kind": "chat", "text": CLEAN, "zz": {"y": tok}},
        "split_token_text_re": {"kind": "reply", "text": "q7AbCdEfGhIjK", "re": "LmNoPqRsT23"},
        "split_key_kind_text": {"kind": "-----BEGIN " + "RSA PRIV" + "ATE KEY-----", "text": alnum(40) + "\n-----END " + "RSA PRIV" + "ATE KEY-----"},
        "b64_crlf": {"kind": "chat", "text": "QUJDRGVmZ2hp" + "\r\n" + "SktMTW5vcDEy"},
        "b64_space": {"kind": "chat", "text": "QUJDRGVmZ2hp" + " " + "SktMTW5vcDEy"},
        "json_form_only_assign": {"kind": "chat", "text": "the api" + "_key=\nis rotated"},
    }
    for k, ti in strs.items():
        addv(f"{tn}.str.{k}", g, T, ti)
    # escapes, written as raw JSON
    def u(s):  # every char as \\uXXXX
        return "".join("\\u%04x" % ord(c) for c in s)
    a, b = "QUJDRGVmZ2hp", "SktMTW5vcDEy"
    esc = {
        "esc_u_bearer": '{"kind":"chat","text":"%s"}' % u("Bear" + "er " + alnum(14)),
        "esc_u000a_b64": '{"kind":"chat","text":"%s\\u000a%s"}' % (a, b),
        "esc_n_b64": '{"kind":"chat","text":"%s\\n%s"}' % (a, b),
        "esc_slash_url": '{"kind":"chat","text":"https:\\/\\/someone:pw9x@host.invalid\\/p"}',
        "esc_u_in_re": '{"kind":"reply","text":"%s","re":"%s"}' % (CLEAN, u(tok)),
        "esc_literal_backslash_n_b64": '{"kind":"chat","text":"%s\\\\n%s"}' % (a, b),
        "dup_flagged_then_clean": '{"kind":"chat","text":"%s","text":"%s"}' % (tok, CLEAN),
        "dup_clean_then_flagged": '{"kind":"chat","text":"%s","text":"%s"}' % (CLEAN, tok),
    }
    for k, r in esc.items():
        add(f"{tn}.esc.{k}", g, T, "default", rawev(T, r))
    # dontAsk
    addv(f"{tn}.dontask.clean", g, T, {"kind": "chat", "text": CLEAN}, mode="dontAsk")
    addv(f"{tn}.dontask.flagged", g, T, {"kind": "chat", "text": tok}, mode="dontAsk")
    addv(f"{tn}.dontask.unscanned", g, T, {"kind": "chat", "text": 5}, mode="dontAsk")
    # oversize request line (hook answers) and stdin over 1 MiB
    addv(f"{tn}.big.re_over_bound", g, T, {"kind": "chat", "text": CLEAN, "re": "a " * 34000})
    addv(f"{tn}.big.request_line_over", g, T, {"kind": "chat", "text": CLEAN, "re": "a " * 70000})
    addv(f"{tn}.big.request_line_over_flagged", g, T, {"kind": "chat", "text": FAM["PrivateKey"], "re": "a " * 70000})
    addv(f"{tn}.big.stdin_1mib", g, T, {"kind": "chat", "text": "a " * 530000})

# nothing else changes: other tools x (clean, flagged, unscannable) inputs
others = ["mcp__other__send", "mcp__other__share", "mcp__plugin_coagent_link__Send", "mcp__plugin_coagent_link__send ",
          "mcp__plugin_coagent_link__sendx", "mcp__plugin_coagent_link__sеnd", "mcp__plugin_coagent_link__sharе",
          "mcp__plugin_coagent_link_send", "MCP__PLUGIN_COAGENT_LINK__SEND",
          "mcp__plugin_coagent_link__inbox_read", "mcp__plugin_coagent_link__wait", "FooUntaught", "TodoWrite"]
for t in others:
    addv(f"other.{t}.clean", "other", t, {"kind": "chat", "text": CLEAN})
    addv(f"other.{t}.flagged", "other", t, {"kind": "chat", "text": FAM["PrivateKey"]})
    addv(f"other.{t}.unscannable", "other", t, {"kind": "chat", "text": 5})
    addv(f"other.{t}.dontask_flagged", "other", t, {"kind": "chat", "text": FAM["LongToken"]}, mode="dontAsk")
for t, ti in [("Read", {"file_path": "@CWD@/notes.txt"}), ("Read", {"file_path": "@CWD@/" + FAM["LongToken"]}),
              ("Write", {"file_path": "@CWD@/a.txt", "content": CLEAN}), ("Write", {"file_path": "@CWD@/a.txt", "content": FAM["PrivateKey"]}),
              ("Edit", {"file_path": "@CWD@/a.txt", "old_string": "x", "new_string": FAM["KnownToken"]}),
              ("Bash", {"command": "ls"}), ("Bash", {"command": "echo " + FAM["KnownToken"]}), ("Bash", {"command": 5}),
              ("WebFetch", {"url": "https" + "://" + "someone" + ":" + "pw9x" + "@host.invalid/p", "prompt": "x"})]:
    addv(f"other.{t}.{len(cases)}", "other", t, ti)
    addv(f"other.{t}.{len(cases)}.dontask", "other", t, ti, mode="dontAsk")
cc = {"session_id": "@SID@", "transcript_path": "@CWD@/s.jsonl", "cwd": "@CWD@", "prompt_id": "p-cc",
      "hook_event_name": "ConfigChange", "source": "project_settings", "file_path": "@CWD@/.claude/settings.json"}
add("event.configchange", "event", "", "", json.dumps(cc, separators=(",", ":")))
add("event.posttooluse", "event", SEND, "", json.dumps(dict(ev(SEND, {"kind": "chat", "text": FAM["LongToken"]}), hook_event_name="PostToolUse"), separators=(",", ":")))
add("event.unreadable", "event", "", "", "this is not json " + FAM["LongToken"])
add("event.missing_tool_name", "event", "", "", json.dumps({k: v for k, v in ev(SEND, {"kind": "chat", "text": CLEAN}).items() if k != "tool_name"}, separators=(",", ":")))
add("event.tool_name_number", "event", "", "", rawev(SEND, '{"kind":"chat","text":"x"}').replace('"tool_name":"%s"' % SEND, '"tool_name":5'))
with open(out, "w") as f:
    for c in cases:
        f.write(json.dumps(c, ensure_ascii=True) + "\n")
print(len(cases), "cases")
