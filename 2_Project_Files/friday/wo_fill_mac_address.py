#!/usr/bin/env python3
"""wo_fill_mac_address.py <draft order> <final order> [expected count]

Fill {{MAC_ADDRESS}} in a Windows work order with this Mac's address on en0, read at the
moment of the call (`ipconfig getifaddr en0`), and write the final beside it. Sends nothing.

Why a file (2026-11-30): the day order for a test session is filled minutes before the owner
starts, often by a seat that did not draft it; windows_wo_send.sh refuses only a `<<` placeholder
and would send `{{MAC_ADDRESS}}` as it stands (the drafter's open point 2).

Refuses (rc 2): a draft without exactly the expected number of placeholders (default 2); an
address that is not a private IPv4 one; a final that already exists; any `{{` left after the fill.
Prints the address, the count replaced, the final's bytes and lines. The send is a separate call.
"""
import ipaddress, os, subprocess, sys, tempfile

def die(msg):
    print("wo_fill_mac_address: REFUSED: " + msg, file=sys.stderr)
    sys.exit(2)

if len(sys.argv) not in (3, 4):
    die("usage: wo_fill_mac_address.py <draft order> <final order> [expected count]")
src, dst = sys.argv[1], sys.argv[2]
want = int(sys.argv[3]) if len(sys.argv) == 4 else 2
if not os.path.isfile(src):
    die("no draft at " + src)
if os.path.exists(dst):
    die("the final already exists: " + dst + " (move it aside by name; never overwritten)")

r = subprocess.run(["/usr/sbin/ipconfig", "getifaddr", "en0"], capture_output=True, text=True)
addr = r.stdout.strip()
if r.returncode != 0 or not addr:
    die("ipconfig getifaddr en0 gave rc %d, stdout %r, stderr %r" % (r.returncode, r.stdout, r.stderr))
try:
    ip = ipaddress.IPv4Address(addr)
except ValueError:
    die("not an IPv4 address: %r" % addr)
if not ip.is_private or ip.is_loopback or ip.is_link_local:
    die("en0's address %s is not a private home-network address" % addr)

text = open(src, encoding="utf-8").read()
mark = "{{MAC_ADDRESS}}"
n = text.count(mark)
if n != want:
    die("the draft holds %d of %s, expected %d" % (n, mark, want))
out = text.replace(mark, addr)
if "{{" in out or "}}" in out:
    die("a brace placeholder is left after the fill")

fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(dst)), prefix=".wo_fill_")
with os.fdopen(fd, "w", encoding="utf-8") as f:
    f.write(out)
os.replace(tmp, dst)
print("address (ipconfig getifaddr en0): " + addr)
print("placeholders replaced: %d" % n)
print("final: %s (%d bytes, %d lines)" % (dst, len(out.encode("utf-8")), len(out.splitlines())))
