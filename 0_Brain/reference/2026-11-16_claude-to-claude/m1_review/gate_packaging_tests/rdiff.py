import sys,struct
def uuid_off(b):
    ncmds=struct.unpack_from('<I',b,16)[0]; off=32
    for _ in range(ncmds):
        cmd,size=struct.unpack_from('<II',b,off)
        if cmd==0x1b: return off+8
        if cmd==0x1d: sig=struct.unpack_from('<II',b,off+8)
        off+=size
def sigrange(b):
    ncmds=struct.unpack_from('<I',b,16)[0]; off=32
    for _ in range(ncmds):
        cmd,size=struct.unpack_from('<II',b,off)
        if cmd==0x1d: d,s=struct.unpack_from('<II',b,off+8); return d,d+s
        off+=size
a=bytearray(open(sys.argv[1],'rb').read()); c=bytearray(open(sys.argv[2],'rb').read())
print('sizes',len(a),len(c))
if len(a)!=len(c): sys.exit()
d=[i for i in range(len(a)) if a[i]!=c[i]]
print('differing bytes',len(d),'first',d[0] if d else None)
u=uuid_off(a); s0,s1=sigrange(a)
print('LC_UUID at',u,'sig',s0,s1)
for x in (a,c): x[u:u+16]=b'\0'*16
d2=[i for i in range(len(a)) if a[i]!=c[i]]
print('after zeroing LC_UUID:',len(d2),'all inside code signature:',all(s0<=i<s1 for i in d2))
