import hashlib,os,sys,re
P='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2'
def h(f): return hashlib.sha256(open(f,'rb').read()).hexdigest()
def chk(man, folder_rel, tamper=None):
    rows=[l.rstrip('\n') for l in open(man) if re.match(r'^[0-9a-f]{64}  ',l)]
    eq=0; bad=[]
    for r in rows:
        s,p=r.split('  ',1); f=os.path.join(P,p)
        got=h(f) if os.path.exists(f) else 'MISSING'
        if tamper and p.endswith(tamper): got='0'*64
        if got==s: eq+=1
        else: bad.append(p)
    disk=[]
    for d,_,fs in os.walk(os.path.join(P,folder_rel)):
        for x in fs: disk.append(os.path.relpath(os.path.join(d,x),P))
    listed={r.split('  ',1)[1] for r in rows}
    extra=sorted(set(disk)-listed)
    return len(rows),eq,len(disk),bad,extra
for tag,man,fol in [('X189',P+'/.tools/b2447-x189/READY.manifest','1_Project_Definition/Embedded_Design_System_v1_Real_Size'),('X187',P+'/.tools/b2438-x187/READY.manifest','1_Project_Definition/Embedded_Design_System_v1')]:
    print(tag,'rows %d equal %d disk %d bad %s extra %s'%chk(man,fol))
print('NEG control X189 (one hash forced wrong):','rows %d equal %d disk %d bad %s extra %s'%chk(P+'/.tools/b2447-x189/READY.manifest','1_Project_Definition/Embedded_Design_System_v1_Real_Size',tamper='FOR-KAM.md'))
