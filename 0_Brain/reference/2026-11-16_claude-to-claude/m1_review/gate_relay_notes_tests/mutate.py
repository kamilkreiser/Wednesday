import sys,subprocess,os
Q='/private/tmp/qrn-82c0fc5'; R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; H='82c0fc50eaa856ffae1d835ba94c738d100c7e54'
name, rel, old, new = sys.argv[1:5]
old=old.encode().decode('unicode_escape'); new=new.encode().decode('unicode_escape')
src=open(f'{Q}/h/{rel}').read(); n=src.count(old)
print(f'{name}: anchor count in Q/h/{rel} = {n}')
assert n==1
d=f'{Q}/{name}'; os.mkdir(d)
subprocess.run(f"git -C '{R}' archive {H} | tar -x -C {d}",shell=True,check=True)
open(f'{d}/{rel}','w').write(src.replace(old,new,1))
r=subprocess.run(['diff','-r',f'{Q}/h',d],capture_output=True,text=True); print(r.stdout)
