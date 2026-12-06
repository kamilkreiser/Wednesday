# python3 -I plants.py <n>  -> Q/p<n> = git archive H + plant n
import subprocess, sys, os
Q = '/private/tmp/qa-sv-4d3cea'; H = '255e622c90cc886876d01ad4b195184914ad8aa3'; A = 'apps/desktop/'
n = int(sys.argv[1]); d = f'{Q}/p{n}'; os.mkdir(d)
subprocess.run(f'git -C {Q}/gho archive {H} | tar -x -C {d}', shell=True, check=True)
first = sorted(os.listdir(f'{d}/{A}src-tauri/src/service'))[0]
P = {
 1: ('new', A + 'src-tauri/src/services/x.rs', '// std::process::Command::new("x")\n'),
 2: ('new', A + 'src-tauri/src/service_x.rs', '// std::process::Command::new("x")\n'),
 3: ('app', A + 'src-tauri/src/service/' + first, '// std::fs::remove_dir("x")\n'),
 4: ('app', A + 'src-tauri/src/service/' + first, '// std::fs::remove_dir_all("x")\n'),
 5: ('app', A + 'src-tauri/src/settings.rs', '// std::fs::create_dir("x")\n'),
 6: ('app', A + 'src-tauri/src/tray.rs', '// Command::new("x")\n'),
 7: ('app', A + 'src-tauri/src/commands.rs', '#[allow(dead_code)] fn planted() -> crate::client::Request { crate::client::Request::Shutdown }\n'),
 8: ('app', A + 'ui/app.js', '// "shutdown"\n'),
}
kind, f, line = P[n]; p = f'{d}/{f}'
if kind == 'new':
    os.makedirs(os.path.dirname(p), exist_ok=True); assert not os.path.exists(p); open(p, 'w').write(line)
else:
    t = open(p).read(); open(p, 'w').write(t + ('' if t.endswith('\n') else '\n') + line)
print('made', d, kind, f)
