#!/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/Resources/Python.app/Contents/MacOS/Python -I
# Recording wrapper v2: argv, cwd and the environment AS RECEIVED AT EXEC (KERN_PROCARGS2, read from
# the kernel: Python and CoreFoundation add LC_CTYPE / __CF_USER_TEXT_ENCODING to os.environ after
# start), then execve of the real program with exactly that environment (same pid, same argv[0]).
import ctypes, json, os, struct, sys, time
def procargs(pid):
    libc = ctypes.CDLL('/usr/lib/libc.dylib')
    mib = (ctypes.c_int * 3)(1, 49, pid)
    size = ctypes.c_size_t(0)
    libc.sysctl(mib, 3, None, ctypes.byref(size), None, 0)
    buf = ctypes.create_string_buffer(size.value)
    if libc.sysctl(mib, 3, buf, ctypes.byref(size), None, 0) != 0:
        raise OSError(ctypes.get_errno(), 'sysctl')
    raw = buf.raw[:size.value]
    argc = struct.unpack('i', raw[:4])[0]
    rest = raw[4:]
    i = rest.index(b'\0'); rest = rest[i:]
    rest = rest.lstrip(b'\0')
    parts = rest.split(b'\0')
    args = parts[:argc]; env = []
    for p in parts[argc:]:
        if not p: break
        env.append(p)
    return args, env
args, env = procargs(os.getpid())
envd = {}
for e in env:
    k, _, v = e.partition(b'=')
    envd[k] = v
rec = {'t': time.time(), 'pid': os.getpid(), 'argv': [os.fsencode(a).hex() for a in sys.argv],
       'cwd': os.getcwdb().hex(), 'env': [[k.hex(), v.hex()] for k, v in envd.items()], 'v': 2}
with open('/private/tmp/qa-sv-4d3cea/sb/rec.jsonl', 'a') as f:
    f.write(json.dumps(rec) + '\n')
os.execve('/private/tmp/qa-sv-4d3cea/tr/debug/coagentd', [sys.argv[0]] + sys.argv[1:], envd)
