import subprocess, sys, os
Q='/private/tmp/qkt2-88fd7ba'; R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H='88fd7ba855d8a0b8364c385ab66a68178a434e87'
REL='crates/coagent-policy/src/action.rs'
src=open(f'{Q}/h/{REL}').read()
A_X1='                    let (kind, mut t) = unknown_shell(c, cwd_path, env, norm);\n'
L_X1='                    if name == format!("{OWN_TOOL_PREFIX}inbox_read") || name == format!("{OWN_TOOL_PREFIX}wait") { arm_strict = Some(Strict::OwnPeerRead); } /* QKT X-1 */\n'
A_ANY='        .any(|p| crate::glob::component_match(p.glob, &last, true))\n'
s0=src.index('    let last = match crate::glob::split_pattern(glob) {\n'); s1=src.index('    };\n',s0)+len('    };\n')
A_YF=src[s0:s1]
A_YG="            if part.contains(['\\\\', '[', ']', '{', '}']) {\n                return None;\n            }\n"
A_YD='.find(|c| !c.is_empty() && *c != "." && *c != "..")?;'
A_YW="            if part.contains(['\\\\', '[', ']', '{', '}']) {\n"
A_Y3='            part.to_string()\n        }\n    };'
M={
 'x1':(A_X1, L_X1+A_X1),
 'x7':(A_ANY, '        .any(|p| crate::glob::component_match(p.glob, &last, false)) /* QKT X-7 */\n'),
 'x8':(A_ANY, '        .any(|_p| true) /* QKT X-8 */\n'),
 'yf':(A_YF, '    let last = crate::glob::split_pattern(glob).ok()?.pop()?; /* QKT Y-F */\n'),
 'yg':(A_YG, ''),
 'y1':(A_YD, '.find(|c| !c.is_empty())?; /* QKT Y-D */'),
 'y2':(A_YW, "            if glob.contains(['\\\\', '[', ']', '{', '}']) { /* QKT Y-W */\n"),
 'y3':(A_Y3, '            return Some(part.to_string()); /* QKT MY-3 */\n        }\n    };'),
}
print('Y-F block lines:', A_YF.count('\n'))
for name in sys.argv[1:]:
    a,b=M[name]; c=src.count(a); print(name,'anchor count in Q/h:',c)
    if c!=1: continue
    d=f'{Q}/{name}'
    if os.path.exists(d): print('EXISTS',d); continue
    os.mkdir(d)
    subprocess.run(f'git -C "{R}" archive {H} | tar -x -C {d}',shell=True,check=True)
    p=f'{d}/{REL}'; t=open(p).read(); assert t==src; open(p,'w').write(t.replace(a,b,1))
    r=subprocess.run(['diff','-r','--no-dereference',f'{Q}/h',d],capture_output=True,text=True)
    print(r.stdout); print('stderr:',r.stderr.strip()[:200])
