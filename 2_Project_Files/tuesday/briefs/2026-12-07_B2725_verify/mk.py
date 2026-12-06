import json,sys
s=sys.argv[1]; d=json.load(open(s+'/tools/mutants_x311.json'))
json.dump({**d,'rows':d['rows'][:1]+d['rows'][2:]},open(s+'/tools/base.json','w'))
old=d['rows'][0][3]; p=d['rows'][0][2]; e=d['rows'][0][5]
def r(n,rx): return [n,'py',p,old,'JOB_KEY = re.compile(r"%s")'%rx,e]
own=[r('gTrailingSingle',r"^  ([A-Za-z0-9_-]+)'?:\s*$"),
 r('gLeadingOnly',r"""^  [\"']?([A-Za-z0-9_-]+):\s*$"""),
 r('gAnyTrailing',r"^  ([A-Za-z0-9_-]+)[^:]?:\s*$"),
 r('gComment',r"^  ([A-Za-z0-9_-]+):\s*(?:#.*)?$"),
 r('gClassDot',r"^  ([A-Za-z0-9_.-]+):\s*$")]
json.dump({**d,'rows':own},open(s+'/tools/own.json','w'))
