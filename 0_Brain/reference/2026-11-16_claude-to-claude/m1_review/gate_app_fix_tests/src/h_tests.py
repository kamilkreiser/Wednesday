import subprocess, sys, re
G=['git','-C','/private/tmp/qa-af-4ae4e3/gho']; B='746f8d54e06c4679546dbab228e044fe002b5e34'; H='83e5387ac1c2c98828e7aae3e4702ae4b44c3b05'
def show(c,p): return subprocess.run(G+['show',f'{c}:{p}'],capture_output=True,text=True,check=True).stdout
def blocks(s):
    out=[]; ls=s.split('\n')
    for i,l in enumerate(ls):
        if 'mutate(' in l and 'fn mutate' not in l:
            j=i
            while j<len(ls) and 'println!("red control' not in ls[j]: j+=1
            out.append('\n'.join(ls[i:j+1]))
    return out
for f in ['apps/desktop/src-tauri/tests/as_short_code_is_inert.rs','apps/desktop/src-tauri/tests/as_daemon_names_used.rs']:
    b,h=show(B,f),show(H,f); bl=blocks(b)
    found=[x in h for x in bl]
    print(f, 'old mutate blocks:',len(bl),'found verbatim at H:',sum(found))
    for x,ok in zip(bl,found):
        if not ok: print('  MISSING:\n'+x)
    # control: flip one char in the first block
    hb=h.replace(bl[0], bl[0].replace('mutate(','mutate (',1),1)
    print('  control (first block altered at H) found:', bl[0] in hb)
d=subprocess.run(G+['diff','-U0',B,H,'--','apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs'],capture_output=True,text=True).stdout
ch=[l for l in d.split('\n') if re.match(r'^[-+](?![-+]{2} )',l)]
print('as_ipc changed lines:',ch)
