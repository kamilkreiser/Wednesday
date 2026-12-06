import plistlib,sys,copy
def keyset(pl):
    s=set()
    for im in pl.get('images',[]):
        mps=tuple(sorted(e.get('mount-point','') for e in im.get('system-entities',[]) if e.get('mount-point')))
        s.add((im.get('image-path',''),mps))
    return s
def judge(before,after,scratch='/private/tmp/qa-pk-68aacc'):
    b,a=keyset(before),keyset(after); out=[]
    for ip,mps in sorted(a-b): out.append(f'NEW: {ip} {mps}')
    for ip,mps in sorted(b-a): out.append(f'GONE: {ip} {mps}')
    for ip,mps in a:
        n=ip.rsplit('/',1)[-1]
        if ip.startswith(scratch) or n.startswith('rw.') or n.startswith('CoAgent') or any(m.startswith('/Volumes/dmg.') for m in mps): out.append(f'OURS-ATTACHED: {ip} {mps}')
    return out
b=plistlib.load(open(sys.argv[1],'rb')); a=plistlib.load(open(sys.argv[2],'rb'))
r=judge(b,a); print('RESULT:', r if r else 'equal; nothing of this build attached')
ctl=copy.deepcopy(a); ctl.setdefault('images',[]).append({'image-path':'/private/tmp/qa-pk-68aacc/ta2/planted/rw.1.CoAgent.dmg','system-entities':[{'mount-point':'/Volumes/dmg.PLANT'}]})
print('CONTROL:', judge(b,ctl))
if len(sys.argv)>3: print('REAL 2b:', judge(b,plistlib.load(open(sys.argv[3],'rb'))))
