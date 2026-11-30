"""The example rows of the verdict: each input through my probe."""
import subprocess, sys
probe, work = sys.argv[1:3]
inp = []
for u in ("git", ".git", "agit", "git2", "GIT", "alice"):
    for pre, after in (("", "@host.example.com:/srv/x"), ("", "@host.example.com:~"), ("ssh://", "@host.example.com:~"),
                       ("", "@b.examplehttps://x.example/p"), ("", "@b.examplehttp2://x.example/p"), ("ssh://", "@b.examplehttp2://x.example/p")):
        inp.append(pre + u + after)
inp += ["git@b.example.https://x.example/p", "git@b.xn--p1aihttps://x.example/p", "git@b.example.XN--a://x.example/p",
        "git@b.XN--P1AI://x.example/p", "git@b.examplea-://x.example/p", "git@b.examplea.://x.example/p",
        "git@b.examplez39.50r://x.example/p", "git@b.example1https://x.example/p", "git@bhttps://x.example/p",
        "git@host.example.com.:/x", "a!git@host.example.com:/x", "jögit@host.example.com:/x",
        "git@b.examplemailto:alice@y.example", "key: git@b.examplehttps://x.example/p",
        "https://x.example/x:git@b.examplehttps://x.example/p", "git@abcdefghij1234567890klmnop.examplehttps://x.example/p"]
f = work + "/rows.hex"
open(f, "w").write("".join(t.encode().hex() + "\n" for t in inp))
out = subprocess.run([probe, f], capture_output=True, text=True, check=True).stdout.split("\n")[:-1]
print("input\tpreview\temail spans")
for t, l in zip(inp, out):
    pv, sp, _ = l.split("\t")
    print(f"{t}\t{bytes.fromhex(pv).decode()}\t{sp or '-'}")
