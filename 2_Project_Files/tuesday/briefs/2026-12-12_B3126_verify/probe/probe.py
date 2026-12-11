"""Craft ZIPs, one per folder, and run a release_guard.py on each. argv: guard.py casesdir"""
import io
import os
import shutil
import struct
import subprocess
import sys
import zipfile
import zlib

GUARD, CASES = sys.argv[1], sys.argv[2]
LIB = ("OXPd2" + "Lib").encode("ascii")
DENY = os.path.join(CASES, "_deny.txt")


def deflate(data, level=9):
    c = zlib.compressobj(level, zlib.DEFLATED, -15)
    return c.compress(data) + c.flush()


def lh(method, crc, cs, fs, name, extra=b"", flags=0):
    return struct.pack("<4s5H3L2H", b"PK\x03\x04", 20, flags, method, 0, 0, crc, cs, fs, len(name), len(extra)) + name + extra


def ch(method, crc, cs, fs, name, off, extra=b"", flags=0, ext_attr=0):
    return struct.pack("<4s6H3L5H2L", b"PK\x01\x02", 20, 20, flags, method, 0, 0, crc, cs, fs,
                       len(name), len(extra), 0, 0, 0, ext_attr, off) + name + extra


def end(n, central, off, comment=b""):
    return struct.pack("<4s4H2LH", b"PK\x05\x06", 0, 0, n, n, len(central), off, len(comment)) + comment


def build(entries):
    """entries: list of (local_bytes, central_fn(offset)) ; returns zip"""
    body = b""
    cds = b""
    for local, cfn in entries:
        off = len(body)
        body += local
        cds += cfn(off)
    return body + cds + end(len(entries), cds, len(body))


def single(lmethod, cmethod, crc, lcs, lfs, ccs, cfs, raw, name=b"m.bin", lextra=b"", cextra=b"", flags=0, tail=b""):
    local = lh(lmethod, crc, lcs, lfs, name, lextra, flags) + raw + tail
    return build([(local, lambda off: ch(cmethod, crc, ccs, cfs, name, off, cextra, flags))])


shown = b"A" * 10
crc = zlib.crc32(shown)
hidden = deflate(b"\0" * 10 + LIB)
assert LIB.lower() not in hidden.lower()
cases = {}

# ---------- legitimate writers (expect clean) ----------
def zf(method, items, seekable=True, **kw):
    class NoSeek:
        def __init__(self):
            self.buf = io.BytesIO()

        def write(self, d):
            return self.buf.write(d)

        def flush(self):
            pass
    w = io.BytesIO() if seekable else NoSeek()
    with zipfile.ZipFile(w, "w", method, **kw) as a:
        for n, d, z64 in items:
            if z64:
                with a.open(zipfile.ZipInfo(n), "w", force_zip64=True) as f:
                    f.write(d)
            else:
                with a.open(n, "w") as f:  # streamed write: descriptor on non-seekable
                    f.write(d)
    return (w.buf if not seekable else w).getvalue()

big = os.urandom(300000) + b"hello world " * 200000
cases["L01_stored_seek"] = ("clean", zf(zipfile.ZIP_STORED, [("a.txt", b"a" * 50, False), ("e", b"", False)]))
cases["L02_deflate_seek"] = ("clean", zf(zipfile.ZIP_DEFLATED, [("a.txt", b"a" * 50, False), ("e", b"", False), ("big", big, False)]))
cases["L03_stored_dd"] = ("clean", zf(zipfile.ZIP_STORED, [("a.txt", b"a" * 50, False), ("e", b"", False)], seekable=False))
cases["L04_deflate_dd"] = ("clean", zf(zipfile.ZIP_DEFLATED, [("a.txt", b"a" * 50, False), ("e", b"", False), ("big", big, False)], seekable=False))
cases["L05_zip64_stored"] = ("clean", zf(zipfile.ZIP_STORED, [("a.txt", b"a" * 50, True), ("e", b"", True)]))
cases["L06_zip64_deflate"] = ("clean", zf(zipfile.ZIP_DEFLATED, [("a.txt", b"a" * 50, True), ("big", big, True)]))
cases["L07_zip64_deflate_dd"] = ("clean", zf(zipfile.ZIP_DEFLATED, [("a.txt", b"a" * 50, True), ("big", big, True)], seekable=False))
c = zlib.compressobj(6, zlib.DEFLATED, -15)
raw = c.compress(shown) + c.flush(zlib.Z_FULL_FLUSH) + c.compress(b"") + c.flush()
cases["L08_trailing_empty_final_block"] = ("clean", single(8, 8, crc, len(raw), 10, len(raw), 10, raw))
cases["L09_local_extra_differs"] = ("clean", single(8, 8, crc, len(deflate(shown)), 10, len(deflate(shown)), 10, deflate(shown),
                                                    lextra=b"UT\x05\x00\x01\x00\x00\x00\x00" + b"ux\x0b\x00\x01\x04\xf5\x01\x00\x00\x04\x14\x00\x00\x00",
                                                    cextra=b"UT\x05\x00\x01\x00\x00\x00\x00"))
cases["L10_empty_deflated_cs0"] = ("?", single(8, 8, 0, 0, 0, 0, 0, b"", name=b"e.txt"))
cases["L11_zip_comment_and_level0"] = ("clean", zf(zipfile.ZIP_DEFLATED, [("a.txt", b"a" * 50, False)], compresslevel=0))
cases["L12_nested_ok"] = ("clean", zf(zipfile.ZIP_DEFLATED, [("inner.zip", zf(zipfile.ZIP_DEFLATED, [("x", b"x" * 99, False)], seekable=False), False)]))

# ---------- attacks (expect a finding) ----------
z64l = struct.pack("<HHQQ", 1, 16, 10, 0)  # placeholder, filled below
raw = deflate(shown) + hidden
z64l = struct.pack("<HHQQ", 1, 16, 10, len(raw))
cases["A01_zip64_r2shape"] = ("G3", single(8, 8, crc, 0xFFFFFFFF, 0xFFFFFFFF, 0xFFFFFFFF, 0xFFFFFFFF, raw, lextra=z64l, cextra=z64l))
# data descriptor, r2 shape: local sizes 0, descriptor after, central sizes cover hidden
dd = struct.pack("<4s3L", b"PK\x07\x08", crc, len(raw), 10)
cases["A02_dd_r2shape"] = ("G3", single(8, 8, crc, 0, 0, len(raw), 10, raw, flags=8, tail=dd))
# central says stored, local says deflated: a streaming reader inflates the payload
payload = deflate(b"\0" * 10 + LIB)
cases["A03_method_differential"] = ("finding?", single(8, 0, zlib.crc32(payload), len(payload), 10 + len(LIB), len(payload), len(payload), payload))
# local header sizes longer than central (a local-header reader reads the hidden tail)
s = shown
cases["A04_local_sizes_longer_stored"] = ("finding?", single(0, 0, crc, 10 + len(hidden), 10 + len(hidden), 10, 10, s, tail=hidden))
# directory entry carrying a deflated payload
cases["A05_dir_entry_payload"] = ("finding?", single(8, 8, zlib.crc32(b"\0" * 10 + LIB), len(payload), 10 + len(LIB), len(payload), 10 + len(LIB), payload, name=b"x/"))
# two central entries, same local header
loc = lh(8, crc, len(deflate(shown)), 10, b"m.bin") + deflate(shown)
cd1 = ch(8, crc, len(deflate(shown)), 10, b"m.bin", 0)
cases["A06_two_entries_same_header"] = ("?", loc + cd1 + cd1 + end(2, cd1 + cd1, len(loc)))
# central entry b points at member a's header
la = lh(8, crc, len(deflate(shown)), 10, b"a") + deflate(shown)
lb_off = len(la)
lbp = lh(8, zlib.crc32(b"\0" * 10 + LIB), len(payload), 10 + len(LIB), b"b") + payload
cds = ch(8, crc, len(deflate(shown)), 10, b"a", 0) + ch(8, crc, len(deflate(shown)), 10, b"b", 0)
cases["A07_offset_points_at_other_header"] = ("finding?", la + lbp + cds + end(2, cds, len(la + lbp)))
# encrypted flag
cases["A08_encrypted_flag"] = ("G3", single(8, 8, crc, len(deflate(shown)), 10, len(deflate(shown)), 10, deflate(shown), flags=1))
# duplicate names, second carries LIB
l1 = lh(8, crc, len(deflate(shown)), 10, b"m.bin") + deflate(shown)
l2 = lh(8, zlib.crc32(b"\0" * 10 + LIB), len(payload), 10 + len(LIB), b"m.bin") + payload
cds = ch(8, crc, len(deflate(shown)), 10, b"m.bin", 0) + ch(8, zlib.crc32(b"\0" * 10 + LIB), len(payload), 10 + len(LIB), b"m.bin", len(l1))
cases["A09_duplicate_names"] = ("G1", l1 + l2 + cds + end(2, cds, len(l1 + l2)))
# nested r1 shape
r1 = single(0, 0, crc, 10 + len(hidden), 10, 10 + len(hidden), 10, shown + hidden)
cases["A10_nested_r1"] = ("G3", zf(zipfile.ZIP_DEFLATED, [("inner.zip", r1, False)]))
# final block, then a second stream within compress_size
raw = deflate(shown) + deflate(b"\0" * 10 + LIB)
cases["A11_two_streams"] = ("G3", single(8, 8, crc, len(raw), 10, len(raw), 10, raw))
# hidden payload in the zip comment / between members (L1, expected clean)
good = single(8, 8, crc, len(deflate(shown)), 10, len(deflate(shown)), 10, deflate(shown))
cases["A12_payload_in_comment_L1"] = ("clean(L1)", good[:-2] + struct.pack("<H", len(hidden)) + hidden)
# empty member with payload tail inside compress_size (stored, file_size 0)
cases["A13_empty_stored_with_tail"] = ("G3", single(0, 0, 0, len(hidden), 0, len(hidden), 0, hidden))
# deflate stream that ends, unused data is zero bytes only
raw = deflate(shown) + b"\0" * 4
cases["A14_zero_padding_after_stream"] = ("G3", single(8, 8, crc, len(raw), 10, len(raw), 10, raw))

with open(DENY, "w") as h:
    h.write("# probe\n")

for name, (expect, data) in sorted(cases.items()):
    folder = os.path.join(CASES, name)
    if os.path.exists(folder):
        shutil.rmtree(folder)
    os.makedirs(folder)
    with open(os.path.join(folder, "x.zip"), "wb") as h:
        h.write(data)
    r = subprocess.run([sys.executable, "-I", GUARD, "--denylist", DENY, folder], capture_output=True, text=True)
    out = [l for l in r.stdout.splitlines() if l.startswith("GUARD: ")]
    print("%-36s expect %-10s rc %d  %s" % (name, expect, r.returncode, " | ".join(out)))
