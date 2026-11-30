# QA-POLICY-C (H): scope checks by program over the fetch-only repository B/gho (read verbs only). Each with a control.
import subprocess, hashlib, re, sys
G = ["git", "--no-optional-locks", "-C", "/private/tmp/qpc-81eead/gho"]
def git(*a, check=True): return subprocess.run(G + list(a), capture_output=True, check=check).stdout
BASE, HEAD = "4aa910411365fbc5c808ea36a5806ba8ed3ad6b2", "827cc937af4abb172ddcb8ad3a1db5abc0c5e6c3"
def say(k, v): print(f"{k}: {v}")
paths = git("diff", "--name-only", BASE, HEAD).decode().split()
owned = ["BACKLOG.md", "crates/coagent-policy/Cargo.toml", "crates/coagent-policy/red-controls.sh", "crates/coagent-policy/src/action.rs",
         "crates/coagent-policy/src/shell/mod.rs", "crates/coagent-policy/tests/t29_free_text.rs", "docs/POLICY.md"]
say("H1 changed paths", f"{len(paths)} all owned: {sorted(paths) == sorted(owned)}")
say("H1 control (4b1a942..4aa9104 lists other paths)", git("diff", "--name-only", "4b1a942", BASE).decode().split())
def tree(c, p): return dict((l.split("\t")[1], l.split()[2]) for l in git("ls-tree", "-r", c, "--", p).decode().splitlines())
tb, th = tree(BASE, "crates/coagent-policy/src"), tree(HEAD, "crates/coagent-policy/src")
say("H2 src blobs differing", sorted(k for k in set(tb) | set(th) if tb.get(k) != th.get(k)) + [f"(entries {len(tb)}/{len(th)})"])
eng = [git("rev-parse", f"{c}:crates/coagent-policy/src/engine.rs").decode().strip() for c in ("5cab5e4", BASE, HEAD)]
say("H3 engine.rs blob at 5cab5e4/main/head", eng)
brief = open("/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-11-29_coagent_POLICY-C_brief.md").read().splitlines()[115:132]
tab = [(re.search(r"`([^`]+)`", l).group(1), re.findall(r"`([0-9a-f]{64})`", l)[0]) for l in brief]
ok = 0
for f, h in tab:
    for c in (BASE, HEAD):
        b = git("show", f"{c}:crates/coagent-policy/tests/{f}")
        ok += hashlib.sha256(b).hexdigest() == h
say("H4 protected files sha256 equal to the lane brief's table", f"{ok} of {2*len(tab)} (files {len(tab)})")
r = subprocess.run(G + ["show", f"{HEAD}:crates/coagent-policy/tests/no_such_file.rs"], capture_output=True)
say("H4 control: a missing path", f"rc {r.returncode} ({r.stderr.decode().strip()[:70]}); empty-input sha256 e3b0c442… in table: {any(h.startswith('e3b0c442') for _, h in tab)}")
bb, bh = git("show", f"{BASE}:BACKLOG.md"), git("show", f"{HEAD}:BACKLOG.md")
say("H5 BACKLOG base a byte prefix of head", f"{bh.startswith(bb)} ({len(bb)} -> {len(bh)} bytes)")
flip = bytearray(bb); flip[len(flip) // 2] ^= 1
say("H5 control: one flipped byte", f"prefix {bh.startswith(bytes(flip))}")
d = git("diff", "-U0", BASE, HEAD, "--", "docs/POLICY.md").decode()
say("H6 docs/POLICY.md hunks", re.findall(r"^@@.*?@@", d, re.M))
d = git("diff", "-U0", BASE, HEAD, "--", "crates/coagent-policy/Cargo.toml").decode()
say("H7 crate Cargo.toml", [l for l in d.splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---"))] + re.findall(r"^@@.*?@@", d, re.M))
cb = git("show", f"{BASE}:crates/coagent-policy/Cargo.toml").decode().splitlines(); ch = git("show", f"{HEAD}:crates/coagent-policy/Cargo.toml").decode().splitlines()
i = ch.index("red_fetch_brackets_refused = []"); say("H7 line before the new feature (2 up)", ch[i - 2])
rb = git("show", f"{BASE}:crates/coagent-policy/red-controls.sh").decode(); rh = git("show", f"{HEAD}:crates/coagent-policy/red-controls.sh").decode()
say("H8 red rows (grep -c '\"red_')", f"{sum('\"red_' in l for l in rb.splitlines())} -> {sum('\"red_' in l for l in rh.splitlines())}")
d = git("diff", "-U0", BASE, HEAD, "--", "crates/coagent-policy/red-controls.sh").decode()
say("H8 red-controls hunk", re.findall(r"^@@.*?@@", d, re.M) + [l[:60] for l in d.splitlines() if l.startswith("+") and not l.startswith("+++")])
hl = rh.splitlines(); j = next(k for k, l in enumerate(hl) if "red_fetch_brackets_refused" in l); say("H8 the line after the new row", hl[j + 1].strip())
for f in ("Cargo.lock", "Cargo.toml", "rust-toolchain.toml"):
    say(f"H9 no diff {f}", len(git("diff", BASE, HEAD, "--", f)) == 0)
say("H9 control: a range that changes Cargo.lock? (5cab5e4..4aa9104)", len(git("diff", "5cab5e4", BASE, "--", "Cargo.lock")))
d = git("diff", BASE, HEAD).decode()
add = [l for l in d.splitlines() if l.startswith("+") and not l.startswith("+++")]
say("H10 added lines with 'unsafe'", [l for l in add if re.search(r"\bunsafe\b", l)])
say("H10 control: 'unsafe' anywhere in the crate src at head (grep)", len(re.findall(r"\bunsafe\b", git("grep", "-h", "unsafe", HEAD, "--", "crates/").decode())))
say("H11 changed lines naming MAX_FREE_/SHORT_CHARS/SHORT_WORK", [l[:100] for l in d.splitlines() if l[:1] in "+-" and re.search(r"(pub )?const (MAX_FREE_\w+|SHORT_CHARS|SHORT_WORK)", l)])
for c in (BASE, HEAD):
    a = git("show", f"{c}:crates/coagent-policy/src/action.rs").decode() + git("show", f"{c}:crates/coagent-policy/src/shell/mod.rs").decode()
    say(f"H11 constants at {c[:7]}", re.findall(r"pub const (MAX_FREE_PIECES|MAX_FREE_WORK|MAX_FREE_TEXT_CHARS|SHORT_CHARS|SHORT_WORK)\b[^=]*= ([^;]+);", a))
d = git("diff", "-U0", "a4afe30", "163d426", "--", "crates/coagent-policy/src").decode()
ch_ = [l for l in d.splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---"))]
nc = [l for l in ch_ if not re.match(r"^[+-]\s*(//|$)", l)]
say("H12 commit 2 src changed lines / not comments", f"{len(ch_)} / {len(nc)} {nc[:3]}")
say("H12 control: commit 1 src (a4afe30^..a4afe30) not-comment lines", len([l for l in git('diff', '-U0', BASE, 'a4afe30', '--', 'crates/coagent-policy/src').decode().splitlines() if l[:1] in '+-' and not l.startswith(('+++', '---')) and not re.match(r'^[+-]\s*(//|$)', l)]))
say("H13 diff 4f8eb99..827cc93 -- crates/ bytes", len(git("diff", "4f8eb99", HEAD, "--", "crates/")))
say("H13 control: 163d426..4f8eb99 names", git("diff", "--name-only", "163d426", "4f8eb99").decode().split())
