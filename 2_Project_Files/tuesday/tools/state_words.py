#!/usr/bin/env python3
"""state_words.py: list the kit's words that main's movement since drafting may have made false (design B3059 K16a; B3062).

A BARE CALL (no arguments) prints this usage and exits 2. It never writes anything.
  python3 -I state_words.py <kit.md> --repo <git dir> --drafting-base <sha> --base <BASE sha> [--lane NAME]... [--whole]

WHY: stamp checklist item 16. A kit drafted at one main and stamped at a later one carries words that were true at
drafting: "in build, not landed", "open", "owed", a lane named as in flight. Kit B2714A's frozen history text
H-NOTDONE said the sign-in lane was "in build, not landed"; pull request 214 (the sign-in on app open) landed after
its drafting base d1092ee0. Frozen texts are copied into records verbatim, so a stale state word becomes a false record.

WHAT IT DOES
  1. Compare: `git rev-list --count` drafting-base..BASE (ahead) and BASE..drafting-base (behind; > 0 means the
     drafting base is not an ancestor: printed, and the landed list is still taken from drafting..BASE).
  2. Landed: every `(#N)` in the subjects of drafting..BASE (the squash-merge form), with its subject.
  3. Hits, only when main MOVED (ahead > 0):
     STATE   a state word (`not landed|in build|in flight|open|owed`, ignore case, word-bounded) on a line of a
             FROZEN text: every fenced block of the kit (or the whole kit with --whole);
     LANDED  a landed PR number written as `#N`, `PR N`, `pull request N` or in a `pull requests A, B and N` run,
             anywhere in the kit;
     LANE    a --lane NAME (seat or lane id, e.g. X299), word-bounded, anywhere in the kit.
     When main did NOT move the state words are printed as INFO (true as drafted) and are not hits.
  CONTROL: before the scan, the state-word pattern must match a planted line ("this lane is in build") and the
  kit must hold at least one fenced block (unless --whole). A control that does not fire is NOT-RUN.
VERDICTS: rc 1 FAIL on any hit (each one is corrected in the Stamp or held by name: checker item K16b, never this
tool). rc 3 NOT-RUN when git cannot read either sha or a control does not fire. rc 0 PASS with 0 hits. rc 2 usage.
Read verbs only (rev-list, log) in the clone you pass. Arms: tests/state_words_arms.sh.
"""
import argparse, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import kitparse as kp  # noqa: E402

NAME = "state_words"
STATE = re.compile(r"(?<![A-Za-z])(not landed|in build|in flight|open|owed)(?![A-Za-z])", re.I)


def pr_rx(n):
    return re.compile(r"(?:#|\bPR\s*|\bpull requests?\s+(?:\d+(?:,\s*|\s+and\s+|\s*/\s*))*)%s(?!\d)" % n, re.I)


def main():
    if len(sys.argv) == 1:
        print(__doc__.split("WHY:")[0].strip(), file=sys.stderr)
        return 2
    ap = argparse.ArgumentParser()
    ap.add_argument("kit")
    ap.add_argument("--repo", required=True)
    ap.add_argument("--drafting-base", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--lane", action="append", default=[])
    ap.add_argument("--whole", action="store_true")
    a = ap.parse_args()
    print(kp.lib_line())
    kit = kp.read(a.kit)
    print(f"KIT {a.kit} sha256 {kp.sha256_file(a.kit)}")
    for s in (a.drafting_base, a.base):
        rc, _, err = kp.git(a.repo, "rev-parse", "--verify", "-q", f"{s}^{{commit}}")
        if rc != 0:
            print(f"NOT-RUN: git cannot read {s} in {a.repo}: {err.strip() or 'not a commit'}", file=sys.stderr)
            return kp.result(NAME, "NOT-RUN")
    _, ah, _ = kp.git(a.repo, "rev-list", "--count", f"{a.drafting_base}..{a.base}")
    _, bh, _ = kp.git(a.repo, "rev-list", "--count", f"{a.base}..{a.drafting_base}")
    ahead, behind = int(ah.decode().strip()), int(bh.decode().strip())
    print(f"compare drafting {a.drafting_base[:12]} .. BASE {a.base[:12]}: ahead {ahead} behind {behind}")
    _, lg, _ = kp.git(a.repo, "log", "--format=%h %s", f"{a.drafting_base}..{a.base}")
    landed = []
    for line in lg.decode("utf-8", "replace").split("\n"):
        for m in re.finditer(r"\(#(\d+)\)\s*$", line):
            landed.append((m.group(1), line))
    print(f"landed since drafting: {len(landed)} PR(s)")
    for n, line in landed:
        print(f"  #{n}: {line[:150]}")

    # control 1: the pattern fires on a planted line
    if not STATE.search("this lane is in build"):
        print("NOT-RUN: CONTROL the state-word pattern did not match the planted line")
        return kp.result(NAME, "NOT-RUN")
    print("CONTROL planted 'this lane is in build': matched (FIRED)")
    lines = kit.split("\n")
    if a.whole:
        frozen = [(i, l) for i, l in enumerate(lines, 1)]
        print(f"frame: the whole kit ({len(lines)} lines)")
    else:
        blocks = kp.all_fenced(kit)
        frozen = [(start + j, l) for start, _, bl in blocks for j, l in enumerate(bl)]
        print(f"frame: {len(blocks)} fenced block(s), {len(frozen)} frozen line(s) (control: > 0 blocks)")
        if not blocks:
            print("NOT-RUN: the kit holds no fenced (frozen) block; pass --whole to scan the whole kit")
            return kp.result(NAME, "NOT-RUN")

    hits = []
    for i, l in frozen:
        for w in sorted({m.group(1).lower() for m in STATE.finditer(l)}):
            hits.append(("STATE", i, w, l.strip()))
    if ahead == 0:
        for k, i, w, l in hits:
            print(f"INFO (main not moved, true as drafted) line {i} '{w}': {l[:120]}")
        hits = []
    for n, subj in landed:
        rx = pr_rx(n)
        for i, l in enumerate(lines, 1):
            if rx.search(l):
                hits.append(("LANDED", i, f"#{n} {subj.split(' ', 1)[1][:70]}", l.strip()))
    for name in a.lane:
        rx = re.compile(r"(?<![A-Za-z0-9])%s(?![0-9])" % re.escape(name), re.I)
        for i, l in enumerate(lines, 1):
            if rx.search(l):
                hits.append(("LANE", i, name, l.strip()))
    if hits:
        print("\n| kind | kit line | word / landed fact | text (first 140) |")
        print("|---|---|---|---|")
        for k, i, w, l in hits:
            print(f"| {k} | {i} | {w} | {l[:140]} |")
    print(f"\nhits: {len(hits)} (STATE {sum(1 for h in hits if h[0] == 'STATE')}, LANDED "
          f"{sum(1 for h in hits if h[0] == 'LANDED')}, LANE {sum(1 for h in hits if h[0] == 'LANE')})")
    return kp.result(NAME, "FAIL" if hits else "PASS")


if __name__ == "__main__":
    sys.exit(main())
