"""(F1) comparer: every line of the two kt_diff outputs must be byte-equal. Usage: fcmp.py <X out> <H out>. Exit 1 on any difference."""
import sys, collections
a = open(sys.argv[1], 'rb').read().split(b'\n'); b = open(sys.argv[2], 'rb').read().split(b'\n')
kinds = collections.Counter(l.split(b'\t', 1)[0] for l in b if l)
print('lines X %d H %d; H rows by kind %s' % (len(a), len(b), {k.decode(): v for k, v in kinds.items()}))
diff = [i for i in range(max(len(a), len(b))) if (a[i] if i < len(a) else None) != (b[i] if i < len(b) else None)]
print('differing lines: %d' % len(diff))
for i in diff[:10]:
    print('  line %d\n   X: %s\n   H: %s' % (i + 1, (a[i] if i < len(a) else b'<none>')[:200], (b[i] if i < len(b) else b'<none>')[:200]))
sys.exit(1 if diff else 0)
