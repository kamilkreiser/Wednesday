"""Minimal QR encoder: byte mode, level M, versions 1-10 (the landed QrCode.cs scope), PNG 1-bit greyscale like QrPng.cs
(dark 0, light 1, quiet zone 4 modules). A design-render helper only; the build uses the landed encoder."""
import struct, sys, zlib

ECC_M = [None, (10, 1), (16, 1), (26, 1), (18, 2), (24, 2), (16, 4), (18, 4), (22, 2), (22, 3), (26, 4)]
ALIGN = {1: [], 2: [6, 18], 3: [6, 22], 4: [6, 26], 5: [6, 30], 6: [6, 34], 7: [6, 22, 38], 8: [6, 24, 42],
         9: [6, 26, 46], 10: [6, 28, 50]}


def raw_modules(v):
    r = (16 * v + 128) * v + 64
    if v >= 2:
        n = v // 7 + 2
        r -= (25 * n - 10) * n
        if v >= 7:
            r -= 36
    return r


def data_cw(v):
    e, b = ECC_M[v]
    return raw_modules(v) // 8 - e * b


def gf_mul(x, y):
    z = 0
    for i in range(7, -1, -1):
        z = (z << 1) ^ ((z >> 7) * 0x11D)
        z ^= ((y >> i) & 1) * x
    return z & 0xFF


def rs_div(degree):
    res = [0] * (degree - 1) + [1]
    root = 1
    for _ in range(degree):
        for j in range(len(res)):
            res[j] = gf_mul(res[j], root)
            if j + 1 < len(res):
                res[j] ^= res[j + 1]
        root = gf_mul(root, 2)
    return res


def rs_rem(data, div):
    res = [0] * len(div)
    for b in data:
        f = b ^ res.pop(0)
        res.append(0)
        for i, c in enumerate(div):
            res[i] ^= gf_mul(c, f)
    return res


def encode(data):
    for v in range(1, 11):
        cc = 8 if v < 10 else 16
        if 4 + cc + 8 * len(data) <= data_cw(v) * 8:
            break
    else:
        return None
    bits = []

    def put(val, n):
        bits.extend((val >> i) & 1 for i in range(n - 1, -1, -1))

    put(4, 4)
    put(len(data), cc)
    for b in data:
        put(b, 8)
    cap = data_cw(v) * 8
    put(0, min(4, cap - len(bits)))
    put(0, (-len(bits)) % 8)
    pad = 0xEC
    while len(bits) < cap:
        put(pad, 8)
        pad ^= 0xEC ^ 0x11
    dcw = [int(''.join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8)]
    e, nb = ECC_M[v]
    raw = raw_modules(v) // 8
    short = nb - raw % nb
    shortlen = raw // nb
    div = rs_div(e)
    blocks = []
    k = 0
    for i in range(nb):
        dl = shortlen - e + (0 if i < short else 1)
        d = dcw[k:k + dl]
        k += dl
        ec = rs_rem(d, div)
        if i < short:
            d = d + [0]
        blocks.append(d + ec)
    out = []
    for i in range(len(blocks[0])):
        for j, b in enumerate(blocks):
            if i != shortlen - e or j >= short:
                out.append(b[i])
    size = v * 4 + 17
    M = [[False] * size for _ in range(size)]
    F = [[False] * size for _ in range(size)]

    def setf(x, y, d):
        M[y][x] = d
        F[y][x] = True

    for i in range(size):
        setf(6, i, i % 2 == 0)
        setf(i, 6, i % 2 == 0)

    def finder(cx, cy):
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                d = max(abs(dx), abs(dy))
                x, y = cx + dx, cy + dy
                if 0 <= x < size and 0 <= y < size:
                    setf(x, y, d not in (2, 4))

    finder(3, 3)
    finder(size - 4, 3)
    finder(3, size - 4)
    al = ALIGN[v]
    na = len(al)
    for i in range(na):
        for j in range(na):
            if (i == 0 and j == 0) or (i == 0 and j == na - 1) or (i == na - 1 and j == 0):
                continue
            for dy in range(-2, 3):
                for dx in range(-2, 3):
                    setf(al[i] + dx, al[j] + dy, max(abs(dx), abs(dy)) != 1)

    def draw_format(mask):
        data_ = (0 << 3) | mask  # level M = 00
        rem = data_
        for _ in range(10):
            rem = (rem << 1) ^ ((rem >> 9) * 0x537)
        b = ((data_ << 10) | rem) ^ 0x5412

        def g(i):
            return (b >> i) & 1 == 1

        for i in range(6):
            setf(8, i, g(i))
        setf(8, 7, g(6))
        setf(8, 8, g(7))
        setf(7, 8, g(8))
        for i in range(9, 15):
            setf(14 - i, 8, g(i))
        for i in range(8):
            setf(size - 1 - i, 8, g(i))
        for i in range(8, 15):
            setf(8, size - 15 + i, g(i))
        setf(8, size - 8, True)

    draw_format(0)
    if v >= 7:
        rem = v
        for _ in range(12):
            rem = (rem << 1) ^ ((rem >> 11) * 0x1F25)
        b = (v << 12) | rem
        for i in range(18):
            bt = (b >> i) & 1 == 1
            a = size - 11 + i % 3
            c = i // 3
            setf(a, c, bt)
            setf(c, a, bt)
    allbits = [(out[j >> 3] >> (7 - (j & 7))) & 1 for j in range(len(out) * 8)]
    i = 0
    right = size - 1
    while right >= 1:
        if right == 6:
            right = 5
        for vert in range(size):
            for jj in range(2):
                x = right - jj
                up = ((right + 1) & 2) == 0
                y = size - 1 - vert if up else vert
                if not F[y][x] and i < len(allbits):
                    M[y][x] = allbits[i] == 1
                    i += 1
        right -= 2
    masks = [lambda x, y: (x + y) % 2 == 0, lambda x, y: y % 2 == 0, lambda x, y: x % 3 == 0,
             lambda x, y: (x + y) % 3 == 0, lambda x, y: (x // 3 + y // 2) % 2 == 0,
             lambda x, y: x * y % 2 + x * y % 3 == 0, lambda x, y: (x * y % 2 + x * y % 3) % 2 == 0,
             lambda x, y: ((x + y) % 2 + x * y % 3) % 2 == 0]

    def apply(m):
        for y in range(size):
            for x in range(size):
                if not F[y][x] and masks[m](x, y):
                    M[y][x] = not M[y][x]

    def penalty():
        p = 0

        def runs(line):
            q = 0
            c = line[0]
            n = 1
            for a in line[1:]:
                if a == c:
                    n += 1
                else:
                    if n >= 5:
                        q += 3 + n - 5
                    c = a
                    n = 1
            if n >= 5:
                q += 3 + n - 5
            s = '0000' + ''.join('1' if a else '0' for a in line) + '0000'
            for pat in ('10111010000', '00001011101'):
                q += 40 * sum(1 for kk in range(len(s) - 10) if s[kk:kk + 11] == pat)
            return q

        for y in range(size):
            p += runs(M[y])
        for x in range(size):
            p += runs([M[y][x] for y in range(size)])
        for y in range(size - 1):
            for x in range(size - 1):
                if M[y][x] == M[y][x + 1] == M[y + 1][x] == M[y + 1][x + 1]:
                    p += 3
        dark = sum(sum(r) for r in M)
        tot = size * size
        kk = 0
        while abs(dark * 20 - tot * 10) > (kk + 1) * tot:
            kk += 1
        return p + kk * 10

    best = None
    for m in range(8):
        apply(m)
        draw_format(m)
        pen = penalty()
        if best is None or pen < best[0]:
            best = (pen, m)
        apply(m)
    apply(best[1])
    draw_format(best[1])
    return v, best[1], M


def png(M, scale, quiet=4):
    n = len(M)
    side = (n + 2 * quiet) * scale
    stride = 1 + (side + 7) // 8
    rows = bytearray(stride * side)
    for y in range(side):
        r = y // scale - quiet
        for x in range(side):
            c = x // scale - quiet
            dark = 0 <= r < n and 0 <= c < n and M[r][c]
            if not dark:
                rows[y * stride + 1 + x // 8] |= 0x80 >> (x % 8)

    def ch(t, d):
        return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)

    return (b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', side, side, 1, 0, 0, 0, 0))
            + ch(b'IDAT', zlib.compress(bytes(rows), 9)) + ch(b'IEND', b''))


if __name__ == '__main__':
    text, scale, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    v, m, M = encode(text.encode('ascii'))
    open(out, 'wb').write(png(M, scale))
    print('version', v, 'mask', m, 'modules', len(M), 'side_px', (len(M) + 8) * scale)
