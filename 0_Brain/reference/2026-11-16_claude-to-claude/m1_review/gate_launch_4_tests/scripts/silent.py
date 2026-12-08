import os, socket, sys, time
p=sys.argv[1]
os.makedirs(os.path.dirname(p), mode=0o700, exist_ok=True)
s=socket.socket(socket.AF_UNIX, socket.SOCK_STREAM); s.bind(p); s.listen(16)
held=[]
while True:
    c,_=s.accept(); held.append(c)   # accepts, never reads, never answers
