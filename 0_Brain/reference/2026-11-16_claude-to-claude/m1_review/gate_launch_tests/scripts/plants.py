# plants.py: each plant its own copy Q/p<n> (git archive of H), ONE edit, own empty target Q/tp<n>, its named test.
import os, subprocess, time, json, shutil
Q='/private/tmp/ql2-68cd610'; H='68cd610ac1a5d54547917e7d088d26eca4047061'
S='apps/desktop/src-tauri/src'
PL=[
 (1,'new',S+'/launcher/x.rs','// std::process::Command::new("x")\n','as_client_has_six_commands'),
 (2,'new',S+'/launch_x.rs','// std::process::Command::new("x")\n','as_client_has_six_commands'),
 (3,'append',S+'/launch/addon.rs','// std::fs::remove_dir_all("x")\n','as_client_has_six_commands'),
 (4,'append',S+'/launch/addon.rs','// cmd.env_remove("X")\n','ln_no_skip_option'),
 (5,'append',S+'/launch/addon.rs','// tauri_plugin_shell\n','as_client_has_six_commands'),
 (6,'append',S+'/commands.rs','// Command::new("x")\n','as_client_has_six_commands'),
 (7,'after_claude_js','apps/desktop/ui/index.html','<script src="x.js" defer></script>\n','as_web_view_rules'),
 (8,'after_claude_js','apps/desktop/ui/index.html','<script src="claude.js" defer></script>\n','as_web_view_rules'),
 (9,'append',S+'/launch/mod.rs','fn qa_plant(new: &std::path::Path) { let _ = std::fs::remove_file(&new); }\n','as_client_has_six_commands'),
 (10,'append',S+'/tray.rs','// std::process::Command::new("x")\n','as_client_has_six_commands'),
]
import sys
only=[int(x) for x in sys.argv[1:]] or [p[0] for p in PL]
res={}
for n,kind,path,text,test in PL:
    if n not in only: continue
    d=f'{Q}/p{n}'; assert not os.path.exists(d); os.makedirs(d)
    subprocess.run(f"git -C {Q}/gho archive {H} | tar -x -C {d}",shell=True,check=True)
    f=os.path.join(d,path)
    if kind=='new':
        assert not os.path.exists(f); os.makedirs(os.path.dirname(f),exist_ok=True); open(f,'w').write(text)
    elif kind=='append':
        s=open(f).read(); open(f,'w').write(s+('' if s.endswith('\n') else '\n')+text)
    else:
        s=open(f).read(); a='<script src="claude.js" defer></script>\n'; assert s.count(a)==1; open(f,'w').write(s.replace(a,a+text))
    dr=subprocess.run(['diff','-r',f'{Q}/h',d],capture_output=True).stdout.decode(errors='replace')
    dr='\n'.join(l for l in dr.splitlines() if 'Directory loop' not in l)
    hv=subprocess.run(['bash','/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh'],capture_output=True).stdout.decode().strip()
    t=f'{Q}/tp{n}'; assert not os.path.exists(t)
    cmd=f'. {d}/scripts/env.sh && cargo test --manifest-path {d}/apps/desktop/Cargo.toml --locked --test {test} -- --nocapture'
    env={'PATH':'/usr/bin:/bin','HOME':Q+'/hm/suite','TMPDIR':Q+'/tools/tmp','COAGENT_TOOLS':Q+'/tools','RUSTUP_TOOLCHAIN':'1.100.0','CARGO_TARGET_DIR':t}
    t0=time.time(); r=subprocess.run(['bash','-c',cmd],cwd=d,env=env,capture_output=True); secs=time.time()-t0
    log=r.stdout.decode(errors='replace')+'\n---STDERR---\n'+r.stderr.decode(errors='replace')
    open(f'{Q}/logs/plant_{n}.log','w').write(f'heavy_runs={hv}\nDIFF:\n{dr}\n\n'+log)
    comp=[l.strip() for l in log.splitlines() if 'Compiling coagent-app' in l]
    pan=[l for l in log.splitlines() if 'panicked' in l or 'RED' in l or 'Err' in l][:6]
    res[n]={'test':test,'exit':r.returncode,'secs':secs,'compiling':comp,'panic':pan,'diff':dr[:600]}
    print(n,test,'exit',r.returncode,'%.0fs'%secs,comp,pan[:3],flush=True)
json.dump(res,open(f'{Q}/logs/plants_{int(time.time())}.json','w'),indent=1)
