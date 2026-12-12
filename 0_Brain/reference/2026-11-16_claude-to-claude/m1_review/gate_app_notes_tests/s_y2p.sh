# build the probe copy, run the probe once
Q=/private/tmp/qapn-6c2db79
/usr/bin/python3 -B -c "
import json,os
e=json.load(open('/private/tmp/qapn-6c2db79/probe_rows.json'))['env']
e['QA_OUT']='/private/tmp/qapn-6c2db79/lf2'; os.environ.update(e)
os.execvp('bash',['bash','/private/tmp/qapn-6c2db79/s/frame.sh']+['/private/tmp/qapn-6c2db79/'+x for x in ('y2p','ty2p')]+['-']+['/private/tmp/qapn-6c2db79/'+x for x in ('thr/debug','i8')]+['test','--test','zz_qa_emit','--','--test-threads=1'])
"
