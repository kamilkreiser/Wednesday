# mutants.py [n...]: each mutant its own copy Q/m<n> (git archive of H), its edit(s) by exact anchor
# (each anchor asserted once in its file), its own EMPTY target Q/tm<n> and scratch Q/i<n>; its named tests.
import os, subprocess, time, json, sys
Q='/private/tmp/ql2-68cd610'; H='68cd610ac1a5d54547917e7d088d26eca4047061'
L='apps/desktop/src-tauri/src/launch/'
M={
 1:([(L+'plan.rs',"        if b == b'\\'' {\n","        if false && b == b'\\'' {\n")],['ln_mac_script']),
 2:([(L+'version.rs',"(Os::Mac, VersionVerdict::Unreadable) => Effect::Blocked(words::UNREADABLE_MAC_TEXT),","(Os::Mac, VersionVerdict::Unreadable) => Effect::Start(Some(words::UNREADABLE_MAC_TEXT)),")],['ln_verdict_table']),
 3:([(L+'find_pc.rs',"            Some(Ok(exe)) => take(f, exe, candidate.to_string()),","            Some(Ok(_exe)) => take(f, candidate.to_string(), candidate.to_string()),")],['ln_pc_plan']),
 4:([(L+'find_pc.rs',"""    for dir in path_folders(path.unwrap_or("")) {
        f.searched.push(dir.clone());
        for name in ["claude.exe", "claude.cmd"] {
            look(&mut f, &join(&dir, name), probe);
        }
    }""","""    let dirs = path_folders(path.unwrap_or(""));
    for dir in &dirs {
        f.searched.push(dir.clone());
    }
    for name in ["claude.exe", "claude.cmd"] {
        for dir in &dirs {
            look(&mut f, &join(dir, name), probe);
        }
    }""")],['ln_find_pc']),
 5:([(L+'addon.rs',"    m.permissions().mode() & 0o777 == if folder { 0o700 } else { 0o600 }","    true || m.permissions().mode() & 0o777 == if folder { 0o700 } else { 0o600 }")],['ln_addon_state']),
 6:([(L+'plan.rs',"exec /usr/bin/env -u CLAUDE_CONFIG_DIR -u CLAUDECODE","exec /usr/bin/env -u CLAUDECODE"),
     (L+'plan.rs','NEVER_PASS: [&str; 3] = ["CLAUDE_CONFIG_DIR", "CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT"]','NEVER_PASS: [&str; 3] = ["QA_NOT_A_NAME", "CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT"]')],['ln_mac_script','ln_pc_plan']),
 7:([(L+'mod.rs',"    let (c, plan) = gather(ctx, program);\n    if !c.ready {","    let (c, plan) = gather(ctx, &ProgramState::Answers);\n    let _ = program;\n    if !c.ready {")],['ln_check_states']),
 8:([(L+'plan.rs',"        args: launch_args(Os::Windows, plugin_dir, &LaunchOptions::default()),","        args: {\n            let mut a = launch_args(Os::Windows, plugin_dir, &LaunchOptions::default());\n            a.push(\"--dangerously-skip-permissions\".into());\n            a\n        },")],['ln_pc_plan','ln_no_skip_option']),
 9:([(L+'plan.rs','-u CLAUDE_CODE_ENTRYPOINT \\"$@\\" ";','-u CLAUDE_CODE_ENTRYPOINT ";')],['ln_mac_script','ln_mac_start_standin']),
 10:([(L+'mod.rs',"    if current.as_ref() != Some(&(bytes.to_vec(), 0o700)) {","    if current.is_none() {"),
      (L+'mod.rs',"    if back != (bytes.to_vec(), 0o700) {","    if false && back != (bytes.to_vec(), 0o700) {")],['ln_mac_start_standin']),
 11:([(L+'mod.rs',"    let is_folder = std::fs::symlink_metadata(w)","    let is_folder = std::fs::metadata(w)")],['ln_settings_view','ln_check_states']),
 12:([(L+'mod.rs',"        Err(line) => ProgramState::Blocked(line),","        Err(_line) => ProgramState::Answers,")],['ln_program_state']),
 13:([(L+'mod.rs','''        Err(why) => {
            return (
                Part::blocked(vec![format!(
                    "CoAgent's settings could not be read: {why}."
                )]),''','''        Err(_why) => {
            return (
                Part::blocked(vec![format!(
                    "{}", words::NO_WORK_FOLDER_TEXT
                )]),''')],['ln_settings_view']),
}
if __name__=='__main__' and sys.argv[1:2]==['--describe']:
    for n,(eds,tests) in M.items():
        print(f'M-{n}: tests {tests}')
        for f,a,b in eds: print(f'   {f}: {a!r} -> {b!r}')
    sys.exit()
only=[int(x) for x in sys.argv[1:]] or list(M)
res={}
for n in only:
    eds,tests=M[n]
    d=f'{Q}/m{n}'; assert not os.path.exists(d); os.makedirs(d)
    subprocess.run(f"git -C {Q}/gho archive {H} | tar -x -C {d}",shell=True,check=True)
    for f,a,b in eds:
        p=os.path.join(d,f); s=open(p).read(); c=s.count(a); assert c==1,(n,f,c); open(p,'w').write(s.replace(a,b))
    dr=subprocess.run(['diff','-r',f'{Q}/h',d],capture_output=True).stdout.decode(errors='replace')
    dr='\n'.join(l for l in dr.splitlines() if 'Directory loop' not in l)
    hv=subprocess.run(['bash','/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh'],capture_output=True).stdout.decode().strip()
    t=f'{Q}/tm{n}'; i=f'{Q}/i{n}'; assert not os.path.exists(t); os.makedirs(i)
    targs=' '.join('--test '+x for x in tests)
    cmd=f'. {d}/scripts/env.sh && cargo test --manifest-path {d}/apps/desktop/Cargo.toml --locked {targs} -- --test-threads=1 --nocapture'
    env={'PATH':'/usr/bin:/bin','HOME':Q+'/hm/suite','TMPDIR':Q+'/tools/tmp','COAGENT_TOOLS':Q+'/tools','RUSTUP_TOOLCHAIN':'1.100.0','CARGO_TARGET_DIR':t,
         'COAGENT_TEST_BIN_DIR':Q+'/tr/debug','COAGENT_TEST_SCRATCH':i,'COAGENT_TEST_MAKE_PLUGIN':'1'}
    t0=time.time(); r=subprocess.run(['bash','-c',cmd],cwd=d,env=env,capture_output=True); secs=time.time()-t0
    log=r.stdout.decode(errors='replace')+'\n---STDERR---\n'+r.stderr.decode(errors='replace')
    open(f'{Q}/logs/mutant_{n}.log','w').write(f'heavy_runs={hv}\nDIFF:\n{dr}\n\n'+log)
    comp=[l.strip() for l in log.splitlines() if 'Compiling coagent-app' in l]
    pan=[l for l in log.splitlines() if 'panicked at' in l][:3]
    tr=[l for l in log.splitlines() if l.startswith('test result') or 'Running tests/' in l or 'error[' in l][:8]
    res[n]={'tests':tests,'exit':r.returncode,'secs':secs,'compiling':comp,'panic':pan,'results':tr}
    print(f'M-{n}',tests,'exit',r.returncode,'%.0fs'%secs,comp,pan,tr,flush=True)
json.dump(res,open(f'{Q}/logs/mutants_{int(time.time())}.json','w'),indent=1)
