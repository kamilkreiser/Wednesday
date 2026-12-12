# build the probe copy, run the probe once
Q=/private/tmp/qapn-6c2db79
/usr/bin/python3 -B -c "
import json,os
e=json.load(open('/private/tmp/qapn-6c2db79/probe_rows.json'))['env']
os.environ.update(e)
os.execvp('bash',['bash','/private/tmp/qapn-6c2db79/s/frame.sh']+['/private/tmp/qapn-6c2db79/'+x for x in ('pf','tpf')]+['-']+['/private/tmp/qapn-6c2db79/'+x for x in ('thr/debug','i9')]+['test','--test','zz_qa_emit','--','--test-threads=1'])
"
