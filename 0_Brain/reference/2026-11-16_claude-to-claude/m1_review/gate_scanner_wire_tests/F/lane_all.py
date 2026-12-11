"""SCANNER-WIRE comparer (scratch only). Written from the brief section 6, docs/SCANNER.md and
docs/DAEMON.md section 8; not ported from the daemon.

usage: python3 -B -I compare.py <base.jsonl> <head.jsonl> <scanhelp-binary>
exit 0: every cell equal except the allowed class, applied exactly; 1 otherwise.
"""
import json
import subprocess
import sys

SEND = "mcp__plugin_coagent_link__send"
SHARE = "mcp__plugin_coagent_link__share"
SFU = "shares content that was flagged or not scanned"


def load(path):
    root, cases, acts, total = None, [], {}, None
    with open(path, encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if "root" in r:
                root = r["root"]
            elif "activity_chunk" in r:
                acts[r["activity_chunk"]] = r["lines"]
            elif "cases" in r:
                total = r["cases"]
            else:
                cases.append(r)
    assert root and total == len(cases), (path, total, len(cases))
    return root, cases, acts


def norm(s, root):
    return s.replace(root, "<ROOT>") if isinstance(s, str) else s


def verdicts(strings, helper):
    if not strings:
        return []
    inp = "".join(s.encode("utf-8").hex() + "\n" for s in strings)
    out = subprocess.run([helper], input=inp.encode(), capture_output=True, check=True).stdout.decode()
    res = out.splitlines()
    assert len(res) == len(strings)
    return res


def share_strings(raw):
    """RULING R1 applied to a hook stdin. Returns (is_gated_share, list_of_strings or None)."""
    try:
        e = json.loads(raw.decode("utf-8"))
    except Exception:
        return False, None
    if not isinstance(e, dict) or e.get("hook_event_name") != "PreToolUse":
        return False, None
    # the policy's HookInput needs these as strings; optional ones, when present, as strings
    for k in ("session_id", "cwd", "hook_event_name", "tool_name"):
        if not isinstance(e.get(k), str):
            return False, None
    for k in ("agent_id", "permission_mode"):
        if k in e and e[k] is not None and not isinstance(e[k], str):
            return False, None
    if e["tool_name"] not in (SEND, SHARE):
        return False, None
    ti = e.get("tool_input")
    if not isinstance(ti, dict):
        return True, None
    strs = []
    for v in ti.values():
        if v is None:
            continue
        if isinstance(v, str):
            strs.append(v)
        else:
            return True, None  # number, bool, array, object: unscanned
    if not strs:
        return True, None
    return True, strs


def transform(s):
    """The allowed change of a clean share's reason (or stdout holding it)."""
    t = s.replace("(Share, T3)", "(Share, T2)", 1)
    t = t.replace("; why: " + SFU, "", 1)
    return t


def main():
    bpath, hpath, helper = sys.argv[1:4]
    broot, bcases, bacts = load(bpath)
    hroot, hcases, hacts = load(hpath)
    fails = []
    if len(bcases) != len(hcases):
        print("FAIL: case counts differ", len(bcases), len(hcases))
        return 1
    # which cases are clean shares (allowed class)
    allowed = []
    all_strs, owners = [], []
    meta = []
    for i, (b, h) in enumerate(zip(bcases, hcases)):
        braw = bytes.fromhex(b["stdin_hex"])
        hraw = bytes.fromhex(h["stdin_hex"])
        if b["label"] != h["label"] or norm(braw.decode("utf-8", "replace"), broot) != norm(
            hraw.decode("utf-8", "replace"), hroot
        ):
            fails.append(f"case {i}: corpus differs ({b['label']} / {h['label']})")
        is_share, strs = share_strings(braw)
        meta.append((is_share, strs))
        if strs:
            for s in strs:
                all_strs.append(s)
                owners.append(i)
    vs = verdicts(all_strs, helper)
    flagged_case = set()
    for i, v in zip(owners, vs):
        if v != "C":
            flagged_case.add(i)
    classes = {"clean_share": 0, "flagged_share": 0, "unscanned_share": 0, "other": 0}
    for i, (is_share, strs) in enumerate(meta):
        a = bool(is_share and strs and i not in flagged_case)
        allowed.append(a)
        if not is_share:
            classes["other"] += 1
        elif strs is None:
            classes["unscanned_share"] += 1
        elif i in flagged_case:
            classes["flagged_share"] += 1
        else:
            classes["clean_share"] += 1
    changed = unchanged_allowed = equal = 0
    for i, (b, h) in enumerate(zip(bcases, hcases)):
        for k in ("code", "stderr"):
            if norm(b[k], broot) != norm(h[k], hroot):
                fails.append(f"case {i} {b['label']}: {k} differs: {b[k]!r} vs {h[k]!r}")
        bo, ho = norm(b["stdout"], broot), norm(h["stdout"], hroot)
        if allowed[i]:
            exp = transform(bo)
            if exp != ho:
                fails.append(f"case {i} {b['label']}: allowed-class stdout not as transformed:\n  base {bo[:400]!r}\n  head {ho[:400]!r}")
            elif exp != bo:
                changed += 1
            else:
                unchanged_allowed += 1
        else:
            if bo != ho:
                fails.append(f"case {i} {b['label']}: stdout differs (not allowed class):\n  base {bo[:400]!r}\n  head {ho[:400]!r}")
            else:
                equal += 1
    # activity lines: a case makes a line iff the hook was answered (exit 0, one stdout line)
    act_cmp = 0
    for side, cases, acts, root in (("base", bcases, bacts, broot), ("head", hcases, hacts, hroot)):
        pass
    chunks = sorted(set(c["chunk"] for c in bcases))
    for ch in chunks:
        idx = [i for i, c in enumerate(bcases) if c["chunk"] == ch and c["code"] == 0 and c["stdout"].strip()]
        bl, hl = bacts.get(ch, []), hacts.get(ch, [])
        if len(bl) != len(idx) or len(hl) != len(idx):
            fails.append(f"chunk {ch}: activity line counts base {len(bl)} head {len(hl)} answered cases {len(idx)}")
            continue
        for i, x, y in zip(idx, bl, hl):
            # each side's line reason equals that side's hook reason, byte for byte
            for side_case, line, root in ((bcases[i], x, broot), (hcases[i], y, hroot)):
                hr = json.loads(side_case["stdout"]).get("hookSpecificOutput", {}).get("permissionDecisionReason")
                if hr is not None and hr != line["reason"]:
                    fails.append(f"case {i}: activity reason != hook reason on one side")
            for k in ("seq", "event", "tool", "mode", "decision"):
                if norm(x[k], broot) != norm(y[k], hroot):
                    fails.append(f"case {i}: activity {k} differs")
            xr, yr = norm(x["reason"], broot), norm(y["reason"], hroot)
            if (transform(xr) if allowed[i] else xr) != yr:
                fails.append(f"case {i} {bcases[i]['label']}: activity reason differs:\n  base {xr[:300]!r}\n  head {yr[:300]!r}")
            act_cmp += 1
    print(f"cases {len(bcases)}; classes {classes}")
    print(f"stdout: equal (not allowed class) {equal}; allowed class changed as ruled {changed}; allowed class unchanged {unchanged_allowed}")
    print(f"activity lines compared {act_cmp}")
    print(f"FAILURES {len(fails)}")
    for f in fails:
        print("  " + f)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
