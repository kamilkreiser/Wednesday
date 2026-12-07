#!/usr/bin/env python3
"""fails.py <jest json>...: for the rd1084 suite print each cell's status, and for a failed one the
first failure line and the first test-file line number in its stack. Also counts runtime-error suites."""
import json, re, sys
for p in sys.argv[1:]:
    d = json.load(open(p, encoding='utf-8'))
    print('==', p.rsplit('/', 1)[-1], 'numTotalTests', d.get('numTotalTests'), 'numFailedTests', d.get('numFailedTests'),
          'numPendingTests', d.get('numPendingTests'), 'numRuntimeErrorTestSuites', d.get('numRuntimeErrorTestSuites'),
          'suites', d.get('numTotalTestSuites'))
    for r in d['testResults']:
        if r.get('status') != 'passed' and 'rd1084' not in r['name']:
            print('  OTHER SUITE NOT PASSED', r['name'], r.get('status'), (r.get('message') or '')[:200])
        if 'rd1084' not in r['name']:
            continue
        print('  suite status', r.get('status'), 'message-len', len(r.get('message') or ''))
        for c in r['assertionResults']:
            tok = c['title'].split()[0]
            line = ''
            if c['status'] == 'failed':
                fm = '\n'.join(c.get('failureMessages') or [])
                fm = re.sub(r'\x1b\[[0-9;]*m', '', fm)
                first = next((l.strip() for l in fm.splitlines() if l.strip()), '')
                at = re.findall(r'rd1084-feedback-created-by-object\.test\.js:(\d+):\d+', fm)
                timeout = 'Exceeded timeout' in fm
                diff = [l.strip() for l in fm.splitlines() if l.strip().startswith(('- ', '+ '))][:6]
                line = ' | %s | test-file lines %s | timeout=%s | diff %s' % (first[:120], at[:3], timeout, diff)
            print('   ', tok, c['status'], line)
