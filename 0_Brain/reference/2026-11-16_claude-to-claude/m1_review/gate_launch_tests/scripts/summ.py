# summ.py <row>... : one readable summary per row from result.json + drive.json (no file contents beyond the row's own)
import json, sys, os
Q='/private/tmp/ql2-68cd610'
def u(h):
    try: return bytes.fromhex(h).decode('utf-8','backslashreplace')
    except Exception: return h
def diff(before, after):
    out=[]
    for root in set(before)|set(after):
        b={e[0]:e for e in before.get(root,[])}; a={e[0]:e for e in after.get(root,[])}
        for k in sorted(set(b)|set(a)):
            if k not in b: out.append(('NEW',u(root),u(k),a[k][1],a[k][3]))
            elif k not in a: out.append(('GONE',u(root),u(k)))
            elif b[k]!=a[k]: out.append(('CHANGED',u(root),u(k),b[k][1:],a[k][1:]))
    return out
for n in sys.argv[1:]:
    d=f'{Q}/rows/{n}'
    try: r=json.load(open(d+'/result.json'))
    except Exception as e: print(n,'NO RESULT',e); continue
    dv=json.load(open(d+'/drive.json'))
    print('='*20,n,'exit',dv['exit'],'%.1fs'%dv['secs'])
    for s in r['steps']:
        if 'check' in s:
            c=s['check']; print(' CHECK ready=%s  (%.2fs, ask %.2fs) state=%s'%(c['ready'],s['secs'],s['ask_secs'],s['program_state'][:120]))
            for part in ('claude','work_folder','addon','program','plan'):
                print('   %-11s ok=%-5s %s'%(part,c[part]['ok'],' | '.join(c[part]['lines'])[:600]))
            print('   tray:',s['obs']['line'],'pid',s['obs']['daemon_pid'],'foreign',s['obs']['foreign'])
        elif 'start' in s:
            print(' START ok=%s (%.2fs) %s'%(s['ok'],s['secs'],s['start'][:500]))
        elif 'obs_setup' in s:
            o=s['obs_setup']; print(' setup tray:',o['line'],'pid',o['daemon_pid'],'foreign',o['foreign'])
        elif 'concurrent' in s:
            print(' CONCURRENT',{k:v for k,v in s.items() if k not in('obs','program')}, 'program:',s['program']['lines'])
        else:
            print(' ',json.dumps(s)[:400])
    print(' stop:',json.dumps({k:v for k,v in r['stop'].items() if k!='obs_end'})[:300])
    for x in dv['rec']:
        print(' REC',x['kind'],'prog',u(x['prog']),'argv',[u(a) for a in x['argv']],'cwd',u(x['cwd']),'pwd',u(x['pwd']))
        print('     env names',sorted(u(k) for k,v in x['env']))
    for x in dv['open']: print(' OPEN argv',[u(a) for a in x['argv']])
    for x in diff(r['before'],r['after']): print(' FS',x)
    if dv['procs_after']: print(' PROCS AFTER',dv['procs_after'])
