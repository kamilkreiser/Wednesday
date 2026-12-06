#!/usr/bin/env python3
"""(A6) the activity list after a daemon restart, by the head's coagentd and the daemon's own ctl.
Records every answer; then lays app.js:157-165's rule and watch.rs:546-562's rule over them.
usage: a6.py <run-tag>   (folder Q/<run-tag>)"""
import json, os, signal, subprocess, sys, time

Q = "/private/tmp/qa-as-b4011c"
BIN = Q + "/tr/debug"
R = Q + "/" + sys.argv[1]
os.makedirs(R + "/home"); os.makedirs(R + "/tmp"); os.makedirs(R + "/ws")
WS = os.path.realpath(R + "/ws")
D = R + "/g"
ENV = {"PATH": "/usr/bin:/bin", "HOME": R + "/home", "TMPDIR": R + "/tmp"}
rec = {}


def start(n):
    err = open("%s/daemon%d.stderr" % (R, n), "w")
    p = subprocess.Popen([BIN + "/coagentd", "--data-dir", D, "--coagent", BIN + "/coagent", "--idle-exit-secs", "300",
                          "--gate", "--workspace", WS], env=ENV, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=err)
    for _ in range(150):
        try:
            if ctl({"v": 1, "id": 1, "cmd": "status"}).get("ok") is True:
                return p
        except Exception:
            pass
        time.sleep(0.1)
    raise SystemExit("daemon %d did not answer" % n)


def ctl(req):
    o = subprocess.run([BIN + "/coagentd", "ctl", "--data-dir", D, json.dumps(req)], env={"PATH": "/usr/bin:/bin"},
                       capture_output=True, timeout=20)
    return json.loads(o.stdout)


def gate(i):
    r = ctl({"v": 1, "id": i, "cmd": "gate", "args": {"event": {"hook_event_name": "PreToolUse", "session_id": "as-s1", "tool_name": "Write"}}})
    assert r.get("ok") is True, r
    return r


def act(after):
    r = ctl({"v": 1, "id": 1, "cmd": "activity", "args": {"after": after}})
    assert r.get("ok") is True, r
    res = r["result"]
    return {"seqs": [l["seq"] for l in res["lines"]], "next": res["next"], "last": res["last"], "start": res["start"],
            "dropped": res["dropped"], "more": res["more"]}


p1 = start(1)
for i in range(1, 6):
    gate(i)
rec["R1_after0"] = r1 = act(0)
p1.send_signal(signal.SIGTERM)
rec["daemon1_exit"] = p1.wait(timeout=15)
p2 = start(2)
for i in range(6, 8):
    gate(i)
rec["R2_after_old_next"] = r2 = act(r1["next"])
rec["R3_after_R2next"] = r3 = act(r2["next"])
rec["R0_after0_new"] = r0 = act(0)
# A no-restart control: one more event on daemon 2, asked after its last.
before = r0["next"]
gate(9)
rec["C_after_last_no_restart"] = rc = act(before)
p2.send_signal(signal.SIGTERM)
rec["daemon2_exit"] = p2.wait(timeout=15)


def page_rule(state, ans):
    """app.js:157-165: start change -> clear rows (after kept); rows += ans rows; after = next."""
    if ans["start"] != state["start"]:
        state["start"] = ans["start"]
        state["rows"] = []
    state["rows"] += ans["seqs"]
    state["after"] = ans["next"]
    return state


def watch_rule(state, ans):
    """watch.rs:546-562: new start (after one seen) or last < after -> RESTARTED, after = 0, ask again."""
    other = state["start"] is not None and ans["start"] != state["start"]
    if other or ans["last"] < state["after"]:
        state["restarted_lines"] += 1
        state["start"] = ans["start"]
        state["after"] = 0
        return state, True
    state["start"] = ans["start"]
    state["rows"] += ans["seqs"]
    state["after"] = max(ans["next"], state["after"])
    return state, False


# The page: it had R1 (shown 1..5, after=n1, start=s1); then it asks after=n1 of daemon 2 -> R2; then after=R2.next -> R3.
pg = page_rule({"start": "", "rows": [], "after": 0}, r1)
shown_before = list(pg["rows"])
pg = page_rule(pg, r2)
pg = page_rule(pg, r3)
want_new = list(range(1, r2["last"] + 1))
page_new = sorted(set(pg["rows"]))
page_missing = [s for s in want_new if s not in page_new]
# watch: same first answer; at the restart answer it resets to 0 and asks again (the answer to after=0 is R0 as recorded).
w = {"start": None, "rows": [], "after": 0, "restarted_lines": 0}
w, _ = watch_rule(w, r1)
w, reset = watch_rule(w, r2)
if reset:
    w, _ = watch_rule(w, r0)
watch_missing = [s for s in want_new if s not in w["rows"][len(shown_before):]]
# Control: the page rule on the no-restart record must show the new seq.
pc = page_rule({"start": r0["start"], "rows": [], "after": before}, rc)
rec["analysis"] = {
    "page_rows_after_restart": page_new, "page_missing_of_restarted_daemon": page_missing,
    "page_restart_line": False, "page_after_end": pg["after"],
    "watch_rows_after_restart": w["rows"][len(shown_before):], "watch_missing": watch_missing,
    "watch_restarted_lines": w["restarted_lines"],
    "control_page_no_restart_shows": pc["rows"], "control_ok": pc["rows"] == [before + 1],
    "watch_control_ok": watch_missing == [],
}
print(json.dumps(rec, indent=1))
