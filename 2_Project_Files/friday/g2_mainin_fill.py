#!/usr/bin/env python3
"""g2_mainin_fill.py: fill the PC-UNINSTALL-GUARD-2 ADDENDUM-1 main-in order for the main of NOW.

usage: g2_mainin_fill.py [--out-dir DIR] [--allow-main SHA] [--assume-main SHA] [--replace]

Modelled on a16_fill.py, but it computes its own values, with git READ verbs only, against the
project repository (ls-remote, cat-file, merge-base, diff, rev-parse); it makes no clone, no merge
and writes no git object. Steps:
  1. main = `ls-remote origin main` (or --assume-main, a test aid: the output then says ASSUMED).
     Main must be one of the two candidates below, or equal to --allow-main.
  2. main's commit is in the local repository; merge-base(lane head, main) is the lane's base.
  3. The lane changed exactly its four files (status M); main changed none of the lane's three
     code files; the one path both sides changed is BACKLOG.md.
  4. BACKLOG.md: the base file is a byte prefix of the lane's and of main's; the lane added 5 lines.
     Resolved file = main's whole file, then the lane's bytes after the base (its 5 lines).
  5. The merged tree is computed: main's tree with the lane's three blobs and the resolved
     BACKLOG.md blob put in (sha1 over git's object format). For a candidate main the result must
     equal the drafter's trial merge tree, or the program refuses.
  6. Placeholders are filled; each must be found at least once, and no {{...}} may be left.
Writes <out-dir>/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-1_main-in.md (never the input;
an existing output only with --replace). Written 2026-12-07 by a drafter for the Friday seat.
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys

REPO = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files"
B = "/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts"
ORDER_IN = f"{B}/2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-1_main-in_UNFILLED.md"
OUT_NAME = "2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-1_main-in.md"
H = "93b23375a3caf5f1dfd6ff3c638e39472ae8ef63"
MB = "fcfe303fbcd055cc61cbd1c64064beaeb5c362b3"
LANE_FILES = [
    "BACKLOG.md",
    "apps/desktop/src-tauri/tests/pk_nsis_hooks.rs",
    "apps/desktop/src-tauri/windows/hooks.nsh",
    "crates/coagent-daemon/tests/redirect_check.rs",
]
# Candidate main -> tree of the drafter's trial merge (scratch clone, BACKLOG.md resolved by rule).
CANDIDATES = {
    "d0da59aec5c374bf5ac842114ee28b52375f5e95": "ace830b9183c4cb58b52e4c0a93aed1de7dcbe5a",
    "3f800cdefc9b9287e6bbd5dd44cbba045fde52fa": "893bf2633381423eebe7029bdc68a54088f3e23e",
}
BASE_LINES = 2136
LANE_ADDED = 5
LANE_FIRST = "- [ ] Windows: daemon test targets that do not build on Windows"
HEX40 = re.compile(r"[0-9a-f]{40}")


def refuse(msg):
    sys.exit(f"REFUSED: {msg}")


def git(*args, raw=False):
    r = subprocess.run(["git", "-C", REPO, *args], capture_output=True)
    if r.returncode != 0:
        refuse(f"git {' '.join(args)} exited {r.returncode}: {r.stderr.decode(errors='replace').strip()}")
    return r.stdout if raw else r.stdout.decode()


def obj_id(kind, body):
    return hashlib.sha1(f"{kind} {len(body)}\0".encode() + body).hexdigest()


def tree_entries(tree_id):
    body = git("cat-file", "tree", tree_id, raw=True)
    out, i = [], 0
    while i < len(body):
        sp = body.index(b" ", i)
        nul = body.index(b"\0", sp)
        out.append([body[i:sp], body[sp + 1:nul], body[nul + 1:nul + 21]])
        i = nul + 21
    return out


def put(tree_id, repl):
    """Return the id of tree_id (a tree in the repository) with each file of repl
    ({path relative to this tree: blob hex}) set to its blob. Each path must exist as a file.
    All replacements go in one pass, so every tree read here is one the repository holds."""
    ents = tree_entries(tree_id)
    here, below = {}, {}
    for p, blob in repl.items():
        head, _, rest = p.partition("/")
        if rest:
            below.setdefault(head, {})[rest] = blob
        else:
            here[head] = blob
    for name, blob in here.items():
        hit = [e for e in ents if e[1] == name.encode()]
        if len(hit) != 1 or hit[0][0] == b"40000":
            refuse(f"file {name!r} not found once in tree {tree_id}")
        hit[0][2] = bytes.fromhex(blob)
    for name, sub in below.items():
        hit = [e for e in ents if e[1] == name.encode()]
        if len(hit) != 1 or hit[0][0] != b"40000":
            refuse(f"folder {name!r} not found once in tree {tree_id}")
        hit[0][2] = bytes.fromhex(put(hit[0][2].hex(), sub))
    body = b"".join(m + b" " + n + b"\0" + s for m, n, s in ents)
    return obj_id("tree", body)


ap = argparse.ArgumentParser()
ap.add_argument("--out-dir", default=B)
ap.add_argument("--allow-main", default="")
ap.add_argument("--assume-main", default="")
ap.add_argument("--replace", action="store_true")
a = ap.parse_args()

# 1. main
if a.assume_main:
    m, how = a.assume_main, "ASSUMED (--assume-main), not read live"
else:
    rows = [r.split("\t") for r in git("ls-remote", "origin", "main").splitlines() if r.strip()]
    if len(rows) != 1 or rows[0][1] != "refs/heads/main":
        refuse(f"ls-remote origin main printed {rows!r}")
    m, how = rows[0][0], "live, by ls-remote origin main"
if not HEX40.fullmatch(m):
    refuse(f"main is not 40 hex: {m!r}")
if m not in CANDIDATES and m != a.allow_main:
    refuse(f"main is {m}, not one of {sorted(CANDIDATES)}; rerun with --allow-main {m} if Friday rules so")
print(f"main {m} ({how})")

# 2. commit present, base
if git("cat-file", "-t", m).strip() != "commit":
    refuse(f"{m} is not a commit in the local repository")
if git("merge-base", H, m).strip() != MB:
    refuse(f"merge-base of the lane head and {m[:8]} is not the lane base {MB[:8]}")

# 3. sides
lane = [r.split("\t") for r in git("diff", "--no-renames", "--name-status", MB, H).splitlines()]
if lane != [["M", p] for p in LANE_FILES]:
    refuse(f"the lane's changes since its base are {lane!r}, expected the four files, each M")
main_paths = git("diff", "--no-renames", "--name-only", MB, m).splitlines()
if not main_paths or len(set(main_paths)) != len(main_paths):
    refuse("main's path list is empty or holds a path twice")
both = sorted(set(main_paths) & set(LANE_FILES))
if both != ["BACKLOG.md"]:
    refuse(f"paths changed on both sides: {both}, expected BACKLOG.md alone")

# 4. BACKLOG.md
bl_b, bl_h, bl_m = (git("cat-file", "blob", f"{c}:BACKLOG.md", raw=True) for c in (MB, H, m))
if bl_b.count(b"\n") != BASE_LINES or not bl_b.endswith(b"\n"):
    refuse(f"the base BACKLOG.md is not {BASE_LINES} whole lines")
for who, data in (("lane", bl_h), ("main", bl_m)):
    if not data.startswith(bl_b):
        refuse(f"the base BACKLOG.md is not a byte prefix of the {who}'s")
lane_tail = bl_h[len(bl_b):]
if lane_tail.count(b"\n") != LANE_ADDED or not lane_tail.decode().startswith(LANE_FIRST):
    refuse("the lane's BACKLOG.md tail is not its 5-line entry")
if not bl_m.endswith(b"\n"):
    refuse("main's BACKLOG.md does not end in a newline")
n_main = bl_m.count(b"\n") - BASE_LINES
if n_main < 1:
    refuse("main added no BACKLOG.md line: the conflict this order describes would not occur")
k = BASE_LINES + 1 + LANE_ADDED + 1 + n_main + 1
resolved = bl_m + lane_tail

# 5. tree
repl = {"BACKLOG.md": obj_id("blob", resolved)}
for p in LANE_FILES[1:]:
    repl[p] = git("rev-parse", f"{H}:{p}").strip()
tree = put(git("rev-parse", f"{m}^{{tree}}").strip(), repl)
if m in CANDIDATES and tree != CANDIDATES[m]:
    refuse(f"computed tree {tree} differs from the trial merge's {CANDIDATES[m]}")
print(f"tree {tree}" + (" (equals the drafter's trial merge)" if m in CANDIDATES else " (NO trial merge for this main)"))

# 6. fill
src = open(ORDER_IN).read()
vals = {
    "{{M}}": m,
    "{{M_SHORT}}": m[:8],
    "{{TREE}}": tree,
    "{{N_MAIN}}": str(n_main),
    "{{K}}": str(k),
    "{{MAIN_LINES}}": str(BASE_LINES + n_main),
    "{{PATHS_MAIN}}": f"{len(main_paths)} paths: " + ", ".join(f"`{p}`" for p in main_paths),
}
for key, v in vals.items():
    c = src.count(key)
    if c == 0:
        refuse(f"{key} is not in the input")
    src = src.replace(key, v)
    print(f"{key}: {c} place(s) -> {v if len(v) < 90 else v[:87] + '...'}")
left = sorted(set(re.findall(r"\{\{[^}]*\}\}", src)))
if left:
    refuse(f"left in the output: {left}")
out = os.path.join(a.out_dir, OUT_NAME)
if os.path.abspath(out) == os.path.abspath(ORDER_IN):
    refuse("the output must not be the input")
if os.path.exists(out) and not a.replace:
    refuse(f"{out} exists; pass --replace to write over it")
if a.assume_main and os.path.abspath(a.out_dir) == os.path.abspath(B):
    refuse("--assume-main output must not go into briefs_drafts")
open(out, "w").write(src)
print(f"written {out}: {len(src.encode())} bytes, main paths {len(main_paths)}, n {n_main}, k {k}")
