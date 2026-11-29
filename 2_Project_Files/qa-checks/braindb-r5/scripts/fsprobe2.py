#!/usr/bin/env python3
"""fsprobe2.py <dir>: does moving a file AWAY and BACK (same inode) leave its five numbers as they were?
P4 plain rename away and back; P5 renamex_np(RENAME_SWAP) with another file, twice; P6 the file's FOLDER renamed away and back;
P7 a hard link made and removed. Tiny files only."""
import os, sys, ctypes, time
d = sys.argv[1]; os.makedirs(os.path.join(d, "f"), exist_ok=True); os.makedirs(os.path.join(d, "stash"), exist_ok=True)
libc = ctypes.CDLL("/usr/lib/libSystem.B.dylib", use_errno=True)
st5 = lambda p: (lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns))(os.stat(p))
def swap(a, b):
    rc = libc.renamex_np(a.encode(), b.encode(), 2)      # RENAME_SWAP
    if rc: raise OSError(ctypes.get_errno(), "renamex_np")
print("dir %s ; %s" % (d, time.strftime("%Y-%m-%d %H:%M:%S %Z")))
p = os.path.join(d, "f", "x.md"); q = os.path.join(d, "stash", "x.md"); o = os.path.join(d, "f", "other.md")
open(p, "w").write("one\n"); open(o, "w").write("two\n"); time.sleep(0.05)
a = st5(p); os.rename(p, q); os.rename(q, p); b = st5(p)
print("P4 rename away and back: five numbers unchanged: %s  (ctime moved by %d ns)" % (a == b, b[4] - a[4]))
time.sleep(0.05); a = st5(p); swap(p, o); mid = open(p).read(); swap(p, o); b = st5(p)
print("P5 RENAME_SWAP with another file and back (in between the name read %r): unchanged: %s  (ctime moved by %d ns)" % (mid, a == b, b[4] - a[4]))
time.sleep(0.05); a = st5(p); os.rename(os.path.join(d, "f"), os.path.join(d, "g")); os.rename(os.path.join(d, "g"), os.path.join(d, "f")); b = st5(p)
print("P6 the FOLDER renamed away and back: the file's five numbers unchanged: %s" % (a == b))
time.sleep(0.05); a = st5(p); os.link(p, q); os.unlink(q); b = st5(p)
print("P7 hard link made and removed: unchanged: %s  (ctime moved by %d ns)" % (a == b, b[4] - a[4]))
