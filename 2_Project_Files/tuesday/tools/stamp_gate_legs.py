#!/usr/bin/env python3
"""stamp_gate_legs.py: the in-process legs of stamp_gate.sh (design B3059 K2a, K5, K7, K8, K9, K12, K21; B3066).

A BARE CALL (no arguments) prints this usage and exits 2. It never writes anything. Each leg prints its lines and one
`RESULT <leg>: PASS|FAIL|NOT-RUN`; rc 0 PASS / 1 FAIL / 2 usage / 3 NOT-RUN. stamp_gate.sh calls them; they also run alone.
  stamp_gate_legs.py who_decided <kit> --client-project P [--dq <decision_queue.sh>]
  stamp_gate_legs.py lane_live   <kit> --key K... --file F...
  stamp_gate_legs.py clock       <kit> [--stamp-brief <stamp_brief.py>]
  stamp_gate_legs.py model_row   <kit> [--models <models_latest.json>]
  stamp_gate_legs.py tools_sha   <kit> [--tool F]...
  stamp_gate_legs.py sidecar_pick <kit> [--n 5]
  stamp_gate_legs.py never_run   <kit> --report <drafter report>
  stamp_gate_legs.py post        <kit>

WHY each leg is what it is (the stamp checklist lesson 2026-11-18 items; design B3059 section 1a):
  who_decided  item 2: grep `product owner|ruling|ruled|Kam|decided|agreed` (ignore case); every card id on a hit line
               (`<words>-MMDD`) is read with `decision_queue.sh show <id>` (a read); the client_project in the
               `status:` line's parentheses must equal --client-project. FAIL on any mismatch. A hit line with no card
               id is LISTED for the checker (K2b) and the coordinator (K2c): never decided here. A kebab token that
               `show` does not know is printed NOT-A-CARD.
  lane_live    item 9: every line of the --file files holding a --key (word-bounded, ignore case) is printed; FAIL when
               any hit line holds DROPPED or HELD (the coordinator reads whether it still binds: K9 is M + C).
  clock        item 7: the CLOCK_X pattern is READ from stamp_brief.py's own source (one pattern, never a copy), then
               the whole kit is grepped. FAIL on any hit.
  model_row    S5: the kit's `BRIEF_SEAT_LEVEL=<level>` -> models_latest.json levels.<level>.model_id. FAIL when the kit
               names a claude- model id that differs; NOT-RUN when the kit names no level.
  tools_sha    S6 and the receipt's TOOLS lines: every file under the kit's `<src>` alias (or each --tool) prints sha256
               (first 16 hex) and is compared with the blob tracked at HEAD in the git repo that holds it. DIFFER is
               FAIL (someone's copy, not the instrument); UNTRACKED is NOT-RUN.
  sidecar_pick K5: five lines of `<kit>.measured` chosen by random.SystemRandom, for the checker to re-run. LISTED.
  never_run    K12: drafter-report lines saying NOT RUN / never run, for the checker. LISTED.
  post         item 8, after stamp_brief.py: bytes > 0; last line is `READ-WHOLE-BY-TUESDAY: DONE`; no line holds four
               underscores; no temp sibling (`<kit>.tmp*`, `<kit>~`, `.<name>.sw?`, `.<name>.tmp*`). FAIL on any.
Every zero carries a control that fired, printed; a control that does not fire is NOT-RUN.
"""
import glob, json, os, random, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import kitparse as kp  # noqa: E402

HERE = os.path.dirname(os.path.realpath(__file__))
DQ = os.path.join(HERE, "..", "..", "tools", "decision_queue.sh")
MODELS = os.path.join(HERE, "..", "..", "..", "0_Brain", "dashboard", "data", "models_latest.json")
RULING = re.compile(r"product owner|ruling|ruled|\bKam\b|decided|agreed", re.I)
CARD = re.compile(r"\b[a-z][a-z0-9]*(?:-[a-z0-9]+)+-\d{4}\b")


def args(av, name, many=False, default=None):
    vals = [av[i + 1] for i, x in enumerate(av[:-1]) if x == name]
    return vals if many else (vals[-1] if vals else default)


def who_decided(kit, av):
    cp = args(av, "--client-project")
    dq = args(av, "--dq", default=DQ)
    if not cp:
        print("NOT-RUN: no --client-project (the lane's project)")
        return "NOT-RUN"
    if not RULING.search("this was ruled by Kam"):
        print("NOT-RUN: CONTROL the ruling pattern did not match its planted line")
        return "NOT-RUN"
    print("CONTROL planted 'this was ruled by Kam': matched (FIRED)")
    hits = [(i, l) for i, l in enumerate(kp.read(kit).split("\n"), 1) if RULING.search(l)]
    print(f"ruling-word hit lines: {len(hits)}")
    bad, cards, noid = 0, 0, 0
    for i, l in hits:
        ids = sorted(set(CARD.findall(l)))
        if not ids:
            noid += 1
            print(f"LISTED (no card id; checker K2b / coordinator K2c) line {i}: {l.strip()[:160]}")
            continue
        for cid in ids:
            r = subprocess.run(["bash", dq, "show", cid], capture_output=True, text=True)
            m = re.search(r"^status:\s*\S+\s*\(([^)]*)\)", r.stdout, re.M)
            if r.returncode != 0 or not m:
                print(f"NOT-A-CARD line {i} '{cid}': show rc {r.returncode} {(r.stderr or r.stdout).strip()[:100]}")
                continue
            cards += 1
            ok = m.group(1).strip() == cp
            bad += 0 if ok else 1
            print(f"{'MATCH' if ok else 'FAIL: PROJECT DIFFERS'} line {i} card {cid}: client_project "
                  f"'{m.group(1).strip()}' vs lane '{cp}'")
    print(f"cards read {cards}, project mismatches {bad}, hit lines without a card id {noid}")
    return "FAIL" if bad else "PASS"


def lane_live(kit, av):
    keys, files = args(av, "--key", True), args(av, "--file", True)
    if not keys or not files:
        print("NOT-RUN: lane_live needs --key and --file (the pickup and today's note)")
        return "NOT-RUN"
    rxs = [re.compile(r"(?<![A-Za-z0-9])%s(?![0-9])" % re.escape(k), re.I) for k in keys]
    if not rxs[0].search(f"planted line naming {keys[0]} as HELD"):
        print("NOT-RUN: CONTROL the key pattern did not match its planted line")
        return "NOT-RUN"
    print(f"CONTROL planted line naming {keys[0]}: matched (FIRED)")
    held = n = 0
    for f in files:
        if not os.path.isfile(f):
            print(f"NOT-RUN: {f} is not a file")
            return "NOT-RUN"
        for i, l in enumerate(kp.read(f).split("\n"), 1):
            if any(r.search(l) for r in rxs):
                n += 1
                h = re.search(r"\b(DROPPED|HELD)\b", l) is not None
                held += h
                print(f"{'HELD/DROPPED' if h else 'HIT'} {os.path.basename(f)}:{i}: {l.strip()[:200]}")
    print(f"hit lines {n}, DROPPED/HELD among them {held} (the coordinator reads whether each still binds)")
    return "FAIL" if held else "PASS"


def clock(kit, av):
    sb = args(av, "--stamp-brief", default=os.path.join(HERE, "stamp_brief.py"))
    m = re.search(r'^CLOCK_X\s*=\s*re\.compile\(r"([^"]+)"\)', kp.read(sb), re.M)
    if not m:
        print(f"NOT-RUN: no `CLOCK_X = re.compile(r\"...\")` line in {sb}")
        return "NOT-RUN"
    rx = re.compile(m.group(1))
    print(f"CLOCK_X from {sb} (sha256 {kp.sha256_file(sb)[:16]}): {m.group(1)}")
    if not rx.search("start 08:2x"):
        print("NOT-RUN: CONTROL CLOCK_X did not match the planted '08:2x'")
        return "NOT-RUN"
    print("CONTROL planted 'start 08:2x': matched (FIRED)")
    hits = [(i, l) for i, l in enumerate(kp.read(kit).split("\n"), 1) if rx.search(l)]
    for i, l in hits:
        print(f"FAIL: TYPED CLOCK line {i} '{rx.search(l).group(0)}': {l.strip()[:160]}")
    print(f"typed-clock lines: {len(hits)}")
    return "FAIL" if hits else "PASS"


def model_row(kit, av):
    mf = args(av, "--models", default=MODELS)
    t = kp.read(kit)
    lv = sorted(set(re.findall(r"BRIEF_SEAT_LEVEL=([a-z0-9-]+)", t)))
    if not lv:
        print("NOT-RUN: the kit names no BRIEF_SEAT_LEVEL=<level>")
        return "NOT-RUN"
    try:
        levels = json.load(open(mf)).get("levels", {})
    except (OSError, ValueError) as e:
        print(f"NOT-RUN: cannot read {mf}: {e}")
        return "NOT-RUN"
    named = sorted(set(re.findall(r"\bclaude-[a-z]+-\d+-\d+\b", t)))
    bad = 0
    for l in lv:
        mid = (levels.get(l) or {}).get("model_id")
        if not mid:
            print(f"FAIL: level {l} not in {mf}")
            bad += 1
            continue
        print(f"BRIEF_SEAT_LEVEL={l} -> {mid} (models_latest.json levels.{l}.model_id)")
        for n in named:
            if n.split("-")[1] == l and n != mid:
                print(f"FAIL: the kit names {n}, models_latest says {mid}")
                bad += 1
    if len(lv) > 1:
        print(f"FAIL: the kit names {len(lv)} levels: {lv}")
        bad += 1
    return "FAIL" if bad else "PASS"


def tools_sha(kit, av):
    tools = args(av, "--tool", True)
    if not tools:
        src = kp.aliases(kp.read(kit)).get("<src>")
        if not src or not os.path.isdir(src):
            print(f"NOT-RUN: no --tool and the kit's `<src>` alias is {'absent' if not src else 'not a directory: ' + src}")
            return "NOT-RUN"
        tools = sorted(p for p in glob.glob(os.path.join(src, "*")) if os.path.isfile(p))
        print(f"<src> = {src}: {len(tools)} file(s)")
    if not tools:
        print("NOT-RUN: no tool file to pin")
        return "NOT-RUN"
    bad = unt = 0
    for f in tools:
        f = os.path.realpath(f)
        d = os.path.dirname(f)
        top = subprocess.run(["git", "-C", d, "rev-parse", "--show-toplevel"], capture_output=True, text=True)
        cur = kp.sha256_file(f)
        if top.returncode != 0:
            print(f"UNTRACKED {f} sha256 {cur[:16]} (no git repo: {top.stderr.strip()[:80]})")
            unt += 1
            continue
        rel = os.path.relpath(f, top.stdout.strip())
        rc, out, err = kp.git(top.stdout.strip(), "show", f"HEAD:{rel}")
        if rc != 0:
            print(f"UNTRACKED {rel} sha256 {cur[:16]} (not at HEAD: {err.strip()[:80]})")
            unt += 1
            continue
        import hashlib
        tr = hashlib.sha256(out).hexdigest()
        ok = tr == cur
        bad += 0 if ok else 1
        print(f"{'EQUAL' if ok else 'FAIL: DIFFER'} {rel} sha256 {cur[:16]} tracked {tr[:16]}")
    print(f"tools {len(tools)}: differ {bad}, untracked {unt}")
    return "FAIL" if bad else ("NOT-RUN" if unt else "PASS")


def sidecar_pick(kit, av):
    side = kit + ".measured"
    if not os.path.isfile(side):
        print(f"NOT-RUN: no sidecar {side}")
        return "NOT-RUN"
    lines = [l for l in kp.read(side).split("\n") if "|" in l and "TODO" not in l]
    n = int(args(av, "--n", default="5"))
    pick = random.SystemRandom().sample(lines, min(n, len(lines)))
    print(f"sidecar {side}: {len(lines)} measured line(s); {len(pick)} chosen at random for the checker to re-run:")
    for l in pick:
        print(f"RE-RUN: {l.strip()[:200]}")
    return "PASS" if pick else "NOT-RUN"


def never_run(kit, av):
    rep = args(av, "--report")
    if not rep or not os.path.isfile(rep):
        print("NOT-RUN: no --report (the drafter report)")
        return "NOT-RUN"
    rx = re.compile(r"\bNOT[ -]RUN\b|\bnever run\b|\bnot run\b", re.I)
    hits = [(i, l) for i, l in enumerate(kp.read(rep).split("\n"), 1) if rx.search(l)]
    for i, l in hits:
        print(f"LISTED (checker runs it or writes the never-run mark) report line {i}: {l.strip()[:180]}")
    print(f"never-run lines: {len(hits)} (control: the pattern matches 'NOT RUN': "
          f"{'FIRED' if rx.search('NOT RUN') else 'DID NOT FIRE'})")
    return "PASS"


def post(kit, av):
    bad = 0
    size = os.path.getsize(kit) if os.path.isfile(kit) else -1
    print(f"bytes {size}")
    if size <= 0:
        print("FAIL: the kit is empty or absent")
        return "FAIL"
    t = kp.read(kit)
    last = t.rstrip("\n").split("\n")[-1]
    ok = last.strip() == "READ-WHOLE-BY-TUESDAY: DONE"
    bad += 0 if ok else 1
    print(f"{'OK' if ok else 'FAIL:'} last line: {last[:120]!r}")
    if "____" not in "slot ____":
        print("NOT-RUN: CONTROL the slot test did not fire")
        return "NOT-RUN"
    slots = [i for i, l in enumerate(t.split("\n"), 1) if "____" in l]
    bad += 1 if slots else 0
    print(f"{'FAIL:' if slots else 'OK'} lines with four underscores: {len(slots)} {slots[:10]} (control planted: FIRED)")
    d, b = os.path.dirname(os.path.abspath(kit)), os.path.basename(kit)
    temps = sorted(set(glob.glob(os.path.join(d, glob.escape(b) + ".tmp*")) + glob.glob(os.path.join(d, glob.escape(b) + "~"))
                       + glob.glob(os.path.join(d, "." + glob.escape(b) + ".sw?"))
                       + glob.glob(os.path.join(d, "." + glob.escape(b) + ".tmp*"))))
    bad += 1 if temps else 0
    print(f"{'FAIL:' if temps else 'OK'} temp siblings: {len(temps)} {[os.path.basename(x) for x in temps]}")
    return "FAIL" if bad else "PASS"


LEGS = {"who_decided": who_decided, "lane_live": lane_live, "clock": clock, "model_row": model_row,
        "tools_sha": tools_sha, "sidecar_pick": sidecar_pick, "never_run": never_run, "post": post}


def main():
    av = sys.argv[1:]
    if len(av) < 2 or av[0] not in LEGS:
        print(__doc__.split("WHY each")[0].strip(), file=sys.stderr)
        return 2
    leg, kit = av[0], av[1]
    if leg != "post" and not os.path.isfile(kit):
        print(f"NOT-RUN: no kit {kit}")
        return kp.result(leg, "NOT-RUN")
    return kp.result(leg, LEGS[leg](kit, av[2:]))


if __name__ == "__main__":
    sys.exit(main())
