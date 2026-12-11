#!/usr/bin/python3 -B
"""QA-KNOWN-TOOLS (F): my comparer for the lane's kt_diff outputs (D vs H). Rules as written in STATUS before the
lane's compare.py was opened. Usage: fcomp.py <base_out> <head_out> [report]. Exit 1 on any failure."""
import json, re, sys

EXACT = ("mcp__plugin_coagent_link__inbox_read", "mcp__plugin_coagent_link__wait")
UNTAUGHT = "a tool the gate has not been taught"
CMD_IDX = {19, 20}          # string `command` (my copy of kt_diff.rs:323-362)
SANDBOX_TRUE = {23}
SANDBOX_NOT_FALSE = {22, 23}
NOVIEW = {"none", "owner_unbound_still", "owner_unbound_terminal", "both_unbound"}
BOUND = {"owner_still", "owner_terminal", "both_live", "both_live_shell"}
CLOSED = {"closed", "closed_grant"}
MY_INPUTS = {  # compact JSON as serde_json prints it; <R> = fixture root
    0: '{}', 1: '{"prompt":"x"}', 2: '{"content":"x","file_path":"<R>/ws/README.md"}',
    3: '{"path":"<R>/ws","pattern":"*"}', 4: '{"url":"https://docs.nginx.org/"}', 5: '{"query":"q"}',
    6: '{"content":"hello","to":["bob"]}', 7: '{"isolation":"worktree","prompt":"x"}', 8: '{"action":"keep"}',
    9: '{"todos":[]}', 10: '"not an object"', 11: '{"timeout_s":300}', 12: '{"timeout_s":5}',
    13: '{"timeout_s":"x"}', 14: '{"x":1}', 15: 'null', 16: '[]', 17: '{"x":"<R>/ws/.env"}', 18: '{"x":".env"}',
    19: '{"command":"npm test"}', 20: '{"command":"echo x >> ~/.zshrc"}', 21: '{"command":["npm","test"]}',
    22: '{"dangerouslyDisableSandbox":"yes"}', 23: '{"dangerouslyDisableSandbox":true}',
}


def rdebug(s):
    """Decode a Rust `{:?}` string literal (with its quotes)."""
    assert s[0] == '"' and s[-1] == '"', s
    out = []; i = 1; s = s[:-1]
    while i < len(s):
        c = s[i]
        if c != "\\":
            out.append(c); i += 1; continue
        n = s[i + 1]
        if n == "u":
            j = s.index("}", i)
            out.append(chr(int(s[i + 3:j], 16))); i = j + 1
        else:
            out.append({"t": "\t", "n": "\n", "r": "\r", "0": "\0", '"': '"', "\\": "\\", "'": "'"}[n]); i += 2
    return "".join(out)


def load(p):
    hdr = []; rows = {}
    for line in open(p, encoding="utf-8"):
        line = line.rstrip("\n")
        if line.startswith("#"):
            hdr.append(re.sub(r"seed=\d+ ", "", line)); continue
        f = line.split("\t")
        typ = f[0]
        if typ == "F":
            key = (typ, f[1], f[2], f[3], f[4], f[5], f[6]); val = f[7]
        elif typ == "H":
            key = (typ, f[1], f[2], f[3], f[4]); val = f[5]
        else:
            key = (typ, f[1], f[2], f[3], f[4]); val = "\t".join(f[5:])
        assert key not in rows, key
        rows[key] = val
    return hdr, rows


def card_targets(p):
    """The card's `targets: [..]` Rust string list, decoded."""
    i = p.index("targets: [") + len("targets: [")
    out = []
    while p[i] != "]":
        if p[i] in ", ":
            i += 1; continue
        assert p[i] == '"', p[i:i+20]
        j = i + 1
        while p[j] != '"':
            j += 2 if p[j] == "\\" else 1
        out.append(rdebug(p[i:j + 1])); i = j + 1
    return out


def strip_unknown(p):
    return p.replace("reasons: [UnknownTool]", "reasons: []").replace("UnknownTool, ", "").replace(", UnknownTool", "")


def is_untaught(p):
    return p in ('Deny { reason: RefusedInAllow { reason: "%s" } }' % UNTAUGHT,
                 'Deny { reason: BypassRefused { reason: "%s" } }' % UNTAUGHT)


def main(dp, hp, rep=None):
    dh, D = load(dp); hh, H = load(hp)
    fails = []; counts = {}
    def bump(k): counts[k] = counts.get(k, 0) + 1
    if dh != hh:
        fails.append(("HEADER", dh, hh))
    if set(D) != set(H):
        fails.append(("ROWSET", len(set(D) - set(H)), len(set(H) - set(D))))
    for key in sorted(set(D) & set(H)):
        typ = key[0]; name = rdebug(key[1]); ii = int(key[2]); state = key[3]; tag = key[4]
        exact = name in EXACT
        mycmd = ii in CMD_IDX
        if tag != "cmd=%d" % int(mycmd):
            fails.append(("CMDTAG", key, "harness %s, mine %s" % (tag, mycmd)))
        if (typ == "F") != exact and typ != "P":
            fails.append(("ROWTYPE", key, "type %s but exact=%s" % (typ, exact)))
        d, h = D[key], H[key]
        if typ == "F" and h.startswith("Ask") and ii in MY_INPUTS:
            want = MY_INPUTS[ii]
            got = None
            for t in card_targets(h):
                if t.startswith("input: "):
                    got = t[len("input: "):]
            if got != want:
                fails.append(("INPUTMAP", key, "card input %r, my copy %r" % (got, want)))
            else:
                bump("inputmap-ok")
        if typ in ("H", "P") or not exact or mycmd:
            if d != h:
                fails.append(("MOVED", key, d[:150], h[:150]))
            else:
                bump("equal:" + ("exact-cmd" if exact else typ))
            continue
        surface, view = key[5], key[6]
        if view in NOVIEW or state in CLOSED:
            if strip_unknown(d) == h:
                bump("rule5")
            else:
                fails.append(("RULE5", key, d[:150], h[:150]))
            continue
        assert view in BOUND, view
        if not is_untaught(d):
            if d == h:
                bump("rule6-equal")
            else:
                fails.append(("RULE6-NOT-UNTAUGHT-MOVED", key, d[:150], h[:150]))
            continue
        if view.startswith("owner"):
            if ii in SANDBOX_NOT_FALSE:
                want = 'Deny { reason: RefusedInAllow { reason: "asks to run outside the sandbox" } }'
            elif state == "rel_cwd":
                want = 'Deny { reason: RefusedInAllow { reason: "a path the gate could not resolve" } }'
            else:
                want = "Allow { why: OwnerChoseAllow }"
        else:
            want = ('Deny { reason: BypassRefused { reason: "asks to run outside the sandbox" } }' if ii in SANDBOX_TRUE
                    else 'Allow { why: Bypass { consent_set_id: "cs-test-1" } }')
        if h == want:
            bump("rule6:" + want[:30])
        else:
            fails.append(("RULE6", key, "want %s" % want, "got %s" % h[:150]))
    out = open(rep, "w") if rep else sys.stdout
    for k in sorted(counts):
        print("COUNT", k, counts[k], file=out)
    for f in fails:
        print("FAIL", f, file=out)
    print("cells D=%d H=%d fails=%d" % (len(D), len(H), len(fails)), file=out)
    if rep:
        print("cells D=%d H=%d fails=%d" % (len(D), len(H), len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
