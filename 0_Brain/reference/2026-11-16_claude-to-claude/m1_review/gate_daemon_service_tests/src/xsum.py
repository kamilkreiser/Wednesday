#!/usr/bin/env python3
"""Summarise the key observations of each X record (for the verdict's table)."""
import json, sys, os

Q = "/private/tmp/qa-ds-44f38e/x"
for sc in sys.argv[1:]:
    for tw in ("term", "sd", "term2"):
        p = os.path.join(Q, sc, tw, "record.json")
        if not os.path.exists(p):
            continue
        r = json.load(open(p))
        out = []
        for s in r["steps"]:
            k = s["step"]
            if k == "stop":
                out.append("stop[%s] exit=%s alive2s=%s relay_had=%s sock=%s lock=%s ipc=%s sd=%s files=%d stopline=%s" % (
                    s["daemon"], s["exit"], s["alive_2s"], s["had_relay"], s["sock_after"], s["lock_after"], s["ipc_listing"],
                    (s["shutdown"] or {}).get("reply"), len(s["files"]),
                    [l for l in s["stderr"] if "stopping" in l or "audit" in l or "sealed" in l]))
            elif k == "restart":
                out.append("restart running=%s first=%s" % (s["running"], [l[:90] for l in s["stderr_first"][:4]]))
            elif k == "peer_session":
                ss = s["session"] or {}
                out.append("peer %s: ended=%s connected=%s" % (s["label"], ss.get("ended"), ss.get("connected")))
            elif k == "req" and s["cmd"] not in ("invite", "join"):
                out.append("req %s %s -> exit %s %s" % (s["cmd"], json.dumps(s["args"]), s["ctl_exit"], s["reply"][:260]))
            elif k == "hook":
                out.append("hook exit=%s out=%s err=%s" % (s["exit"], s["stdout"][:160], s["stderr"].strip()))
            elif k == "status":
                res = (s["reply"] or {}).get("result", {})
                se = res.get("session") or {}
                out.append("status %s: session ended=%s connected=%s unread=%s audit=%s gate=%s" % (
                    s["daemon"], se.get("ended"), se.get("connected"), se.get("unread"), json.dumps(res.get("audit")), res.get("gate")))
            elif k in ("waiter_reply", "waiter_pending", "wait_timeout", "mode_restored"):
                out.append("%s %s" % (k, json.dumps({x: y for x, y in s.items() if x not in ("t", "step", "files")})[:300]))
            elif k == "x9" or k.startswith("n3"):
                out.append("%s %s" % (k, json.dumps({x: y for x, y in s.items() if x not in ("t", "step")})[:700]))
        print("#### %s %s" % (sc, tw))
        print("\n".join("  " + o for o in out))
