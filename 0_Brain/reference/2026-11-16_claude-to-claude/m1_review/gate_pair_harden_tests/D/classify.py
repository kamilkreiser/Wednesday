import sys,re
# reads a -U0 diff on stdin; prints every changed line that is not a //! or /// line
bad=0;n=0
for l in sys.stdin.read().split('\n'):
    if l.startswith(('+++','---')): continue
    if l.startswith(('+','-')):
        n+=1; s=l[1:].lstrip()
        if not (s.startswith('//!') or s.startswith('///')):
            bad+=1; print('NON-DOC', l[:120])
print(f'changed lines {n}, non-doc {bad}')
sys.exit(1 if bad else 0)
