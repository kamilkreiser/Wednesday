#!/usr/bin/env python3
"""base_blobs_check.py: the kit's REFUSE AT ONCE blob table against BASE, by program (design B3059 K18; B3062).

A BARE CALL (no arguments) prints this usage and exits 2. It never writes anything.
  python3 -I base_blobs_check.py <kit.md> --repo <git dir> --ref <BASE sha> [--drafting-base <sha>] [--owned <file>]
  python3 -I base_blobs_check.py <kit.md> --gh <owner/repo> --ref <BASE sha>      (GET only; GH_CONFIG_DIR from env)

WHY: a kit pins the blob of every file it edits (REFUSE AT ONCE: `LP` 717b0db128 ...). If main moved after
drafting, the stamp must show each pinned prefix still equals BASE, or the E-table and the AFTER hashes no longer
apply. On 2026-12-11 Tuesday checked B3050A's 15 prefixes by 15 hand-run contents GETs; this does it in one call.

WHAT IT DOES
  1. Every `ALIAS` <7-40 hex> pair in a `## REFUSE AT ONCE` section: the alias is resolved through the kit's own
     alias lines, the blob at BASE is read (`git rev-parse <ref>:<path>` in a scratch clone, or a contents GET), and
     the row prints EQUAL / DIFFER / MISSING (no such path at BASE) / UNRESOLVED (alias not defined).
  2. With --drafting-base: the files changed drafting-base..BASE (`git diff --name-only`), intersected with the
     kit's OWNED PATHS (or --owned <file>, one repo path per line: the lane's owned_*.txt). Any owned file changed
     since drafting is a FAIL even when the kit pins no blob for it.
VERDICTS: rc 1 FAIL on any DIFFER, MISSING, UNRESOLVED or owned-file change. rc 3 NOT-RUN when the kit holds no
blob pair (0 pairs is never a PASS: the pair count is printed as the control), when git or gh cannot read, or when
--gh is given without GH_CONFIG_DIR in the environment. rc 0 PASS when every pair is EQUAL (and the owned
intersection, when asked, is empty). rc 2 usage.
Read verbs only (rev-parse, diff --name-only) in the clone you pass; `gh api -X GET` only.
Arms: tests/base_blobs_check_arms.sh.
"""
import argparse, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import kitparse as kp  # noqa: E402

NAME = "base_blobs_check"


def gh_blob(repo, ref, path):
    r = subprocess.run(["gh", "api", "-X", "GET", f"repos/{repo}/contents/{path}?ref={ref}"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        if "Not Found" in r.stderr or "404" in r.stderr:
            return None, ""
        raise RuntimeError(f"gh api contents {path} rc {r.returncode}: {r.stderr.strip()[:300]}")
    return json.loads(r.stdout).get("sha"), ""


def main():
    if len(sys.argv) == 1:
        print(__doc__.split("WHY:")[0].strip(), file=sys.stderr)
        return 2
    ap = argparse.ArgumentParser()
    ap.add_argument("kit")
    ap.add_argument("--repo")
    ap.add_argument("--gh")
    ap.add_argument("--ref", required=True)
    ap.add_argument("--drafting-base")
    ap.add_argument("--owned")
    a = ap.parse_args()
    if bool(a.repo) == bool(a.gh):
        print("usage: base_blobs_check.py <kit> (--repo <git dir> | --gh <owner/repo>) --ref <sha> ...", file=sys.stderr)
        return 2
    if a.gh and not os.environ.get("GH_CONFIG_DIR"):
        print("NOT-RUN: --gh needs the project's GH_CONFIG_DIR exported by the caller; none is set", file=sys.stderr)
        return kp.result(NAME, "NOT-RUN")
    if a.drafting_base and not a.repo:
        print("usage: --drafting-base needs --repo (the compare is a local `git diff --name-only`)", file=sys.stderr)
        return 2
    print(kp.lib_line())
    kit = kp.read(a.kit)
    print(f"KIT {a.kit} sha256 {kp.sha256_file(a.kit)}")
    al = kp.aliases(kit)
    pairs = kp.blob_pairs(kit, al)
    print(f"BASE {a.ref} via {'git ' + a.repo if a.repo else 'gh GET ' + a.gh}")
    print(f"blob pairs in REFUSE AT ONCE: {len(pairs)} (control: the count must be > 0)")
    if not pairs:
        print("NOT-RUN: the kit pins no blob in a REFUSE AT ONCE section; nothing was compared")
        return kp.result(NAME, "NOT-RUN")
    bad = []
    print("\n| alias | path | kit prefix | blob at BASE | verdict |")
    print("|---|---|---|---|---|")
    for p in pairs:
        if len(p["paths"]) != 1:
            print(f"| {p['token']} | (resolves to {len(p['paths'])} paths) | {p['prefix']} | - | UNRESOLVED |")
            bad.append(f"UNRESOLVED {p['token']}")
            continue
        path = p["paths"][0]
        try:
            if a.repo:
                rc, out, err = kp.git(a.repo, "rev-parse", "--verify", "-q", f"{a.ref}:{path}")
                if rc != 0:
                    rc2, _, err2 = kp.git(a.repo, "rev-parse", "--verify", "-q", f"{a.ref}^{{commit}}")
                    if rc2 != 0:
                        raise RuntimeError(f"git cannot read {a.ref}: {err2.strip() or 'not a commit in ' + a.repo}")
                    sha = None
                else:
                    sha = out.decode().strip()
            else:
                sha, _ = gh_blob(a.gh, a.ref, path)
        except Exception as e:
            print(f"NOT-RUN: {e}", file=sys.stderr)
            return kp.result(NAME, "NOT-RUN")
        if sha is None:
            v = "MISSING"
        elif sha.startswith(p["prefix"]):
            v = "EQUAL"
        else:
            v = "DIFFER"
        print(f"| {p['token']} | {path} | {p['prefix']} | {(sha or '-')[:16]} | {v} |")
        if v != "EQUAL":
            bad.append(f"{v} {p['token']}")
    eq = sum(1 for p in pairs) - len(bad)
    print(f"\nblobs: {eq} EQUAL of {len(pairs)}")
    if a.drafting_base:
        if a.owned:
            owned = [l.strip() for l in kp.read(a.owned).split("\n") if l.strip()]
            osrc = f"--owned {a.owned}"
        else:
            owned, toks = kp.owned_paths(kit, al)
            osrc = f"kit OWNED PATHS ({len(toks)} tokens)"
        print(f"owned list: {len(owned)} paths from {osrc}")
        if not owned:
            print("NOT-RUN: --drafting-base asked for the owned intersection, but no owned list was found")
            return kp.result(NAME, "NOT-RUN")
        rc, out, err = kp.git(a.repo, "diff", "--name-only", "--no-renames", a.drafting_base, a.ref)
        if rc != 0:
            print(f"NOT-RUN: git diff {a.drafting_base}..{a.ref} rc {rc}: {err.strip()}", file=sys.stderr)
            return kp.result(NAME, "NOT-RUN")
        changed = [l for l in out.decode().split("\n") if l]
        rc, cnt, _ = kp.git(a.repo, "rev-list", "--count", f"{a.drafting_base}..{a.ref}")
        print(f"drafting base {a.drafting_base} .. BASE: {cnt.decode().strip()} commit(s), {len(changed)} file(s) changed")
        for c in changed:
            print(f"  changed: {c}{'   <- OWNED' if c in owned else ''}")
        inter = [c for c in changed if c in owned]
        print(f"owned files changed since drafting: {len(inter)}")
        bad.extend(f"OWNED-CHANGED {c}" for c in inter)
    for b in bad:
        print(f"FAIL: {b}")
    return kp.result(NAME, "FAIL" if bad else "PASS")


if __name__ == "__main__":
    sys.exit(main())
