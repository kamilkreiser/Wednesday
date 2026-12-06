# A Unix-socket listener that accepts, records every byte, never answers; logs and ignores SIGTERM.
import os, signal, socket, sys, threading, time
path, log = sys.argv[1], sys.argv[2]
lk = threading.Lock()
def w(s):
    with lk:
        with open(log, 'a') as f: f.write(f'{time.time():.3f} {s}\n')
signal.signal(signal.SIGTERM, lambda *_: w('SIGTERM received (ignored)'))
s = socket.socket(socket.AF_UNIX); s.bind(path); s.listen(16)
w(f'LISTEN pid={os.getpid()}')
held = []
def rd(c, n):
    while True:
        try: b = c.recv(65536)
        except OSError: return
        if not b: w(f'CLOSE {n}'); return
        w(f'BYTES {n} {b!r}')
n = 0
while True:
    c, _ = s.accept(); n += 1; held.append(c)
    w(f'ACCEPT {n}')
    threading.Thread(target=rd, args=(c, n), daemon=True).start()
