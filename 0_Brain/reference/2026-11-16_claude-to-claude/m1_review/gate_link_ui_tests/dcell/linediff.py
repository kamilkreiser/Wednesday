import sys
a=open(sys.argv[1],'rb').read().split(b'\n'); b=open(sys.argv[2],'rb').read().split(b'\n')
print('lines', len(a), len(b), 'equal count' if len(a)==len(b) else 'COUNT DIFFERS')
d=[i for i in range(min(len(a),len(b))) if a[i]!=b[i]]
print('differing line indices (1-based):', [i+1 for i in d])
for i in d: print(i+1, 'M:', a[i].decode()); print(i+1, 'H:', b[i].decode())
