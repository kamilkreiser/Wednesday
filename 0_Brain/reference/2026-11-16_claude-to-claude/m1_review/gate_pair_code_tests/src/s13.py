import json, sys, base64, binascii
Q='/private/tmp/qa-pc-6eef74'
def code_of(s):
    for l in open(f'{Q}/s/{s}/events.jsonl'):
        e=json.loads(l)
        if e.get('ev')=='ctl' and '"invite_code"' in e['req']:
            return json.loads(e['reply'])['result']['code']
def forms(code):
    w=code.split('-')[1:]; j='-'.join(w); out={}
    for i,x in enumerate(w+[j]):
        lab='joined' if i==3 else f'w{i+1}'
        for v,c in ((x,'lower'),(x.upper(),'upper')):
            b=v.encode(); out[f'{lab}/{c}']=b; out[f'{lab}/{c}/utf16le']=v.encode('utf-16-le')
            out[f'{lab}/{c}/hex']=b.hex().encode(); out[f'{lab}/{c}/b64']=base64.b64encode(b).rstrip(b'=')
    return out
def blobs(recfile, plant=None):
    out=[]
    for l in open(recfile):
        r=json.loads(l)
        if r.get('ev')!='msg': continue
        if r['kind']=='text': out.append(r['text'].encode())
        else: out.append(binascii.unhexlify(r['all']))
    if plant: out.append(plant)
    return out
for s, rec in (('S7','D.rec.jsonl'),('S7b','D2.rec.jsonl')):
    code=code_of(s); f=forms(code); bl=blobs(f'{Q}/s/{s}/{rec}')
    total=sum(len(b) for b in bl)
    hits=[k for k,n in f.items() for b in bl if n in b or n in b.replace(b'\\u0000',b'')]
    # single 4-letter words may occur by chance inside random bytes: report with the frame kind
    print(s, 'frames',len(bl),'bytes',total,'hits',sorted(set(hits)) or 'none')
    # control: plant the joined password inside a copy of one binary frame
    pl = bl[3][:20] + code.split('-',1)[1].encode() + bl[3][20:]
    hc=[k for k,n in f.items() if n in pl]
    print('  control planted joined form found:', 'joined/lower' in hc)
