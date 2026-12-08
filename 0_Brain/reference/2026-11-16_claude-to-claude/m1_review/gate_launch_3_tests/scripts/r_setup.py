# R1 setup part made before the process: home Q/L/h (0700), Library/Application Support,
# .local/bin/claude a LINK to the canonical path of the owner's program, work folder Q/L/ws (0700),
# spec.json = QA-LAUNCH-2's R spec with its folder name replaced (same length, hex-replaced).
import os, json, shutil, stat
Q='/private/tmp/ql3-2f27833'; L=Q+'/L'
real=os.path.realpath(shutil.which('claude')); st=os.stat(real)
assert not (st.st_mode & (stat.S_IWGRP|stat.S_IWOTH)), 'program group/world-writable'
os.mkdir(L,0o700); os.mkdir(L+'/h',0o700); os.makedirs(L+'/h/Library/Application Support')
os.makedirs(L+'/h/.local/bin'); os.symlink(real, L+'/h/.local/bin/claude'); os.mkdir(L+'/ws',0o700)
t=open('/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_launch_tests/L/spec.json').read()
old='/private/tmp/ql2-68cd610'.encode().hex(); new=Q.encode().hex(); assert len(old)==len(new)
n=t.count(old); t=t.replace(old,new); assert old not in t and 'ql2' not in t
open(L+'/spec.json','w').write(t)
print('program', real, oct(st.st_mode & 0o7777), 'replaced', n)
