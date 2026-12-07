import subprocess, time, os
Q='/private/tmp/ql2-68cd610'
env={'PATH':Q+'/tools/xwin-kit/bin:/usr/bin:/bin','HOME':Q+'/hm/suite','TMPDIR':Q+'/tools/tmp','COAGENT_TOOLS':Q+'/tools','RUSTUP_TOOLCHAIN':'1.100.0',
     'CARGO_TARGET_DIR':Q+'/twin','XWIN_CACHE_DIR':'/Volumes/Laptop-DEV/coagent-xwin-cache','CARGO_NET_OFFLINE':'true'}
cmd=f'. {Q}/h/scripts/env.sh && export PATH={Q}/tools/xwin-kit/bin:$PATH && echo "PATH=$PATH" && cargo xwin check --locked --target x86_64-pc-windows-msvc --manifest-path apps/desktop/Cargo.toml'
t0=time.time(); r=subprocess.run(['bash','-c',cmd],cwd=Q+'/h',env=env,capture_output=True)
open(Q+'/logs/xwin.log','w').write(r.stdout.decode(errors='replace')+'\n---STDERR---\n'+r.stderr.decode(errors='replace')+f'\nEXIT {r.returncode} SECS {time.time()-t0:.0f}\n')
