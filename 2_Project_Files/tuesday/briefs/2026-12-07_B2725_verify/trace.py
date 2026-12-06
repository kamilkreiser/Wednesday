import sys,os
t=sys.argv[1]; sys.path[:0]=[t+'/build',t+'/build/tests']
import repo_rules, test_oxpd1_edition as ed
w=ed.read_text(ed.WORKFLOW)
last="        run: python3 -I build/release_guard.py out/linux-oxpd1 --edition oxpd1\n"
def run(x):
    at=[]
    def tr(f,e,a):
        if f.f_code is ed.plain_jobs.__code__:
            def lt(f,e,a):
                if e=='return': at.append((f.f_lineno,len(a)))
                return lt
            return lt
    sys.settrace(tr); ed.plain_jobs(x); sys.settrace(None); return at
rows={'plain':w}
for k in ('windows":',"windows':",'"windows":',"'windows':",'"windows:','win.dows:'): rows[k]=w.replace('\n  windows:\n','\n  '+k+'\n')
rows['tab']=w.replace(last,last+'\tcontinue-on-error: true\n')
for k,x in rows.items(): print(repr(k),'changed',x!=w,'returns (line, jobs)',run(x),'spellings',repo_rules.check_spellings(x.splitlines()),'bytes',repo_rules.check_plain(x.encode()))
