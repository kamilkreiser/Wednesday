import sys,subprocess,os,shutil
Q='/private/tmp/qrn-82c0fc5'; R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
D='d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c'; H='82c0fc50eaa856ffae1d835ba94c738d100c7e54'
txt=subprocess.run(['git','-C',R,'show',f'{H}:crates/coagent-relay/red-controls/run.py'],capture_output=True,text=True).stdout
body=txt.split('\nM = [',1)[1].split('\n]\n',1)[0]
M={m[0]:m for m in eval('['+body+']',{'R':'crates/coagent-relay/src/','C':'crates/coagent-cli/src/'})}
def mk(name, sha, mid, extra_tests=False):
    d=f'{Q}/{name}'; os.mkdir(d)
    subprocess.run(f"git -C '{R}' archive {sha} | tar -x -C {d}",shell=True,check=True)
    if extra_tests:
        for f in ['crates/coagent-relay/tests/rn_slow_reader.rs','crates/coagent-relay/tests/rn_identity_blob.rs','crates/coagent-cli/tests/rn_identity_notes.rs']:
            shutil.copy(f'{Q}/h/{f}', f'{d}/{f}')
            print(name,f,'cmp',subprocess.run(['cmp',f'{Q}/h/{f}',f'{d}/{f}']).returncode)
    if mid:
        m=M[mid]; p=f'{d}/{m[3]}'; s=open(p).read(); n=s.count(m[4]); print(name,mid,'anchor count',n,'in',m[3]); assert n==1
        open(p,'w').write(s.replace(m[4],m[5],1)); print(name,'args',m[6])
mk('db',D,None,True)
mk('db1',D,'M123',True); mk('db2',D,'M124',True); mk('db3',D,'M125',True)
for mid in ['M122','M123','M124','M125','M126']: mk('r'+mid[1:],H,mid)
