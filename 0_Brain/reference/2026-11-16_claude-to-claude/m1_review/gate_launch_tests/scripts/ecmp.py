# ecmp.py <row>... : the window's (stand-in's) environment against the row's parent environment.
import json, sys, os
Q='/private/tmp/ql2-68cd610'
SHIM={b'CPATH',b'LC_CTYPE',b'LIBRARY_PATH',b'MANPATH',b'SDKROOT',b'__CF_USER_TEXT_ENCODING'}  # added by /usr/bin/python3 (control: env -i)
SHELL_ADDS={b'PWD',b'OLDPWD',b'SHLVL'}  # /bin/sh's own
BANNED=lambda k: k in (b'CLAUDE_CONFIG_DIR',b'CLAUDECODE',b'CLAUDE_CODE_ENTRYPOINT') or k.startswith(b'ANTHROPIC_')
for n in sys.argv[1:]:
    d=f'{Q}/rows/{n}'; dv=json.load(open(d+'/drive.json')); penv={bytes.fromhex(k):bytes.fromhex(v) for k,v in json.load(open(d+'/penv.json'))}
    runs=[x for x in dv['rec'] if x['kind']=='run']; vers=[x for x in dv['rec'] if x['kind']=='version']
    x=runs[0]; env={bytes.fromhex(k):bytes.fromhex(v) for k,v in x['env']}
    banned=[k for k in env if BANNED(k)]
    expect={k:v for k,v in penv.items() if not BANNED(k)}
    missing=[k for k in expect if k not in env and not k.startswith(b'BASH_FUNC')]
    differ=[(k,expect[k],env[k]) for k in expect if k in env and env[k]!=expect[k]]
    extra=[k for k in env if k not in penv and k not in SHIM and k not in SHELL_ADDS]
    vb=[[bytes.fromhex(k) for k,v in y['env'] if BANNED(bytes.fromhex(k))] for y in vers]
    vpath=[dict((bytes.fromhex(k),bytes.fromhex(v)) for k,v in y['env']).get(b'PATH') for y in vers]
    made=sorted(f for f in os.listdir(Q+'/out') if f.startswith('e1'))
    print(f'{n}: banned in window={banned} missing={missing} differ={differ} extra={extra} | version runs banned={vb} PATH={vpath[:1]} | Q/out e1*={made}')
