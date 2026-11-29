#!/usr/bin/env python3
"""fsprobe.py <dir> : three facts about the file system that DESIGN.md point 16a rests on.
P1 can a program set a file's CHANGE time (setattrlist ATTR_CMN_CHGTIME)?  P2 does a write through a shared
memory map move the change time at the moment of the write?  P3 how fine are change times (rewrite in place in a tight loop)?
Writes three tiny files in <dir>; nothing grows."""
import os, sys, ctypes, mmap, time, struct
d = sys.argv[1]; os.makedirs(d, exist_ok=True)
libc = ctypes.CDLL("/usr/lib/libSystem.B.dylib", use_errno=True)
st5 = lambda p: (lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns))(os.stat(p))

class attrlist(ctypes.Structure):
    _fields_ = [("bitmapcount", ctypes.c_ushort), ("reserved", ctypes.c_uint16), ("commonattr", ctypes.c_uint32),
                ("volattr", ctypes.c_uint32), ("dirattr", ctypes.c_uint32), ("fileattr", ctypes.c_uint32), ("forkattr", ctypes.c_uint32)]
class timespec(ctypes.Structure):
    _fields_ = [("tv_sec", ctypes.c_long), ("tv_nsec", ctypes.c_long)]
ATTR_CMN_MODTIME, ATTR_CMN_CHGTIME = 0x400, 0x800

def set_times(path, mtime_ns, ctime_ns):
    """-> (rc, errno) of setattrlist(MODTIME|CHGTIME)"""
    al = attrlist(5, 0, ATTR_CMN_MODTIME | ATTR_CMN_CHGTIME, 0, 0, 0, 0)
    buf = (timespec * 2)(timespec(mtime_ns // 10**9, mtime_ns % 10**9), timespec(ctime_ns // 10**9, ctime_ns % 10**9))
    rc = libc.setattrlist(path.encode(), ctypes.byref(al), ctypes.byref(buf), ctypes.sizeof(buf), 0)
    return rc, ctypes.get_errno()

print("dir %s ; %s" % (d, time.strftime("%Y-%m-%d %H:%M:%S %Z")))
# ---- P1
p = os.path.join(d, "p1.md"); open(p, "w").write("AAAA text one\n"); time.sleep(0.05)
a = st5(p)
with open(p, "r+") as f:
    f.write("BBBB text two\n")
b = st5(p)
rc, en = set_times(p, a[3], a[4])
c = st5(p)
print("P1 rewrite in place then setattrlist(MODTIME|CHGTIME) back: rc %d errno %d" % (rc, en))
print("   before %s\n   after rewrite %s\n   after set-back %s" % (a, b, c))
print("   P1 RESULT: all five numbers equal to those before the rewrite: %s   (control: the rewrite alone changed them: %s; content now %r)" % (c == a, b != a, open(p).read()))
# ---- P2
p = os.path.join(d, "p2.md"); open(p, "w").write("AAAA text one\n"); time.sleep(0.05)
a = st5(p)
fd = os.open(p, os.O_RDWR); m = mmap.mmap(fd, 0, mmap.MAP_SHARED, mmap.PROT_READ | mmap.PROT_WRITE)
m[0:4] = b"BBBB"
b0 = st5(p); seen = open(p).read()
time.sleep(1.0); b1 = st5(p)
m.flush(); b2 = st5(p); m.close(); os.close(fd); b3 = st5(p)
print("P2 write through a shared map: a second reader sees %r" % seen)
print("   five numbers unchanged right after the write: %s ; 1 s later: %s ; after msync: %s ; after munmap+close: %s" % (b0 == a, b1 == a, b2 == a, b3 == a))
# ---- P3
p = os.path.join(d, "p3.md"); open(p, "w").write("x" * 64)
fd = os.open(p, os.O_RDWR); same = 0; N = 20000; prev = os.fstat(fd).st_ctime_ns; deltas = []
for i in range(N):
    os.pwrite(fd, b"y" if i % 2 else b"z", 0)
    now = os.fstat(fd).st_ctime_ns
    if now == prev: same += 1
    else: deltas.append(now - prev)
    prev = now
os.close(fd)
deltas.sort()
print("P3 %d rewrites in place, each followed by fstat: change time EQUAL to the one before in %d ; smallest step %s ns, median %s ns" % (N, same, deltas[0] if deltas else None, deltas[len(deltas)//2] if deltas else None))
