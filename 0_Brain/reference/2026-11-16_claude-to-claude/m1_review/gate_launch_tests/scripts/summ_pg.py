import json, sys
Q='/private/tmp/ql2-68cd610'
for n in sys.argv[1:]:
    r=json.load(open(f'{Q}/rows/{n}/result.json')); dv=json.load(open(f'{Q}/rows/{n}/drive.json'))
    print('='*10,n)
    last_log=''
    for s in r['steps']:
        o=s.get('obs') or s.get('obs_setup')
        if 'check' in s: tag='CHECK ready=%s prog=%s (%.2fs ask %.2fs)'%(s['check']['ready'],s['check']['program']['lines'],s['secs'],s['ask_secs'])
        elif 'start' in s: tag='START %s'%s['start'][:90]
        elif 'quit' in s and 'secs' in s: tag='QUIT %s %.2fs'%(s['quit'],s['secs'])
        elif 'concurrent' in s: tag='CONCURRENT %s other=%s other_secs=%.2f ask=%.2f check=%.2f program=%s ready=%s'%(s['concurrent'],s['other'],s['other_secs'],s['ask_secs'],s['check_secs'],s['program']['lines'],s['ready'])
        elif 'obs_setup' in s: tag='SETUP'
        elif 'slept_ms' in s: tag='SLEPT %s'%s['slept_ms']
        elif 'obs' in s: tag='OBS'
        else: print('  ',json.dumps(s)[:200]); continue
        print('  ',tag)
        if o:
            print('      tray=%s pid=%s foreign=%s'%(o['line'],o['daemon_pid'],o['foreign']))
            log=o['app_log']
            if log!=last_log: print('      app.log NEW:',repr(log[len(last_log):] if log.startswith(last_log) else log)[:600]); last_log=log
    e=r['stop']['obs_end']; print('   END tray=%s pid=%s foreign=%s stop=%s'%(e['line'],e['daemon_pid'],e['foreign'],{k:v for k,v in r['stop'].items() if k!='obs_end'}))
    if e['app_log']!=last_log: print('      app.log END NEW:',repr(e['app_log'][len(last_log):])[:400])
    print('   procs_after',dv['procs_after'])
