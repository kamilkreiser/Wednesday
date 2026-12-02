import re,json,base64,urllib.request,sys
env={}
for l in open('/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.env'):
    m=re.match(r'\s*(?:export\s+)?([A-Z_]+)=(.*)',l)
    if m: env[m.group(1)]=m.group(2).strip().strip('"\'')
base=env.get('JIRA_BASE_URL') or env.get('JIRA_SITE')
if not base.startswith('http'): base='https://'+base
base=base.rstrip('/')
auth=base64.b64encode((env['JIRA_EMAIL']+':'+env['JIRA_API_TOKEN']).encode()).decode()
def get(p):
    r=urllib.request.Request(base+p,headers={'Authorization':'Basic '+auth,'Accept':'application/json'},method='GET')
    try:
        return json.load(urllib.request.urlopen(r,timeout=30))
    except Exception as e: return {'err':str(e)[:80]}
def adf(n):
    if isinstance(n,dict):
        if n.get('type')=='text': return n['text']
        t=''.join(adf(c) for c in n.get('content',[]))
        return t+('\n' if n.get('type')=='paragraph' else '')
    if isinstance(n,list): return ''.join(adf(c) for c in n)
    return ''
out={}
for k in sys.argv[1:]:
    i=get('/rest/api/3/issue/%s?fields=status,attachment,comment,labels'%k)
    if 'err' in i: print(k,i); continue
    f=i['fields']
    print(k,f['status']['name'],'labels',f['labels'],'comments',f['comment']['total'],[c['id'] for c in f['comment']['comments']])
    for a in f['attachment']: print('  att',a['id'],a['filename'],a['size'])
    for c in f['comment']['comments']:
        open('/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2443_verify/jc_%s_%s.txt'%(k,c['id']),'w').write(adf(c['body']))
