import subprocess, os, re, difflib
G = os.environ['QB'] + '/gho'
def show(c, p): return subprocess.run(['git','-C',G,'show','%s:%s'%(c,p)],capture_output=True,check=True).stdout
def nc(b): return [l for l in b.decode().split('\n') if not re.match(r'^\s*//', l)]
def d(a,b): return [l for l in difflib.unified_diff(a,b,lineterm='',n=0) if l[:1] in '+-' and not l.startswith(('+++','---'))]
g = show('55f64a1','crates/coagent-daemon/src/gate.rs'); b = nc(show('945087d','crates/coagent-daemon/src/gate.rs'))
old = b'decision: "ask",\n            reason: render_card(card),'
assert g.count(old) == 1
c1 = g.replace(old, b'decision: "asK",\n            reason: render_card(card),')
print('P3 CONTROL one code byte changed -> reported:', d(b, nc(c1)))
