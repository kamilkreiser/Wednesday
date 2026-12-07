# qcmp.py <row>... : for each row: settings write outcome, check/start outcome, and when a run record
# exists: argv after the program == ['--plugin-dir', P(home)] (bytes), cwd == realpath(ws) (bytes),
# $PWD == ws (bytes); every path in F(home) one single-quoted word; FS changes only under L(home);
# nothing new in Q/out.
import json, os, sys
Q='/private/tmp/ql2-68cd610'
def sq(p): return b"'"+p.replace(b"'", b"'\\''")+b"'"
ok_all=True
for n in sys.argv[1:]:
    d=f'{Q}/rows/{n}'; spec=json.load(open(d+'/spec.json')); r=json.load(open(d+'/result.json')); dv=json.load(open(d+'/drive.json'))
    home=bytes.fromhex(spec['home']); ws=bytes.fromhex(spec['ws'])
    C=home+b'/Library/Application Support/CoAgent'; P=C+b'/plugin'; F=C+b'/launch/start-claude.command'
    sw=[s['settings_write'] for s in r['steps'] if 'settings_write' in s]
    chk=[s for s in r['steps'] if 'check' in s]; st=[s for s in r['steps'] if 'start' in s]
    runs=[x for x in dv['rec'] if x['kind']=='run']
    line=f'{n}: ws={ws!r} settings_write={sw} ready={chk[0]["check"]["ready"] if chk else None} start_ok={st[0]["ok"] if st else None}'
    probs=[]
    if not chk[0]['check']['ready']:
        wf=chk[0]['check']['work_folder']['lines']; line+=f' work_folder={wf}'
    if runs:
        x=runs[0]; argv=[bytes.fromhex(a) for a in x['argv']]; cwd=bytes.fromhex(x['cwd']); pwd=bytes.fromhex(x['pwd'])
        if argv!=[b'--plugin-dir',P]: probs.append(('argv',argv))
        if cwd!=os.path.realpath(ws): probs.append(('cwd',cwd,os.path.realpath(ws)))
        if pwd!=ws: probs.append(('pwd',pwd))
        fb=open(F,'rb').read().split(b'\n')
        if fb[2]!=b'cd -- '+sq(ws)+b' || exit 1': probs.append(('cd line',fb[2]))
        ex=[l for l in fb if l.startswith(b'exec ')][0]
        if not ex.endswith(b'"$@" '+sq(spec_prog:=bytes.fromhex(x['prog']))+b" '--plugin-dir' "+sq(P)): probs.append(('exec line',ex))
        line+=' RUN argv/cwd/pwd/quoting: '+('OK' if not probs else 'PROBLEM %r'%probs)
    # FS
    def m(L): return {(root,e[0]):e for root,es in L.items() for e in es}
    b,a=m(r['before']),m(r['after']); ch=[k for k in set(a)|set(b) if a.get(k)!=b.get(k)]
    Lrel=(b'Library/Application Support/CoAgent/launch').hex()
    bad=[(bytes.fromhex(k[0]),bytes.fromhex(k[1])) for k in ch if not (k[0]==home.hex() and k[1].startswith(Lrel))]
    if bad: probs.append(('fs',bad)); line+=f' FS OUTSIDE L: {bad}'
    if probs: ok_all=False
    print(line)
print('ALL ROWS CLEAN' if ok_all else 'SOME ROW HAS A PROBLEM')
