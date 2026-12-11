"""KNOWN-TOOLS differential comparer (scratch only). Written from the brief section 8 and docs/POLICY.md, not ported
from the engine. Usage: python3 -B -I compare.py <main-output> <head-output>. Exit 0: every difference is in the
allowed class; exit 1: at least one failure (printed, up to 40)."""
import sys

UNKNOWN = '"a tool the gate has not been taught"'
MODE_BOUND = {"owner_still", "owner_terminal", "both_live", "both_live_shell"}
OWNER = {"owner_still", "owner_terminal"}
CLOSED = {"closed", "closed_grant"}
SANDBOX_FLAG_INPUTS = None  # set from the header-free rule below: inputs 22 and 23 carry dangerouslyDisableSandbox


def load(p):
    H, F, P, meta = {}, {}, {}, []
    with open(p, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("#"):
                meta.append(line)
                continue
            kind, rest = line.split("\t", 1)
            parts = rest.split("\t")
            if kind == "H":
                H[tuple(parts[:4])] = parts[4]
            elif kind == "P":
                P[tuple(parts[:4])] = parts[4]
            elif kind == "F":
                F[tuple(parts[:6])] = "\t".join(parts[6:])
            else:
                raise SystemExit(f"unknown line kind {kind!r}")
    return H, F, P, meta


def strip_unknown(d):
    return d.replace("reasons: [UnknownTool]", "reasons: []").replace("reasons: [UnknownTool, ", "reasons: [")


def judge(key, main, head, sandbox_inputs):
    name, ii, state, cmd, surface, view = key
    if cmd == "cmd=1":
        return "fail: a command-carrying input changed"
    if view not in MODE_BOUND or state in CLOSED:
        return "allowed-1" if head == strip_unknown(main) and head != main else "fail: rule (1) not met"
    owner = view in OWNER
    want_main = (
        "Deny { reason: RefusedInAllow { reason: %s } }" if owner else "Deny { reason: BypassRefused { reason: %s } }"
    ) % UNKNOWN
    if main != want_main:
        return "fail: main was not the untaught refusal"
    if owner:
        if head == "Allow { why: OwnerChoseAllow }":
            return "allowed-2-allow"
        other_class = state == "rel_cwd" or ii in sandbox_inputs
        if other_class and head.startswith("Deny { reason: RefusedInAllow { reason: ") and UNKNOWN not in head:
            return "allowed-2-other-class"
        return "fail: owner view head not allowed nor another class"
    if head == 'Allow { why: Bypass { consent_set_id: "cs-test-1" } }':
        return "allowed-2-allow"
    return "fail: both-agree head not allowed"


def main():
    mh, mf, mp, mmeta = load(sys.argv[1])
    hh, hf, hp, hmeta = load(sys.argv[2])
    print("main:", mmeta)
    print("head:", hmeta)
    sandbox_inputs = {"22", "23"}
    fails, counts = [], {}

    def note(c):
        counts[c] = counts.get(c, 0) + 1

    if set(mh) != set(hh) or set(mf) != set(hf) or set(mp) != set(hp):
        fails.append(("key sets differ", len(set(mh) ^ set(hh)), len(set(mf) ^ set(hf)), len(set(mp) ^ set(hp))))
    for k in mh.keys() & hh.keys():
        if mh[k] == hh[k]:
            note("equal-hashed")
        else:
            fails.append(("hashed row differs", k))
    for k in mp.keys() & hp.keys():
        if mp[k] == hp[k]:
            note("equal-parse-error")
        else:
            fails.append(("parse error differs", k))
    for k in mf.keys() & hf.keys():
        if mf[k] == hf[k]:
            note("equal-full")
            continue
        v = judge(k, mf[k], hf[k], sandbox_inputs)
        if v.startswith("fail"):
            fails.append((v, k, mf[k][:300], hf[k][:300]))
        else:
            note(v)
    for c in sorted(counts):
        print(f"{c}: {counts[c]}")
    print(f"failures: {len(fails)}")
    for f in fails[:40]:
        print("FAIL", f)
    sys.exit(1 if fails else 0)


main()
