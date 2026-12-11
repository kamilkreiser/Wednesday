"""Round-trip events: the worst inputs, the request line just under 131 072 bytes; 5 copies each + a small clean control x5."""
import json, sys
MAX = 65536; REQ = 128 * 1024
def fill(u, n):
    s = (u * (n // len(u) + 1))[:n]
    return s
def ev(ti, k):
    return {"session_id": "@SID@", "transcript_path": "@CWD@/s.jsonl", "cwd": "@CWD@", "prompt_id": "rt", "permission_mode": "default",
            "effort": {"level": "medium"}, "hook_event_name": "PreToolUse", "tool_name": "mcp__plugin_coagent_link__send",
            "tool_input": ti, "tool_use_id": "toolu_rt%04d" % k}
cwd_guess = "/private/tmp/qsw-d6ffb56/tools/tmp/pg/xxxxxx/w"
def req_len(e):
    e2 = json.loads(json.dumps(e).replace("@CWD@", cwd_guess).replace("@SID@", "0b5e55ed-0000-4000-8000-00000000qsw1"))
    return len(json.dumps({"v": 1, "id": 1, "cmd": "gate", "args": {"event": e2}}, ensure_ascii=False, separators=(",", ":")).encode())
cases = []
shapes = {"esc_params": "\x1b[" + fill("0;", MAX - 2), "begin": fill("-----BEGIN ", MAX)}
for name, text in shapes.items():
    lo, hi = 0, MAX
    while lo < hi:  # largest re under the line with 120 bytes margin
        mid = (lo + hi + 1) // 2
        if req_len(ev({"kind": "reply", "text": text, "re": fill("-----BEGIN ", mid)}, 0)) <= REQ - 120: lo = mid
        else: hi = mid - 1
    for k in range(5):
        e = ev({"kind": "reply", "text": text, "re": fill("-----BEGIN ", lo)}, len(cases))
        cases.append({"id": "rt.%s.%d" % (name, k), "raw": json.dumps(e, separators=(",", ":")), "req": req_len(e)})
for k in range(5):
    e = ev({"kind": "chat", "text": "please review the plan"}, len(cases))
    cases.append({"id": "rt.small_clean.%d" % k, "raw": json.dumps(e, separators=(",", ":")), "req": req_len(e)})
with open(sys.argv[1], "w") as f:
    for c in cases: f.write(json.dumps(c) + "\n")
for c in cases[::5]: print(c["id"], "request line", c["req"])
