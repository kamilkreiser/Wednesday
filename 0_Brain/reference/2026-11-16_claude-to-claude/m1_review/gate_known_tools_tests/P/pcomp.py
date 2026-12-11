#!/usr/bin/python3 -B
"""QA-KNOWN-TOOLS: compare the probe outputs at D (p0) and H (p1). Rules written from <lb> section 8 and
docs/POLICY.md, never from the engine. The allowed class is decided from the row's tool name and input as I wrote
them in the probe (my own copy of the input list), and the product's own kind is cross-checked against it."""
import json, re, sys, fnmatch
from collections import Counter, defaultdict

E1 = "mcp__plugin_coagent_link__inbox_read"; E2 = "mcp__plugin_coagent_link__wait"
UNTAUGHT = "a tool the gate has not been taught"
CLS = {"cwd": "a path the gate could not resolve", "flag": "asks to run outside the sandbox"}
BOUND = {"owner_still", "owner_term", "both_live", "both_live_shell"}
# my copy of the probe's INPUTS list (index -> JSON text; paths stand-ins only matter for "command")
INPUTS = ['{}', '{"timeout_s":30}', '{"timeout_s":"30"}', '{"timeout_s":1e300}', '{"timeout_s":-1}',
          '{"timeout_s":18446744073709551616}', '{"command":"npm test"}', '{"command":"echo x >> ~/.zshrc"}',
          '{"command":""}', '{"command":" "}', '{"command":1}', '{"command":null}', '{"command":["npm","test"]}',
          '{"command":{"x":"npm test"}}', '{"Command":"npm test"}', '{"COMMAND":"npm test"}',
          '{"params":{"command":"npm test"}}', '{"command":"npm test","command":1}',
          '{"command":1,"command":"npm test"}', '{"cmd":"sudo ls"}', '[]', '"a string"', 'null', '42', 'true',
          '{"x":"/ws/.env"}', '{"x":".env"}', '{"x":"~/.ssh/id_rsa"}', '{"x":"/r/gate-config/inbox.json"}',
          '{"dangerouslyDisableSandbox":true}', '{"dangerouslyDisableSandbox":"yes"}',
          '{"dangerouslyDisableSandbox":false}', '{"x":"MANY"}', '{"x":"LONG"}', '{"x":"PATHS1500"}', '{"x":"PATHS3000"}']
CRED_ANYWHERE = [".env*", "id_rsa*", "id_ed25519*", "id_ecdsa*", "*.pem", "*.key", "*.p12", "*.pfx", ".npmrc"]
HEX = re.compile(r"sha256:[0-9a-f]{64}")


def load(p):
    rows = {}
    seen = {}
    for line in open(p, encoding="utf-8"):
        sec, rid, pay = line.rstrip("\n").split("\t", 2)
        pay = HEX.sub(lambda m: seen.setdefault(m.group(0), "H%d" % len(seen)), pay)
        rows[(sec, rid)] = pay
    return rows


def has_string_command(text):
    try:
        v = json.loads(text)  # Python keeps the LAST of duplicate keys, as serde_json's Value does
    except Exception:
        return False
    return isinstance(v, dict) and isinstance(v.get("command"), str)


def strip_unknown(p):
    p = p.replace("reasons: [UnknownTool]", "reasons: []")
    p = p.replace("UnknownTool, ", "").replace(", UnknownTool", "")
    return p


def rank(p):
    p = p.split(" || ")[0]
    if p.startswith("Allow"):
        return 0
    m = re.match(r"Ask \{ card: Card \{ tier: T(\d)", p)
    if m:
        return 1 + int(m.group(1))
    if p.startswith("Deny"):
        return 9
    return -1


def untaught_refusal(view, p):
    if view.startswith("owner"):
        return p == 'Deny { reason: RefusedInAllow { reason: "%s" } }' % UNTAUGHT
    return p == 'Deny { reason: BypassRefused { reason: "%s" } }' % UNTAUGHT


def mode_allow(view, p):
    if view.startswith("owner"):
        return p == "Allow { why: OwnerChoseAllow }"
    return p.startswith('Allow { why: Bypass { consent_set_id: "cs-test-1" } }')


def refusal_text(view, p):
    k = "RefusedInAllow" if view.startswith("owner") else "BypassRefused"
    m = re.fullmatch(r'Deny \{ reason: %s \{ reason: "(.*)" \} \}' % k, p)
    return m.group(1) if m else None


def exact_rule(view, link_open, d, h, facts):
    """<lb> section 8 allowed class for an exact-name row with no string command field."""
    if view in BOUND and link_open:
        if not untaught_refusal(view, d):
            # D refused with another class first (e.g. SandboxBypass precedes UnknownTool) or denied earlier:
            return h == d, "bound-open: D not an untaught refusal, H must equal D"
        if mode_allow(view, h):
            return True, "allowed-2-allow"
        t = refusal_text(view, h)
        if t is not None and view.startswith("owner") and t in [CLS[f] for f in facts]:
            return True, "allowed-2-other-class(%s)" % ",".join(facts)
        return False, "bound-open: untaught refusal became %s" % h[:80]
    ok = strip_unknown(d) == h
    return ok, "allowed-1" if ok else "rule-1 broken"


def my_c1_match(glob):
    """My own matcher (never the crate's): the glob's last '/' component, glob rejected when it holds a bracket or
    brace or backslash or an empty, '.' or '..' component, matched case-insensitively by an anywhere credential
    pattern with fnmatch semantics (* and ? only)."""
    if not isinstance(glob, str):
        return False
    if any(c in glob for c in "[]{}\\"):
        return False
    comps = glob.split("/")
    if any(c in ("", ".", "..") for c in comps):
        return False
    last = comps[-1]
    # v2: the crate's documented name fold (POLICY: case-folded, NFKC, invisible marks dropped) - added after the
    # first run showed a fullwidth glob moving; the order check (stricter only) still applies to these rows.
    import unicodedata
    last = "".join(c for c in unicodedata.normalize("NFKC", last) if unicodedata.category(c) != "Cf")
    if "**" in last and last != "**":
        return False
    return any(fnmatch.fnmatchcase(last.lower(), p.lower()) for p in CRED_ANYWHERE)


def main(dp, hp, out):
    D, H = load(dp), load(hp)
    res = Counter(); fails = []; notes = []
    assert set(D) == set(H), "row ids differ"
    # cross-check the product's kind against my command rule (INPUT act rows)
    for (sec, rid), hp_ in H.items():
        if sec == "INPUT" and rid.endswith(":act") and ":in" in rid:
            ii = int(re.search(r":in(\d+):", rid).group(1))
            want_exec = has_string_command(INPUTS[ii])
            got_exec = hp_.startswith("input=") and " kind=Execute " in hp_
            if want_exec != got_exec:
                fails.append(("CMDRULE", rid, "my rule %s, product kind %s" % (want_exec, hp_[:120])))
    c1_moved = defaultdict(set)
    for key in sorted(D):
        sec, rid = key; d, h = D[key], H[key]
        if sec == "END":
            continue
        if sec in ("NAME", "INPUT", "STATE", "DUPNAME"):
            if sec == "NAME":
                m = re.match(r'n(\d+):(".*"):i\d:(parse|built)(?::(.*))?$', rid)
                rest = m.group(4) or "act"
                exact = int(m.group(1)) in (0, 1); cmd = False; facts = []  # rows 0 and 1 are the two exact names
            elif sec == "DUPNAME":
                exact = rid.startswith("d1"); rest = rid.split(":", 1)[1]; cmd = False; facts = []  # d1: exact name is the LAST key
                rest = "open:Console:" + rest if rest != "act" else "act"
            else:
                name = rid.split(":")[0]; exact = True
                rest = rid.split(":", 2)[2] if sec == "INPUT" else None
                facts = []
                if sec == "INPUT":
                    m = re.match(r"[^:]+:(in(\d+)|missing|cwd(\".*\")):(.*)$", rid)
                    tag = m.group(1); rest = m.group(4)
                    if m.group(2):
                        txt = INPUTS[int(m.group(2))]
                        cmd = has_string_command(txt)
                        if txt == '{"dangerouslyDisableSandbox":true}' or txt == '{"dangerouslyDisableSandbox":"yes"}':
                            facts = ["flag"]
                    elif m.group(3) is not None:
                        cmd = False; facts = ["cwd"] if json.loads(m.group(3)) != "/abs" else []
                    else:
                        cmd = False
                else:  # STATE
                    m = re.match(r"[^:]+:(\{.*?\}):(.*)$", rid)
                    if m is None:  # GRANT-ERR meta rows: must be byte-equal
                        if d != h:
                            fails.append((sec, rid, "meta row moved"))
                        res[sec + ":meta"] += 1
                        continue
                    cmd = False; rest = m.group(2)
            if d == h and (not exact or cmd):
                res[sec + ":equal"] += 1
                continue
            if not exact or cmd:
                fails.append((sec, rid, "moved: D=%s | H=%s" % (d[:160], h[:160])))
                continue
            if rest == "act" or rest.endswith(":act") or rest == "act":
                dd = d.replace("strict=Some(NotTaught)", "strict=Some(OwnPeerRead)")
                ok = dd == h
                res[sec + (":act-mark" if ok else ":act-BAD")] += 1
                if not ok:
                    fails.append((sec, rid, "act differs beyond the mark"))
                continue
            parts = rest.split(":")
            view = parts[-1]
            link_open = not any(p in ("closed",) for p in parts) and not any(p in ("stopped", "paused") for p in parts)
            dmain, hmain = d.split(" || ")[0], h.split(" || ")[0]
            if " || " in d or " || " in h:
                if d.split(" || ")[1:] != h.split(" || ")[1:]:
                    fails.append((sec, rid, "resolve differs"))
            ok, why = exact_rule(view, link_open, dmain, hmain, facts)
            res[sec + ":" + why.split("(")[0]] += 1
            if not ok:
                fails.append((sec, rid, why + " | D=%s | H=%s" % (dmain[:140], hmain[:140])))
        elif sec in ("OTHER", "R2"):
            if d != h:
                fails.append((sec, rid, "moved: D=%s | H=%s" % (d[:140], h[:140])))
            else:
                res[sec + ":equal"] += 1
        elif sec == "C1":
            m = re.match(r"g(\d+):(.*):p(\d):(.*)$", rid)
            gtxt = m.group(2); rest = m.group(4)
            try:
                g = json.loads(gtxt)
            except Exception:
                g = gtxt
            mine = my_c1_match(g)
            if rest != "act" and mine and rank(h) < 4:
                fails.append(("C1", rid, "my matcher says credential, H below a T3 ask: %s" % h[:120]))
            if rest == "act" and mine and "role: Read" not in h:
                fails.append(("C1", rid, "my matcher says credential, no Read target at H"))
            if d == h:
                res["C1:equal"] += 1
                continue
            if rest == "act":
                c1_moved[gtxt].add("act")
                if not mine:
                    fails.append(("C1", rid, "target added where my matcher says no: H=%s" % h[:200]))
                res["C1:act-moved"] += 1
                continue
            rd, rh = rank(d), rank(h)
            c1_moved[gtxt].add(rest.split(":")[-1])
            if not mine:
                fails.append(("C1", rid, "answer moved where my matcher says no"))
            elif rh < rd:
                fails.append(("C1", rid, "LOOSER: D=%s | H=%s" % (d[:120], h[:120])))
            elif rh == rd:
                res["C1:same-rank-changed"] += 1
                notes.append(("C1-same-rank", rid, d[:110], h[:110]))
            else:
                res["C1:stricter"] += 1
        elif sec == "C2":
            if d != h:
                comps = rid.replace("/", "\\").split("\\")
                hit = any(c.split(".")[0].rstrip(" .").upper() == "CLOCK$" for c in comps)
                if not hit or h != 'Critical("reserved device name")':
                    fails.append(("C2", rid, "D=%s H=%s" % (d, h)))
                else:
                    res["C2:clock-critical"] += 1
                    notes.append(("C2-moved", rid, d, h))
            else:
                res["C2:equal"] += 1
    with open(out, "w") as f:
        for k in sorted(res):
            f.write("COUNT %s %d\n" % (k, res[k]))
        for x in fails:
            f.write("FAIL %s\n" % (x,))
        for x in notes:
            f.write("NOTE %s\n" % (x,))
        for g in sorted(c1_moved):
            f.write("C1MOVED %s %s\n" % (g, sorted(c1_moved[g])))
    print("rows", len(D), "fails", len(fails), "notes", len(notes))
    for k in sorted(res):
        print("COUNT", k, res[k])
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
