import re,sys
Q='/private/tmp/qrn-82c0fc5'
def load(f):
    d={}
    for l in open(f,errors='replace'):
        m=re.match(r'QRN (\S+) (remove_leftovers|load_or_create) (?:path=\S+ )?ANSWER (.*)',l)
        if m: d[(m[1],m[2])]=[m[3]]; continue
        m=re.match(r'QRN (\S+) (remove_leftovers|load_or_create) SETUP-FAILED',l)
        if m: d[(m[1],m[2])]=['cannot exist']; continue
        m=re.match(r'QRN (\S+) (remove_leftovers|load_or_create)\s+names before \[(.*)\] after \[(.*)\]',l)
        if m:
            b=set(m[3].split(',')); a=set(m[4].split(','))
            d[(m[1],m[2])].append('gone:'+'|'.join(sorted(b-a))+' new:'+'|'.join(sorted(a-b)))
        m=re.match(r'QRN (\S+) (remove_leftovers|load_or_create)\s+files (before|after)\s*\[(.*)\]',l)
        if m:
            fs=[x for x in m[4].split(' ; ') if not x.startswith('.')]
            d[(m[1],m[2])].append(m[3]+':'+';'.join(fs))
        m=re.search(r'QRN KIND (\S+)',l)
        if m: d[('KIND','')]=[m[1]]
    return d
for kind in ['tmpd','cs']:
    a=load(f'{Q}/p_p1_{kind}.log'); b=load(f'{Q}/p_'+sys.argv[1]+f'_{kind}.log')
    print(f'===== TMPDIR={kind}  kind D:{a[("KIND","")]} H:{b[("KIND","")]}')
    for k in b:
        if k[0]=='KIND': continue
        hb=b[k]; da=a.get(k)
        # file identity stable? compare before vs after for load_or_create
        stable=''
        if len(hb)>=4:
            bef=hb[2].split(':',1)[1]; aft=hb[3].split(':',1)[1]
            bf=set(x for x in bef.split(';') if x); af=set(x for x in aft.split(';') if x)
            stable='files-unchanged' if bf<=af else 'FILES-CHANGED'
        same = 'D=H' if da and da[0]==hb[0] and (len(da)<2 or da[1]==hb[1]) else f'DIFF D:{da[0] if da else None} {da[1] if da and len(da)>1 else ""}'
        print(f'{k[0]:42} {k[1][:6]:6} H:{hb[0]:70} {hb[1] if len(hb)>1 else "":60} {stable:16} {same}')
